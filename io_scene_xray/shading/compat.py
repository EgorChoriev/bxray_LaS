# standart modules
import os

# blender modules
import bpy


IMGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'imgs')


def is_blender_4_plus():
    return bpy.app.version >= (4, 0, 0)


def is_blender_5_plus():
    return bpy.app.version >= (5, 0, 0)


def new_group_socket(
    tree,
    in_out,
    socket_type,
    name,
    default_value=None,
    min_value=None,
    max_value=None,
    hide_value=None,
    attribute_domain=None,
):
    """Create an input or output socket on a ShaderNodeTree across Blender 3.x / 4.x / 5.x."""
    subtype = None
    actual_type = socket_type

    if is_blender_4_plus():
        if socket_type == 'NodeSocketFloatFactor':
            actual_type = 'NodeSocketFloat'
            subtype = 'FACTOR'
        elif socket_type == 'NodeSocketFloatPercentage':
            actual_type = 'NodeSocketFloat'
            subtype = 'PERCENTAGE'
        elif socket_type == 'NodeSocketFloatDistance':
            actual_type = 'NodeSocketFloat'
            subtype = 'DISTANCE'
        elif socket_type == 'NodeSocketFloatAngle':
            actual_type = 'NodeSocketFloat'
            subtype = 'ANGLE'
        elif socket_type == 'NodeSocketImage' and getattr(tree, 'bl_idname', '') == 'ShaderNodeTree':
            # ShaderNodeTree in Blender 4.x/5.x does not support NodeSocketImage;
            # Advanced Shading uses it strictly as visual section header labels.
            actual_type = 'NodeSocketFloat'
            hide_value = True

        sock = tree.interface.new_socket(
            name=name,
            in_out=in_out,
            socket_type=actual_type,
        )
        if subtype and hasattr(sock, 'subtype'):
            try:
                sock.subtype = subtype
            except (AttributeError, TypeError, ValueError):
                pass
    else:
        if in_out == 'INPUT':
            sock = tree.inputs.new(actual_type, name)
        else:
            sock = tree.outputs.new(actual_type, name)

    if default_value is not None and hasattr(sock, 'default_value'):
        try:
            sock.default_value = default_value
        except (AttributeError, TypeError, ValueError):
            pass

    if min_value is not None and hasattr(sock, 'min_value'):
        try:
            sock.min_value = min_value
        except (AttributeError, TypeError, ValueError):
            pass

    if max_value is not None and hasattr(sock, 'max_value'):
        try:
            sock.max_value = max_value
        except (AttributeError, TypeError, ValueError):
            pass

    if hide_value is not None and hasattr(sock, 'hide_value'):
        try:
            sock.hide_value = hide_value
        except (AttributeError, TypeError, ValueError):
            pass

    if attribute_domain is not None and hasattr(sock, 'attribute_domain'):
        try:
            sock.attribute_domain = attribute_domain
        except (AttributeError, TypeError, ValueError):
            pass

    return sock


def hide_socket(sockets, index):
    """Safely hide a node socket by index."""
    if 0 <= index < len(sockets):
        sockets[index].hide = True


def set_sss_falloff(node, falloff):
    """Set ShaderNodeSubsurfaceScattering.falloff safely across Blender 3.x / 4.x / 5.x."""
    if not hasattr(node, 'falloff'):
        return
    try:
        node.falloff = falloff
    except TypeError:
        if falloff == 'RANDOM_WALK_FIXED_RADIUS':
            for fallback in ('RANDOM_WALK_SKIN', 'RANDOM_WALK'):
                try:
                    node.falloff = fallback
                    return
                except TypeError:
                    pass
        elif falloff == 'BURLEY':
            for fallback in ('CHRISTENSEN_BURLEY', 'RANDOM_WALK'):
                try:
                    node.falloff = fallback
                    return
                except TypeError:
                    pass


def set_colorspace(bpy_img, colorspace_name):
    """Set image colorspace safely (e.g. 'Non-Color' or 'sRGB')."""
    if not bpy_img:
        return
    try:
        bpy_img.colorspace_settings.name = colorspace_name
    except (TypeError, ValueError, AttributeError):
        # Fallback if a custom OCIO config uses slightly different casing/aliases
        if colorspace_name == 'Non-Color':
            for alias in ('Non-Color', 'Raw', 'Linear', 'Generic Data'):
                try:
                    bpy_img.colorspace_settings.name = alias
                    return
                except (TypeError, ValueError, AttributeError):
                    pass


def set_alpha_mode(bpy_img, alpha_mode='STRAIGHT'):
    if not bpy_img:
        return
    try:
        bpy_img.alpha_mode = alpha_mode
    except (TypeError, ValueError, AttributeError):
        pass


def load_bundled_image(filename, colorspace='Non-Color', alpha_mode='STRAIGHT'):
    """Load a bundled shading helper texture from shading/imgs/."""
    image_path = os.path.join(IMGS_DIR, filename)
    if not os.path.exists(image_path):
        return None
    img = bpy.data.images.load(image_path, check_existing=True)
    try:
        img.source = 'FILE'
    except (AttributeError, TypeError):
        pass
    set_colorspace(img, colorspace)
    set_alpha_mode(img, alpha_mode)
    return img


def setup_image_node_defaults(tex_node):
    """Configure standard image node user settings safely across Blender versions."""
    if not tex_node:
        return
    try:
        tex_node.extension = 'REPEAT'
        tex_node.interpolation = 'Linear'
        tex_node.projection = 'FLAT'
        tex_node.projection_blend = 0.0
    except (AttributeError, TypeError):
        pass
    img_user = getattr(tex_node, 'image_user', None)
    if img_user is not None:
        for attr, val in (
            ('frame_current', 0),
            ('frame_duration', 100),
            ('frame_offset', 0),
            ('frame_start', 1),
            ('tile', 0),
            ('use_auto_refresh', False),
            ('use_cyclic', False),
        ):
            if hasattr(img_user, attr):
                try:
                    setattr(img_user, attr, val)
                except (AttributeError, TypeError):
                    pass


def ensure_material_nodes(bpy_material, clip_alpha=True):
    """Ensure material has a valid node_tree across Blender 2.8 - 5.3 without deprecated errors."""
    if not is_blender_5_plus() and hasattr(bpy_material, 'use_nodes'):
        bpy_material.use_nodes = True
    elif getattr(bpy_material, 'node_tree', None) is None and hasattr(bpy_material, 'use_nodes'):
        bpy_material.use_nodes = True

    if clip_alpha:
        if hasattr(bpy_material, 'blend_method'):
            try:
                bpy_material.blend_method = 'CLIP'
            except (AttributeError, TypeError):
                pass
        elif hasattr(bpy_material, 'surface_render_method'):
            try:
                bpy_material.surface_render_method = 'DITHERED'
            except (AttributeError, TypeError):
                pass


def cleanup_disabled_links(node_tree, _visited=None):
    """Recursively remove stale links targeting disabled hidden sockets."""
    if _visited is None:
        _visited = set()
    if not node_tree or node_tree in _visited:
        return
    _visited.add(node_tree)
    for link in list(node_tree.links):
        if not link.is_valid and (not link.to_socket.enabled or not link.from_socket.enabled):
            node_tree.links.remove(link)
    for node in node_tree.nodes:
        if node.type == 'GROUP' and node.node_tree:
            cleanup_disabled_links(node.node_tree, _visited)
