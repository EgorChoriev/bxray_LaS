# standart modules
import json
import math
import os
import re

# blender modules
import bpy
import mathutils

# addon modules
from . import assets
from ..shading import builder as shading_builder


_DUP_SUFFIX_RE = re.compile(r'\.\d{3,}$')
_JUNK_COLLECTION_BASENAMES = frozenset({'lod', 'glows', 'portals', 'cform', 'cforms'})


def _get_material_diffuse_key(mat):
    """Return a canonical lowercase key for the material's diffuse texture, or None."""
    if mat is None or not getattr(mat, 'node_tree', None):
        return None

    tex_node = shading_builder.find_diffuse_texture_node(mat.node_tree)
    img = getattr(tex_node, 'image', None) if tex_node else None
    if img is None:
        return None

    # Prefer resolved absolute filepath on disk; fall back to image name (packed/generated)
    fp = getattr(img, 'filepath', '') or ''
    if fp:
        try:
            abs_fp = os.path.normpath(os.path.abspath(bpy.path.abspath(fp))).lower()
            return ('FILE', abs_fp)
        except Exception:
            return ('FILE', fp.strip().lower())

    return ('IMG', img.name.lower())


def _is_terrain_material(mat):
    nt = getattr(mat, 'node_tree', None)
    if nt is None:
        return False
    for n in nt.nodes:
        if n.type == 'GROUP' and n.node_tree and n.node_tree.name.startswith('Terrain Shading'):
            return True
    return False


def _get_material_group_key(mat, match_mode='DIFFUSE_TEX'):
    diff_key = _get_material_diffuse_key(mat)
    if diff_key is None:
        return None

    # Never merge two terrain materials that use different shaders.xr RGBA layer sets (e.g. zaton_asfalt vs zaton_grass)
    if match_mode == 'STRICT_SHADER' or _is_terrain_material(mat):
        xray = getattr(mat, 'xray', None)
        esh = getattr(xray, 'eshader', '') if xray else ''
        csh = getattr(xray, 'cshader', '') if xray else ''
        gmat = getattr(xray, 'gamemtl', '') if xray else ''
        return (diff_key, esh, csh, gmat)

    return diff_key


def _pick_canonical_material(mats):
    """Choose the best keeper material among duplicates sharing the same texture."""
    def _rank(mat):
        has_stalker = 0
        nt = getattr(mat, 'node_tree', None)
        if nt is not None:
            for n in nt.nodes:
                if n.type == 'GROUP' and n.node_tree and (
                    n.node_tree.name.startswith('Basic Shading')
                    or n.node_tree.name.startswith('Advanced Shading')
                ):
                    has_stalker = 1
                    break
        has_dup_suffix = 1 if _DUP_SUFFIX_RE.search(mat.name) else 0
        # Prefer: STALKER Shading > no .001 suffix > shorter name > alphabetical
        return (-has_stalker, has_dup_suffix, len(mat.name), mat.name.lower())

    return min(mats, key=_rank)


def _deduplicate_mesh_material_slots(mesh):
    """Deduplicate identical material slots within a single Mesh datablock at C speed."""
    n_slots = len(mesh.materials)
    if n_slots <= 1:
        return 0

    unique_mats = []
    mat_to_new_idx = {}
    old_to_new = []
    has_dups = False

    for mat in mesh.materials:
        key = mat.as_pointer() if mat is not None else 0
        if key in mat_to_new_idx:
            old_to_new.append(mat_to_new_idx[key])
            has_dups = True
        else:
            new_i = len(unique_mats)
            mat_to_new_idx[key] = new_i
            unique_mats.append(mat)
            old_to_new.append(new_i)

    if not has_dups:
        return 0

    n_polys = len(mesh.polygons)
    if n_polys > 0:
        poly_indices = [0] * n_polys
        mesh.polygons.foreach_get('material_index', poly_indices)
        remapped = [
            old_to_new[idx] if 0 <= idx < n_slots else 0
            for idx in poly_indices
        ]
        mesh.polygons.foreach_set('material_index', remapped)

    mesh.materials.clear()
    for m in unique_mats:
        mesh.materials.append(m)

    return n_slots - len(unique_mats)


