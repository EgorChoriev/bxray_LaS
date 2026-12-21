# standart modules
import math
import os
import struct

# blender modules
import bpy

# addon modules
from .. import formats
from .. import rw
from .. import utils


# Cached parsed OMF / SKLS index: { abs_path_lower: (mtime, OmfIndex / SklsIndex) }
_ANIM_FILE_CACHE = {}

# Cached gamedata/meshes/*.omf scan: (sig, [(abs_path, rel_display), ...])
_ALL_OMF_CACHE = None


ANIM_CATEGORIES = (
    ('ALL', 'All', 'Show all animations'),
    ('IDLE', 'Idle', 'Idle, stand, look, breathe animations'),
    ('MOVE', 'Walk / Run', 'Walk, run, sprint, crouch, crawl animations'),
    ('COMBAT', 'Combat / Aim', 'Aim, fire, shoot, reload, draw, grenade, attack'),
    ('SIT', 'Sit / Camp', 'Sit, sleep, guitar, harmonica, drink, eat, camp'),
    ('WOUNDED', 'Wounded / Death', 'Wounded, death, hit, fall, ragdoll'),
    ('OTHER', 'Other', 'Scripted, cutscene, and other animations'),
)

_CAT_KEYWORDS = {
    'IDLE': ('idle', 'stand', 'wait', 'free', 'guard', 'look', 'norm_', 'breath', 'stoya'),
    'MOVE': ('walk', 'run', 'sprint', 'crouch', 'creep', 'crawl', 'step', 'move', 'jump', 'climb', 'stair', 'turn', 'strafe'),
    'COMBAT': ('aim', 'fire', 'shoot', 'reload', 'draw', 'holster', 'grenade', 'knife', 'attack', 'threat', 'danger', 'panic', 'cover', 'combat', 'wpn', 'pistol', 'rifle'),
    'SIT': ('sit', 'sleep', 'guitar', 'garmon', 'harmonica', 'drink', 'eat', 'vodka', 'bread', 'kolbasa', 'camp', 'koster', 'binoc', 'pda', 'radio', 'smoke', 'bar'),
    'WOUNDED': ('wound', 'death', 'die', 'dead', 'hit', 'damage', 'hurt', 'fall', 'psy', 'stun', 'heavy_hit', 'crit'),
}


def classify_animation(name):
    low = (name or '').lower()
    for cat in ('WOUNDED', 'COMBAT', 'SIT', 'MOVE', 'IDLE'):
        for kw in _CAT_KEYWORDS[cat]:
            if kw in low:
                return cat
    return 'OTHER'


def find_character_armature(obj):
    """Find the character Armature even if the user selected a child Mesh."""
    if obj is None:
        return None
    if obj.type == 'ARMATURE':
        return obj
    if obj.parent and obj.parent.type == 'ARMATURE':
        return obj.parent
    # Walk up parent chain
    cur = obj.parent
    while cur is not None:
        if cur.type == 'ARMATURE':
            return cur
        cur = cur.parent
    # Check Armature modifiers on mesh
    if obj.type == 'MESH':
        for mod in obj.modifiers:
            if mod.type == 'ARMATURE' and mod.object and mod.object.type == 'ARMATURE':
                return mod.object
    return None


def get_meshes_folders(include_secondary=True):
    """Return existing gamedata/meshes directories (Main Gamedata first, then secondary gamedatas)."""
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

    try:
        for _, mdir, _ in utils.ie.get_all_sub_dirs('meshes', include_secondary=include_secondary):
            _add(mdir)
    except Exception:
        pass

    try:
        mesh_dirs = utils.ie.get_pref_paths('meshes_folder')
        for d in mesh_dirs:
            _add(d)
    except Exception:
        pass

    # Also infer meshes/ from textures/ or gamedata/ if meshes_folder wasn't explicitly set
    if not folders:
        tex_dir, tex_mod_dir, _, _ = utils.ie.get_tex_dirs()
        for td in (tex_mod_dir, tex_dir):
            if td:
                parent = os.path.dirname(os.path.abspath(td).rstrip(os.sep))
                _add(os.path.join(parent, 'meshes'))

    return folders


