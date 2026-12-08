# standart modules
import time

# third-party modules (bundled with Blender)
import numpy as np

# blender modules
import bpy
from bpy.app.handlers import persistent
import mathutils


CULLED_PROP = 'las_culled'
SPLIT_DONE_PROP = 'las_split_done'

_CULLING_IN_PROGRESS = False
_LAST_CAM_SIG = {}


# ==============================================================================
# Part 1: Fast Spatial Mesh Splitter & Proper Pivot Fixer
# ==============================================================================

def _is_terrain_object(obj):
    low = (obj.name or '').lower()
    if 'terrain' in low:
        return True
    if obj.type == 'MESH' and obj.data:
        for mat in obj.data.materials:
            if mat is not None and 'terrain' in (mat.name or '').lower():
                return True
    return False


def _is_character_or_fx_object(obj):
    if obj.get('las_fx_type'):
        return True
    if obj.type == 'ARMATURE':
        return True
    if obj.parent is not None and obj.parent.type == 'ARMATURE':
        return True
    if obj.type == 'MESH':
        for mod in obj.modifiers:
            if mod.type in ('ARMATURE', 'NODES'):
                return True
    return False


def is_splittable_level_mesh(obj):
    """Return True if obj is a static single-user mesh suitable for splitting / pivot fixing."""
    if obj is None or obj.type != 'MESH' or obj.data is None:
        return False
    if len(obj.data.polygons) == 0 or len(obj.data.vertices) == 0:
        return False
    if obj.data.users > 1:
        # Shared instanced mesh (e.g., X-Ray TREE_ST/TREE_PM) already has per-instance pivots
        return False
    if _is_character_or_fx_object(obj):
        return False
    return True


def _compute_pivot_local(co, pivot_mode='BOTTOM_CENTER'):
    bb_min = co.min(axis=0)
    bb_max = co.max(axis=0)
    cx = float((bb_min[0] + bb_max[0]) * 0.5)
    cy = float((bb_min[1] + bb_max[1]) * 0.5)
    cz = float(bb_min[2]) if pivot_mode == 'BOTTOM_CENTER' else float((bb_min[2] + bb_max[2]) * 0.5)
    return np.array((cx, cy, cz), dtype=np.float32)


def _fix_single_object_pivot(obj, co=None, pivot_mode='BOTTOM_CENTER'):
    """Shift single-user mesh vertices so origin sits at Bottom-Center or Bounds Center without moving world geometry."""
    mesh = obj.data
    if mesh is None or mesh.users > 1 or len(mesh.vertices) == 0:
        return False
    if co is None:
        n_v = len(mesh.vertices)
        co = np.empty(n_v * 3, dtype=np.float32)
        mesh.vertices.foreach_get('co', co)
        co = co.reshape(n_v, 3)

    pivot = _compute_pivot_local(co, pivot_mode=pivot_mode)
    if float(np.linalg.norm(pivot)) < 1e-3:
        return False

    co_shifted = co - pivot
    mesh.vertices.foreach_set('co', co_shifted.ravel())
    mesh.update()
    obj.matrix_basis = obj.matrix_basis @ mathutils.Matrix.Translation(mathutils.Vector(pivot.tolist()))
    return True


