# blender modules
import bpy

# addon modules
from ..shading import compat


POSTFX_GROUP_NAME = 'StalkerPostFX'
XRAY_FOG_GROUP_NAME = 'XRayExactFog'
COMP_GROUP_NAME = 'LAS Compositing'

NODE_RLAYERS = 'LAS_RenderLayers'
NODE_POSTFX = 'LAS_PostFX'
NODE_GLARE = 'LAS_Glare'
NODE_OUTPUT = 'LAS_Output'
NODE_VIEWER = 'LAS_Viewer'

_GLARE_TYPE_5X = {
    'BLOOM': 'Bloom',
    'GHOSTS': 'Ghosts',
    'STREAKS': 'Streaks',
    'FOG_GLOW': 'Fog Glow',
    'SIMPLE_STAR': 'Simple Star',
    'SUN_BEAMS': 'Sun Beams',
    'KERNEL': 'Kernel',
}

_GLARE_QUALITY_5X = {
    'HIGH': 'High',
    'MEDIUM': 'Medium',
    'LOW': 'Low',
}


def _set_input(node, name_or_idx, value):
    sock = None
    if isinstance(name_or_idx, str):
        sock = node.inputs.get(name_or_idx)
    elif isinstance(name_or_idx, int) and 0 <= name_or_idx < len(node.inputs):
        sock = node.inputs[name_or_idx]
    if sock is not None and hasattr(sock, 'default_value'):
        try:
            sock.default_value = value
        except (AttributeError, TypeError, ValueError):
            pass


def configure_glare_node(
    glare,
    glare_type='BLOOM',
    quality='MEDIUM',
    threshold=1.0,
    smoothness=0.1,
    clamp=False,
    maximum=10.0,
    strength=1.0,
    saturation=1.0,
    tint=(1.0, 1.0, 1.0, 1.0),
    size=0.6867,
    streaks=4,
    streaks_angle=0.0,
    iterations=3,
    fade=0.9,
    color_modulation=0.25,
    diagonal=True,
):
    """Configure CompositorNodeGlare safely across Blender 4.x and 5.x."""
    if 'Type' in glare.inputs:
        _set_input(glare, 'Type', _GLARE_TYPE_5X.get(glare_type, glare_type))
        _set_input(glare, 'Quality', _GLARE_QUALITY_5X.get(quality, quality))
    else:
        if hasattr(glare, 'glare_type'):
            try:
                glare.glare_type = glare_type
            except TypeError:
                pass
        if hasattr(glare, 'quality'):
            try:
                glare.quality = quality
            except TypeError:
                pass

    for names, val in (
        (('Threshold', 'Highlights Threshold'), threshold),
        (('Smoothness', 'Highlights Smoothness'), smoothness),
        (('Clamp', 'Clamp Highlights'), clamp),
        (('Maximum', 'Maximum Highlights'), maximum),
        (('Strength',), strength),
        (('Saturation',), saturation),
        (('Tint',), tint),
        (('Size',), size),
        (('Streaks',), streaks),
        (('Streaks Angle',), streaks_angle),
        (('Iterations',), iterations),
        (('Fade',), fade),
        (('Color Modulation',), color_modulation),
        (('Diagonal', 'Diagonal Star'), diagonal),
    ):
        for n in names:
            if n in glare.inputs:
                _set_input(glare, n, val)
                break


def _new_mix_rgba(tree, name, blend_type='MIX', factor=None, b_color=None, hide=False):
    node = tree.nodes.new('ShaderNodeMix')
    node.name = name
    node.hide = hide
    node.blend_type = blend_type
    node.clamp_factor = True
    node.clamp_result = False
    node.data_type = 'RGBA'
    node.factor_mode = 'UNIFORM'
    if factor is not None:
        node.inputs[0].default_value = factor
    if b_color is not None:
        node.inputs[7].default_value = b_color
    return node


