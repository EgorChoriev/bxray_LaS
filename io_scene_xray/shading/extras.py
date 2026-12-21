# blender modules
import bpy

# addon modules
from . import compat


LEAF_GROUP_NAME = 'Leaf Shading'
WATER_GROUP_NAME = 'Simple Water Shading'

_FOLIAGE_KEYWORDS = (
    'trees_', 'trees\\', 'trees/', 'flora', 'bush', 'leaf', 'leaves',
    'foliage', 'vetk', 'kamysh', 'reed', 'grass', 'sedge', 'fern',
)
_FOLIAGE_SHADERS = (
    'def_shaders\\def_trans', 'def_shaders/def_trans',
    'flora\\', 'flora/', 'trees\\', 'trees/',
)
_WATER_KEYWORDS = (
    'water_', 'water\\', 'water/', 'effects\\water', 'effects/water',
)


def get_leaf_shading_group():
    """Return or create the Blender 4/5 compatible 'Leaf Shading' translucent foliage node group."""
    existing = bpy.data.node_groups.get(LEAF_GROUP_NAME)
    if existing is not None:
        return existing

    ng = bpy.data.node_groups.new(type='ShaderNodeTree', name=LEAF_GROUP_NAME)
    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketShader', 'Shader')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Color', default_value=(0.18, 0.28, 0.10, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha', default_value=1.0, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Translucent Intensity', default_value=0.45, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Roughness', default_value=0.65, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketVector', 'Normal')

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-560, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (560, 0)

    diff = ng.nodes.new('ShaderNodeBsdfDiffuse')
    diff.location = (-200, 140)

    trans = ng.nodes.new('ShaderNodeBsdfTranslucent')
    trans.location = (-200, -100)

    mix_leaf = ng.nodes.new('ShaderNodeMixShader')
    mix_leaf.location = (80, 60)

    transp = ng.nodes.new('ShaderNodeBsdfTransparent')
    transp.location = (80, 240)

    mix_alpha = ng.nodes.new('ShaderNodeMixShader')
    mix_alpha.location = (320, 80)

    L = ng.links.new
    L(g_in.outputs['Color'], diff.inputs['Color'])
    L(g_in.outputs['Roughness'], diff.inputs['Roughness'])
    L(g_in.outputs['Normal'], diff.inputs['Normal'])

    L(g_in.outputs['Color'], trans.inputs['Color'])
    L(g_in.outputs['Normal'], trans.inputs['Normal'])

    L(g_in.outputs['Translucent Intensity'], mix_leaf.inputs['Fac'])
    L(diff.outputs['BSDF'], mix_leaf.inputs[1])
    L(trans.outputs['BSDF'], mix_leaf.inputs[2])

    L(g_in.outputs['Alpha'], mix_alpha.inputs['Fac'])
    L(transp.outputs['BSDF'], mix_alpha.inputs[1])
    L(mix_leaf.outputs['Shader'], mix_alpha.inputs[2])
    L(mix_alpha.outputs['Shader'], g_out.inputs['Shader'])

    return ng


def get_water_shading_group():
    """Return or create the Blender 4/5 compatible 'Simple Water Shading' node group."""
    existing = bpy.data.node_groups.get(WATER_GROUP_NAME)
    if existing is not None:
        return existing

    ng = bpy.data.node_groups.new(type='ShaderNodeTree', name=WATER_GROUP_NAME)
    compat.new_group_socket(ng, 'OUTPUT', 'NodeSocketShader', 'Shader')
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketColor', 'Water Color', default_value=(0.035, 0.065, 0.055, 1.0))
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Roughness', default_value=0.05, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Alpha', default_value=0.86, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'IOR', default_value=1.333, min_value=1.0, max_value=2.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wave Scale', default_value=14.0, min_value=0.1, max_value=200.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wave Detail', default_value=6.0, min_value=0.0, max_value=15.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wave Strength', default_value=0.14, min_value=0.0, max_value=1.0)
    compat.new_group_socket(ng, 'INPUT', 'NodeSocketFloat', 'Wave Phase', default_value=0.0)

    g_in = ng.nodes.new('NodeGroupInput')
    g_in.location = (-740, 0)
    g_out = ng.nodes.new('NodeGroupOutput')
    g_out.is_active_output = True
    g_out.location = (520, 0)

    tc = ng.nodes.new('ShaderNodeTexCoord')
    tc.location = (-740, -260)

    noise = ng.nodes.new('ShaderNodeTexNoise')
    noise.noise_dimensions = '4D'
    noise.inputs['Roughness'].default_value = 0.55
    noise.location = (-440, -220)

    bump = ng.nodes.new('ShaderNodeBump')
    bump.inputs['Distance'].default_value = 0.12
    bump.location = (-160, -220)

    bsdf = ng.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.location = (140, 60)
    if 'Specular IOR Level' in bsdf.inputs:
        bsdf.inputs['Specular IOR Level'].default_value = 0.65

    L = ng.links.new
    L(tc.outputs['Object'], noise.inputs['Vector'])
    L(g_in.outputs['Wave Phase'], noise.inputs['W'])
    L(g_in.outputs['Wave Scale'], noise.inputs['Scale'])
    L(g_in.outputs['Wave Detail'], noise.inputs['Detail'])

    L(g_in.outputs['Wave Strength'], bump.inputs['Strength'])
    L(noise.outputs['Fac'], bump.inputs['Height'])

    L(g_in.outputs['Water Color'], bsdf.inputs['Base Color'])
    L(g_in.outputs['Roughness'], bsdf.inputs['Roughness'])
    L(g_in.outputs['IOR'], bsdf.inputs['IOR'])
    L(g_in.outputs['Alpha'], bsdf.inputs['Alpha'])
    L(bump.outputs['Normal'], bsdf.inputs['Normal'])
    L(bsdf.outputs['BSDF'], g_out.inputs['Shader'])

    return ng