def _find_spatial_polygon_clusters(co, loop_v, poly_start, poly_total, cluster_gap=1.5):
    """Find connected polygon islands and merge islands whose AABBs are within cluster_gap meters.

    Returns (num_clusters, poly_cluster_ids_array) where poly_cluster_ids has shape (n_polys,).
    """
    n_verts = len(co)
    n_polys = len(poly_start)

    # 1. Union-Find on vertices via polygon connectivity (path halving)
    parent = list(range(n_verts))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    lv_list = loop_v.tolist()
    ps_list = poly_start.tolist()
    pt_list = poly_total.tolist()

    for i in range(n_polys):
        s = ps_list[i]
        t = pt_list[i]
        if t < 2:
            continue
        r0 = find(lv_list[s])
        for k in range(1, t):
            rk = find(lv_list[s + k])
            if rk != r0:
                if rk < r0:
                    parent[r0] = rk
                    r0 = rk
                else:
                    parent[rk] = r0

    # Compress roots for vertices actually referenced by polygons
    poly_roots = [find(lv_list[ps_list[i]]) for i in range(n_polys)]
    root_to_island = {}
    poly_island = np.empty(n_polys, dtype=np.int32)
    for i, r in enumerate(poly_roots):
        isl = root_to_island.get(r)
        if isl is None:
            isl = len(root_to_island)
            root_to_island[r] = isl
        poly_island[i] = isl

    n_islands = len(root_to_island)
    if n_islands <= 1:
        return 1, poly_island

    # 2. Compute AABB per topological island using vectorized NumPy
    vert_island = np.full(n_verts, -1, dtype=np.int32)
    # Assign island id to every vertex referenced in loops
    # Expand poly_island across loops
    if np.all(poly_total == 3):
        loop_isl = np.repeat(poly_island, 3)
    else:
        loop_isl = np.repeat(poly_island, poly_total)
    vert_island[loop_v] = loop_isl

    used_mask = vert_island >= 0
    used_isl = vert_island[used_mask]
    used_co = co[used_mask]

    isl_min = np.full((n_islands, 3), np.inf, dtype=np.float32)
    isl_max = np.full((n_islands, 3), -np.inf, dtype=np.float32)
    np.minimum.at(isl_min, used_isl, used_co)
    np.maximum.at(isl_max, used_isl, used_co)

    # 3. Sweep-and-Prune spatial clustering on expanded AABBs (handles any object size cleanly)
    half_gap = max(0.0, float(cluster_gap) * 0.5)
    exp_min = isl_min - half_gap
    exp_max = isl_max + half_gap

    order = np.argsort(exp_min[:, 0]).tolist()
    min_x = exp_min[:, 0].tolist()
    max_x = exp_max[:, 0].tolist()
    min_y = exp_min[:, 1].tolist()
    max_y = exp_max[:, 1].tolist()
    min_z = exp_min[:, 2].tolist()
    max_z = exp_max[:, 2].tolist()

    c_parent = list(range(n_islands))

    def c_find(x):
        while c_parent[x] != x:
            c_parent[x] = c_parent[c_parent[x]]
            x = c_parent[x]
        return x

    for idx_a in range(n_islands):
        ia = order[idx_a]
        ax1 = max_x[ia]
        ay0 = min_y[ia]
        ay1 = max_y[ia]
        az0 = min_z[ia]
        az1 = max_z[ia]
        for idx_b in range(idx_a + 1, n_islands):
            ib = order[idx_b]
            if min_x[ib] > ax1:
                break
            if max_y[ib] >= ay0 and min_y[ib] <= ay1 and max_z[ib] >= az0 and min_z[ib] <= az1:
                ra = c_find(ia)
                rb = c_find(ib)
                if ra != rb:
                    if rb < ra:
                        c_parent[ra] = rb
                    else:
                        c_parent[rb] = ra

    # Remap islands -> compact cluster IDs 0..K-1
    isl_to_cluster = np.empty(n_islands, dtype=np.int32)
    c_map = {}
    for isl in range(n_islands):
        r = c_find(isl)
        cid = c_map.get(r)
        if cid is None:
            cid = len(c_map)
            c_map[r] = cid
        isl_to_cluster[isl] = cid

    n_clusters = len(c_map)
    if n_clusters <= 1:
        return 1, np.zeros(n_polys, dtype=np.int32)

    return n_clusters, isl_to_cluster[poly_island]


def _extract_mesh_attributes(mesh, n_verts, n_loops, n_polys):
    """Read UVs, color attributes, smooth flags, and material indices once from source mesh."""
    poly_mat = np.empty(n_polys, dtype=np.int32)
    mesh.polygons.foreach_get('material_index', poly_mat)

    poly_smooth = np.empty(n_polys, dtype=bool)
    mesh.polygons.foreach_get('use_smooth', poly_smooth)

    uv_layers = []
    for uv_layer in mesh.uv_layers:
        arr = np.empty(n_loops * 2, dtype=np.float32)
        uv_layer.data.foreach_get('uv', arr)
        uv_layers.append((uv_layer.name, uv_layer.active_render, arr.reshape(n_loops, 2)))

    color_attrs = []
    if hasattr(mesh, 'color_attributes'):
        for attr in mesh.color_attributes:
            if attr.domain not in ('POINT', 'CORNER'):
                continue
            count = n_verts if attr.domain == 'POINT' else n_loops
            arr = np.empty(count * 4, dtype=np.float32)
            try:
                attr.data.foreach_get('color', arr)
                color_attrs.append((attr.name, attr.data_type, attr.domain, arr.reshape(count, 4)))
            except Exception:
                pass

    return poly_mat, poly_smooth, uv_layers, color_attrs


