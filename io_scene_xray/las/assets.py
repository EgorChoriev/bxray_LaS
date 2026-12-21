# standart modules
import os
import re

# blender modules
import bpy
import bpy.utils.previews

# addon modules
from . import anim
from .. import utils
from ..shading import compat


# Cached gamedata model scan: (sig, [(abs_path, rel_display, pretty_display, category, faction), ...])
_MODEL_CACHE = None
# Cached visual->localized in-game name map: (sig, {norm_rel_ogf: localized_name})
_GAME_NAMES_CACHE = None

# Preview collection for custom faction emblem PNG icons
_FACTION_ICONS = None
_ICONS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons')

MODEL_CATEGORIES = (
    ('ACTORS', 'Actors / Stalkers', 'Stalkers, NPCs, outfits (meshes/actors)'),
    ('WEAPONS', 'Weapons', 'Firearms, scopes, attachments (meshes/dynamics/weapons)'),
    ('MONSTERS', 'Monsters', 'Mutants and creatures (meshes/monsters)'),
    ('PROPS', 'Props & Dynamics', 'Equipment, devices, crates, furniture (meshes/dynamics)'),
    ('ALL', 'All Models', 'All .ogf and .object models in gamedata/meshes'),
)

# (id, display_name, description, icon_filename)
ACTOR_FACTIONS = (
    ('ALL', 'All Factions', 'Show all stalkers & NPCs', 'all.png'),
    ('STALKER', 'Loners (Одиночки)', 'Loners, rookies, neutral stalkers, hero', 'stalker.png'),
    ('BANDIT', 'Bandits (Бандиты)', 'Bandits & renegades', 'bandit.png'),
    ('DOLG', 'Duty (Долг)', 'Duty faction fighters & officers', 'dolg.png'),
    ('FREEDOM', 'Freedom (Свобода)', 'Freedom faction fighters', 'freedom.png'),
    ('SOLDIER', 'Military (Военные)', 'Ukrainian military & spetsnaz', 'soldier.png'),
    ('MERC', 'Mercenaries (Наёмники)', 'Mercenaries / Killers', 'merc.png'),
    ('MONOLITH', 'Monolith (Монолит)', 'Monolith fanatics', 'monolith.png'),
    ('CS', 'Clear Sky (Чистое Небо)', 'Clear Sky faction', 'cs.png'),
    ('ECOLOG', 'Ecologists (Учёные)', 'Scientists & ecologists', 'ecolog.png'),
    ('ZOMBIED', 'Zombied (Зомбированные)', 'Zombied stalkers', 'zombied.png'),
    ('UNIQUE', 'Unique / Traders', 'Traders, Forester, unique story NPCs & MP skins', 'unique.png'),
)

BONE_PRESETS = (
    ('bip01_r_hand', 'Right Hand (Weapon / Item)', 'bip01_r_hand'),
    ('bip01_l_hand', 'Left Hand (Detector / Guitar)', 'bip01_l_hand'),
    ('bip01_head', 'Head (Helmet / Mask)', 'bip01_head'),
    ('bip01_spine2', 'Back / Upper Spine (Rifle / Backpack)', 'bip01_spine2'),
    ('bip01_pelvis', 'Pelvis / Belt (Holster / Pouch)', 'bip01_pelvis'),
)


def register_icons():
    """Load 32x32 PNG faction chevron icons into bpy.utils.previews."""
    global _FACTION_ICONS
    if _FACTION_ICONS is not None:
        return
    pcoll = bpy.utils.previews.new()
    for f_id, _, _, fname in ACTOR_FACTIONS:
        fpath = os.path.join(_ICONS_DIR, fname)
        if os.path.isfile(fpath):
            try:
                pcoll.load(f_id, fpath, 'IMAGE')
            except Exception:
                pass
    _FACTION_ICONS = pcoll


def unregister_icons():
    global _FACTION_ICONS
    if _FACTION_ICONS is not None:
        try:
            bpy.utils.previews.remove(_FACTION_ICONS)
        except Exception:
            pass
        _FACTION_ICONS = None


def get_faction_icon_id(faction_id):
    if _FACTION_ICONS is None:
        register_icons()
    if _FACTION_ICONS is not None and faction_id in _FACTION_ICONS:
        return _FACTION_ICONS[faction_id].icon_id
    return 0


def build_faction_enum_items():
    """Build Blender EnumProperty items list with custom faction icon_ids."""
    items = []
    for idx, (f_id, label, desc, _) in enumerate(ACTOR_FACTIONS):
        icon_val = get_faction_icon_id(f_id)
        items.append((f_id, label, desc, icon_val if icon_val else 'ARMATURE_DATA', idx))
    return items


