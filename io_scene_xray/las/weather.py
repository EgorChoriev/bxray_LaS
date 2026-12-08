# standart modules
import math
import os

# blender modules
import bpy
import mathutils

# addon modules
from . import fog
from . import skybox_dds
from . import world as las_world
from .. import utils


SUN_OBJ_NAME = 'LAS Sun'

# Cached weather list: (sig, [(abs_path, display_name), ...])
_WEATHER_FILES_CACHE = None
# Cached parsed weather file: { abs_path_lower: (mtime, [(section_name, params_dict), ...]) }
_WEATHER_DATA_CACHE = {}


def get_weather_folders(include_secondary=False):
    """Return existing gamedata weather config folders (CoP/CS/Anomaly + SoC)."""
    folders = []
    seen = set()

    def _add(p):
        if not p:
            return
        ap = os.path.abspath(p)
        k = ap.lower()
        if k not in seen and os.path.isdir(ap):
            seen.add(k)
            folders.append(ap)

    for _, gd, _ in utils.ie.get_gamedata_entries(include_secondary=include_secondary):
        _add(os.path.join(gd, 'configs', 'environment', 'weathers'))
        _add(os.path.join(gd, 'configs', 'environment', 'weather_effects'))
        _add(os.path.join(gd, 'config', 'weathers'))
        _add(os.path.join(gd, 'configs', 'weathers'))

    return folders


def scan_weather_files(force_refresh=False, include_all_gamedatas=False):
    """Scan gamedata weather .ltx files."""
    global _WEATHER_FILES_CACHE

    folders = get_weather_folders(include_secondary=include_all_gamedatas)
    if not folders:
        _WEATHER_FILES_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((f.lower(), int(os.path.getmtime(f))) for f in folders))
    if not force_refresh and _WEATHER_FILES_CACHE and _WEATHER_FILES_CACHE[0] == sig:
        return _WEATHER_FILES_CACHE[1]

    entries = []
    seen = set()
    for folder in folders:
        for fn in sorted(os.listdir(folder)):
            if not fn.lower().endswith('.ltx'):
                continue
            full = os.path.join(folder, fn)
            if not os.path.isfile(full):
                continue
            name = os.path.splitext(fn)[0]
            key = name.lower()
            if key in seen:
                continue
            sections = parse_weather_ltx(full)
            if not sections:
                continue
            seen.add(key)
            entries.append((full, name))

    entries.sort(key=lambda x: x[1].lower())
    _WEATHER_FILES_CACHE = (sig, entries)
    return entries


def _parse_floats(val_str):
    if not val_str:
        return None
    parts = [p.strip() for p in val_str.split(',') if p.strip()]
    out = []
    for p in parts:
        try:
            out.append(float(p))
        except ValueError:
            return None
    return out


def _parse_float(params, key, default=0.0):
    try:
        return float(params.get(key, default))
    except (TypeError, ValueError):
        return default


def _parse_rgb(params, key, default=(0.0, 0.0, 0.0)):
    vals = _parse_floats(params.get(key, ''))
    if vals and len(vals) >= 3:
        return (vals[0], vals[1], vals[2])
    return default


def parse_section_hour(section_name):
    """Parse '[HH:MM:SS]' section name into float hour in [0.0, 24.0), or None."""
    parts = section_name.strip().split(':')
    if len(parts) < 2:
        return None
    try:
        h = int(parts[0])
        m = int(parts[1])
        s = int(parts[2]) if len(parts) >= 3 else 0
        return (h % 24) + m / 60.0 + s / 3600.0
    except ValueError:
        return None


def parse_weather_ltx(filepath):
    """Parse a S.T.A.L.K.E.R. weather .ltx into ordered [(section_name, dict), ...]."""
    abs_path = os.path.abspath(filepath)
    key = abs_path.lower()
    try:
        mtime = int(os.path.getmtime(abs_path))
    except OSError:
        return []

    cached = _WEATHER_DATA_CACHE.get(key)
    if cached and cached[0] == mtime:
        return cached[1]

    text = None
    for enc in ('cp1251', 'utf-8', 'latin-1'):
        try:
            with open(abs_path, 'r', encoding=enc) as f:
                text = f.read()
            break
        except UnicodeDecodeError:
            continue
        except OSError:
            return []

    if not text:
        return []

    sections = []
    cur_name = None
    cur_params = None

    for raw_line in text.splitlines():
        line = raw_line
        for tok in (';', '//'):
            idx = line.find(tok)
            if idx != -1:
                line = line[:idx]
        line = line.strip()
        if not line:
            continue

        if line.startswith('['):
            end = line.find(']')
            if end != -1:
                if cur_name and cur_params and ('sky_texture' in cur_params or 'fog_color' in cur_params):
                    sections.append((cur_name, cur_params))
                cur_name = line[1:end].strip()
                cur_params = {}
            continue

        if cur_params is not None and '=' in line:
            k, v = line.split('=', 1)
            cur_params[k.strip().lower()] = v.strip()

    if cur_name and cur_params and ('sky_texture' in cur_params or 'fog_color' in cur_params):
        sections.append((cur_name, cur_params))

    _WEATHER_DATA_CACHE[key] = (mtime, sections)
    return sections


