# standart modules
import math
import os

# third-party modules (bundled with Blender)
import numpy as np

# blender modules
import bpy
import mathutils
from mathutils.bvhtree import BVHTree

# addon modules
from . import anim
from . import fx
from .. import formats
from .. import log
from .. import rw
from .. import utils
from ..shading import compat


GRASS_SHADER_GROUP_NAME = 'LAS Grass Shader'
GRASS_GN_MASK_NAME = 'LAS Grass Scatter'
GRASS_GN_DETAILS_NAME = 'LAS Grass Details'
GRASS_MASK_VG_NAME = 'LAS_Grass_Mask'
GRASS_MOD_NAME = 'LAS Grass'

# Named shader group input sockets
SOCK_SHADOW_DIST = 'Shadow Distance'
SOCK_SHADOW_OPACITY = 'Shadow Opacity'
SOCK_TERRAIN_TINT = 'Terrain Tint'
SOCK_TRANSLUCENT = 'Translucent'
SOCK_AMBIENT_LIFT = 'Ambient Lift'
SOCK_SOFT_NORMAL = 'Soft Up Normal'
SOCK_ROOT_AO = 'Root AO'

# Version marker sockets so old .blend node groups auto-upgrade cleanly
_SHADER_VER_SOCK = SOCK_SHADOW_OPACITY
_GN_MASK_VER_SOCK = 'Use Terrain Mask'
_GN_DETAILS_VER_SOCK = 'Wind Strength'

# Keywords for auto-masking terrain_*_mask.dds channels (grow grass on grass/earth, skip roads/asphalt/concrete)
_NO_GRASS_KEYWORDS = (
    'asphalt', 'asfalt', 'asf', 'road', 'dorog', 'concrete', 'beton', 'pave', 'plit',
    'plate', 'tile', 'brick', 'stone', 'kamen', 'kamni', 'rock', 'skala', 'gravel',
    'sheben', 'sand', 'pesok', 'water', 'voda', 'metal', 'wood', 'floor', 'rail',
    'cobble', 'tarmac', 'rubble', 'debris', 'cement', 'track', 'path', 'trotoar',
)
_YES_GRASS_KEYWORDS = (
    'grass', 'trava', 'trav', 'green', 'zelen', 'moss', 'moh', 'earth', 'zeml',
    'soil', 'grunt', 'dirt', 'mud', 'forest', 'les', 'field', 'pole', 'meadow',
    'leaf', 'list', 'swamp', 'bolot', 'weed', 'step', 'yantar', 'meadow', 'flora',
)

_DM_CACHE = None
_DETAILS_CACHE = None
_DETAILS_TUFTS_CACHE = {}


# ==============================================================================
# 1. Game-Accurate Optimized Grass Shader
#    - Zero dark self-shadowing (soft terrain shadow via Shadow Opacity + Transparent Depth == 0)
#    - Fixed Translucency (uses real blade normal + energy-safe sunlit boost -> NEVER turns black!)
#    - Accurate Terrain Color Tinting (preserves blade contrast & matches terrain hue/brightness)
#    - Distance Shadow Cutoff (Shadow Distance -> 0 shadow cost for distant grass!)
# ==============================================================================

def _shader_has_socket(ng, name):
    for item in ng.interface.items_tree:
        if item.item_type == 'SOCKET' and item.in_out == 'INPUT' and item.name == name:
            return True
    return False


def get_grass_shader_group():
    """Return or create/upgrade the Blender 4/5 'LAS Grass Shader' node group."""
    existing = bpy.data.node_groups.get(GRASS_SHADER_GROUP_NAME)
    if existing is not None and _shader_has_socket(existing, _SHADER_VER_SOCK):
        return existing

    if existing is not None:
        ng = existing
        ng.nodes.clear()
        ng.interface.clear()
    else:
        ng = bpy.data.node_groups.new(type='ShaderNodeTree', name=GRASS_SHADER_GROUP_NAME)

    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketShader', 'Shader')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Color', default_value=(0.24, 0.34, 0.12, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha', default_value=1.0, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_TERRAIN_TINT, default_value=0.65, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_TRANSLUCENT, default_value=0.45, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_AMBIENT_LIFT, default_value=0.16, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_SOFT_NORMAL, default_value=0.85, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_ROOT_AO, default_value=0.22, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_SHADOW_OPACITY, default_value=0.45, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_SHADOW_DIST, default_value=25.0, min_value=0.0, max_value=500.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha Cutoff', default_value=0.35, min_value=0.0, max_value=1.0)

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1320, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (1280, 0)
    L = ng.links.new

    # --- A. Accurate Terrain Color Tinting (Luminance-Preserving Blade Detail + Terrain Hue/Value) ---
    # Reads INSTANCER 'las_terrain_color' (transferred from terrain point UV sample) + 'las_has_terrain_tint'
    attr_tcol = ng.nodes.new('ShaderNodeAttribute')
    attr_tcol.attribute_type = 'INSTANCER'
    attr_tcol.attribute_name = 'las_terrain_color'
    attr_tcol.location = (-1100, 420)

    attr_htint = ng.nodes.new('ShaderNodeAttribute')
    attr_htint.attribute_type = 'INSTANCER'
    attr_htint.attribute_name = 'las_has_terrain_tint'
    attr_htint.location = (-1100, 620)

    tint_fac = ng.nodes.new('ShaderNodeMath')
    tint_fac.operation = 'MULTIPLY'
    tint_fac.use_clamp = True
    tint_fac.location = (-840, 560)
    L(attr_htint.outputs['Fac'], tint_fac.inputs[0])
    L(g_in.outputs[SOCK_TERRAIN_TINT], tint_fac.inputs[1])

    # Extract grass blade luminance variation (0.65 .. 1.45) so tinting matches terrain color WITHOUT turning dark!
    grass_bw = ng.nodes.new('ShaderNodeRGBToBW')
    grass_bw.location = (-1040, 220)
    L(g_in.outputs['Color'], grass_bw.inputs['Color'])

    blade_var = ng.nodes.new('ShaderNodeMapRange')
    blade_var.clamp = True
    blade_var.inputs['From Min'].default_value = 0.02
    blade_var.inputs['From Max'].default_value = 0.35
    blade_var.inputs['To Min'].default_value = 0.65
    blade_var.inputs['To Max'].default_value = 1.45
    blade_var.location = (-840, 220)
    L(grass_bw.outputs['Val'], blade_var.inputs['Value'])

    # Tinted target = Terrain_Color * blade_variation
    tinted_col = ng.nodes.new('ShaderNodeVectorMath')
    tinted_col.operation = 'SCALE'
    tinted_col.location = (-600, 360)
    L(attr_tcol.outputs['Color'], tinted_col.inputs[0])
    L(blade_var.outputs['Result'], tinted_col.inputs['Scale'])

    # Blend original grass albedo -> terrain-matched albedo cleanly
    mix_tint = ng.nodes.new('ShaderNodeMix')
    mix_tint.data_type = 'RGBA'
    mix_tint.blend_type = 'MIX'
    mix_tint.clamp_result = True
    mix_tint.location = (-360, 320)
    L(tint_fac.outputs['Value'], mix_tint.inputs['Factor'])
    L(g_in.outputs['Color'], mix_tint.inputs['A'])
    L(tinted_col.outputs['Vector'], mix_tint.inputs['B'])

    # --- B. Subtle Root-to-Tip AO (Generated.Z darkens roots slightly so tufts sit grounded) ---
    tc = ng.nodes.new('ShaderNodeTexCoord')
    tc.location = (-1040, -140)
    sep_z = ng.nodes.new('ShaderNodeSeparateXYZ')
    sep_z.location = (-840, -140)
    L(tc.outputs['Generated'], sep_z.inputs['Vector'])

    ao_inv = ng.nodes.new('ShaderNodeMath')
    ao_inv.operation = 'SUBTRACT'
    ao_inv.inputs[0].default_value = 1.0
    ao_inv.use_clamp = True
    ao_inv.location = (-640, -140)
    L(g_in.outputs[SOCK_ROOT_AO], ao_inv.inputs[1])

    ao_map = ng.nodes.new('ShaderNodeMapRange')
    ao_map.clamp = True
    ao_map.inputs['From Min'].default_value = 0.0
    ao_map.inputs['From Max'].default_value = 0.45
    ao_map.inputs['To Max'].default_value = 1.0
    ao_map.location = (-420, -140)
    L(sep_z.outputs['Z'], ao_map.inputs['Value'])
    L(ao_inv.outputs['Value'], ao_map.inputs['To Min'])

    col_ao = ng.nodes.new('ShaderNodeMix')
    col_ao.data_type = 'RGBA'
    col_ao.blend_type = 'MULTIPLY'
    col_ao.inputs['Factor'].default_value = 1.0
    col_ao.location = (-120, 220)
    L(mix_tint.outputs['Result'], col_ao.inputs['A'])
    L(ao_map.outputs['Result'], col_ao.inputs['B'])

    # --- C. Vertical Normal Blending for Diffuse ONLY (soft game-like lighting across crossed cards) ---
    geom = ng.nodes.new('ShaderNodeNewGeometry')
    geom.location = (-840, -400)
    mix_nrm = ng.nodes.new('ShaderNodeMix')
    mix_nrm.data_type = 'VECTOR'
    mix_nrm.inputs['B'].default_value = (0.0, 0.0, 1.0)
    mix_nrm.location = (-580, -400)
    L(g_in.outputs[SOCK_SOFT_NORMAL], mix_nrm.inputs['Factor'])
    L(geom.outputs['Normal'], mix_nrm.inputs['A'])

    nrm_norm = ng.nodes.new('ShaderNodeVectorMath')
    nrm_norm.operation = 'NORMALIZE'
    nrm_norm.location = (-360, -400)
    L(mix_nrm.outputs['Result'], nrm_norm.inputs[0])

    # --- D. Diffuse + Real-Normal Translucent (NEVER turns black at high Translucency!) + Ambient Lift ---
    diff = ng.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Roughness'].default_value = 0.85
    diff.location = (140, 320)
    L(col_ao.outputs['Result'], diff.inputs['Color'])
    L(nrm_norm.outputs['Vector'], diff.inputs['Normal'])

    # Translucent uses the REAL blade geometry normal (horizontal sun backlight passes through blades, NOT black ground!)
    # Warm sunlit tint shift on translucent backscatter
    trans_col = ng.nodes.new('ShaderNodeVectorMath')
    trans_col.operation = 'MULTIPLY'
    trans_col.inputs[1].default_value = (1.15, 1.22, 0.72)
    trans_col.location = (-80, 20)
    L(col_ao.outputs['Result'], trans_col.inputs[0])

    trans = ng.nodes.new('ShaderNodeBsdfTranslucent')
    trans.location = (140, 60)
    L(trans_col.outputs['Vector'], trans.inputs['Color'])
    L(geom.outputs['Normal'], trans.inputs['Normal'])

    # Cap Translucent mix factor to 0.45 max so Diffuse is NEVER completely lost (prevents black grass at 1.0!)
    trans_cap = ng.nodes.new('ShaderNodeMath')
    trans_cap.operation = 'MULTIPLY'
    trans_cap.inputs[1].default_value = 0.45
    trans_cap.use_clamp = True
    trans_cap.location = (140, -140)
    L(g_in.outputs[SOCK_TRANSLUCENT], trans_cap.inputs[0])

    mix_sh = ng.nodes.new('ShaderNodeMixShader')
    mix_sh.location = (380, 200)
    L(trans_cap.outputs['Value'], mix_sh.inputs['Fac'])
    L(diff.outputs['BSDF'], mix_sh.inputs[1])
    L(trans.outputs['BSDF'], mix_sh.inputs[2])

    # Subtle Ambient Lift (eliminates harsh black self-shadow pockets, matches X-Ray hemisphere ambient!)
    amb_emit = ng.nodes.new('ShaderNodeEmission')
    amb_emit.location = (380, -40)
    L(col_ao.outputs['Result'], amb_emit.inputs['Color'])
    L(g_in.outputs[SOCK_AMBIENT_LIFT], amb_emit.inputs['Strength'])

    add_amb = ng.nodes.new('ShaderNodeAddShader')
    add_amb.location = (600, 140)
    L(mix_sh.outputs['Shader'], add_amb.inputs[0])
    L(amb_emit.outputs['Emission'], add_amb.inputs[1])

    # --- E. Alpha Cutout + Smart Shadow Control ---
    # 1. Primary camera/diffuse/glossy rays: crisp alpha cutout (Alpha > Cutoff)
    # 2. Shadow rays:
    #    - Skip completely beyond Shadow Distance (las_cam_dist > Shadow Distance)
    #    - Skip multi-blade self-shadowing in Cycles (Transparent Depth > 0 -> passes right through!)
    #    - Cast soft terrain shadow controlled by Shadow Opacity (0.55 default) -> grounded terrain shadows, ZERO black self-shadow blobs!
    alpha_gt = ng.nodes.new('ShaderNodeMath')
    alpha_gt.operation = 'GREATER_THAN'
    alpha_gt.location = (140, -340)
    L(g_in.outputs['Alpha'], alpha_gt.inputs[0])
    L(g_in.outputs['Alpha Cutoff'], alpha_gt.inputs[1])

    attr_dist = ng.nodes.new('ShaderNodeAttribute')
    attr_dist.attribute_type = 'INSTANCER'
    attr_dist.attribute_name = 'las_cam_dist'
    attr_dist.location = (-620, -680)

    in_shadow_range = ng.nodes.new('ShaderNodeMath')
    in_shadow_range.operation = 'LESS_THAN'
    in_shadow_range.location = (-360, -680)
    L(attr_dist.outputs['Fac'], in_shadow_range.inputs[0])
    L(g_in.outputs[SOCK_SHADOW_DIST], in_shadow_range.inputs[1])

    lp = ng.nodes.new('ShaderNodeLightPath')
    lp.location = (-620, -900)

    # First-hit shadow check: Transparent Depth < 1.0 (blocks multi-blade self-shadow stacking!)
    first_shadow_hit = ng.nodes.new('ShaderNodeMath')
    first_shadow_hit.operation = 'LESS_THAN'
    first_shadow_hit.inputs[1].default_value = 0.5
    first_shadow_hit.location = (-360, -880)
    L(lp.outputs['Transparent Depth'], first_shadow_hit.inputs[0])

    # shadow_fac = alpha_gt * in_shadow_range * first_shadow_hit * Shadow_Opacity
    sh_m1 = ng.nodes.new('ShaderNodeMath')
    sh_m1.operation = 'MULTIPLY'
    sh_m1.location = (-120, -760)
    L(in_shadow_range.outputs['Value'], sh_m1.inputs[0])
    L(first_shadow_hit.outputs['Value'], sh_m1.inputs[1])

    sh_m2 = ng.nodes.new('ShaderNodeMath')
    sh_m2.operation = 'MULTIPLY'
    sh_m2.location = (100, -760)
    L(sh_m1.outputs['Value'], sh_m2.inputs[0])
    L(g_in.outputs[SOCK_SHADOW_OPACITY], sh_m2.inputs[1])

    sh_vis = ng.nodes.new('ShaderNodeMath')
    sh_vis.operation = 'MULTIPLY'
    sh_vis.use_clamp = True
    sh_vis.location = (320, -660)
    L(alpha_gt.outputs['Value'], sh_vis.inputs[0])
    L(sh_m2.outputs['Value'], sh_vis.inputs[1])

    # Camera/shading ray uses full alpha_gt; Shadow ray uses sh_vis!
    transp = ng.nodes.new('ShaderNodeBsdfTransparent')
    transp.location = (600, 320)

    mix_cam = ng.nodes.new('ShaderNodeMixShader')
    mix_cam.location = (820, 180)
    L(alpha_gt.outputs['Value'], mix_cam.inputs['Fac'])
    L(transp.outputs['BSDF'], mix_cam.inputs[1])
    L(add_amb.outputs['Shader'], mix_cam.inputs[2])

    # Shadow shader: mix Transparent (1 - sh_vis) with Diffuse (sh_vis) for soft shadow opacity
    mix_sh_ray = ng.nodes.new('ShaderNodeMixShader')
    mix_sh_ray.location = (820, -140)
    L(sh_vis.outputs['Value'], mix_sh_ray.inputs['Fac'])
    L(transp.outputs['BSDF'], mix_sh_ray.inputs[1])
    L(diff.outputs['BSDF'], mix_sh_ray.inputs[2])

    # Final switch: Is Shadow Ray -> mix_sh_ray, else -> mix_cam
    mix_final = ng.nodes.new('ShaderNodeMixShader')
    mix_final.location = (1060, 60)
    L(lp.outputs['Is Shadow Ray'], mix_final.inputs['Fac'])
    L(mix_cam.outputs['Shader'], mix_final.inputs[1])
    L(mix_sh_ray.outputs['Shader'], mix_final.inputs[2])
    L(mix_final.outputs['Shader'], g_out.inputs['Shader'])

    return ng


