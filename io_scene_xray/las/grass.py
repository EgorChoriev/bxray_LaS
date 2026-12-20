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

# Named shader group input indices/names
SOCK_SHADOW_DIST = 'Shadow Distance'
SOCK_TERRAIN_TINT = 'Terrain Tint'
SOCK_TRANSLUCENT = 'Translucent'
SOCK_SOFT_NORMAL = 'Soft Up Normal'
SOCK_ROOT_AO = 'Root AO'

_DM_CACHE = None
_DETAILS_CACHE = None
_DETAILS_TUFTS_CACHE = {}


# ==============================================================================
# 1. Game-Accurate Optimized Grass Shader (Translucency + Terrain Tint + Shadow Distance Cutoff)
# ==============================================================================

def get_grass_shader_group():
    """Return or create the Blender 4/5 'LAS Grass Shader' node group.

    Features:
    - Vertical normal blending (eliminates harsh crossed-card seams, matches X-Ray Engine look)
    - Subtle root-to-tip AO darkening
    - Diffuse + Translucent BSDF mix for sunlit grass glow
    - Automatic terrain albedo tinting via INSTANCER attribute 'las_terrain_color'
    - Distance-based shadow cutoff via INSTANCER 'las_cam_dist' + LightPath 'Is Shadow Ray'
    """
    existing = bpy.data.node_groups.get(GRASS_SHADER_GROUP_NAME)
    if existing is not None:
        return existing

    ng = bpy.data.node_groups.new(type='ShaderNodeTree', name=GRASS_SHADER_GROUP_NAME)
    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketShader', 'Shader')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Color', default_value=(0.22, 0.30, 0.12, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha', default_value=1.0, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_TERRAIN_TINT, default_value=0.45, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_TRANSLUCENT, default_value=0.35, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_SOFT_NORMAL, default_value=0.75, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_ROOT_AO, default_value=0.25, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', SOCK_SHADOW_DIST, default_value=25.0, min_value=0.0, max_value=500.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha Cutoff', default_value=0.35, min_value=0.0, max_value=1.0)

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1100, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (960, 0)
    L = ng.links.new

    # --- A. Terrain Color Tinting (via INSTANCER 'las_terrain_color' + 'las_has_terrain_tint') ---
    attr_tcol = ng.nodes.new('ShaderNodeAttribute')
    attr_tcol.attribute_type = 'INSTANCER'
    attr_tcol.attribute_name = 'las_terrain_color'
    attr_tcol.location = (-900, 320)

    attr_htint = ng.nodes.new('ShaderNodeAttribute')
    attr_htint.attribute_type = 'INSTANCER'
    attr_htint.attribute_name = 'las_has_terrain_tint'
    attr_htint.location = (-900, 500)

    tint_fac = ng.nodes.new('ShaderNodeMath')
    tint_fac.operation = 'MULTIPLY'
    tint_fac.use_clamp = True
    tint_fac.location = (-660, 440)
    L(attr_htint.outputs['Fac'], tint_fac.inputs[0])
    L(g_in.outputs[SOCK_TERRAIN_TINT], tint_fac.inputs[1])

    # Slight brightness compensation so multiplying terrain albedo doesn't darken grass too much
    tcol_boost = ng.nodes.new('ShaderNodeVectorMath')
    tcol_boost.operation = 'SCALE'
    tcol_boost.inputs['Scale'].default_value = 1.45
    tcol_boost.location = (-660, 260)
    L(attr_tcol.outputs['Color'], tcol_boost.inputs[0])

    mul_tint = ng.nodes.new('ShaderNodeMix')
    mul_tint.data_type = 'RGBA'
    mul_tint.blend_type = 'MULTIPLY'
    mul_tint.clamp_result = True
    mul_tint.location = (-420, 280)
    L(tint_fac.outputs['Value'], mul_tint.inputs['Factor'])
    L(g_in.outputs['Color'], mul_tint.inputs['A'])
    L(tcol_boost.outputs['Vector'], mul_tint.inputs['B'])

    # --- B. Subtle Root-to-Tip AO (Generated.Z) ---
    tc = ng.nodes.new('ShaderNodeTexCoord')
    tc.location = (-900, -140)
    sep_z = ng.nodes.new('ShaderNodeSeparateXYZ')
    sep_z.location = (-700, -140)
    L(tc.outputs['Generated'], sep_z.inputs['Vector'])

    ao_inv = ng.nodes.new('ShaderNodeMath')
    ao_inv.operation = 'SUBTRACT'
    ao_inv.inputs[0].default_value = 1.0
    ao_inv.use_clamp = True
    ao_inv.location = (-500, -140)
    L(g_in.outputs[SOCK_ROOT_AO], ao_inv.inputs[1])

    ao_map = ng.nodes.new('ShaderNodeMapRange')
    ao_map.clamp = True
    ao_map.inputs['From Min'].default_value = 0.0
    ao_map.inputs['From Max'].default_value = 0.45
    ao_map.inputs['To Max'].default_value = 1.0
    ao_map.location = (-300, -140)
    L(sep_z.outputs['Z'], ao_map.inputs['Value'])
    L(ao_inv.outputs['Value'], ao_map.inputs['To Min'])

    col_ao = ng.nodes.new('ShaderNodeMix')
    col_ao.data_type = 'RGBA'
    col_ao.blend_type = 'MULTIPLY'
    col_ao.inputs['Factor'].default_value = 1.0
    col_ao.location = (-100, 180)
    L(mul_tint.outputs['Result'], col_ao.inputs['A'])
    L(ao_map.outputs['Result'], col_ao.inputs['B'])

    # --- C. Vertical Normal Blending (soft game-like grass lighting across crossed cards) ---
    geom = ng.nodes.new('ShaderNodeNewGeometry')
    geom.location = (-660, -380)
    mix_nrm = ng.nodes.new('ShaderNodeMix')
    mix_nrm.data_type = 'VECTOR'
    mix_nrm.inputs['B'].default_value = (0.0, 0.0, 1.0)
    mix_nrm.location = (-420, -380)
    L(g_in.outputs[SOCK_SOFT_NORMAL], mix_nrm.inputs['Factor'])
    L(geom.outputs['Normal'], mix_nrm.inputs['A'])

    nrm_norm = ng.nodes.new('ShaderNodeVectorMath')
    nrm_norm.operation = 'NORMALIZE'
    nrm_norm.location = (-200, -380)
    L(mix_nrm.outputs['Result'], nrm_norm.inputs[0])

    # --- D. Diffuse + Translucent BSDF ---
    diff = ng.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Roughness'].default_value = 0.85
    diff.location = (120, 220)
    L(col_ao.outputs['Result'], diff.inputs['Color'])
    L(nrm_norm.outputs['Vector'], diff.inputs['Normal'])

    trans = ng.nodes.new('ShaderNodeBsdfTranslucent')
    trans.location = (120, 20)
    L(col_ao.outputs['Result'], trans.inputs['Color'])
    L(nrm_norm.outputs['Vector'], trans.inputs['Normal'])

    mix_sh = ng.nodes.new('ShaderNodeMixShader')
    mix_sh.location = (360, 140)
    L(g_in.outputs[SOCK_TRANSLUCENT], mix_sh.inputs['Fac'])
    L(diff.outputs['BSDF'], mix_sh.inputs[1])
    L(trans.outputs['BSDF'], mix_sh.inputs[2])

    # --- E. Alpha Cutout + Far Shadow Cutoff (Is Shadow Ray AND las_cam_dist > Shadow Distance) ---
    alpha_gt = ng.nodes.new('ShaderNodeMath')
    alpha_gt.operation = 'GREATER_THAN'
    alpha_gt.location = (120, -180)
    L(g_in.outputs['Alpha'], alpha_gt.inputs[0])
    L(g_in.outputs['Alpha Cutoff'], alpha_gt.inputs[1])

    attr_dist = ng.nodes.new('ShaderNodeAttribute')
    attr_dist.attribute_type = 'INSTANCER'
    attr_dist.attribute_name = 'las_cam_dist'
    attr_dist.location = (-420, -600)

    dist_gt = ng.nodes.new('ShaderNodeMath')
    dist_gt.operation = 'GREATER_THAN'
    dist_gt.location = (-160, -600)
    L(attr_dist.outputs['Fac'], dist_gt.inputs[0])
    L(g_in.outputs[SOCK_SHADOW_DIST], dist_gt.inputs[1])

    lp = ng.nodes.new('ShaderNodeLightPath')
    lp.location = (-420, -780)

    skip_shadow = ng.nodes.new('ShaderNodeMath')
    skip_shadow.operation = 'MULTIPLY'
    skip_shadow.location = (60, -660)
    L(dist_gt.outputs['Value'], skip_shadow.inputs[0])
    L(lp.outputs['Is Shadow Ray'], skip_shadow.inputs[1])

    keep_shadow = ng.nodes.new('ShaderNodeMath')
    keep_shadow.operation = 'SUBTRACT'
    keep_shadow.inputs[0].default_value = 1.0
    keep_shadow.use_clamp = True
    keep_shadow.location = (260, -660)
    L(skip_shadow.outputs['Value'], keep_shadow.inputs[1])

    final_vis = ng.nodes.new('ShaderNodeMath')
    final_vis.operation = 'MULTIPLY'
    final_vis.use_clamp = True
    final_vis.location = (460, -240)
    L(alpha_gt.outputs['Value'], final_vis.inputs[0])
    L(keep_shadow.outputs['Value'], final_vis.inputs[1])

    transp = ng.nodes.new('ShaderNodeBsdfTransparent')
    transp.location = (460, 260)

    mix_alpha = ng.nodes.new('ShaderNodeMixShader')
    mix_alpha.location = (700, 80)
    L(final_vis.outputs['Value'], mix_alpha.inputs['Fac'])
    L(transp.outputs['BSDF'], mix_alpha.inputs[1])
    L(mix_sh.outputs['Shader'], mix_alpha.inputs[2])
    L(mix_alpha.outputs['Shader'], g_out.inputs['Shader'])

    return ng


def _find_material_diffuse_image(mat):
    if not mat or not getattr(mat, 'node_tree', None):
        return None
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None:
            low = (n.image.name or '').lower()
            if 'bump' not in low and 'mask' not in low:
                return n.image
    for n in mat.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image is not None:
            return n.image
    return None


def apply_grass_shader(mat, diffuse_img=None, shadow_dist=25.0, terrain_tint=0.45):
    """Apply optimized game-accurate LAS Grass Shader to a grass tuft material."""
    if diffuse_img is None:
        diffuse_img = _find_material_diffuse_image(mat)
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
    grp.inputs[SOCK_TERRAIN_TINT].default_value = float(terrain_tint)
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


def update_all_grass_shaders(shadow_dist=None, terrain_tint=None, translucent=None):
    """Live-update Shadow Distance / Terrain Tint across all LAS Grass Shader materials in the scene."""
    updated = 0
    for mat in bpy.data.materials:
        if not getattr(mat, 'node_tree', None):
            continue
        for node in mat.node_tree.nodes:
            if node.type == 'GROUP' and node.node_tree and node.node_tree.name == GRASS_SHADER_GROUP_NAME:
                if shadow_dist is not None and SOCK_SHADOW_DIST in node.inputs:
                    node.inputs[SOCK_SHADOW_DIST].default_value = float(shadow_dist)
                if terrain_tint is not None and SOCK_TERRAIN_TINT in node.inputs:
                    node.inputs[SOCK_TERRAIN_TINT].default_value = float(terrain_tint)
                if translucent is not None and SOCK_TRANSLUCENT in node.inputs:
                    node.inputs[SOCK_TRANSLUCENT].default_value = float(translucent)
                updated += 1
    return updated


# ==============================================================================
# 2. High-Performance Geometry Nodes (Single-Pass Scatter + Fast Cone Culling + Terrain Tint)
# ==============================================================================

def _build_camera_cull_and_dist_nodes(ng, pos_out, cull_mode_out, fov_deg_out, near_end_out, far_end_out, is_vp_out):
    """Build ultra-fast ~15-node camera cone culling + camera distance subgraph (ZERO mesh topology edits)."""
    L = ng.links.new

    active_cam = ng.nodes.new('GeometryNodeInputActiveCamera')
    active_cam.location = (-1320, -520)

    cam_info = ng.nodes.new('GeometryNodeObjectInfo')
    cam_info.transform_space = 'RELATIVE'
    cam_info.location = (-1120, -520)
    L(active_cam.outputs['Active Camera'], cam_info.inputs['Object'])

    # Distance from camera to point
    dist_node = ng.nodes.new('ShaderNodeVectorMath')
    dist_node.operation = 'DISTANCE'
    dist_node.location = (-840, -380)
    L(pos_out, dist_node.inputs[0])
    L(cam_info.outputs['Location'], dist_node.inputs[1])
    dist_out = dist_node.outputs['Value']

    # Vector from camera to point (normalized)
    to_pt = ng.nodes.new('ShaderNodeVectorMath')
    to_pt.operation = 'SUBTRACT'
    to_pt.location = (-840, -560)
    L(pos_out, to_pt.inputs[0])
    L(cam_info.outputs['Location'], to_pt.inputs[1])

    to_pt_n = ng.nodes.new('ShaderNodeVectorMath')
    to_pt_n.operation = 'NORMALIZE'
    to_pt_n.location = (-640, -560)
    L(to_pt.outputs['Vector'], to_pt_n.inputs[0])

    # Camera forward vector = rotate (0, 0, -1) by camera rotation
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

    # cos(radians(fov_deg * 0.5))
    half_rad = ng.nodes.new('ShaderNodeMath')
    half_rad.operation = 'MULTIPLY'
    half_rad.inputs[1].default_value = math.pi / 360.0  # deg -> half-angle radians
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

    # Keep safety bubble (dist < 6m) around camera feet so nearby grass never clips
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

    # Near & Far distance bands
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
    required_sock = 'Grass Density X' if details_mode else 'Density on Render X'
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
    if not details_mode:
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketImage', 'Terrain Texture')
        compat.new_group_socket(ng, 'INPUT', 'NodeSocketString', 'Terrain UV Map', default_value='Texture')

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-1680, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (1820, 0)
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
        pts_out = dist_pts.outputs['Points']
    else:
        # Viewport density switch: Viewport -> Viewport Density Ratio, Render -> 1.0
        vp_ratio_sw = ng.nodes.new('GeometryNodeSwitch')
        vp_ratio_sw.input_type = 'FLOAT'
        vp_ratio_sw.inputs['False'].default_value = 1.0
        vp_ratio_sw.location = (-1040, -140)
        L(is_vp.outputs['Is Viewport'], vp_ratio_sw.inputs['Switch'])
        L(g_in.outputs['Viewport Density Ratio'], vp_ratio_sw.inputs['True'])

        # level.details mode: Mesh to Points + live Grass Density X duplication with subtle XY jitter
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
        fx._set_rv_socket(rv_jit, 'Min', (-0.35, -0.35, 0.0))
        fx._set_rv_socket(rv_jit, 'Max', (0.35, 0.35, 0.0))
        fx._set_rv_socket(rv_jit, 'Seed', 88)
        rv_jit.location = (-520, 420)

        is_dup = ng.nodes.new('FunctionNodeCompare')
        is_dup.data_type = 'INT'
        is_dup.operation = 'GREATER_THAN'
        fx._set_rv_socket(is_dup, 'B', 0)
        is_dup.location = (-340, 420)
        L(dup.outputs['Duplicate Index'], fx._get_rv_socket(is_dup, 'A'))

        set_pos = ng.nodes.new('GeometryNodeSetPosition')
        set_pos.location = (-280, 200)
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
    rv_thin.location = (220, 120)

    far_keep = ng.nodes.new('FunctionNodeCompare')
    far_keep.data_type = 'FLOAT'
    far_keep.operation = 'LESS_THAN'
    far_keep.location = (420, 60)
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
        final_sel_out = sel_any.outputs['Boolean']

    # Random Z rotation & random uniform scale
    rv_z = ng.nodes.new('FunctionNodeRandomValue')
    rv_z.data_type = 'FLOAT'
    fx._set_rv_socket(rv_z, 'Min', 0.0)
    fx._set_rv_socket(rv_z, 'Max', 6.283185)
    fx._set_rv_socket(rv_z, 'Seed', 31)
    rv_z.location = (620, 440)

    comb_rot = ng.nodes.new('ShaderNodeCombineXYZ')
    comb_rot.location = (820, 440)
    L(fx._get_rv_output(rv_z), comb_rot.inputs['Z'])

    rv_scale = ng.nodes.new('FunctionNodeRandomValue')
    rv_scale.data_type = 'FLOAT'
    fx._set_rv_socket(rv_scale, 'Seed', 47)
    rv_scale.location = (620, 620)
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
    inst.location = (1220, 140)
    L(pts_out, inst.inputs['Points'])
    L(final_sel_out, inst.inputs['Selection'])
    L(col_info.outputs['Instances'], inst.inputs['Instance'])
    L(comb_rot.outputs['Vector'], inst.inputs['Rotation'])
    L(fx._get_rv_output(rv_scale), inst.inputs['Scale'])

    if details_mode:
        # Pick exact detail species from level.details per point!
        det_id = ng.nodes.new('GeometryNodeInputNamedAttribute')
        det_id.data_type = 'INT'
        det_id.inputs['Name'].default_value = 'las_detail_id'
        det_id.location = (980, 40)
        L(det_id.outputs['Attribute'], inst.inputs['Instance Index'])

    # Store camera distance on INSTANCE domain for shader far-shadow cutoff!
    store_dist = ng.nodes.new('GeometryNodeStoreNamedAttribute')
    store_dist.domain = 'INSTANCE'
    store_dist.data_type = 'FLOAT'
    store_dist.inputs['Name'].default_value = 'las_cam_dist'
    store_dist.location = (1420, 140)
    L(inst.outputs['Instances'], store_dist.inputs['Geometry'])
    L(dist_out, store_dist.inputs['Value'])
    cur_geom = store_dist.outputs['Geometry']

    if not details_mode:
        # Sample Terrain Diffuse Texture at point UV -> store 'las_terrain_color' on INSTANCE!
        uv_attr = ng.nodes.new('GeometryNodeInputNamedAttribute')
        uv_attr.data_type = 'FLOAT_VECTOR'
        uv_attr.location = (980, -520)
        L(g_in.outputs['Terrain UV Map'], uv_attr.inputs['Name'])

        img_tex = ng.nodes.new('GeometryNodeImageTexture')
        img_tex.location = (1200, -520)
        L(g_in.outputs['Terrain Texture'], img_tex.inputs['Image'])
        L(uv_attr.outputs['Attribute'], img_tex.inputs['Vector'])

        store_tcol = ng.nodes.new('GeometryNodeStoreNamedAttribute')
        store_tcol.domain = 'INSTANCE'
        store_tcol.data_type = 'FLOAT_COLOR'
        store_tcol.inputs['Name'].default_value = 'las_terrain_color'
        store_tcol.location = (1580, 140)
        L(cur_geom, store_tcol.inputs['Geometry'])
        L(img_tex.outputs['Color'], store_tcol.inputs['Value'])

        # Check if terrain texture sampled non-zero (has_tint = 1 if len(rgb) > 0.001)
        col_len = ng.nodes.new('ShaderNodeVectorMath')
        col_len.operation = 'LENGTH'
        col_len.location = (1420, -460)
        L(img_tex.outputs['Color'], col_len.inputs[0])
        has_t = ng.nodes.new('ShaderNodeMath')
        has_t.operation = 'GREATER_THAN'
        has_t.inputs[1].default_value = 0.001
        has_t.location = (1580, -460)
        L(col_len.outputs['Value'], has_t.inputs[0])

        store_ht = ng.nodes.new('GeometryNodeStoreNamedAttribute')
        store_ht.domain = 'INSTANCE'
        store_ht.data_type = 'FLOAT'
        store_ht.inputs['Name'].default_value = 'las_has_terrain_tint'
        store_ht.location = (1720, 140)
        L(store_tcol.outputs['Geometry'], store_ht.inputs['Geometry'])
        L(has_t.outputs['Value'], store_ht.inputs['Value'])

        # Keep original terrain mesh visible underneath!
        join = ng.nodes.new('GeometryNodeJoinGeometry')
        join.location = (1880, 140)
        L(g_in.outputs['Geometry'], join.inputs['Geometry'])
        L(store_ht.outputs['Geometry'], join.inputs['Geometry'])
        g_out.location = (2060, 140)
        L(join.outputs['Geometry'], g_out.inputs['Geometry'])
    else:
        L(cur_geom, g_out.inputs['Geometry'])

    return ng


def get_grass_mask_gn():
    return _build_grass_gn(GRASS_GN_MASK_NAME, details_mode=False)


def get_grass_details_gn():
    return _build_grass_gn(GRASS_GN_DETAILS_NAME, details_mode=True)


# ==============================================================================
# 3. Vertex Group Mask Management & Terrain Setup
# ==============================================================================

def _detect_terrain_diffuse_image(obj):
    if obj is None or obj.type != 'MESH' or not obj.data:
        return None
    for mat in obj.data.materials:
        img = _find_material_diffuse_image(mat)
        if img is not None:
            return img
    return None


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


def setup_grass_on_terrain(terrain_obj, grass_collection=None, fill_if_empty=True):
    """Attach optimized LAS Grass Scatter GN modifier to terrain_obj with auto-detected terrain texture & UV."""
    if terrain_obj is None or terrain_obj.type != 'MESH':
        raise ValueError('Select a terrain / ground Mesh object first')

    vg = ensure_grass_vertex_group(terrain_obj, vg_name=GRASS_MASK_VG_NAME, default_weight=1.0 if fill_if_empty else 0.0)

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

    terrain_obj.update_tag()
    return mod, terr_img


# ==============================================================================
# 4. Scanners & Importers for Standalone .dm Tufts and level.details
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
def import_single_tuft_from_details(details_filepath, mesh_id=0, place_at_cursor=True, shadow_dist=25.0, terrain_tint=0.45):
    """Import a single grass tuft mesh by index directly from a level.details file with LAS Grass Shader."""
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
            apply_grass_shader(mat, diffuse_img=resolved_img, shadow_dist=shadow_dist, terrain_tint=terrain_tint)
    bpy.context.view_layer.objects.active = target_obj
    return target_obj


def import_single_grass_tuft(filepath, place_at_cursor=True, shadow_dist=25.0, terrain_tint=0.45):
    """Import a single .dm grass tuft from gamedata and apply optimized LAS Grass Shader."""
    abs_path = os.path.abspath(filepath)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f'DM file not found: {abs_path}')

    before = set(bpy.data.objects)
    bpy.ops.xray_import.dm(
        directory=os.path.dirname(abs_path),
        files=[{'name': os.path.basename(abs_path)}],
    )

    new_objs = [o for o in bpy.data.objects if o not in before]
    tuft = next((o for o in new_objs if o.type == 'MESH'), None)
    if tuft is not None:
        if place_at_cursor:
            tuft.location = bpy.context.scene.cursor.location.copy()
        for mat in tuft.data.materials:
            if mat is not None:
                apply_grass_shader(mat, shadow_dist=shadow_dist, terrain_tint=terrain_tint)
        bpy.context.view_layer.objects.active = tuft
    return tuft