def _lerp(a, b, w):
    return a + (b - a) * w


def _lerp_rgb(c0, c1, w):
    return (
        c0[0] + (c1[0] - c0[0]) * w,
        c0[1] + (c1[1] - c0[1]) * w,
        c0[2] + (c1[2] - c0[2]) * w,
    )


def _lerp_angle_deg(a0, a1, w):
    diff = ((a1 - a0 + 180.0) % 360.0) - 180.0
    return a0 + diff * w


def interpolate_weather_at_hour(weather_filepath, hour_float):
    """Exact X-Ray Engine CEnvironment::Lerp between two bracketing hourly weather sections.

    Returns dict with interpolated fog/sky/sun parameters + both bracketing sky_textures & weight.
    """
    sections = parse_weather_ltx(weather_filepath)
    if not sections:
        raise ValueError(f'No valid weather sections in {weather_filepath}')

    timed = []
    for s_name, s_params in sections:
        h = parse_section_hour(s_name)
        if h is not None:
            timed.append((h, s_name, s_params))

    if not timed:
        # Non-hourly weather (e.g. indoor/surge with custom labels) -> pick first section
        s_name, p = sections[0]
        p0 = p1 = p
        name0 = name1 = s_name
        w = 0.0
    else:
        timed.sort(key=lambda x: x[0])
        t = float(hour_float) % 24.0

        # Find bracketing pair with wrap-around across midnight (23:00 -> 00:00)
        idx1 = 0
        for i, (h, _, _) in enumerate(timed):
            if h > t:
                idx1 = i
                break
        else:
            idx1 = 0

        idx0 = (idx1 - 1) % len(timed)
        h0, name0, p0 = timed[idx0]
        h1, name1, p1 = timed[idx1]

        span = (h1 - h0) % 24.0
        if span <= 1e-6:
            w = 0.0
        else:
            delta = (t - h0) % 24.0
            w = max(0.0, min(1.0, delta / span))

    return {
        'sec0': name0,
        'sec1': name1,
        'weight': w,
        'sky_texture_0': p0.get('sky_texture', ''),
        'sky_texture_1': p1.get('sky_texture', ''),
        'sky_rotation': _lerp_angle_deg(
            _parse_float(p0, 'sky_rotation', 0.0),
            _parse_float(p1, 'sky_rotation', 0.0),
            w,
        ),
        'sky_color': _lerp_rgb(
            _parse_rgb(p0, 'sky_color', (0.5, 0.5, 0.5)),
            _parse_rgb(p1, 'sky_color', (0.5, 0.5, 0.5)),
            w,
        ),
        'hemisphere_color': _lerp_rgb(
            _parse_rgb(p0, 'hemisphere_color', (0.3, 0.3, 0.3)),
            _parse_rgb(p1, 'hemisphere_color', (0.3, 0.3, 0.3)),
            w,
        ),
        'fog_color': _lerp_rgb(
            _parse_rgb(p0, 'fog_color', (0.2, 0.22, 0.25)),
            _parse_rgb(p1, 'fog_color', (0.2, 0.22, 0.25)),
            w,
        ),
        'fog_distance': _lerp(
            _parse_float(p0, 'fog_distance', 250.0),
            _parse_float(p1, 'fog_distance', 250.0),
            w,
        ),
        'fog_density': _lerp(
            _parse_float(p0, 'fog_density', 0.85),
            _parse_float(p1, 'fog_density', 0.85),
            w,
        ),
        'sun_altitude': _lerp(
            _parse_float(p0, 'sun_altitude', -45.0),
            _parse_float(p1, 'sun_altitude', -45.0),
            w,
        ),
        'sun_longitude': _lerp_angle_deg(
            _parse_float(p0, 'sun_longitude', 0.0),
            _parse_float(p1, 'sun_longitude', 0.0),
            w,
        ),
        'sun_color': _lerp_rgb(
            _parse_rgb(p0, 'sun_color', (0.0, 0.0, 0.0)),
            _parse_rgb(p1, 'sun_color', (0.0, 0.0, 0.0)),
            w,
        ),
    }


