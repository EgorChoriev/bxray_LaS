# blender modules
import bpy

# addon modules
from . import advanced
from . import basic
from . import builder
from . import compat
from .. import formats
from .. import ops
from .. import utils


class XRAY_OT_add_stalker_basic_shading(bpy.types.Operator):
    bl_idname = 'io_scene_xray.add_stalker_basic_shading'
    bl_label = 'Basic Shading'
    bl_description = 'Add S.T.A.L.K.E.R. Basic Shading node group (Blender 4/5 compatible)'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.object
        return bool(obj and obj.active_material and obj.active_material.node_tree)

    def execute(self, context):
        group_tree = basic.get_basic_shading_group()
        node_tree = context.object.active_material.node_tree
        new_node = node_tree.nodes.new('ShaderNodeGroup')
        new_node.node_tree = group_tree
        new_node.width = 350.0
        if getattr(context, 'space_data', None) and hasattr(context.space_data, 'cursor_location'):
            new_node.location = context.space_data.cursor_location
        return {'FINISHED'}


class XRAY_OT_add_stalker_advanced_shading(bpy.types.Operator):
    bl_idname = 'io_scene_xray.add_stalker_advanced_shading'
    bl_label = 'Advanced Shading'
    bl_description = 'Add S.T.A.L.K.E.R. Advanced Shading node group (Blender 4/5 compatible)'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.object
        return bool(obj and obj.active_material and obj.active_material.node_tree)

    def execute(self, context):
        group_tree = advanced.get_advanced_shading_group()
        node_tree = context.object.active_material.node_tree
        new_node = node_tree.nodes.new('ShaderNodeGroup')
        new_node.node_tree = group_tree
        new_node.width = 350.0
        if getattr(context, 'space_data', None) and hasattr(context.space_data, 'cursor_location'):
            x, y = context.space_data.cursor_location
            new_node.location = (x, y)
        else:
            x, y = (0.0, 0.0)

        # Attach bundled ripples texture (Non-Color)
        ripples_img = compat.load_bundled_image('ripples.tga', colorspace='Non-Color', alpha_mode='STRAIGHT')
        if ripples_img:
            ripples_node = node_tree.nodes.new('ShaderNodeTexImage')
            ripples_node.name = 'Rain Ripples'
            ripples_node.image = ripples_img
            compat.setup_image_node_defaults(ripples_node)
            ripples_node.location = (x - 300.0, y - 1500.0)
            ripples_node.width = 240.0
            if len(new_node.inputs) > 54:
                node_tree.links.new(ripples_node.outputs['Color'], new_node.inputs[54])

        return {'FINISHED'}


class XRAY_MT_stalker_shading_menu(bpy.types.Menu):
    bl_idname = 'XRAY_MT_stalker_shading_menu'
    bl_label = 'S.T.A.L.K.E.R. Shading'

    def draw(self, context):
        layout = self.layout
        layout.operator(XRAY_OT_add_stalker_basic_shading.bl_idname)
        layout.operator(XRAY_OT_add_stalker_advanced_shading.bl_idname)


def _draw_shader_add_menu(self, context):
    if getattr(context, 'area', None) and context.area.ui_type == 'ShaderNodeTree':
        self.layout.menu(XRAY_MT_stalker_shading_menu.bl_idname)


class XRAY_OT_apply_stalker_shading(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.apply_stalker_shading'
    bl_label = 'Apply S.T.A.L.K.E.R. Shading'
    bl_description = (
        'Convert materials to S.T.A.L.K.E.R. Shading node group and '
        'automatically load bump, bump#, and detail textures from .thm / textures.ltx'
    )
    bl_options = {'REGISTER', 'UNDO'}

    mode = bpy.props.EnumProperty(
        name='Mode',
        default='SELECTED_OBJECTS',
        items=(
            ('ACTIVE_MATERIAL', 'Active Material', ''),
            ('ACTIVE_OBJECT', 'Active Object', ''),
            ('SELECTED_OBJECTS', 'Selected Objects', ''),
            ('ALL_OBJECTS', 'All Objects', ''),
            ('ALL_MATERIALS', 'All Materials', ''),
        ),
    )
    shader_type = bpy.props.EnumProperty(
        name='Shader Group',
        default='STALKER_BASIC',
        items=(
            ('STALKER_BASIC', 'Basic Shading', 'Standard S.T.A.L.K.E.R. Basic Shading node group'),
            ('STALKER_ADVANCED', 'Advanced Shading', 'Full S.T.A.L.K.E.R. Advanced Shading node group'),
        ),
    )

    def draw(self, context):
        col = self.layout.column(align=True)
        col.label(text='Mode:')
        col.prop(self, 'mode', expand=True)
        col.separator()
        col.label(text='Shader Group:')
        col.prop(self, 'shader_type', expand=True)

    def invoke(self, context, event):
        pref_mode = builder.get_preferred_shader_mode()
        if pref_mode in ('STALKER_BASIC', 'STALKER_ADVANCED'):
            self.shader_type = pref_mode
        wm = context.window_manager
        return wm.invoke_props_dialog(self)

    def execute(self, context):
        mats = ops.material.get_materials(context, self.mode)
        ctx = formats.contexts.ImportMeshContext()
        ctx.operator = self

        changed = 0
        for mat in mats:
            if not mat:
                continue
            diff_img = None
            rel_tex = None

            if getattr(mat, 'node_tree', None):
                diff_node = builder.find_diffuse_texture_node(mat.node_tree)
                if diff_node and diff_node.image:
                    diff_img = diff_node.image
                    rel_tex = diff_node.name
                else:
                    diff_img = ops.level_shaders._get_diffuse_img(mat)
                    if diff_img:
                        rel_tex = mat.name

            if not diff_img:
                continue

            uv_name = mat.xray.uv_texture if getattr(mat, 'xray', None) else None
            is_terrain = bool(
                getattr(mat, 'xray', None)
                and mat.xray.lmap_0
                and not mat.xray.lmap_1
            )
            builder.setup_stalker_material(
                mat,
                rel_tex,
                ctx,
                diff_img=diff_img,
                uv_map_name=uv_name or None,
                connect_alpha=not is_terrain,
                mode=self.shader_type,
            )
            changed += 1

        self.report({'INFO'}, 'Updated materials: {}'.format(changed))
        return {'FINISHED'}


classes = (
    XRAY_OT_add_stalker_basic_shading,
    XRAY_OT_add_stalker_advanced_shading,
    XRAY_MT_stalker_shading_menu,
    XRAY_OT_apply_stalker_shading,
)


def register():
    utils.version.register_classes(classes)
    if hasattr(bpy.types, 'NODE_MT_add'):
        bpy.types.NODE_MT_add.append(_draw_shader_add_menu)


def unregister():
    if hasattr(bpy.types, 'NODE_MT_add'):
        try:
            bpy.types.NODE_MT_add.remove(_draw_shader_add_menu)
        except ValueError:
            pass
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