def _classify_model(rel_posix):
    low = rel_posix.lower()
    if low.startswith('actors/') or '/actors/' in low:
        return 'ACTORS'
    if 'weapons/' in low or 'wpn_' in os.path.basename(low):
        return 'WEAPONS'
    if low.startswith('monsters/') or '/monsters/' in low:
        return 'MONSTERS'
    if low.startswith('dynamics/') or low.startswith('equipments/') or low.startswith('physics/'):
        return 'PROPS'
    return 'PROPS'


def classify_actor_faction(rel_posix):
    """Classify an actor model path into one of ACTOR_FACTIONS keys (CoP, CS, SoC, Mods)."""
    low = rel_posix.lower().replace('\\', '/')
    # Order matters: check specific factions before generic 'stalker' / 'neutral'
    if any(k in low for k in ('zombied', 'zombie', 'zombi')):
        return 'ZOMBIED'
    if any(k in low for k in ('bandit', 'renegade', 'renegat')):
        return 'BANDIT'
    if any(k in low for k in ('dolg', 'duty')):
        return 'DOLG'
    if any(k in low for k in ('freedom', 'svoboda')):
        return 'FREEDOM'
    if any(k in low for k in ('soldier', 'military', 'voen', 'spetsnaz', 'specnaz', 'berill', 'skat')):
        return 'SOLDIER'
    if any(k in low for k in ('merc', 'killer', 'naem', 'najem')):
        return 'MERC'
    if any(k in low for k in ('monolith', 'monolit')):
        return 'MONOLITH'
    if any(k in low for k in ('nebo', 'csky', 'clear_sky', 'clearsky')):
        return 'CS'
    if any(k in low for k in ('ucheniy', 'ecolog', 'scient', 'nauchniy', 'saharov', 'kruglov', 'hermann', 'ozersky')):
        return 'ECOLOG'
    if any(k in low for k in ('trader', 'lesnik', 'sidor', 'barman', 'stalker_mp', 'unique', 'medic', 'mechanic', 'strelok', 'degtyarev', 'scar', 'shram', 'doctor', 'guide')):
        return 'UNIQUE'
    if any(k in low for k in ('neutral', 'neytral', 'novice', 'rookie', 'hero', 'loner', 'stalker_')):
        return 'STALKER'
    return 'UNIQUE'


_XML_STRING_RE = re.compile(r'<string\s+id="([^"]+)">\s*<text>(.*?)</text>', re.S)
_LTX_SEC_RE = re.compile(r'^\[([^\]:]+)(?::([^\]]+))?\]')
_LTX_KV_RE = re.compile(r'^\s*([a-zA-Z0-9_]+)\s*=\s*([^;\r\n]+)')
_XML_NAME_HINTS = ('item', 'wpn', 'weapon', 'outfit', 'equip', 'artefact', 'artifact', 'ammo', 'addon', 'device')
_UPPER_TOKENS = {'ak', 'akm', 'aks', 'aks74', 'aks74u', 'ak74', 'ak74u', 'abakan', 'an94', 'svd', 'svu', 'vss', 'val', 'pm', 'pb', 'pb1s', 'usp', 'mp5', 'lr300', 'l85', 'g36', 'fn2000', 'pkm', 'rpg', 'rpg7', 'rg6', 'rgd5', 'f1', 'spas12', 'bm16', 'toz34', 'wincheaster1300', 'sig220', 'sig550', 'beretta', 'colt1911', 'desert', 'fort', 'walther', 'hpsa', 'groza', 'gauss', 'pda', 'gps', 'hud', 'npc', 'exo', 'skat', 'ssp', 'cs', 'mp', 'ui', 'tv', 'pc', 'vhs', 'gaz', 'uaz', 'zil', 'kamaz', 'btr', 'mi24'}


def _norm_visual_rel(path_str):
    p = path_str.strip().strip('"').replace('\\', '/').lstrip('/').lower()
    if p.startswith('meshes/'):
        p = p[7:]
    if p and not (p.endswith('.ogf') or p.endswith('.object')):
        p += '.ogf'
    return p