def _find_sky_dds(sky_tex_rel):
    if not sky_tex_rel:
        return None
    rel = sky_tex_rel.strip().replace('\\', os.sep).replace('/', os.sep)
    if not rel.lower().endswith('.dds'):
        rel = rel + '.dds'

    for base in utils.ie.get_all_tex_dirs():
        if not base:
            continue
        cand = os.path.abspath(os.path.join(base, rel))
        if os.path.isfile(cand):
            return cand
        cand2 = os.path.abspath(os.path.join(base, 'sky', os.path.basename(rel)))
        if os.path.isfile(cand2):
            return cand2
    return None


def _setup_sun_light(scene, altitude_deg, longitude_deg, sun_color_rgb):
    """Create or update directional LAS Sun lamp matching X-Ray weather sun direction & color."""
    sun_obj = bpy.data.objects.get(SUN_OBJ_NAME)
    if sun_obj is None or sun_obj.type != 'LIGHT':
        light_data = bpy.data.lights.new(name=SUN_OBJ_NAME, type='SUN')
        sun_obj = bpy.data.objects.new(name=SUN_OBJ_NAME, object_data=light_data)
        scene.collection.objects.link(sun_obj)
    elif sun_obj.name not in scene.collection.objects:
        try:
            scene.collection.objects.link(sun_obj)
        except RuntimeError:
            pass

    light = sun_obj.data
    light.type = 'SUN'
    light.angle = math.radians(4.2)

    r, g, b = sun_color_rgb
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b

    # In X-Ray Engine CoP/CS, sun_altitude is negative (ray direction pointing down,
    # e.g. -69 deg = high noon), while SoC uses positive values. Night/off is sun_color == 0.
    if lum <= 0.005:
        light.energy = 0.0
        light.color = (1.0, 1.0, 1.0)
        return sun_obj

    elev_deg = abs(altitude_deg)
    if elev_deg < 2.0:
        elev_deg = 15.0

    max_c = max(r, g, b, 1e-4)
    light.color = (min(1.0, r / max_c), min(1.0, g / max_c), min(1.0, b / max_c))
    light.energy = max(0.2, min(8.0, lum * 4.0))

    alt_rad = math.radians(max(2.0, min(88.0, elev_deg)))
    lon_rad = math.radians(longitude_deg)
    sun_dir_to_sky = mathutils.Vector((
        math.cos(alt_rad) * math.sin(lon_rad),
        math.cos(alt_rad) * math.cos(lon_rad),
        math.sin(alt_rad),
    )).normalized()
    rot_quat = sun_dir_to_sky.to_track_quat('Z', 'Y')
    sun_obj.rotation_euler = rot_quat.to_euler()
    sun_obj.location = (0.0, 0.0, 20.0)
    return sun_obj