def _new_math(tree, name, operation, use_clamp=False, val0=None, val1=None):
    node = tree.nodes.new('ShaderNodeMath')
    node.name = name
    node.operation = operation
    node.use_clamp = use_clamp
    if val0 is not None:
        node.inputs[0].default_value = val0
    if val1 is not None:
        node.inputs[1].default_value = val1
    return node


def _new_color_ramp(tree, name, pos0, col0, pos1, col1):
    node = tree.nodes.new('ShaderNodeValToRGB')
    node.name = name
    cr = node.color_ramp
    cr.color_mode = 'RGB'
    cr.hue_interpolation = 'NEAR'
    cr.interpolation = 'LINEAR'
    cr.elements.remove(cr.elements[0])
    e0 = cr.elements[0]
    e0.position = pos0
    e0.color = col0
    e1 = cr.elements.new(pos1)
    e1.color = col1
    return node


def get_xray_exact_fog_group():
    """Return (or create once) the 1:1 X-Ray Engine (r3/combine_1.ps) distance fog CompositorNodeTree.

    Implements exact X-Ray fog math:
      fog      = saturate(pow(Mist, Fog_Curve) * Fog_Strength)
      color    = lerp(Image, Fog_Color, fog)             # real MIX (works day AND night!)
      skyblend = saturate(fog * fog * Sky_Blend)         # horizon smoothly melts into skybox
      geom     = lerp(color, Environment, skyblend)
      sky      = lerp(Image, Fog_Color, Sky_Haze)        # skybox stays crisp (not painted over!)
      output   = (Mist > 0.999) ? sky : geom
    """
    existing = bpy.data.node_groups.get(XRAY_FOG_GROUP_NAME)
    if existing is not None:
        return existing

    ng = bpy.data.node_groups.new(type='CompositorNodeTree', name=XRAY_FOG_GROUP_NAME)
    ng.default_group_node_width = 220

    # Outputs & Inputs
    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketColor', 'Image', default_value=(0.8, 0.8, 0.8, 1.0))

    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Image', default_value=(1.0, 1.0, 1.0, 1.0))
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloatFactor', 'Mist',
        default_value=0.0, min_value=0.0, max_value=1.0,
    )
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Environment', default_value=(0.3, 0.35, 0.4, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Fog Color', default_value=(0.305, 0.328, 0.367, 1.0))
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloat', 'Fog Strength',
        default_value=1.0, min_value=0.0, max_value=2.0,
    )
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloat', 'Fog Curve',
        default_value=1.0, min_value=0.2, max_value=3.0,
    )
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloatFactor', 'Horizon Sky Blend',
        default_value=0.75, min_value=0.0, max_value=1.0,
    )
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloatFactor', 'Sky Haze',
        default_value=0.0, min_value=0.0, max_value=1.0,
    )

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1000.0, 0.0)

    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (760.0, 0.0)

    # 1. Detect sky pixels (Mist >= 0.999)
    is_sky = _new_math(ng, 'IsSky', 'GREATER_THAN', use_clamp=True, val1=0.999)
    is_sky.location = (-680.0, 260.0)

    # 2. Curve + Strength: fog = saturate(pow(Mist, Curve) * Strength)
    mist_pow = _new_math(ng, 'MistPower', 'POWER', use_clamp=True)
    mist_pow.location = (-680.0, -40.0)

    fog_amt = _new_math(ng, 'FogAmount', 'MULTIPLY', use_clamp=True)
    fog_amt.location = (-460.0, -40.0)

    # 3. Exact combine_1.ps: color = lerp(Image, Fog_Color, fog)
    mix_fog = _new_mix_rgba(ng, 'MixGeometryFog', 'MIX')
    mix_fog.location = (-160.0, 60.0)

    # 4. Exact combine_1.ps: skyblend = saturate(fog * fog) * Horizon_Sky_Blend
    fog_sq = _new_math(ng, 'FogSquared', 'MULTIPLY', use_clamp=True)
    fog_sq.location = (-220.0, -240.0)

    sky_blend_fac = _new_math(ng, 'SkyBlendFac', 'MULTIPLY', use_clamp=True)
    sky_blend_fac.location = (0.0, -240.0)

    mix_horizon = _new_mix_rgba(ng, 'MixHorizonSky', 'MIX')
    mix_horizon.location = (220.0, -40.0)

    # 5. Sky preservation (+ optional subtle Sky Haze)
    mix_sky_haze = _new_mix_rgba(ng, 'MixSkyHaze', 'MIX')
    mix_sky_haze.location = (220.0, 240.0)

    # 6. Combine geometry (fogged + horizon blended) and preserved skybox
    mix_final = _new_mix_rgba(ng, 'MixGeomAndSky', 'MIX')
    mix_final.location = (500.0, 60.0)

    L = ng.links.new
    L(g_in.outputs[1], is_sky.inputs[0])        # Mist > 0.999

    L(g_in.outputs[1], mist_pow.inputs[0])      # Mist
    L(g_in.outputs[5], mist_pow.inputs[1])      # Fog Curve
    L(mist_pow.outputs[0], fog_amt.inputs[0])
    L(g_in.outputs[4], fog_amt.inputs[1])       # Fog Strength

    L(fog_amt.outputs[0], mix_fog.inputs[0])
    L(g_in.outputs[0], mix_fog.inputs[6])       # Image
    L(g_in.outputs[3], mix_fog.inputs[7])       # Fog Color

    L(fog_amt.outputs[0], fog_sq.inputs[0])
    L(fog_amt.outputs[0], fog_sq.inputs[1])
    L(fog_sq.outputs[0], sky_blend_fac.inputs[0])
    L(g_in.outputs[6], sky_blend_fac.inputs[1]) # Horizon Sky Blend

    L(sky_blend_fac.outputs[0], mix_horizon.inputs[0])
    L(mix_fog.outputs[2], mix_horizon.inputs[6])
    L(g_in.outputs[2], mix_horizon.inputs[7])   # Environment (skybox)

    L(g_in.outputs[7], mix_sky_haze.inputs[0])  # Sky Haze
    L(g_in.outputs[0], mix_sky_haze.inputs[6])  # Image (pure skybox)
    L(g_in.outputs[3], mix_sky_haze.inputs[7])  # Fog Color

    L(is_sky.outputs[0], mix_final.inputs[0])
    L(mix_horizon.outputs[2], mix_final.inputs[6])
    L(mix_sky_haze.outputs[2], mix_final.inputs[7])
    L(mix_final.outputs[2], g_out.inputs[0])

    return ng