def resolve_motion_ref_paths(arm_obj):
    """Resolve an Armature's xray.motionrefs_collection into existing .omf file paths."""
    if not arm_obj or not hasattr(arm_obj, 'xray'):
        return []

    mesh_dirs = get_meshes_folders()
    results = []
    seen = set()

    for ref in arm_obj.xray.motionrefs_collection:
        raw_name = (ref.name or '').strip()
        if not raw_name:
            continue
        rel = raw_name.replace('\\', os.sep).replace('/', os.sep)
        if not rel.lower().endswith('.omf'):
            rel_omf = rel + '.omf'
        else:
            rel_omf = rel

        for mdir in mesh_dirs:
            cand = os.path.abspath(os.path.join(mdir, rel_omf))
            if os.path.isfile(cand):
                key = cand.lower()
                if key not in seen:
                    seen.add(key)
                    disp = raw_name.replace('\\', '/')
                    results.append((cand, disp))
                break

    return results


def scan_all_gamedata_omfs(force_refresh=False):
    """Scan gamedata/meshes for all .omf animation archives."""
    global _ALL_OMF_CACHE

    mesh_dirs = get_meshes_folders()
    if not mesh_dirs:
        _ALL_OMF_CACHE = ((), [])
        return []

    sig = tuple((d.lower(), int(os.path.getmtime(d))) for d in mesh_dirs)
    if not force_refresh and _ALL_OMF_CACHE and _ALL_OMF_CACHE[0] == sig:
        return _ALL_OMF_CACHE[1]

    entries = []
    seen_rel = set()
    for mdir in mesh_dirs:
        for dirpath, _, filenames in os.walk(mdir):
            for fn in sorted(filenames):
                if not fn.lower().endswith('.omf'):
                    continue
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, mdir).replace('\\', '/')
                rel_no_ext = os.path.splitext(rel)[0]
                key = rel_no_ext.lower()
                if key in seen_rel:
                    continue
                seen_rel.add(key)
                entries.append((full, rel_no_ext))

    entries.sort(key=lambda x: x[1].lower())
    _ALL_OMF_CACHE = (sig, entries)
    return entries