def apply_interpolated_weather(
    scene,
    view_layer,
    weather_filepath,
    hour_float,
    apply_sky=True,
    apply_fog=True,
    apply_sun=True,
    fog_mode='XRAY_EXACT',
    use_sky_for_lighting=True,
    projection='AUTO',
):
    """Apply smoothly blended X-Ray weather at fractional time (0.0 - 24.0)."""
    state = interpolate_weather_at_hour(weather_filepath, hour_float)
    summary = []

    # 1. Dual-skybox World blending (exact sky2.ps lerp(s_sky0, s_sky1, w))
    if apply_sky:
        dds0 = _find_sky_dds(state['sky_texture_0'])
        dds1 = _find_sky_dds(state['sky_texture_1'])
        img0 = (
            skybox_dds.get_or_convert_skybox_image(dds0, projection=projection)
            if (dds0 and skybox_dds.is_supported_skybox_dds(dds0))
            else None
        )
        img1 = (
            skybox_dds.get_or_convert_skybox_image(dds1, projection=projection)
            if (dds1 and skybox_dds.is_supported_skybox_dds(dds1))
            else img0
        )
        if img0 is None and img1 is not None:
            img0 = img1

        w_blend = state['weight'] if (img0 and img1 and img0 != img1) else 0.0
        _, wnodes = las_world.setup_las_world(
            scene,
            skybox_image=img0,
            skybox_image_next=img1,
            blend_factor=w_blend,
            use_for_lighting=use_sky_for_lighting,
            use_preset=(img0 is None),
        )
        if dds0:
            if w_blend > 0.01 and dds1 and dds1 != dds0:
                summary.append(f'{os.path.basename(dds0)}→{os.path.basename(dds1)} ({int(w_blend * 100)}%)')
            else:
                summary.append(os.path.basename(dds0))

        sky_rot_rad = math.radians(state['sky_rotation'])
        if wnodes:
            if wnodes.get('sky_map'):
                wnodes['sky_map'].inputs['Rotation'].default_value[2] = sky_rot_rad
                wnodes['sky_map'].inputs['Location'].default_value[2] = 0.0
            if wnodes.get('ibl_map'):
                wnodes['ibl_map'].inputs['Rotation'].default_value[2] = sky_rot_rad
                wnodes['ibl_map'].inputs['Location'].default_value[2] = 0.0

            sr, sg, sb = state['sky_color']
            sky_lum = 0.2126 * sr + 0.7152 * sg + 0.0722 * sb
            if wnodes.get('sky_bg'):
                wnodes['sky_bg'].inputs['Strength'].default_value = max(0.15, min(2.5, sky_lum * 1.4))
            if wnodes.get('ibl_bg_main'):
                wnodes['ibl_bg_main'].inputs['Strength'].default_value = max(0.1, min(3.0, sky_lum * 1.8))

            hr, hg, hb = state['hemisphere_color']
            max_h = max(hr, hg, hb, 1e-4)
            if wnodes.get('ibl_tint'):
                wnodes['ibl_tint'].inputs[7].default_value = (
                    min(1.0, hr / max_h),
                    min(1.0, hg / max_h),
                    min(1.0, hb / max_h),
                    1.0,
                )

    # 2. Classic LAS Fog + Mist Pass synced to weather fog_color & distance
    if apply_fog:
        _, fog_node, _ = fog.find_las_fog_nodes(scene)
        if fog_node is None or fog.is_xray_exact_fog_node(fog_node):
            _, fog_node, _ = fog.setup_scene_fog(scene, view_layer)
        elif view_layer:
            view_layer.use_pass_mist = True

        fog.apply_fog_color(fog_node, state['fog_color'])

        fog_dist = max(10.0, state['fog_distance'])
        fog_dens = max(0.05, min(0.99, state['fog_density']))
        fog_near = (1.0 - fog_dens) * 0.85 * fog_dist
        fog_far = 0.99 * fog_dist

        if scene.world and hasattr(scene.world, 'mist_settings'):
            ms = scene.world.mist_settings
            ms.start = 0.0
            ms.depth = max(10.0, fog_far)
            ms.falloff = 'LINEAR'
        summary.append(f'Fog 0..{int(fog_far)}m (Linear)')

    # 3. Directional Sun Lamp
    if apply_sun:
        sun_obj = _setup_sun_light(scene, state['sun_altitude'], state['sun_longitude'], state['sun_color'])
        if sun_obj.data.energy > 0.0:
            summary.append(f'Sun {abs(state["sun_altitude"]):.0f}°')
        else:
            summary.append('Night')

    return summary, state


def apply_weather_preset(
    scene,
    view_layer,
    weather_filepath,
    section_name,
    apply_sky=True,
    apply_fog=True,
    apply_sun=True,
    fog_mode='XRAY_EXACT',
    use_sky_for_lighting=True,
    projection='AUTO',
):
    """Apply a specific named section from a weather .ltx."""
    h = parse_section_hour(section_name)
    if h is not None:
        summary, _ = apply_interpolated_weather(
            scene,
            view_layer,
            weather_filepath,
            h,
            apply_sky=apply_sky,
            apply_fog=apply_fog,
            apply_sun=apply_sun,
            fog_mode=fog_mode,
            use_sky_for_lighting=use_sky_for_lighting,
            projection=projection,
        )
        return summary

    # Fallback for non-hourly named section (e.g. indoor)
    sections = parse_weather_ltx(weather_filepath)
    params = next((p for n, p in sections if n == section_name), None)
    if params is None:
        raise KeyError(f'Weather section "{section_name}" not found')

    summary, _ = apply_interpolated_weather(
        scene,
        view_layer,
        weather_filepath,
        0.0,
        apply_sky=apply_sky,
        apply_fog=apply_fog,
        apply_sun=apply_sun,
        fog_mode=fog_mode,
        use_sky_for_lighting=use_sky_for_lighting,
        projection=projection,
    )
    return summary
