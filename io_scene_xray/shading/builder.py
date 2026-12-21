# standart modules
import os

# blender modules
import bpy

# addon modules
from . import advanced
from . import basic
from . import compat
from . import metadata
from . import terrain
from . import extras
from .. import utils


# Diffuse input names recognized across STALKER Shading groups and standard BSDFs
DIFFUSE_INPUT_NAMES = (
    'Base Color',
    'Color',
    "'RGB' Diffuse texture",
    'Диффуз текстура',
)


def get_preferred_shader_mode():
    try:
        prefs = utils.version.get_preferences()
        return getattr(prefs, 'material_shader_mode', 'STALKER_BASIC')
    except Exception:
        return 'STALKER_BASIC'


def _get_no_bump_mode():
    """Return Basic Shading Bump mode int when no bump file exists: 3 (none) or 2 (dummy)."""
    try:
        prefs = utils.version.get_preferences()
        val = getattr(prefs, 'stalker_shading_no_bump_mode', 'NONE')
        return 2 if val == 'DUMMY' else 3
    except Exception:
        return 3


def _get_auto_detail():
    try:
        prefs = utils.version.get_preferences()
        return getattr(prefs, 'stalker_shading_auto_detail', True)
    except Exception:
        return True


def _create_uv_node(node_tree, uv_map_name, location):
    uv_node = node_tree.nodes.new('ShaderNodeUVMap')
    uv_node.select = False
    uv_node.location = location
    if uv_map_name:
        uv_node.uv_map = uv_map_name
    return uv_node


def _create_detail_mapping(node_tree, uv_node, detail_scale, location):
    """Create UV Mapping node scaled by detail_scale for detail textures."""
    mapping = node_tree.nodes.new('ShaderNodeMapping')
    mapping.vector_type = 'POINT'
    mapping.select = False
    mapping.location = location
    scale_val = detail_scale if detail_scale and detail_scale > 0.0 else 1.0
    mapping.inputs['Scale'].default_value = (scale_val, scale_val, 1.0)

    if uv_node is not None:
        node_tree.links.new(uv_node.outputs['UV'], mapping.inputs['Vector'])
    else:
        tex_coord = node_tree.nodes.new('ShaderNodeTexCoord')
        tex_coord.select = False
        tex_coord.location = (location[0] - 250.0, location[1])
        node_tree.links.new(tex_coord.outputs['UV'], mapping.inputs['Vector'])

    return mapping


def _create_image_node(node_tree, bpy_image, name, location, uv_output=None):
    tex_node = node_tree.nodes.new('ShaderNodeTexImage')
    tex_node.name = name
    tex_node.label = name
    tex_node.image = bpy_image
    tex_node.select = False
    tex_node.location = location
    if uv_output is not None:
        node_tree.links.new(uv_output, tex_node.inputs['Vector'])
    return tex_node