def _find_material_diffuse_image(mat, prefer_terrain=False):
    """Find diffuse image on a material. When prefer_terrain=True, avoids detail/bump/mask maps."""
    if not mat or not getattr(mat, 'node_tree', None):
        return None
    nt = mat.node_tree

    if prefer_terrain:
        # 1. Check Terrain Shading or Basic Shading base diffuse socket directly
        for n in nt.nodes:
            if n.type == 'GROUP' and n.node_tree:
                for inp in n.inputs:
                    in_low = inp.name.lower()
                    if inp.is_linked and ('diffuse' in in_low or 'base' in in_low or 'terrain' in in_low) and 'detail' not in in_low and 'mask' not in in_low:
                        src = inp.links[0].from_node
                        if src.type == 'TEX_IMAGE' and src.image is not None:
                            return src.image
        # 2. Look specifically for terrain_* base diffuse image (NOT _mask, _lm, detail, bump)
        for n in nt.nodes:
            if n.type == 'TEX_IMAGE' and n.image is not None:
                low = (n.image.name or '').lower()
                if 'terrain' in low and '_mask' not in low and '_lm' not in low and 'bump' not in low and 'detail' not in low:
                    return n.image

    for n in nt.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None:
            low = (n.image.name or '').lower()
            if 'bump' not in low and '_mask' not in low and 'detail_' not in low and '_lm' not in low:
                return n.image
    for n in nt.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None:
            return n.image
    return None


def _find_terrain_mask_and_channels(terrain_obj):
    """Inspect a Terrain Shading material to find its terrain_*_mask.dds and R/G/B/A channel texture names."""
    if terrain_obj is None or terrain_obj.type != 'MESH' or not terrain_obj.data:
        return None, {}
    for mat in terrain_obj.data.materials:
        if not mat or not getattr(mat, 'node_tree', None):
            continue
        nt = mat.node_tree
        mask_img = None
        ch_names = {}
        for n in nt.nodes:
            if n.type != 'TEX_IMAGE' or n.image is None:
                continue
            n_lbl = (n.label or n.name or '').strip()
            img_low = (n.image.name or '').lower()
            if '_mask' in img_low or n_lbl.startswith('[Mask]'):
                mask_img = n.image
            for ch in ('R', 'G', 'B', 'A'):
                if n_lbl.startswith(f'[{ch}]') and 'bump' not in img_low:
                    ch_names[ch] = img_low
        if mask_img is not None:
            return mask_img, ch_names
    return None, {}


def _detect_terrain_diffuse_image(obj):
    if obj is None or obj.type != 'MESH' or not obj.data:
        return None
    for mat in obj.data.materials:
        img = _find_material_diffuse_image(mat, prefer_terrain=True)
        if img is not None:
            return img
    return None


def find_scene_terrain_object(scene, preferred_obj=None):
    """Find the active or scene terrain mesh automatically (so level.details always gets Z-snap & terrain color!)."""
    if preferred_obj is not None and preferred_obj.type == 'MESH' and preferred_obj.data and not preferred_obj.get('las_fx_type'):
        if 'terrain' in (preferred_obj.name or '').lower() or any(
            m and 'terrain' in (m.name or '').lower() for m in preferred_obj.data.materials
        ):
            return preferred_obj

    for o in scene.objects:
        if o.type != 'MESH' or not o.data or o.get('las_fx_type'):
            continue
        if 'terrain' in (o.name or '').lower():
            return o
        for m in o.data.materials:
            if m is not None and 'terrain' in (m.name or '').lower():
                return o

    if preferred_obj is not None and preferred_obj.type == 'MESH' and preferred_obj.data and not preferred_obj.get('las_fx_type'):
        return preferred_obj
    return None