def get_stalker_postfx_group():
    """Return (or create once) the LAS Classic StalkerPostFX CompositorNodeTree."""
    existing = bpy.data.node_groups.get(POSTFX_GROUP_NAME)
    if existing is not None:
        return existing

    ng = bpy.data.node_groups.new(type='CompositorNodeTree', name=POSTFX_GROUP_NAME)
    ng.default_group_node_width = 180

    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketColor', 'Image', default_value=(0.8, 0.8, 0.8, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Image', default_value=(1.0, 1.0, 1.0, 1.0))
    compat.new_group_socket(
        ng, 'INPUT', 'NodeSocketFloatFactor', 'Mist',
        default_value=0.5, min_value=0.0, max_value=1.0,
    )
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Near Fog Color', default_value=(0.3467, 0.3663, 0.4793, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Far Fog Color', default_value=(0.0908, 0.0844, 0.1441, 1.0))

    group_output = ng.nodes.new('NodeGroupOutput')
    group_output.name = 'Group Output'
    group_output.is_active_output = True
    group_output.location = (-220.0, -320.0)

    group_input = ng.nodes.new('NodeGroupInput')
    group_input.name = 'Group Input'
    group_input.location = (-2020.0, -280.0)

    aa = ng.nodes.new('CompositorNodeAntiAliasing')
    aa.name = 'Anti-Aliasing'
    aa.location = (-1800.0, 80.0)
    _set_input(aa, 1, 0.2)
    _set_input(aa, 2, 2.0)
    _set_input(aa, 3, 0.25)

    glare = ng.nodes.new('CompositorNodeGlare')
    glare.name = 'Glare'
    glare.location = (-1640.0, 80.0)
    configure_glare_node(
        glare,
        glare_type='BLOOM',
        quality='MEDIUM',
        threshold=1.0,
        smoothness=0.1,
        clamp=False,
        maximum=10.0,
        strength=1.0,
        saturation=1.0,
        tint=(1.0, 1.0, 1.0, 1.0),
        size=0.6866667,
        streaks=4,
        streaks_angle=0.0,
        iterations=3,
        fade=0.9,
        color_modulation=0.25,
        diagonal=True,
    )

    cr0 = _new_color_ramp(
        ng, 'Color Ramp',
        0.0, (0.00292245, 0.00292245, 0.00292245, 1.0),
        0.13818158, (0.17670895, 0.20280606, 0.20792714, 1.0),
    )
    cr0.location = (-1473.0, -29.0)

    cr1 = _new_color_ramp(
        ng, 'Color Ramp.001',
        0.15636365, (0.0, 0.0, 0.0, 1.0),
        0.49818200, (0.70878512, 0.73265898, 0.67301136, 1.0),
    )
    cr1.location = (-1473.0, -249.0)

    cr3 = _new_color_ramp(
        ng, 'Color Ramp.003',
        0.0, (0.0, 0.0, 0.0, 1.0),
        0.09090910, (0.26335800, 0.27149409, 0.27149409, 1.0),
    )
    cr3.location = (-1479.0, -470.0)

    mix = _new_mix_rgba(ng, 'Mix', 'LIGHTEN')
    mix.location = (-1020.0, -120.0)

    mix_001 = _new_mix_rgba(ng, 'Mix.001', 'LIGHTEN')
    mix_001.location = (-1020.0, -360.0)

    mix_002 = _new_mix_rgba(ng, 'Mix.002', 'MIX', factor=0.52)
    mix_002.location = (-800.0, -180.0)

    mix_003 = _new_mix_rgba(ng, 'Mix.003', 'LIGHTEN')
    mix_003.location = (-1020.0, -600.0)

    mix_004 = _new_mix_rgba(ng, 'Mix.004', 'MIX', factor=0.5)
    mix_004.location = (-560.0, -320.0)

    mix_005 = _new_mix_rgba(ng, 'Mix.005', 'LIGHTEN')
    mix_005.location = (-1020.0, -840.0)

    mix_006 = _new_mix_rgba(ng, 'Mix.006', 'MIX', factor=0.5)
    mix_006.location = (-800.0, -640.0)

    mix_014 = _new_mix_rgba(
        ng, 'Mix.014', 'MIX',
        factor=0.62,
        b_color=(0.09535649, 0.07718439, 0.31314650, 1.0),
        hide=True,
    )
    mix_014.location = (-1260.0, -1020.0)

    hsv = ng.nodes.new('CompositorNodeHueSat')
    hsv.name = 'Hue/Saturation/Value'
    hsv.location = (-400.0, -320.0)
    _set_input(hsv, 1, 0.51)
    _set_input(hsv, 2, 0.96)
    _set_input(hsv, 3, 1.44)
    _set_input(hsv, 4, 0.64)

    rr_img = ng.nodes.new('NodeReroute')
    rr_img.name = 'Reroute'
    rr_img.label = 'Image'
    rr_img.location = (-1080.0, -87.0)

    rr_mist = ng.nodes.new('NodeReroute')
    rr_mist.name = 'Reroute.001'
    rr_mist.hide = True
    rr_mist.location = (-1620.0, -460.0)

    rr_cr1 = ng.nodes.new('NodeReroute')
    rr_cr1.name = 'Reroute.002'
    rr_cr1.location = (-1052.0, -625.0)

    rr_far = ng.nodes.new('NodeReroute')
    rr_far.name = 'Reroute.003'
    rr_far.label = 'Far Fog'
    rr_far.location = (-1371.0, -851.0)

    rr_near = ng.nodes.new('NodeReroute')
    rr_near.name = 'Reroute.004'
    rr_near.label = 'Near Fog'
    rr_near.location = (-1375.0, -820.0)

    L = ng.links.new
    L(group_input.outputs[0], aa.inputs[0])
    L(aa.outputs[0], glare.inputs[0])
    L(glare.outputs[0], rr_img.inputs[0])

    L(rr_img.outputs[0], mix.inputs[6])
    L(rr_img.outputs[0], mix_001.inputs[6])
    L(rr_img.outputs[0], mix_003.inputs[6])
    L(rr_img.outputs[0], mix_005.inputs[6])

    L(group_input.outputs[1], rr_mist.inputs[0])
    L(rr_mist.outputs[0], cr0.inputs[0])
    L(rr_mist.outputs[0], cr1.inputs[0])
    L(rr_mist.outputs[0], cr3.inputs[0])

    L(cr0.outputs[0], mix.inputs[0])
    L(cr1.outputs[0], rr_cr1.inputs[0])
    L(rr_cr1.outputs[0], mix_001.inputs[0])
    L(rr_cr1.outputs[0], mix_003.inputs[0])
    L(cr3.outputs[0], mix_005.inputs[0])

    L(group_input.outputs[2], rr_near.inputs[0])
    L(rr_near.outputs[0], mix.inputs[7])
    L(rr_near.outputs[0], mix_014.inputs[6])
    L(mix_014.outputs[2], mix_005.inputs[7])

    L(group_input.outputs[3], rr_far.inputs[0])
    L(rr_far.outputs[0], mix_001.inputs[7])
    L(rr_far.outputs[0], mix_003.inputs[7])

    L(mix.outputs[2], mix_002.inputs[6])
    L(mix_001.outputs[2], mix_002.inputs[7])
    L(mix_003.outputs[2], mix_006.inputs[6])
    L(mix_005.outputs[2], mix_006.inputs[7])
    L(mix_002.outputs[2], mix_004.inputs[6])
    L(mix_006.outputs[2], mix_004.inputs[7])
    L(mix_004.outputs[2], hsv.inputs[0])
    L(hsv.outputs[0], group_output.inputs[0])

    return ng


