# standart modules
import os
import struct
import re

# blender modules
import bpy

# addon modules
from . import compat
from .. import formats
from .. import rw
from .. import utils


# Cached parsed textures.ltx: { abs_path_lower: (mtime, {'spec': {...}, 'assoc': {...}}) }
_TEXTURES_LTX_CACHE = {}

_RE_BUMP_MODE = re.compile(r'bump_mode\s*\[\s*([^\]]+)\s*\]', re.IGNORECASE)


def _norm_key(relpath):
    """Normalize X-Ray relative texture path to lowercase backslash key without extension."""
    if not relpath:
        return ''
    key = relpath.strip().replace('/', '\\').lower()
    if key.endswith('.dds') or key.endswith('.tga') or key.endswith('.thm'):
        key = os.path.splitext(key)[0]
    while key.startswith('\\'):
        key = key[1:]
    return key


def _parse_textures_ltx(ltx_path):
    """Parse S.T.A.L.K.E.R. textures.ltx ([specification] and [association]) with mtime cache."""
    abs_path = os.path.abspath(ltx_path)
    cache_key = abs_path.lower()
    try:
        mtime = os.path.getmtime(abs_path)
    except OSError:
        return None

    cached = _TEXTURES_LTX_CACHE.get(cache_key)
    if cached and cached[0] == mtime:
        return cached[1]

    raw_text = None
    for enc in ('cp1251', 'utf-8', 'latin-1'):
        try:
            with open(abs_path, 'r', encoding=enc) as f:
                raw_text = f.read()
            break
        except UnicodeDecodeError:
            continue
        except OSError:
            return None

    if raw_text is None:
        return None

    spec = {}
    assoc = {}
    current_section = None

    for raw_line in raw_text.splitlines():
        # Strip comments (; or //)
        line = raw_line
        for comment_tok in (';', '//'):
            idx = line.find(comment_tok)
            if idx != -1:
                line = line[:idx]
        line = line.strip()
        if not line:
            continue

        if line.startswith('['):
            end_br = line.find(']')
            if end_br != -1:
                current_section = line[1:end_br].strip().lower()
            continue

        if current_section not in ('specification', 'association'):
            continue

        if '=' not in line:
            continue

        key_part, val_part = line.split('=', 1)
        tex_key = _norm_key(key_part)
        val_str = val_part.strip()
        if not tex_key or not val_str:
            continue

        if current_section == 'specification':
            m = _RE_BUMP_MODE.search(val_str)
            if m:
                mode_val = m.group(1).strip()
                mode_low = mode_val.lower()
                if mode_low == 'none':
                    spec[tex_key] = ('NONE', None)
                elif mode_low.startswith('use:') or mode_low.startswith('use_parallax:'):
                    bump_rel = mode_val.split(':', 1)[1].strip()
                    spec[tex_key] = ('USE', _norm_key(bump_rel))
                elif mode_low in ('use', 'use_parallax'):
                    spec[tex_key] = ('USE', tex_key + '_bump')

        elif current_section == 'association':
            parts = [p.strip() for p in val_str.split(',')]
            if parts and parts[0]:
                det_rel = _norm_key(parts[0])
                det_scale = 1.0
                if len(parts) >= 2:
                    try:
                        det_scale = float(parts[1])
                    except ValueError:
                        det_scale = 1.0
                if det_scale <= 0.0:
                    det_scale = 1.0
                assoc[tex_key] = (det_rel, det_scale)

    parsed = {'spec': spec, 'assoc': assoc}
    _TEXTURES_LTX_CACHE[cache_key] = (mtime, parsed)
    return parsed