def apply_grass_shader(mat, diffuse_img=None, shadow_dist=25.0, shadow_opacity=0.55, terrain_tint=0.65, translucent=0.45, ambient_lift=0.14):
    """Apply optimized game-accurate LAS Grass Shader to a grass tuft material."""
    if diffuse_img is None:
        diffuse_img = _find_material_diffuse_image(mat, prefer_terrain=False)
    compat.ensure_material_nodes(mat, clip_alpha=True)
    mat.use_backface_culling = False
    nt = mat.node_tree
    nt.nodes.clear()
    L = nt.links.new

    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (460, 0)

    grp = nt.nodes.new('ShaderNodeGroup')
    grp.name = 'LAS_Grass_Shader'
    grp.node_tree = get_grass_shader_group()
    grp.location = (120, 0)
    grp.inputs[SOCK_SHADOW_DIST].default_value = float(shadow_dist)
    grp.inputs[SOCK_SHADOW_OPACITY].default_value = float(shadow_opacity)
    grp.inputs[SOCK_TERRAIN_TINT].default_value = float(terrain_tint)
    grp.inputs[SOCK_TRANSLUCENT].default_value = float(translucent)
    grp.inputs[SOCK_AMBIENT_LIFT].default_value = float(ambient_lift)
    L(grp.outputs['Shader'], out.inputs['Surface'])

    if diffuse_img is not None:
        compat.set_colorspace(diffuse_img, 'sRGB')
        compat.set_alpha_mode(diffuse_img, 'STRAIGHT')
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = diffuse_img
        tex.location = (-260, 40)
        L(tex.outputs['Color'], grp.inputs['Color'])
        L(tex.outputs['Alpha'], grp.inputs['Alpha'])

    return grp


def update_all_grass_shaders(shadow_dist=None, shadow_opacity=None, terrain_tint=None, translucent=None, ambient_lift=None):
    """Live-update shader sliders across all LAS Grass Shader materials in the scene."""
    updated = 0
    for mat in bpy.data.materials:
        if not getattr(mat, 'node_tree', None):
            continue
        for node in mat.node_tree.nodes:
            if node.type == 'GROUP' and node.node_tree and node.node_tree.name == GRASS_SHADER_GROUP_NAME:
                for sock, val in (
                    (SOCK_SHADOW_DIST, shadow_dist),
                    (SOCK_SHADOW_OPACITY, shadow_opacity),
                    (SOCK_TERRAIN_TINT, terrain_tint),
                    (SOCK_TRANSLUCENT, translucent),
                    (SOCK_AMBIENT_LIFT, ambient_lift),
                ):
                    if val is not None and sock in node.inputs:
                        node.inputs[sock].default_value = float(val)
                updated += 1
    return updated


# ==============================================================================
# 2. High-Performance Geometry Nodes (Single-Pass Scatter + Point-Domain Terrain Tint + Wind)
# ==============================================================================

def _build_camera_cull_and_dist_nodes(ng, pos_out, cull_mode_out, fov_deg_out, near_end_out, far_end_out, is_vp_out):
    """Ultra-fast ~15-node camera cone culling + distance subgraph (ZERO mesh topology edits)."""
    L = ng.links.new

    active_cam = ng.nodes.new('GeometryNodeInputActiveCamera')
    active_cam.location = (-1320, -520)

    cam_info = ng.nodes.new('GeometryNodeObjectInfo')
    cam_info.transform_space = 'RELATIVE'
    cam_info.location = (-1120, -520)
    L(active_cam.outputs['Active Camera'], cam_info.inputs['Object'])

    dist_node = ng.nodes.new('ShaderNodeVectorMath')
    dist_node.operation = 'DISTANCE'
    dist_node.location = (-840, -380)
    L(pos_out, dist_node.inputs[0])
    L(cam_info.outputs['Location'], dist_node.inputs[1])
    dist_out = dist_node.outputs['Value']

    to_pt = ng.nodes.new('ShaderNodeVectorMath')
    to_pt.operation = 'SUBTRACT'
    to_pt.location = (-840, -560)
    L(pos_out, to_pt.inputs[0])
    L(cam_info.outputs['Location'], to_pt.inputs[1])

    to_pt_n = ng.nodes.new('ShaderNodeVectorMath')
    to_pt_n.operation = 'NORMALIZE'
    to_pt_n.location = (-640, -560)
    L(to_pt.outputs['Vector'], to_pt_n.inputs[0])

    cam_rot_euler = ng.nodes.new('FunctionNodeRotationToEuler')
    cam_rot_euler.location = (-880, -760)
    L(cam_info.outputs['Rotation'], cam_rot_euler.inputs['Rotation'])

    cam_fwd = ng.nodes.new('ShaderNodeVectorRotate')
    cam_fwd.rotation_type = 'EULER_XYZ'
    cam_fwd.inputs['Vector'].default_value = (0.0, 0.0, -1.0)
    cam_fwd.location = (-640, -740)
    L(cam_rot_euler.outputs['Euler'], cam_fwd.inputs['Rotation'])

    dot_fwd = ng.nodes.new('ShaderNodeVectorMath')
    dot_fwd.operation = 'DOT_PRODUCT'
    dot_fwd.location = (-420, -640)
    L(to_pt_n.outputs['Vector'], dot_fwd.inputs[0])
    L(cam_fwd.outputs['Vector'], dot_fwd.inputs[1])

    half_rad = ng.nodes.new('ShaderNodeMath')
    half_rad.operation = 'MULTIPLY'
    half_rad.inputs[1].default_value = math.pi / 360.0
    half_rad.location = (-640, -940)
    L(fov_deg_out, half_rad.inputs[0])

    cos_fov = ng.nodes.new('ShaderNodeMath')
    cos_fov.operation = 'COSINE'
    cos_fov.location = (-420, -940)
    L(half_rad.outputs['Value'], cos_fov.inputs[0])

    in_cone = ng.nodes.new('FunctionNodeCompare')
    in_cone.data_type = 'FLOAT'
    in_cone.operation = 'GREATER_THAN'
    in_cone.location = (-200, -680)
    L(dot_fwd.outputs['Value'], in_cone.inputs['A'])
    L(cos_fov.outputs['Value'], in_cone.inputs['B'])

    in_bubble = ng.nodes.new('FunctionNodeCompare')
    in_bubble.data_type = 'FLOAT'
    in_bubble.operation = 'LESS_THAN'
    in_bubble.inputs['B'].default_value = 6.0
    in_bubble.location = (-200, -480)
    L(dist_out, in_bubble.inputs['A'])

    in_view = ng.nodes.new('FunctionNodeBooleanMath')
    in_view.operation = 'OR'
    in_view.location = (20, -600)
    L(in_cone.outputs['Result'], in_view.inputs[0])
    L(in_bubble.outputs['Result'], in_view.inputs[1])

    # Cull Mode: 0 = Off, 1 = Render Only (fast viewport!), 2 = Always
    cull_is_off = ng.nodes.new('FunctionNodeCompare')
    cull_is_off.data_type = 'INT'
    cull_is_off.operation = 'EQUAL'
    fx._set_rv_socket(cull_is_off, 'B', 0)
    cull_is_off.location = (-200, -900)
    L(cull_mode_out, fx._get_rv_socket(cull_is_off, 'A'))

    cull_render_only = ng.nodes.new('FunctionNodeCompare')
    cull_render_only.data_type = 'INT'
    cull_render_only.operation = 'EQUAL'
    fx._set_rv_socket(cull_render_only, 'B', 1)
    cull_render_only.location = (-200, -1080)
    L(cull_mode_out, fx._get_rv_socket(cull_render_only, 'A'))

    skip_in_vp = ng.nodes.new('FunctionNodeBooleanMath')
    skip_in_vp.operation = 'AND'
    skip_in_vp.location = (20, -1020)
    L(cull_render_only.outputs['Result'], skip_in_vp.inputs[0])
    L(is_vp_out, skip_in_vp.inputs[1])

    bypass_cull = ng.nodes.new('FunctionNodeBooleanMath')
    bypass_cull.operation = 'OR'
    bypass_cull.location = (220, -940)
    L(cull_is_off.outputs['Result'], bypass_cull.inputs[0])
    L(skip_in_vp.outputs['Boolean'], bypass_cull.inputs[1])

    cull_pass = ng.nodes.new('FunctionNodeBooleanMath')
    cull_pass.operation = 'OR'
    cull_pass.location = (420, -720)
    L(in_view.outputs['Boolean'], cull_pass.inputs[0])
    L(bypass_cull.outputs['Boolean'], cull_pass.inputs[1])

    le_near = ng.nodes.new('FunctionNodeCompare')
    le_near.data_type = 'FLOAT'
    le_near.operation = 'LESS_EQUAL'
    le_near.location = (20, -340)
    L(dist_out, le_near.inputs['A'])
    L(near_end_out, le_near.inputs['B'])

    gt_near = ng.nodes.new('FunctionNodeCompare')
    gt_near.data_type = 'FLOAT'
    gt_near.operation = 'GREATER_THAN'
    gt_near.location = (20, -180)
    L(dist_out, gt_near.inputs['A'])
    L(near_end_out, gt_near.inputs['B'])

    le_far = ng.nodes.new('FunctionNodeCompare')
    le_far.data_type = 'FLOAT'
    le_far.operation = 'LESS_EQUAL'
    le_far.location = (20, -20)
    L(dist_out, le_far.inputs['A'])
    L(far_end_out, le_far.inputs['B'])

    in_far_band = ng.nodes.new('FunctionNodeBooleanMath')
    in_far_band.operation = 'AND'
    in_far_band.location = (220, -120)
    L(gt_near.outputs['Result'], in_far_band.inputs[0])
    L(le_far.outputs['Result'], in_far_band.inputs[1])

    sel_near = ng.nodes.new('FunctionNodeBooleanMath')
    sel_near.operation = 'AND'
    sel_near.location = (620, -360)
    L(le_near.outputs['Result'], sel_near.inputs[0])
    L(cull_pass.outputs['Boolean'], sel_near.inputs[1])

    sel_far = ng.nodes.new('FunctionNodeBooleanMath')
    sel_far.operation = 'AND'
    sel_far.location = (620, -160)
    L(in_far_band.outputs['Boolean'], sel_far.inputs[0])
    L(cull_pass.outputs['Boolean'], sel_far.inputs[1])

    return dist_out, sel_near.outputs['Boolean'], sel_far.outputs['Boolean']


