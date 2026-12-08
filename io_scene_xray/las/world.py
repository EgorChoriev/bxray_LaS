# standart modules
import os

# blender modules
import bpy

# addon modules
from ..shading import compat


IMGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'imgs')
WORLD_NAME = 'LAS World'

# Semantic node names for live N-panel controls
NODE_OUT = 'LAS_World_Output'
NODE_SKY_TEX = 'LAS_Sky_Tex'
NODE_SKY_TEX_NEXT = 'LAS_Sky_Tex_Next'
NODE_SKY_BLEND = 'LAS_Sky_Blend'
NODE_SKY_MAP = 'LAS_Sky_Mapping'
NODE_SKY_BG = 'LAS_Sky_BG'
NODE_IBL_TEX = 'LAS_IBL_Tex'
NODE_IBL_TEX_NEXT = 'LAS_IBL_Tex_Next'
NODE_IBL_BLEND = 'LAS_IBL_Blend'
NODE_IBL_MAP = 'LAS_IBL_Mapping'
NODE_IBL_HSV = 'LAS_IBL_HSV'
NODE_IBL_GAMMA = 'LAS_IBL_Gamma'
NODE_IBL_BC = 'LAS_IBL_BC'
NODE_IBL_TINT = 'LAS_IBL_Tint'
NODE_IBL_BG_MAIN = 'LAS_IBL_BG_Main'
NODE_IBL_BG_TINT = 'LAS_IBL_BG_Tint'
NODE_IBL_MIX = 'LAS_IBL_Mix'
NODE_SHADOW_BG = 'LAS_Shadow_BG'
NODE_CAM_MIX = 'LAS_Camera_Mix'
NODE_SHADOW_MIX = 'LAS_Shadow_Mix'
NODE_FINAL_MIX = 'LAS_Final_Mix'


def _load_preset_image(filename):
    path = os.path.join(IMGS_DIR, filename)
    if not os.path.isfile(path):
        return None
    img = bpy.data.images.load(path, check_existing=True)
    try:
        img.source = 'FILE'
    except (AttributeError, TypeError):
        pass
    compat.set_colorspace(img, 'sRGB')
    compat.set_alpha_mode(img, 'STRAIGHT')
    return img


def _new_env_node(tree, name, image, location):
    node = tree.nodes.new('ShaderNodeTexEnvironment')
    node.name = name
    node.location = location
    node.width = 240.0
    node.interpolation = 'Linear'
    node.projection = 'EQUIRECTANGULAR'
    if image is not None:
        node.image = image
    compat.setup_image_node_defaults(node)
    return node


def _new_mix_rgba(tree, name, location, factor=0.0):
    node = tree.nodes.new('ShaderNodeMix')
    node.name = name
    node.blend_type = 'MIX'
    node.clamp_factor = True
    node.clamp_result = False
    node.data_type = 'RGBA'
    node.factor_mode = 'UNIFORM'
    node.location = location
    node.inputs[0].default_value = factor
    return node


def find_las_world_nodes(world):
    """Return dict of LAS World control nodes if the world uses LAS setup, else None."""
    if not world or not getattr(world, 'node_tree', None):
        return None
    nodes = world.node_tree.nodes
    sky_tex = nodes.get(NODE_SKY_TEX)
    sky_bg = nodes.get(NODE_SKY_BG)
    if not sky_tex or not sky_bg:
        return None
    return {
        'output': nodes.get(NODE_OUT),
        'sky_tex': sky_tex,
        'sky_tex_next': nodes.get(NODE_SKY_TEX_NEXT),
        'sky_blend': nodes.get(NODE_SKY_BLEND),
        'sky_map': nodes.get(NODE_SKY_MAP),
        'sky_bg': sky_bg,
        'ibl_tex': nodes.get(NODE_IBL_TEX),
        'ibl_tex_next': nodes.get(NODE_IBL_TEX_NEXT),
        'ibl_blend': nodes.get(NODE_IBL_BLEND),
        'ibl_map': nodes.get(NODE_IBL_MAP),
        'ibl_hsv': nodes.get(NODE_IBL_HSV),
        'ibl_gamma': nodes.get(NODE_IBL_GAMMA),
        'ibl_bc': nodes.get(NODE_IBL_BC),
        'ibl_tint': nodes.get(NODE_IBL_TINT),
        'ibl_bg_main': nodes.get(NODE_IBL_BG_MAIN),
        'ibl_bg_tint': nodes.get(NODE_IBL_BG_TINT),
        'ibl_mix': nodes.get(NODE_IBL_MIX),
        'shadow_bg': nodes.get(NODE_SHADOW_BG),
        'final_mix': nodes.get(NODE_FINAL_MIX),
    }


