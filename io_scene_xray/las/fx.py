# standart modules
import os

# blender modules
import bpy
import mathutils

# addon modules
from .. import utils
from ..shading import compat


PARTICLES_OBJ_NAME = 'LAS_Ambient_Particles'
PARTICLES_GN_NAME = 'LAS Ambient Particles'

# Named shader nodes for live N-panel editing & fog color sync
NODE_PFX_TEX = 'LAS_Pfx_Tex'
NODE_PFX_TINT = 'LAS_Pfx_Tint'
NODE_PFX_OPACITY = 'LAS_Pfx_Opacity'
NODE_PFX_EMISSION = 'LAS_Pfx_Emission'

PARTICLE_PRESETS = (
    ('ZONE_HAZE', 'Zone Haze / Mist Clouds', 'Large drifting atmospheric vapor, mist & dust clouds (S.T.A.L.K.E.R. air haze)'),
    ('DUST_PUFFS', 'Wind-Blown Dust Clouds', 'Medium-large dusty air puffs drifting across open terrain'),
    ('SPORES', 'Airborne Spores / Specks', 'Floating organic dust specks & spores catching light'),
    ('LEAVES', 'Autumn Leaves / Debris', 'Tumbling 3D autumn leaves carried by Zone wind'),
    ('ASH', 'Ash & Embers (Blowout)', 'Drifting glowing sparks and embers during an emission'),
)

_PRESET_DEFAULTS = {
    'ZONE_HAZE': {
        'count': 65,
        'volume': (34.0, 34.0, 8.0),
        'wind': (0.45, 0.18, 0.04),
        'turbulence': 0.9,
        'size_min': 2.2,
        'size_max': 5.2,
        'face_camera': True,
        'spin_speed': 0.12,
        'opacity': 0.18,
        'tint': (0.76, 0.80, 0.78, 1.0),
        'emission': 0.35,
        'fade_start': 1.5,
        'fade_end': 5.0,
        'soft_edge': True,
        'preferred_pfx': (
            'pfx_smoke_b.dds',
            'pfx_blurry_cloud.dds',
            'pfx_smoke_a.dds',
            'pfx_smoke_1.dds',
            'pfx_smoke_2.dds',
        ),
    },
    'DUST_PUFFS': {
        'count': 90,
        'volume': (28.0, 28.0, 7.0),
        'wind': (1.1, 0.4, 0.05),
        'turbulence': 1.2,
        'size_min': 1.2,
        'size_max': 3.0,
        'face_camera': True,
        'spin_speed': 0.25,
        'opacity': 0.24,
        'tint': (0.74, 0.69, 0.59, 1.0),
        'emission': 0.25,
        'fade_start': 1.2,
        'fade_end': 4.0,
        'soft_edge': True,
        'preferred_pfx': (
            'pfx_smoke_a.dds',
            'pfx_concretepuffs_01.dds',
            'pfx_smoke_b.dds',
            'pfx_blurry_cloud.dds',
        ),
    },
    'SPORES': {
        'count': 260,
        'volume': (20.0, 20.0, 7.0),
        'wind': (0.35, 0.15, 0.06),
        'turbulence': 0.8,
        'size_min': 0.08,
        'size_max': 0.22,
        'face_camera': True,
        'spin_speed': 0.4,
        'opacity': 0.65,
        'tint': (0.90, 0.92, 0.80, 1.0),
        'emission': 0.8,
        'fade_start': 0.4,
        'fade_end': 1.4,
        'soft_edge': False,
        'preferred_pfx': (
            'pfx_specks.dds',
            'pfx_smoke_b.dds',
            'pfx_blurry_cloud.dds',
        ),
    },
    'LEAVES': {
        'count': 200,
        'volume': (24.0, 24.0, 9.0),
        'wind': (1.4, 0.5, -0.35),
        'turbulence': 1.8,
        'size_min': 0.06,
        'size_max': 0.13,
        'face_camera': False,
        'spin_speed': 1.2,
        'opacity': 0.95,
        'tint': (1.0, 1.0, 1.0, 1.0),
        'emission': 0.0,
        'fade_start': 0.2,
        'fade_end': 0.6,
        'soft_edge': False,
        'atlas_2x2': True,
        'preferred_pfx': (
            'pfx_leaves_01.dds',
            'pfx_leaves_02.dds',
        ),
    },
    'ASH': {
        'count': 300,
        'volume': (22.0, 22.0, 9.0),
        'wind': (0.95, 0.35, 0.28),
        'turbulence': 1.4,
        'size_min': 0.04,
        'size_max': 0.11,
        'face_camera': True,
        'spin_speed': 0.6,
        'opacity': 0.9,
        'tint': (1.0, 0.42, 0.10, 1.0),
        'emission': 6.0,
        'fade_start': 0.3,
        'fade_end': 1.0,
        'soft_edge': False,
        'preferred_pfx': (
            'pfx_spark_01.dds',
            'pfx_sparks.dds',
            'pfx_spark_02.dds',
        ),
    },
}

# Cache for scanned textures/pfx/*.dds: (sig, [(abs_path, filename, display_label), ...])
_PFX_CACHE = None

# Priority keywords to bubble atmospheric textures to the top of the PFX selector
_PFX_PRIORITY_KEYS = (
    'smoke_b', 'blurry_cloud', 'smoke_a', 'smoke', 'cloud',
    'dust', 'puff', 'speck', 'leaves', 'leaf', 'spark',
)
_PFX_DEPRIORITIZE_KEYS = (
    'ani-', 'expl', 'muzzle', 'plasma', 'lightning', 'electro', 'flame', 'fire_',
)