def _build_cluster_mesh(
    name,
    co,
    loop_v,
    poly_start,
    poly_total,
    all_tris,
    p_indices,
    orig_mats,
    poly_mat,
    poly_smooth,
    uv_layers,
    color_attrs,
    pivot_mode='BOTTOM_CENTER',
):
    """Build a new Blender Mesh datablock for a single spatial cluster, centered at its proper pivot."""
    n_cp = len(p_indices)
    if all_tris:
        starts = poly_start[p_indices]
        c_loops = np.stack((starts, starts + 1, starts + 2), axis=1).ravel()
        c_poly_totals = np.full(n_cp, 3, dtype=np.int32)
        c_poly_starts = np.arange(0, n_cp * 3, 3, dtype=np.int32)
    else:
        c_poly_totals = poly_total[p_indices]
        c_poly_starts = np.empty(n_cp, dtype=np.int32)
        c_poly_starts[0] = 0
        if n_cp > 1:
            np.cumsum(c_poly_totals[:-1], out=c_poly_starts[1:])
        c_loops = np.concatenate([
            np.arange(poly_start[p], poly_start[p] + poly_total[p], dtype=np.int32)
            for p in p_indices.tolist()
        ])

    orig_lv = loop_v[c_loops]
    unique_v, new_lv = np.unique(orig_lv, return_inverse=True)
    c_co = co[unique_v]

    pivot_local = _compute_pivot_local(c_co, pivot_mode=pivot_mode)
    c_co_shifted = c_co - pivot_local

    new_mesh = bpy.data.meshes.new(name)
    new_mesh.vertices.add(len(unique_v))
    new_mesh.vertices.foreach_set('co', c_co_shifted.ravel())

    new_mesh.loops.add(len(c_loops))
    new_mesh.loops.foreach_set('vertex_index', new_lv.astype(np.int32))

    new_mesh.polygons.add(n_cp)
    new_mesh.polygons.foreach_set('loop_start', c_poly_starts)
    new_mesh.polygons.foreach_set('loop_total', c_poly_totals)
    new_mesh.polygons.foreach_set('use_smooth', poly_smooth[p_indices])

    # Materials: only attach materials used by this cluster
    if orig_mats:
        c_mat_idx = poly_mat[p_indices]
        used_m, remapped_m = np.unique(c_mat_idx, return_inverse=True)
        for mi in used_m.tolist():
            mat = orig_mats[mi] if 0 <= mi < len(orig_mats) else None
            new_mesh.materials.append(mat)
        new_mesh.polygons.foreach_set('material_index', remapped_m.astype(np.int32))

    for uv_name, active_render, uv_arr in uv_layers:
        uv_layer = new_mesh.uv_layers.new(name=uv_name)
        if uv_layer is not None:
            uv_layer.data.foreach_set('uv', uv_arr[c_loops].ravel())
            if active_render:
                uv_layer.active_render = True

    if color_attrs and hasattr(new_mesh, 'color_attributes'):
        for attr_name, data_type, domain, arr in color_attrs:
            try:
                ca = new_mesh.color_attributes.new(name=attr_name, type=data_type, domain=domain)
                sliced = arr[unique_v] if domain == 'POINT' else arr[c_loops]
                ca.data.foreach_set('color', sliced.ravel())
            except Exception:
                pass

    new_mesh.update(calc_edges=True)
    return new_mesh, pivot_local