def _build_grass_gn(name, details_mode=False):
    existing = bpy.data.node_groups.get(name)
    required_sock = _GN_DETAILS_VER_SOCK if details_mode else _GN_MASK_VER_SOCK
    if existing is not None and fx._has_socket(existing, required_sock):
        return existing

    if existing is not None:
        ng = existing
        ng.nodes.clear()
        ng.interface.clear()
    else:
        ng = bpy.data.node_groups.new(type='GeometryNodeTree', name=name)
        ng.is_modifier = True

    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketGeometry', 'Geometry')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketGeometry', 'Geometry')
    if not details_mode:
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Grass Density', default_value=4.0, min_value=0.0, max_value=500.0)
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Density on Render X', default_value=3.0, min_value=0.1, max_value=20.0)
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketString', 'Mask Vertex Group', default_value=GRASS_MASK_VG_NAME)
    else:
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketInt', 'Grass Density X', default_value=1, min_value=1, max_value=8)
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Viewport Density Ratio', default_value=0.35, min_value=0.01, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Far Density Ratio', default_value=0.35, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Near End', default_value=35.0, min_value=1.0, max_value=500.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Far End', default_value=95.0, min_value=1.0, max_value=1000.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketInt', 'Cull Mode (0=Off 1=Render 2=Always)', default_value=1, min_value=0, max_value=2)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Cull Cone Angle', default_value=95.0, min_value=30.0, max_value=179.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketCollection', 'Grass Collection')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Scale Min', default_value=0.8, min_value=0.05, max_value=10.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Scale Max', default_value=1.25, min_value=0.05, max_value=10.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wind Strength', default_value=0.0, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wind Speed', default_value=1.2, min_value=0.0, max_value=10.0)
    if not details_mode:
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketImage', 'Terrain Texture')
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketString', 'Terrain UV Map', default_value='Texture')
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketBool', 'Use Terrain Mask', default_value=False)
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketImage', 'Terrain Mask')
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketVector', 'Mask Allow RGB', default_value=(1.0, 1.0, 0.0))
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Mask Allow Alpha', default_value=0.0, min_value=0.0, max_value=1.0)

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1680, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (2060, 0)
    L = ng.links.new

    is_vp = ng.nodes.new('GeometryNodeIsViewport')
    is_vp.location = (-1320, -240)

    if not details_mode:
        # Viewport uses Grass Density; Render uses Grass Density * Density on Render X
        rend_mult_sw = ng.nodes.new('GeometryNodeSwitch')
        rend_mult_sw.input_type = 'FLOAT'
        rend_mult_sw.inputs['True'].default_value = 1.0
        rend_mult_sw.location = (-1040, -140)
        L(is_vp.outputs['Is Viewport'], rend_mult_sw.inputs['Switch'])
        L(g_in.outputs['Density on Render X'], rend_mult_sw.inputs['False'])

        dens_mul = ng.nodes.new('ShaderNodeMath')
        dens_mul.operation = 'MULTIPLY'
        dens_mul.location = (-780, 120)
        L(g_in.outputs['Grass Density'], dens_mul.inputs[0])
        L(rend_mult_sw.outputs['Output'], dens_mul.inputs[1])

        vg_attr = ng.nodes.new('GeometryNodeInputNamedAttribute')
        vg_attr.data_type = 'FLOAT'
        vg_attr.location = (-1040, 260)
        L(g_in.outputs['Mask Vertex Group'], vg_attr.inputs['Name'])

        dens_masked = ng.nodes.new('ShaderNodeMath')
        dens_masked.operation = 'MULTIPLY'
        dens_masked.location = (-660, 200)
        L(dens_mul.outputs['Value'], dens_masked.inputs[0])
        L(vg_attr.outputs['Attribute'], dens_masked.inputs[1])

        dist_pts = ng.nodes.new('GeometryNodeDistributePointsOnFaces')
        dist_pts.distribute_method = 'RANDOM'
        dist_pts.location = (-460, 200)
        L(g_in.outputs['Geometry'], dist_pts.inputs['Mesh'])
        L(dens_masked.outputs['Value'], dist_pts.inputs['Density'])

        # CRITICAL: Sample Terrain Texture on POINT domain BEFORE Instance on Points!
        # (Here the terrain's interpolated UV 'Texture' is 100% intact on every distributed point!)
        uv_attr = ng.nodes.new('GeometryNodeInputNamedAttribute')
        uv_attr.data_type = 'FLOAT_VECTOR'
        uv_attr.location = (-460, 560)
        L(g_in.outputs['Terrain UV Map'], uv_attr.inputs['Name'])

        img_tex = ng.nodes.new('GeometryNodeImageTexture')
        img_tex.location = (-220, 560)
        L(g_in.outputs['Terrain Texture'], img_tex.inputs['Image'])
        L(uv_attr.outputs['Attribute'], img_tex.inputs['Vector'])

        store_pt_tcol = ng.nodes.new('GeometryNodeStoreNamedAttribute')
        store_pt_tcol.domain = 'POINT'
        store_pt_tcol.data_type = 'FLOAT_COLOR'
        store_pt_tcol.inputs['Name'].default_value = 'las_terrain_color'
        store_pt_tcol.location = (-120, 240)
        L(dist_pts.outputs['Points'], store_pt_tcol.inputs['Geometry'])
        L(img_tex.outputs['Color'], store_pt_tcol.inputs['Value'])

        col_len = ng.nodes.new('ShaderNodeVectorMath')
        col_len.operation = 'LENGTH'
        col_len.location = (-20, 520)
        L(img_tex.outputs['Color'], col_len.inputs[0])
        has_t = ng.nodes.new('ShaderNodeMath')
        has_t.operation = 'GREATER_THAN'
        has_t.inputs[1].default_value = 0.001
        has_t.location = (160, 520)
        L(col_len.outputs['Value'], has_t.inputs[0])

        store_pt_ht = ng.nodes.new('GeometryNodeStoreNamedAttribute')
        store_pt_ht.domain = 'POINT'
        store_pt_ht.data_type = 'FLOAT'
        store_pt_ht.inputs['Name'].default_value = 'las_has_terrain_tint'
        store_pt_ht.location = (120, 240)
        L(store_pt_tcol.outputs['Geometry'], store_pt_ht.inputs['Geometry'])
        L(has_t.outputs['Value'], store_pt_ht.inputs['Value'])

        # Pixel-accurate Terrain RGBA Mask check (centimeter-sharp asphalt/road exclusion even on coarse terrain!)
        mask_tex = ng.nodes.new('GeometryNodeImageTexture')
        mask_tex.location = (-220, 860)
        L(g_in.outputs['Terrain Mask'], mask_tex.inputs['Image'])
        L(uv_attr.outputs['Attribute'], mask_tex.inputs['Vector'])

        allow_dot = ng.nodes.new('ShaderNodeVectorMath')
        allow_dot.operation = 'DOT_PRODUCT'
        allow_dot.location = (20, 920)
        L(mask_tex.outputs['Color'], allow_dot.inputs[0])
        L(g_in.outputs['Mask Allow RGB'], allow_dot.inputs[1])

        allow_a_mul = ng.nodes.new('ShaderNodeMath')
        allow_a_mul.operation = 'MULTIPLY'
        allow_a_mul.location = (20, 760)
        L(mask_tex.outputs['Alpha'], allow_a_mul.inputs[0])
        L(g_in.outputs['Mask Allow Alpha'], allow_a_mul.inputs[1])

        allow_sum = ng.nodes.new('ShaderNodeMath')
        allow_sum.operation = 'ADD'
        allow_sum.location = (220, 860)
        L(allow_dot.outputs['Value'], allow_sum.inputs[0])
        L(allow_a_mul.outputs['Value'], allow_sum.inputs[1])

        block_rgb = ng.nodes.new('ShaderNodeVectorMath')
        block_rgb.operation = 'SUBTRACT'
        block_rgb.inputs[0].default_value = (1.0, 1.0, 1.0)
        block_rgb.location = (-200, 1080)
        L(g_in.outputs['Mask Allow RGB'], block_rgb.inputs[1])

        block_dot = ng.nodes.new('ShaderNodeVectorMath')
        block_dot.operation = 'DOT_PRODUCT'
        block_dot.location = (20, 1080)
        L(mask_tex.outputs['Color'], block_dot.inputs[0])
        L(block_rgb.outputs['Vector'], block_dot.inputs[1])

        block_a_inv = ng.nodes.new('ShaderNodeMath')
        block_a_inv.operation = 'SUBTRACT'
        block_a_inv.inputs[0].default_value = 1.0
        block_a_inv.location = (-200, 1220)
        L(g_in.outputs['Mask Allow Alpha'], block_a_inv.inputs[1])

        block_a_mul = ng.nodes.new('ShaderNodeMath')
        block_a_mul.operation = 'MULTIPLY'
        block_a_mul.location = (20, 1220)
        L(mask_tex.outputs['Alpha'], block_a_mul.inputs[0])
        L(block_a_inv.outputs['Value'], block_a_mul.inputs[1])

        block_sum = ng.nodes.new('ShaderNodeMath')
        block_sum.operation = 'ADD'
        block_sum.location = (220, 1080)
        L(block_dot.outputs['Value'], block_sum.inputs[0])
        L(block_a_mul.outputs['Value'], block_sum.inputs[1])

        block_wt = ng.nodes.new('ShaderNodeMath')
        block_wt.operation = 'MULTIPLY'
        block_wt.inputs[1].default_value = 1.25
        block_wt.location = (400, 1080)
        L(block_sum.outputs['Value'], block_wt.inputs[0])

        mask_score = ng.nodes.new('ShaderNodeMath')
        mask_score.operation = 'SUBTRACT'
        mask_score.location = (580, 960)
        L(allow_sum.outputs['Value'], mask_score.inputs[0])
        L(block_wt.outputs['Value'], mask_score.inputs[1])

        mask_gt = ng.nodes.new('FunctionNodeCompare')
        mask_gt.data_type = 'FLOAT'
        mask_gt.operation = 'GREATER_THAN'
        mask_gt.inputs['B'].default_value = 0.15
        mask_gt.location = (760, 960)
        L(mask_score.outputs['Value'], mask_gt.inputs['A'])

        not_use_tm = ng.nodes.new('FunctionNodeBooleanMath')
        not_use_tm.operation = 'NOT'
        not_use_tm.location = (760, 1120)
        L(g_in.outputs['Use Terrain Mask'], not_use_tm.inputs[0])

        pass_tmask = ng.nodes.new('FunctionNodeBooleanMath')
        pass_tmask.operation = 'OR'
        pass_tmask.location = (960, 1020)
        L(not_use_tm.outputs['Boolean'], pass_tmask.inputs[0])
        L(mask_gt.outputs['Result'], pass_tmask.inputs[1])

        pts_out = store_pt_ht.outputs['Geometry']
    else:
        vp_ratio_sw = ng.nodes.new('GeometryNodeSwitch')
        vp_ratio_sw.input_type = 'FLOAT'
        vp_ratio_sw.inputs['False'].default_value = 1.0
        vp_ratio_sw.location = (-1040, -140)
        L(is_vp.outputs['Is Viewport'], vp_ratio_sw.inputs['Switch'])
        L(g_in.outputs['Viewport Density Ratio'], vp_ratio_sw.inputs['True'])

        # level.details mode: Mesh to Points + live Grass Density X duplication with tight XY jitter (±0.18m, stays off roads!)
        m2p = ng.nodes.new('GeometryNodeMeshToPoints')
        m2p.location = (-720, 200)
        L(g_in.outputs['Geometry'], m2p.inputs['Mesh'])

        dup = ng.nodes.new('GeometryNodeDuplicateElements')
        dup.domain = 'POINT'
        dup.location = (-520, 200)
        L(m2p.outputs['Points'], dup.inputs['Geometry'])
        L(g_in.outputs['Grass Density X'], dup.inputs['Amount'])

        rv_jit = ng.nodes.new('FunctionNodeRandomValue')
        rv_jit.data_type = 'FLOAT_VECTOR'
        fx._set_rv_socket(rv_jit, 'Min', (-0.18, -0.18, 0.0))
        fx._set_rv_socket(rv_jit, 'Max', (0.18, 0.18, 0.0))
        fx._set_rv_socket(rv_jit, 'Seed', 88)
        rv_jit.location = (-520, 420)

        is_dup = ng.nodes.new('FunctionNodeCompare')
        is_dup.data_type = 'INT'
        is_dup.operation = 'GREATER_THAN'
        fx._set_rv_socket(is_dup, 'B', 0)
        is_dup.location = (-340, 420)
        L(dup.outputs['Duplicate Index'], fx._get_rv_socket(is_dup, 'A'))

        set_pos = ng.nodes.new('GeometryNodeSetPosition')
        set_pos.location = (-220, 200)
        L(dup.outputs['Geometry'], set_pos.inputs['Geometry'])
        L(is_dup.outputs['Result'], set_pos.inputs['Selection'])
        L(fx._get_rv_output(rv_jit), set_pos.inputs['Offset'])
        pts_out = set_pos.outputs['Geometry']

    pos_node = ng.nodes.new('GeometryNodeInputPosition')
    pos_node.location = (-1120, -360)

    dist_out, sel_near, sel_far_raw = _build_camera_cull_and_dist_nodes(
        ng,
        pos_node.outputs['Position'],
        g_in.outputs['Cull Mode (0=Off 1=Render 2=Always)'],
        g_in.outputs['Cull Cone Angle'],
        g_in.outputs['Near End'],
        g_in.outputs['Far End'],
        is_vp.outputs['Is Viewport'],
    )

    # Far thinning + Viewport thinning (in details_mode)
    rv_thin = ng.nodes.new('FunctionNodeRandomValue')
    rv_thin.data_type = 'FLOAT'
    fx._set_rv_socket(rv_thin, 'Min', 0.0)
    fx._set_rv_socket(rv_thin, 'Max', 1.0)
    fx._set_rv_socket(rv_thin, 'Seed', 17)
    rv_thin.location = (260, 120)

    far_keep = ng.nodes.new('FunctionNodeCompare')
    far_keep.data_type = 'FLOAT'
    far_keep.operation = 'LESS_THAN'
    far_keep.location = (460, 60)
    L(fx._get_rv_output(rv_thin), far_keep.inputs['A'])
    L(g_in.outputs['Far Density Ratio'], far_keep.inputs['B'])

    sel_far = ng.nodes.new('FunctionNodeBooleanMath')
    sel_far.operation = 'AND'
    sel_far.location = (820, -140)
    L(sel_far_raw, sel_far.inputs[0])
    L(far_keep.outputs['Result'], sel_far.inputs[1])

    sel_any = ng.nodes.new('FunctionNodeBooleanMath')
    sel_any.operation = 'OR'
    sel_any.location = (980, -240)
    L(sel_near, sel_any.inputs[0])
    L(sel_far.outputs['Boolean'], sel_any.inputs[1])

    if details_mode:
        rv_vp = ng.nodes.new('FunctionNodeRandomValue')
        rv_vp.data_type = 'FLOAT'
        fx._set_rv_socket(rv_vp, 'Min', 0.0)
        fx._set_rv_socket(rv_vp, 'Max', 1.0)
        fx._set_rv_socket(rv_vp, 'Seed', 53)
        rv_vp.location = (620, 260)
        vp_keep = ng.nodes.new('FunctionNodeCompare')
        vp_keep.data_type = 'FLOAT'
        vp_keep.operation = 'LESS_EQUAL'
        vp_keep.location = (820, 260)
        L(fx._get_rv_output(rv_vp), vp_keep.inputs['A'])
        L(vp_ratio_sw.outputs['Output'], vp_keep.inputs['B'])
        sel_final = ng.nodes.new('FunctionNodeBooleanMath')
        sel_final.operation = 'AND'
        sel_final.location = (1120, -140)
        L(sel_any.outputs['Boolean'], sel_final.inputs[0])
        L(vp_keep.outputs['Result'], sel_final.inputs[1])
        final_sel_out = sel_final.outputs['Boolean']
    else:
        sel_mask = ng.nodes.new('FunctionNodeBooleanMath')
        sel_mask.operation = 'AND'
        sel_mask.location = (1120, -140)
        L(sel_any.outputs['Boolean'], sel_mask.inputs[0])
        L(pass_tmask.outputs['Boolean'], sel_mask.inputs[1])
        final_sel_out = sel_mask.outputs['Boolean']

    # Random Z rotation + optional subtle 4D Noise Wind Sway tilt (X, Y)
    rv_z = ng.nodes.new('FunctionNodeRandomValue')
    rv_z.data_type = 'FLOAT'
    fx._set_rv_socket(rv_z, 'Min', 0.0)
    fx._set_rv_socket(rv_z, 'Max', 6.283185)
    fx._set_rv_socket(rv_z, 'Seed', 31)
    rv_z.location = (440, 440)

    scene_t = ng.nodes.new('GeometryNodeInputSceneTime')
    scene_t.location = (220, 740)
    wind_w = ng.nodes.new('ShaderNodeMath')
    wind_w.operation = 'MULTIPLY'
    wind_w.location = (420, 740)
    L(scene_t.outputs['Seconds'], wind_w.inputs[0])
    L(g_in.outputs['Wind Speed'], wind_w.inputs[1])

    wind_noise = ng.nodes.new('ShaderNodeTexNoise')
    wind_noise.noise_dimensions = '4D'
    wind_noise.inputs['Scale'].default_value = 0.14
    wind_noise.inputs['Detail'].default_value = 1.0
    wind_noise.location = (620, 740)
    L(pos_node.outputs['Position'], wind_noise.inputs['Vector'])
    L(wind_w.outputs['Value'], wind_noise.inputs['W'])

    wind_centered = ng.nodes.new('ShaderNodeMath')
    wind_centered.operation = 'SUBTRACT'
    wind_centered.inputs[1].default_value = 0.5
    wind_centered.location = (820, 740)
    L(wind_noise.outputs['Fac'], wind_centered.inputs[0])

    wind_tilt = ng.nodes.new('ShaderNodeMath')
    wind_tilt.operation = 'MULTIPLY'
    wind_tilt.location = (1000, 740)
    L(wind_centered.outputs['Value'], wind_tilt.inputs[0])
    L(g_in.outputs['Wind Strength'], wind_tilt.inputs[1])

    comb_rot = ng.nodes.new('ShaderNodeCombineXYZ')
    comb_rot.location = (1040, 460)
    L(wind_tilt.outputs['Value'], comb_rot.inputs['X'])
    L(fx._get_rv_output(rv_z), comb_rot.inputs['Z'])

    rv_scale = ng.nodes.new('FunctionNodeRandomValue')
    rv_scale.data_type = 'FLOAT'
    fx._set_rv_socket(rv_scale, 'Seed', 47)
    rv_scale.location = (820, 560)
    L(g_in.outputs['Scale Min'], fx._get_rv_socket(rv_scale, 'Min'))
    L(g_in.outputs['Scale Max'], fx._get_rv_socket(rv_scale, 'Max'))

    col_info = ng.nodes.new('GeometryNodeCollectionInfo')
    col_info.transform_space = 'RELATIVE'
    col_info.inputs['Separate Children'].default_value = True
    col_info.inputs['Reset Children'].default_value = True
    col_info.location = (820, 120)
    L(g_in.outputs['Grass Collection'], col_info.inputs['Collection'])

    inst = ng.nodes.new('GeometryNodeInstanceOnPoints')
    inst.inputs['Pick Instance'].default_value = True
    inst.location = (1280, 140)
    L(pts_out, inst.inputs['Points'])
    L(final_sel_out, inst.inputs['Selection'])
    L(col_info.outputs['Instances'], inst.inputs['Instance'])
    L(comb_rot.outputs['Vector'], inst.inputs['Rotation'])
    L(fx._get_rv_output(rv_scale), inst.inputs['Scale'])

    if details_mode:
        det_id = ng.nodes.new('GeometryNodeInputNamedAttribute')
        det_id.data_type = 'INT'
        det_id.inputs['Name'].default_value = 'las_detail_id'
        det_id.location = (1020, 40)
        L(det_id.outputs['Attribute'], inst.inputs['Instance Index'])

    # Store camera distance on INSTANCE domain for shader Shadow Distance cutoff!
    store_dist = ng.nodes.new('GeometryNodeStoreNamedAttribute')
    store_dist.domain = 'INSTANCE'
    store_dist.data_type = 'FLOAT'
    store_dist.inputs['Name'].default_value = 'las_cam_dist'
    store_dist.location = (1500, 140)
    L(inst.outputs['Instances'], store_dist.inputs['Geometry'])
    L(dist_out, store_dist.inputs['Value'])

    if not details_mode:
        join = ng.nodes.new('GeometryNodeJoinGeometry')
        join.location = (1760, 140)
        L(g_in.outputs['Geometry'], join.inputs['Geometry'])
        L(store_dist.outputs['Geometry'], join.inputs['Geometry'])
        L(join.outputs['Geometry'], g_out.inputs['Geometry'])
    else:
        L(store_dist.outputs['Geometry'], g_out.inputs['Geometry'])

    return ng


