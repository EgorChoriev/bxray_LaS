# standart modules
import os

# blender modules
import bpy
import bpy_extras.io_utils

# addon modules
from . import anim
from . import assets
from . import fog
from . import fx
from . import grass
from . import ik_rig
from . import hud_hands
from . import optimizer
from . import culling
from . import skybox_dds
from . import weather
from . import world as las_world
from .. import utils
from ..prefs import props as prefs_props
from ..shading import extras as shading_extras


# Keep module-level references to dynamic enum items so Blender C pointers stay valid
_GAMEDATA_ENUM_CACHE = []
_FACTION_ENUM_CACHE = []
_SKYBOX_ENUM_CACHE = []
_WEATHER_ENUM_CACHE = []
_WEATHER_TIME_ENUM_CACHE = []
_OMF_ENUM_CACHE = []
_MODEL_ENUM_CACHE = []
_LOADED_ACT_ENUM_CACHE = []
_PFX_ENUM_CACHE = []
_HUD_HANDS_ENUM_CACHE = []
_GRASS_DM_ENUM_CACHE = []
_GRASS_DETAILS_ENUM_CACHE = []
_UPDATING_WEATHER = False


# ==============================================================================
# Dynamic Enum Callbacks
# ==============================================================================

def _get_main_gamedata_items(self, context):
    global _GAMEDATA_ENUM_CACHE
    items = []
    try:
        pref = utils.version.get_preferences()
    except Exception:
        pref = None

    if pref and getattr(pref, 'gamedata_entries', None) and len(pref.gamedata_entries) > 0:
        for idx, entry in enumerate(pref.gamedata_entries):
            label = entry.name or os.path.basename(entry.path.rstrip(os.sep)) or f'Gamedata {idx + 1}'
            icon = 'SOLO_ON' if idx == pref.gamedata_entries_index else 'FILE_FOLDER'
            items.append((str(idx), label, entry.path or '', icon, idx))
    else:
        # Legacy single gamedata fallback display
        legacy = ''
        if pref:
            legacy = pref.gamedata_folder_auto or pref.gamedata_folder or ''
        if legacy:
            lbl = os.path.basename(legacy.rstrip(os.sep)) or 'Gamedata'
            items.append(('0', f'{lbl} (Legacy)', legacy, 'FILE_FOLDER', 0))
        else:
            items.append(('0', 'No Gamedata — Click "+"', '', 'ERROR', 0))

    _GAMEDATA_ENUM_CACHE = items
    return _GAMEDATA_ENUM_CACHE


def _get_main_gamedata_idx(self):
    try:
        pref = utils.version.get_preferences()
        if pref and getattr(pref, 'gamedata_entries', None) and len(pref.gamedata_entries) > 0:
            return max(0, min(pref.gamedata_entries_index, len(pref.gamedata_entries) - 1))
    except Exception:
        pass
    return 0


def _set_main_gamedata_idx(self, value):
    try:
        pref = utils.version.get_preferences()
        if pref and getattr(pref, 'gamedata_entries', None) and 0 <= value < len(pref.gamedata_entries):
            pref.gamedata_entries_index = value
            prefs_props.apply_active_gamedata(pref)
    except Exception:
        pass


def _get_faction_enum_items(self, context):
    global _FACTION_ENUM_CACHE
    _FACTION_ENUM_CACHE = assets.build_faction_enum_items()
    return _FACTION_ENUM_CACHE


def _is_all_gamedatas_scope(settings):
    return getattr(settings, 'gamedata_browse_scope', 'MAIN') == 'ALL'