def _sample_image_rgb_at_uvs(bpy_img, uvs_xy):
    """Vectorized NumPy bilinear/nearest sample of bpy_img at (N, 2) UVs -> (N, 4) float32 RGBA."""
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
    return px[iy, ix], True


@log.with_context(name='import-details')
def build_grass_from_level_details(
    scene,
    details_filepath,
    terrain_obj=None,
    density_scale=1.0,
    shadow_dist=25.0,
    terrain_tint=0.45,
    max_points=350000,
):
    """Parse X-Ray level.details via NumPy, import grass tufts with LAS Grass Shader, and create optimized GN scatter."""
    abs_path = os.path.abspath(details_filepath)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f'level.details not found: {abs_path}')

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
        # Move into dedicated grass collection and keep out of main scene view
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        grass_col.objects.link(obj)
        for mat in obj.data.materials:
            if mat is not None:
                apply_grass_shader(mat, diffuse_img=resolved_img, shadow_dist=shadow_dist, terrain_tint=terrain_tint)
        imported_tufts.append(obj)

    # Hide the source tufts collection from viewport/render (GN Collection Info still instances them!)
    grass_col.hide_viewport = True
    grass_col.hide_render = True

    # 2. Vectorized NumPy decode of ALL slots (250k slots in <0.1s!)
    slot_dtype = np.dtype([
        ('w0', '<u4'),
        ('w1', '<u4'),
        ('d0', '<u2'),
        ('d1', '<u2'),
        ('d2', '<u2'),
        ('d3', '<u2'),
    ])
    slots = np.frombuffer(slots_chunk, dtype=slot_dtype, count=header.slots_count)
    sx, sy = int(header.size.x), int(header.size.y)
    ox, oy = int(header.offset.x), int(header.offset.y)
    slot_size = float(header.slot_size)  # 2.0 m

    y_base = (slots['w0'] & 0xFFF).astype(np.float32) * 0.2 - 200.0
    y_h = ((slots['w0'] >> 12) & 0xFF).astype(np.float32) * 0.1
    z_slot = y_base + y_h * 0.5

    m_ids = np.stack([
        (slots['w0'] >> 20) & 0x3F,
        (slots['w0'] >> 26) & 0x3F,
        slots['w1'] & 0x3F,
        (slots['w1'] >> 6) & 0x3F,
    ], axis=1)  # (N, 4)

    # Average density (0..15) across the 4 sub-quadrants per detail slot
    d_arr = np.stack([slots['d0'], slots['d1'], slots['d2'], slots['d3']], axis=1)  # (N, 4)
    d_avg = (
        (d_arr & 0xF)
        + ((d_arr >> 4) & 0xF)
        + ((d_arr >> 8) & 0xF)
        + ((d_arr >> 12) & 0xF)
    ).astype(np.float32) * (1.0 / 60.0)  # normalized 0..1

    # Slot world X, Y centers
    grid_y, grid_x = np.divmod(np.arange(header.slots_count, dtype=np.int32), sx)
    wx = (grid_x - ox).astype(np.float32) * slot_size + slot_size * 0.5
    wy = (grid_y - oy).astype(np.float32) * slot_size + slot_size * 0.5

    valid_mask = (m_ids < len(imported_tufts)) & (d_avg > 0.02)
    slot_idx, layer_idx = np.nonzero(valid_mask)
    if len(slot_idx) == 0:
        raise ValueError(f'No grass slots found in {abs_path}')

    # Number of grass instances per active (slot, layer) scaled by density_scale
    dens_vals = d_avg[slot_idx, layer_idx]
    counts = np.maximum(1, np.round(dens_vals * 2.5 * max(0.1, float(density_scale))).astype(np.int32))
    total_pts = int(counts.sum())
    if total_pts > max_points:
        scale_down = max_points / float(total_pts)
        counts = np.maximum(1, np.floor(counts * scale_down).astype(np.int32))
        if int(counts.sum()) > max_points:
            # Subsample active slots deterministically
            rng = np.random.default_rng(42)
            keep_n = min(len(slot_idx), max_points)
            sel = rng.choice(len(slot_idx), size=keep_n, replace=False)
            slot_idx = slot_idx[sel]
            layer_idx = layer_idx[sel]
            counts = np.ones(keep_n, dtype=np.int32)

    rep_slot = np.repeat(slot_idx, counts)
    rep_det = np.repeat(m_ids[slot_idx, layer_idx].astype(np.int32), counts)
    n_pts = len(rep_slot)

    rng = np.random.default_rng(1337)
    jitter = rng.uniform(-slot_size * 0.48, slot_size * 0.48, size=(n_pts, 2)).astype(np.float32)
    pts_x = wx[rep_slot] + jitter[:, 0]
    pts_y = wy[rep_slot] + jitter[:, 1]
    pts_z = z_slot[rep_slot].copy()

    # Optional: snap Z to terrain_obj via BVHTree + sample exact terrain diffuse color per point!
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
        polys = terrain_obj.data.polygons
        verts = terrain_obj.data.vertices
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
                    # Fast centroid UV of hit face (accurate for terrain grids & super fast)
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
            terrain_colors, has_terrain_tint = _sample_image_rgb_at_uvs(terr_img, uv_list)

    # 3. Create point-carrier mesh object with 'las_detail_id' + 'las_terrain_color' + 'las_has_terrain_tint'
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

    mod = pts_obj.modifiers.new(name=GRASS_MOD_NAME, type='NODES')
    mod.node_group = get_grass_details_gn()
    bpy.context.view_layer.update()
    fx._set_gn_input(mod, 'Grass Collection', grass_col)
    pts_obj.update_tag()
    bpy.context.view_layer.objects.active = pts_obj

    return pts_obj, grass_col, len(imported_tufts), n_pts