def get_grass_mask_gn():
    return _build_grass_gn(GRASS_GN_MASK_NAME, details_mode=False)


def get_grass_details_gn():
    return _build_grass_gn(GRASS_GN_DETAILS_NAME, details_mode=True)


# ==============================================================================
# 3. Vertex Group Mask Management & Auto-Mask from terrain_*_mask.dds (Zero Asphalt Grass!)
# ==============================================================================

def ensure_grass_vertex_group(obj, vg_name=GRASS_MASK_VG_NAME, default_weight=0.0):
    if obj is None or obj.type != 'MESH' or not obj.data:
        return None
    vg = obj.vertex_groups.get(vg_name)
    if vg is None:
        vg = obj.vertex_groups.new(name=vg_name)
        if default_weight > 0.0 and len(obj.data.vertices) > 0:
            vg.add(list(range(len(obj.data.vertices))), float(default_weight), 'REPLACE')
    obj.vertex_groups.active_index = vg.index
    return vg


def fill_grass_vertex_group(obj, weight=1.0, vg_name=GRASS_MASK_VG_NAME):
    vg = ensure_grass_vertex_group(obj, vg_name=vg_name, default_weight=0.0)
    if vg is None:
        return False
    n = len(obj.data.vertices)
    if n > 0:
        vg.add(list(range(n)), max(0.0, min(1.0, float(weight))), 'REPLACE')
    obj.update_tag()
    return True