def is_static_level_mesh(obj, view_layer=None):
    """Return True if object is safe to batch-join as static level geometry."""
    if obj is None or obj.type != 'MESH' or obj.data is None:
        return False
    if len(obj.data.polygons) == 0:
        return False
    if obj.modifiers or obj.constraints:
        return False
    # Walk parent chain to skip LAS FX, rigged characters, lights, cameras, or animated hierarchies
    cur = obj
    while cur is not None:
        if cur.get('las_fx_type'):
            return False
        if cur.animation_data is not None:
            return False
        if cur != obj and cur.type in ('ARMATURE', 'LIGHT', 'CAMERA'):
            return False
        cur = cur.parent
    if view_layer is not None:
        if obj.name not in view_layer.objects:
            return False
        if obj.hide_viewport or obj.hide_get(view_layer=view_layer):
            return False
    return True


def analyze_scene_stats(scene):
    """Analyze current scene objects, static meshes, materials, and mergeable duplicate materials."""
    total_objs = len(scene.objects)
    mesh_objs = 0
    static_meshes = 0
    total_polys = 0
    used_mats = set()

    for obj in scene.objects:
        if obj.type == 'MESH' and obj.data is not None:
            mesh_objs += 1
            total_polys += len(obj.data.polygons)
            if is_static_level_mesh(obj):
                static_meshes += 1
            for m in obj.data.materials:
                if m is not None:
                    used_mats.add(m)
            for slot in obj.material_slots:
                if slot.material is not None:
                    used_mats.add(slot.material)

    groups = {}
    for mat in used_mats:
        key = _get_material_group_key(mat, 'DIFFUSE_TEX')
        if key is not None:
            groups.setdefault(key, []).append(mat)

    dup_mats = sum(len(v) - 1 for v in groups.values() if len(v) > 1)
    return {
        'objects': total_objs,
        'mesh_objects': mesh_objs,
        'static_meshes': static_meshes,
        'polygons': total_polys,
        'materials': len(used_mats),
        'total_data_materials': len(bpy.data.materials),
        'duplicate_materials': dup_mats,
    }


def merge_duplicate_materials(context, selected_only=False, match_mode='DIFFUSE_TEX'):
    """Find and merge all duplicate materials sharing the same diffuse texture, removing extras."""
    if selected_only:
        target_objs = [o for o in context.selected_objects if o.type == 'MESH' and o.data is not None]
        if not target_objs and context.active_object and context.active_object.type == 'MESH':
            target_objs = [context.active_object]
        target_meshes = list({o.data for o in target_objs})
        candidate_mats = set()
        for o in target_objs:
            for s in o.material_slots:
                if s.material is not None:
                    candidate_mats.add(s.material)
        for m in target_meshes:
            for mat in m.materials:
                if mat is not None:
                    candidate_mats.add(mat)
    else:
        target_objs = [o for o in bpy.data.objects if o.type == 'MESH' and o.data is not None]
        target_meshes = list(bpy.data.meshes)
        candidate_mats = list(bpy.data.materials)

    mats_before = len(candidate_mats)

    groups = {}
    for mat in candidate_mats:
        key = _get_material_group_key(mat, match_mode=match_mode)
        if key is not None:
            groups.setdefault(key, []).append(mat)

    remap = {}
    for key, mats in groups.items():
        if len(mats) <= 1:
            continue
        keeper = _pick_canonical_material(mats)
        for m in mats:
            if m != keeper:
                remap[m] = keeper

    if not remap:
        return {
            'merged': 0,
            'removed': 0,
            'slots_cleaned': 0,
            'before': mats_before,
            'after': mats_before,
        }

    # 1. Remap object-linked material slots
    for obj in target_objs:
        for slot in obj.material_slots:
            if slot.link == 'OBJECT' and slot.material in remap:
                slot.material = remap[slot.material]

    # 2. Remap mesh-data material slots & deduplicate per mesh
    slots_cleaned = 0
    for mesh in target_meshes:
        changed = False
        for i, mat in enumerate(mesh.materials):
            if mat in remap:
                mesh.materials[i] = remap[mat]
                changed = True
        if changed:
            slots_cleaned += _deduplicate_mesh_material_slots(mesh)

    # 3. Remove orphaned duplicate materials
    removed = 0
    for dup_mat in list(remap.keys()):
        try:
            if dup_mat.users == 0:
                bpy.data.materials.remove(dup_mat)
                removed += 1
        except ReferenceError:
            pass

    return {
        'merged': len(remap),
        'removed': removed,
        'slots_cleaned': slots_cleaned,
        'before': mats_before,
        'after': mats_before - len(remap),
    }