def _scan_game_model_names(gd_roots, force_refresh=False):
    """Parse game configs/text/*.xml and weapons/misc/*.ltx for localized weapon/outfit/item names."""
    global _GAME_NAMES_CACHE
    valid_roots = []
    seen = set()
    for r in gd_roots:
        if not r or not os.path.isdir(r):
            continue
        k = r.lower()
        if k not in seen:
            seen.add(k)
            valid_roots.append(r)

    if not valid_roots:
        return {}

    sig = tuple((r.lower(), int(os.path.getmtime(r))) for r in valid_roots)
    if not force_refresh and _GAME_NAMES_CACHE and _GAME_NAMES_CACHE[0] == sig:
        return _GAME_NAMES_CACHE[1]

    strings = {}
    vis_to_name = {}
    hud_sec_to_name = {}
    hud_sec_to_vis = {}

    for gd_root in valid_roots:
        cfg_dir = None
        for cname in ('configs', 'config'):
            cand = os.path.join(gd_root, cname)
            if os.path.isdir(cand):
                cfg_dir = cand
                break
        if cfg_dir is None:
            continue

        # 1. Read localized XML strings (prefer rus, fallback eng)
        text_base = os.path.join(cfg_dir, 'text')
        if os.path.isdir(text_base):
            lang_dirs = []
            for lang in ('rus', 'eng', 'ukr'):
                ld = os.path.join(text_base, lang)
                if os.path.isdir(ld):
                    lang_dirs.append(ld)
            # Load fallback languages first, rus last so Russian takes precedence if present
            for ld in reversed(lang_dirs):
                try:
                    fnames = os.listdir(ld)
                except OSError:
                    continue
                for fn in fnames:
                    low = fn.lower()
                    if not low.endswith('.xml'):
                        continue
                    if not any(h in low for h in _XML_NAME_HINTS):
                        continue
                    fpath = os.path.join(ld, fn)
                    try:
                        raw = open(fpath, 'rb').read()
                    except OSError:
                        continue
                    txt = None
                    for enc in ('utf-8', 'cp1251'):
                        try:
                            txt = raw.decode(enc)
                            break
                        except UnicodeDecodeError:
                            continue
                    if txt is None:
                        txt = raw.decode('cp1251', errors='ignore')
                    for sid, sval in _XML_STRING_RE.findall(txt):
                        cleaned = ' '.join(sval.split())
                        if cleaned:
                            strings[sid.strip()] = cleaned

        # 2. Parse weapons & misc .ltx files to link visual / actor_visual / hud -> inv_name
        for sub in ('weapons', 'misc'):
            sub_dir = os.path.join(cfg_dir, sub)
            if not os.path.isdir(sub_dir):
                continue
            for dp, _, fns in os.walk(sub_dir):
                for fn in fns:
                    if not fn.lower().endswith('.ltx'):
                        continue
                    fpath = os.path.join(dp, fn)
                    try:
                        raw = open(fpath, 'rb').read()
                    except OSError:
                        continue
                    txt = raw.decode('cp1251', errors='ignore')
                    cur_sec = None
                    cur_vis = None
                    cur_actor_vis = None
                    cur_item_vis = None
                    cur_hud_ref = None
                    cur_name = None
                    cur_short = None

                    def _flush():
                        if not cur_sec:
                            return
                        if cur_item_vis:
                            hud_sec_to_vis.setdefault(cur_sec, _norm_visual_rel(cur_item_vis))
                        nm_id = cur_name or cur_short
                        if nm_id:
                            resolved = strings.get(nm_id, '')
                            if not resolved and not nm_id.startswith(('st_', 'wpn_', 'enc_')):
                                resolved = nm_id
                            if resolved:
                                for v in (cur_vis, cur_actor_vis):
                                    if v:
                                        vis_to_name.setdefault(_norm_visual_rel(v), resolved)
                                if cur_hud_ref:
                                    hud_sec_to_name.setdefault(cur_hud_ref.lower(), resolved)

                    for line in txt.splitlines():
                        ms = _LTX_SEC_RE.match(line)
                        if ms:
                            _flush()
                            cur_sec = ms.group(1).strip().lower()
                            cur_vis = cur_actor_vis = cur_item_vis = cur_hud_ref = cur_name = cur_short = None
                            continue
                        mk = _LTX_KV_RE.match(line)
                        if mk:
                            k = mk.group(1).lower()
                            v = mk.group(2).strip().strip('"')
                            if k == 'visual':
                                cur_vis = v
                            elif k == 'actor_visual':
                                cur_actor_vis = v
                            elif k == 'item_visual':
                                cur_item_vis = v
                            elif k == 'hud':
                                cur_hud_ref = v
                            elif k == 'inv_name':
                                cur_name = v
                            elif k == 'inv_name_short':
                                cur_short = v
                    _flush()

    # Link HUD weapon visuals to their parent weapon's localized name + " (HUD)"
    for hud_sec, wpn_name in hud_sec_to_name.items():
        hvis = hud_sec_to_vis.get(hud_sec)
        if hvis:
            vis_to_name.setdefault(hvis, f'{wpn_name} (HUD)')

    _GAME_NAMES_CACHE = (sig, vis_to_name)
    return vis_to_name


