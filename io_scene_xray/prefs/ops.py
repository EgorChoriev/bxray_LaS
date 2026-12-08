# standart modules
import os

# blender modules
import bpy
import bpy_extras

# addon modules
from . import props
from .. import utils


class XRAY_UL_gamedata_list(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        is_main = (index == getattr(active_data, active_propname, -1))
        if self.layout_type in {'DEFAULT', 'COMPACT'}:
            row = layout.row(align=True)
            row.prop(item, 'enabled', text='')
            star_icon = 'SOLO_ON' if is_main else 'FILE_FOLDER'
            row.label(text=item.name or 'Gamedata', icon=star_icon)
            sub = row.row()
            sub.alignment = 'RIGHT'
            short_p = item.path if len(item.path) <= 44 else ('...' + item.path[-41:])
            sub.label(text=short_p or '(no folder)')
        elif self.layout_type == 'GRID':
            layout.label(text=item.name or 'Gamedata')


class XRAY_OT_add_gamedata_entry(utils.ie.BaseOperator, bpy_extras.io_utils.ImportHelper):
    bl_idname = 'io_scene_xray.add_gamedata_entry'
    bl_label = 'Add Gamedata Folder'
    bl_description = 'Pick a S.T.A.L.K.E.R. gamedata folder to add to the Multi-Gamedata list'

    directory = bpy.props.StringProperty(subtype='DIR_PATH', options={'HIDDEN'})
    filepath = bpy.props.StringProperty(subtype='FILE_PATH', options={'HIDDEN'})
    use_browser = bpy.props.BoolProperty(default=True, options={'HIDDEN'})
    make_main = bpy.props.BoolProperty(default=True, options={'HIDDEN'})

    def invoke(self, context, event):
        if self.use_browser:
            context.window_manager.fileselect_add(self)
            return {'RUNNING_MODAL'}
        return self.execute(context)

    def execute(self, context):
        pref = utils.version.get_preferences()
        folder = self.directory or (os.path.dirname(self.filepath) if self.filepath else '')

        # If list was empty and user already had legacy gamedata_folder configured, preserve it first!
        if len(pref.gamedata_entries) == 0 and pref.gamedata_folder:
            old_path = os.path.abspath(bpy.path.abspath(pref.gamedata_folder))
            if os.path.isdir(old_path):
                old_e = pref.gamedata_entries.add()
                old_e.name = os.path.basename(old_path.rstrip(os.sep)) or 'Gamedata'
                old_e.path = old_path + os.sep

        entry = pref.gamedata_entries.add()
        if folder:
            norm = os.path.abspath(bpy.path.abspath(folder)).rstrip(os.sep)
            entry.name = os.path.basename(norm) or 'Gamedata'
            entry.path = norm + os.sep
        else:
            entry.name = f'Gamedata {len(pref.gamedata_entries)}'

        if self.make_main or len(pref.gamedata_entries) == 1:
            pref.gamedata_entries_index = len(pref.gamedata_entries) - 1
            props.apply_active_gamedata(pref)
        else:
            props.invalidate_las_caches()

        self.report({'INFO'}, f'Added gamedata: {entry.name}')
        return {'FINISHED'}


class XRAY_OT_remove_gamedata_entry(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.remove_gamedata_entry'
    bl_label = 'Remove Gamedata'
    bl_description = 'Remove selected gamedata folder from the Multi-Gamedata list'

    def execute(self, context):
        pref = utils.version.get_preferences()
        idx = pref.gamedata_entries_index
        if 0 <= idx < len(pref.gamedata_entries):
            pref.gamedata_entries.remove(idx)
            new_idx = min(idx, len(pref.gamedata_entries) - 1)
            pref.gamedata_entries_index = max(0, new_idx)
            if len(pref.gamedata_entries) > 0:
                props.apply_active_gamedata(pref)
            else:
                props.invalidate_las_caches()
        return {'FINISHED'}


class XRAY_OT_move_gamedata_entry(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.move_gamedata_entry'
    bl_label = 'Move Gamedata'
    bl_description = 'Move selected gamedata up or down in priority order'

    direction = bpy.props.IntProperty(default=-1)

    def execute(self, context):
        pref = utils.version.get_preferences()
        idx = pref.gamedata_entries_index
        n = len(pref.gamedata_entries)
        new_idx = idx + self.direction
        if 0 <= idx < n and 0 <= new_idx < n:
            pref.gamedata_entries.move(idx, new_idx)
            pref.gamedata_entries_index = new_idx
            props.apply_active_gamedata(pref)
        return {'FINISHED'}


class XRAY_OT_open_addon_prefs(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.open_addon_prefs'
    bl_label = 'Addon Preferences'
    bl_description = 'Open XRay Engine Tools addon preferences (Paths / Gamedata list)'

    def execute(self, context):
        bpy.ops.preferences.addon_show(module='io_scene_xray')
        return {'FINISHED'}


class XRAY_OT_reset_prefs_settings(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.reset_preferences_settings'
    bl_label = 'Reset All Settings'

    def execute(self, context):
        prefs = utils.version.get_preferences()

        # reset main settings
        for prop_name in props.prefs_props.keys():
            prefs.property_unset(prop_name)

        # reset custom properties settings
        for prop_name in props.custom_props.keys():
            prefs.custom_props.property_unset(prop_name)

        return {'FINISHED'}

    def invoke(self, context, event):    # pragma: no cover
        return context.window_manager.invoke_confirm(self, event)


class XRAY_OT_explicit_path(utils.ie.BaseOperator):
    bl_idname = 'io_scene_xray.explicit_path'
    bl_label = 'Make Explicit'
    bl_description = 'Make this path explicit' \
                        ' using the automatically calculated value'

    path = bpy.props.StringProperty()

    def execute(self, context):
        pref = utils.version.get_preferences()

        if pref.paths_mode == 'BASE':
            settings = pref
        else:
            settings = pref.paths_presets[pref.paths_presets_index]

        auto_prop = props.build_auto_id(self.path)

        value = getattr(settings, auto_prop)
        setattr(settings, self.path, value)
        setattr(settings, auto_prop, '')

        return {'FINISHED'}


classes = (
    XRAY_UL_gamedata_list,
    XRAY_OT_add_gamedata_entry,
    XRAY_OT_remove_gamedata_entry,
    XRAY_OT_move_gamedata_entry,
    XRAY_OT_open_addon_prefs,
    XRAY_OT_explicit_path,
    XRAY_OT_reset_prefs_settings
)


def register():
    utils.version.register_classes(classes)


def unregister():
    for clas in reversed(classes):
        bpy.utils.unregister_class(clas)