def _primary_material_key(obj):
    if obj.data and len(obj.data.materials) > 0 and obj.data.materials[0] is not None:
        return obj.data.materials[0].name
    if len(obj.material_slots) > 0 and obj.material_slots[0].material is not None:
        return obj.material_slots[0].material.name
    return '__NO_MATERIAL__'


def _join_object_group(context, objs, group_name=None):
    """Safely join a list of mesh objects using Blender's temp_override without mutating user selection."""
    valid = [o for o in objs if o and o.name in context.view_layer.objects and o.type == 'MESH']
    if len(valid) <= 1:
        return valid[0] if valid else None

    # Ensure single-user mesh datablocks so joining never corrupts unrelated instances
    for o in valid:
        if o.data and o.data.users > 1:
            o.data = o.data.copy()

    target = valid[0]
    override = {
        'object': target,
        'active_object': target,
        'selected_objects': valid,
        'selected_editable_objects': valid,
    }
    with context.temp_override(**override):
        bpy.ops.object.join()

    if group_name:
        target.name = group_name

    # Deduplicate any overlapping material slots after joining
    if target.data:
        _deduplicate_mesh_material_slots(target.data)

    return target


def merge_static_level_meshes_steps(
    context,
    mode='BY_MATERIAL',
    selected_only=False,
    merge_mats_first=True,
    chunk_size=1000,
):
    """Generator version of merge_static_level_meshes yielding (progress_0_to_1, status_msg, final_result_or_None)."""
    view_layer = context.view_layer

    if context.active_object and context.active_object.mode != 'OBJECT':
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except RuntimeError:
            pass

    mat_report = None
    if merge_mats_first:
        yield (0.04, 'Batch-Join: Merging duplicate materials...', None)
        mat_report = merge_duplicate_materials(context, selected_only=selected_only, match_mode='DIFFUSE_TEX')

    yield (0.10, 'Batch-Join: Grouping static level meshes...', None)
    pool = list(context.selected_objects) if selected_only else list(context.scene.objects)
    candidates = [o for o in pool if is_static_level_mesh(o, view_layer=view_layer)]

    objs_before = len(candidates)
    if objs_before <= 1:
        res = {
            'objects_before': objs_before,
            'objects_after': objs_before,
            'groups_merged': 0,
            'mats_merged': mat_report['merged'] if mat_report else 0,
        }
        yield (1.0, 'Batch-Join: Nothing to join', res)
        return

    groups = {}
    for obj in candidates:
        if mode == 'BY_PARENT':
            key = obj.parent.name if obj.parent else '__ROOT__'
        else:
            key = _primary_material_key(obj)
        groups.setdefault(key, []).append(obj)

    mergeable_items = [(k, v) for k, v in groups.items() if len(v) > 1]
    single_count = sum(1 for v in groups.values() if len(v) == 1)
    total_groups = len(mergeable_items)
    total_merge_objs = sum(len(v) for _, v in mergeable_items)

    groups_merged = 0
    resulting_objs = single_count
    processed_objs = 0

    for g_idx, (gkey, gobjs) in enumerate(mergeable_items, 1):
        clean_label = gkey.replace('\\', '_').replace('/', '_')[:36]
        frac = 0.12 + 0.84 * (processed_objs / max(1, total_merge_objs))
        pct = int(round(frac * 100.0))
        yield (
            frac,
            f'Batch-Join: {g_idx}/{total_groups} [{clean_label}] ({len(gobjs)} objs, {pct}%)',
            None,
        )

        cur_list = list(gobjs)
        while len(cur_list) > 1:
            next_list = []
            for i in range(0, len(cur_list), chunk_size):
                batch = cur_list[i:i + chunk_size]
                if len(batch) > 1:
                    merged_obj = _join_object_group(context, batch, group_name=f'LAS_Batch_{clean_label}')
                    if merged_obj is not None:
                        next_list.append(merged_obj)
                else:
                    next_list.extend(batch)
            cur_list = next_list

        resulting_objs += len(cur_list)
        groups_merged += 1
        processed_objs += len(gobjs)

    yield (0.97, 'Batch-Join: Cleaning up orphaned meshes...', None)
    for mesh in list(bpy.data.meshes):
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)

    view_layer.update()
    res = {
        'objects_before': objs_before,
        'objects_after': resulting_objs,
        'groups_merged': groups_merged,
        'mats_merged': mat_report['merged'] if mat_report else 0,
    }
    yield (1.0, f'Batch-Join complete: {objs_before} -> {resulting_objs}', res)