def format_pretty_model_name(rel_posix, game_names=None):
    """Return a clean human-readable model label (localized in-game name if known, else Title Case)."""
    norm = rel_posix.replace('\\', '/').lstrip('/').lower()
    if game_names:
        hit = game_names.get(norm)
        if hit:
            return hit

    stem = os.path.splitext(os.path.basename(rel_posix))[0]
    parts = [p for p in re.split(r'[_\-\s]+', stem) if p]
    if not parts:
        return stem

    is_hud = False
    if parts and parts[-1].lower() == 'hud':
        is_hud = True
        parts = parts[:-1]
    if parts and parts[0].lower() in ('wpn', 'item', 'prop', 'prt'):
        if len(parts) > 1:
            parts = parts[1:]

    pretty_words = []
    for w in parts:
        wl = w.lower()
        if wl in _UPPER_TOKENS:
            pretty_words.append(w.upper())
        else:
            pretty_words.append(w[0].upper() + w[1:] if len(w) > 1 else w.upper())

    label = ' '.join(pretty_words) if pretty_words else stem
    if is_hud:
        label = f'{label} (HUD)'
    return label


def scan_gamedata_models(force_refresh=False, include_all_gamedatas=False):
    """Scan gamedata/meshes for .ogf and .object models across Main or All Gamedatas."""
    global _MODEL_CACHE

    labeled_dirs = []
    seen_dirs = set()
    for gd_name, mdir, is_main in utils.ie.get_all_sub_dirs('meshes', include_secondary=include_all_gamedatas):
        k = mdir.lower()
        if k not in seen_dirs:
            seen_dirs.add(k)
            labeled_dirs.append((gd_name, mdir, is_main))

    if not labeled_dirs:
        # Fallback to anim.get_meshes_folders() (explicit meshes_folder pref)
        for mdir in anim.get_meshes_folders(include_secondary=include_all_gamedatas):
            k = mdir.lower()
            if k not in seen_dirs:
                seen_dirs.add(k)
                gd_name = os.path.basename(os.path.dirname(mdir.rstrip(os.sep))) or 'Gamedata'
                labeled_dirs.append((gd_name, mdir, len(labeled_dirs) == 0))

    if not labeled_dirs:
        _MODEL_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((d.lower(), int(os.path.getmtime(d))) for _, d, _ in labeled_dirs))
    if not force_refresh and _MODEL_CACHE and _MODEL_CACHE[0] == sig:
        return _MODEL_CACHE[1]

    gd_roots = [os.path.dirname(mdir.rstrip(os.sep)) for _, mdir, _ in labeled_dirs]
    game_names = _scan_game_model_names(gd_roots, force_refresh=force_refresh)

    show_prefix = len(labeled_dirs) > 1
    entries = []
    seen = set()
    for gd_name, mdir, _ in labeled_dirs:
        for dirpath, _, filenames in os.walk(mdir):
            for fn in sorted(filenames):
                low = fn.lower()
                if not (low.endswith('.ogf') or low.endswith('.object')):
                    continue
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, mdir).replace('\\', '/')
                # When browsing multiple gamedatas, deduplicate by (gd_name, rel) so user can pick SoC vs CoP variants!
                key = (gd_name.lower(), rel.lower()) if show_prefix else rel.lower()
                if key in seen:
                    continue
                seen.add(key)
                cat = _classify_model(rel)
                faction = classify_actor_faction(rel) if cat == 'ACTORS' else 'ALL'
                disp = f'[{gd_name}] {rel}' if show_prefix else rel
                pretty_core = format_pretty_model_name(rel, game_names=game_names)
                pretty_disp = f'[{gd_name}] {pretty_core}' if show_prefix else pretty_core
                entries.append((full, disp, pretty_disp, cat, faction))

    entries.sort(key=lambda x: x[1].lower())
    _MODEL_CACHE = (sig, entries)
    return entries