def _get_pfx_dirs(include_all_gamedatas=False):
    dirs = []
    seen = set()
    try:
        for _, tex_dir, _ in utils.ie.get_all_sub_dirs('textures', include_secondary=include_all_gamedatas):
            pfx_dir = os.path.join(tex_dir, 'pfx')
            if os.path.isdir(pfx_dir):
                k = pfx_dir.lower()
                if k not in seen:
                    seen.add(k)
                    dirs.append(pfx_dir)
    except Exception:
        pass
    try:
        for tex_dir in utils.ie.get_tex_dirs():
            pfx_dir = os.path.join(tex_dir, 'pfx')
            if os.path.isdir(pfx_dir):
                k = pfx_dir.lower()
                if k not in seen:
                    seen.add(k)
                    dirs.append(pfx_dir)
    except Exception:
        pass
    return dirs


def scan_pfx_textures(force_refresh=False, include_all_gamedatas=False):
    """Scan gamedata/textures/pfx for particle textures (.dds/.tga/.png)."""
    global _PFX_CACHE
    pfx_dirs = _get_pfx_dirs(include_all_gamedatas=include_all_gamedatas)
    if not pfx_dirs:
        _PFX_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((d.lower(), int(os.path.getmtime(d))) for d in pfx_dirs))
    if not force_refresh and _PFX_CACHE and _PFX_CACHE[0] == sig:
        return _PFX_CACHE[1]

    found = {}
    for pfx_dir in pfx_dirs:
        try:
            names = os.listdir(pfx_dir)
        except OSError:
            continue
        for fname in names:
            low = fname.lower()
            if not low.endswith(('.dds', '.tga', '.png')):
                continue
            if low in found:
                continue
            abs_path = os.path.join(pfx_dir, fname)
            if not os.path.isfile(abs_path):
                continue
            found[low] = (abs_path, fname)

    def _sort_key(item):
        low, (_, fname) = item
        if any(k in low for k in _PFX_DEPRIORITIZE_KEYS):
            return (2, low)
        for idx, k in enumerate(_PFX_PRIORITY_KEYS):
            if k in low:
                return (0, idx, low)
        return (1, 0, low)

    result = []
    for _, (abs_path, fname) in sorted(found.items(), key=_sort_key):
        stem = os.path.splitext(fname)[0]
        label = stem[4:] if stem.lower().startswith('pfx_') else stem
        result.append((abs_path, fname, label))

    _PFX_CACHE = (sig, result)
    return result


def find_best_pfx_texture(preset='ZONE_HAZE', include_all_gamedatas=False):
    """Return the best matching game textures/pfx/*.dds path for a preset, or None."""
    cfg = _PRESET_DEFAULTS.get(preset, _PRESET_DEFAULTS['ZONE_HAZE'])
    entries = scan_pfx_textures(include_all_gamedatas=include_all_gamedatas)
    if not entries:
        return None
    by_lower = {fname.lower(): abs_path for abs_path, fname, _ in entries}
    for pref in cfg.get('preferred_pfx', ()):
        hit = by_lower.get(pref.lower())
        if hit:
            return hit
    # Fuzzy fallback by keyword
    if preset in ('ZONE_HAZE', 'DUST_PUFFS'):
        for abs_path, fname, _ in entries:
            low = fname.lower()
            if ('smoke' in low or 'cloud' in low or 'puff' in low) and 'ani-' not in low:
                return abs_path
    elif preset == 'LEAVES':
        for abs_path, fname, _ in entries:
            if 'leav' in fname.lower() or 'leaf' in fname.lower():
                return abs_path
    elif preset == 'ASH':
        for abs_path, fname, _ in entries:
            if 'spark' in fname.lower():
                return abs_path
    return None


