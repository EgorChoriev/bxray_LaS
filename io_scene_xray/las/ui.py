# standart modules
import os
import textwrap

# blender modules
import bpy

# addon modules
from . import anim
from . import assets
from . import fog
from . import fx
from . import grass
from . import ik_rig
from . import hud_hands
from . import ops
from . import skybox_dds
from . import sticker
from . import weather
from . import world as las_world
from .. import utils


LAS_TAB_CATEGORY = 'LAS'


def _format_hour_hhmm(hour_val):
    total_min = int(round((float(hour_val) % 24.0) * 60.0)) % (24 * 60)
    return f'{total_min // 60:02d}:{total_min % 60:02d}'


def _draw_progress_banner(layout, settings):
    if settings.task_active:
        pbox = layout.box()
        pbox.alert = True
        pbox.label(text=settings.task_status or 'Working...', icon='TIME')
        pbox.prop(settings, 'task_progress', text='Progress', slider=True)
        pbox.label(text='Press ESC to cancel')


class LAS_UL_animations(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        if self.layout_type in {'DEFAULT', 'COMPACT'}:
            row = layout.row(align=True)
            row.label(text=item.name, icon='ACTION')
            sub = row.row()
            sub.alignment = 'RIGHT'
            sub.label(text=f'{item.frames}f')
        elif self.layout_type == 'GRID':
            layout.alignment = 'CENTER'
            layout.label(text=item.name)


# ==============================================================================
# 0. Gamedata Selector (Always at Top)
# ==============================================================================

class LAS_PT_gamedata(bpy.types.Panel):
    bl_label = 'Gamedata Selector'
    bl_idname = 'LAS_PT_gamedata'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings

        _draw_progress_banner(layout, settings)

        row = layout.row(align=True)
        row.prop(settings, 'main_gamedata_enum', text='')
        add_op = row.operator('io_scene_xray.add_gamedata_entry', text='', icon='ADD')
        add_op.use_browser = True
        row.operator('io_scene_xray.open_addon_prefs', text='', icon='PREFERENCES')

        # Show scope switcher only when user has configured > 1 gamedata
        try:
            pref = utils.version.get_preferences()
            gd_count = len(pref.gamedata_entries) if pref else 0
        except Exception:
            gd_count = 0

        if gd_count > 1:
            srow = layout.row(align=True)
            srow.prop(settings, 'gamedata_browse_scope', expand=True)


# ==============================================================================
# 1. Gamedata Models & Attach (with Actor Faction Icons!)
# ==============================================================================

class LAS_PT_assets(bpy.types.Panel):
    bl_label = 'Gamedata Models & Attach'
    bl_idname = 'LAS_PT_assets'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings
        scope_all = (settings.gamedata_browse_scope == 'ALL')

        mbox = layout.box()
        mhead = mbox.row(align=True)
        entries = assets.scan_gamedata_models(force_refresh=False, include_all_gamedatas=scope_all)
        mhead.label(text=f'Models Browser ({len(entries)})', icon='OUTLINER_OB_MESH')
        mhead.prop(settings, 'asset_pretty_names', text='', icon='FONT_DATA', toggle=True)
        mhead.operator(ops.LAS_OT_refresh_models.bl_idname, text='', icon='FILE_REFRESH')

        mcol = mbox.column(align=True)
        mcol.prop(settings, 'asset_category', text='')
        # Faction filter with custom chevron icons when browsing Actors / Stalkers
        if settings.asset_category == 'ACTORS':
            mcol.prop(settings, 'asset_faction', text='')
        mcol.prop(settings, 'asset_filter', text='', icon='VIEWZOOM')
        mcol.prop(settings, 'asset_model_enum', text='')

        irow = mbox.row()
        irow.scale_y = 1.15
        irow.operator(ops.LAS_OT_import_gamedata_model.bl_idname, icon='IMPORT')

        # Weapon / Prop Bone Attachment
        abox = layout.box()
        abox.label(text='Attach Weapon / Prop to Bone', icon='CON_CHILDOF')
        acol = abox.column(align=True)
        acol.prop(settings, 'attach_target_armature')
        acol.prop(settings, 'attach_bone_preset', text='Slot')
        target_arm = settings.attach_target_armature
        if target_arm and target_arm.type == 'ARMATURE':
            acol.prop_search(settings, 'attach_bone_name', target_arm.data, 'bones', text='Bone')
        else:
            acol.prop(settings, 'attach_bone_name', text='Bone')
        acol.prop(settings, 'attach_snap_to_bone')
        abox.operator(ops.LAS_OT_attach_to_bone.bl_idname, icon='LINKED')


# ==============================================================================
# 2. Weather, Skybox & World
# ==============================================================================

class LAS_PT_skybox(bpy.types.Panel):
    bl_label = 'Weather, Skybox & World'
    bl_idname = 'LAS_PT_skybox'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        settings = scene.las_settings
        scope_all = (settings.gamedata_browse_scope == 'ALL')

        # --- 1. Gamedata Weather & Hour Selector + Live Relative Blend (-1..+1) ---
        wbox = layout.box()
        whead = wbox.row(align=True)
        wfiles = weather.scan_weather_files(force_refresh=False, include_all_gamedatas=scope_all)
        whead.label(text=f'Gamedata Weather ({len(wfiles)})', icon='LIGHT_SUN')
        whead.operator(ops.LAS_OT_refresh_skyboxes.bl_idname, text='', icon='FILE_REFRESH')

        if wfiles:
            wbox.prop(settings, 'weather_file_enum', text='')

            # Classic Hour Selector (< [HH:MM:SS] >) — live-applies immediately
            trow = wbox.row(align=True)
            prev_t = trow.operator(ops.LAS_OT_cycle_weather_time.bl_idname, text='', icon='TRIA_LEFT')
            prev_t.direction = -1
            trow.prop(settings, 'weather_time_enum', text='')
            next_t = trow.operator(ops.LAS_OT_cycle_weather_time.bl_idname, text='', icon='TRIA_RIGHT')
            next_t.direction = 1

            # Live relative blend (-1.0 .. +1.0 hours around selected hour)
            base_h = weather.parse_section_hour(settings.weather_time_enum or '')
            if base_h is not None:
                eff_h = (base_h + settings.weather_hour_offset) % 24.0
                hhmm = _format_hour_hhmm(eff_h)
                bcol = wbox.column(align=True)
                bcol.prop(settings, 'weather_hour_offset', text=f'Blend ({hhmm})', slider=True)

            flags = wbox.row(align=True)
            flags.prop(settings, 'weather_apply_sky', toggle=True)
            flags.prop(settings, 'weather_apply_fog', toggle=True)
            flags.prop(settings, 'weather_apply_sun', toggle=True)
        else:
            wbox.label(text='No configs/environment/weathers/*.ltx found', icon='INFO')

        # --- 2. Active World / Skybox Controls ---
        world_nodes = las_world.find_las_world_nodes(scene.world)
        if world_nodes:
            ctrl = layout.box()
            cur_img = world_nodes['sky_tex'].image if world_nodes['sky_tex'] else None
            next_img = world_nodes['sky_tex_next'].image if world_nodes.get('sky_tex_next') else None
            blend_node = world_nodes.get('sky_blend')
            img_label = cur_img.name if cur_img else 'None'
            ctrl.label(text=f'Active: {img_label}', icon='WORLD_DATA')

            col = ctrl.column(align=True)
            if blend_node is not None and next_img is not None and next_img != cur_img:
                col.prop(blend_node.inputs[0], 'default_value', text='Sky Blend', slider=True)
            col.prop(settings, 'sky_rotation_z', text='Rotation Z')
            col.prop(settings, 'sky_horizon_z', text='Horizon Z')

            col.separator()
            if world_nodes['sky_bg']:
                col.prop(world_nodes['sky_bg'].inputs['Strength'], 'default_value', text='Sky Strength')
            if world_nodes['ibl_bg_main']:
                col.prop(world_nodes['ibl_bg_main'].inputs['Strength'], 'default_value', text='Light Strength')
            if world_nodes['ibl_bg_tint']:
                col.prop(world_nodes['ibl_bg_tint'].inputs['Strength'], 'default_value', text='Tint Light Strength')
            if world_nodes['ibl_mix']:
                col.prop(world_nodes['ibl_mix'].inputs[0], 'default_value', text='Light / Tint Mix')

            sun_obj = bpy.data.objects.get(weather.SUN_OBJ_NAME)
            if sun_obj and sun_obj.type == 'LIGHT' and sun_obj.data:
                col.separator()
                srow = col.row(align=True)
                srow.prop(
                    settings,
                    'show_sun_settings',
                    text='',
                    icon='TRIA_DOWN' if settings.show_sun_settings else 'TRIA_RIGHT',
                    emboss=False,
                )
                srow.prop(sun_obj.data, 'energy', text='LAS Sun')
                srow.prop(sun_obj.data, 'color', text='')
                if settings.show_sun_settings:
                    scol = ctrl.column(align=True)
                    scol.prop(sun_obj.data, 'angle', text='Sun Angle')
                    if hasattr(sun_obj.data, 'use_shadow'):
                        scol.prop(sun_obj.data, 'use_shadow', text='Cast Shadows')
                    scol.prop(sun_obj, 'rotation_euler', text='Direction')

            grade_row = ctrl.row()
            grade_row.prop(
                settings,
                'show_world_grading',
                icon='TRIA_DOWN' if settings.show_world_grading else 'TRIA_RIGHT',
                emboss=False,
            )
            if settings.show_world_grading:
                gcol = ctrl.column(align=True)
                if world_nodes['ibl_tint']:
                    gcol.prop(world_nodes['ibl_tint'].inputs[7], 'default_value', text='Tint Color')
                    gcol.prop(world_nodes['ibl_tint'].inputs[0], 'default_value', text='Tint Factor')
                if world_nodes['ibl_bc']:
                    gcol.separator()
                    gcol.prop(world_nodes['ibl_bc'].inputs[1], 'default_value', text='Brightness')
                    gcol.prop(world_nodes['ibl_bc'].inputs[2], 'default_value', text='Contrast')
                if world_nodes['ibl_gamma']:
                    gcol.prop(world_nodes['ibl_gamma'].inputs[1], 'default_value', text='Gamma')
                if world_nodes['ibl_hsv']:
                    gcol.separator()
                    gcol.prop(world_nodes['ibl_hsv'].inputs[3], 'default_value', text='HSV Factor')
                    gcol.prop(world_nodes['ibl_hsv'].inputs[0], 'default_value', text='Hue')
                    gcol.prop(world_nodes['ibl_hsv'].inputs[1], 'default_value', text='Saturation')
                    gcol.prop(world_nodes['ibl_hsv'].inputs[2], 'default_value', text='Value')

        # --- 3. Manual Gamedata Skyboxes (Collapsed by Default at Bottom) ---
        box = layout.box()
        entries = skybox_dds.scan_gamedata_skyboxes(force_refresh=False, include_all_gamedatas=scope_all)
        header = box.row(align=True)
        header.prop(
            settings,
            'show_manual_skyboxes',
            text=f'Gamedata Skyboxes ({len(entries)})',
            icon='TRIA_DOWN' if settings.show_manual_skyboxes else 'TRIA_RIGHT',
            emboss=False,
        )
        if settings.show_manual_skyboxes:
            header.operator(ops.LAS_OT_setup_preset_skybox.bl_idname, text='Preset', icon='WORLD')
            sky_folders = skybox_dds.get_sky_folders(include_secondary=scope_all)
            if not sky_folders:
                col = box.column(align=True)
                col.alert = True
                col.label(text='Textures/sky folder not found!', icon='ERROR')
            else:
                box.prop(settings, 'skybox_filter', text='', icon='VIEWZOOM')

                row = box.row(align=True)
                prev_op = row.operator(ops.LAS_OT_cycle_skybox.bl_idname, text='', icon='TRIA_LEFT')
                prev_op.direction = -1
                row.prop(settings, 'skybox_enum', text='')
                next_op = row.operator(ops.LAS_OT_cycle_skybox.bl_idname, text='', icon='TRIA_RIGHT')
                next_op.direction = 1

                col = box.column(align=True)
                col.prop(settings, 'skybox_use_for_lighting')
                col.prop(settings, 'skybox_auto_apply')
                col.prop(settings, 'skybox_projection', text='Mode')

                row = box.row(align=True)
                row.scale_y = 1.15
                row.operator(ops.LAS_OT_apply_gamedata_skybox.bl_idname, icon='IMPORT')
                row.operator(ops.LAS_OT_import_custom_skybox.bl_idname, text='.dds', icon='FILE_FOLDER')


# ==============================================================================
# 3. Fog & PostFX
# ==============================================================================

class LAS_PT_fog(bpy.types.Panel):
    bl_label = 'Fog & PostFX'
    bl_idname = 'LAS_PT_fog'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        view_layer = context.view_layer
        settings = scene.las_settings

        row = layout.row(align=True)
        row.scale_y = 1.2
        row.operator(ops.LAS_OT_setup_fog.bl_idname, icon='FORCE_WIND')

        space = context.space_data
        if space and hasattr(space, 'shading') and hasattr(space.shading, 'use_compositor'):
            vrow = layout.row(align=True)
            vrow.label(text='Viewport:')
            vrow.prop(space.shading, 'use_compositor', expand=True)

        comp_tree, postfx, glare = fog.find_las_fog_nodes(scene)
        if postfx is None:
            layout.label(text='Fog compositor not set up yet.', icon='INFO')
            layout.separator()
            layout.operator(ops.LAS_OT_setup_stalker_camera.bl_idname, icon='CAMERA_DATA')
            return

        mbox = layout.box()
        mrow = mbox.row(align=True)
        if view_layer and not view_layer.use_pass_mist:
            mrow.alert = True
        if view_layer:
            mrow.prop(view_layer, 'use_pass_mist', text='Mist Pass (Required)')

        if scene.world and hasattr(scene.world, 'mist_settings'):
            ms = scene.world.mist_settings
            mcol = mbox.column(align=True)
            mcol.prop(ms, 'start', text='Mist Start')
            mcol.prop(ms, 'depth', text='Mist Depth')
            mcol.prop(ms, 'falloff', text='Falloff')

        fbox = layout.box()
        frow = fbox.row(align=True)
        frow.label(text='Stalker Fog', icon='MOD_FLUID')
        frow.prop(postfx, 'mute', text='Mute', toggle=True)

        fcol = fbox.column(align=True)
        if len(postfx.inputs) > 2:
            fcol.prop(postfx.inputs[2], 'default_value', text='Near Fog')
        if len(postfx.inputs) > 3:
            fcol.prop(postfx.inputs[3], 'default_value', text='Far Fog')

        if glare is not None:
            gbox = layout.box()
            grow = gbox.row(align=True)
            grow.prop(
                settings,
                'show_fog_glare',
                text='Glare / Bloom',
                icon='TRIA_DOWN' if settings.show_fog_glare else 'TRIA_RIGHT',
                emboss=False,
            )
            grow.prop(glare, 'mute', text='Mute', toggle=True)

            if settings.show_fog_glare:
                gcol = gbox.column(align=True)
                if 'Type' in glare.inputs:
                    gcol.prop(glare.inputs['Type'], 'default_value', text='Type')
                elif hasattr(glare, 'glare_type'):
                    gcol.prop(glare, 'glare_type', text='Type')

                for sock_name, label in (
                    ('Strength', 'Strength'),
                    ('Threshold', 'Threshold'),
                    ('Highlights Threshold', 'Threshold'),
                    ('Size', 'Size'),
                    ('Saturation', 'Saturation'),
                    ('Tint', 'Tint'),
                ):
                    sock = glare.inputs.get(sock_name)
                    if sock is not None and not sock.is_linked:
                        gcol.prop(sock, 'default_value', text=label)

        layout.separator()
        layout.operator(ops.LAS_OT_setup_stalker_camera.bl_idname, icon='CAMERA_DATA')


# ==============================================================================
# 3b. Ambient Zone Particles (Only Particles Kept from Scene FX)
# ==============================================================================

class LAS_PT_particles(bpy.types.Panel):
    bl_label = 'Ambient Particles'
    bl_idname = 'LAS_PT_particles'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings

        pbox = layout.box()
        pcol = pbox.column(align=True)
        pcol.prop(settings, 'particle_preset', text='')
        pcol.prop(settings, 'particle_pfx_enum', text='PFX')
        pcol.prop(settings, 'particles_follow_camera')
        prow = pbox.row(align=True)
        prow.scale_y = 1.15
        prow.operator(ops.LAS_OT_spawn_particles.bl_idname, text='Spawn / Update', icon='MOD_PARTICLES')
        prow.operator(ops.LAS_OT_sync_particles_to_fog.bl_idname, text='Sync Fog', icon='COLOR')

        p_obj = bpy.data.objects.get(fx.PARTICLES_OBJ_NAME)
        if p_obj is not None:
            pmod = p_obj.modifiers.get('LAS Ambient Particles')
            if pmod and pmod.node_group:
                vis_row = pbox.row(align=True)
                pfx_name = p_obj.get('las_particle_pfx', '')
                active_lbl = f'{p_obj.get("las_particle_preset", "CUSTOM")}' + (f' ({pfx_name})' if pfx_name else '')
                vis_row.label(text=active_lbl)
                vis_row.prop(pmod, 'show_viewport', text='')
                vis_row.prop(pmod, 'show_render', text='')

                pmat = fx.get_active_particle_material()
                if pmat and pmat.use_nodes and pmat.node_tree:
                    nt = pmat.node_tree
                    tint_n = nt.nodes.get(fx.NODE_PFX_TINT)
                    op_n = nt.nodes.get(fx.NODE_PFX_OPACITY)
                    em_n = nt.nodes.get(fx.NODE_PFX_EMISSION)
                    if tint_n or op_n or em_n:
                        scol = pbox.column(align=True)
                        if tint_n:
                            scol.prop(tint_n.outputs[0], 'default_value', text='Tint Color')
                        if op_n:
                            scol.prop(op_n.outputs[0], 'default_value', text='Opacity')
                        if em_n:
                            scol.prop(em_n.outputs[0], 'default_value', text='Self-Light')

                mcol = pbox.column(align=True)
                for item in pmod.node_group.interface.items_tree:
                    if item.item_type != 'SOCKET' or item.in_out != 'INPUT':
                        continue
                    if item.socket_type in ('NodeSocketGeometry', 'NodeSocketMaterial'):
                        continue
                    fx.draw_gn_input(mcol, pmod, item.identifier, item.name)


# ==============================================================================
# 3c. Grass System (Optimized GN + Vertex Mask + level.details + Single .dm Tuft)
# ==============================================================================

class LAS_PT_grass(bpy.types.Panel):
    bl_label = 'Grass'
    bl_idname = 'LAS_PT_grass'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings
        obj = context.active_object

        # Mode switch: Vertex Mask vs X-Ray level.details
        mrow = layout.row(align=True)
        mrow.prop(settings, 'grass_mode', expand=True)

        if settings.grass_mode == 'VERTEX_MASK':
            mbox = layout.box()
            mbox.label(text='Vertex Group Mask Scatter', icon='BRUSH_DATA')
            mbox.prop(settings, 'grass_collection', text='Tufts')
            arow = mbox.row()
            arow.scale_y = 1.2
            arow.operator(ops.LAS_OT_setup_grass_mask.bl_idname, icon='OUTLINER_OB_CURVES')

            # Vertex Group Mask creation & painting tools
            prow = mbox.row(align=True)
            is_painting = bool(obj and obj.type == 'MESH' and obj.mode == 'WEIGHT_PAINT')
            prow.operator(
                ops.LAS_OT_paint_grass_mask.bl_idname,
                text='Exit Paint' if is_painting else 'Paint Mask',
                icon='WPAINT_HLT',
                depress=is_painting,
            )
            f1 = prow.operator(ops.LAS_OT_fill_grass_mask.bl_idname, text='100%')
            f1.weight = 1.0
            f0 = prow.operator(ops.LAS_OT_fill_grass_mask.bl_idname, text='0%')
            f0.weight = 0.0
            mbox.operator(ops.LAS_OT_auto_mask_grass_terrain.bl_idname, icon='MOD_MASK')
        else:
            dbox = layout.box()
            dhead = dbox.row(align=True)
            dhead.label(text='X-Ray level.details Scatter', icon='WORLD')
            dhead.operator(ops.LAS_OT_refresh_grass_lists.bl_idname, text='', icon='FILE_REFRESH')
            dbox.prop(settings, 'grass_details_enum', text='')
            dbox.prop(settings, 'grass_collection', text='Custom Tufts')
            dbox.prop(settings, 'grass_details_density', slider=True)
            lrow = dbox.row()
            lrow.scale_y = 1.2
            lrow.operator(ops.LAS_OT_load_level_details_grass.bl_idname, icon='IMPORT')
            dbox.label(text='Auto-detects terrain for Z-snap & color tint', icon='INFO')

        # Active Grass GN Modifier controls (active object first, fallback to any grass object in scene!)
        grass_obj = obj if (obj and obj.type == 'MESH' and obj.modifiers.get(grass.GRASS_MOD_NAME)) else None
        if grass_obj is None:
            grass_obj = next(
                (o for o in context.scene.objects if o.type == 'MESH' and o.modifiers.get(grass.GRASS_MOD_NAME)),
                None,
            )
        gmod = grass_obj.modifiers.get(grass.GRASS_MOD_NAME) if grass_obj is not None else None
        if gmod is not None and gmod.node_group is not None:
            gbox = layout.box()
            ghead = gbox.row(align=True)
            ghead.label(text=f'Active: {grass_obj.name}', icon='MOD_PARTICLES')
            ghead.prop(gmod, 'show_viewport', text='')
            ghead.prop(gmod, 'show_render', text='')

            gcol = gbox.column(align=True)
            for item in gmod.node_group.interface.items_tree:
                if item.item_type != 'SOCKET' or item.in_out != 'INPUT':
                    continue
                if item.socket_type == 'NodeSocketGeometry':
                    continue
                fx.draw_gn_input(gcol, gmod, item.identifier, item.name)

        # Global Grass Shader Performance & Look (Shadow Distance Cutoff + Terrain Tint)
        sbox = layout.box()
        sbox.label(text='Grass Shader & Optimization', icon='SHADING_RENDERED')
        scol = sbox.column(align=True)
        scol.prop(settings, 'grass_shadow_distance', slider=True)
        scol.prop(settings, 'grass_shadow_opacity', slider=True)
        scol.prop(settings, 'grass_terrain_tint', slider=True)
        scol.prop(settings, 'grass_translucent', slider=True)
        scol.prop(settings, 'grass_ambient_lift', slider=True)
        sbox.operator(ops.LAS_OT_apply_grass_shader.bl_idname, text='Apply Shader to Custom Grass', icon='MATERIAL')

        # Single Game Grass Tuft Importer (from level.details)
        tbox = layout.box()
        thead = tbox.row(align=True)
        thead.label(text='Import Single Grass Tuft', icon='IMPORT')
        thead.operator(ops.LAS_OT_refresh_grass_lists.bl_idname, text='', icon='FILE_REFRESH')
        tcol = tbox.column(align=True)
        tcol.prop(settings, 'grass_details_enum', text='Level')
        tcol.prop(settings, 'grass_dm_enum', text='Tuft')
        trow = tbox.row(align=True)
        trow.operator(ops.LAS_OT_import_grass_tuft.bl_idname, text='Import Tuft', icon='IMPORT')
        trow.operator(ops.LAS_OT_apply_grass_shader.bl_idname, text='Apply Shader', icon='MATERIAL')


# ==============================================================================
# 4. Level Optimizer & Materials
# ==============================================================================

class LAS_PT_optimizer(bpy.types.Panel):
    bl_label = 'Level Optimizer & Materials'
    bl_idname = 'LAS_PT_optimizer'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        settings = scene.las_settings

        _draw_progress_banner(layout, settings)

        sbox = layout.box()
        shead = sbox.row(align=True)
        shead.label(
            text=f'Objects: {len(scene.objects)}  |  Mats: {len(bpy.data.materials)}',
            icon='SCENE_DATA',
        )
        shead.operator(ops.LAS_OT_analyze_scene.bl_idname, text='', icon='VIEWZOOM')
        if settings.opt_stats_summary:
            sbox.label(text=settings.opt_stats_summary, icon='INFO')

        full_row = layout.row()
        full_row.scale_y = 1.3
        full_row.operator(ops.LAS_OT_full_level_optimize.bl_idname, icon='SHADERFX')

        mbox = layout.box()
        mbox.label(text='Deduplicate Materials', icon='MATERIAL')
        mcol = mbox.column(align=True)
        mcol.prop(settings, 'opt_mat_match_mode', text='')
        mcol.prop(settings, 'opt_selected_only')
        mrow = mbox.row()
        mrow.scale_y = 1.2
        mrow.operator(ops.LAS_OT_merge_duplicate_materials.bl_idname, icon='AUTOMERGE_ON')

        jbox = layout.box()
        jbox.label(text='Batch-Join Static Level Meshes', icon='MESH_DATA')
        jbox.prop(settings, 'opt_join_mode', text='')
        jrow = jbox.row()
        jrow.scale_y = 1.2
        jrow.operator(ops.LAS_OT_merge_static_meshes.bl_idname, icon='MOD_REMESH')
        jbox.label(text='Skips armatures, animated & FX objects')

        lbox = layout.box()
        lbox.label(text='Lights & Junk Collections', icon='LIGHT_POINT')
        lcol = lbox.column(align=True)
        lcol.prop(settings, 'opt_light_merge_distance', text='Merge Radius')
        lcol.operator(ops.LAS_OT_merge_overlapping_lights.bl_idname, icon='LIGHT')
        lbox.operator(ops.LAS_OT_remove_junk_collections.bl_idname, icon='OUTLINER_COLLECTION')

        layout.operator(ops.LAS_OT_purge_orphans.bl_idname, icon='TRASH')


# ==============================================================================
# 5. Shading Tools
# ==============================================================================

class LAS_PT_shading(bpy.types.Panel):
    bl_label = 'Shading Tools'
    bl_idname = 'LAS_PT_shading'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings

        layout.operator('io_scene_xray.apply_stalker_shading', icon='SHADING_RENDERED')

        box = layout.box()
        box.label(text='Batch Basic Shading (Selected)', icon='MATERIAL')
        grow = box.row(align=True)
        grow.prop(settings, 'batch_gloss_remap')
        grow.operator(ops.LAS_OT_batch_gloss_remap.bl_idname, text='Set')

        layout.operator(ops.LAS_OT_fix_non_color_bumps.bl_idname, icon='NORMALS_FACE')

        ebox = layout.box()
        ebox.label(text='Specialized Shaders (Selected or All)', icon='NODE_MATERIAL')
        erow = ebox.row(align=True)
        erow.operator(ops.LAS_OT_convert_foliage_leaf_shading.bl_idname, text='Foliage -> Leaf', icon='OUTLINER_OB_CURVES')
        erow.operator(ops.LAS_OT_convert_water_shading.bl_idname, text='Water -> Water', icon='MATFLUID')


# ==============================================================================
# 6. Character Animations
# ==============================================================================

class LAS_PT_animations(bpy.types.Panel):
    bl_label = 'Character Animations'
    bl_idname = 'LAS_PT_animations'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        settings = scene.las_settings
        arm = anim.find_character_armature(context.active_object)

        status_box = layout.box()
        if arm is None:
            row = status_box.row()
            row.alert = True
            row.label(text='Select a Character (Armature or Mesh)', icon='ARMATURE_DATA')
        else:
            row = status_box.row(align=True)
            row.label(text=f'{arm.name} ({len(arm.data.bones)} bones)', icon='ARMATURE_DATA')

            cur_act = arm.animation_data.action if arm.animation_data else None
            act_label = cur_act.name if cur_act else 'Rest / T-Pose'
            status_box.label(text=f'Active: {act_label}', icon='ACTION')

            is_playing = bool(getattr(context, 'screen', None) and context.screen.is_animation_playing)
            trow = status_box.row(align=True)
            trow.operator(
                ops.LAS_OT_toggle_playback.bl_idname,
                text='Pause' if is_playing else 'Play',
                icon='PAUSE' if is_playing else 'PLAY',
            )
            trow.operator(ops.LAS_OT_reset_pose.bl_idname, text='T-Pose', icon='POSE_HLT')
            trow.operator(ops.LAS_OT_push_to_nla.bl_idname, text='To NLA', icon='NLA')

            nla_row = status_box.row(align=True)
            nla_row.operator(ops.LAS_OT_fix_nla_euler_flips.bl_idname, icon='ORIENTATION_GIMBAL')
            nla_col = status_box.column(align=True)
            nla_col.prop(settings, 'anim_auto_fix_nla')
            nla_col.prop(settings, 'anim_nla_single_user')

        src_box = layout.box()
        shead = src_box.row(align=True)
        shead.label(text='Animation File (.omf / .skls)', icon='FILE_MOVIE')
        shead.operator(ops.LAS_OT_load_anim_list.bl_idname, text='', icon='FILE_REFRESH')
        shead.operator(ops.LAS_OT_open_custom_anim_file.bl_idname, text='', icon='FILE_FOLDER')

        src_box.prop(settings, 'anim_omf_enum', text='')
        src_box.prop(settings, 'anim_show_all_omf')

        cur_omf = settings.anim_omf_enum
        needs_load = (
            cur_omf
            and cur_omf != '__NONE__'
            and os.path.abspath(cur_omf).lower() != (settings.anim_loaded_path or '').lower()
        )
        if needs_load:
            lrow = src_box.row()
            lrow.scale_y = 1.2
            lrow.operator(ops.LAS_OT_load_anim_list.bl_idname, text='Load Animation List', icon='IMPORT')
        else:
            fcol = src_box.column(align=True)
            fcol.prop(settings, 'anim_filter', text='', icon='VIEWZOOM')
            fcol.prop(settings, 'anim_category', text='')

            count_lbl = f'Showing {len(settings.anim_items)} / {settings.anim_total_count}'
            src_box.label(text=count_lbl)

            src_box.template_list(
                'LAS_UL_animations',
                '',
                settings,
                'anim_items',
                settings,
                'anim_items_index',
                rows=6,
            )

            arow = src_box.row(align=True)
            arow.scale_y = 1.2
            prev_op = arow.operator(ops.LAS_OT_cycle_animation.bl_idname, text='', icon='TRIA_LEFT')
            prev_op.direction = -1
            arow.operator(ops.LAS_OT_apply_animation.bl_idname, text='Apply Animation', icon='PLAY_REVERSE')
            next_op = arow.operator(ops.LAS_OT_cycle_animation.bl_idname, text='', icon='TRIA_RIGHT')
            next_op.direction = 1

            opt_col = src_box.column(align=True)
            opt_col.prop(settings, 'anim_auto_apply')
            opt_col.prop(settings, 'anim_set_frame_range')

        if len(bpy.data.actions) > 0:
            abox = layout.box()
            abox.label(text=f'Loaded Actions ({len(bpy.data.actions)})', icon='OUTLINER_OB_ARMATURE')
            arow = abox.row(align=True)
            arow.prop(settings, 'anim_loaded_action_enum', text='')
            arow.operator(ops.LAS_OT_apply_loaded_action.bl_idname, text='Set', icon='CHECKMARK')


# ==============================================================================
# 7. Character IK Rig
# ==============================================================================

class LAS_PT_ik_rig(bpy.types.Panel):
    bl_label = 'Character IK Rig'
    bl_idname = 'LAS_PT_ik_rig'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings
        arm = anim.find_character_armature(context.active_object)

        if arm is None:
            row = layout.row()
            row.alert = True
            row.label(text='Select a Character Armature or Mesh', icon='ARMATURE_DATA')
            return

        if not ik_rig.has_ik_rig(arm):
            limbs = ik_rig.detect_supported_limbs(arm)
            box = layout.box()
            if not limbs:
                box.label(text='No bip01_* humanoid limbs detected', icon='INFO')
                return
            box.label(text=f'{arm.name}: {len(limbs)} limb(s) ready', icon='OUTLINER_OB_ARMATURE')
            row = box.row()
            row.scale_y = 1.3
            row.operator(ops.LAS_OT_create_ik_rig.bl_idname, icon='CON_KINEMATIC')
            box.label(text='Non-destructive: .omf & export stay intact')
            return

        box = layout.box()
        head = box.row(align=True)
        head.label(text=f'IK Active: {arm.name}', icon='CON_KINEMATIC')
        head.operator(ops.LAS_OT_enter_pose_mode.bl_idname, text='Pose', icon='POSE_HLT')

        srow = box.row(align=True)
        srow.scale_y = 1.2
        srow.operator(ops.LAS_OT_snap_ik_to_pose.bl_idname, icon='SNAP_ON')

        only_ik = ik_rig.is_only_ik_bones_visible(arm)
        vrow = box.row(align=True)
        vrow.operator(
            ops.LAS_OT_toggle_ik_visibility.bl_idname,
            text='Show All Bones' if only_ik else 'Only IK Handles',
            icon='HIDE_OFF' if only_ik else 'HIDE_ON',
            depress=only_ik,
        )

        ibox = layout.box()
        ibox.label(text='IK / Animation Blend (0=Anim, 1=IK)', icon='DRIVER')
        icol = ibox.column(align=True)
        icol.prop(settings, 'ik_pelvis', slider=True)
        icol.prop(settings, 'ik_arm_l', slider=True)
        icol.prop(settings, 'ik_arm_r', slider=True)
        icol.prop(settings, 'ik_leg_l', slider=True)
        icol.prop(settings, 'ik_leg_r', slider=True)
        icol.separator()
        icol.prop(settings, 'ik_head', slider=True)
        icol.prop(settings, 'ik_eyes', slider=True)

        qrow = ibox.row(align=True)
        all_ik = qrow.operator(ops.LAS_OT_set_all_ik.bl_idname, text='All IK (1.0)')
        all_ik.value = 1.0
        all_fk = qrow.operator(ops.LAS_OT_set_all_ik.bl_idname, text='All Anim (0.0)')
        all_fk.value = 0.0

        rrow = layout.row()
        rrow.operator(ops.LAS_OT_remove_ik_rig.bl_idname, icon='TRASH')


# ==============================================================================
# 7b. HUD Hands & IK
# ==============================================================================

class LAS_PT_hud_hands(bpy.types.Panel):
    bl_label = 'HUD Hands & IK'
    bl_idname = 'LAS_PT_hud_hands'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        settings = context.scene.las_settings
        scope_all = (settings.gamedata_browse_scope == 'ALL')

        # 1. HUD Hands Importer
        hbox = layout.box()
        hhead = hbox.row(align=True)
        entries = hud_hands.scan_hud_hands(force_refresh=False, include_all_gamedatas=scope_all)
        hhead.label(text=f'HUD Hands ({len(entries)})', icon='VIEW_PAN')
        hhead.operator(ops.LAS_OT_refresh_hud_hands.bl_idname, text='', icon='FILE_REFRESH')

        hcol = hbox.column(align=True)
        hcol.prop(settings, 'hud_hands_enum', text='')
        hcol.prop(settings, 'hud_auto_rig_on_import')
        irow = hbox.row()
        irow.scale_y = 1.2
        irow.operator(ops.LAS_OT_import_hud_hands.bl_idname, icon='IMPORT')

        # 2. HUD Hands IK + Aligned Finger Rig
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not hud_hands.is_hud_hands_armature(arm):
            return

        if not ik_rig.has_ik_rig(arm):
            rbox = layout.box()
            rbox.label(text=f'{arm.name}: HUD skeleton ready', icon='OUTLINER_OB_ARMATURE')
            rrow = rbox.row()
            rrow.scale_y = 1.25
            rrow.operator(ops.LAS_OT_create_hud_hands_ik.bl_idname, icon='CON_KINEMATIC')
            return

        rbox = layout.box()
        head = rbox.row(align=True)
        head.label(text=f'HUD Rig: {arm.name}', icon='CON_KINEMATIC')
        head.operator(ops.LAS_OT_enter_pose_mode.bl_idname, text='Pose', icon='POSE_HLT')

        srow = rbox.row(align=True)
        srow.scale_y = 1.15
        srow.operator(ops.LAS_OT_snap_hud_ik.bl_idname, icon='SNAP_ON')

        only_ik = ik_rig.is_only_ik_bones_visible(arm)
        vrow = rbox.row(align=True)
        vrow.operator(
            ops.LAS_OT_toggle_ik_visibility.bl_idname,
            text='Show All Bones' if only_ik else 'Only Clean Controls',
            icon='HIDE_OFF' if only_ik else 'HIDE_ON',
            depress=only_ik,
        )

        ibox = layout.box()
        ibox.label(text='HUD IK / Fingers Blend (R+X+X = Curl)', icon='DRIVER')
        icol = ibox.column(align=True)
        icol.prop(settings, 'hud_ik_arm_l', slider=True)
        icol.prop(settings, 'hud_ik_arm_r', slider=True)
        icol.prop(settings, 'hud_ik_fingers', slider=True)

        qrow = ibox.row(align=True)
        all_ik = qrow.operator(ops.LAS_OT_set_all_hud_ik.bl_idname, text='All IK (1.0)')
        all_ik.value = 1.0
        all_fk = qrow.operator(ops.LAS_OT_set_all_hud_ik.bl_idname, text='All Anim (0.0)')
        all_fk.value = 0.0

        drow = layout.row()
        drow.operator(ops.LAS_OT_remove_ik_rig.bl_idname, icon='TRASH')


# ==============================================================================
# 8. Camera Culling (Frustum Culling + Split Combined Objects & Fix Pivots)
# ==============================================================================

class LAS_PT_culling(bpy.types.Panel):
    bl_label = 'Camera Culling'
    bl_idname = 'LAS_PT_culling'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        settings = scene.las_settings

        _draw_progress_banner(layout, settings)

        cam = scene.camera
        cbox = layout.box()
        if cam is None or cam.type != 'CAMERA':
            warn = cbox.row()
            warn.alert = True
            warn.label(text='No active Camera in scene', icon='ERROR')
            cbox.operator(ops.LAS_OT_setup_stalker_camera.bl_idname, icon='CAMERA_DATA')
        else:
            cbox.label(text=f'Active Camera: {cam.name}', icon='CAMERA_DATA')

        # Main ON/OFF Toggle Switch + 1-Click Cull Button
        trow = cbox.row(align=True)
        trow.scale_y = 1.3
        trow.prop(
            settings,
            'cull_enabled',
            text='Culling: ON' if settings.cull_enabled else 'Culling: OFF',
            icon='HIDE_OFF' if settings.cull_enabled else 'HIDE_ON',
            toggle=True,
        )
        trow.operator(ops.LAS_OT_cull_to_camera.bl_idname, text='Cull Now', icon='FILE_REFRESH')

        if settings.cull_stats_summary:
            cbox.label(text=settings.cull_stats_summary, icon='INFO')

        col = cbox.column(align=True)
        col.prop(settings, 'cull_live_update')
        col.prop(settings, 'cull_margin')
        col.prop(settings, 'cull_max_distance')
        col.separator()
        col.prop(settings, 'cull_affect_render')
        col.prop(settings, 'cull_keep_characters')
        col.prop(settings, 'cull_keep_terrain')
        col.prop(settings, 'cull_lights')

        # Prepare Level Meshes (Split combined distant props & center pivots)
        sbox = layout.box()
        sbox.label(text='Prepare Level (Split & Pivots)', icon='MOD_EXPLODE')
        scol = sbox.column(align=True)
        scol.prop(settings, 'split_cluster_gap')
        scol.prop(settings, 'split_pivot_mode', text='Pivot')
        scol.prop(settings, 'split_selected_only')
        srow = sbox.row()
        srow.scale_y = 1.2
        srow.operator(ops.LAS_OT_split_level_meshes.bl_idname, icon='PIVOT_BOUNDBOX')


# ==============================================================================
# 9. Info (Custom Notes & Animated Transparent Sticker)
# ==============================================================================

# Edit these paragraphs anytime to customize the Info panel text!
# Long lines automatically wrap to fit the current N-panel width.
INFO_TEXT_LINES = (
    'bxray_LaS',
    'Привет! Наш тг: t.me/stalker_blender. Пока больше не знаю что написать :D',
)


def _draw_wrapped_text(layout, text, region_width, ui_scale=1.0, icon='NONE'):
    """Draw multi-line text wrapped cleanly to fit the N-panel width without truncation."""
    max_chars = max(18, int((max(120, region_width) - 48) / (7.2 * max(0.5, ui_scale))))
    first = True
    for paragraph in str(text).splitlines():
        if not paragraph.strip():
            layout.separator(factor=0.4)
            continue
        for line in textwrap.wrap(paragraph, width=max_chars, break_long_words=True, break_on_hyphens=False):
            if first and icon != 'NONE':
                layout.label(text=line, icon=icon)
                first = False
            else:
                layout.label(text=line)
                first = False


class LAS_PT_info(bpy.types.Panel):
    bl_label = 'Info'
    bl_idname = 'LAS_PT_info'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = LAS_TAB_CATEGORY
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        layout = self.layout
        region_w = getattr(context.region, 'width', 260) if context.region else 260
        ui_scale = getattr(context.preferences.system, 'ui_scale', 1.0)

        ibox = layout.box()
        icol = ibox.column(align=True)
        for idx, paragraph in enumerate(INFO_TEXT_LINES):
            _draw_wrapped_text(
                icol,
                paragraph,
                region_width=region_w,
                ui_scale=ui_scale,
                icon='INFO' if idx == 0 else 'NONE',
            )
            if idx < len(INFO_TEXT_LINES) - 1:
                icol.separator(factor=0.35)

        icon_id = sticker.get_current_sticker_icon_id()
        if icon_id:
            srow = layout.row()
            srow.alignment = 'CENTER'
            srow.template_icon(icon_value=icon_id, scale=7.0)


# Panel registration order = exact visual order in Blender N-panel "LAS" tab!
classes = (
    LAS_UL_animations,
    LAS_PT_gamedata,
    LAS_PT_assets,
    LAS_PT_skybox,
    LAS_PT_fog,
    LAS_PT_particles,
    LAS_PT_grass,
    LAS_PT_optimizer,
    LAS_PT_shading,
    LAS_PT_animations,
    LAS_PT_ik_rig,
    LAS_PT_hud_hands,
    LAS_PT_culling,
    LAS_PT_info,
)


def register():
    utils.version.register_classes(classes)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