def _setup_basic_shading(
    bpy_material,
    rel_tex,
    diff_img,
    maps,
    uv_map_name=None,
    connect_alpha=True,
):
    node_tree = bpy_material.node_tree
    node_tree.nodes.clear()

    # Output node
    out_node = node_tree.nodes.new('ShaderNodeOutputMaterial')
    out_node.location = (520.0, 300.0)
    out_node.select = False

    # Basic Shading group node
    group_tree = basic.get_basic_shading_group()
    group_node = node_tree.nodes.new('ShaderNodeGroup')
    group_node.name = 'Basic Shading'
    group_node.label = 'Basic Shading'
    group_node.node_tree = group_tree
    group_node.location = (40.0, 300.0)
    group_node.width = 350.0
    group_node.select = False

    node_tree.links.new(group_node.outputs[0], out_node.inputs['Surface'])

    # Optional UV node (for level/explicit UV maps)
    uv_node = None
    uv_out = None
    if uv_map_name:
        uv_node = _create_uv_node(node_tree, uv_map_name, (-920.0, 420.0))
        uv_out = uv_node.outputs['UV']

    # Diffuse texture node (sRGB)
    diff_label = rel_tex or (diff_img.name if diff_img else 'Diffuse')
    diff_node = _create_image_node(node_tree, diff_img, diff_label, (-460.0, 520.0), uv_output=uv_out)
    node_tree.nodes.active = diff_node

    node_tree.links.new(diff_node.outputs['Color'], group_node.inputs[0])
    if connect_alpha:
        node_tree.links.new(diff_node.outputs['Alpha'], group_node.inputs[1])

    # Load base bump & bump# (ALWAYS Non-Color + STRAIGHT!)
    bump_img = metadata.load_existing_image(
        maps.get('bump_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )
    bump_sharp_img = metadata.load_existing_image(
        maps.get('bump_sharp_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )

    if bump_img:
        group_node.inputs[2].default_value = 1  # 1 - use
        bump_node = _create_image_node(
            node_tree,
            bump_img,
            os.path.basename(maps['bump_path']),
            (-460.0, 180.0),
            uv_output=uv_out,
        )
        node_tree.links.new(bump_node.outputs['Color'], group_node.inputs[3])
        node_tree.links.new(bump_node.outputs['Alpha'], group_node.inputs[4])

        if bump_sharp_img:
            bump_s_node = _create_image_node(
                node_tree,
                bump_sharp_img,
                os.path.basename(maps['bump_sharp_path']),
                (-460.0, -140.0),
                uv_output=uv_out,
            )
            node_tree.links.new(bump_s_node.outputs['Color'], group_node.inputs[5])
    else:
        if maps.get('bump_mode') == 'NONE':
            group_node.inputs[2].default_value = 3  # 3 - none
        else:
            group_node.inputs[2].default_value = _get_no_bump_mode()

    # Load detail + detail bump/bump#
    detail_img = metadata.load_existing_image(
        maps.get('detail_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )
    if detail_img:
        group_node.inputs[8].default_value = 1  # Use Detail maps
        det_mapping = _create_detail_mapping(
            node_tree,
            uv_node,
            maps.get('detail_scale', 1.0),
            (-920.0, -520.0),
        )
        det_uv_out = det_mapping.outputs['Vector']

        detail_node = _create_image_node(
            node_tree,
            detail_img,
            os.path.basename(maps['detail_path']),
            (-460.0, -520.0),
            uv_output=det_uv_out,
        )
        node_tree.links.new(detail_node.outputs['Color'], group_node.inputs[9])
        node_tree.links.new(detail_node.outputs['Alpha'], group_node.inputs[10])

        det_bump_img = metadata.load_existing_image(
            maps.get('detail_bump_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        det_bump_sharp_img = metadata.load_existing_image(
            maps.get('detail_bump_sharp_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        if det_bump_img:
            group_node.inputs[11].default_value = 1  # Use Detail bump
            det_bump_node = _create_image_node(
                node_tree,
                det_bump_img,
                os.path.basename(maps['detail_bump_path']),
                (-460.0, -860.0),
                uv_output=det_uv_out,
            )
            node_tree.links.new(det_bump_node.outputs['Color'], group_node.inputs[12])
            node_tree.links.new(det_bump_node.outputs['Alpha'], group_node.inputs[13])

            if det_bump_sharp_img:
                det_bump_s_node = _create_image_node(
                    node_tree,
                    det_bump_sharp_img,
                    os.path.basename(maps['detail_bump_sharp_path']),
                    (-460.0, -1200.0),
                    uv_output=det_uv_out,
                )
                node_tree.links.new(det_bump_s_node.outputs['Color'], group_node.inputs[14])
        else:
            group_node.inputs[11].default_value = 0
    else:
        group_node.inputs[8].default_value = 0
        group_node.inputs[11].default_value = 0

    return group_node, diff_node


def _setup_advanced_shading(
    bpy_material,
    rel_tex,
    diff_img,
    maps,
    uv_map_name=None,
    connect_alpha=True,
):
    node_tree = bpy_material.node_tree
    node_tree.nodes.clear()

    # Output node
    out_node = node_tree.nodes.new('ShaderNodeOutputMaterial')
    out_node.location = (620.0, 300.0)
    out_node.select = False

    # Advanced Shading group node
    group_tree = advanced.get_advanced_shading_group()
    group_node = node_tree.nodes.new('ShaderNodeGroup')
    group_node.name = 'Base Shading'
    group_node.label = 'Base Shading'
    group_node.node_tree = group_tree
    group_node.location = (40.0, 300.0)
    group_node.width = 350.0
    group_node.select = False

    # Optional UV node
    uv_node = None
    uv_out = None
    if uv_map_name:
        uv_node = _create_uv_node(node_tree, uv_map_name, (-920.0, 420.0))
        uv_out = uv_node.outputs['UV']

    # Diffuse texture node (sRGB)
    diff_label = rel_tex or (diff_img.name if diff_img else 'Diffuse')
    diff_node = _create_image_node(node_tree, diff_img, diff_label, (-460.0, 520.0), uv_output=uv_out)
    node_tree.nodes.active = diff_node

    node_tree.links.new(diff_node.outputs['Color'], group_node.inputs[1])

    # Connect shader output (with optional alpha transparency support)
    if connect_alpha:
        mix_shader = node_tree.nodes.new('ShaderNodeMixShader')
        mix_shader.location = (430.0, 300.0)
        mix_shader.select = False
        transp = node_tree.nodes.new('ShaderNodeBsdfTransparent')
        transp.location = (220.0, 460.0)
        transp.select = False
        node_tree.links.new(diff_node.outputs['Alpha'], mix_shader.inputs['Fac'])
        node_tree.links.new(transp.outputs['BSDF'], mix_shader.inputs[1])
        node_tree.links.new(group_node.outputs[4], mix_shader.inputs[2])
        node_tree.links.new(mix_shader.outputs['Shader'], out_node.inputs['Surface'])
    else:
        node_tree.links.new(group_node.outputs[4], out_node.inputs['Surface'])

    # Load base bump & bump# (Non-Color + STRAIGHT)
    bump_img = metadata.load_existing_image(
        maps.get('bump_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )
    bump_sharp_img = metadata.load_existing_image(
        maps.get('bump_sharp_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )

    if bump_img:
        group_node.inputs[6].default_value = 2  # 2 - _bump and _bump#
        group_node.inputs[14].default_value = 1.0  # Normal strength
        bump_node = _create_image_node(
            node_tree,
            bump_img,
            os.path.basename(maps['bump_path']),
            (-460.0, 180.0),
            uv_output=uv_out,
        )
        node_tree.links.new(bump_node.outputs['Color'], group_node.inputs[10])
        node_tree.links.new(bump_node.outputs['Alpha'], group_node.inputs[11])

        if bump_sharp_img:
            bump_s_node = _create_image_node(
                node_tree,
                bump_sharp_img,
                os.path.basename(maps['bump_sharp_path']),
                (-460.0, -140.0),
                uv_output=uv_out,
            )
            node_tree.links.new(bump_s_node.outputs['Color'], group_node.inputs[12])
            node_tree.links.new(bump_s_node.outputs['Alpha'], group_node.inputs[13])
    else:
        group_node.inputs[14].default_value = 0.0

    # Load detail + detail bump/bump#
    detail_img = metadata.load_existing_image(
        maps.get('detail_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )
    if detail_img:
        group_node.inputs[18].default_value = 1
        det_mapping = _create_detail_mapping(
            node_tree,
            uv_node,
            maps.get('detail_scale', 1.0),
            (-920.0, -520.0),
        )
        det_uv_out = det_mapping.outputs['Vector']

        detail_node = _create_image_node(
            node_tree,
            detail_img,
            os.path.basename(maps['detail_path']),
            (-460.0, -520.0),
            uv_output=det_uv_out,
        )
        node_tree.links.new(detail_node.outputs['Color'], group_node.inputs[19])
        node_tree.links.new(detail_node.outputs['Alpha'], group_node.inputs[20])

        det_bump_img = metadata.load_existing_image(
            maps.get('detail_bump_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        det_bump_sharp_img = metadata.load_existing_image(
            maps.get('detail_bump_sharp_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        if det_bump_img:
            group_node.inputs[23].default_value = 1
            group_node.inputs[24].default_value = 2
            det_bump_node = _create_image_node(
                node_tree,
                det_bump_img,
                os.path.basename(maps['detail_bump_path']),
                (-460.0, -860.0),
                uv_output=det_uv_out,
            )
            node_tree.links.new(det_bump_node.outputs['Color'], group_node.inputs[27])
            node_tree.links.new(det_bump_node.outputs['Alpha'], group_node.inputs[28])

            if det_bump_sharp_img:
                det_bump_s_node = _create_image_node(
                    node_tree,
                    det_bump_sharp_img,
                    os.path.basename(maps['detail_bump_sharp_path']),
                    (-460.0, -1200.0),
                    uv_output=det_uv_out,
                )
                node_tree.links.new(det_bump_s_node.outputs['Color'], group_node.inputs[29])
        else:
            group_node.inputs[23].default_value = 0
    else:
        group_node.inputs[18].default_value = 0
        group_node.inputs[23].default_value = 0

    return group_node, diff_node


def _setup_terrain_shading(
    bpy_material,
    rel_tex,
    diff_img,
    terrain_maps,
    uv_map_name='Texture',
):
    """Build a STALKER Terrain Shading -> Basic Shading material with exact R/G/B/A layers from shaders.xr."""
    node_tree = bpy_material.node_tree
    node_tree.nodes.clear()

    out_node = node_tree.nodes.new('ShaderNodeOutputMaterial')
    out_node.location = (860.0, 200.0)
    out_node.select = False

    basic_node = node_tree.nodes.new('ShaderNodeGroup')
    basic_node.name = 'Basic Shading'
    basic_node.label = 'Basic Shading'
    basic_node.node_tree = basic.get_basic_shading_group()
    basic_node.location = (420.0, 200.0)
    basic_node.width = 340.0
    basic_node.select = False
    basic_node.inputs[2].default_value = 1  # Use Bump from Terrain Shading
    basic_node.inputs[7].default_value = 0  # Detail off (handled by Terrain Shading)
    basic_node.inputs[10].default_value = 0

    terr_node = node_tree.nodes.new('ShaderNodeGroup')
    terr_node.name = 'Terrain Shading'
    terr_node.label = f'Terrain Shading ({terrain_maps.get("shader") or "auto"})'
    terr_node.node_tree = terrain.get_terrain_shading_group()
    terr_node.location = (-60.0, 200.0)
    terr_node.width = 360.0
    terr_node.select = False

    L = node_tree.links.new
    L(basic_node.outputs[0], out_node.inputs['Surface'])
    L(terr_node.outputs[0], basic_node.inputs[0])  # Color -> Diffuse
    L(terr_node.outputs[1], basic_node.inputs[3])  # RGB bump -> Bump
    L(terr_node.outputs[2], basic_node.inputs[4])  # A bump -> Bump Alpha
    L(terr_node.outputs[3], basic_node.inputs[5])  # RGB bump# -> Bump#
    L(terr_node.outputs[4], basic_node.inputs[6])  # A bump# -> Bump# Alpha

    # Base UV for terrain map + mask
    uv_node = _create_uv_node(node_tree, uv_map_name or 'Texture', (-1420.0, 560.0))
    uv_out = uv_node.outputs['UV']

    # Terrain Color map (terrain_<level>.dds, sRGB)
    diff_label = rel_tex or (diff_img.name if diff_img else 'Terrain Color')
    diff_node = _create_image_node(node_tree, diff_img, diff_label, (-620.0, 720.0), uv_output=uv_out)
    node_tree.nodes.active = diff_node
    L(diff_node.outputs['Color'], terr_node.inputs[22])  # Terrain color RGB
    L(diff_node.outputs['Alpha'], terr_node.inputs[23])  # Terrain color A

    # Terrain Mask map (terrain_<level>_mask.dds, Non-Color + STRAIGHT!)
    mask_img = metadata.load_existing_image(
        terrain_maps.get('mask_path'),
        colorspace='Non-Color',
        alpha_mode='STRAIGHT',
    )
    if mask_img is not None:
        mask_node = _create_image_node(
            node_tree,
            mask_img,
            os.path.basename(terrain_maps['mask_path']),
            (-620.0, 420.0),
            uv_output=uv_out,
        )
        L(mask_node.outputs['Color'], terr_node.inputs[20])  # RGB mask
        L(mask_node.outputs['Alpha'], terr_node.inputs[21])  # A mask

    # Detail UV tiling mapping (shared by all 4 R/G/B/A terrain layers)
    det_mapping = _create_detail_mapping(
        node_tree,
        uv_node,
        terrain_maps.get('detail_scale', 60.0),
        (-1180.0, -160.0),
    )
    det_mapping.name = 'Terrain Detail Scale'
    det_mapping.label = 'Terrain Detail Scale'
    det_uv_out = det_mapping.outputs['Vector']

    # Wire exact R, G, B, A detail textures + Non-Color bump & bump#
    channel_specs = (
        ('r', 0, 'R', 80.0),
        ('g', 5, 'G', -340.0),
        ('b', 10, 'B', -760.0),
        ('a', 15, 'A', -1180.0),
    )
    channels = terrain_maps.get('channels', {})
    for ch_key, base_idx, ch_label, y_pos in channel_specs:
        ch = channels.get(ch_key) or {}
        det_img = metadata.load_existing_image(
            ch.get('path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        if det_img is not None:
            d_node = _create_image_node(
                node_tree,
                det_img,
                f'[{ch_label}] {os.path.basename(ch["path"])}',
                (-920.0, y_pos),
                uv_output=det_uv_out,
            )
            L(d_node.outputs['Color'], terr_node.inputs[base_idx])

        b_img = metadata.load_existing_image(
            ch.get('bump_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        if b_img is not None:
            b_node = _create_image_node(
                node_tree,
                b_img,
                f'[{ch_label}] {os.path.basename(ch["bump_path"])}',
                (-640.0, y_pos),
                uv_output=det_uv_out,
            )
            L(b_node.outputs['Color'], terr_node.inputs[base_idx + 1])
            L(b_node.outputs['Alpha'], terr_node.inputs[base_idx + 2])

        bs_img = metadata.load_existing_image(
            ch.get('bump_sharp_path'),
            colorspace='Non-Color',
            alpha_mode='STRAIGHT',
        )
        if bs_img is not None:
            bs_node = _create_image_node(
                node_tree,
                bs_img,
                f'[{ch_label}] {os.path.basename(ch["bump_sharp_path"])}',
                (-360.0, y_pos),
                uv_output=det_uv_out,
            )
            L(bs_node.outputs['Color'], terr_node.inputs[base_idx + 3])
            L(bs_node.outputs['Alpha'], terr_node.inputs[base_idx + 4])

    return basic_node, diff_node


def setup_stalker_material(
    bpy_material,
    rel_tex,
    context,
    diff_img=None,
    uv_map_name=None,
    connect_alpha=True,
    mode=None,
    engine_shader=None,
):
    """Build a STALKER Shading material with auto-loaded bump, bump#, detail, or Terrain RGBA maps."""
    if mode is None:
        mode = get_preferred_shader_mode()

    compat.ensure_material_nodes(bpy_material, clip_alpha=True)

    if diff_img is None and rel_tex and context is not None:
        diff_img = context.image(rel_tex)

    # Auto-detect multi-layer X-Ray Terrain (BmmD in shaders.xr / terrain_*_mask.dds)
    esh = engine_shader or getattr(getattr(bpy_material, 'xray', None), 'eshader', '')
    terrain_maps = metadata.resolve_terrain_maps(
        context,
        rel_tex,
        engine_shader=esh,
        diff_img=diff_img,
    )
    if terrain_maps is not None:
        _setup_terrain_shading(
            bpy_material,
            rel_tex,
            diff_img,
            terrain_maps,
            uv_map_name=uv_map_name or 'Texture',
        )
        return diff_img

    # Auto-detect X-Ray water surfaces (water\water_*, effects\water)
    if extras.is_water_material(bpy_material, rel_tex=rel_tex, eshader=esh):
        extras.apply_water_shading(bpy_material)
        return diff_img

    maps = metadata.resolve_texture_maps(
        context,
        rel_tex,
        diff_img=diff_img,
        load_detail=_get_auto_detail(),
    )

    if mode == 'STALKER_ADVANCED':
        _setup_advanced_shading(
            bpy_material,
            rel_tex,
            diff_img,
            maps,
            uv_map_name=uv_map_name,
            connect_alpha=connect_alpha,
        )
    else:
        _setup_basic_shading(
            bpy_material,
            rel_tex,
            diff_img,
            maps,
            uv_map_name=uv_map_name,
            connect_alpha=connect_alpha,
        )

    return diff_img


def find_diffuse_texture_node(node_tree):
    """Find the diffuse ShaderNodeTexImage connected to the active Material Output."""
    if not node_tree:
        return None

    for node in node_tree.nodes:
        if node.type != 'OUTPUT_MATERIAL' or not node.is_active_output:
            continue
        links = node.inputs['Surface'].links
        if not links:
            continue
        shader_node = links[0].from_node

        # Unwrap MixShader (used when Advanced Shading wraps alpha transparency)
        candidates = [shader_node]
        if shader_node.type == 'MIX_SHADER':
            for idx in (2, 1):
                if idx < len(shader_node.inputs) and shader_node.inputs[idx].links:
                    candidates.append(shader_node.inputs[idx].links[0].from_node)

        for cand in candidates:
            if cand.type in utils.version.IMAGE_NODES:
                return cand
            for sock_name in DIFFUSE_INPUT_NAMES:
                tex_input = cand.inputs.get(sock_name)
                if tex_input and tex_input.links:
                    from_node = tex_input.links[0].from_node
                    if from_node.type in utils.version.IMAGE_NODES:
                        return from_node
                    # Unwrap Terrain Shading -> Terrain color RGB (input[22])
                    if (
                        from_node.type == 'GROUP'
                        and getattr(from_node, 'node_tree', None)
                        and from_node.node_tree.name.startswith('Terrain Shading')
                        and len(from_node.inputs) > 22
                        and from_node.inputs[22].links
                    ):
                        terr_img_node = from_node.inputs[22].links[0].from_node
                        if terr_img_node.type in utils.version.IMAGE_NODES:
                            return terr_img_node

    return None