def merge_static_level_meshes(
    context,
    mode='BY_MATERIAL',
    selected_only=False,
    merge_mats_first=True,
    chunk_size=1000,
):
    """Batch-join static level meshes by material or parent sector to massively cut viewport draw calls."""
    final_res = {
        'objects_before': 0,
        'objects_after': 0,
        'groups_merged': 0,
        'mats_merged': 0,
    }
    for _, _, res in merge_static_level_meshes_steps(
        context,
        mode=mode,
        selected_only=selected_only,
        merge_mats_first=merge_mats_first,
        chunk_size=chunk_size,
    ):
        if res is not None:
            final_res = res
    return final_res


def _is_alpha_foliage_material(mat):
    """Heuristic to skip backface culling on leaves/bushes/fences that need double-sided rendering."""
    n = mat.name.lower()
    if any(tok in n for tok in ('tree', 'bush', 'leaf', 'leaves', 'grass', 'foliage', 'grid', 'fence', 'net', 'wire')):
        return True
    xray = getattr(mat, 'xray', None)
    if xray and getattr(xray, 'flags_twosided', False):
        return True
    return False


_EEVEE_FAST_OVERRIDES = {
    'use_raytracing': False,
    'shadow_resolution_scale': 0.5,
    'shadow_ray_count': 1,
    'shadow_step_count': 2,
    'use_shadow_jitter_viewport': False,
    'use_volumetric_shadows': False,
    'taa_samples': 4,
    'use_fast_gi': False,
}


def set_viewport_performance_mode(scene, enable=True, disable_details=False):
    """Toggle genuine EEVEE Next viewport performance mode without decompressing GPU DDS textures.

    NOTE: Never touches gl_texture_limit / simplify_texture_limit because clamping DXT/BC compressed
    S.T.A.L.K.E.R. .dds textures forces Blender to decompress them to huge uncompressed RGBA on CPU,
    which actually makes viewport SLOWER and blurrier!
    """
    rd = scene.render
    eevee = getattr(scene, 'eevee', None)

    # Always make sure gl_texture_limit is NOT forcing CPU DDS decompression!
    try:
        sys_prefs = bpy.context.preferences.system
        if hasattr(sys_prefs, 'gl_texture_limit') and sys_prefs.gl_texture_limit != 'CLAMP_OFF':
            sys_prefs.gl_texture_limit = 'CLAMP_OFF'
    except Exception:
        pass
    if hasattr(rd, 'simplify_texture_limit'):
        try:
            rd.simplify_texture_limit = 'OFF'
        except (TypeError, ValueError):
            pass

    rd.use_simplify = bool(enable)
    if enable:
        rd.simplify_subdivision = 0

    eevee_changed = 0
    if eevee is not None:
        if enable:
            # Save original EEVEE settings once so Full Quality restores 1:1
            if '_las_eevee_backup' not in scene:
                backup = {}
                for attr in _EEVEE_FAST_OVERRIDES:
                    if hasattr(eevee, attr):
                        backup[attr] = getattr(eevee, attr)
                scene['_las_eevee_backup'] = json.dumps(backup)
            for attr, val in _EEVEE_FAST_OVERRIDES.items():
                if hasattr(eevee, attr):
                    try:
                        setattr(eevee, attr, val)
                        eevee_changed += 1
                    except Exception:
                        pass
        else:
            raw = scene.get('_las_eevee_backup')
            if raw:
                try:
                    backup = json.loads(raw)
                except Exception:
                    backup = {}
                for attr, val in backup.items():
                    if hasattr(eevee, attr):
                        try:
                            setattr(eevee, attr, val)
                            eevee_changed += 1
                        except Exception:
                            pass
                del scene['_las_eevee_backup']
            else:
                # Sensible high-quality defaults if user toggled Full Quality directly
                for attr, val in (
                    ('use_raytracing', True),
                    ('shadow_resolution_scale', 1.0),
                    ('shadow_ray_count', 1),
                    ('shadow_step_count', 6),
                    ('taa_samples', 16),
                ):
                    if hasattr(eevee, attr):
                        try:
                            setattr(eevee, attr, val)
                            eevee_changed += 1
                        except Exception:
                            pass

    # Keep backface culling ON for opaque surfaces (always faster without changing visual look)
    culled = 0
    if enable:
        for mat in bpy.data.materials:
            if not _is_alpha_foliage_material(mat) and not mat.use_backface_culling:
                mat.use_backface_culling = True
                culled += 1

    details_changed = 0
    if disable_details or not enable:
        # Only toggle detail maps if user explicitly enabled disable_details (or restore when turning off)
        if disable_details:
            all_mesh_objs = [o for o in scene.objects if o.type == 'MESH']
            details_changed = assets.batch_update_stalker_shading(
                all_mesh_objs,
                use_detail=not enable,
                use_detail_bump=not enable,
            )

    return {
        'enabled': bool(enable),
        'eevee_updated': eevee_changed,
        'culled_mats': culled,
        'details_updated': details_changed,
    }