def _is_additive_pfx_image(img):
    """Detect whether a PFX texture has an opaque alpha channel (additive black-bg) vs real alpha."""
    if img is None:
        return False
    low = (img.name or '').lower()
    if any(k in low for k in ('spark', 'flare', 'flash', 'glow', 'flame', 'plasma', 'lightning')):
        return True
    try:
        w, h = img.size[0], img.size[1]
        if w <= 0 or h <= 0 or img.channels < 4:
            return True
        px = img.pixels
        total = w * h
        step = max(1, total // 256)
        min_a = 1.0
        for i in range(0, total, step):
            a = px[i * 4 + 3]
            if a < min_a:
                min_a = a
                if min_a < 0.90:
                    return False
        return min_a >= 0.95
    except Exception:
        return False


def get_gn_input_prop(mod, ident):
    """Return the Blender 5.2+ RNA socket struct (with .value) or None on Blender 4.x."""
    if mod is None:
        return None
    props = getattr(mod, 'properties', None)
    if props is not None and hasattr(props, 'inputs'):
        return getattr(props.inputs, ident, None)
    return None


def get_gn_input_value(mod, sock_name):
    """Read a Geometry Nodes modifier input value cleanly across Blender 4.x and 5.2+."""
    if not mod or not mod.node_group:
        return None
    for item in mod.node_group.interface.items_tree:
        if item.item_type == 'SOCKET' and item.in_out == 'INPUT' and item.name == sock_name:
            ident = item.identifier
            sock_prop = get_gn_input_prop(mod, ident)
            if sock_prop is not None and hasattr(sock_prop, 'value'):
                return sock_prop.value
            try:
                return mod[ident]
            except Exception:
                return None
    return None


def draw_gn_input(layout, mod, ident, label):
    """Draw a Geometry Nodes modifier input socket in UI panels across Blender 4.x and 5.2+."""
    sock_prop = get_gn_input_prop(mod, ident)
    if sock_prop is not None and hasattr(sock_prop, 'value'):
        layout.prop(sock_prop, 'value', text=label)
        return True
    try:
        if ident in mod:
            layout.prop(mod, f'["{ident}"]', text=label)
            return True
    except TypeError:
        pass
    return False


def get_active_particle_material():
    """Return the material currently assigned to LAS_Ambient_Particles, or None."""
    obj = bpy.data.objects.get(PARTICLES_OBJ_NAME)
    if obj is None:
        return None
    mod = obj.modifiers.get('LAS Ambient Particles')
    if mod is None:
        return None
    mat = get_gn_input_value(mod, 'Material')
    if isinstance(mat, bpy.types.Material):
        return mat
    return None


def _load_pfx_image(filepath):
    if not filepath or not os.path.isfile(filepath):
        return None
    img = bpy.data.images.load(filepath, check_existing=True)
    compat.set_colorspace(img, 'sRGB')
    compat.set_alpha_mode(img, 'STRAIGHT')
    return img


def _build_particle_material(mat, cfg, pfx_filepath=None):
    """Build or rebuild the billboard atmospheric particle shader with game PFX texture + camera depth fade."""
    compat.ensure_material_nodes(mat, clip_alpha=False)
    mat.use_backface_culling = False
    # Use BLENDED alpha mode (EEVEE Next / Legacy) to avoid stippled dithering artifacts on soft particles
    if hasattr(mat, 'surface_render_method'):
        try:
            mat.surface_render_method = 'BLENDED'
        except (AttributeError, TypeError):
            pass
    if hasattr(mat, 'blend_method'):
        try:
            mat.blend_method = 'BLEND'
        except (AttributeError, TypeError):
            pass
    nt = mat.node_tree
    nt.nodes.clear()
    L = nt.links.new

    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (840, 0)

    tc = nt.nodes.new('ShaderNodeTexCoord')
    tc.location = (-960, 80)

    img = _load_pfx_image(pfx_filepath)
    additive = _is_additive_pfx_image(img) if img is not None else False

    tint_node = nt.nodes.new('ShaderNodeRGB')
    tint_node.name = NODE_PFX_TINT
    tint_node.label = 'Tint Color'
    tint_node.outputs[0].default_value = cfg['tint']
    tint_node.location = (-460, 320)

    opacity_node = nt.nodes.new('ShaderNodeValue')
    opacity_node.name = NODE_PFX_OPACITY
    opacity_node.label = 'Opacity'
    opacity_node.outputs[0].default_value = cfg['opacity']
    opacity_node.location = (-220, -260)

    emit_val = nt.nodes.new('ShaderNodeValue')
    emit_val.name = NODE_PFX_EMISSION
    emit_val.label = 'Self-Light / Glow'
    emit_val.outputs[0].default_value = cfg['emission']
    emit_val.location = (120, -240)

    # Color + base alpha source (Game PFX DDS texture or procedural fallback)
    if img is not None:
        tex_vec_out = tc.outputs['Generated']
        img_low = (img.name or '').lower()
        use_atlas_2x2 = bool(cfg.get('atlas_2x2', False)) or ('leav' in img_low or 'leaf' in img_low)
        if use_atlas_2x2:
            # Slice 2x2 sprite sheet (4 leaves in 1 texture) using per-instance 'las_atlas_tile' (0..3)
            attr = nt.nodes.new('ShaderNodeAttribute')
            attr.attribute_type = 'INSTANCER'
            attr.attribute_name = 'las_atlas_tile'
            attr.location = (-1420, 260)

            mod_col = nt.nodes.new('ShaderNodeMath')
            mod_col.operation = 'MODULO'
            mod_col.inputs[1].default_value = 2.0
            mod_col.location = (-1220, 320)
            L(attr.outputs['Fac'], mod_col.inputs[0])

            mul_u = nt.nodes.new('ShaderNodeMath')
            mul_u.operation = 'MULTIPLY_ADD'
            mul_u.inputs[1].default_value = 0.5
            mul_u.inputs[2].default_value = 0.01
            mul_u.location = (-1040, 320)
            L(mod_col.outputs['Value'], mul_u.inputs[0])

            div_row = nt.nodes.new('ShaderNodeMath')
            div_row.operation = 'DIVIDE'
            div_row.inputs[1].default_value = 2.0
            div_row.location = (-1220, 140)
            L(attr.outputs['Fac'], div_row.inputs[0])

            flr_row = nt.nodes.new('ShaderNodeMath')
            flr_row.operation = 'FLOOR'
            flr_row.location = (-1040, 140)
            L(div_row.outputs['Value'], flr_row.inputs[0])

            mul_v = nt.nodes.new('ShaderNodeMath')
            mul_v.operation = 'MULTIPLY_ADD'
            mul_v.inputs[1].default_value = 0.5
            mul_v.inputs[2].default_value = 0.01
            mul_v.location = (-860, 140)
            L(flr_row.outputs['Value'], mul_v.inputs[0])

            comb_off = nt.nodes.new('ShaderNodeCombineXYZ')
            comb_off.location = (-860, 300)
            L(mul_u.outputs['Value'], comb_off.inputs['X'])
            L(mul_v.outputs['Value'], comb_off.inputs['Y'])

            scale_uv = nt.nodes.new('ShaderNodeVectorMath')
            scale_uv.operation = 'SCALE'
            scale_uv.inputs['Scale'].default_value = 0.48
            scale_uv.location = (-860, -20)
            L(tc.outputs['Generated'], scale_uv.inputs[0])

            add_uv = nt.nodes.new('ShaderNodeVectorMath')
            add_uv.operation = 'ADD'
            add_uv.location = (-680, 260)
            L(scale_uv.outputs['Vector'], add_uv.inputs[0])
            L(comb_off.outputs['Vector'], add_uv.inputs[1])
            tex_vec_out = add_uv.outputs['Vector']

        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.name = NODE_PFX_TEX
        tex.label = 'PFX Texture'
        tex.image = img
        tex.extension = 'CLIP'
        tex.location = (-680, 100)
        L(tex_vec_out, tex.inputs['Vector'])

        col_mix = nt.nodes.new('ShaderNodeMix')
        col_mix.data_type = 'RGBA'
        col_mix.blend_type = 'MULTIPLY'
        col_mix.inputs['Factor'].default_value = 1.0
        col_mix.location = (-160, 220)
        L(tex.outputs['Color'], col_mix.inputs['A'])
        L(tint_node.outputs['Color'], col_mix.inputs['B'])
        color_out = col_mix.outputs['Result']

        if additive:
            bw = nt.nodes.new('ShaderNodeRGBToBW')
            bw.location = (-380, -40)
            L(tex.outputs['Color'], bw.inputs['Color'])
            base_alpha_out = bw.outputs['Val']
        else:
            base_alpha_out = tex.outputs['Alpha']
    else:
        # Procedural soft cloud fallback if no gamedata PFX folder is configured
        mapping = nt.nodes.new('ShaderNodeMapping')
        mapping.inputs['Location'].default_value = (-1.0, -1.0, 0.0)
        mapping.inputs['Scale'].default_value = (2.0, 2.0, 1.0)
        mapping.location = (-740, 40)
        grad = nt.nodes.new('ShaderNodeTexGradient')
        grad.gradient_type = 'QUADRATIC_SPHERE'
        grad.location = (-520, 40)
        noise = nt.nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = 3.2
        noise.inputs['Detail'].default_value = 4.0
        noise.location = (-520, -180)
        mul_proc = nt.nodes.new('ShaderNodeMath')
        mul_proc.operation = 'MULTIPLY'
        mul_proc.use_clamp = True
        mul_proc.location = (-300, -40)
        L(tc.outputs['Generated'], mapping.inputs['Vector'])
        L(mapping.outputs['Vector'], grad.inputs['Vector'])
        L(tc.outputs['Generated'], noise.inputs['Vector'])
        L(grad.outputs['Fac'], mul_proc.inputs[0])
        L(noise.outputs['Fac'], mul_proc.inputs[1])
        color_out = tint_node.outputs['Color']
        base_alpha_out = mul_proc.outputs['Value']

    alpha_chain = base_alpha_out

    # Soft radial edge vignette for haze/dust clouds so billboard corners never show
    if cfg.get('soft_edge', False):
        edge_map = nt.nodes.new('ShaderNodeMapping')
        edge_map.inputs['Location'].default_value = (-1.0, -1.0, 0.0)
        edge_map.inputs['Scale'].default_value = (2.0, 2.0, 1.0)
        edge_map.location = (-740, -260)
        edge_grad = nt.nodes.new('ShaderNodeTexGradient')
        edge_grad.gradient_type = 'SPHERICAL'
        edge_grad.location = (-520, -260)
        mul_edge = nt.nodes.new('ShaderNodeMath')
        mul_edge.operation = 'MULTIPLY'
        mul_edge.use_clamp = True
        mul_edge.location = (-140, -80)
        L(tc.outputs['Generated'], edge_map.inputs['Vector'])
        L(edge_map.outputs['Vector'], edge_grad.inputs['Vector'])
        L(alpha_chain, mul_edge.inputs[0])
        L(edge_grad.outputs['Fac'], mul_edge.inputs[1])
        alpha_chain = mul_edge.outputs['Value']

    # Soft Camera Depth Fade: dissolve particles smoothly as they approach the camera lens
    cam_data = nt.nodes.new('ShaderNodeCameraData')
    cam_data.location = (-460, -480)
    depth_fade = nt.nodes.new('ShaderNodeMapRange')
    depth_fade.clamp = True
    depth_fade.interpolation_type = 'SMOOTHSTEP'
    depth_fade.inputs['From Min'].default_value = cfg['fade_start']
    depth_fade.inputs['From Max'].default_value = cfg['fade_end']
    depth_fade.inputs['To Min'].default_value = 0.0
    depth_fade.inputs['To Max'].default_value = 1.0
    depth_fade.location = (-220, -480)
    L(cam_data.outputs['View Z Depth'], depth_fade.inputs['Value'])

    mul_depth = nt.nodes.new('ShaderNodeMath')
    mul_depth.operation = 'MULTIPLY'
    mul_depth.use_clamp = True
    mul_depth.location = (40, -140)
    L(alpha_chain, mul_depth.inputs[0])
    L(depth_fade.outputs['Result'], mul_depth.inputs[1])

    mul_op = nt.nodes.new('ShaderNodeMath')
    mul_op.operation = 'MULTIPLY'
    mul_op.use_clamp = True
    mul_op.location = (240, -140)
    L(mul_depth.outputs['Value'], mul_op.inputs[0])
    L(opacity_node.outputs['Value'], mul_op.inputs[1])

    # Surface: Diffuse (receives sun/sky light) + subtle Emission (keeps Zone mist visible in shadow)
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.location = (220, 220)
    L(color_out, diff.inputs['Color'])

    emit = nt.nodes.new('ShaderNodeEmission')
    emit.location = (220, 40)
    L(color_out, emit.inputs['Color'])
    L(emit_val.outputs['Value'], emit.inputs['Strength'])

    add_sh = nt.nodes.new('ShaderNodeAddShader')
    add_sh.location = (420, 140)
    L(diff.outputs['BSDF'], add_sh.inputs[0])
    L(emit.outputs['Emission'], add_sh.inputs[1])

    transp = nt.nodes.new('ShaderNodeBsdfTransparent')
    transp.location = (420, 280)

    mix_sh = nt.nodes.new('ShaderNodeMixShader')
    mix_sh.location = (640, 80)
    L(mul_op.outputs['Value'], mix_sh.inputs['Fac'])
    L(transp.outputs['BSDF'], mix_sh.inputs[1])
    L(add_sh.outputs['Shader'], mix_sh.inputs[2])
    L(mix_sh.outputs['Shader'], out.inputs['Surface'])


def _get_or_create_particle_material(preset='ZONE_HAZE', pfx_filepath=None):
    cfg = _PRESET_DEFAULTS.get(preset, _PRESET_DEFAULTS['ZONE_HAZE'])
    mat_name = f'LAS_Particle_Mat_{preset}'
    mat = bpy.data.materials.get(mat_name)
    if mat is None:
        mat = bpy.data.materials.new(name=mat_name)
    _build_particle_material(mat, cfg, pfx_filepath=pfx_filepath)
    return mat


def _has_socket(ng, name):
    for item in ng.interface.items_tree:
        if item.item_type == 'SOCKET' and item.in_out == 'INPUT' and item.name == name:
            return True
    return False


def _get_rv_socket(node, name):
    """Return the active (enabled) input/output socket by name on a polymorphic node like RandomValue."""
    for s in node.inputs:
        if s.name == name and getattr(s, 'enabled', True):
            return s
    return node.inputs.get(name)


def _get_rv_output(node, name='Value'):
    for s in node.outputs:
        if s.name == name and getattr(s, 'enabled', True):
            return s
    return node.outputs[0]


def _set_rv_socket(node, name, value):
    s = _get_rv_socket(node, name)
    if s is not None:
        s.default_value = value


def _get_or_create_ambient_particles_gn():
    existing = bpy.data.node_groups.get(PARTICLES_GN_NAME)
    if (
        existing is not None
        and _has_socket(existing, 'Face Camera')
        and _has_socket(existing, 'Spin Speed')
        and any(n.bl_idname == 'GeometryNodeStoreNamedAttribute' for n in existing.nodes)
    ):
        return existing

    if existing is not None:
        ng = existing
        ng.nodes.clear()
        ng.interface.clear()
    else:
        ng = bpy.data.node_groups.new(type='GeometryNodeTree', name=PARTICLES_GN_NAME)
        ng.is_modifier = True

    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketGeometry', 'Geometry')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketGeometry', 'Geometry')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketInt', 'Particle Count', default_value=65, min_value=1, max_value=5000)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketVector', 'Volume Size', default_value=(34.0, 34.0, 8.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketVector', 'Wind Velocity', default_value=(0.45, 0.18, 0.04))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Turbulence', default_value=0.9, min_value=0.0, max_value=10.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Size Min', default_value=2.2, min_value=0.005, max_value=25.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Size Max', default_value=5.2, min_value=0.005, max_value=25.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Spin Speed', default_value=0.12, min_value=0.0, max_value=5.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketBool', 'Face Camera', default_value=True)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketMaterial', 'Material')

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1320, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (1280, 0)

    half_pos = ng.nodes.new('ShaderNodeVectorMath')
    half_pos.operation = 'SCALE'
    half_pos.inputs['Scale'].default_value = 0.5
    half_pos.location = (-1040, 260)

    half_neg = ng.nodes.new('ShaderNodeVectorMath')
    half_neg.operation = 'SCALE'
    half_neg.inputs['Scale'].default_value = -0.5
    half_neg.location = (-1040, 100)

    rv_pos = ng.nodes.new('FunctionNodeRandomValue')
    rv_pos.data_type = 'FLOAT_VECTOR'
    _set_rv_socket(rv_pos, 'Seed', 42)
    rv_pos.location = (-800, 220)

    scene_time = ng.nodes.new('GeometryNodeInputSceneTime')
    scene_time.location = (-1320, -340)

    drift = ng.nodes.new('ShaderNodeVectorMath')
    drift.operation = 'SCALE'
    drift.location = (-800, -100)

    pos_drift = ng.nodes.new('ShaderNodeVectorMath')
    pos_drift.operation = 'ADD'
    pos_drift.location = (-560, 100)

    wrap_pos = ng.nodes.new('ShaderNodeVectorMath')
    wrap_pos.operation = 'WRAP'
    wrap_pos.location = (-340, 120)

    time_slow = ng.nodes.new('ShaderNodeMath')
    time_slow.operation = 'MULTIPLY'
    time_slow.inputs[1].default_value = 0.14
    time_slow.location = (-800, -340)

    noise = ng.nodes.new('ShaderNodeTexNoise')
    noise.noise_dimensions = '4D'
    noise.inputs['Scale'].default_value = 0.18
    noise.location = (-340, -240)

    sub_half = ng.nodes.new('ShaderNodeVectorMath')
    sub_half.operation = 'SUBTRACT'
    sub_half.inputs[1].default_value = (0.5, 0.5, 0.5)
    sub_half.location = (-120, -240)

    turb_vec = ng.nodes.new('ShaderNodeVectorMath')
    turb_vec.operation = 'SCALE'
    turb_vec.location = (80, -240)

    final_pos = ng.nodes.new('ShaderNodeVectorMath')
    final_pos.operation = 'ADD'
    final_pos.location = (220, 140)

    pts = ng.nodes.new('GeometryNodePoints')
    pts.location = (440, 220)

    # Billboard quad (Generated 0..1 coords map directly to PFX texture)
    grid = ng.nodes.new('GeometryNodeMeshGrid')
    grid.inputs['Size X'].default_value = 1.0
    grid.inputs['Size Y'].default_value = 1.0
    grid.inputs['Vertices X'].default_value = 2
    grid.inputs['Vertices Y'].default_value = 2
    grid.location = (440, 40)

    rv_size = ng.nodes.new('FunctionNodeRandomValue')
    rv_size.data_type = 'FLOAT'
    _set_rv_socket(rv_size, 'Seed', 99)
    rv_size.location = (440, -140)

    # --- Branch A: 3D tumbling rotation (for leaves/debris) ---
    rv_rot_base = ng.nodes.new('FunctionNodeRandomValue')
    rv_rot_base.data_type = 'FLOAT_VECTOR'
    _set_rv_socket(rv_rot_base, 'Min', (0.0, 0.0, 0.0))
    _set_rv_socket(rv_rot_base, 'Max', (6.283, 6.283, 6.283))
    _set_rv_socket(rv_rot_base, 'Seed', 7)
    rv_rot_base.location = (-200, -560)

    rv_rot_spd = ng.nodes.new('FunctionNodeRandomValue')
    rv_rot_spd.data_type = 'FLOAT_VECTOR'
    _set_rv_socket(rv_rot_spd, 'Min', (-1.0, -1.0, -1.0))
    _set_rv_socket(rv_rot_spd, 'Max', (1.0, 1.0, 1.0))
    _set_rv_socket(rv_rot_spd, 'Seed', 13)
    rv_rot_spd.location = (-200, -760)

    spin_time = ng.nodes.new('ShaderNodeMath')
    spin_time.operation = 'MULTIPLY'
    spin_time.location = (-200, -960)

    rot_spin = ng.nodes.new('ShaderNodeVectorMath')
    rot_spin.operation = 'SCALE'
    rot_spin.location = (60, -760)

    rot_3d_vec = ng.nodes.new('ShaderNodeVectorMath')
    rot_3d_vec.operation = 'ADD'
    rot_3d_vec.location = (260, -640)

    rot_3d = ng.nodes.new('FunctionNodeEulerToRotation')
    rot_3d.location = (460, -640)

    # --- Branch B: Camera-facing billboard rotation + gentle local Z spin ---
    active_cam = ng.nodes.new('GeometryNodeInputActiveCamera')
    active_cam.location = (-440, -1180)

    cam_info = ng.nodes.new('GeometryNodeObjectInfo')
    cam_info.transform_space = 'RELATIVE'
    cam_info.location = (-220, -1180)

    to_cam = ng.nodes.new('ShaderNodeVectorMath')
    to_cam.operation = 'SUBTRACT'
    to_cam.location = (20, -1120)

    align_cam = ng.nodes.new('FunctionNodeAlignRotationToVector')
    align_cam.axis = 'Z'
    align_cam.pivot_axis = 'AUTO'
    align_cam.location = (240, -1120)

    rv_z_base = ng.nodes.new('FunctionNodeRandomValue')
    rv_z_base.data_type = 'FLOAT'
    _set_rv_socket(rv_z_base, 'Min', 0.0)
    _set_rv_socket(rv_z_base, 'Max', 6.283)
    _set_rv_socket(rv_z_base, 'Seed', 21)
    rv_z_base.location = (-220, -1380)

    rv_z_spd = ng.nodes.new('FunctionNodeRandomValue')
    rv_z_spd.data_type = 'FLOAT'
    _set_rv_socket(rv_z_spd, 'Min', -1.0)
    _set_rv_socket(rv_z_spd, 'Max', 1.0)
    _set_rv_socket(rv_z_spd, 'Seed', 29)
    rv_z_spd.location = (-220, -1560)

    z_spin_mul = ng.nodes.new('ShaderNodeMath')
    z_spin_mul.operation = 'MULTIPLY'
    z_spin_mul.location = (20, -1500)

    z_angle = ng.nodes.new('ShaderNodeMath')
    z_angle.operation = 'ADD'
    z_angle.location = (200, -1420)

    comb_z = ng.nodes.new('ShaderNodeCombineXYZ')
    comb_z.location = (380, -1420)

    z_euler = ng.nodes.new('FunctionNodeEulerToRotation')
    z_euler.location = (560, -1420)

    rot_billboard = ng.nodes.new('FunctionNodeRotateRotation')
    rot_billboard.rotation_space = 'LOCAL'
    rot_billboard.location = (560, -1120)

    # Switch between 3D tumble and Camera-Facing Billboard
    sw_rot = ng.nodes.new('GeometryNodeSwitch')
    sw_rot.input_type = 'ROTATION'
    sw_rot.location = (760, -760)

    inst = ng.nodes.new('GeometryNodeInstanceOnPoints')
    inst.location = (860, 100)

    rv_tile = ng.nodes.new('FunctionNodeRandomValue')
    rv_tile.data_type = 'INT'
    _set_rv_socket(rv_tile, 'Min', 0)
    _set_rv_socket(rv_tile, 'Max', 3)
    _set_rv_socket(rv_tile, 'Seed', 77)
    rv_tile.location = (860, -160)

    store_tile = ng.nodes.new('GeometryNodeStoreNamedAttribute')
    store_tile.domain = 'INSTANCE'
    store_tile.data_type = 'FLOAT'
    store_tile.inputs['Name'].default_value = 'las_atlas_tile'
    store_tile.location = (1060, 100)

    set_mat = ng.nodes.new('GeometryNodeSetMaterial')
    set_mat.location = (1260, 100)

    L = ng.links.new
    L(g_in.outputs['Volume Size'], half_pos.inputs[0])
    L(g_in.outputs['Volume Size'], half_neg.inputs[0])

    L(half_neg.outputs['Vector'], _get_rv_socket(rv_pos, 'Min'))
    L(half_pos.outputs['Vector'], _get_rv_socket(rv_pos, 'Max'))

    L(g_in.outputs['Wind Velocity'], drift.inputs[0])
    L(scene_time.outputs['Seconds'], drift.inputs['Scale'])

    L(_get_rv_output(rv_pos), pos_drift.inputs[0])
    L(drift.outputs['Vector'], pos_drift.inputs[1])

    L(pos_drift.outputs['Vector'], wrap_pos.inputs[0])
    L(half_pos.outputs['Vector'], wrap_pos.inputs[1])
    L(half_neg.outputs['Vector'], wrap_pos.inputs[2])

    L(scene_time.outputs['Seconds'], time_slow.inputs[0])
    L(wrap_pos.outputs['Vector'], noise.inputs['Vector'])
    L(time_slow.outputs['Value'], noise.inputs['W'])
    L(noise.outputs['Color'], sub_half.inputs[0])
    L(sub_half.outputs['Vector'], turb_vec.inputs[0])
    L(g_in.outputs['Turbulence'], turb_vec.inputs['Scale'])

    L(wrap_pos.outputs['Vector'], final_pos.inputs[0])
    L(turb_vec.outputs['Vector'], final_pos.inputs[1])

    L(g_in.outputs['Particle Count'], pts.inputs['Count'])
    L(final_pos.outputs['Vector'], pts.inputs['Position'])

    L(g_in.outputs['Size Min'], _get_rv_socket(rv_size, 'Min'))
    L(g_in.outputs['Size Max'], _get_rv_socket(rv_size, 'Max'))

    # Spin time = seconds * Spin Speed
    L(scene_time.outputs['Seconds'], spin_time.inputs[0])
    L(g_in.outputs['Spin Speed'], spin_time.inputs[1])

    # 3D tumble rotation
    L(_get_rv_output(rv_rot_spd), rot_spin.inputs[0])
    L(spin_time.outputs['Value'], rot_spin.inputs['Scale'])
    L(_get_rv_output(rv_rot_base), rot_3d_vec.inputs[0])
    L(rot_spin.outputs['Vector'], rot_3d_vec.inputs[1])
    L(rot_3d_vec.outputs['Vector'], rot_3d.inputs['Euler'])

    # Billboard camera-facing rotation
    L(active_cam.outputs['Active Camera'], cam_info.inputs['Object'])
    L(cam_info.outputs['Location'], to_cam.inputs[0])
    L(final_pos.outputs['Vector'], to_cam.inputs[1])
    L(to_cam.outputs['Vector'], align_cam.inputs['Vector'])

    L(_get_rv_output(rv_z_spd), z_spin_mul.inputs[0])
    L(spin_time.outputs['Value'], z_spin_mul.inputs[1])
    L(_get_rv_output(rv_z_base), z_angle.inputs[0])
    L(z_spin_mul.outputs['Value'], z_angle.inputs[1])
    L(z_angle.outputs['Value'], comb_z.inputs['Z'])
    L(comb_z.outputs['Vector'], z_euler.inputs['Euler'])

    L(align_cam.outputs['Rotation'], rot_billboard.inputs['Rotation'])
    L(z_euler.outputs['Rotation'], rot_billboard.inputs['Rotate By'])

    L(g_in.outputs['Face Camera'], sw_rot.inputs['Switch'])
    L(rot_3d.outputs['Rotation'], sw_rot.inputs['False'])
    L(rot_billboard.outputs['Rotation'], sw_rot.inputs['True'])

    L(pts.outputs['Points'], inst.inputs['Points'])
    L(grid.outputs['Mesh'], inst.inputs['Instance'])
    L(sw_rot.outputs['Output'], inst.inputs['Rotation'])
    L(_get_rv_output(rv_size), inst.inputs['Scale'])

    L(inst.outputs['Instances'], store_tile.inputs['Geometry'])
    L(_get_rv_output(rv_tile), store_tile.inputs['Value'])
    L(store_tile.outputs['Geometry'], set_mat.inputs['Geometry'])
    L(g_in.outputs['Material'], set_mat.inputs['Material'])
    L(set_mat.outputs['Geometry'], g_out.inputs['Geometry'])

    return ng