class FastOmfIndex:
    """Fast chunk-indexed .omf archive reader (indexes 1000+ motions in ~2ms without skipping bones)."""

    __slots__ = (
        'file_path',
        'file_format',
        'motions_data',
        'params_data',
        'params_chunk',
        'motion_version',
        'animations',  # list of (name, frames, chunk_offset, chunk_size, motion_id, category)
        'anim_by_name',
        'bone_names',
    )

    def __init__(self, file_path):
        self.file_path = os.path.abspath(file_path)
        self.file_format = 'OMF'
        self.animations = []
        self.anim_by_name = {}
        self.bone_names = {}
        self._index()

    def _parse_params_metadata(self, params_data, params_chunk):
        """Parse bone names and motion names from S_SMPARAMS chunk without requiring an Armature."""
        reader = rw.read.PackedReader(params_data)
        if params_chunk == 1:
            params_ver = reader.getf('<H')[0]
        else:
            params_ver = 0

        part_count = reader.getf('<H')[0]
        bone_names = {}
        for _ in range(part_count):
            reader.gets()  # partition name
            bone_count = reader.getf('<H')[0]
            for bone_idx in range(bone_count):
                if params_ver in (3, 4):
                    bname = reader.gets()
                    bid = reader.uint32()
                    bone_names[bid] = bname
                elif params_ver == 2:
                    bname = reader.gets()
                    bone_names[bone_idx] = bname
                else:
                    bid = reader.uint32()
                    bone_names[bid] = None

        motion_count = reader.getf('<H')[0]
        motion_names_list = []
        for _ in range(motion_count):
            mname = reader.gets()
            motion_names_list.append(mname)
            reader.skip(24)  # flags(4) + bone_or_part(2) + motion(2) + speed/power/accrue/falloff(16)
            if params_ver == 4:
                num_marks = reader.uint32()
                for _ in range(num_marks):
                    reader.gets_rn()
                    cnt = reader.uint32()
                    reader.skip(cnt * 8)
            elif params_ver == 0:
                reader.skip(1)

        return bone_names, motion_names_list

    def _index(self):
        file_data = rw.utils.read_file(self.file_path)
        chunks = rw.utils.get_chunks(file_data)

        # Support both S_SMPARAMS_1 (v4/CoP/CS/SoC) and S_SMPARAMS_0 (legacy)
        if formats.ogf.fmt.Chunks_v4.S_SMPARAMS_1 in chunks:
            self.params_data = chunks[formats.ogf.fmt.Chunks_v4.S_SMPARAMS_1]
            self.params_chunk = 1
        elif formats.ogf.fmt.Chunks_v4.S_SMPARAMS_0 in chunks:
            self.params_data = chunks[formats.ogf.fmt.Chunks_v4.S_SMPARAMS_0]
            self.params_chunk = 0
        else:
            raise ValueError('Missing S_SMPARAMS chunk in OMF file')

        if formats.ogf.fmt.Chunks_v4.S_MOTIONS_2 in chunks:
            self.motions_data = chunks[formats.ogf.fmt.Chunks_v4.S_MOTIONS_2]
            self.motion_version = 2
        elif formats.ogf.fmt.Chunks_v4.S_MOTIONS_1 in chunks:
            self.motions_data = chunks[formats.ogf.fmt.Chunks_v4.S_MOTIONS_1]
            self.motion_version = 1
        elif formats.ogf.fmt.Chunks_v4.S_MOTIONS_0 in chunks:
            self.motions_data = chunks[formats.ogf.fmt.Chunks_v4.S_MOTIONS_0]
            self.motion_version = 0
        else:
            raise ValueError('Missing S_MOTIONS chunk in OMF file')

        self.bone_names, motion_names_list = self._parse_params_metadata(
            self.params_data, self.params_chunk
        )

        # Fast O(N) chunk header walk over S_MOTIONS data
        data = self.motions_data
        data_len = len(data)
        pos = 0
        while pos + 8 <= data_len:
            chunk_id, chunk_size = struct.unpack_from('<2I', data, pos)
            chunk_id &= ~0x80000000
            payload_start = pos + 8
            payload_end = payload_start + chunk_size
            pos = payload_end

            if chunk_id == 0:
                # MOTIONS_COUNT_CHUNK
                continue

            motion_id = chunk_id - 1
            # Extract null-terminated name + uint32 frame length from start of chunk
            zero_pos = data.find(b'\x00', payload_start, min(payload_end, payload_start + 512))
            name = None
            length = 0
            if zero_pos != -1 and zero_pos + 5 <= payload_end:
                try:
                    name = data[payload_start:zero_pos].decode('cp1251')
                except Exception:
                    name = None
                length = struct.unpack_from('<I', data, zero_pos + 1)[0]

            if (not name) and 0 <= motion_id < len(motion_names_list):
                name = motion_names_list[motion_id]
            if not name:
                name = f'motion_{motion_id}'

            cat = classify_animation(name)
            entry = (name, int(length), payload_start, chunk_size, motion_id, cat)
            self.animations.append(entry)
            self.anim_by_name[name] = entry