def split_and_fix_single_object(obj, cluster_gap=1.5, pivot_mode='BOTTOM_CENTER', max_clusters=256):
    """Split a combined level mesh into spatially separate objects and center each pivot.

    Returns (created_new_objects_count, pivot_fixed_bool).
    """
    if not is_splittable_level_mesh(obj):
        return 0, False

    mesh = obj.data
    n_verts = len(mesh.vertices)
    n_loops = len(mesh.loops)
    n_polys = len(mesh.polygons)

    co = np.empty(n_verts * 3, dtype=np.float32)
    mesh.vertices.foreach_get('co', co)
    co = co.reshape(n_verts, 3)

    # Never split terrain meshes into pieces — only fix pivot if needed (keep terrain intact)
    if _is_terrain_object(obj):
        fixed = _fix_single_object_pivot(obj, co=co, pivot_mode=pivot_mode)
        return 0, fixed

    # Fast path: if entire mesh AABB is already compact, no split is possible
    bb_size = co.max(axis=0) - co.min(axis=0)
    if float(bb_size.max()) <= max(float(cluster_gap) * 2.0, 3.0):
        fixed = _fix_single_object_pivot(obj, co=co, pivot_mode=pivot_mode)
        return 0, fixed

    loop_v = np.empty(n_loops, dtype=np.int32)
    mesh.loops.foreach_get('vertex_index', loop_v)
    poly_start = np.empty(n_polys, dtype=np.int32)
    mesh.polygons.foreach_get('loop_start', poly_start)
    poly_total = np.empty(n_polys, dtype=np.int32)
    mesh.polygons.foreach_get('loop_total', poly_total)

    n_clusters, poly_clusters = _find_spatial_polygon_clusters(
        co, loop_v, poly_start, poly_total, cluster_gap=cluster_gap,
    )

    if n_clusters <= 1 or n_clusters > max_clusters:
        fixed = _fix_single_object_pivot(obj, co=co, pivot_mode=pivot_mode)
        return 0, fixed

    # Extract shared attributes once for linear-time slicing
    all_tris = bool(np.all(poly_total == 3))
    poly_mat, poly_smooth, uv_layers, color_attrs = _extract_mesh_attributes(
        mesh, n_verts, n_loops, n_polys,
    )
    orig_mats = list(mesh.materials)
    orig_name = obj.name
    orig_mesh_name = mesh.name
    orig_basis = obj.matrix_basis.copy()
    orig_parent = obj.parent
    orig_parent_inv = obj.matrix_parent_inverse.copy()
    orig_cols = list(obj.users_collection)

    # Group polygon indices per cluster in O(n_polys log n_polys)
    sort_idx = np.argsort(poly_clusters, kind='stable')
    sorted_c = poly_clusters[sort_idx]
    _, split_starts = np.unique(sorted_c, return_index=True)
    cluster_poly_groups = np.split(sort_idx, split_starts[1:])

    created_count = 0
    old_mesh = mesh

    for k, p_indices in enumerate(cluster_poly_groups):
        if len(p_indices) == 0:
            continue
        sub_mesh, pivot_local = _build_cluster_mesh(
            f'{orig_mesh_name}_p{k:02d}',
            co,
            loop_v,
            poly_start,
            poly_total,
            all_tris,
            p_indices,
            orig_mats,
            poly_mat,
            poly_smooth,
            uv_layers,
            color_attrs,
            pivot_mode=pivot_mode,
        )
        new_basis = orig_basis @ mathutils.Matrix.Translation(mathutils.Vector(pivot_local.tolist()))

        if k == 0:
            obj.data = sub_mesh
            obj.matrix_basis = new_basis
        else:
            new_obj = bpy.data.objects.new(f'{orig_name}_p{k:02d}', sub_mesh)
            for col in orig_cols:
                col.objects.link(new_obj)
            if orig_parent is not None:
                new_obj.parent = orig_parent
                new_obj.matrix_parent_inverse = orig_parent_inv
            new_obj.matrix_basis = new_basis
            created_count += 1

    if old_mesh.users == 0:
        bpy.data.meshes.remove(old_mesh)

    return created_count, True


def split_and_fix_pivots_steps(
    objects,
    cluster_gap=1.5,
    pivot_mode='BOTTOM_CENTER',
    max_clusters=256,
    step_budget_sec=0.06,
    progress_start=0.0,
    progress_end=1.0,
    label_prefix='Splitting meshes',
):
    """Progressive generator for splitting combined meshes & fixing pivots with live progress bar."""
    candidates = [o for o in objects if is_splittable_level_mesh(o)]
    total = len(candidates)
    stats = {'scanned': total, 'split_sources': 0, 'created': 0, 'pivots_fixed': 0}

    if total == 0:
        return stats

    t_tick = time.perf_counter()
    span = progress_end - progress_start

    for idx, obj in enumerate(candidates, 1):
        # Object might have been removed externally
        try:
            _ = obj.name
        except ReferenceError:
            continue

        created, fixed = split_and_fix_single_object(
            obj,
            cluster_gap=cluster_gap,
            pivot_mode=pivot_mode,
            max_clusters=max_clusters,
        )
        if created > 0:
            stats['split_sources'] += 1
            stats['created'] += created
        if fixed:
            stats['pivots_fixed'] += 1

        if idx == total or (idx % 8 == 0 and (time.perf_counter() - t_tick) >= step_budget_sec):
            frac = progress_start + span * (idx / total)
            yield (
                frac,
                f'{label_prefix}: {idx}/{total} (+{stats["created"]} parts, {stats["pivots_fixed"]} pivots)',
            )
            t_tick = time.perf_counter()

    return stats