def _set_gn_input(mod, sock_name, value):
    if not mod or not mod.node_group:
        return
    for item in mod.node_group.interface.items_tree:
        if item.item_type == 'SOCKET' and item.in_out == 'INPUT' and item.name == sock_name:
            ident = item.identifier
            sock_prop = get_gn_input_prop(mod, ident)
            if sock_prop is not None and hasattr(sock_prop, 'value'):
                try:
                    sock_prop.value = value
                except Exception:
                    pass
                return
            try:
                mod[ident] = value
            except Exception:
                pass
            return


def sync_particles_color_to_fog(scene):
    """Sync the active particle material's tint color to the scene's fog or sky color."""
    mat = get_active_particle_material()
    if mat is None or not mat.use_nodes or mat.node_tree is None:
        return False, 'No active LAS_Ambient_Particles material found'

    tint_node = mat.node_tree.nodes.get(NODE_PFX_TINT)
    if tint_node is None:
        return False, 'Particle material does not have a Tint node (re-spawn particles)'

    col = None
    # 1. Prefer active StalkerPostFX fog color
    from . import fog as las_fog
    _, fog_node, _ = las_fog.find_las_fog_nodes(scene)
    if fog_node is not None:
        # StalkerPostFX inputs[3] = Far Fog, inputs[2] = Near Fog
        for idx in (3, 2):
            if len(fog_node.inputs) > idx:
                c = tuple(fog_node.inputs[idx].default_value)
                if len(c) >= 3:
                    col = (c[0], c[1], c[2], 1.0)
                    break

    # 2. Fallback to LAS World tint
    if col is None and scene.world and scene.world.use_nodes and scene.world.node_tree:
        tint_w = scene.world.node_tree.nodes.get('LAS_IBL_Tint')
        if tint_w is not None and 'Color' in tint_w.inputs:
            c = tuple(tint_w.inputs['Color'].default_value)
            col = (c[0], c[1], c[2], 1.0)

    if col is None:
        return False, 'No active LAS Fog or LAS World found to sample color from'

    tint_node.outputs[0].default_value = col
    return True, f'Synced particle tint to ({col[0]:.2f}, {col[1]:.2f}, {col[2]:.2f})'