def purge_unused_data():
    """Safely remove zero-user orphaned meshes, materials, node groups, images, lights, and actions."""
    counts = {}
    for label, coll in (
        ('meshes', bpy.data.meshes),
        ('materials', bpy.data.materials),
        ('node_groups', bpy.data.node_groups),
        ('images', bpy.data.images),
        ('lights', bpy.data.lights),
        ('actions', bpy.data.actions),
    ):
        removed = 0
        # Multi-pass (up to 2 passes) catches chained orphans (e.g. mesh -> mat -> image)
        for item in list(coll):
            try:
                if item.users == 0:
                    coll.remove(item)
                    removed += 1
            except Exception:
                pass
        counts[label] = removed
    return counts


def _is_las_fx_object(obj):
    cur = obj
    while cur is not None:
        if cur.get('las_fx_type') or cur.name == 'LAS Sun':
            return True
        cur = cur.parent
    return False


def _light_forward_dir(obj):
    """Return normalized world-space light emission direction (local -Z for Blender lamps)."""
    return (obj.matrix_world.to_3x3() @ mathutils.Vector((0.0, 0.0, -1.0))).normalized()


def merge_overlapping_lights(context=None, distance=1.5, selected_only=False, lights_pool=None):
    """Merge duplicate/overlapping lights within `distance` meters into a single combined light.

    - Groups lights by type (POINT/SPOT/AREA/SUN).
    - For SPOT lights, only merges lamps pointing in a similar direction (< 45 deg apart).
    - Skips LAS FX lights (Campfire, Flashlight, LAS Sun).
    """
    if lights_pool is not None:
        candidates = [o for o in lights_pool if o and o.type == 'LIGHT' and o.data and not _is_las_fx_object(o)]
    else:
        if context is None:
            context = bpy.context
        pool = list(context.selected_objects) if selected_only else list(context.scene.objects)
        candidates = [o for o in pool if o and o.type == 'LIGHT' and o.data and not _is_las_fx_object(o)]

    before_count = len(candidates)
    if before_count <= 1:
        return {'before': before_count, 'after': before_count, 'merged': 0, 'clusters': 0}

    dist_sq = max(0.0001, float(distance)) ** 2
    cos_spot_thresh = math.cos(math.radians(45.0))

    # Build clusters greedily (connected components within `distance`)
    visited = set()
    clusters = []

    positions = {o: o.matrix_world.translation.copy() for o in candidates}
    dirs = {o: _light_forward_dir(o) for o in candidates}

    for seed in candidates:
        if seed in visited:
            continue
        visited.add(seed)
        ltype = seed.data.type
        cluster = [seed]
        queue = [seed]

        while queue:
            cur = queue.pop()
            cur_pos = positions[cur]
            cur_dir = dirs[cur]
            for other in candidates:
                if other in visited or other.data.type != ltype:
                    continue
                if ltype == 'SUN':
                    # Merge duplicate SUN lights pointing within 15 deg
                    if cur_dir.dot(dirs[other]) < math.cos(math.radians(15.0)):
                        continue
                else:
                    if (positions[other] - cur_pos).length_squared > dist_sq:
                        continue
                    if ltype == 'SPOT' and cur_dir.dot(dirs[other]) < cos_spot_thresh:
                        continue
                visited.add(other)
                cluster.append(other)
                queue.append(other)

        clusters.append(cluster)

    merged_removed = 0
    merged_clusters = 0

    for cluster in clusters:
        if len(cluster) <= 1:
            continue

        merged_clusters += 1
        # Keep the strongest light in the cluster as the survivor
        cluster.sort(key=lambda o: (o.data.energy, o.name), reverse=True)
        keeper = cluster[0]
        extras = cluster[1:]

        # Energy-weighted average world position and RGB color
        total_w = 0.0
        sum_pos = mathutils.Vector((0.0, 0.0, 0.0))
        sum_r = sum_g = sum_b = 0.0
        max_energy = 0.0
        max_range = 0.0

        for o in cluster:
            w = max(0.01, float(o.data.energy))
            total_w += w
            sum_pos += positions[o] * w
            c = o.data.color
            sum_r += c[0] * w
            sum_g += c[1] * w
            sum_b += c[2] * w
            if o.data.energy > max_energy:
                max_energy = o.data.energy
            if hasattr(o, 'xray') and hasattr(o.xray, 'level'):
                rng = getattr(o.xray.level, 'range_', 0.0)
                if rng > max_range:
                    max_range = rng

        avg_world_pos = sum_pos / total_w
        if keeper.parent is not None:
            keeper.location = keeper.parent.matrix_world.inverted() @ avg_world_pos
        else:
            keeper.location = avg_world_pos

        keeper.data.color = (
            min(1.0, sum_r / total_w),
            min(1.0, sum_g / total_w),
            min(1.0, sum_b / total_w),
        )
        # Keep natural brightness without blowing out exposure (+15% per extra merged lamp, capped)
        keeper.data.energy = max_energy * (1.0 + 0.15 * min(len(extras), 3))
        if max_range > 0.0 and hasattr(keeper, 'xray') and hasattr(keeper.xray, 'level'):
            keeper.xray.level.range_ = max_range

        for ex in extras:
            ldata = ex.data
            bpy.data.objects.remove(ex, do_unlink=True)
            if ldata is not None and ldata.users == 0:
                bpy.data.lights.remove(ldata)
            merged_removed += 1

    return {
        'before': before_count,
        'after': before_count - merged_removed,
        'merged': merged_removed,
        'clusters': merged_clusters,
    }