def _find_diffuse_image(mat):
    """Extract the primary diffuse image from an existing material node tree."""
    if not mat or not mat.use_nodes or not mat.node_tree:
        return None
    for node in mat.node_tree.nodes:
        if node.type == 'TEX_IMAGE' and node.image is not None:
            low = (node.image.name or '').lower()
            if 'bump' not in low and 'detail' not in low and '_mask' not in low:
                return node.image
    for node in mat.node_tree.nodes:
        if node.type == 'TEX_IMAGE' and node.image is not None:
            return node.image
    return None


def _material_tags(mat):
    """Collect lowercase name, eshader, and primary image name for classification."""
    parts = [(mat.name or '').lower()]
    xr = getattr(mat, 'xray', None)
    if xr is not None:
        parts.append((getattr(xr, 'eshader', '') or '').lower())
    img = _find_diffuse_image(mat)
    if img is not None:
        parts.append((img.name or '').lower())
        parts.append((getattr(img, 'filepath', '') or '').lower())
    return ' '.join(parts)


def is_water_material(mat, rel_tex='', eshader=''):
    hay = f'{(mat.name or "").lower()} {(rel_tex or "").lower()} {(eshader or "").lower()}'
    if not rel_tex and not eshader:
        hay = _material_tags(mat)
    return any(k in hay for k in _WATER_KEYWORDS)


def is_foliage_material(mat):
    hay = _material_tags(mat)
    if any(k in hay for k in _WATER_KEYWORDS):
        return False
    if any(k in hay for k in _FOLIAGE_KEYWORDS):
        return True
    xr = getattr(mat, 'xray', None)
    if xr is not None:
        esh = (getattr(xr, 'eshader', '') or '').lower()
        if any(s in esh for s in _FOLIAGE_SHADERS):
            return True
    return False


def apply_leaf_shading(mat, diffuse_image=None):
    """Rebuild a material with translucent Leaf Shading preserving its diffuse image & alpha."""
    if diffuse_image is None:
        diffuse_image = _find_diffuse_image(mat)
    compat.ensure_material_nodes(mat, clip_alpha=True)
    mat.use_backface_culling = False
    nt = mat.node_tree
    nt.nodes.clear()
    L = nt.links.new

    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (420, 0)

    grp = nt.nodes.new('ShaderNodeGroup')
    grp.node_tree = get_leaf_shading_group()
    grp.location = (100, 0)
    L(grp.outputs['Shader'], out.inputs['Surface'])

    if diffuse_image is not None:
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = diffuse_image
        tex.location = (-260, 40)
        L(tex.outputs['Color'], grp.inputs['Color'])
        L(tex.outputs['Alpha'], grp.inputs['Alpha'])

    return True


def apply_water_shading(mat):
    """Rebuild a material with Simple Water Shading."""
    compat.ensure_material_nodes(mat, clip_alpha=False)
    mat.use_backface_culling = False
    nt = mat.node_tree
    nt.nodes.clear()
    L = nt.links.new

    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (380, 0)

    grp = nt.nodes.new('ShaderNodeGroup')
    grp.node_tree = get_water_shading_group()
    grp.location = (60, 0)
    L(grp.outputs['Shader'], out.inputs['Surface'])
    return True


def _collect_materials(objects=None):
    if objects:
        mats = []
        seen = set()
        for obj in objects:
            if obj.type != 'MESH' or not obj.data:
                continue
            for mat in obj.data.materials:
                if mat is not None and mat.name not in seen:
                    seen.add(mat.name)
                    mats.append(mat)
        return mats
    return [m for m in bpy.data.materials if m.users > 0 and not m.name.startswith('LAS_Particle_Mat_')]


def convert_foliage_materials_to_leaf_shading(objects=None):
    """Convert foliage/leaf/bush materials to translucent Leaf Shading. Returns count converted."""
    count = 0
    for mat in _collect_materials(objects):
        if not is_foliage_material(mat):
            continue
        # Skip if already using Leaf Shading
        if mat.use_nodes and mat.node_tree:
            if any(n.type == 'GROUP' and n.node_tree and n.node_tree.name == LEAF_GROUP_NAME for n in mat.node_tree.nodes):
                continue
        if apply_leaf_shading(mat):
            count += 1
    return count


def convert_water_materials_to_water_shading(objects=None):
    """Convert water materials to Simple Water Shading. Returns count converted."""
    count = 0
    for mat in _collect_materials(objects):
        if not is_water_material(mat):
            continue
        if mat.use_nodes and mat.node_tree:
            if any(n.type == 'GROUP' and n.node_tree and n.node_tree.name == WATER_GROUP_NAME for n in mat.node_tree.nodes):
                continue
        if apply_water_shading(mat):
            count += 1
    return count