class FastSklsIndex:
    """Fast offset-indexed .skls archive reader."""

    __slots__ = ('file_path', 'file_format', 'file_data', 'animations', 'anim_by_name', 'bone_names')

    def __init__(self, file_path):
        self.file_path = os.path.abspath(file_path)
        self.file_format = 'SKLS'
        self.animations = []
        self.anim_by_name = {}
        self.bone_names = {}
        self._index()

    def _index(self):
        self.file_data = rw.utils.read_file(self.file_path)
        reader = rw.read.PackedReader(self.file_data)
        anim_count = reader.uint32()
        for anim_idx in range(anim_count):
            offset = reader.offset()
            name = reader.gets()
            offset_skip = reader.offset()
            frame_start, frame_end = reader.getf('<2I')
            length = int(frame_end - frame_start)
            cat = classify_animation(name)
            entry = (name, length, offset, 0, anim_idx, cat)
            self.animations.append(entry)
            self.anim_by_name[name] = entry
            reader.set_offset(offset_skip)
            skip = formats.motions.imp.skip_motion_rest(reader.getv(), 0)
            reader.skip(skip)


def get_anim_file_index(filepath):
    """Load or return cached FastOmfIndex / FastSklsIndex for an .omf or .skls file."""
    abs_path = os.path.abspath(filepath)
    if not os.path.isfile(abs_path):
        return None
    key = abs_path.lower()
    mtime = int(os.path.getmtime(abs_path))
    cached = _ANIM_FILE_CACHE.get(key)
    if cached and cached[0] == mtime:
        return cached[1]

    if key.endswith('.skls'):
        idx = FastSklsIndex(abs_path)
    else:
        idx = FastOmfIndex(abs_path)

    _ANIM_FILE_CACHE[key] = (mtime, idx)
    return idx


def assign_action_to_armature(arm_obj, action, scene=None, set_frame_range=True, set_fps=True):
    """Assign an Action to an Armature cleanly across Blender 3.x / 4.4+ / 5.2+."""
    if not arm_obj or arm_obj.type != 'ARMATURE' or not action:
        return

    # Ensure pose bones use ZXY Euler (X-Ray animation curves write ZXY Euler)
    if arm_obj.pose:
        for pbone in arm_obj.pose.bones:
            if pbone.rotation_mode != 'ZXY':
                pbone.rotation_mode = 'ZXY'

    if not arm_obj.animation_data:
        arm_obj.animation_data_create()

    arm_obj.animation_data.action = action
    if utils.version.IS_44 and getattr(action, 'slots', None) and len(action.slots) > 0:
        utils.version.set_action_slot(arm_obj, action)

    if scene is not None:
        if set_frame_range:
            f_start, f_end = action.frame_range
            scene.frame_start = int(round(f_start))
            scene.frame_end = max(int(round(f_end)), scene.frame_start + 1)
            scene.frame_set(scene.frame_start)
        if set_fps:
            fps = int(getattr(action.xray, 'fps', 30) or 30)
            if fps > 0:
                scene.render.fps = fps