# ==============================================================================
# Part 2: Camera Frustum Culling
# ==============================================================================

def _make_inward_plane(point, normal, inside_point):
    n = normal.normalized()
    if n.dot(inside_point - point) < 0.0:
        n = -n
    return (n, -n.dot(point))


def get_camera_frustum_planes(scene, cam_obj, max_distance=0.0):
    """Return 6 inward-facing world-space frustum planes [(normal, d), ...] for cam_obj."""
    mw = cam_obj.matrix_world
    cam_data = cam_obj.data
    cam_pos = mw.translation.copy()
    cam_fwd = (mw.to_3x3() @ mathutils.Vector((0.0, 0.0, -1.0))).normalized()

    near_dist = max(0.001, float(cam_data.clip_start))
    far_dist = float(cam_data.clip_end)
    if max_distance and max_distance > near_dist:
        far_dist = min(far_dist, float(max_distance))

    mid_dist = near_dist + 0.5 * max(0.1, min(far_dist - near_dist, 10.0))
    inside_pt = cam_pos + cam_fwd * mid_dist

    corners_world = [mw @ c for c in cam_data.view_frame(scene=scene)]

    planes = [
        _make_inward_plane(cam_pos + cam_fwd * near_dist, cam_fwd, inside_pt),
        _make_inward_plane(cam_pos + cam_fwd * far_dist, -cam_fwd, inside_pt),
    ]

    if cam_data.type == 'ORTHO':
        for i in range(4):
            c0 = corners_world[i]
            c1 = corners_world[(i + 1) % 4]
            n = (c1 - c0).cross(cam_fwd)
            if n.length_squared > 1e-10:
                planes.append(_make_inward_plane(c0, n, inside_pt))
    else:
        for i in range(4):
            c0 = corners_world[i]
            c1 = corners_world[(i + 1) % 4]
            n = (c0 - cam_pos).cross(c1 - cam_pos)
            if n.length_squared > 1e-10:
                planes.append(_make_inward_plane(cam_pos, n, inside_pt))

    return planes


def _object_intersects_frustum(obj, planes, margin=2.0):
    """Conservative AABB-vs-Frustum test using all 8 world-space bounding box corners."""
    if obj.type == 'LIGHT':
        if obj.data and obj.data.type == 'SUN':
            return True
        pos = obj.matrix_world.translation
        rad = max(4.0, float(getattr(obj.data, 'cutoff_distance', 12.0))) + margin
        for n, d in planes:
            if n.dot(pos) + d < -rad:
                return False
        return True

    mw = obj.matrix_world
    bb = obj.bound_box
    corners = [mw @ mathutils.Vector(c) for c in bb]
    neg_margin = -float(margin)

    for n, d in planes:
        if all(n.dot(c) + d < neg_margin for c in corners):
            return False
    return True


def restore_all_culled(scene):
    """Restore visibility of all objects previously hidden by LAS Camera Culling."""
    global _CULLING_IN_PROGRESS
    _CULLING_IN_PROGRESS = True
    restored = 0
    try:
        for obj in scene.objects:
            if obj.get(CULLED_PROP):
                obj.hide_viewport = False
                obj.hide_render = False
                del obj[CULLED_PROP]
                restored += 1
        _LAST_CAM_SIG.pop(scene.name, None)
    finally:
        _CULLING_IN_PROGRESS = False
    return restored