def get_scene_compositor_tree(scene, create=False):
    """Return active scene's CompositorNodeTree across Blender 4.x and 5.x."""
    if hasattr(scene, 'compositing_node_group'):
        tree = scene.compositing_node_group
        if tree is None and create:
            tree = bpy.data.node_groups.new(type='CompositorNodeTree', name=COMP_GROUP_NAME)
            scene.compositing_node_group = tree
        return tree
    else:
        if create and not scene.use_nodes:
            scene.use_nodes = True
        return scene.node_tree if scene.use_nodes else None


def find_las_fog_nodes(scene):
    """Find (comp_tree, fog_node, glare_node) on the active scene."""
    tree = get_scene_compositor_tree(scene, create=False)
    if not tree:
        return None, None, None

    fog_node = tree.nodes.get(NODE_POSTFX)
    if fog_node is None:
        for n in tree.nodes:
            if n.type == 'GROUP' and n.node_tree and (
                n.node_tree.name.startswith(XRAY_FOG_GROUP_NAME)
                or n.node_tree.name.startswith(POSTFX_GROUP_NAME)
            ):
                fog_node = n
                break

    glare = tree.nodes.get(NODE_GLARE)
    if glare is None:
        for n in tree.nodes:
            if n.type == 'GLARE':
                glare = n
                break

    return tree, fog_node, glare