def _configure_world_props(world):
    for attr, val in (
        ('sun_angle', 0.009180432),
        ('sun_shadow_filter_radius', 1.0),
        ('sun_shadow_jitter_overblur', 0.0),
        ('sun_shadow_maximum_resolution', 0.001),
        ('sun_threshold', 10.0),
        ('use_eevee_finite_volume', False),
        ('use_sun_shadow', True),
        ('use_sun_shadow_jitter', False),
        ('probe_resolution', '1024'),
        ('color', (0.05087609, 0.05087609, 0.05087609)),
    ):
        if hasattr(world, attr):
            try:
                setattr(world, attr, val)
            except (AttributeError, TypeError, ValueError):
                pass


def build_las_world_nodes(
    world,
    sky_image=None,
    ibl_image=None,
    sky_image_next=None,
    ibl_image_next=None,
    blend_factor=0.0,
    horizon_z=0.0,
    rot_z=0.0,
):
    """Build LAS World node tree with X-Ray sky2.ps dual-skybox crossfade support."""
    compat.ensure_material_nodes(world, clip_alpha=False)
    _configure_world_props(world)

    nt = world.node_tree
    nt.nodes.clear()

    # Output
    out_node = nt.nodes.new('ShaderNodeOutputWorld')
    out_node.name = NODE_OUT
    out_node.is_active_output = True
    out_node.target = 'ALL'
    out_node.location = (1180.0, 120.0)

    # --- IBL / Lighting branch (with dual-skybox blend like X-Ray sky2.ps) ---
    ibl_tc = nt.nodes.new('ShaderNodeTexCoord')
    ibl_tc.name = 'LAS_IBL_TexCoord'
    ibl_tc.location = (-1160.0, 40.0)

    ibl_map = nt.nodes.new('ShaderNodeMapping')
    ibl_map.name = NODE_IBL_MAP
    ibl_map.vector_type = 'TEXTURE'
    ibl_map.location = (-960.0, 40.0)
    ibl_map.inputs['Location'].default_value = (0.0, 0.0, horizon_z)
    ibl_map.inputs['Rotation'].default_value = (0.0, 0.0, rot_z)
    ibl_map.inputs['Scale'].default_value = (1.0, 1.0, 1.0)

    ibl_tex = _new_env_node(nt, NODE_IBL_TEX, ibl_image, (-720.0, 160.0))
    ibl_tex_next = _new_env_node(nt, NODE_IBL_TEX_NEXT, ibl_image_next or ibl_image, (-720.0, -140.0))
    ibl_blend = _new_mix_rgba(nt, NODE_IBL_BLEND, (-440.0, 60.0), factor=blend_factor)

    ibl_hsv = nt.nodes.new('ShaderNodeHueSaturation')
    ibl_hsv.name = NODE_IBL_HSV
    ibl_hsv.location = (-220.0, 260.0)
    ibl_hsv.inputs[0].default_value = 0.5   # Hue
    ibl_hsv.inputs[1].default_value = 1.2   # Saturation
    ibl_hsv.inputs[2].default_value = 0.8   # Value
    ibl_hsv.inputs[3].default_value = 0.0   # Fac

    ibl_gamma = nt.nodes.new('ShaderNodeGamma')
    ibl_gamma.name = NODE_IBL_GAMMA
    ibl_gamma.location = (-20.0, 260.0)
    ibl_gamma.inputs[1].default_value = 1.1

    ibl_bc = nt.nodes.new('ShaderNodeBrightContrast')
    ibl_bc.name = NODE_IBL_BC
    ibl_bc.location = (160.0, 260.0)
    ibl_bc.inputs[1].default_value = 0.3    # Bright
    ibl_bc.inputs[2].default_value = 0.2    # Contrast

    ibl_bg_main = nt.nodes.new('ShaderNodeBackground')
    ibl_bg_main.name = NODE_IBL_BG_MAIN
    ibl_bg_main.location = (360.0, 260.0)
    ibl_bg_main.inputs['Strength'].default_value = 1.7

    ibl_tint = nt.nodes.new('ShaderNodeMix')
    ibl_tint.name = NODE_IBL_TINT
    ibl_tint.blend_type = 'MULTIPLY'
    ibl_tint.clamp_factor = True
    ibl_tint.clamp_result = False
    ibl_tint.data_type = 'RGBA'
    ibl_tint.factor_mode = 'UNIFORM'
    ibl_tint.location = (60.0, 0.0)
    ibl_tint.inputs[0].default_value = 0.5
    ibl_tint.inputs[7].default_value = (0.44860148, 0.45343611, 1.0, 1.0)

    ibl_bg_tint = nt.nodes.new('ShaderNodeBackground')
    ibl_bg_tint.name = NODE_IBL_BG_TINT
    ibl_bg_tint.location = (360.0, 20.0)
    ibl_bg_tint.inputs['Strength'].default_value = 1.9

    ibl_mix = nt.nodes.new('ShaderNodeMixShader')
    ibl_mix.name = NODE_IBL_MIX
    ibl_mix.location = (560.0, 180.0)
    ibl_mix.inputs[0].default_value = 0.5

    # --- Camera-Visible Skybox branch (dual-skybox crossfade) ---
    frame_sky = nt.nodes.new('NodeFrame')
    frame_sky.name = 'LAS_Sky_Frame'
    frame_sky.label = 'Visible Skybox (sky0 / sky1 blend)'
    frame_sky.label_size = 20
    frame_sky.shrink = True

    sky_tc = nt.nodes.new('ShaderNodeTexCoord')
    sky_tc.name = 'LAS_Sky_TexCoord'
    sky_tc.parent = frame_sky
    sky_tc.location = (-800.0, 680.0)

    sky_map = nt.nodes.new('ShaderNodeMapping')
    sky_map.name = NODE_SKY_MAP
    sky_map.vector_type = 'TEXTURE'
    sky_map.parent = frame_sky
    sky_map.location = (-600.0, 680.0)
    sky_map.inputs['Location'].default_value = (0.0, 0.0, horizon_z)
    sky_map.inputs['Rotation'].default_value = (0.0, 0.0, rot_z)
    sky_map.inputs['Scale'].default_value = (1.0, 1.0, 1.0)

    sky_tex = _new_env_node(nt, NODE_SKY_TEX, sky_image, (-360.0, 820.0))
    sky_tex.parent = frame_sky

    sky_tex_next = _new_env_node(nt, NODE_SKY_TEX_NEXT, sky_image_next or sky_image, (-360.0, 520.0))
    sky_tex_next.parent = frame_sky

    sky_blend = _new_mix_rgba(nt, NODE_SKY_BLEND, (-80.0, 680.0), factor=blend_factor)
    sky_blend.parent = frame_sky

    sky_bg = nt.nodes.new('ShaderNodeBackground')
    sky_bg.name = NODE_SKY_BG
    sky_bg.parent = frame_sky
    sky_bg.location = (180.0, 680.0)
    sky_bg.inputs['Strength'].default_value = 1.1

    # --- Light Path separation ---
    lp = nt.nodes.new('ShaderNodeLightPath')
    lp.name = 'LAS_LightPath'
    lp.location = (360.0, 500.0)

    cam_mix = nt.nodes.new('ShaderNodeMixShader')
    cam_mix.name = NODE_CAM_MIX
    cam_mix.location = (780.0, 320.0)

    shadow_bg = nt.nodes.new('ShaderNodeBackground')
    shadow_bg.name = NODE_SHADOW_BG
    shadow_bg.location = (360.0, -140.0)
    shadow_bg.inputs['Strength'].default_value = 0.0

    shadow_mix = nt.nodes.new('ShaderNodeMixShader')
    shadow_mix.name = NODE_SHADOW_MIX
    shadow_mix.location = (780.0, 20.0)

    final_mix = nt.nodes.new('ShaderNodeMixShader')
    final_mix.name = NODE_FINAL_MIX
    final_mix.location = (980.0, 140.0)
    final_mix.inputs[0].default_value = 0.0

    # Wire links
    L = nt.links.new
    L(ibl_tc.outputs['Generated'], ibl_map.inputs['Vector'])
    L(ibl_map.outputs['Vector'], ibl_tex.inputs['Vector'])
    L(ibl_map.outputs['Vector'], ibl_tex_next.inputs['Vector'])
    L(ibl_tex.outputs['Color'], ibl_blend.inputs[6])
    L(ibl_tex_next.outputs['Color'], ibl_blend.inputs[7])

    L(ibl_blend.outputs[2], ibl_hsv.inputs['Color'])
    L(ibl_hsv.outputs['Color'], ibl_gamma.inputs['Color'])
    L(ibl_gamma.outputs['Color'], ibl_bc.inputs['Color'])
    L(ibl_bc.outputs['Color'], ibl_bg_main.inputs['Color'])

    L(ibl_blend.outputs[2], ibl_tint.inputs[6])
    L(ibl_tint.outputs[2], ibl_bg_tint.inputs['Color'])
    L(ibl_tint.outputs[2], shadow_bg.inputs['Color'])

    L(ibl_bg_main.outputs['Background'], ibl_mix.inputs[1])
    L(ibl_bg_tint.outputs['Background'], ibl_mix.inputs[2])

    L(sky_tc.outputs['Generated'], sky_map.inputs['Vector'])
    L(sky_map.outputs['Vector'], sky_tex.inputs['Vector'])
    L(sky_map.outputs['Vector'], sky_tex_next.inputs['Vector'])
    L(sky_tex.outputs['Color'], sky_blend.inputs[6])
    L(sky_tex_next.outputs['Color'], sky_blend.inputs[7])
    L(sky_blend.outputs[2], sky_bg.inputs['Color'])

    L(lp.outputs['Is Camera Ray'], cam_mix.inputs['Fac'])
    L(ibl_mix.outputs['Shader'], cam_mix.inputs[1])
    L(sky_bg.outputs['Background'], cam_mix.inputs[2])

    L(lp.outputs['Is Shadow Ray'], shadow_mix.inputs['Fac'])
    L(ibl_mix.outputs['Shader'], shadow_mix.inputs[1])
    L(shadow_bg.outputs['Background'], shadow_mix.inputs[2])

    L(cam_mix.outputs['Shader'], final_mix.inputs[1])
    L(shadow_mix.outputs['Shader'], final_mix.inputs[2])
    L(final_mix.outputs['Shader'], out_node.inputs['Surface'])

    return find_las_world_nodes(world)