def apply_camera_culling(
    scene,
    cam_obj=None,
    margin=2.0,
    max_distance=0.0,
    cull_render=True,
    keep_characters=True,
    keep_terrain=True,
    cull_lights=False,
):
    """Hide all level objects outside the active camera frustum; show objects inside."""
    global _CULLING_IN_PROGRESS
    if cam_obj is None:
        cam_obj = scene.camera
    if cam_obj is None or cam_obj.type != 'CAMERA':
        return None

    _CULLING_IN_PROGRESS = True
    visible_cnt = 0
    culled_cnt = 0
    try:
        planes = get_camera_frustum_planes(scene, cam_obj, max_distance=max_distance)
        allowed_types = {'MESH', 'CURVE', 'SURFACE', 'FONT'}
        if cull_lights:
            allowed_types.add('LIGHT')

        for obj in scene.objects:
            if obj == cam_obj or obj.type not in allowed_types:
                continue

            was_culled = bool(obj.get(CULLED_PROP, False))

            # Respect user's manual hide_viewport: never touch objects hidden manually before culling
            if obj.hide_viewport and not was_culled:
                continue

            # Exclusions
            protected = False
            if keep_characters and _is_character_or_fx_object(obj):
                protected = True
            elif keep_terrain and _is_terrain_object(obj):
                protected = True

            if protected:
                if was_culled:
                    obj.hide_viewport = False
                    obj.hide_render = False
                    del obj[CULLED_PROP]
                visible_cnt += 1
                continue

            in_view = _object_intersects_frustum(obj, planes, margin=margin)
            if in_view:
                if was_culled:
                    obj.hide_viewport = False
                    obj.hide_render = False
                    del obj[CULLED_PROP]
                visible_cnt += 1
            else:
                obj[CULLED_PROP] = True
                if not obj.hide_viewport:
                    obj.hide_viewport = True
                if cull_render:
                    if not obj.hide_render:
                        obj.hide_render = True
                elif obj.hide_render:
                    obj.hide_render = False
                culled_cnt += 1
    finally:
        _CULLING_IN_PROGRESS = False

    return {'visible': visible_cnt, 'culled': culled_cnt}


def _compute_cam_sig(scene, cam_obj, settings):
    mw = cam_obj.matrix_world
    cd = cam_obj.data
    return (
        cam_obj.name,
        tuple(round(mw[r][c], 3) for r in range(4) for c in range(4)),
        round(float(cd.lens), 2),
        round(float(cd.ortho_scale), 2),
        round(float(cd.clip_start), 3),
        round(float(cd.clip_end), 1),
        round(float(settings.cull_margin), 2),
        round(float(settings.cull_max_distance), 1),
        bool(settings.cull_affect_render),
        bool(settings.cull_keep_characters),
        bool(settings.cull_keep_terrain),
        bool(settings.cull_lights),
    )


@persistent
def _live_cull_handler(scene, depsgraph=None):
    if _CULLING_IN_PROGRESS or scene is None:
        return
    settings = getattr(scene, 'las_settings', None)
    if settings is None or not settings.cull_enabled or not settings.cull_live_update:
        return
    cam_obj = scene.camera
    if cam_obj is None or cam_obj.type != 'CAMERA':
        return

    sig = _compute_cam_sig(scene, cam_obj, settings)
    if _LAST_CAM_SIG.get(scene.name) == sig:
        return
    _LAST_CAM_SIG[scene.name] = sig

    res = apply_camera_culling(
        scene,
        cam_obj=cam_obj,
        margin=settings.cull_margin,
        max_distance=settings.cull_max_distance,
        cull_render=settings.cull_affect_render,
        keep_characters=settings.cull_keep_characters,
        keep_terrain=settings.cull_keep_terrain,
        cull_lights=settings.cull_lights,
    )
    if res is not None:
        total = max(1, res['visible'] + res['culled'])
        pct = int(round(100.0 * res['culled'] / total))
        settings.cull_stats_summary = f'Visible: {res["visible"]} | Culled: {res["culled"]} ({pct}%)'


def register():
    if _live_cull_handler not in bpy.app.handlers.frame_change_post:
        bpy.app.handlers.frame_change_post.append(_live_cull_handler)
    if _live_cull_handler not in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.append(_live_cull_handler)


def unregister():
    if _live_cull_handler in bpy.app.handlers.frame_change_post:
        bpy.app.handlers.frame_change_post.remove(_live_cull_handler)
    if _live_cull_handler in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(_live_cull_handler)
    _LAST_CAM_SIG.clear()