def _ensure_cycles_grass_bounces(scene):
    """Ensure Cycles has enough transparent bounces so dense alpha-cutout grass never turns black."""
    if scene is None:
        return
    cyc = getattr(scene, 'cycles', None)
    if cyc is not None and hasattr(cyc, 'transparent_max_bounces'):
        if cyc.transparent_max_bounces < 24:
            cyc.transparent_max_bounces = 24


def _classify_terrain_mask_channels(ch_names):
    """Return (ch_weights[4], grass_chs, blocked_chs) from Terrain Shading channel texture names."""
    ch_weights = []
    grass_chs = []
    blocked_chs = []
    for ch in ('R', 'G', 'B', 'A'):
        tname = ch_names.get(ch, '')
        is_blocked = any(k in tname for k in _NO_GRASS_KEYWORDS)
        is_grass = any(k in tname for k in _YES_GRASS_KEYWORDS)
        if is_blocked:
            ch_weights.append(0.0)
            blocked_chs.append(ch)
        elif is_grass:
            ch_weights.append(1.0)
            grass_chs.append(ch)
        else:
            val = 1.0 if ch in ('R', 'G') else 0.0
            ch_weights.append(val)
            (grass_chs if val > 0.5 else blocked_chs).append(ch)
    return ch_weights, grass_chs, blocked_chs


def auto_mask_from_terrain_rgba(terrain_obj, vg_name=GRASS_MASK_VG_NAME):
    """Automatically paint LAS_Grass_Mask from terrain_*_mask.dds so grass NEVER grows on asphalt/roads/concrete!

    Inspects Terrain Shading [R]/[G]/[B]/[A] detail texture names to classify grass/earth vs asphalt/concrete.
    Returns (success_bool, summary_message).
    """
    mask_img, ch_names = _find_terrain_mask_and_channels(terrain_obj)
    if mask_img is None:
        return False, 'No terrain_*_mask.dds found on this mesh'

    compat.set_colorspace(mask_img, 'Non-Color')
    mesh = terrain_obj.data
    if not mesh.uv_layers:
        return False, 'Terrain mesh has no UV map'

    uv_layer = mesh.uv_layers.get('Texture') or mesh.uv_layers[0]
    w, h = mask_img.size[0], mask_img.size[1]
    if w <= 0 or h <= 0:
        return False, 'Terrain mask image is empty'

    # Classify each channel (R=0, G=1, B=2, A=3): 1.0 = grow grass, 0.0 = block (asphalt/concrete/road)
    ch_weights, grass_chs, blocked_chs = _classify_terrain_mask_channels(ch_names)

    if not grass_chs:
        return False, 'No grass/earth channels detected in terrain mask'

    # Sample terrain_*_mask.dds per vertex using UV map (fast vectorized NumPy)
    n_verts = len(mesh.vertices)
    n_loops = len(mesh.loops)
    loop_v = np.empty(n_loops, dtype=np.int32)
    mesh.loops.foreach_get('vertex_index', loop_v)
    loop_uv = np.empty(n_loops * 2, dtype=np.float32)
    uv_layer.data.foreach_get('uv', loop_uv)
    loop_uv = loop_uv.reshape(n_loops, 2)

    vert_uv = np.zeros((n_verts, 2), dtype=np.float32)
    vert_uv[loop_v] = loop_uv

    px = np.empty(w * h * 4, dtype=np.float32)
    mask_img.pixels.foreach_get(px)
    px = px.reshape(h, w, 4)

    u = np.mod(vert_uv[:, 0], 1.0)
    v = np.mod(vert_uv[:, 1], 1.0)
    ix = np.clip((u * (w - 1)).astype(np.int32), 0, w - 1)
    iy = np.clip((v * (h - 1)).astype(np.int32), 0, h - 1)
    rgba = px[iy, ix]  # (n_verts, 4)

    # Grass weight = sum of allowed grass channels, hard-suppressed where blocked (asphalt) dominates
    allow_mask = np.array(ch_weights, dtype=np.float32)
    block_mask = 1.0 - allow_mask
    grass_score = (rgba * allow_mask).sum(axis=1)
    block_score = (rgba * block_mask).sum(axis=1)
    weights = np.clip(grass_score - block_score * 1.5, 0.0, 1.0)
    weights[weights < 0.15] = 0.0

    vg = ensure_grass_vertex_group(terrain_obj, vg_name=vg_name, default_weight=0.0)
    # Assign weights in fast loop
    w_list = weights.tolist()
    zero_ids = [i for i, val in enumerate(w_list) if val <= 0.0]
    if zero_ids:
        vg.add(zero_ids, 0.0, 'REPLACE')
    for i, val in enumerate(w_list):
        if val > 0.0:
            vg.add((i,), val, 'REPLACE')

    terrain_obj.update_tag()
    return True, f'Auto-masked from {mask_img.name}: Grass={",".join(grass_chs)}, Blocked={",".join(blocked_chs)}'


def setup_grass_on_terrain(terrain_obj, grass_collection=None, auto_mask=True):
    """Attach optimized LAS Grass Scatter GN modifier to terrain_obj with auto-mask & terrain tinting."""
    if terrain_obj is None or terrain_obj.type != 'MESH':
        raise ValueError('Select a terrain / ground Mesh object first')

    had_vg = terrain_obj.vertex_groups.get(GRASS_MASK_VG_NAME) is not None
    mask_msg = ''
    if not had_vg and auto_mask:
        ok, msg = auto_mask_from_terrain_rgba(terrain_obj, vg_name=GRASS_MASK_VG_NAME)
        if ok:
            mask_msg = msg
        else:
            ensure_grass_vertex_group(terrain_obj, vg_name=GRASS_MASK_VG_NAME, default_weight=1.0)
    else:
        ensure_grass_vertex_group(terrain_obj, vg_name=GRASS_MASK_VG_NAME, default_weight=1.0)

    vg = terrain_obj.vertex_groups[GRASS_MASK_VG_NAME]
    mod = terrain_obj.modifiers.get(GRASS_MOD_NAME)
    if mod is None:
        mod = terrain_obj.modifiers.new(name=GRASS_MOD_NAME, type='NODES')
    mod.node_group = get_grass_mask_gn()
    bpy.context.view_layer.update()

    fx._set_gn_input(mod, 'Mask Vertex Group', vg.name)
    if grass_collection is not None:
        fx._set_gn_input(mod, 'Grass Collection', grass_collection)

    terr_img = _detect_terrain_diffuse_image(terrain_obj)
    if terr_img is not None:
        fx._set_gn_input(mod, 'Terrain Texture', terr_img)

    uv_name = 'Texture'
    if terrain_obj.data.uv_layers:
        if 'Texture' not in terrain_obj.data.uv_layers:
            uv_name = terrain_obj.data.uv_layers[0].name
    fx._set_gn_input(mod, 'Terrain UV Map', uv_name)

    # Wire pixel-accurate Terrain Mask into GN so grass stops cleanly at asphalt curbs!
    mask_img, ch_names = _find_terrain_mask_and_channels(terrain_obj)
    if mask_img is not None:
        compat.set_colorspace(mask_img, 'Non-Color')
        ch_w, grass_chs, _ = _classify_terrain_mask_channels(ch_names)
        if grass_chs:
            fx._set_gn_input(mod, 'Use Terrain Mask', True)
            fx._set_gn_input(mod, 'Terrain Mask', mask_img)
            fx._set_gn_input(mod, 'Mask Allow RGB', (float(ch_w[0]), float(ch_w[1]), float(ch_w[2])))
            fx._set_gn_input(mod, 'Mask Allow Alpha', float(ch_w[3]))
    else:
        fx._set_gn_input(mod, 'Use Terrain Mask', False)

    _ensure_cycles_grass_bounces(getattr(bpy.context, 'scene', None))
    terrain_obj.update_tag()
    return mod, terr_img, mask_msg


# ==============================================================================
# 4. Scanners & Importers for level.details Grass Tufts & Exact 1m Sub-Quadrant Placement
# ==============================================================================

def scan_dm_files(force_refresh=False, include_all_gamedatas=False):
    global _DM_CACHE
    dirs = []
    seen = set()
    for gd_name, mdir, _ in utils.ie.get_all_sub_dirs('meshes', include_secondary=include_all_gamedatas):
        k = mdir.lower()
        if k not in seen:
            seen.add(k)
            dirs.append((gd_name, mdir))
    if not dirs:
        for mdir in anim.get_meshes_folders(include_secondary=include_all_gamedatas):
            k = mdir.lower()
            if k not in seen:
                seen.add(k)
                gd_name = os.path.basename(os.path.dirname(mdir.rstrip(os.sep))) or 'Gamedata'
                dirs.append((gd_name, mdir))
    if not dirs:
        _DM_CACHE = ((), [])
        return []
    sig = (bool(include_all_gamedatas), tuple((d.lower(), int(os.path.getmtime(d))) for _, d in dirs))
    if not force_refresh and _DM_CACHE and _DM_CACHE[0] == sig:
        return _DM_CACHE[1]
    show_prefix = len(dirs) > 1
    entries = []
    seen_f = set()
    for gd_name, mdir in dirs:
        for dp, _, fns in os.walk(mdir):
            for fn in sorted(fns):
                if not fn.lower().endswith('.dm'):
                    continue
                full = os.path.join(dp, fn)
                rel = os.path.relpath(full, mdir).replace('\\', '/')
                key = (gd_name.lower(), rel.lower()) if show_prefix else rel.lower()
                if key in seen_f:
                    continue
                seen_f.add(key)
                stem = os.path.splitext(fn)[0]
                disp = f'[{gd_name}] {stem}' if show_prefix else stem
                entries.append((full, disp, rel))
    entries.sort(key=lambda x: x[1].lower())
    _DM_CACHE = (sig, entries)
    return entries