def is_xray_exact_fog_node(fog_node):
    return bool(
        fog_node is not None
        and getattr(fog_node, 'node_tree', None) is not None
        and fog_node.node_tree.name.startswith(XRAY_FOG_GROUP_NAME)
    )


def apply_fog_color(fog_node, rgb):
    """Sync StalkerPostFX Near/Far fog colors with gamedata weather fog_color."""
    if fog_node is None or len(fog_node.inputs) <= 3:
        return
    r, g, b = (max(0.0, min(1.0, float(c))) for c in rgb[:3])
    fog_node.inputs[2].default_value = (min(1.0, r * 1.15), min(1.0, g * 1.15), min(1.0, b * 1.15), 1.0)
    fog_node.inputs[3].default_value = (r, g, b, 1.0)


def setup_scene_fog(scene, view_layer=None):
    """Non-destructively inject (or update) classic LAS StalkerPostFX + Bloom Glare into the Compositor.

    Preserves all existing user compositor nodes (vignettes, color grading, lens effects, etc.):
    inserts StalkerPostFX -> Glare (Bloom) right after Render Layers and reconnects into all
    existing downstream sockets.
    """
    if view_layer is None:
        view_layer = bpy.context.view_layer

    # 1. Enable Mist pass on active View Layer
    if view_layer is not None:
        view_layer.use_pass_mist = True

    # 2. Ensure a World datablock exists so world.mist_settings can be configured
    if scene.world is None:
        w = bpy.data.worlds.new(name='World')
        compat.ensure_material_nodes(w, clip_alpha=False)
        scene.world = w

    if scene.world and hasattr(scene.world, 'mist_settings'):
        ms = scene.world.mist_settings
        ms.start = 0.0
        ms.falloff = 'LINEAR'
        if ms.depth <= 25.0:
            ms.depth = 200.0

    # 3. Get or create CompositorNodeTree (DO NOT clear existing user nodes!)
    comp_tree = get_scene_compositor_tree(scene, create=True)

    is_5x = hasattr(scene, 'compositing_node_group')
    if is_5x:
        has_img_out = any(
            item.item_type == 'SOCKET' and item.in_out == 'OUTPUT' and item.name == 'Image'
            for item in comp_tree.interface.items_tree
        )
        if not has_img_out:
            compat.new_group_socket(comp_tree, 'OUTPUT', 'NodeSocketColor', 'Image')

    # Ensure StalkerPostFX internal glare uses Bloom (never Ghosts)
    postfx_group = get_stalker_postfx_group()
    for n in postfx_group.nodes:
        if n.type == 'GLARE':
            configure_glare_node(n, glare_type='BLOOM', quality='MEDIUM')

    # 4. Reuse existing LAS_PostFX & LAS_Glare if already present (preserves all user wiring & nodes!)
    _, existing_fog, existing_glare = find_las_fog_nodes(scene)
    if existing_fog is not None:
        existing_fog.node_tree = postfx_group
        existing_fog.label = 'Stalker Fog'
        # Make sure Mist socket is connected if a Render Layers node exists
        rl = comp_tree.nodes.get(NODE_RLAYERS) or next((n for n in comp_tree.nodes if n.type == 'R_LAYERS'), None)
        if rl is not None:
            mist_out = rl.outputs.get('Mist') or (rl.outputs[2] if len(rl.outputs) > 2 else None)
            if mist_out is not None and not existing_fog.inputs[1].is_linked:
                comp_tree.links.new(mist_out, existing_fog.inputs[1])
        if existing_glare is not None:
            configure_glare_node(
                existing_glare,
                glare_type='BLOOM',
                quality='MEDIUM',
                threshold=1.0,
                smoothness=0.1,
                strength=0.52666664,
                size=0.5,
                tint=(0.96612668, 0.93292683, 1.0, 1.0),
            )
        return comp_tree, existing_fog, existing_glare

    # 5. Find existing Render Layers node (or create one if empty compositor)
    rl = comp_tree.nodes.get(NODE_RLAYERS) or next((n for n in comp_tree.nodes if n.type == 'R_LAYERS'), None)
    if rl is None:
        rl = comp_tree.nodes.new('CompositorNodeRLayers')
        rl.name = NODE_RLAYERS
        rl.location = (-640.0, 0.0)
        if view_layer is not None:
            try:
                rl.layer = view_layer.name
            except TypeError:
                pass

    img_out = rl.outputs.get('Image') or rl.outputs[0]
    mist_out = rl.outputs.get('Mist') or (rl.outputs[2] if len(rl.outputs) > 2 else None)

    # Record ALL existing downstream sockets receiving Render Layers Image (user's vignette/grading!)
    downstream_links = list(img_out.links)
    downstream_sockets = [lk.to_socket for lk in downstream_links if lk.to_socket is not None]
    for lk in downstream_links:
        comp_tree.links.remove(lk)

    # Create LAS_PostFX + LAS_Glare (Bloom) cleanly next to Render Layers
    base_x, base_y = rl.location.x, rl.location.y
    fog_node = comp_tree.nodes.new('CompositorNodeGroup')
    fog_node.name = NODE_POSTFX
    fog_node.label = 'Stalker Fog'
    fog_node.width = 280.0
    fog_node.location = (base_x + 320.0, base_y)
    fog_node.node_tree = postfx_group
    fog_node.inputs[2].default_value = (0.34670147, 0.36625293, 0.47932026, 1.0)
    fog_node.inputs[3].default_value = (0.09084105, 0.08437628, 0.14412855, 1.0)

    glare = comp_tree.nodes.new('CompositorNodeGlare')
    glare.name = NODE_GLARE
    glare.location = (base_x + 680.0, base_y)
    configure_glare_node(
        glare,
        glare_type='BLOOM',
        quality='MEDIUM',
        threshold=1.0,
        smoothness=0.1,
        clamp=False,
        maximum=10.0,
        strength=0.52666664,
        saturation=1.0,
        tint=(0.96612668, 0.93292683, 1.0, 1.0),
        size=0.5,
        streaks=4,
        streaks_angle=0.0,
        iterations=3,
        fade=0.9,
        color_modulation=0.57666659,
        diagonal=True,
    )

    L = comp_tree.links.new
    L(img_out, fog_node.inputs[0])
    if mist_out is not None:
        L(mist_out, fog_node.inputs[1])
    L(fog_node.outputs[0], glare.inputs[0])

    # Reconnect into ALL preserved user downstream nodes, OR create output+viewer if none existed
    if downstream_sockets:
        for dst_sock in downstream_sockets:
            L(glare.outputs[0], dst_sock)
    else:
        out_node = next(
            (n for n in comp_tree.nodes if n.type in ('GROUP_OUTPUT', 'COMPOSITE')),
            None,
        )
        if out_node is None:
            if is_5x:
                out_node = comp_tree.nodes.new('NodeGroupOutput')
                out_node.is_active_output = True
            else:
                out_node = comp_tree.nodes.new('CompositorNodeComposite')
            out_node.name = NODE_OUTPUT
            out_node.location = (base_x + 1000.0, base_y + 40.0)
        if len(out_node.inputs) > 0:
            L(glare.outputs[0], out_node.inputs[0])

        viewer = next((n for n in comp_tree.nodes if n.type == 'VIEWER'), None)
        if viewer is None:
            viewer = comp_tree.nodes.new('CompositorNodeViewer')
            viewer.name = NODE_VIEWER
            viewer.location = (base_x + 1000.0, base_y - 140.0)
        if len(viewer.inputs) > 0:
            L(glare.outputs[0], viewer.inputs[0])

    return comp_tree, fog_node, glare