def _collect_tex_dirs(context):
    """Collect texture search directories in exact X-Ray priority order (mod > base)."""
    dirs = []
    seen = set()

    def _add(folder):
        if not folder:
            return
        norm = os.path.abspath(folder)
        key = norm.lower()
        if key not in seen and os.path.isdir(norm):
            seen.add(key)
            dirs.append(norm)

    if context is not None:
        _add(getattr(context, 'level_path', None))
        level_name = getattr(context, 'level_name', None)
        if level_name:
            for lvl_root in (
                getattr(context, 'lvl_mod_folder', None),
                getattr(context, 'lvl_folder', None),
            ):
                if lvl_root:
                    _add(os.path.join(lvl_root, level_name))
        _add(getattr(context, 'tex_mod_dir', None) or getattr(context, 'tex_mod_folder', None))
        _add(getattr(context, 'tex_dir', None) or getattr(context, 'tex_folder', None))
        for extra_td in utils.ie.get_all_tex_dirs():
            _add(extra_td)
    else:
        for td in utils.ie.get_all_tex_dirs():
            _add(td)

    return dirs


def _find_file_in_dirs(tex_dirs, rel_no_ext, ext, extra_dir=None):
    """Find an existing file across texture folders (returns absolute path or None)."""
    if not rel_no_ext:
        return None
    rel_os = rel_no_ext.replace('\\', os.sep).replace('/', os.sep)
    if not rel_os.lower().endswith(ext.lower()):
        rel_os = rel_os + ext

    search_dirs = list(tex_dirs)
    if extra_dir:
        search_dirs.insert(0, extra_dir)

    for folder in search_dirs:
        if not folder:
            continue
        candidate = os.path.abspath(os.path.join(folder, rel_os))
        if os.path.isfile(candidate):
            return candidate
    return None


def _resolve_single_texture_meta(tex_dirs, rel_tex, diff_abs_path=None):
    """Resolve bump_mode, bump_name, detail_name, detail_scale for a single texture."""
    tex_key = _norm_key(rel_tex)
    bump_mode = 'UNKNOWN'
    bump_name = None
    detail_name = None
    detail_scale = 1.0

    # 1. Try .thm file (next to diff image first, then in texture folders)
    thm_path = None
    if diff_abs_path:
        cand = os.path.splitext(diff_abs_path)[0] + os.extsep + 'thm'
        if os.path.isfile(cand):
            thm_path = cand
    if not thm_path and tex_key:
        thm_path = _find_file_in_dirs(tex_dirs, tex_key, os.extsep + 'thm')

    if thm_path:
        try:
            thm_data = rw.utils.read_file(thm_path)
            params = formats.thm.read.get_texture_params(thm_data)
        except Exception:
            params = None

        if params:
            thm_bm = params.get('bump_mode')
            thm_bname = params.get('bump_name')
            if thm_bm == formats.thm.read.BUMP_MODE_NONE:
                bump_mode = 'NONE'
            elif thm_bm in (
                formats.thm.read.BUMP_MODE_USE,
                formats.thm.read.BUMP_MODE_USE_PARALLAX,
            ) and thm_bname:
                bump_mode = 'USE'
                bump_name = _norm_key(thm_bname)
            elif thm_bname:
                bump_mode = 'USE'
                bump_name = _norm_key(thm_bname)

            if params.get('detail_name'):
                detail_name = _norm_key(params['detail_name'])
                detail_scale = params.get('detail_scale', 1.0) or 1.0

    # 2. Fallback to textures.ltx (mod folder first, then base textures folder)
    if tex_key and (bump_mode == 'UNKNOWN' or detail_name is None):
        for folder in tex_dirs:
            ltx_path = os.path.join(folder, 'textures.ltx')
            if not os.path.isfile(ltx_path):
                continue
            ltx = _parse_textures_ltx(ltx_path)
            if not ltx:
                continue

            if bump_mode == 'UNKNOWN' and tex_key in ltx['spec']:
                spec_mode, spec_bump = ltx['spec'][tex_key]
                bump_mode = spec_mode
                bump_name = spec_bump

            if detail_name is None and tex_key in ltx['assoc']:
                detail_name, detail_scale = ltx['assoc'][tex_key]

            if bump_mode != 'UNKNOWN' and detail_name is not None:
                break

    # 3. Filesystem fallback for <tex>_bump.dds (only if bump wasn't explicitly disabled)
    bump_path = None
    bump_sharp_path = None

    if bump_mode == 'USE' and bump_name:
        bump_path = _find_file_in_dirs(tex_dirs, bump_name, '.dds')
        bump_sharp_path = _find_file_in_dirs(tex_dirs, bump_name + '#', '.dds')
        # Also try sibling to diffuse file if relative lookup missed
        if not bump_path and diff_abs_path:
            base_no_ext = os.path.splitext(diff_abs_path)[0]
            cand_b = base_no_ext + '_bump.dds'
            cand_bs = base_no_ext + '_bump#.dds'
            if os.path.isfile(cand_b):
                bump_path = cand_b
            if os.path.isfile(cand_bs):
                bump_sharp_path = cand_bs
    elif bump_mode == 'UNKNOWN':
        # Check sibling to diffuse first, then texture dirs
        if diff_abs_path:
            base_no_ext = os.path.splitext(diff_abs_path)[0]
            cand_b = base_no_ext + '_bump.dds'
            if os.path.isfile(cand_b):
                bump_path = cand_b
                cand_bs = base_no_ext + '_bump#.dds'
                if os.path.isfile(cand_bs):
                    bump_sharp_path = cand_bs
        if not bump_path and tex_key:
            fallback_name = tex_key + '_bump'
            bump_path = _find_file_in_dirs(tex_dirs, fallback_name, '.dds')
            if bump_path:
                bump_sharp_path = _find_file_in_dirs(tex_dirs, fallback_name + '#', '.dds')
        if bump_path:
            bump_mode = 'USE'

    return {
        'bump_mode': bump_mode,
        'bump_name': bump_name,
        'bump_path': bump_path,
        'bump_sharp_path': bump_sharp_path,
        'detail_name': detail_name,
        'detail_scale': detail_scale,
    }