def import_and_apply_animation(
    arm_obj,
    filepath,
    anim_name,
    scene=None,
    set_frame_range=True,
    reuse_existing=True,
):
    """Import a SINGLE animation from an .omf or .skls archive and apply it to arm_obj."""
    idx = get_anim_file_index(filepath)
    if idx is None:
        raise FileNotFoundError(f'Animation file not found: {filepath}')

    entry = idx.anim_by_name.get(anim_name)
    if entry is None:
        raise KeyError(f'Animation "{anim_name}" not found in {os.path.basename(filepath)}')

    name, length, payload_start, payload_size, motion_id, _ = entry

    # Check if an identical action for this armature/source already exists
    if reuse_existing:
        existing_act = bpy.data.actions.get(name)
        if existing_act is not None and existing_act.get('las_anim_src') == idx.file_path:
            assign_action_to_armature(arm_obj, existing_act, scene=scene, set_frame_range=set_frame_range)
            return existing_act

    before_actions = set(bpy.data.actions)
    prev_active = bpy.context.view_layer.objects.active
    bpy.context.view_layer.objects.active = arm_obj
    try:
        if idx.file_format == 'SKLS':
            reader = rw.read.PackedReader(idx.file_data)
            reader.set_offset(payload_start)
            bones_map = {b.name.lower(): b for b in arm_obj.data.bones}
            reported = set()
            imp_ctx = formats.skl.imp.ImportSklContext()
            imp_ctx.bpy_arm_obj = arm_obj
            imp_ctx.motions_filter = formats.motions.imp.MOTIONS_FILTER_ALL
            imp_ctx.filename = idx.file_path
            imp_ctx.add_to_motion_list = True
            formats.motions.imp.import_motion(reader, imp_ctx, bones_map, reported)
        else:
            imp_ctx = formats.omf.ops.ImportOmfContext()
            imp_ctx.import_bone_parts = False
            imp_ctx.import_motions = True
            imp_ctx.add_to_motion_list = True
            imp_ctx.bpy_arm_obj = arm_obj
            imp_ctx.filepath = idx.file_path
            imp_ctx.selected_names = None

            motions_params, bone_names, mark_reader, mark_offsets = formats.omf.imp.read_params(
                idx.params_data,
                imp_ctx,
                idx.params_chunk,
            )
            chunk_bytes = idx.motions_data[payload_start:payload_start + payload_size]
            packed_reader = rw.read.PackedReader(chunk_bytes)
            formats.omf.imp.read_motion(
                motion_id,
                packed_reader,
                imp_ctx,
                motions_params,
                bone_names,
                idx.motion_version,
                mark_reader,
                mark_offsets,
            )
    finally:
        if prev_active is not None:
            bpy.context.view_layer.objects.active = prev_active

    after_actions = set(bpy.data.actions)
    new_actions = list(after_actions - before_actions)
    act = new_actions[0] if new_actions else bpy.data.actions.get(name)
    if act is None:
        raise RuntimeError(f'Failed to create action for "{anim_name}"')

    act['las_anim_src'] = idx.file_path
    assign_action_to_armature(arm_obj, act, scene=scene, set_frame_range=set_frame_range)
    return act


def reset_armature_pose(arm_obj):
    """Stop animation and reset armature back to clean rest / T-pose."""
    if not arm_obj or arm_obj.type != 'ARMATURE':
        return
    if arm_obj.animation_data:
        arm_obj.animation_data.action = None
        if hasattr(arm_obj.animation_data, 'action_slot'):
            try:
                arm_obj.animation_data.action_slot = None
            except Exception:
                pass
    utils.bone.reset_pose_bone_transforms(arm_obj)


def push_action_to_nla(arm_obj, scene=None):
    """Push active action onto a sequential NLA track so multiple game animations can be chained."""
    if not arm_obj or arm_obj.type != 'ARMATURE':
        return None
    if not arm_obj.animation_data or not arm_obj.animation_data.action:
        return None

    act = arm_obj.animation_data.action
    ad = arm_obj.animation_data

    # Find or create our LAS NLA track
    track = None
    for tr in ad.nla_tracks:
        if tr.name == 'LAS Animations':
            track = tr
            break
    if track is None:
        track = ad.nla_tracks.new()
        track.name = 'LAS Animations'

    # Place right after the last strip on this track (or at frame 1)
    if track.strips:
        start_frame = int(round(max(s.frame_end for s in track.strips)))
    else:
        start_frame = 1

    strip = track.strips.new(name=act.name, start=start_frame, action=act)
    if utils.version.IS_44 and getattr(act, 'slots', None) and len(act.slots) > 0:
        if hasattr(strip, 'action_slot'):
            try:
                strip.action_slot = act.slots[0]
            except Exception:
                pass

    # Clear active action so NLA track drives the armature immediately
    ad.action = None

    if scene is not None:
        all_end = int(round(max(s.frame_end for s in track.strips)))
        scene.frame_start = 1
        scene.frame_end = max(all_end, 2)

    return strip