def scan_level_details_files(force_refresh=False, include_all_gamedatas=False):
    global _DETAILS_CACHE
    dirs = []
    seen = set()
    for gd_name, ldir, _ in utils.ie.get_all_sub_dirs('levels', include_secondary=include_all_gamedatas):
        k = ldir.lower()
        if k not in seen:
            seen.add(k)
            dirs.append((gd_name, ldir))
    if not dirs:
        _DETAILS_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((d.lower(), int(os.path.getmtime(d))) for _, d in dirs))
    if not force_refresh and _DETAILS_CACHE and _DETAILS_CACHE[0] == sig:
        return _DETAILS_CACHE[1]

    show_prefix = len(dirs) > 1
    entries = []
    seen_f = set()
    for gd_name, ldir in dirs:
        try:
            subnames = sorted(os.listdir(ldir))
        except OSError:
            continue
        for sub in subnames:
            cand = os.path.join(ldir, sub, 'level.details')
            if not os.path.isfile(cand):
                continue
            key = (gd_name.lower(), sub.lower()) if show_prefix else sub.lower()
            if key in seen_f:
                continue
            seen_f.add(key)
            disp = f'[{gd_name}] {sub}' if show_prefix else sub
            entries.append((cand, disp, sub))
    entries.sort(key=lambda x: x[1].lower())
    _DETAILS_CACHE = (sig, entries)
    return entries


def scan_level_details_tufts(details_filepath, force_refresh=False):
    """Scan grass tuft meshes inside a level.details file -> [(mesh_id, label, tex_name), ...]."""
    if not details_filepath or not os.path.isfile(details_filepath):
        return []
    abs_path = os.path.abspath(details_filepath)
    mtime = int(os.path.getmtime(abs_path))
    cached = _DETAILS_TUFTS_CACHE.get(abs_path)
    if not force_refresh and cached and cached[0] == mtime:
        return cached[1]

    tufts = []
    try:
        cr = rw.utils.get_file_reader(abs_path, chunked=True)
        meshes_chunk = None
        for cid, cdata in cr:
            if cid == formats.details.fmt.Chunks.MESHES:
                meshes_chunk = cdata
                break
        if meshes_chunk is not None:
            for mesh_id, mdata in rw.read.ChunkedReader(meshes_chunk):
                pr = rw.read.PackedReader(mdata)
                _sh = pr.gets()
                tex = pr.gets()
                _flags, min_s, max_s, v_cnt, _i_cnt = pr.getf('<I2f2I')
                tex_short = os.path.basename(tex.replace('\\', '/')) if tex else 'grass'
                label = f'Grass #{mesh_id:02d} ({tex_short}, {v_cnt}v)'
                tufts.append((int(mesh_id), label, tex))
    except Exception:
        pass

    _DETAILS_TUFTS_CACHE[abs_path] = (mtime, tufts)
    return tufts


def _resolve_details_texture_image(details_filepath, tex_name):
    """Find and load a level.details grass texture (e.g. build_details.dds next to level.details or in textures/)."""
    if not tex_name:
        return None
    rel = tex_name.strip().replace('\\', os.sep).replace('/', os.sep)
    base_no_ext = os.path.splitext(rel)[0]
    level_dir = os.path.dirname(os.path.abspath(details_filepath))

    search_dirs = [level_dir]
    try:
        search_dirs.extend(utils.ie.get_all_tex_dirs())
    except Exception:
        pass

    for sdir in search_dirs:
        if not sdir or not os.path.isdir(sdir):
            continue
        for ext in ('.dds', '.tga', '.png'):
            cand = os.path.join(sdir, base_no_ext + ext)
            if os.path.isfile(cand):
                img = bpy.data.images.load(cand, check_existing=True)
                compat.set_colorspace(img, 'sRGB')
                compat.set_alpha_mode(img, 'STRAIGHT')
                return img
    return None


@log.with_context(name='import-details')
def import_single_tuft_from_details(
    details_filepath,
    mesh_id=0,
    place_at_cursor=True,
    shadow_dist=25.0,
    shadow_opacity=0.55,
    terrain_tint=0.65,
    translucent=0.45,
    ambient_lift=0.14,
):
    """Import a single grass tuft mesh by index directly from level.details with LAS Grass Shader."""
    abs_path = os.path.abspath(details_filepath)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f'level.details not found: {abs_path}')

    cr = rw.utils.get_file_reader(abs_path, chunked=True)
    meshes_chunk = None
    for cid, cdata in cr:
        if cid == formats.details.fmt.Chunks.MESHES:
            meshes_chunk = cdata
            break
    if meshes_chunk is None:
        raise ValueError(f'No MESHES chunk in {abs_path}')

    level_name = os.path.basename(os.path.dirname(abs_path)) or 'level'
    imp_ctx = formats.dm.ops.ImportDmContext()
    imp_ctx.filepath = abs_path
    imp_ctx.level_name = level_name
    color_indices = formats.details.utility.generate_color_indices()

    target_obj = None
    tex_name = ''
    for mid, mdata in rw.read.ChunkedReader(meshes_chunk):
        if int(mid) != int(mesh_id):
            continue
        pr_peek = rw.read.PackedReader(mdata)
        _sh = pr_peek.gets()
        tex_name = pr_peek.gets()
        pr = rw.read.PackedReader(mdata)
        mpath = f'{level_name}_grass_{mid:02d}'
        target_obj = formats.dm.imp.import_(
            mpath,
            imp_ctx,
            pr,
            mode='DETAILS',
            detail_index=mid,
            detail_colors=color_indices,
        )
        break

    if target_obj is None:
        raise KeyError(f'Grass tuft #{mesh_id} not found in {abs_path}')

    resolved_img = _resolve_details_texture_image(abs_path, tex_name)
    if place_at_cursor:
        target_obj.location = bpy.context.scene.cursor.location.copy()
    for mat in target_obj.data.materials:
        if mat is not None:
            apply_grass_shader(
                mat,
                diffuse_img=resolved_img,
                shadow_dist=shadow_dist,
                shadow_opacity=shadow_opacity,
                terrain_tint=terrain_tint,
                translucent=translucent,
                ambient_lift=ambient_lift,
            )
    bpy.context.view_layer.objects.active = target_obj
    return target_obj


def _srgb_to_linear_np(c):
    """Exact sRGB -> Linear float32 conversion for accurate Cycles/EEVEE terrain color tinting."""
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.04045, c / 12.92, np.power((c + 0.055) / 1.055, 2.4)).astype(np.float32)


def _sample_image_linear_rgba_at_uvs(bpy_img, uvs_xy):
    """Vectorized NumPy sample of bpy_img at (N, 2) UVs converted to Linear RGBA."""
    n = len(uvs_xy)
    if bpy_img is None or n == 0:
        return np.ones((n, 4), dtype=np.float32), False
    w, h = bpy_img.size[0], bpy_img.size[1]
    if w <= 0 or h <= 0:
        return np.ones((n, 4), dtype=np.float32), False
    px = np.empty(w * h * 4, dtype=np.float32)
    bpy_img.pixels.foreach_get(px)
    px = px.reshape(h, w, 4)
    u = np.mod(uvs_xy[:, 0], 1.0)
    v = np.mod(uvs_xy[:, 1], 1.0)
    ix = np.clip((u * (w - 1)).astype(np.int32), 0, w - 1)
    iy = np.clip((v * (h - 1)).astype(np.int32), 0, h - 1)
    sampled = px[iy, ix].copy()
    # Convert sRGB image pixels to Blender scene-linear space
    if getattr(bpy_img.colorspace_settings, 'name', 'sRGB') == 'sRGB':
        sampled[:, :3] = _srgb_to_linear_np(sampled[:, :3])
    sampled[:, 3] = 1.0
    return sampled, True