def _get_skybox_enum_items(self, context):
    global _SKYBOX_ENUM_CACHE

    entries = skybox_dds.scan_gamedata_skyboxes(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    flt = (getattr(self, 'skybox_filter', '') or '').strip().lower()

    items = []
    for idx, (ident, display, full_path, res_str) in enumerate(entries):
        if flt and flt not in display.lower():
            continue
        label = f'{display}  ({res_str})' if res_str else display
        items.append((ident, label, full_path, 'WORLD', idx))

    if not items:
        if entries and flt:
            items.append(('__NONE__', 'No matches for filter', '', 'INFO', 0))
        else:
            items.append(('__NONE__', 'No skyboxes in gamedata/textures/sky', '', 'ERROR', 0))

    _SKYBOX_ENUM_CACHE = items
    return _SKYBOX_ENUM_CACHE


def _get_weather_enum_items(self, context):
    global _WEATHER_ENUM_CACHE

    entries = weather.scan_weather_files(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    items = []
    for idx, (full_path, name) in enumerate(entries):
        items.append((full_path, name, full_path, 'WORLD_DATA', idx))

    if not items:
        items.append(('__NONE__', 'No weather .ltx in gamedata/configs', '', 'INFO', 0))

    _WEATHER_ENUM_CACHE = items
    return _WEATHER_ENUM_CACHE


def _get_weather_time_enum_items(self, context):
    global _WEATHER_TIME_ENUM_CACHE

    wpath = getattr(self, 'weather_file_enum', '__NONE__')
    items = []
    if wpath and wpath != '__NONE__' and os.path.isfile(wpath):
        sections = weather.parse_weather_ltx(wpath)
        for idx, (sec_name, params) in enumerate(sections):
            sky = os.path.basename(params.get('sky_texture', ''))
            desc = f'{sec_name} ({sky})' if sky else sec_name
            items.append((sec_name, sec_name, desc, 'TIME', idx))

    if not items:
        items.append(('__NONE__', 'No time sections', '', 'INFO', 0))

    _WEATHER_TIME_ENUM_CACHE = items
    return _WEATHER_TIME_ENUM_CACHE


def _get_omf_enum_items(self, context):
    global _OMF_ENUM_CACHE

    items = []
    seen = set()
    idx = 0

    custom_path = (getattr(self, 'anim_custom_file', '') or '').strip()
    if custom_path and os.path.isfile(custom_path):
        key = os.path.abspath(custom_path).lower()
        seen.add(key)
        items.append((custom_path, f'[File] {os.path.basename(custom_path)}', custom_path, 'FILE_MOVIE', idx))
        idx += 1

    arm = anim.find_character_armature(getattr(context, 'active_object', None) if context else None)
    if arm is not None:
        for full_path, disp in anim.resolve_motion_ref_paths(arm):
            key = full_path.lower()
            if key in seen:
                continue
            seen.add(key)
            items.append((full_path, f'[Ref] {disp}', full_path, 'ARMATURE_DATA', idx))
            idx += 1

    show_all = getattr(self, 'anim_show_all_omf', False) or (len(items) == 0)
    if show_all:
        for full_path, disp in anim.scan_all_gamedata_omfs(force_refresh=False):
            key = full_path.lower()
            if key in seen:
                continue
            seen.add(key)
            items.append((full_path, disp, full_path, 'ACTION', idx))
            idx += 1

    if not items:
        items.append(('__NONE__', 'No .omf found (check gamedata/meshes)', '', 'ERROR', 0))

    _OMF_ENUM_CACHE = items
    return _OMF_ENUM_CACHE


def _get_model_enum_items(self, context):
    global _MODEL_ENUM_CACHE

    entries = assets.scan_gamedata_models(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    cat = getattr(self, 'asset_category', 'ACTORS')
    faction = getattr(self, 'asset_faction', 'ALL')
    flt = (getattr(self, 'asset_filter', '') or '').strip().lower()
    use_pretty = getattr(self, 'asset_pretty_names', True)

    matched = []
    for full_path, disp, pretty_disp, mcat, mfac in entries:
        if cat != 'ALL' and mcat != cat:
            continue
        if cat == 'ACTORS' and faction != 'ALL' and mfac != faction:
            continue
        if flt and (flt not in disp.lower() and flt not in pretty_disp.lower()):
            continue
        label = pretty_disp if use_pretty else disp
        matched.append((full_path, label, disp, mcat, mfac))

    if use_pretty:
        matched.sort(key=lambda x: x[1].lower())

    items = []
    if matched:
        items.append(('__SELECT__', 'Select model here...', 'Choose a model from the list below', 'OUTLINER_OB_MESH', 0))
        for idx, (full_path, label, raw_disp, mcat, mfac) in enumerate(matched[:400], start=1):
            icon_val = assets.get_faction_icon_id(mfac) if mcat == 'ACTORS' else 0
            items.append((full_path, label, raw_disp, icon_val if icon_val else 'MESH_DATA', idx))
    else:
        if entries:
            items.append(('__NONE__', 'No models match filter', '', 'INFO', 0))
        else:
            items.append(('__NONE__', 'No models in gamedata/meshes', '', 'ERROR', 0))

    _MODEL_ENUM_CACHE = items
    return _MODEL_ENUM_CACHE


def _on_asset_filter_changed(self, context):
    items = _get_model_enum_items(self, context)
    valid_ids = {it[0] for it in items}
    cur = getattr(self, 'asset_model_enum', '')
    if cur not in valid_ids and items:
        try:
            self.asset_model_enum = items[0][0]
        except Exception:
            pass


def _get_loaded_actions_enum(self, context):
    global _LOADED_ACT_ENUM_CACHE
    items = []
    for idx, act in enumerate(bpy.data.actions):
        f0, f1 = act.frame_range
        label = f'{act.name} ({int(round(f1 - f0))}f)'
        items.append((act.name, label, act.name, 'ACTION', idx))
    if not items:
        items.append(('__NONE__', 'No loaded actions', '', 'INFO', 0))
    _LOADED_ACT_ENUM_CACHE = items
    return _LOADED_ACT_ENUM_CACHE


def _get_pfx_enum_items(self, context):
    global _PFX_ENUM_CACHE
    entries = fx.scan_pfx_textures(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    items = [
        ('__AUTO__', 'Auto (Best for Preset)', 'Automatically select the best matching textures/pfx/*.dds for the active preset', 'AUTO', 0),
    ]
    for idx, (abs_path, fname, label) in enumerate(entries, start=1):
        items.append((abs_path, label, fname, 'IMAGE_DATA', idx))
        if len(items) >= 200:
            break
    _PFX_ENUM_CACHE = items
    return _PFX_ENUM_CACHE


def _get_hud_hands_enum_items(self, context):
    global _HUD_HANDS_ENUM_CACHE
    entries = hud_hands.scan_hud_hands(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    items = []
    for idx, (full_path, disp, rel) in enumerate(entries):
        items.append((full_path, disp, rel, 'VIEW_PAN', idx))
    if not items:
        items.append(('__NONE__', 'No HUD hands found in gamedata/meshes', '', 'INFO', 0))
    _HUD_HANDS_ENUM_CACHE = items
    return _HUD_HANDS_ENUM_CACHE


def _get_grass_dm_enum_items(self, context):
    global _GRASS_DM_ENUM_CACHE
    det_path = getattr(self, 'grass_details_enum', '__NONE__')
    tufts = grass.scan_level_details_tufts(det_path) if (det_path and det_path != '__NONE__') else []
    items = []
    for idx, (mid, label, tex) in enumerate(tufts):
        items.append((str(mid), label, tex or label, 'OUTLINER_OB_CURVES', idx))
    if not items:
        items.append(('__NONE__', 'Select a level.details first', '', 'INFO', 0))
    _GRASS_DM_ENUM_CACHE = items
    return _GRASS_DM_ENUM_CACHE


def _get_level_details_enum_items(self, context):
    global _GRASS_DETAILS_ENUM_CACHE
    entries = grass.scan_level_details_files(
        force_refresh=False,
        include_all_gamedatas=_is_all_gamedatas_scope(self),
    )
    items = []
    for idx, (full_path, disp, sub) in enumerate(entries):
        items.append((full_path, disp, sub, 'WORLD', idx))
    if not items:
        items.append(('__NONE__', 'No levels/*/level.details found', '', 'INFO', 0))
    _GRASS_DETAILS_ENUM_CACHE = items
    return _GRASS_DETAILS_ENUM_CACHE


def _on_grass_shader_param_changed(self, context):
    grass.update_all_grass_shaders(
        shadow_dist=self.grass_shadow_distance,
        shadow_opacity=self.grass_shadow_opacity,
        terrain_tint=self.grass_terrain_tint,
        translucent=self.grass_translucent,
        ambient_lift=self.grass_ambient_lift,
    )


# ==============================================================================
# Property Update Callbacks
# ==============================================================================

def _sync_world_transform(self, context):
    scene = getattr(context, 'scene', None)
    if not scene or not scene.world:
        return
    nodes = las_world.find_las_world_nodes(scene.world)
    if not nodes:
        return

    rot_z = self.sky_rotation_z
    hor_z = self.sky_horizon_z

    if nodes['sky_map']:
        nodes['sky_map'].inputs['Rotation'].default_value[2] = rot_z
        nodes['sky_map'].inputs['Location'].default_value[2] = hor_z
    if nodes['ibl_map']:
        nodes['ibl_map'].inputs['Rotation'].default_value[2] = rot_z
        nodes['ibl_map'].inputs['Location'].default_value[2] = hor_z


def _on_skybox_selected(self, context):
    if not getattr(self, 'skybox_auto_apply', False):
        return
    path = getattr(self, 'skybox_enum', '__NONE__')
    if not path or path == '__NONE__' or not os.path.isfile(path):
        return
    try:
        img = skybox_dds.get_or_convert_skybox_image(path, projection=self.skybox_projection)
        las_world.setup_las_world(
            context.scene,
            skybox_image=img,
            use_for_lighting=self.skybox_use_for_lighting,
            use_preset=False,
        )
        _sync_world_transform(self, context)
    except Exception:
        pass


def _apply_current_weather_live(settings, context):
    """Apply currently selected weather .ltx + hour section + (-1..+1) offset live."""
    scene = getattr(context, 'scene', None)
    view_layer = getattr(context, 'view_layer', None)
    if scene is None:
        return None
    wpath = getattr(settings, 'weather_file_enum', '__NONE__')
    tsec = getattr(settings, 'weather_time_enum', '__NONE__')
    if not wpath or wpath == '__NONE__' or not os.path.isfile(wpath):
        return None
    if not tsec or tsec == '__NONE__':
        return None

    base_h = weather.parse_section_hour(tsec)
    if base_h is not None:
        target_h = (base_h + float(settings.weather_hour_offset)) % 24.0
        summary, _ = weather.apply_interpolated_weather(
            scene,
            view_layer,
            wpath,
            target_h,
            apply_sky=settings.weather_apply_sky,
            apply_fog=settings.weather_apply_fog,
            apply_sun=settings.weather_apply_sun,
            use_sky_for_lighting=settings.skybox_use_for_lighting,
            projection=settings.skybox_projection,
        )
    else:
        summary = weather.apply_weather_preset(
            scene,
            view_layer,
            wpath,
            tsec,
            apply_sky=settings.weather_apply_sky,
            apply_fog=settings.weather_apply_fog,
            apply_sun=settings.weather_apply_sun,
            use_sky_for_lighting=settings.skybox_use_for_lighting,
            projection=settings.skybox_projection,
        )

    wnodes = las_world.find_las_world_nodes(scene.world)
    if wnodes and wnodes.get('sky_map'):
        settings.sky_rotation_z = wnodes['sky_map'].inputs['Rotation'].default_value[2]
        settings.sky_horizon_z = wnodes['sky_map'].inputs['Location'].default_value[2]
    return summary


def _on_weather_hour_selected(self, context):
    """Always live-apply when choosing a weather preset or hour, resetting offset to 0.0."""
    global _UPDATING_WEATHER
    if _UPDATING_WEATHER:
        return
    _UPDATING_WEATHER = True
    try:
        self.weather_hour_offset = 0.0
        _apply_current_weather_live(self, context)
    except Exception:
        pass
    finally:
        _UPDATING_WEATHER = False


def _on_weather_offset_changed(self, context):
    """Always live-blend between previous/current/next hour when dragging -1..+1 slider."""
    global _UPDATING_WEATHER
    if _UPDATING_WEATHER:
        return
    _UPDATING_WEATHER = True
    try:
        _apply_current_weather_live(self, context)
    except Exception:
        pass
    finally:
        _UPDATING_WEATHER = False


def _on_browse_scope_changed(self, context):
    prefs_props.invalidate_las_caches()


def rebuild_anim_list(settings, context=None):
    """Populate settings.anim_items from the selected OMF/SKLS file + filter + category."""
    omf_path = getattr(settings, 'anim_omf_enum', '__NONE__')
    settings.anim_items.clear()
    settings.anim_loaded_path = ''

    if not omf_path or omf_path == '__NONE__' or not os.path.isfile(omf_path):
        settings.anim_items_index = 0
        return 0

    try:
        idx = anim.get_anim_file_index(omf_path)
    except Exception:
        settings.anim_items_index = 0
        return 0

    if idx is None:
        settings.anim_items_index = 0
        return 0

    flt = (settings.anim_filter or '').strip().lower()
    cat = settings.anim_category

    prev_auto = settings.anim_auto_apply
    settings.anim_auto_apply = False
    try:
        for name, length, _, _, _, acat in idx.animations:
            if cat != 'ALL' and acat != cat:
                continue
            if flt and flt not in name.lower():
                continue
            item = settings.anim_items.add()
            item.name = name
            item.frames = length
            item.category = acat

        settings.anim_loaded_path = idx.file_path
        settings.anim_total_count = len(idx.animations)
        settings.anim_items_index = 0
    finally:
        settings.anim_auto_apply = prev_auto

    return len(settings.anim_items)


def _on_anim_source_or_filter_changed(self, context):
    rebuild_anim_list(self, context)


def _on_anim_index_changed(self, context):
    if not getattr(self, 'anim_auto_apply', False):
        return
    if not self.anim_items or not (0 <= self.anim_items_index < len(self.anim_items)):
        return
    arm = anim.find_character_armature(getattr(context, 'active_object', None))
    if arm is None:
        return
    omf_path = self.anim_loaded_path or self.anim_omf_enum
    if not omf_path or omf_path == '__NONE__' or not os.path.isfile(omf_path):
        return
    anim_name = self.anim_items[self.anim_items_index].name
    try:
        anim.import_and_apply_animation(
            arm,
            omf_path,
            anim_name,
            scene=context.scene,
            set_frame_range=self.anim_set_frame_range,
            reuse_existing=True,
        )
    except Exception:
        pass


def _on_attach_bone_preset_changed(self, context):
    if self.attach_bone_preset:
        self.attach_bone_name = self.attach_bone_preset


def _poll_armature_obj(self, obj):
    return obj.type == 'ARMATURE'


def _make_ik_getter(limb_key, default_val=1.0):
    def _getter(self):
        arm = anim.find_character_armature(getattr(bpy.context, 'active_object', None))
        if arm is None:
            return default_val
        return ik_rig.get_limb_ik_influence(arm, limb_key, default=default_val)
    return _getter


def _make_ik_setter(limb_key):
    def _setter(self, value):
        arm = anim.find_character_armature(getattr(bpy.context, 'active_object', None))
        if arm is not None:
            ik_rig.set_limb_ik_influence(arm, limb_key, value)
    return _setter


# ==============================================================================
# Property Groups
# ==============================================================================

class LASAnimListItem(bpy.types.PropertyGroup):
    name: bpy.props.StringProperty()
    frames: bpy.props.IntProperty(default=0)
    category: bpy.props.StringProperty(default='OTHER')


class LASSceneSettings(bpy.types.PropertyGroup):
    # --- Multi-Gamedata Selector ---
    main_gamedata_enum: bpy.props.EnumProperty(
        name='Main Gamedata',
        description='Active primary gamedata folder (highest priority for imports, textures, shaders & hotkeys)',
        items=_get_main_gamedata_items,
        get=_get_main_gamedata_idx,
        set=_set_main_gamedata_idx,
    )
    gamedata_browse_scope: bpy.props.EnumProperty(
        name='Browse Scope',
        description='Show models/skyboxes/weathers from Main Gamedata only or from all added Gamedatas',
        default='MAIN',
        items=(
            ('MAIN', 'Main Only', 'Browse resources from the selected Main Gamedata only'),
            ('ALL', 'All Gamedatas', 'Browse combined models, skyboxes and weathers across all added Gamedatas'),
        ),
        update=_on_browse_scope_changed,
    )

    # --- Skybox & World ---
    skybox_filter: bpy.props.StringProperty(
        name='Filter',
        description='Filter gamedata skyboxes by name',
        default='',
    )
    skybox_enum: bpy.props.EnumProperty(
        name='Skybox',
        description='Choose a S.T.A.L.K.E.R. cubemap skybox from gamedata/textures/sky',
        items=_get_skybox_enum_items,
        update=_on_skybox_selected,
    )
    skybox_use_for_lighting: bpy.props.BoolProperty(
        name='Use for Scene Lighting (IBL)',
        description='Also apply the imported skybox to the World lighting/reflections branch',
        default=True,
    )
    skybox_auto_apply: bpy.props.BoolProperty(
        name='Auto-Apply on Select',
        description='Automatically convert and apply skybox when picking from the dropdown',
        default=False,
    )
    skybox_projection: bpy.props.EnumProperty(
        name='Projection',
        description='How the S.T.A.L.K.E.R. cubemap is projected onto Blender Equirectangular World',
        default='AUTO',
        items=(
            ('AUTO', 'Auto (X-Ray)', 'Auto-detect X-Ray hemisphere skybox vs full 360 cubemap'),
            ('XRAY_HEMISPHERE', 'X-Ray Hemisphere', 'Project side faces onto upper hemisphere with flat horizon'),
            ('FULL_CUBE', 'Full 360 Cube', 'Standard 360-degree cubemap projection'),
        ),
    )
    sky_rotation_z: bpy.props.FloatProperty(
        name='Sky Rotation',
        description='Rotate visible skybox and scene IBL lighting around Z axis',
        default=0.0,
        subtype='ANGLE',
        update=_sync_world_transform,
    )
    sky_horizon_z: bpy.props.FloatProperty(
        name='Horizon Offset',
        description='Vertical Z offset of the skybox horizon',
        default=0.0,
        min=-1.0,
        max=1.0,
        step=1,
        update=_sync_world_transform,
    )
    show_world_grading: bpy.props.BoolProperty(name='Color Grading & Tint', default=False)
    show_sun_settings: bpy.props.BoolProperty(name='Sun Settings', default=False)
    show_manual_skyboxes: bpy.props.BoolProperty(name='Gamedata Skyboxes', default=False)
    show_fog_glare: bpy.props.BoolProperty(name='Glare / Bloom Settings', default=False)

    # --- Gamedata Weather (.ltx) — Hour Selector + Live Relative Blend (-1..+1) ---
    weather_file_enum: bpy.props.EnumProperty(
        name='Weather',
        description='S.T.A.L.K.E.R. weather cycle config from gamedata/configs/environment/weathers',
        items=_get_weather_enum_items,
        update=_on_weather_hour_selected,
    )
    weather_time_enum: bpy.props.EnumProperty(
        name='Time',
        description='Time of day section inside the selected weather config (live-applies immediately)',
        items=_get_weather_time_enum_items,
        update=_on_weather_hour_selected,
    )
    weather_hour_offset: bpy.props.FloatProperty(
        name='Hour Blend',
        description='Live smooth blend relative to selected hour (-1.0 = previous hour, 0.0 = exact, +1.0 = next hour)',
        default=0.0,
        min=-1.0,
        max=1.0,
        step=5,
        precision=2,
        update=_on_weather_offset_changed,
    )
    weather_apply_sky: bpy.props.BoolProperty(name='Sky', default=True, update=_on_weather_offset_changed)
    weather_apply_fog: bpy.props.BoolProperty(name='Fog', default=True, update=_on_weather_offset_changed)
    weather_apply_sun: bpy.props.BoolProperty(name='Sun', default=True, update=_on_weather_offset_changed)

    # --- Character Animation Studio ---
    anim_omf_enum: bpy.props.EnumProperty(
        name='Animation Archive',
        description='Select .omf file from character motion_refs or gamedata/meshes',
        items=_get_omf_enum_items,
        update=_on_anim_source_or_filter_changed,
    )
    anim_show_all_omf: bpy.props.BoolProperty(
        name='Show All Gamedata .omf',
        description='Include all .omf archives from gamedata/meshes (not only character motion_refs)',
        default=False,
    )
    anim_custom_file: bpy.props.StringProperty(name='Custom File', default='')
    anim_loaded_path: bpy.props.StringProperty(default='')
    anim_total_count: bpy.props.IntProperty(default=0)
    anim_filter: bpy.props.StringProperty(
        name='Search Animation',
        description='Filter animations by name (e.g. idle, walk, sit, guitar, aim)',
        default='',
        update=_on_anim_source_or_filter_changed,
    )
    anim_category: bpy.props.EnumProperty(
        name='Category',
        default='ALL',
        items=anim.ANIM_CATEGORIES,
        update=_on_anim_source_or_filter_changed,
    )
    anim_items: bpy.props.CollectionProperty(type=LASAnimListItem)
    anim_items_index: bpy.props.IntProperty(
        name='Active Animation',
        default=0,
        update=_on_anim_index_changed,
    )
    anim_auto_apply: bpy.props.BoolProperty(
        name='Click to Preview',
        description='Automatically import and apply animation to character when clicking in the list',
        default=True,
    )
    anim_set_frame_range: bpy.props.BoolProperty(
        name='Sync Timeline Range & 30 FPS',
        description='Set scene frame start/end and FPS to match the applied animation',
        default=True,
    )
    anim_auto_fix_nla: bpy.props.BoolProperty(
        name='Auto-Fix 360° NLA Flip',
        description='Automatically unwrap +/-180 deg Euler jumps on animation import and NLA push so blends take the shortest path',
        default=True,
    )
    anim_nla_single_user: bpy.props.BoolProperty(
        name='Single-User on Conflict',
        description='Make a copy of repeated NLA Actions if they need opposite 360 deg shifts at different junctions',
        default=True,
    )
    anim_loaded_action_enum: bpy.props.EnumProperty(
        name='Loaded Action',
        description='Switch between actions already imported in this Blender file',
        items=_get_loaded_actions_enum,
    )

    # --- Gamedata Assets & Rig Attach ---
    asset_pretty_names: bpy.props.BoolProperty(
        name='Pretty Model Names',
        description='Display readable / localized in-game model names instead of raw file paths',
        default=True,
    )
    asset_category: bpy.props.EnumProperty(
        name='Category',
        default='ACTORS',
        items=assets.MODEL_CATEGORIES,
        update=_on_asset_filter_changed,
    )
    asset_faction: bpy.props.EnumProperty(
        name='Faction',
        description='Filter Stalker actor models by faction',
        items=_get_faction_enum_items,
        update=_on_asset_filter_changed,
    )
    asset_filter: bpy.props.StringProperty(
        name='Filter Model',
        description='Search models in gamedata/meshes (e.g. bandit, exo, ak74, абакан)',
        default='',
        update=_on_asset_filter_changed,
    )
    asset_model_enum: bpy.props.EnumProperty(
        name='Model',
        description='Choose a S.T.A.L.K.E.R. .ogf/.object model from gamedata/meshes',
        items=_get_model_enum_items,
    )
    asset_place_at_cursor: bpy.props.BoolProperty(name='Place at 3D Cursor', default=True)
    attach_target_armature: bpy.props.PointerProperty(
        name='Character',
        description='Target character Armature to attach the selected weapon/prop to',
        type=bpy.types.Object,
        poll=_poll_armature_obj,
    )
    attach_bone_preset: bpy.props.EnumProperty(
        name='Preset Bone',
        default='bip01_r_hand',
        items=assets.BONE_PRESETS,
        update=_on_attach_bone_preset_changed,
    )
    attach_bone_name: bpy.props.StringProperty(name='Bone', default='bip01_r_hand')
    attach_snap_to_bone: bpy.props.BoolProperty(
        name='Snap to Bone Origin',
        description='Move prop to bone pivot (uncheck to keep current world position)',
        default=True,
    )

    # --- Batch Shading Tweaker ---
    batch_gloss_remap: bpy.props.IntProperty(name='Gloss Remap (1-14)', default=1, min=1, max=14)

    # --- Character IK Rig ---
    ik_pelvis: bpy.props.FloatProperty(
        name='Torso / Pelvis IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom LAS_IK_Pelvis Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('pelvis', 1.0),
        set=_make_ik_setter('pelvis'),
    )
    ik_arm_l: bpy.props.FloatProperty(
        name='Left Arm IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('arm_l', 1.0),
        set=_make_ik_setter('arm_l'),
    )
    ik_arm_r: bpy.props.FloatProperty(
        name='Right Arm IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('arm_r', 1.0),
        set=_make_ik_setter('arm_r'),
    )
    ik_leg_l: bpy.props.FloatProperty(
        name='Left Leg IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('leg_l', 1.0),
        set=_make_ik_setter('leg_l'),
    )
    ik_leg_r: bpy.props.FloatProperty(
        name='Right Leg IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('leg_r', 1.0),
        set=_make_ik_setter('leg_r'),
    )
    ik_head: bpy.props.FloatProperty(
        name='Head LookAt',
        description='0.0 = Original Animation, 1.0 = Track LAS_IK_LookAt target',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('head', 1.0),
        set=_make_ik_setter('head'),
    )
    ik_eyes: bpy.props.FloatProperty(
        name='Eyes LookAt',
        description='0.0 = Original Animation, 1.0 = Track LAS_IK_Eyes target (eye_left & eye_right)',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('eyes', 1.0),
        set=_make_ik_setter('eyes'),
    )

    # --- HUD Hands & IK ---
    hud_hands_enum: bpy.props.EnumProperty(
        name='HUD Hands',
        description='Select first-person HUD hands model from gamedata/meshes (e.g. wpn_hand_01)',
        items=_get_hud_hands_enum_items,
    )
    hud_auto_rig_on_import: bpy.props.BoolProperty(
        name='Auto-Build IK + Aligned Fingers',
        description='Automatically attach 2-bone Arm IK and aligned finger curl controls right on import',
        default=True,
    )
    hud_ik_arm_l: bpy.props.FloatProperty(
        name='Left Arm IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('hud_arm_l', 1.0),
        set=_make_ik_setter('hud_arm_l'),
    )
    hud_ik_arm_r: bpy.props.FloatProperty(
        name='Right Arm IK',
        description='0.0 = Original Animation (FK), 1.0 = Custom IK Handle',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('hud_arm_r', 1.0),
        set=_make_ik_setter('hud_arm_r'),
    )
    hud_ik_fingers: bpy.props.FloatProperty(
        name='Aligned Fingers Ctrl',
        description='0.0 = Original Animation (FK), 1.0 = Clean Aligned Finger Controls (R->X->X curls)',
        min=0.0, max=1.0, subtype='FACTOR',
        get=_make_ik_getter('fingers', 1.0),
        set=_make_ik_setter('fingers'),
    )

    # --- Ambient Zone Particles ---
    particle_preset: bpy.props.EnumProperty(
        name='Particle Type',
        default='ZONE_HAZE',
        items=fx.PARTICLE_PRESETS,
    )
    particle_pfx_enum: bpy.props.EnumProperty(
        name='PFX Texture',
        description='Game particle texture from gamedata/textures/pfx/*.dds',
        items=_get_pfx_enum_items,
    )
    particles_follow_camera: bpy.props.BoolProperty(
        name='Follow Active Camera',
        description='Keep the seamless atmospheric particle box centered around the active camera',
        default=True,
    )

    # --- Optimized Grass System (Vertex Mask + level.details + Game Shader) ---
    grass_mode: bpy.props.EnumProperty(
        name='Grass Mode',
        default='VERTEX_MASK',
        items=(
            ('VERTEX_MASK', 'Vertex Mask', 'Scatter grass on selected terrain/mesh using painted Vertex Group mask'),
            ('LEVEL_DETAILS', 'level.details', 'Spawn grass using exact game placement & density maps from level.details'),
        ),
    )
    grass_collection: bpy.props.PointerProperty(
        name='Grass Collection',
        description='Collection containing grass tuft meshes to scatter (leave empty to use imported tufts)',
        type=bpy.types.Collection,
    )
    grass_dm_enum: bpy.props.EnumProperty(
        name='Grass Tuft (.dm)',
        description='Standalone S.T.A.L.K.E.R. .dm grass tuft from gamedata/meshes',
        items=_get_grass_dm_enum_items,
    )
    grass_details_enum: bpy.props.EnumProperty(
        name='Level Details',
        description='Game level.details file from gamedata/levels/<level>/level.details',
        items=_get_level_details_enum_items,
    )
    grass_details_density: bpy.props.FloatProperty(
        name='Details Density',
        description='Multiplier for number of grass tufts generated from level.details slots',
        default=1.0,
        min=0.1,
        max=10.0,
    )
    grass_shadow_distance: bpy.props.FloatProperty(
        name='Shadow Distance',
        description='Disable grass shadow casting beyond this distance from camera (huge render/viewport speedup)',
        default=25.0,
        min=0.0,
        max=500.0,
        subtype='DISTANCE',
        update=_on_grass_shader_param_changed,
    )
    grass_shadow_opacity: bpy.props.FloatProperty(
        name='Shadow Opacity',
        description='Softness of grass shadow cast onto terrain (0 = no shadows / max FPS, 0.45 = soft game shadow, 1 = dark)',
        default=0.45,
        min=0.0,
        max=1.0,
        subtype='FACTOR',
        update=_on_grass_shader_param_changed,
    )
    grass_terrain_tint: bpy.props.FloatProperty(
        name='Terrain Color Tint',
        description='Blend grass tuft albedo with the terrain color directly underneath it (like X-Ray Engine)',
        default=0.65,
        min=0.0,
        max=1.0,
        subtype='FACTOR',
        update=_on_grass_shader_param_changed,
    )
    grass_translucent: bpy.props.FloatProperty(
        name='Translucency',
        description='Sunlit grass translucency glow (energy-safe, never turns grass black)',
        default=0.45,
        min=0.0,
        max=1.0,
        subtype='FACTOR',
        update=_on_grass_shader_param_changed,
    )
    grass_ambient_lift: bpy.props.FloatProperty(
        name='Ambient Lift',
        description='Soft X-Ray hemisphere ambient fill to eliminate harsh dark self-shadowing inside dense tufts',
        default=0.16,
        min=0.0,
        max=1.0,
        subtype='FACTOR',
        update=_on_grass_shader_param_changed,
    )

    # --- Level Optimizer & Duplicate Material Merger ---
    opt_mat_match_mode: bpy.props.EnumProperty(
        name='Match Mode',
        default='DIFFUSE_TEX',
        items=(
            ('DIFFUSE_TEX', 'Same Diffuse Texture', 'Merge all materials sharing the same diffuse image file'),
            ('STRICT_SHADER', 'Texture + X-Ray Shader', 'Only merge when both diffuse texture and X-Ray shader props match'),
        ),
    )
    opt_join_mode: bpy.props.EnumProperty(
        name='Batch Join By',
        default='BY_MATERIAL',
        items=(
            ('BY_MATERIAL', 'Material (Max FPS)', 'Join static level chunks sharing the same primary material into one mesh'),
            ('BY_PARENT', 'Sector / Parent', 'Join static level meshes inside each parent sector Empty'),
        ),
    )
    opt_selected_only: bpy.props.BoolProperty(
        name='Selected Only',
        description='Limit material merging / static batch-joining to selected objects',
        default=False,
    )
    opt_disable_details: bpy.props.BoolProperty(
        name='Also Disable Detail Maps',
        description='Optionally turn off Detail + Detail Bump maps in Fast Mode (usually not needed)',
        default=False,
    )
    opt_light_merge_distance: bpy.props.FloatProperty(
        name='Light Merge Radius',
        description='Merge lights of the same type closer than this distance into a single light',
        default=1.5,
        min=0.05,
        max=20.0,
        subtype='DISTANCE',
    )
    opt_stats_summary: bpy.props.StringProperty(default='')

    # --- Live Progress Bar ---
    task_active: bpy.props.BoolProperty(default=False)
    task_progress: bpy.props.FloatProperty(
        name='Progress',
        default=0.0,
        min=0.0,
        max=100.0,
        subtype='PERCENTAGE',
        precision=1,
    )
    task_status: bpy.props.StringProperty(default='')

    # --- Camera Frustum Culling & Level Object Splitting ---
    cull_enabled: bpy.props.BoolProperty(
        name='Camera Culling',
        description='Hide all level objects outside the active camera frustum (toggle OFF to unhide everything)',
        default=False,
        update=lambda self, ctx: _on_cull_toggle_changed(self, ctx),
    )
    cull_live_update: bpy.props.BoolProperty(
        name='Auto-Update on Camera Move',
        description='Automatically recalculate camera culling when moving/animating the active camera',
        default=True,
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_margin: bpy.props.FloatProperty(
        name='Margin',
        description='Extra padding around the camera frustum so edge objects and nearby shadows do not pop',
        default=2.0,
        min=0.0,
        max=50.0,
        subtype='DISTANCE',
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_max_distance: bpy.props.FloatProperty(
        name='Max Distance',
        description='Maximum culling distance from camera (0 = use Camera Clip End)',
        default=0.0,
        min=0.0,
        max=5000.0,
        subtype='DISTANCE',
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_affect_render: bpy.props.BoolProperty(
        name='Also Hide in Render',
        description='Hide culled objects from F12 render as well as viewport (uncheck to keep off-screen shadows in render)',
        default=True,
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_keep_characters: bpy.props.BoolProperty(
        name='Keep Characters & FX',
        description='Never hide armatures, rigged characters, or LAS ambient particles',
        default=True,
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_keep_terrain: bpy.props.BoolProperty(
        name='Keep Terrain',
        description='Never hide terrain ground meshes',
        default=True,
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_lights: bpy.props.BoolProperty(
        name='Also Cull Point/Spot Lights',
        description='Hide off-camera point/spot lights (Sun lights are always kept)',
        default=False,
        update=lambda self, ctx: _on_cull_param_changed(self, ctx),
    )
    cull_stats_summary: bpy.props.StringProperty(default='')

    split_cluster_gap: bpy.props.FloatProperty(
        name='Cluster Distance',
        description='Islands closer than this distance stay together as one object (keeps tables, trees & walls intact)',
        default=1.5,
        min=0.1,
        max=25.0,
        subtype='DISTANCE',
    )
    split_pivot_mode: bpy.props.EnumProperty(
        name='Pivot Point',
        default='BOTTOM_CENTER',
        items=(
            ('BOTTOM_CENTER', 'Bottom-Center', 'Place object origin at the bottom-center of its bounding box'),
            ('CENTER', 'Bounds Center', 'Place object origin at the exact 3D center of its bounding box'),
        ),
    )
    split_selected_only: bpy.props.BoolProperty(
        name='Selected Only',
        description='Only split / fix pivots on currently selected objects',
        default=False,
    )


# ==============================================================================
# Skybox & Weather Operators
# ==============================================================================

class LAS_OT_setup_preset_skybox(bpy.types.Operator):
    bl_idname = 'las.setup_preset_skybox'
    bl_label = 'Setup Preset Skybox (LAS)'
    bl_description = 'Create/apply the bundled LAS World shader with preset skybox and lighting'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        w, nodes = las_world.setup_las_world(context.scene, skybox_image=None, use_preset=True)
        settings = context.scene.las_settings
        if nodes and nodes.get('sky_map'):
            settings.sky_rotation_z = nodes['sky_map'].inputs['Rotation'].default_value[2]
            settings.sky_horizon_z = nodes['sky_map'].inputs['Location'].default_value[2]
        self.report({'INFO'}, f'Applied LAS preset skybox ({w.name})')
        return {'FINISHED'}


class LAS_OT_refresh_skyboxes(bpy.types.Operator):
    bl_idname = 'las.refresh_skyboxes'
    bl_label = 'Refresh Skybox & Weather Lists'
    bl_description = 'Rescan gamedata/textures/sky and gamedata/configs/environment/weathers'

    def execute(self, context):
        scope_all = _is_all_gamedatas_scope(context.scene.las_settings)
        skies = skybox_dds.scan_gamedata_skyboxes(force_refresh=True, include_all_gamedatas=scope_all)
        weathers = weather.scan_weather_files(force_refresh=True, include_all_gamedatas=scope_all)
        self.report({'INFO'}, f'Found {len(skies)} skybox(es) and {len(weathers)} weather config(s)')
        return {'FINISHED'}


class LAS_OT_apply_gamedata_skybox(bpy.types.Operator):
    bl_idname = 'las.apply_gamedata_skybox'
    bl_label = 'Import & Apply Skybox'
    bl_description = 'Convert selected S.T.A.L.K.E.R. DDS cubemap to Equirectangular and apply to World'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        path = settings.skybox_enum
        if not path or path == '__NONE__' or not os.path.isfile(path):
            self.report({'WARNING'}, 'No valid skybox selected. Check Gamedata settings.')
            return {'CANCELLED'}

        try:
            img = skybox_dds.get_or_convert_skybox_image(path, projection=settings.skybox_projection)
        except Exception as err:
            self.report({'ERROR'}, f'Failed to convert skybox: {err}')
            return {'CANCELLED'}

        las_world.setup_las_world(
            context.scene,
            skybox_image=img,
            use_for_lighting=settings.skybox_use_for_lighting,
            use_preset=False,
        )
        settings.sky_horizon_z = 0.0
        _sync_world_transform(settings, context)
        self.report({'INFO'}, f'Applied skybox: {os.path.basename(path)}')
        return {'FINISHED'}


class LAS_OT_cycle_skybox(bpy.types.Operator):
    bl_idname = 'las.cycle_skybox'
    bl_label = 'Cycle Skybox'
    bl_description = 'Switch to previous or next skybox from gamedata/textures/sky and apply it'
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.IntProperty(default=1)

    def execute(self, context):
        settings = context.scene.las_settings
        items = _get_skybox_enum_items(settings, context)
        valid_ids = [it[0] for it in items if it[0] != '__NONE__']
        if not valid_ids:
            self.report({'WARNING'}, 'No skyboxes found in gamedata/textures/sky')
            return {'CANCELLED'}

        cur = settings.skybox_enum
        idx = (valid_ids.index(cur) + self.direction) % len(valid_ids) if cur in valid_ids else 0

        prev_auto = settings.skybox_auto_apply
        settings.skybox_auto_apply = False
        try:
            settings.skybox_enum = valid_ids[idx]
        finally:
            settings.skybox_auto_apply = prev_auto

        return bpy.ops.las.apply_gamedata_skybox()


class LAS_OT_import_custom_skybox(bpy.types.Operator, bpy_extras.io_utils.ImportHelper):
    bl_idname = 'las.import_custom_skybox'
    bl_label = 'Import Custom Skybox (.dds)'
    bl_description = 'Import any S.T.A.L.K.E.R. cubemap .dds skybox from disk and apply to World'
    bl_options = {'REGISTER', 'UNDO'}

    filename_ext = '.dds'
    filter_glob: bpy.props.StringProperty(default='*.dds', options={'HIDDEN'})

    def invoke(self, context, event):
        folders = skybox_dds.get_sky_folders()
        if folders and not self.filepath:
            self.filepath = os.path.join(folders[0], '')
        return super().invoke(context, event)

    def execute(self, context):
        settings = context.scene.las_settings
        if not os.path.isfile(self.filepath):
            self.report({'ERROR'}, 'Selected file does not exist')
            return {'CANCELLED'}

        try:
            img = skybox_dds.get_or_convert_skybox_image(self.filepath, projection=settings.skybox_projection)
        except Exception as err:
            self.report({'ERROR'}, f'Failed to import skybox: {err}')
            return {'CANCELLED'}

        las_world.setup_las_world(
            context.scene,
            skybox_image=img,
            use_for_lighting=settings.skybox_use_for_lighting,
            use_preset=False,
        )
        settings.sky_horizon_z = 0.0
        _sync_world_transform(settings, context)
        self.report({'INFO'}, f'Imported skybox: {os.path.basename(self.filepath)}')
        return {'FINISHED'}


class LAS_OT_apply_weather(bpy.types.Operator):
    bl_idname = 'las.apply_weather'
    bl_label = 'Apply Weather & Time'
    bl_description = 'Apply skybox, fog color/mist depth, and sun direction from gamedata weather .ltx'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        try:
            summary = _apply_current_weather_live(settings, context)
        except Exception as err:
            self.report({'ERROR'}, f'Failed to apply weather: {err}')
            return {'CANCELLED'}
        if not summary:
            self.report({'WARNING'}, 'No valid weather config or time section selected')
            return {'CANCELLED'}
        self.report({'INFO'}, f'Weather [{settings.weather_time_enum}]: {", ".join(summary)}')
        return {'FINISHED'}


class LAS_OT_cycle_weather_time(bpy.types.Operator):
    bl_idname = 'las.cycle_weather_time'
    bl_label = 'Step Weather Hour'
    bl_description = 'Step to previous or next time-of-day section (live-applies immediately)'
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.IntProperty(default=1)

    def execute(self, context):
        settings = context.scene.las_settings
        items = _get_weather_time_enum_items(settings, context)
        valid_ids = [it[0] for it in items if it[0] != '__NONE__']
        if not valid_ids:
            return {'CANCELLED'}
        cur = settings.weather_time_enum
        idx = (valid_ids.index(cur) + self.direction) % len(valid_ids) if cur in valid_ids else 0
        # Assigning weather_time_enum triggers _on_weather_hour_selected (resets offset=0 & live-applies)
        settings.weather_time_enum = valid_ids[idx]
        return {'FINISHED'}


# ==============================================================================
# Fog & Ambient Particles Operators
# ==============================================================================

class LAS_OT_setup_fog(bpy.types.Operator):
    bl_idname = 'las.setup_fog'
    bl_label = 'Setup Fog (Compositor + Mist)'
    bl_description = 'Enable Mist pass and non-destructively insert Stalker Fog + Bloom into Compositor (preserves your nodes)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        fog.setup_scene_fog(context.scene, context.view_layer)
        self.report({'INFO'}, 'LAS Fog (Bloom) & Mist Pass integrated into Compositor')
        return {'FINISHED'}


class LAS_OT_spawn_particles(bpy.types.Operator):
    bl_idname = 'las.spawn_particles'
    bl_label = 'Spawn / Update Zone Particles'
    bl_description = 'Create or update camera-facing atmospheric Zone mist/dust/leaf particles using game textures/pfx/*.dds'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        obj, _, pfx_path = fx.spawn_ambient_particles(
            context.scene,
            preset=settings.particle_preset,
            follow_camera=settings.particles_follow_camera,
            pfx_filepath=settings.particle_pfx_enum,
        )
        tex_label = os.path.basename(pfx_path) if pfx_path else 'procedural fallback'
        self.report({'INFO'}, f'Zone Particles [{settings.particle_preset}] ({tex_label}) -> {obj.name}')
        return {'FINISHED'}


class LAS_OT_sync_particles_to_fog(bpy.types.Operator):
    bl_idname = 'las.sync_particles_to_fog'
    bl_label = 'Sync Color to Fog'
    bl_description = 'Match the atmospheric particles tint color to the active LAS Fog or World sky color'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        ok, msg = fx.sync_particles_color_to_fog(context.scene)
        self.report({'INFO'} if ok else {'WARNING'}, msg)
        return {'FINISHED'} if ok else {'CANCELLED'}


# ==============================================================================
# Optimized Grass Operators (Vertex Mask, level.details, Single .dm Tuft)
# ==============================================================================

class LAS_OT_refresh_grass_lists(bpy.types.Operator):
    bl_idname = 'las.refresh_grass_lists'
    bl_label = 'Refresh Grass Lists'
    bl_description = 'Rescan gamedata for .dm grass tufts and levels/*/level.details files'

    def execute(self, context):
        scope_all = _is_all_gamedatas_scope(context.scene.las_settings)
        dms = grass.scan_dm_files(force_refresh=True, include_all_gamedatas=scope_all)
        dets = grass.scan_level_details_files(force_refresh=True, include_all_gamedatas=scope_all)
        self.report({'INFO'}, f'Found {len(dms)} .dm tuft(s) and {len(dets)} level.details file(s)')
        return {'FINISHED'}


class LAS_OT_setup_grass_mask(bpy.types.Operator):
    bl_idname = 'las.setup_grass_mask'
    bl_label = 'Add / Update Grass on Mesh'
    bl_description = 'Add optimized LAS Grass Scatter Geometry Nodes with auto-asphalt mask & terrain color tinting'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, 'Select a terrain or ground Mesh object first')
            return {'CANCELLED'}
        try:
            mod, terr_img, mask_msg = grass.setup_grass_on_terrain(obj, grass_collection=settings.grass_collection)
        except Exception as err:
            self.report({'ERROR'}, str(err))
            return {'CANCELLED'}
        parts = [f'Applied {mod.name} to {obj.name}']
        if terr_img:
            parts.append(f'tint: {terr_img.name}')
        if mask_msg:
            parts.append(mask_msg)
        self.report({'INFO'}, ' | '.join(parts))
        return {'FINISHED'}


class LAS_OT_auto_mask_grass_terrain(bpy.types.Operator):
    bl_idname = 'las.auto_mask_grass_terrain'
    bl_label = 'Auto-Mask (No Asphalt)'
    bl_description = 'Automatically mask out asphalt, concrete & roads from terrain_*_mask.dds into LAS_Grass_Mask'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            obj = grass.find_scene_terrain_object(context.scene)
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, 'Select a terrain Mesh object first')
            return {'CANCELLED'}
        prev_mode = obj.mode
        if prev_mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        ok, msg = grass.auto_mask_from_terrain_rgba(obj)
        if prev_mode == 'WEIGHT_PAINT':
            bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
        self.report({'INFO'} if ok else {'WARNING'}, msg)
        return {'FINISHED'} if ok else {'CANCELLED'}


class LAS_OT_paint_grass_mask(bpy.types.Operator):
    bl_idname = 'las.paint_grass_mask'
    bl_label = 'Paint Grass Mask'
    bl_description = 'Create/select LAS_Grass_Mask vertex group and toggle Weight Paint mode on active mesh'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, 'Select a Mesh object first')
            return {'CANCELLED'}
        grass.ensure_grass_vertex_group(obj, vg_name=grass.GRASS_MASK_VG_NAME, default_weight=0.0)
        if obj.mode == 'WEIGHT_PAINT':
            bpy.ops.object.mode_set(mode='OBJECT')
            self.report({'INFO'}, 'Exited Weight Paint mode')
        else:
            bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
            self.report({'INFO'}, f'Painting vertex group "{grass.GRASS_MASK_VG_NAME}" on {obj.name}')
        return {'FINISHED'}


class LAS_OT_fill_grass_mask(bpy.types.Operator):
    bl_idname = 'las.fill_grass_mask'
    bl_label = 'Fill / Clear Grass Mask'
    bl_description = 'Fill LAS_Grass_Mask vertex group with 100% or clear it to 0%'
    bl_options = {'REGISTER', 'UNDO'}

    weight: bpy.props.FloatProperty(default=1.0, min=0.0, max=1.0)

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'WARNING'}, 'Select a Mesh object first')
            return {'CANCELLED'}
        prev_mode = obj.mode
        if prev_mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        grass.fill_grass_vertex_group(obj, weight=self.weight)
        if prev_mode == 'WEIGHT_PAINT':
            bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
        pct = int(round(self.weight * 100))
        self.report({'INFO'}, f'Set "{grass.GRASS_MASK_VG_NAME}" to {pct}% on {obj.name}')
        return {'FINISHED'}


class LAS_OT_import_grass_tuft(bpy.types.Operator):
    bl_idname = 'las.import_grass_tuft'
    bl_label = 'Import Grass Tuft'
    bl_description = 'Import the selected grass tuft directly from level.details with optimized game-accurate LAS Grass Shader'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        det_path = settings.grass_details_enum
        tuft_id = settings.grass_dm_enum
        if not det_path or det_path == '__NONE__' or not os.path.isfile(det_path):
            self.report({'WARNING'}, 'No level.details found in gamedata/levels')
            return {'CANCELLED'}
        if not tuft_id or tuft_id == '__NONE__':
            self.report({'WARNING'}, 'No grass tuft selected')
            return {'CANCELLED'}
        try:
            tuft = grass.import_single_tuft_from_details(
                det_path,
                mesh_id=int(tuft_id),
                place_at_cursor=True,
                shadow_dist=settings.grass_shadow_distance,
                shadow_opacity=settings.grass_shadow_opacity,
                terrain_tint=settings.grass_terrain_tint,
                translucent=settings.grass_translucent,
                ambient_lift=settings.grass_ambient_lift,
            )
        except Exception as err:
            self.report({'ERROR'}, f'Grass tuft import failed: {err}')
            return {'CANCELLED'}
        self.report({'INFO'}, f'Imported grass tuft: {tuft.name} (LAS Grass Shader)')
        return {'FINISHED'}


class LAS_OT_apply_grass_shader(bpy.types.Operator):
    bl_idname = 'las.apply_grass_shader'
    bl_label = 'Apply Grass Shader (Selected / Collection)'
    bl_description = 'Convert selected grass meshes (or active Grass Collection tufts) to optimized LAS Grass Shader with terrain tint & soft shadows'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings

        def _is_terrain_or_carrier(o):
            if o.get('las_fx_type') == 'GRASS' or o.modifiers.get(grass.GRASS_MOD_NAME):
                return True
            if 'terrain' in (o.name or '').lower():
                return True
            return any(m and 'terrain' in (m.name or '').lower() for m in o.data.materials)

        objs = [
            o for o in context.selected_objects
            if o.type == 'MESH' and o.data and not _is_terrain_or_carrier(o)
        ]
        # Fallback: apply to meshes in active Grass Collection (from active grass modifier or settings.grass_collection)
        if not objs:
            col = settings.grass_collection
            if col is None:
                active = context.active_object
                gobj = active if (active and active.type == 'MESH' and active.modifiers.get(grass.GRASS_MOD_NAME)) else None
                if gobj is None:
                    gobj = next((o for o in context.scene.objects if o.type == 'MESH' and o.modifiers.get(grass.GRASS_MOD_NAME)), None)
                if gobj is not None:
                    gmod = gobj.modifiers.get(grass.GRASS_MOD_NAME)
                    if gmod and gmod.node_group:
                        for item in gmod.node_group.interface.items_tree:
                            if item.item_type == 'SOCKET' and item.in_out == 'INPUT' and item.name == 'Grass Collection':
                                try:
                                    col = getattr(gmod.properties.inputs, item.identifier).value
                                except Exception:
                                    try:
                                        col = gmod[item.identifier]
                                    except Exception:
                                        pass
                                break
            if col is not None:
                objs = [o for o in col.all_objects if o.type == 'MESH' and o.data]

        if not objs:
            self.report({'WARNING'}, 'Select grass tuft mesh(es) or set a Grass Collection first')
            return {'CANCELLED'}
        cnt = 0
        seen = set()
        for o in objs:
            for mat in o.data.materials:
                if mat is not None and mat.name not in seen:
                    seen.add(mat.name)
                    grass.apply_grass_shader(
                        mat,
                        shadow_dist=settings.grass_shadow_distance,
                        shadow_opacity=settings.grass_shadow_opacity,
                        terrain_tint=settings.grass_terrain_tint,
                        translucent=settings.grass_translucent,
                        ambient_lift=settings.grass_ambient_lift,
                    )
                    cnt += 1
        self.report({'INFO'}, f'Applied LAS Grass Shader to {cnt} grass material(s)')
        return {'FINISHED'}


class LAS_OT_load_level_details_grass(bpy.types.Operator):
    bl_idname = 'las.load_level_details_grass'
    bl_label = 'Load Grass from level.details'
    bl_description = 'Import grass tufts and exact 1m sub-quadrant game placement from level.details (auto-detects terrain for Z-snap & color tinting)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        path = settings.grass_details_enum
        if not path or path == '__NONE__' or not os.path.isfile(path):
            self.report({'WARNING'}, 'No level.details selected. Check gamedata/levels.')
            return {'CANCELLED'}
        terrain_obj = context.active_object if (context.active_object and context.active_object.type == 'MESH' and not context.active_object.get('las_fx_type')) else None
        try:
            pts_obj, grass_col, n_tufts, n_pts, has_terr = grass.build_grass_from_level_details(
                context.scene,
                path,
                terrain_obj=terrain_obj,
                custom_collection=settings.grass_collection,
                density_scale=settings.grass_details_density,
                shadow_dist=settings.grass_shadow_distance,
                shadow_opacity=settings.grass_shadow_opacity,
                terrain_tint=settings.grass_terrain_tint,
                translucent=settings.grass_translucent,
                ambient_lift=settings.grass_ambient_lift,
            )
        except Exception as err:
            self.report({'ERROR'}, f'level.details grass load failed: {err}')
            return {'CANCELLED'}
        terr_note = ' + terrain tint' if has_terr else ' (no terrain in scene)'
        self.report({'INFO'}, f'Loaded {n_tufts} tuft species, {n_pts} grass points{terr_note} -> {pts_obj.name}')
        return {'FINISHED'}


class LAS_OT_setup_stalker_camera(bpy.types.Operator):
    bl_idname = 'las.setup_stalker_camera'
    bl_label = 'S.T.A.L.K.E.R. Camera & Clip (2500m)'
    bl_description = 'Configure active camera (or create one) with S.T.A.L.K.E.R. FOV (67.5 deg / 27mm) and 2500m clip distance, plus 3000m viewport clip'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        cam_obj = scene.camera
        created = False
        if cam_obj is None or cam_obj.type != 'CAMERA':
            cam_data = bpy.data.cameras.new('LAS_Stalker_Camera')
            cam_obj = bpy.data.objects.new('LAS_Stalker_Camera', cam_data)
            scene.collection.objects.link(cam_obj)
            cam_obj.location = (0.0, -8.0, 1.75)
            cam_obj.rotation_euler = (1.5707963, 0.0, 0.0)
            scene.camera = cam_obj
            created = True

        cam = cam_obj.data
        cam.sensor_width = 36.0
        cam.lens = 27.0  # ~67.5 deg horizontal FOV matching X-Ray Engine
        cam.clip_start = 0.1
        cam.clip_end = 2500.0

        vp_updated = 0
        wm = getattr(context, 'window_manager', None)
        if wm is not None:
            for win in wm.windows:
                scr = getattr(win, 'screen', None)
                if scr is None:
                    continue
                for area in scr.areas:
                    if area.type == 'VIEW_3D':
                        for space in area.spaces:
                            if space.type == 'VIEW_3D':
                                space.clip_start = 0.1
                                space.clip_end = 3000.0
                                vp_updated += 1

        action = 'Created' if created else 'Updated'
        self.report({'INFO'}, f'{action} {cam_obj.name} (27mm / 67.5° FOV, clip 2500m; {vp_updated} viewport(s) set to 3000m)')
        return {'FINISHED'}


class LAS_OT_convert_foliage_leaf_shading(bpy.types.Operator):
    bl_idname = 'las.convert_foliage_leaf_shading'
    bl_label = 'Foliage -> Leaf Shading'
    bl_description = 'Convert tree, bush, leaf & flora materials to translucent double-sided Leaf Shading'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        objs = list(context.selected_objects) if context.selected_objects else None
        count = shading_extras.convert_foliage_materials_to_leaf_shading(objects=objs)
        scope = 'selected objects' if objs else 'scene'
        self.report({'INFO'}, f'Converted {count} foliage material(s) to Leaf Shading ({scope})')
        return {'FINISHED'}


class LAS_OT_convert_water_shading(bpy.types.Operator):
    bl_idname = 'las.convert_water_shading'
    bl_label = 'Water -> Water Shading'
    bl_description = 'Convert X-Ray water materials to procedural Simple Water Shading'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        objs = list(context.selected_objects) if context.selected_objects else None
        count = shading_extras.convert_water_materials_to_water_shading(objects=objs)
        scope = 'selected objects' if objs else 'scene'
        self.report({'INFO'}, f'Converted {count} water material(s) to Simple Water Shading ({scope})')
        return {'FINISHED'}


# ==============================================================================
# Character Animation Studio Operators
# ==============================================================================

class LAS_OT_load_anim_list(bpy.types.Operator):
    bl_idname = 'las.load_anim_list'
    bl_label = 'Load Animations'
    bl_description = 'Index animations inside the selected .omf / .skls file'

    def execute(self, context):
        settings = context.scene.las_settings
        anim.scan_all_gamedata_omfs(force_refresh=True)
        count = rebuild_anim_list(settings, context)
        self.report({'INFO'}, f'Indexed {count} animation(s)')
        return {'FINISHED'}


class LAS_OT_open_custom_anim_file(bpy.types.Operator, bpy_extras.io_utils.ImportHelper):
    bl_idname = 'las.open_custom_anim_file'
    bl_label = 'Open .omf / .skls'
    bl_description = 'Open any .omf or .skls animation archive from disk in the LAS Animation Browser'

    filter_glob: bpy.props.StringProperty(default='*.omf;*.skls', options={'HIDDEN'})

    def invoke(self, context, event):
        folders = anim.get_meshes_folders()
        if folders and not self.filepath:
            self.filepath = os.path.join(folders[0], '')
        return super().invoke(context, event)

    def execute(self, context):
        if not os.path.isfile(self.filepath):
            self.report({'ERROR'}, 'File not found')
            return {'CANCELLED'}
        settings = context.scene.las_settings
        settings.anim_custom_file = self.filepath
        _get_omf_enum_items(settings, context)
        settings.anim_omf_enum = self.filepath
        count = rebuild_anim_list(settings, context)
        self.report({'INFO'}, f'Loaded {os.path.basename(self.filepath)} ({count} animations)')
        return {'FINISHED'}


class LAS_OT_apply_animation(bpy.types.Operator):
    bl_idname = 'las.apply_animation'
    bl_label = 'Apply Animation'
    bl_description = 'Import ONLY the selected animation and apply it directly to the character Armature'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a character Armature or its Mesh first')
            return {'CANCELLED'}

        if not settings.anim_items or not (0 <= settings.anim_items_index < len(settings.anim_items)):
            rebuild_anim_list(settings, context)
        if not settings.anim_items or not (0 <= settings.anim_items_index < len(settings.anim_items)):
            self.report({'WARNING'}, 'No animation selected in list')
            return {'CANCELLED'}

        omf_path = settings.anim_loaded_path or settings.anim_omf_enum
        anim_name = settings.anim_items[settings.anim_items_index].name
        try:
            act = anim.import_and_apply_animation(
                arm,
                omf_path,
                anim_name,
                scene=context.scene,
                set_frame_range=settings.anim_set_frame_range,
                reuse_existing=True,
            )
        except Exception as err:
            self.report({'ERROR'}, f'Cannot apply "{anim_name}": {err}')
            return {'CANCELLED'}

        if settings.anim_auto_fix_nla:
            anim.align_action_to_nla_end(arm, act)

        f0, f1 = act.frame_range
        self.report({'INFO'}, f'Applied "{act.name}" ({int(round(f1 - f0))}f) -> {arm.name}')
        return {'FINISHED'}


class LAS_OT_cycle_animation(bpy.types.Operator):
    bl_idname = 'las.cycle_animation'
    bl_label = 'Next / Prev Animation'
    bl_description = 'Switch to previous or next animation in the filtered list and apply to character'
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.IntProperty(default=1)

    def execute(self, context):
        settings = context.scene.las_settings
        if not settings.anim_items:
            rebuild_anim_list(settings, context)
        if not settings.anim_items:
            return {'CANCELLED'}

        new_idx = (settings.anim_items_index + self.direction) % len(settings.anim_items)
        prev_auto = settings.anim_auto_apply
        settings.anim_auto_apply = False
        try:
            settings.anim_items_index = new_idx
        finally:
            settings.anim_auto_apply = prev_auto

        return bpy.ops.las.apply_animation()


class LAS_OT_apply_loaded_action(bpy.types.Operator):
    bl_idname = 'las.apply_loaded_action'
    bl_label = 'Assign Action'
    bl_description = 'Assign an already-imported Action to the active character (with Blender 5 ActionSlot)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a character Armature or its Mesh first')
            return {'CANCELLED'}
        act_name = settings.anim_loaded_action_enum
        act = bpy.data.actions.get(act_name)
        if not act:
            return {'CANCELLED'}
        anim.assign_action_to_armature(
            arm,
            act,
            scene=context.scene,
            set_frame_range=settings.anim_set_frame_range,
        )
        if settings.anim_auto_fix_nla:
            anim.align_action_to_nla_end(arm, act)
        self.report({'INFO'}, f'Assigned "{act.name}" -> {arm.name}')
        return {'FINISHED'}


class LAS_OT_reset_pose(bpy.types.Operator):
    bl_idname = 'las.reset_pose'
    bl_label = 'Reset T-Pose'
    bl_description = 'Stop playback, clear active action, and reset character to rest pose'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a character Armature or its Mesh first')
            return {'CANCELLED'}
        try:
            if getattr(context, 'screen', None) and context.screen.is_animation_playing:
                bpy.ops.screen.animation_play()
        except Exception:
            pass
        anim.reset_armature_pose(arm)
        self.report({'INFO'}, f'Reset {arm.name} to T-Pose')
        return {'FINISHED'}


class LAS_OT_push_to_nla(bpy.types.Operator):
    bl_idname = 'las.push_to_nla'
    bl_label = 'Push to NLA'
    bl_description = 'Append the active animation as a strip onto the LAS Animations NLA track'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a character Armature or its Mesh first')
            return {'CANCELLED'}
        strip = anim.push_action_to_nla(arm, scene=context.scene)
        if strip is None:
            self.report({'WARNING'}, 'No active action on character to push to NLA')
            return {'CANCELLED'}
        extra = ''
        if settings.anim_auto_fix_nla:
            res = anim.fix_nla_euler_flips(arm, make_single_user=settings.anim_nla_single_user)
            if res['curves_shifted'] > 0:
                extra = f' | Fixed {res["curves_shifted"]} curve(s)'
        self.report({'INFO'}, f'Pushed "{strip.name}" to NLA (frames {int(strip.frame_start)}-{int(strip.frame_end)}){extra}')
        return {'FINISHED'}


class LAS_OT_fix_nla_euler_flips(bpy.types.Operator):
    bl_idname = 'las.fix_nla_euler_flips'
    bl_label = 'Fix NLA 360° Flips'
    bl_description = 'Unwrap +/-180 deg Euler jumps across NLA strips (Blend In / Out) so bones rotate along the shortest path'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = getattr(context, 'active_object', None)
        arm = anim.find_character_armature(obj) if obj else None
        if arm is None or not arm.animation_data or not arm.animation_data.nla_tracks:
            return False
        return any(len(tr.strips) > 0 for tr in arm.animation_data.nla_tracks)

    def execute(self, context):
        settings = context.scene.las_settings
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            return {'CANCELLED'}
        res = anim.fix_nla_euler_flips(arm, make_single_user=settings.anim_nla_single_user)
        self.report(
            {'INFO'},
            f'Выровнено экшнов: {res["actions"]}, сдвинуто кривых: {res["curves_shifted"]} (копий: {res["copies"]})',
        )
        return {'FINISHED'}


class LAS_OT_toggle_playback(bpy.types.Operator):
    bl_idname = 'las.toggle_playback'
    bl_label = 'Play / Pause'
    bl_description = 'Start or stop timeline animation playback'

    def execute(self, context):
        bpy.ops.screen.animation_play()
        return {'FINISHED'}


# ==============================================================================
# Gamedata Asset Importer, Bone Attach, and Batch Shading Operators
# ==============================================================================

class LAS_OT_refresh_models(bpy.types.Operator):
    bl_idname = 'las.refresh_models'
    bl_label = 'Refresh Models'
    bl_description = 'Rescan gamedata/meshes for .ogf and .object models'

    def execute(self, context):
        scope_all = _is_all_gamedatas_scope(context.scene.las_settings)
        entries = assets.scan_gamedata_models(force_refresh=True, include_all_gamedatas=scope_all)
        self.report({'INFO'}, f'Found {len(entries)} model(s) in gamedata/meshes')
        return {'FINISHED'}


class LAS_OT_import_gamedata_model(bpy.types.Operator):
    bl_idname = 'las.import_gamedata_model'
    bl_label = 'Import Model'
    bl_description = 'Import the selected .ogf or .object model from gamedata/meshes with STALKER Shading'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        path = settings.asset_model_enum
        if not path or path in ('__NONE__', '__SELECT__') or not os.path.isfile(path):
            self.report({'WARNING'}, 'Select a model from the list first')
            return {'CANCELLED'}
        try:
            objs = assets.import_gamedata_model(path, place_at_cursor=True)
        except Exception as err:
            self.report({'ERROR'}, f'Import failed: {err}')
            return {'CANCELLED'}
        self.report({'INFO'}, f'Imported {os.path.basename(path)} ({len(objs)} object(s))')
        return {'FINISHED'}


class LAS_OT_attach_to_bone(bpy.types.Operator):
    bl_idname = 'las.attach_to_bone'
    bl_label = 'Attach to Bone'
    bl_description = 'Attach active weapon/prop object to the chosen character bone (follows animations)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        prop_obj = context.active_object
        arm_obj = settings.attach_target_armature

        if arm_obj is None:
            for obj in context.selected_objects:
                if obj != prop_obj:
                    cand = anim.find_character_armature(obj)
                    if cand is not None:
                        arm_obj = cand
                        break

        if prop_obj is None or arm_obj is None:
            self.report({'WARNING'}, 'Select a weapon/prop and pick a target Character Armature')
            return {'CANCELLED'}

        root_prop = prop_obj
        while root_prop.parent is not None and root_prop.parent != arm_obj:
            root_prop = root_prop.parent

        bone_name = (settings.attach_bone_name or settings.attach_bone_preset).strip()
        try:
            assets.attach_object_to_bone(
                root_prop,
                arm_obj,
                bone_name,
                snap_to_bone=settings.attach_snap_to_bone,
            )
        except Exception as err:
            self.report({'ERROR'}, str(err))
            return {'CANCELLED'}

        self.report({'INFO'}, f'Attached "{root_prop.name}" -> {arm_obj.name} [{bone_name}]')
        return {'FINISHED'}


class LAS_OT_batch_gloss_remap(bpy.types.Operator):
    bl_idname = 'las.batch_gloss_remap'
    bl_label = 'Apply Gloss Remap'
    bl_description = 'Set Gloss remap type (1-14) on all Basic Shading materials of selected objects'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        objs = list(context.selected_objects)
        if not objs and context.active_object:
            objs = [context.active_object]
        cnt = assets.batch_update_stalker_shading(objs, gloss_remap=settings.batch_gloss_remap)
        self.report({'INFO'}, f'Updated Gloss Remap={settings.batch_gloss_remap} on {cnt} material(s)')
        return {'FINISHED'}


class LAS_OT_batch_toggle_detail(bpy.types.Operator):
    bl_idname = 'las.batch_toggle_detail'
    bl_label = 'Toggle Detail Maps'
    bl_description = 'Enable or disable Detail maps and Detail bump across selected objects'
    bl_options = {'REGISTER', 'UNDO'}

    enable: bpy.props.BoolProperty(default=True)

    def execute(self, context):
        objs = list(context.selected_objects)
        if not objs and context.active_object:
            objs = [context.active_object]
        cnt = assets.batch_update_stalker_shading(objs, use_detail=self.enable, use_detail_bump=self.enable)
        state = 'ON' if self.enable else 'OFF'
        self.report({'INFO'}, f'Detail maps {state} on {cnt} material(s)')
        return {'FINISHED'}


class LAS_OT_fix_non_color_bumps(bpy.types.Operator):
    bl_idname = 'las.fix_non_color_bumps'
    bl_label = 'Fix Non-Color Bumps'
    bl_description = 'Ensure all _bump / _bump# / normal images in the scene use Non-Color and Straight alpha'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        fixed = assets.fix_all_non_color_bumps()
        self.report({'INFO'}, f'Fixed {fixed} bump/normal image(s) to Non-Color + Straight')
        return {'FINISHED'}


# ==============================================================================
# Stalker IK Rig Operators
# ==============================================================================

class LAS_OT_create_ik_rig(bpy.types.Operator):
    bl_idname = 'las.create_ik_rig'
    bl_label = 'Build Stalker IK Rig (1-Click)'
    bl_description = 'Create non-destructive IK controls over bip01_* limbs & head without modifying original X-Ray bones'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a character Armature or its Mesh first')
            return {'CANCELLED'}
        try:
            res = ik_rig.create_stalker_ik_rig(arm, default_limb_influence=1.0, default_head_influence=1.0, auto_snap=True)
        except Exception as err:
            self.report({'ERROR'}, str(err))
            return {'CANCELLED'}
        head_txt = ' + Head' if res['has_head'] else ''
        eyes_txt = ' + Eyes' if res.get('has_eyes') else ''
        self.report({'INFO'}, f'Built Stalker IK Rig on {arm.name}: {len(res["limbs"])} limbs{head_txt}{eyes_txt}')
        return {'FINISHED'}


class LAS_OT_snap_ik_to_pose(bpy.types.Operator):
    bl_idname = 'las.snap_ik_to_pose'
    bl_label = 'Snap IK to Current Pose'
    bl_description = 'Align all IK hand, foot, pole, and LookAt controls onto the current animated pose (zero jump)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not ik_rig.has_ik_rig(arm):
            self.report({'WARNING'}, 'Select a character with an active LAS IK Rig')
            return {'CANCELLED'}
        try:
            cnt = ik_rig.snap_ik_to_current_pose(arm)
        except Exception as err:
            self.report({'ERROR'}, str(err))
            return {'CANCELLED'}
        self.report({'INFO'}, f'Snapped {cnt} IK limb chain(s) to current pose')
        return {'FINISHED'}


class LAS_OT_set_all_ik(bpy.types.Operator):
    bl_idname = 'las.set_all_ik'
    bl_label = 'Set All IK Influence'
    bl_description = 'Set all limb IK influences to 1.0 (Custom IK) or 0.0 (Original Animation FK)'
    bl_options = {'REGISTER', 'UNDO'}

    value: bpy.props.FloatProperty(default=1.0, min=0.0, max=1.0)

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not ik_rig.has_ik_rig(arm):
            self.report({'WARNING'}, 'Select a character with an active LAS IK Rig')
            return {'CANCELLED'}
        for key in ('pelvis', 'arm_l', 'arm_r', 'leg_l', 'leg_r', 'head', 'eyes'):
            ik_rig.set_limb_ik_influence(arm, key, self.value)
        mode_lbl = 'Custom IK (1.0)' if self.value >= 0.5 else 'Animation FK (0.0)'
        self.report({'INFO'}, f'Set all limbs to {mode_lbl}')
        return {'FINISHED'}


class LAS_OT_toggle_ik_visibility(bpy.types.Operator):
    bl_idname = 'las.toggle_ik_visibility'
    bl_label = 'Only IK Handles'
    bl_description = 'Hide original bip01_* stub bones so only clean color-coded IK handles remain visible'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not ik_rig.has_ik_rig(arm):
            return {'CANCELLED'}
        cur_only = ik_rig.is_only_ik_bones_visible(arm)
        ik_rig.set_only_ik_bones_visible(arm, only_ik=not cur_only)
        return {'FINISHED'}


class LAS_OT_enter_pose_mode(bpy.types.Operator):
    bl_idname = 'las.enter_pose_mode'
    bl_label = 'Pose Mode'
    bl_description = 'Switch active character Armature into Pose Mode to grab IK handles'

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            return {'CANCELLED'}
        if context.active_object and context.active_object != arm and context.active_object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        for o in context.view_layer.objects:
            o.select_set(False)
        arm.select_set(True)
        context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode='POSE')
        return {'FINISHED'}


class LAS_OT_remove_ik_rig(bpy.types.Operator):
    bl_idname = 'las.remove_ik_rig'
    bl_label = 'Remove IK Rig'
    bl_description = 'Remove all LAS IK bones, constraints, and collections while keeping original X-Ray skeleton intact'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            return {'CANCELLED'}
        removed = ik_rig.remove_stalker_ik_rig(arm)
        self.report({'INFO'}, f'Removed {removed} IK helper bone(s) from {arm.name}')
        return {'FINISHED'}


# ==============================================================================
# HUD Hands & IK Operators
# ==============================================================================

class LAS_OT_refresh_hud_hands(bpy.types.Operator):
    bl_idname = 'las.refresh_hud_hands'
    bl_label = 'Refresh HUD Hands'
    bl_description = 'Rescan gamedata/meshes for HUD hands models'

    def execute(self, context):
        scope_all = _is_all_gamedatas_scope(context.scene.las_settings)
        entries = hud_hands.scan_hud_hands(force_refresh=True, include_all_gamedatas=scope_all)
        self.report({'INFO'}, f'Found {len(entries)} HUD hands model(s)')
        return {'FINISHED'}


class LAS_OT_import_hud_hands(bpy.types.Operator):
    bl_idname = 'las.import_hud_hands'
    bl_label = 'Import HUD Hands'
    bl_description = 'Import selected HUD hands model at 3D cursor and optionally build IK + aligned fingers rig'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        path = settings.hud_hands_enum
        if not path or path == '__NONE__' or not os.path.isfile(path):
            self.report({'WARNING'}, 'No HUD hands model selected')
            return {'CANCELLED'}
        try:
            objs = assets.import_gamedata_model(path, place_at_cursor=True)
        except Exception as err:
            self.report({'ERROR'}, f'HUD hands import failed: {err}')
            return {'CANCELLED'}

        arm = next((o for o in objs if o.type == 'ARMATURE'), None)
        if settings.hud_auto_rig_on_import and arm is not None and hud_hands.is_hud_hands_armature(arm):
            try:
                res = hud_hands.create_hud_hands_ik_rig(arm, default_influence=1.0, auto_snap=True, hide_orig_bones=True)
                self.report(
                    {'INFO'},
                    f'Imported {os.path.basename(path)} + IK Rig ({len(res["arms"])} arms, {res["fingers"]} aligned finger bones)',
                )
                return {'FINISHED'}
            except Exception as err:
                self.report({'WARNING'}, f'Imported {os.path.basename(path)}, but IK failed: {err}')
                return {'FINISHED'}

        self.report({'INFO'}, f'Imported {os.path.basename(path)} ({len(objs)} object(s))')
        return {'FINISHED'}


class LAS_OT_create_hud_hands_ik(bpy.types.Operator):
    bl_idname = 'las.create_hud_hands_ik'
    bl_label = 'Build HUD Hands IK + Fingers'
    bl_description = 'Create 2-bone Arm IK + aligned finger curl controls (fixes crooked local axes on HUD hands)'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None:
            self.report({'WARNING'}, 'Select a HUD Hands Armature or Mesh first')
            return {'CANCELLED'}
        try:
            res = hud_hands.create_hud_hands_ik_rig(arm, default_influence=1.0, auto_snap=True, hide_orig_bones=True)
        except Exception as err:
            self.report({'ERROR'}, str(err))
            return {'CANCELLED'}
        self.report({'INFO'}, f'Built HUD IK Rig on {arm.name}: {len(res["arms"])} arms, {res["fingers"]} finger bones')
        return {'FINISHED'}


class LAS_OT_snap_hud_ik(bpy.types.Operator):
    bl_idname = 'las.snap_hud_ik'
    bl_label = 'Snap HUD IK to Pose'
    bl_description = 'Align HUD hand IK targets and elbow poles to the current animated pose'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not ik_rig.has_ik_rig(arm):
            self.report({'WARNING'}, 'Select HUD Hands with active IK Rig')
            return {'CANCELLED'}
        cnt = hud_hands.snap_hud_ik_to_pose(arm)
        self.report({'INFO'}, f'Snapped {cnt} HUD arm IK chain(s) to current pose')
        return {'FINISHED'}


class LAS_OT_set_all_hud_ik(bpy.types.Operator):
    bl_idname = 'las.set_all_hud_ik'
    bl_label = 'Set All HUD IK Influence'
    bl_description = 'Switch HUD Arms & Fingers between Custom IK (1.0) and Original Animation (0.0)'
    bl_options = {'REGISTER', 'UNDO'}

    value: bpy.props.FloatProperty(default=1.0, min=0.0, max=1.0)

    def execute(self, context):
        arm = anim.find_character_armature(context.active_object)
        if arm is None or not ik_rig.has_ik_rig(arm):
            return {'CANCELLED'}
        for key in ('hud_arm_l', 'hud_arm_r', 'fingers'):
            ik_rig.set_limb_ik_influence(arm, key, self.value)
        mode_lbl = 'Custom IK (1.0)' if self.value >= 0.5 else 'Animation FK (0.0)'
        self.report({'INFO'}, f'HUD Hands set to {mode_lbl}')
        return {'FINISHED'}


# ==============================================================================
# Level Performance Optimizer & Duplicate Material Merger Operators
# ==============================================================================

class LAS_OT_analyze_scene(bpy.types.Operator):
    bl_idname = 'las.analyze_scene'
    bl_label = 'Scan Scene Stats'
    bl_description = 'Analyze static level meshes, polygon count, and duplicate materials sharing the same texture'

    def execute(self, context):
        st = optimizer.analyze_scene_stats(context.scene)
        summary = (
            f'Static: {st["static_meshes"]}/{st["mesh_objects"]} | '
            f'Polys: {st["polygons"]:,} | '
            f'Dup Mats: {st["duplicate_materials"]}'
        )
        context.scene.las_settings.opt_stats_summary = summary
        self.report({'INFO'}, summary)
        return {'FINISHED'}


class LAS_OT_merge_duplicate_materials(bpy.types.Operator):
    bl_idname = 'las.merge_duplicate_materials'
    bl_label = 'Merge Duplicate Materials'
    bl_description = 'Find materials using the same diffuse texture, merge slots onto one canonical material, and delete duplicates'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        res = optimizer.merge_duplicate_materials(
            context,
            selected_only=settings.opt_selected_only,
            match_mode=settings.opt_mat_match_mode,
        )
        st = optimizer.analyze_scene_stats(context.scene)
        settings.opt_stats_summary = (
            f'Static: {st["static_meshes"]}/{st["mesh_objects"]} | '
            f'Polys: {st["polygons"]:,} | '
            f'Dup Mats: {st["duplicate_materials"]}'
        )
        self.report(
            {'INFO'},
            f'Merged {res["merged"]} duplicate material(s) ({res["before"]} -> {res["after"]}), '
            f'deleted {res["removed"]}, cleaned {res["slots_cleaned"]} slot(s)',
        )
        return {'FINISHED'}


class LAS_OT_merge_static_meshes(bpy.types.Operator):
    bl_idname = 'las.merge_static_meshes'
    bl_label = 'Batch-Join Static Meshes'
    bl_description = 'Join static level chunks by Material or Sector with live progress bar (ESC to cancel)'
    bl_options = {'REGISTER', 'UNDO'}

    _timer = None
    _gen = None
    _last_res = None

    def _set_ui_progress(self, context, active, frac=0.0, msg=''):
        wm = context.window_manager
        if active:
            try:
                wm.progress_update(int(max(0, min(100, round(frac * 100.0)))))
            except Exception:
                pass
            if context.workspace:
                try:
                    context.workspace.status_text_set(f'{msg}  [ESC to Cancel]')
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

        settings = context.scene.las_settings
        settings.task_active = bool(active)
        settings.task_progress = max(0.0, min(100.0, float(frac) * 100.0))
        settings.task_status = msg if active else ''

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

        settings = context.scene.las_settings
        try:
            st = optimizer.analyze_scene_stats(context.scene)
            settings.opt_stats_summary = (
                f'Static: {st["static_meshes"]}/{st["mesh_objects"]} | '
                f'Polys: {st["polygons"]:,} | '
                f'Dup Mats: {st["duplicate_materials"]}'
            )
        except Exception:
            pass

        if error_msg:
            self.report({'ERROR'}, error_msg)
            return {'CANCELLED'}
        if cancelled:
            self.report({'WARNING'}, 'Batch-Join cancelled by user (already-joined groups kept)')
            return {'CANCELLED'}
        if self._last_res:
            res = self._last_res
            self.report(
                {'INFO'},
                f'Batched static meshes: {res["objects_before"]} -> {res["objects_after"]} '
                f'({res["groups_merged"]} group(s), {res["mats_merged"]} dup mat(s) merged)',
            )
        return {'FINISHED'}

    def modal(self, context, event):
        if event.type == 'ESC':
            return self._finish_modal(context, cancelled=True)

        if event.type == 'TIMER':
            if self._gen is None:
                return self._finish_modal(context)
            try:
                frac, msg, res = next(self._gen)
                if res is not None:
                    self._last_res = res
                self._set_ui_progress(context, True, frac, msg)
            except StopIteration:
                return self._finish_modal(context)
            except Exception as err:
                return self._finish_modal(context, error_msg=f'Batch-Join failed: {err}')
            return {'RUNNING_MODAL'}

        return {'PASS_THROUGH'}

    def execute(self, context):
        settings = context.scene.las_settings
        if not bpy.app.background and context.window_manager and context.window:
            self._last_res = None
            self._gen = optimizer.merge_static_level_meshes_steps(
                context,
                mode=settings.opt_join_mode,
                selected_only=settings.opt_selected_only,
                merge_mats_first=True,
            )
            wm = context.window_manager
            wm.progress_begin(0, 100)
            self._set_ui_progress(context, True, 0.0, 'Starting Batch-Join...')
            self._timer = wm.event_timer_add(0.01, window=context.window)
            wm.modal_handler_add(self)
            return {'RUNNING_MODAL'}

        res = optimizer.merge_static_level_meshes(
            context,
            mode=settings.opt_join_mode,
            selected_only=settings.opt_selected_only,
            merge_mats_first=True,
        )
        st = optimizer.analyze_scene_stats(context.scene)
        settings.opt_stats_summary = (
            f'Static: {st["static_meshes"]}/{st["mesh_objects"]} | '
            f'Polys: {st["polygons"]:,} | '
            f'Dup Mats: {st["duplicate_materials"]}'
        )
        self.report(
            {'INFO'},
            f'Batched static meshes: {res["objects_before"]} -> {res["objects_after"]} '
            f'({res["groups_merged"]} group(s), {res["mats_merged"]} dup mat(s) merged)',
        )
        return {'FINISHED'}


class LAS_OT_toggle_perf_mode(bpy.types.Operator):
    bl_idname = 'las.toggle_perf_mode'
    bl_label = 'Toggle Fast Viewport'
    bl_description = 'Disable EEVEE Raytracing / Heavy Shadows / High TAA in viewport while preserving native GPU DDS textures'
    bl_options = {'REGISTER', 'UNDO'}

    enable: bpy.props.BoolProperty(default=True)

    def execute(self, context):
        settings = context.scene.las_settings
        res = optimizer.set_viewport_performance_mode(
            context.scene,
            enable=self.enable,
            disable_details=settings.opt_disable_details,
        )
        state = 'ON' if res['enabled'] else 'OFF (Full Quality)'
        self.report(
            {'INFO'},
            f'Fast Viewport {state}: {res["eevee_updated"]} EEVEE setting(s) updated',
        )
        return {'FINISHED'}


class LAS_OT_purge_orphans(bpy.types.Operator):
    bl_idname = 'las.purge_orphans'
    bl_label = 'Purge Orphaned Data'
    bl_description = 'Remove unused zero-user meshes, materials, node groups, images, lights, and actions from RAM'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        counts = optimizer.purge_unused_data()
        total = sum(counts.values())
        parts = [f'{k}:{v}' for k, v in counts.items() if v > 0]
        detail = ', '.join(parts) if parts else 'nothing to purge'
        self.report({'INFO'}, f'Purged {total} orphaned datablock(s) ({detail})')
        return {'FINISHED'}


class LAS_OT_merge_overlapping_lights(bpy.types.Operator):
    bl_idname = 'las.merge_overlapping_lights'
    bl_label = 'Merge Overlapping Lights'
    bl_description = 'Combine duplicate/overlapping level lights placed in the same spot into a single light'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        settings = context.scene.las_settings
        context.view_layer.update()
        res = optimizer.merge_overlapping_lights(
            context=context,
            distance=settings.opt_light_merge_distance,
            selected_only=settings.opt_selected_only,
        )
        self.report(
            {'INFO'},
            f'Merged {res["merged"]} overlapping light(s) ({res["before"]} -> {res["after"]}, {res["clusters"]} cluster(s))',
        )
        return {'FINISHED'}


class LAS_OT_remove_junk_collections(bpy.types.Operator):
    bl_idname = 'las.remove_junk_collections'
    bl_label = 'Delete LOD / Glows / Portals / CForms'
    bl_description = 'Delete technical level collections (LoD, Glows, Portals, CForm) and their objects/meshes from the scene'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        res = optimizer.remove_level_junk_collections()
        self.report(
            {'INFO'},
            f'Removed {res["collections"]} collection(s), {res["objects"]} object(s), {res["meshes"]} mesh(es)',
        )
        return {'FINISHED'}


class LAS_OT_full_level_optimize(bpy.types.Operator):
    bl_idname = 'las.full_level_optimize'
    bl_label = '1-Click Full Level Optimize'
    bl_description = 'Delete junk collections (LoD/Glows/Portals/CForm), merge overlapping lights, merge duplicate materials, batch-join static meshes, and purge orphans'
    bl_options = {'REGISTER', 'UNDO'}

    def invoke(self, context, event):
        settings = context.scene.las_settings
        junk = optimizer.remove_level_junk_collections()
        context.view_layer.update()
        lights = optimizer.merge_overlapping_lights(
            context=context,
            distance=settings.opt_light_merge_distance,
            selected_only=settings.opt_selected_only,
        )
        self.report(
            {'INFO'},
            f'Cleaned {junk["objects"]} junk obj(s), merged {lights["merged"]} light(s); starting Batch-Join...',
        )
        # Launch modal Batch-Join (which also auto-merges duplicate materials & purges orphans)
        return bpy.ops.las.merge_static_meshes('INVOKE_DEFAULT')

    def execute(self, context):
        settings = context.scene.las_settings
        junk = optimizer.remove_level_junk_collections()
        context.view_layer.update()
        lights = optimizer.merge_overlapping_lights(
            context=context,
            distance=settings.opt_light_merge_distance,
            selected_only=settings.opt_selected_only,
        )
        res = bpy.ops.las.merge_static_meshes('EXEC_DEFAULT')
        purged = optimizer.purge_unused_data()
        self.report(
            {'INFO'},
            f'Full Optimize: -{junk["objects"]} junk, -{lights["merged"]} lights, purged {sum(purged.values())} orphans',
        )
        return res


# ==============================================================================
# Camera Culling & Level Object Splitter Callbacks / Operators
# ==============================================================================

_UPDATING_CULL_PROP = False


def _run_culling_now(settings, scene):
    if scene is None:
        return None
    cam = scene.camera
    if cam is None or cam.type != 'CAMERA':
        settings.cull_stats_summary = 'No active Camera in scene!'
        return None
    res = culling.apply_camera_culling(
        scene,
        cam_obj=cam,
        margin=settings.cull_margin,
        max_distance=settings.cull_max_distance,
        cull_render=settings.cull_affect_render,
        keep_characters=settings.cull_keep_characters,
        keep_terrain=settings.cull_keep_terrain,
        cull_lights=settings.cull_lights,
    )
    if res is not None:
        total = max(1, res['visible'] + res['culled'])
        pct = int(round(100.0 * res['culled'] / total))
        settings.cull_stats_summary = f'Visible: {res["visible"]} | Culled: {res["culled"]} ({pct}%)'
        culling._LAST_CAM_SIG[scene.name] = culling._compute_cam_sig(scene, cam, settings)
    return res


def _on_cull_toggle_changed(self, context):
    global _UPDATING_CULL_PROP
    if _UPDATING_CULL_PROP:
        return
    scene = getattr(context, 'scene', None)
    if scene is None:
        return
    _UPDATING_CULL_PROP = True
    try:
        if self.cull_enabled:
            res = _run_culling_now(self, scene)
            if res is None:
                self.cull_enabled = False
        else:
            culling.restore_all_culled(scene)
            self.cull_stats_summary = ''
    finally:
        _UPDATING_CULL_PROP = False


def _on_cull_param_changed(self, context):
    if _UPDATING_CULL_PROP or not self.cull_enabled:
        return
    scene = getattr(context, 'scene', None)
    if scene is not None:
        _run_culling_now(self, scene)


class LAS_OT_cull_to_camera(bpy.types.Operator):
    bl_idname = 'las.cull_to_camera'
    bl_label = 'Cull to Camera Now'
    bl_description = 'Enable Camera Culling and hide all objects outside the active camera frustum'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        settings = scene.las_settings
        if scene.camera is None or scene.camera.type != 'CAMERA':
            self.report({'WARNING'}, 'No active Camera in scene. Create one first (e.g., via Fog & PostFX -> S.T.A.L.K.E.R. Camera).')
            return {'CANCELLED'}
        global _UPDATING_CULL_PROP
        _UPDATING_CULL_PROP = True
        try:
            settings.cull_enabled = True
            res = _run_culling_now(settings, scene)
        finally:
            _UPDATING_CULL_PROP = False
        if res is None:
            return {'CANCELLED'}
        self.report({'INFO'}, f'Camera Culling: {settings.cull_stats_summary}')
        return {'FINISHED'}


class LAS_OT_restore_culled(bpy.types.Operator):
    bl_idname = 'las.restore_culled'
    bl_label = 'Unhide All Culled'
    bl_description = 'Disable Camera Culling and restore visibility of all culled objects'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        settings = scene.las_settings
        global _UPDATING_CULL_PROP
        _UPDATING_CULL_PROP = True
        try:
            restored = culling.restore_all_culled(scene)
            settings.cull_enabled = False
            settings.cull_stats_summary = ''
        finally:
            _UPDATING_CULL_PROP = False
        self.report({'INFO'}, f'Camera Culling OFF: restored {restored} object(s)')
        return {'FINISHED'}


class LAS_OT_split_level_meshes(bpy.types.Operator):
    bl_idname = 'las.split_level_meshes'
    bl_label = 'Split Combined Objects & Fix Pivots'
    bl_description = 'Separate spatially disconnected props inside combined level meshes into individual objects with centered pivots (progressive with progress bar)'
    bl_options = {'REGISTER', 'UNDO'}

    _timer = None
    _gen = None
    _stats = None

    def _set_progress(self, context, active, frac=0.0, text_msg=''):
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

    def _finish_modal(self, context, cancelled=False):
        if self._timer is not None:
            try:
                context.window_manager.event_timer_remove(self._timer)
            except Exception:
                pass
            self._timer = None
        self._gen = None
        self._set_progress(context, False)
        context.view_layer.update()
        settings = context.scene.las_settings
        if settings.cull_enabled:
            _run_culling_now(settings, context.scene)
        if cancelled:
            self.report({'WARNING'}, 'Split & Fix Pivots cancelled')
            return {'CANCELLED'}
        st = self._stats or {}
        self.report(
            {'INFO'},
            f'Split {st.get("split_sources", 0)} combined mesh(es) (+{st.get("created", 0)} objects), fixed {st.get("pivots_fixed", 0)} pivot(s)',
        )
        return {'FINISHED'}

    def _make_gen(self, context):
        settings = context.scene.las_settings
        objs = list(context.selected_objects) if settings.split_selected_only else list(context.scene.objects)

        def _wrapper():
            gen = culling.split_and_fix_pivots_steps(
                objs,
                cluster_gap=settings.split_cluster_gap,
                pivot_mode=settings.split_pivot_mode,
                label_prefix='Splitting objects & pivots',
            )
            try:
                while True:
                    yield next(gen)
            except StopIteration as stop:
                self._stats = stop.value

        return _wrapper()

    def modal(self, context, event):
        if event.type == 'ESC':
            return self._finish_modal(context, cancelled=True)
        if event.type == 'TIMER':
            if self._gen is None:
                return self._finish_modal(context)
            try:
                frac, msg = next(self._gen)
                self._set_progress(context, True, frac, msg)
            except StopIteration:
                return self._finish_modal(context)
            except Exception as err:
                self._finish_modal(context, cancelled=True)
                self.report({'ERROR'}, f'Split failed: {err}')
                return {'CANCELLED'}
            return {'RUNNING_MODAL'}
        return {'PASS_THROUGH'}

    def invoke(self, context, event):
        if not bpy.app.background and context.window_manager and context.window:
            self._stats = None
            self._gen = self._make_gen(context)
            wm = context.window_manager
            wm.progress_begin(0, 100)
            self._set_progress(context, True, 0.0, 'Scanning meshes to split & center pivots...')
            self._timer = wm.event_timer_add(0.01, window=context.window)
            wm.modal_handler_add(self)
            return {'RUNNING_MODAL'}
        return self.execute(context)

    def execute(self, context):
        self._stats = None
        for _ in self._make_gen(context):
            pass
        context.view_layer.update()
        settings = context.scene.las_settings
        if settings.cull_enabled:
            _run_culling_now(settings, context.scene)
        st = self._stats or {}
        self.report(
            {'INFO'},
            f'Split {st.get("split_sources", 0)} combined mesh(es) (+{st.get("created", 0)} objects), fixed {st.get("pivots_fixed", 0)} pivot(s)',
        )
        return {'FINISHED'}


classes = (
    LASAnimListItem,
    LASSceneSettings,
    LAS_OT_setup_preset_skybox,
    LAS_OT_refresh_skyboxes,
    LAS_OT_apply_gamedata_skybox,
    LAS_OT_cycle_skybox,
    LAS_OT_import_custom_skybox,
    LAS_OT_apply_weather,
    LAS_OT_cycle_weather_time,
    LAS_OT_setup_fog,
    LAS_OT_spawn_particles,
    LAS_OT_sync_particles_to_fog,
    LAS_OT_refresh_grass_lists,
    LAS_OT_setup_grass_mask,
    LAS_OT_auto_mask_grass_terrain,
    LAS_OT_paint_grass_mask,
    LAS_OT_fill_grass_mask,
    LAS_OT_import_grass_tuft,
    LAS_OT_apply_grass_shader,
    LAS_OT_load_level_details_grass,
    LAS_OT_setup_stalker_camera,
    LAS_OT_convert_foliage_leaf_shading,
    LAS_OT_convert_water_shading,
    LAS_OT_load_anim_list,
    LAS_OT_open_custom_anim_file,
    LAS_OT_apply_animation,
    LAS_OT_cycle_animation,
    LAS_OT_apply_loaded_action,
    LAS_OT_reset_pose,
    LAS_OT_push_to_nla,
    LAS_OT_fix_nla_euler_flips,
    LAS_OT_toggle_playback,
    LAS_OT_refresh_models,
    LAS_OT_import_gamedata_model,
    LAS_OT_attach_to_bone,
    LAS_OT_batch_gloss_remap,
    LAS_OT_batch_toggle_detail,
    LAS_OT_fix_non_color_bumps,
    LAS_OT_create_ik_rig,
    LAS_OT_snap_ik_to_pose,
    LAS_OT_set_all_ik,
    LAS_OT_toggle_ik_visibility,
    LAS_OT_enter_pose_mode,
    LAS_OT_remove_ik_rig,
    LAS_OT_refresh_hud_hands,
    LAS_OT_import_hud_hands,
    LAS_OT_create_hud_hands_ik,
    LAS_OT_snap_hud_ik,
    LAS_OT_set_all_hud_ik,
    LAS_OT_analyze_scene,
    LAS_OT_merge_duplicate_materials,
    LAS_OT_merge_static_meshes,
    LAS_OT_toggle_perf_mode,
    LAS_OT_purge_orphans,
    LAS_OT_merge_overlapping_lights,
    LAS_OT_remove_junk_collections,
    LAS_OT_full_level_optimize,
    LAS_OT_cull_to_camera,
    LAS_OT_restore_culled,
    LAS_OT_split_level_meshes,
)


def register():
    utils.version.register_classes(classes)
    bpy.types.Scene.las_settings = bpy.props.PointerProperty(type=LASSceneSettings)


def unregister():
    if hasattr(bpy.types.Scene, 'las_settings'):
        del bpy.types.Scene.las_settings
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