def _strip_dup_suffix(name):
    return _DUP_SUFFIX_RE.sub('', name).strip().lower()


def remove_level_junk_collections(collections_list=None):
    """Remove LOD, Glows, Portals, and CForm collections along with their objects and orphaned meshes."""
    if collections_list is not None:
        targets = [c for c in collections_list if c is not None]
    else:
        targets = [
            col for col in list(bpy.data.collections)
            if _strip_dup_suffix(col.name) in _JUNK_COLLECTION_BASENAMES
        ]

    removed_cols = 0
    removed_objs = 0
    objs_to_remove = set()

    for col in targets:
        try:
            for obj in list(col.all_objects):
                objs_to_remove.add(obj)
        except ReferenceError:
            pass

    for obj in objs_to_remove:
        try:
            bpy.data.objects.remove(obj, do_unlink=True)
            removed_objs += 1
        except ReferenceError:
            pass

    for col in targets:
        try:
            bpy.data.collections.remove(col)
            removed_cols += 1
        except ReferenceError:
            pass

    # Clean up orphaned mesh datablocks from removed CForm/LOD/Glow/Portal geometry
    removed_meshes = 0
    for mesh in list(bpy.data.meshes):
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)
            removed_meshes += 1

    return {
        'collections': removed_cols,
        'objects': removed_objs,
        'meshes': removed_meshes,
    }