def resolve_texture_maps(context, rel_tex, diff_img=None, load_detail=True):
    """Resolve base bump/bump# and detail + detail bump/bump# file paths for a texture."""
    tex_dirs = _collect_tex_dirs(context)

    diff_abs_path = None
    if diff_img and getattr(diff_img, 'filepath', ''):
        cand = bpy.path.abspath(diff_img.filepath)
        if os.path.isfile(cand):
            diff_abs_path = cand
            # If rel_tex wasn't provided, infer relative path from tex_dirs
            if not rel_tex:
                cand_low = os.path.abspath(cand).lower()
                for folder in tex_dirs:
                    prefix = os.path.abspath(folder).lower().rstrip(os.sep) + os.sep
                    if cand_low.startswith(prefix):
                        rel_tex = cand[len(prefix):]
                        break

    base_meta = _resolve_single_texture_meta(tex_dirs, rel_tex, diff_abs_path=diff_abs_path)

    result = {
        'bump_mode': base_meta['bump_mode'],
        'bump_path': base_meta['bump_path'],
        'bump_sharp_path': base_meta['bump_sharp_path'],
        'detail_path': None,
        'detail_scale': base_meta['detail_scale'],
        'detail_bump_path': None,
        'detail_bump_sharp_path': None,
    }

    if load_detail and base_meta['detail_name']:
        detail_path = _find_file_in_dirs(tex_dirs, base_meta['detail_name'], '.dds')
        if detail_path:
            result['detail_path'] = detail_path
            det_meta = _resolve_single_texture_meta(
                tex_dirs,
                base_meta['detail_name'],
                diff_abs_path=detail_path,
            )
            result['detail_bump_path'] = det_meta['bump_path']
            result['detail_bump_sharp_path'] = det_meta['bump_sharp_path']

    return result