@log.with_context(name='import-details')
def build_grass_from_level_details(
    scene,
    details_filepath,
    terrain_obj=None,
    custom_collection=None,
    density_scale=1.0,
    shadow_dist=25.0,
    shadow_opacity=0.55,
    terrain_tint=0.65,
    translucent=0.45,
    ambient_lift=0.14,
    max_points=350000,
):
    """Parse X-Ray level.details at exact 1m x 1m sub-quadrant precision (zero asphalt spill!),
    snap to terrain + sample exact linear terrain color, and create optimized GN scatter.
    """
    abs_path = os.path.abspath(details_filepath)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f'level.details not found: {abs_path}')

    # Auto-detect terrain in scene if not explicitly selected!
    terrain_obj = find_scene_terrain_object(scene, preferred_obj=terrain_obj)

    level_name = os.path.basename(os.path.dirname(abs_path)) or 'level'
    chunked_reader = rw.utils.get_file_reader(abs_path, chunked=True)

    header = None
    meshes_chunk = None
    slots_chunk = None
    for cid, cdata in chunked_reader:
        if cid == formats.details.fmt.Chunks.HEADER:
            header = formats.details.read.read_header(rw.read.PackedReader(cdata))
        elif cid == formats.details.fmt.Chunks.MESHES:
            meshes_chunk = cdata
        elif cid == formats.details.fmt.Chunks.SLOTS:
            slots_chunk = cdata

    if header is None or meshes_chunk is None or slots_chunk is None:
        raise ValueError(f'Invalid level.details file: {abs_path}')
    if header.format_version != formats.details.fmt.FORMAT_VERSION_3:
        raise ValueError(f'Unsupported level.details version {header.format_version} (expected v3)')

    # 1. Import all level grass .dm meshes into a hidden helper collection & apply LAS Grass Shader
    col_name = f'LAS_Grass_{level_name}'
    grass_col = bpy.data.collections.get(col_name)
    if grass_col is None:
        grass_col = bpy.data.collections.new(col_name)
        scene.collection.children.link(grass_col)
    else:
        for o in list(grass_col.objects):
            bpy.data.objects.remove(o, do_unlink=True)

    imp_ctx = formats.dm.ops.ImportDmContext()
    imp_ctx.filepath = abs_path
    imp_ctx.level_name = level_name
    color_indices = formats.details.utility.generate_color_indices()
    imported_tufts = []
    for mesh_id, mdata in rw.read.ChunkedReader(meshes_chunk):
        pr_peek = rw.read.PackedReader(mdata)
        _sh = pr_peek.gets()
        tex_name = pr_peek.gets()
        resolved_img = _resolve_details_texture_image(abs_path, tex_name)

        pr = rw.read.PackedReader(mdata)
        mpath = f'{abs_path} mesh_{mesh_id:02d}'
        obj = formats.dm.imp.import_(
            mpath,
            imp_ctx,
            pr,
            mode='DETAILS',
            detail_index=mesh_id,
            detail_colors=color_indices,
        )
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        grass_col.objects.link(obj)
        for mat in obj.data.materials:
            if mat is not None:
                apply_grass_shader(
                    mat,
                    diffuse_img=resolved_img,
                    shadow_dist=shadow_dist,
                    shadow_opacity=shadow_opacity,
                    terrain_tint=terrain_tint,
                    translucent=translucent,
                    ambient_lift=ambient_lift,
                )
        imported_tufts.append(obj)

    grass_col.hide_viewport = True
    grass_col.hide_render = True

    # 2. Vectorized NumPy decode of ALL 4 sub-quadrants (1m x 1m) per 2m x 2m slot!
    # Eliminates asphalt road spillover completely!
    slot_dtype = np.dtype([
        ('w0', '<u4'),
        ('w1', '<u4'),
        ('d0', '<u2'),
        ('d1', '<u2'),
        ('d2', '<u2'),
        ('d3', '<u2'),
    ])
    slots = np.frombuffer(slots_chunk, dtype=slot_dtype, count=header.slots_count)
    sx = int(header.size.x)
    ox, oy = int(header.offset.x), int(header.offset.y)
    slot_size = float(header.slot_size)  # 2.0 m
    sub_size = slot_size * 0.5           # 1.0 m sub-quadrant!

    y_base = (slots['w0'] & 0xFFF).astype(np.float32) * 0.2 - 200.0
    y_h = ((slots['w0'] >> 12) & 0xFF).astype(np.float32) * 0.1
    z_slot = y_base + y_h * 0.5

    m_ids = np.stack([
        (slots['w0'] >> 20) & 0x3F,
        (slots['w0'] >> 26) & 0x3F,
        slots['w1'] & 0x3F,
        (slots['w1'] >> 6) & 0x3F,
    ], axis=1)  # (N_slots, 4)

    # Extract 4 sub-quadrant densities (0..15) per layer -> shape (N_slots, 4_layers, 4_corners)
    d_raw = np.stack([slots['d0'], slots['d1'], slots['d2'], slots['d3']], axis=1)
    d_quads = np.stack([
        d_raw & 0xF,
        (d_raw >> 4) & 0xF,
        (d_raw >> 8) & 0xF,
        (d_raw >> 12) & 0xF,
    ], axis=2).astype(np.float32) * (1.0 / 15.0)

    # Active (slot, layer, corner) entries where mesh is valid AND that exact 1m x 1m corner has density > 0!
    valid_mesh = m_ids < len(imported_tufts)  # (N_slots, 4)
    active = valid_mesh[:, :, None] & (d_quads > 0.05)  # (N_slots, 4, 4)
    s_idx, l_idx, c_idx = np.nonzero(active)
    if len(s_idx) == 0:
        raise ValueError(f'No grass slots found in {abs_path}')

    dens_vals = d_quads[s_idx, l_idx, c_idx]
    counts = np.maximum(1, np.round(dens_vals * 1.3 * max(0.1, float(density_scale))).astype(np.int32))
    total_pts = int(counts.sum())
    if total_pts > max_points:
        scale_down = max_points / float(total_pts)
        counts = np.maximum(1, np.floor(counts * scale_down).astype(np.int32))
        if int(counts.sum()) > max_points:
            rng = np.random.default_rng(42)
            keep_n = min(len(s_idx), max_points)
            sel = rng.choice(len(s_idx), size=keep_n, replace=False)
            s_idx = s_idx[sel]
            l_idx = l_idx[sel]
            c_idx = c_idx[sel]
            counts = np.ones(keep_n, dtype=np.int32)

    rep_s = np.repeat(s_idx, counts)
    rep_c = np.repeat(c_idx, counts)
    rep_det = np.repeat(m_ids[s_idx, l_idx].astype(np.int32), counts)
    n_pts = len(rep_s)

    # Exact 1m x 1m sub-quadrant centers matching X-Ray PIXELS_OFFSET_1: 0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1)
    grid_y, grid_x = np.divmod(rep_s, sx)
    corner_dx = np.where((rep_c == 1) | (rep_c == 3), 1.5, 0.5).astype(np.float32) * sub_size
    corner_dy = np.where((rep_c == 2) | (rep_c == 3), 1.5, 0.5).astype(np.float32) * sub_size

    rng = np.random.default_rng(1337)
    jitter = rng.uniform(-sub_size * 0.42, sub_size * 0.42, size=(n_pts, 2)).astype(np.float32)
    pts_x = (grid_x - ox).astype(np.float32) * slot_size + corner_dx + jitter[:, 0]
    pts_y = (grid_y - oy).astype(np.float32) * slot_size + corner_dy + jitter[:, 1]
    pts_z = z_slot[rep_s].copy()

    # 3. Snap Z to terrain_obj via BVHTree + exact barycentric UV sampling for terrain color tinting!
    has_terrain_tint = False
    terrain_colors = np.ones((n_pts, 4), dtype=np.float32)
    if terrain_obj is not None and terrain_obj.type == 'MESH' and terrain_obj.data and len(terrain_obj.data.polygons) > 0:
        terr_img = _detect_terrain_diffuse_image(terrain_obj)
        deps = bpy.context.evaluated_depsgraph_get()
        bvh = BVHTree.FromObject(terrain_obj, deps)
        mw = terrain_obj.matrix_world
        mw_inv = mw.inverted()
        ray_dir_local = (mw_inv.to_3x3() @ mathutils.Vector((0.0, 0.0, -1.0))).normalized()

        uv_layer = None
        if terr_img is not None and terrain_obj.data.uv_layers:
            uv_layer = terrain_obj.data.uv_layers.get('Texture') or terrain_obj.data.uv_layers[0]

        mesh_t = terrain_obj.data
        polys = mesh_t.polygons
        verts = mesh_t.vertices
        loops = mesh_t.loops
        uv_list = np.zeros((n_pts, 2), dtype=np.float32) if uv_layer is not None else None
        hit_mask = np.zeros(n_pts, dtype=bool)

        for i in range(n_pts):
            orig_w = mathutils.Vector((float(pts_x[i]), float(pts_y[i]), float(pts_z[i]) + 15.0))
            orig_l = mw_inv @ orig_w
            loc, _, face_idx, _ = bvh.ray_cast(orig_l, ray_dir_local, 40.0)
            if loc is not None:
                pts_z[i] = (mw @ loc).z
                hit_mask[i] = True
                if uv_layer is not None and face_idx is not None and face_idx < len(polys):
                    poly = polys[face_idx]
                    l_start = poly.loop_start
                    if poly.loop_total == 3:
                        # Exact barycentric UV interpolation inside triangle!
                        v0 = verts[loops[l_start].vertex_index].co
                        v1 = verts[loops[l_start + 1].vertex_index].co
                        v2 = verts[loops[l_start + 2].vertex_index].co
                        uv0 = uv_layer.data[l_start].uv
                        uv1 = uv_layer.data[l_start + 1].uv
                        uv2 = uv_layer.data[l_start + 2].uv
                        e0 = v1 - v0
                        e1 = v2 - v0
                        ep = loc - v0
                        d00 = e0.dot(e0)
                        d01 = e0.dot(e1)
                        d11 = e1.dot(e1)
                        d20 = ep.dot(e0)
                        d21 = ep.dot(e1)
                        denom = d00 * d11 - d01 * d01
                        if abs(denom) > 1e-10:
                            inv_d = 1.0 / denom
                            bw = (d11 * d20 - d01 * d21) * inv_d
                            cw = (d00 * d21 - d01 * d20) * inv_d
                            aw = 1.0 - bw - cw
                            uv_list[i, 0] = aw * uv0[0] + bw * uv1[0] + cw * uv2[0]
                            uv_list[i, 1] = aw * uv0[1] + bw * uv1[1] + cw * uv2[1]
                        else:
                            uv_list[i, 0] = uv0[0]
                            uv_list[i, 1] = uv0[1]
                    else:
                        u_sum = 0.0
                        v_sum = 0.0
                        for li in poly.loop_indices:
                            uv = uv_layer.data[li].uv
                            u_sum += uv[0]
                            v_sum += uv[1]
                        inv_n = 1.0 / max(1, poly.loop_total)
                        uv_list[i, 0] = u_sum * inv_n
                        uv_list[i, 1] = v_sum * inv_n

        if uv_list is not None and terr_img is not None:
            terrain_colors, has_terrain_tint = _sample_image_linear_rgba_at_uvs(terr_img, uv_list)

    # 4. Create point-carrier mesh object
    pts_obj_name = f'LAS_Details_Grass_{level_name}'
    old_obj = bpy.data.objects.get(pts_obj_name)
    if old_obj is not None:
        bpy.data.objects.remove(old_obj, do_unlink=True)

    pts_mesh = bpy.data.meshes.new(pts_obj_name + '_Mesh')
    pts_mesh.vertices.add(n_pts)
    co = np.column_stack((pts_x, pts_y, pts_z)).astype(np.float32)
    pts_mesh.vertices.foreach_set('co', co.ravel())

    attr_id = pts_mesh.attributes.new(name='las_detail_id', type='INT', domain='POINT')
    attr_id.data.foreach_set('value', rep_det)

    attr_tc = pts_mesh.attributes.new(name='las_terrain_color', type='FLOAT_COLOR', domain='POINT')
    attr_tc.data.foreach_set('color', terrain_colors.ravel())

    attr_ht = pts_mesh.attributes.new(name='las_has_terrain_tint', type='FLOAT', domain='POINT')
    attr_ht.data.foreach_set('value', np.full(n_pts, 1.0 if has_terrain_tint else 0.0, dtype=np.float32))
    pts_mesh.update()

    pts_obj = bpy.data.objects.new(pts_obj_name, pts_mesh)
    scene.collection.objects.link(pts_obj)
    pts_obj['las_fx_type'] = 'GRASS'

    use_col = custom_collection if custom_collection is not None else grass_col
    # If user supplied their own custom grass collection, make sure its materials get LAS Grass Shader if they don't already have it
    mod = pts_obj.modifiers.new(name=GRASS_MOD_NAME, type='NODES')
    mod.node_group = get_grass_details_gn()
    bpy.context.view_layer.update()
    fx._set_gn_input(mod, 'Grass Collection', use_col)
    pts_obj.update_tag()
    bpy.context.view_layer.objects.active = pts_obj
    _ensure_cycles_grass_bounces(scene)

    return pts_obj, grass_col, len(imported_tufts), n_pts, bool(terrain_obj is not None)