def import_gamedata_model(filepath, place_at_cursor=True):
    """Import an .ogf or .object model from gamedata and optionally move roots to 3D cursor."""
    abs_path = os.path.abspath(filepath)
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f'Model file not found: {abs_path}')

    directory = os.path.dirname(abs_path)
    filename = os.path.basename(abs_path)
    before = set(bpy.data.objects)

    if filename.lower().endswith('.ogf'):
        bpy.ops.xray_import.ogf(directory=directory, files=[{'name': filename}])
    else:
        bpy.ops.xray_import.object(directory=directory, files=[{'name': filename}])

    new_objs = [o for o in bpy.data.objects if o not in before]
    roots = [o for o in new_objs if o.parent is None]

    if place_at_cursor and roots:
        cursor_loc = bpy.context.scene.cursor.location.copy()
        for r in roots:
            r.location += cursor_loc

    # Select and focus newly imported root (prefer Armature)
    arm_root = next((r for r in roots if r.type == 'ARMATURE'), roots[0] if roots else None)
    if arm_root is not None:
        bpy.context.view_layer.objects.active = arm_root

    return new_objs


def attach_object_to_bone(prop_obj, arm_obj, bone_name, snap_to_bone=True):
    """Attach a weapon/prop object to a character Armature bone via a clean Child Of constraint."""
    if not prop_obj or not arm_obj or arm_obj.type != 'ARMATURE':
        raise ValueError('Valid prop object and character Armature required')
    if prop_obj == arm_obj:
        raise ValueError('Cannot attach Armature to itself')
    if bone_name not in arm_obj.data.bones:
        raise KeyError(f'Bone "{bone_name}" not found on Armature "{arm_obj.name}"')

    # Remove existing LAS_Attach constraint if re-attaching
    con = prop_obj.constraints.get('LAS_Attach')
    if con is None:
        con = prop_obj.constraints.new(type='CHILD_OF')
        con.name = 'LAS_Attach'

    con.target = arm_obj
    con.subtarget = bone_name
    con.use_location_x = con.use_location_y = con.use_location_z = True
    con.use_rotation_x = con.use_rotation_y = con.use_rotation_z = True
    con.use_scale_x = con.use_scale_y = con.use_scale_z = False

    if snap_to_bone:
        # Place prop origin right on the bone head with identity inverse matrix
        con.inverse_matrix.identity()
        prop_obj.location = (0.0, 0.0, 0.0)
        prop_obj.rotation_euler = (0.0, 0.0, 0.0)
    else:
        # Keep current world transform
        bone_mat = arm_obj.matrix_world @ arm_obj.pose.bones[bone_name].matrix
        con.inverse_matrix = bone_mat.inverted()

    return con


def batch_update_stalker_shading(objects, gloss_remap=None, bump_mode=None, use_detail=None, use_detail_bump=None):
    """Batch-update Basic Shading group inputs across all materials of given objects."""
    mats = set()
    for obj in objects:
        if obj.type == 'MESH' and obj.data:
            for m in obj.data.materials:
                if m:
                    mats.add(m)
        elif obj.type == 'ARMATURE':
            for child in bpy.data.objects:
                if child.parent == obj and child.type == 'MESH' and child.data:
                    for m in child.data.materials:
                        if m:
                            mats.add(m)

    updated = 0
    for mat in mats:
        if not getattr(mat, 'node_tree', None):
            continue
        for node in mat.node_tree.nodes:
            if node.type == 'GROUP' and node.node_tree and node.node_tree.name.startswith('Basic Shading'):
                if gloss_remap is not None and len(node.inputs) > 7:
                    node.inputs[7].default_value = int(gloss_remap)
                if bump_mode is not None and len(node.inputs) > 2:
                    node.inputs[2].default_value = int(bump_mode)
                if use_detail is not None and len(node.inputs) > 8:
                    # Only turn on detail if a detail texture is actually connected
                    if not use_detail or node.inputs[9].is_linked:
                        node.inputs[8].default_value = 1 if use_detail else 0
                if use_detail_bump is not None and len(node.inputs) > 11:
                    if not use_detail_bump or node.inputs[12].is_linked:
                        node.inputs[11].default_value = 1 if use_detail_bump else 0
                updated += 1
    return updated


def fix_all_non_color_bumps():
    """Audit every image in bpy.data.images and enforce Non-Color + STRAIGHT on all _bump / _bump# maps."""
    fixed = 0
    for img in bpy.data.images:
        name_low = (img.name or '').lower()
        path_low = (img.filepath or '').lower()
        if '_bump' in name_low or '_bump' in path_low or 'normal' in name_low or 'nmap' in name_low:
            changed = False
            if img.colorspace_settings.name != 'Non-Color':
                compat.set_colorspace(img, 'Non-Color')
                changed = True
            if img.alpha_mode != 'STRAIGHT':
                compat.set_alpha_mode(img, 'STRAIGHT')
                changed = True
            if changed:
                fixed += 1
    return fixed