def load_existing_image(abs_path, colorspace='Non-Color', alpha_mode='STRAIGHT'):
    """Load an existing image from disk (reusing bpy.data.images) with explicit colorspace & alpha_mode."""
    if not abs_path or not os.path.isfile(abs_path):
        return None

    bpy_img = utils.tex.search_image_by_tex_path(abs_path)
    if not bpy_img:
        bpy_img = utils.tex.load_image_by_tex_path(abs_path)
    if not bpy_img:
        return None

    compat.set_colorspace(bpy_img, colorspace)
    compat.set_alpha_mode(bpy_img, alpha_mode)
    return bpy_img


# ==============================================================================
# X-Ray shaders.xr BmmD Terrain Shader Parser (R, G, B, A detail layers)
# ==============================================================================

_SHADERS_XR_CACHE = {}  # { abs_path_lower: (mtime, { shader_name_lower: dict }) }


def _find_shaders_xr_paths(context=None):
    """Return candidate paths to gamedata/shaders.xr."""
    cands = []
    seen = set()

    def _add_root(root):
        if not root:
            return
        p = os.path.abspath(os.path.join(root, 'shaders.xr'))
        k = p.lower()
        if k not in seen and os.path.isfile(p):
            seen.add(k)
            cands.append(p)

    try:
        pref = utils.version.get_preferences()
        use_fb = bool(getattr(pref, 'use_multi_gamedata_fallback', True)) if pref else True
        for _, gd_root, _ in utils.ie.get_gamedata_entries(include_secondary=use_fb):
            _add_root(gd_root)
    except Exception:
        pass

    for td in _collect_tex_dirs(context):
        _add_root(os.path.dirname(os.path.abspath(td).rstrip(os.sep)))

    if context is not None:
        lvl_path = getattr(context, 'level_path', None)
        if lvl_path:
            # gamedata/levels/<level> -> gamedata
            _add_root(os.path.dirname(os.path.dirname(os.path.abspath(lvl_path).rstrip(os.sep))))

    return cands


def _read_cstr(buf, offset, max_len=64):
    if offset < 0 or offset >= len(buf):
        return ''
    raw = buf[offset:offset + max_len].split(b'\x00', 1)[0]
    s = raw.decode('cp1251', errors='ignore').strip()
    if not s or s.startswith('$'):
        return ''
    return s


def _parse_shaders_xr_bmmd(filepath):
    """Parse all CBlender_BmmD terrain shaders from an X-Ray shaders.xr binary."""
    abs_path = os.path.abspath(filepath)
    key = abs_path.lower()
    try:
        mtime = int(os.path.getmtime(abs_path))
    except OSError:
        return {}

    cached = _SHADERS_XR_CACHE.get(key)
    if cached and cached[0] == mtime:
        return cached[1]

    try:
        with open(abs_path, 'rb') as f:
            data = f.read()
    except OSError:
        return {}

    # Top-level chunks: chunk 2 holds compiled blenders
    pos = 0
    bdata = None
    while pos + 8 <= len(data):
        cid, csize = struct.unpack_from('<II', data, pos)
        pos += 8
        if cid == 2:
            bdata = data[pos:pos + csize]
            break
        pos += csize

    result = {}
    if not bdata:
        _SHADERS_XR_CACHE[key] = (mtime, result)
        return result

    p = 0
    while p + 8 <= len(bdata):
        _, csize = struct.unpack_from('<II', bdata, p)
        p += 8
        sub = bdata[p:p + csize]
        p += csize
        if len(sub) < 174:
            continue
        clsid = sub[:8]
        # CBlender_BmmD CLSID is 'LM_BmmD ' / 'BmmDold ' (reversed in little-endian: b' dloDmmB')
        if b'BmmD' not in clsid and b'DmmB' not in clsid:
            continue

        sh_name = sub[8:136].split(b'\x00', 1)[0].decode('cp1251', errors='ignore').strip()
        if not sh_name:
            continue

        rest = sub[174:]
        detail_base = _read_cstr(rest, 254, 64)
        tex_r = _read_cstr(rest, 405, 64)
        tex_g = _read_cstr(rest, 478, 64)
        tex_b = _read_cstr(rest, 551, 64)
        tex_a = _read_cstr(rest, 624, 64)

        if any((tex_r, tex_g, tex_b, tex_a)):
            result[sh_name.lower().replace('/', '\\')] = {
                'shader': sh_name,
                'detail_base': detail_base,
                'r': tex_r,
                'g': tex_g,
                'b': tex_b,
                'a': tex_a,
            }

    _SHADERS_XR_CACHE[key] = (mtime, result)
    return result