def spawn_ambient_particles(scene, preset='ZONE_HAZE', follow_camera=True, pfx_filepath=None):
    """Create or update the procedural LAS_Ambient_Particles atmospheric particle volume."""
    cfg = _PRESET_DEFAULTS.get(preset, _PRESET_DEFAULTS['ZONE_HAZE'])

    if not pfx_filepath or pfx_filepath == '__AUTO__':
        pfx_filepath = find_best_pfx_texture(preset)

    obj = bpy.data.objects.get(PARTICLES_OBJ_NAME)
    if obj is None or obj.type != 'MESH':
        mesh = bpy.data.meshes.new(PARTICLES_OBJ_NAME + '_Mesh')
        obj = bpy.data.objects.new(PARTICLES_OBJ_NAME, mesh)
        scene.collection.objects.link(obj)
    elif obj.name not in scene.collection.objects:
        try:
            scene.collection.objects.link(obj)
        except RuntimeError:
            pass

    obj['las_fx_type'] = 'PARTICLES'
    obj['las_particle_preset'] = preset
    obj['las_particle_pfx'] = os.path.basename(pfx_filepath) if pfx_filepath else ''
    if hasattr(obj, 'visible_shadow'):
        obj.visible_shadow = False

    mod = obj.modifiers.get('LAS Ambient Particles')
    if mod is None:
        mod = obj.modifiers.new(name='LAS Ambient Particles', type='NODES')
    mod.node_group = _get_or_create_ambient_particles_gn()
    # Blender 5.2+ requires view_layer update after assigning node_group before mutating mod.properties.inputs
    bpy.context.view_layer.update()

    mat = _get_or_create_particle_material(preset, pfx_filepath=pfx_filepath)
    _set_gn_input(mod, 'Particle Count', cfg['count'])
    _set_gn_input(mod, 'Volume Size', cfg['volume'])
    _set_gn_input(mod, 'Wind Velocity', cfg['wind'])
    _set_gn_input(mod, 'Turbulence', cfg['turbulence'])
    _set_gn_input(mod, 'Size Min', cfg['size_min'])
    _set_gn_input(mod, 'Size Max', cfg['size_max'])
    _set_gn_input(mod, 'Spin Speed', cfg['spin_speed'])
    _set_gn_input(mod, 'Face Camera', cfg['face_camera'])
    _set_gn_input(mod, 'Material', mat)

    # Auto-sync haze/dust color to active fog if fog exists
    if preset in ('ZONE_HAZE', 'DUST_PUFFS'):
        sync_particles_color_to_fog(scene)

    con = obj.constraints.get('LAS_Follow_Camera')
    if follow_camera and scene.camera is not None:
        if con is None:
            con = obj.constraints.new(type='COPY_LOCATION')
            con.name = 'LAS_Follow_Camera'
        con.target = scene.camera
    else:
        if con is not None:
            obj.constraints.remove(con)
        if not follow_camera:
            obj.location = scene.cursor.location.copy() + mathutils.Vector((0.0, 0.0, 2.5))

    obj.update_tag()
    bpy.context.view_layer.objects.active = obj
    return obj, mod, pfx_filepath