def setup_las_world(
    scene,
    skybox_image=None,
    skybox_image_next=None,
    blend_factor=0.0,
    use_for_lighting=True,
    use_preset=False,
):
    """Create or update LAS World on the current scene and assign skybox texture(s)."""
    world = scene.world
    nodes_dict = find_las_world_nodes(world)

    # Upgrade legacy single-skybox LAS World cleanly if dual-skybox blend nodes are missing
    needs_rebuild = (nodes_dict is None) or (nodes_dict.get('sky_blend') is None)

    if needs_rebuild:
        existing_world = bpy.data.worlds.get(WORLD_NAME)
        existing_nodes = find_las_world_nodes(existing_world) if existing_world else None
        if existing_nodes is not None and existing_nodes.get('sky_blend') is not None:
            world = existing_world
            scene.world = world
            nodes_dict = existing_nodes
        else:
            if world is None or (nodes_dict is None):
                world = existing_world if existing_world is not None else bpy.data.worlds.new(name=WORLD_NAME)
            scene.world = world
            preset_sky = _load_preset_image('output_skybox.targa')
            preset_ibl = _load_preset_image('r1.targa') or preset_sky
            nodes_dict = build_las_world_nodes(
                world,
                sky_image=skybox_image or preset_sky,
                sky_image_next=skybox_image_next or skybox_image or preset_sky,
                ibl_image=(skybox_image if (skybox_image and use_for_lighting) else preset_ibl),
                ibl_image_next=(
                    (skybox_image_next or skybox_image) if (skybox_image and use_for_lighting) else preset_ibl
                ),
                blend_factor=blend_factor,
                horizon_z=(0.15 if (use_preset and skybox_image is None) else 0.0),
                rot_z=(2.0 if (use_preset and skybox_image is None) else 0.0),
            )
            return world, nodes_dict

    # Update existing dual-skybox LAS World
    if use_preset and skybox_image is None:
        preset_sky = _load_preset_image('output_skybox.targa')
        preset_ibl = _load_preset_image('r1.targa') or preset_sky
        if preset_sky and nodes_dict['sky_tex']:
            nodes_dict['sky_tex'].image = preset_sky
        if preset_sky and nodes_dict['sky_tex_next']:
            nodes_dict['sky_tex_next'].image = preset_sky
        if preset_ibl and nodes_dict['ibl_tex']:
            nodes_dict['ibl_tex'].image = preset_ibl
        if preset_ibl and nodes_dict['ibl_tex_next']:
            nodes_dict['ibl_tex_next'].image = preset_ibl
        if nodes_dict['sky_blend']:
            nodes_dict['sky_blend'].inputs[0].default_value = 0.0
        if nodes_dict['ibl_blend']:
            nodes_dict['ibl_blend'].inputs[0].default_value = 0.0
        if nodes_dict['sky_map']:
            nodes_dict['sky_map'].inputs['Location'].default_value[2] = 0.15
            nodes_dict['sky_map'].inputs['Rotation'].default_value[2] = 2.0
    elif skybox_image is not None:
        img_next = skybox_image_next or skybox_image
        bf = max(0.0, min(1.0, float(blend_factor))) if skybox_image_next is not None else 0.0
        if nodes_dict['sky_tex']:
            nodes_dict['sky_tex'].image = skybox_image
        if nodes_dict['sky_tex_next']:
            nodes_dict['sky_tex_next'].image = img_next
        if nodes_dict['sky_blend']:
            nodes_dict['sky_blend'].inputs[0].default_value = bf
        if use_for_lighting:
            if nodes_dict['ibl_tex']:
                nodes_dict['ibl_tex'].image = skybox_image
            if nodes_dict['ibl_tex_next']:
                nodes_dict['ibl_tex_next'].image = img_next
            if nodes_dict['ibl_blend']:
                nodes_dict['ibl_blend'].inputs[0].default_value = bf
        if nodes_dict['sky_map']:
            nodes_dict['sky_map'].inputs['Location'].default_value[2] = 0.0
        if nodes_dict['ibl_map']:
            nodes_dict['ibl_map'].inputs['Location'].default_value[2] = 0.0

    return world, nodes_dict