def get_terrain_shader_info(engine_shader, context=None):
    """Look up R/G/B/A terrain detail textures for `engine_shader` from gamedata/shaders.xr."""
    if not engine_shader:
        return None
    norm = engine_shader.strip().lower().replace('/', '\\')
    for xr_path in _find_shaders_xr_paths(context):
        table = _parse_shaders_xr_bmmd(xr_path)
        info = table.get(norm)
        if info is not None:
            return info
    return None


def resolve_terrain_maps(context, rel_tex, engine_shader=None, diff_img=None):
    """Resolve terrain mask (_mask.dds) and all 4 R/G/B/A detail textures + bumps from shaders.xr.

    Returns a dict if this material is a multi-layer X-Ray terrain, else None.
    """
    sh_info = get_terrain_shader_info(engine_shader, context=context)
    tex_dirs = _collect_tex_dirs(context)

    tex_key = os.path.splitext(rel_tex.strip().replace('/', '\\'))[0].lower() if rel_tex else ''
    is_terrain_name = tex_key.startswith('terrain\\') or '\\terrain_' in tex_key or tex_key.startswith('terrain_')

    if sh_info is None and not is_terrain_name:
        return None

    # Locate terrain_<level>_mask.dds
    mask_path = None
    if tex_key:
        mask_path = _find_file_in_dirs(tex_dirs, tex_key + '_mask', '.dds')
        if not mask_path:
            # Also try textures/terrain/<basename>_mask.dds
            base_name = os.path.basename(tex_key)
            mask_path = _find_file_in_dirs(tex_dirs, os.path.join('terrain', base_name + '_mask'), '.dds')

    if not mask_path and diff_img and getattr(diff_img, 'filepath', ''):
        diff_abs = bpy.path.abspath(diff_img.filepath)
        cand = os.path.splitext(diff_abs)[0] + '_mask.dds'
        if os.path.isfile(cand):
            mask_path = cand

    if sh_info is None and not mask_path:
        return None

    # Resolve R, G, B, A channel detail textures + bump + bump#
    default_slots = {
        'r': 'detail\\detail_grnd_grass',
        'g': 'detail\\detail_grnd_asphalt',
        'b': 'detail\\detail_grnd_earth',
        'a': 'detail\\detail_grnd_plates',
    }
    channels = {}
    for ch in ('r', 'g', 'b', 'a'):
        det_rel = (sh_info.get(ch) if sh_info else '') or default_slots[ch]
        det_path = _find_file_in_dirs(tex_dirs, det_rel, '.dds') if det_rel else None
        bump_path = None
        bump_sharp_path = None
        if det_path:
            dmeta = _resolve_single_texture_meta(tex_dirs, det_rel, diff_abs_path=det_path)
            bump_path = dmeta['bump_path']
            bump_sharp_path = dmeta['bump_sharp_path']
        channels[ch] = {
            'rel': det_rel,
            'path': det_path,
            'bump_path': bump_path,
            'bump_sharp_path': bump_sharp_path,
        }

    return {
        'shader': engine_shader or '',
        'mask_path': mask_path,
        'channels': channels,
        'detail_scale': 60.0,
    }
