# blender modules
import bpy
import bpy_extras

# addon modules
from . import main
from ... import contexts
from .... import utils
from .... import text
from .... import log


class ImportLevelContext(contexts.ImportMeshContext):
    def __init__(self):
        super().__init__()
        self.skip_junk_collections = True
        self.merge_close_lights = True
        self.light_merge_distance = 1.5
        self.split_combined_meshes = True
        self.split_cluster_gap = 1.5
        self.split_pivot_mode = 'BOTTOM_CENTER'


if utils.version.broken_file_browser_filter():
    FILE_FILTER_IMPORT = '*'
else:
    FILE_FILTER_IMPORT = 'level'


class XRAY_OT_import_level(
        utils.ie.BaseOperator,
        bpy_extras.io_utils.ImportHelper
    ):

    bl_idname = 'xray_import.level'
    bl_label = 'Import level'
    bl_description = 'Imports X-Ray compiled level'
    bl_options = {'REGISTER', 'UNDO'}

    text = 'Game Level'
    ext = 'level'
    filename_ext = ''

    filter_glob = bpy.props.StringProperty(
        default=FILE_FILTER_IMPORT,
        options={'HIDDEN'}
    )
    directory = bpy.props.StringProperty(
        subtype='DIR_PATH',
        options={'HIDDEN'}
    )
    filepath = bpy.props.StringProperty(
        subtype='FILE_PATH',
        options={'SKIP_SAVE', 'HIDDEN'}
    )
    processed = bpy.props.BoolProperty(default=False, options={'HIDDEN'})
    skip_junk_collections = bpy.props.BoolProperty(
        name='Skip LOD, Glows, Portals, CForms',
        description='Do not import / remove technical LOD, Glows, Portals, and CForm collections (faster import & cleaner scene)',
        default=True,
    )
    merge_close_lights = bpy.props.BoolProperty(
        name='Merge Overlapping Lights',
        description='Combine duplicate level lights placed in the same spot into a single light for better viewport/render FPS',
        default=True,
    )
    light_merge_distance = bpy.props.FloatProperty(
        name='Light Merge Radius',
        description='Maximum distance between lights of the same type to merge them into one',
        default=1.5,
        min=0.05,
        max=20.0,
        subtype='DISTANCE',
    )
    split_combined_meshes = bpy.props.BoolProperty(
        name='Split Combined Objects & Fix Pivots',
        description='Separate combined level props scattered across the map into individual objects with centered pivots (required for accurate Camera Culling)',
        default=True,
    )
    split_cluster_gap = bpy.props.FloatProperty(
        name='Cluster Distance',
        description='Islands closer than this distance stay together as one object (keeps tables, trees & walls intact)',
        default=1.5,
        min=0.1,
        max=25.0,
        subtype='DISTANCE',
    )
    split_pivot_mode = bpy.props.EnumProperty(
        name='Pivot Point',
        default='BOTTOM_CENTER',
        items=(
            ('BOTTOM_CENTER', 'Bottom-Center', 'Place object origin at the bottom-center of its bounding box'),
            ('CENTER', 'Bounds Center', 'Place object origin at the exact 3D center of its bounding box'),
        ),
    )

    def draw(self, context):    # pragma: no cover
        utils.ie.open_imp_exp_folder(self, 'levels_folder')
        box = self.layout.box()
        box.label(text='LAS Level Optimization:', icon='MOD_REMESH')
        box.prop(self, 'skip_junk_collections')
        box.prop(self, 'merge_close_lights')
        if self.merge_close_lights:
            box.prop(self, 'light_merge_distance')
        box.separator()
        box.prop(self, 'split_combined_meshes')
        if self.split_combined_meshes:
            box.prop(self, 'split_cluster_gap')
            box.prop(self, 'split_pivot_mode')

    _timer = None
    _gen = None
    _imp_ctx = None

    def _set_ui_progress(self, context, active, frac=0.0, text_msg=''):
        wm = context.window_manager
        if active:
            try:
                wm.progress_update(int(max(0, min(100, round(frac * 100.0)))))
            except Exception:
                pass
            if context.workspace:
                try:
                    context.workspace.status_text_set(f'{text_msg}  [ESC to Cancel]')
                except Exception:
                    pass
        else:
            try:
                wm.progress_end()
            except Exception:
                pass
            if context.workspace:
                try:
                    context.workspace.status_text_set(None)
                except Exception:
                    pass

        settings = getattr(context.scene, 'las_settings', None)
        if settings is not None:
            settings.task_active = bool(active)
            settings.task_progress = max(0.0, min(100.0, float(frac) * 100.0))
            settings.task_status = text_msg if active else ''

        if context.screen:
            for area in context.screen.areas:
                if area.type in ('VIEW_3D', 'OUTLINER'):
                    area.tag_redraw()

    def _finish_modal(self, context, cancelled=False, error_msg=None):
        if self._timer is not None:
            try:
                context.window_manager.event_timer_remove(self._timer)
            except Exception:
                pass
            self._timer = None
        self._gen = None
        self._set_ui_progress(context, False)
        if error_msg:
            self.report({'ERROR'}, error_msg)
            return {'CANCELLED'}
        if cancelled:
            self.report({'WARNING'}, 'Level import cancelled by user')
            return {'CANCELLED'}
        if self._imp_ctx:
            for err in self._imp_ctx.errors:
                log.err(err)
            self.report({'INFO'}, f'Imported level: {self._imp_ctx.level_name}')
        return {'FINISHED'}

    def modal(self, context, event):
        if event.type == 'ESC':
            return self._finish_modal(context, cancelled=True)

        if event.type == 'TIMER':
            if self._gen is None:
                return self._finish_modal(context)
            try:
                frac, msg = next(self._gen)
                self._set_ui_progress(context, True, frac, msg)
            except StopIteration:
                return self._finish_modal(context)
            except log.AppError as err:
                if self._imp_ctx:
                    self._imp_ctx.errors.append(err)
                return self._finish_modal(context, error_msg=str(err))
            except Exception as err:
                return self._finish_modal(context, error_msg=f'Level import failed: {err}')
            return {'RUNNING_MODAL'}

        return {'PASS_THROUGH'}

    def execute(self, context):
        utils.stats.update('Import level')

        # check selected files
        filename = self.filepath[len(self.directory) : ]
        if not filename:
            self.report({'ERROR'}, text.error.no_sel_files)
            return {'CANCELLED'}

        # create context
        import_context = ImportLevelContext()
        import_context.operator = self
        import_context.filepath = self.filepath
        import_context.skip_junk_collections = self.skip_junk_collections
        import_context.merge_close_lights = self.merge_close_lights
        import_context.light_merge_distance = self.light_merge_distance
        import_context.split_combined_meshes = self.split_combined_meshes
        import_context.split_cluster_gap = self.split_cluster_gap
        import_context.split_pivot_mode = self.split_pivot_mode

        # Interactive UI mode: progressive modal import with live progress bar (never freezes Blender!)
        if not bpy.app.background and context.window_manager and context.window:
            self._imp_ctx = import_context
            self._gen = main.import_file_steps(import_context)
            wm = context.window_manager
            wm.progress_begin(0, 100)
            self._set_ui_progress(context, True, 0.0, 'Starting level import...')
            self._timer = wm.event_timer_add(0.01, window=context.window)
            wm.modal_handler_add(self)
            return {'RUNNING_MODAL'}

        # Headless / script mode: run synchronously
        try:
            main.import_file(import_context)
        except log.AppError as err:
            import_context.errors.append(err)

        for err in import_context.errors:
            log.err(err)

        return {'FINISHED'}

    @utils.ie.run_imp_exp_operator
    def invoke(self, context, event):    # pragma: no cover
        return super().invoke(context, event)


def register():
    utils.version.register_classes(XRAY_OT_import_level)


def unregister():
    bpy.utils.unregister_class(XRAY_OT_import_level)