def get_action_fcurves(action, slot=None):
    """Return F-Curves for an Action using Blender 5.2+ channelbags API (with 4.x fallback)."""
    if action is None:
        return []
    fcurves = []
    if hasattr(action, 'layers'):
        for layer in action.layers:
            for astrip in layer.strips:
                for cbag in astrip.channelbags:
                    if slot is None or cbag.slot == slot:
                        fcurves.extend(cbag.fcurves)
        return fcurves
    return list(getattr(action, 'fcurves', ()))


def _shift_fcurve_y(fc, shift):
    for kp in fc.keyframe_points:
        kp.co[1] += shift
        kp.handle_left[1] += shift
        kp.handle_right[1] += shift
    fc.update()


def unwrap_action_euler_fcurves(action, slot=None):
    """Remove +/-360 deg discontinuities INSIDE a single Action's rotation_euler F-Curves."""
    if action is None:
        return 0
    two_pi = 2.0 * math.pi
    fixed_curves = 0
    for fc in get_action_fcurves(action, slot):
        if 'rotation_euler' not in fc.data_path or len(fc.keyframe_points) < 2:
            continue
        kps = fc.keyframe_points
        prev_y = kps[0].co[1]
        changed = False
        for i in range(1, len(kps)):
            kp = kps[i]
            diff = kp.co[1] - prev_y
            shift = -round(diff / two_pi) * two_pi
            if shift != 0.0:
                kp.co[1] += shift
                kp.handle_left[1] += shift
                kp.handle_right[1] += shift
                changed = True
            prev_y = kp.co[1]
        if changed:
            fc.update()
            fixed_curves += 1
    return fixed_curves


def _eval_strip_fcurve_at_scene_frame(strip, fc, scene_frame):
    """Evaluate a strip's F-Curve at a given scene frame (handles overlapping Blend In/Out & scale)."""
    if not fc.keyframe_points:
        return 0.0
    if scene_frame >= strip.frame_end:
        return fc.keyframe_points[-1].co[1]
    if scene_frame <= strip.frame_start:
        return fc.keyframe_points[0].co[1]
    scale = max(1e-5, float(getattr(strip, 'scale', 1.0)))
    act_len = max(1e-5, float(strip.action_frame_end - strip.action_frame_start))
    local_offset = (scene_frame - strip.frame_start) / scale
    if getattr(strip, 'repeat', 1.0) > 1.0:
        local_offset = local_offset % act_len
    act_frame = strip.action_frame_start + local_offset
    return float(fc.evaluate(act_frame))


def _copy_action_preserving_slot(strip, orig_action, orig_slot):
    """Make a Single-User copy of orig_action and rebind strip.action_slot cleanly in Blender 5.2+."""
    new_act = orig_action.copy()
    strip.action = new_act
    new_slot = None
    if orig_slot is not None and hasattr(strip, 'action_slot') and getattr(new_act, 'slots', None):
        ident = getattr(orig_slot, 'identifier', None)
        if ident:
            for sl in new_act.slots:
                if sl.identifier == ident:
                    new_slot = sl
                    break
        if new_slot is None and len(new_act.slots) > 0:
            new_slot = new_act.slots[0]
        if new_slot is not None:
            try:
                strip.action_slot = new_slot
            except Exception:
                pass
    return new_act, new_slot


def fix_nla_euler_flips(arm_obj, make_single_user=True):
    """Unwrap +/-180 deg Euler jumps both INSIDE each Action and ACROSS NLA strip junctions."""
    if not arm_obj or not arm_obj.animation_data or not arm_obj.animation_data.nla_tracks:
        return {'actions': 0, 'strips': 0, 'curves_shifted': 0, 'copies': 0}

    two_pi = 2.0 * math.pi
    strips = [
        s for track in arm_obj.animation_data.nla_tracks
        for s in track.strips if s.action
    ]
    strips.sort(key=lambda s: s.frame_start)

    # Track the latest (strip, fcurve) per (data_path, array_index) so overlapping blends evaluate accurately
    last_strip_fc = {}
    processed_actions = set()
    curves_shifted = 0
    copies_created = 0

    for strip in strips:
        action = strip.action
        slot = getattr(strip, 'action_slot', None)

        # 1. First, unwrap any internal -179 -> +179 jumps INSIDE this Action (once per unique Action)
        if action not in processed_actions:
            curves_shifted += unwrap_action_euler_fcurves(action, slot)

        fcurves = get_action_fcurves(action, slot)

        # 2. If this Action is reused later in NLA with a conflicting 360 deg offset, make Single-User copy
        if action in processed_actions:
            needs_shift = False
            for fc in fcurves:
                if 'rotation_euler' not in fc.data_path or not fc.keyframe_points:
                    continue
                key = (fc.data_path, fc.array_index)
                if key in last_strip_fc:
                    prev_s, prev_fc = last_strip_fc[key]
                    ref_val = _eval_strip_fcurve_at_scene_frame(prev_s, prev_fc, strip.frame_start)
                    diff = fc.keyframe_points[0].co[1] - ref_val
                    if round(diff / two_pi) != 0:
                        needs_shift = True
                        break
            if needs_shift and make_single_user:
                action, slot = _copy_action_preserving_slot(strip, action, slot)
                fcurves = get_action_fcurves(action, slot)
                copies_created += 1

        # 3. Align this strip's Euler curves to the previous strip at the exact junction/overlap frame
        can_modify = action not in processed_actions
        for fc in fcurves:
            if 'rotation_euler' not in fc.data_path or not fc.keyframe_points:
                continue

            key = (fc.data_path, fc.array_index)
            start_val = fc.keyframe_points[0].co[1]

            if can_modify and key in last_strip_fc:
                prev_s, prev_fc = last_strip_fc[key]
                ref_val = _eval_strip_fcurve_at_scene_frame(prev_s, prev_fc, strip.frame_start)
                diff = start_val - ref_val
                shift = -round(diff / two_pi) * two_pi
                if shift != 0.0:
                    _shift_fcurve_y(fc, shift)
                    curves_shifted += 1

            last_strip_fc[key] = (strip, fc)

        processed_actions.add(action)

    return {
        'actions': len(processed_actions),
        'strips': len(strips),
        'curves_shifted': curves_shifted,
        'copies': copies_created,
    }


def align_action_to_nla_end(arm_obj, action, slot=None):
    """Unwrap internal +/-180 deg jumps in action and align it to the end of the armature's NLA tracks."""
    if not action:
        return 0
    if slot is None and arm_obj and arm_obj.animation_data and hasattr(arm_obj.animation_data, 'action_slot'):
        slot = arm_obj.animation_data.action_slot

    # Always unwrap internal -179 -> +179 jumps inside the newly imported/assigned action!
    shifted = unwrap_action_euler_fcurves(action, slot)

    if not arm_obj or not arm_obj.animation_data or not arm_obj.animation_data.nla_tracks:
        return shifted
    two_pi = 2.0 * math.pi
    strips = [
        s for track in arm_obj.animation_data.nla_tracks
        for s in track.strips if s.action
    ]
    if not strips:
        return shifted
    strips.sort(key=lambda s: s.frame_start)

    last_val = {}
    for strip in strips:
        s_act = strip.action
        s_slot = getattr(strip, 'action_slot', None)
        for fc in get_action_fcurves(s_act, s_slot):
            if 'rotation_euler' not in fc.data_path or not fc.keyframe_points:
                continue
            last_val[(fc.data_path, fc.array_index)] = fc.keyframe_points[-1].co[1]

    if not last_val:
        return shifted

    for fc in get_action_fcurves(action, slot):
        if 'rotation_euler' not in fc.data_path or not fc.keyframe_points:
            continue
        key = (fc.data_path, fc.array_index)
        if key in last_val:
            diff = fc.keyframe_points[0].co[1] - last_val[key]
            shift = -round(diff / two_pi) * two_pi
            if shift != 0.0:
                _shift_fcurve_y(fc, shift)
                shifted += 1
    return shifted
