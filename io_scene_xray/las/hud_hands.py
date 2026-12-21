# standart modules
import math
import os

# blender modules
import bpy
import mathutils

# addon modules
from . import anim
from . import ik_rig
from .. import utils


FINGER_PREFIX = 'LAS_Finger_'

HUD_ARM_SPECS = {
    'hud_arm_l': {
        'side': 'L',
        'label': 'Left Arm',
        'parent': 'l_clavicle',
        'upper': 'l_upperarm',
        'lower': 'l_forearm',
        'end': 'l_hand',
        'ik_upper': 'LAS_IK_UpperArm_L',
        'ik_lower': 'LAS_IK_ForeArm_L',
        'ik_target': 'LAS_IK_Hand_L',
        'ik_pole': 'LAS_Pole_Elbow_L',
        'mch_upper': 'LAS_MCH_UpperArm_L',
        'mch_lower': 'LAS_MCH_ForeArm_L',
        'mch_end': 'LAS_MCH_Hand_L',
        'palette': 'THEME04',  # Blue
        'pole_fallback': (0.0, -0.5, -1.0),
        'pole_dist': 0.38,
    },
    'hud_arm_r': {
        'side': 'R',
        'label': 'Right Arm',
        'parent': 'r_clavicle',
        'upper': 'r_upperarm',
        'lower': 'r_forearm',
        'end': 'r_hand',
        'ik_upper': 'LAS_IK_UpperArm_R',
        'ik_lower': 'LAS_IK_ForeArm_R',
        'ik_target': 'LAS_IK_Hand_R',
        'ik_pole': 'LAS_Pole_Elbow_R',
        'mch_upper': 'LAS_MCH_UpperArm_R',
        'mch_lower': 'LAS_MCH_ForeArm_R',
        'mch_end': 'LAS_MCH_Hand_R',
        'palette': 'THEME01',  # Red
        'pole_fallback': (0.0, -0.5, -1.0),
        'pole_dist': 0.38,
    },
}

# (finger_label, [phalanx_0_candidates, phalanx_1_candidates, phalanx_2_candidates])
_FINGER_TEMPLATES = (
    ('Thumb',  ('finger0',  'bip01_{s}_finger0'),  ('finger01', 'bip01_{s}_finger01'), ('finger02', 'bip01_{s}_finger02')),
    ('Index',  ('finger1',  'bip01_{s}_finger1'),  ('finger11', 'bip01_{s}_finger11'), ('finger12', 'bip01_{s}_finger12')),
    ('Middle', ('finger2',  'bip01_{s}_finger2'),  ('finger21', 'bip01_{s}_finger21'), ('finger22', 'bip01_{s}_finger22')),
    ('Ring',   ('finger3',  'bip01_{s}_finger3'),  ('finger31', 'bip01_{s}_finger31'), ('finger32', 'bip01_{s}_finger32')),
    ('Pinky',  ('finger4',  'bip01_{s}_finger4'),  ('finger41', 'bip01_{s}_finger41'), ('finger42', 'bip01_{s}_finger42')),
)

_HUD_HANDS_CACHE = None


def scan_hud_hands(force_refresh=False, include_all_gamedatas=False):
    """Scan gamedata/meshes for HUD hands (.ogf / .object with 'hand' in name/path)."""
    global _HUD_HANDS_CACHE

    labeled_dirs = []
    seen_dirs = set()
    for gd_name, mdir, _ in utils.ie.get_all_sub_dirs('meshes', include_secondary=include_all_gamedatas):
        k = mdir.lower()
        if k not in seen_dirs:
            seen_dirs.add(k)
            labeled_dirs.append((gd_name, mdir))

    if not labeled_dirs:
        for mdir in anim.get_meshes_folders(include_secondary=include_all_gamedatas):
            k = mdir.lower()
            if k not in seen_dirs:
                seen_dirs.add(k)
                gd_name = os.path.basename(os.path.dirname(mdir.rstrip(os.sep))) or 'Gamedata'
                labeled_dirs.append((gd_name, mdir))

    if not labeled_dirs:
        _HUD_HANDS_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((d.lower(), int(os.path.getmtime(d))) for _, d in labeled_dirs))
    if not force_refresh and _HUD_HANDS_CACHE and _HUD_HANDS_CACHE[0] == sig:
        return _HUD_HANDS_CACHE[1]

    show_prefix = len(labeled_dirs) > 1
    entries = []
    seen = set()
    for gd_name, mdir in labeled_dirs:
        for dirpath, _, filenames in os.walk(mdir):
            for fn in sorted(filenames):
                low = fn.lower()
                if not (low.endswith('.ogf') or low.endswith('.object')):
                    continue
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, mdir).replace('\\', '/')
                rel_low = rel.lower()
                # Match HUD hands (wpn_hand*, *hands*, *hand_*) excluding world props like hand_radio
                if 'hand' not in rel_low:
                    continue
                if any(skip in rel_low for skip in ('radio', 'grenade', 'clock', 'watch', 'flashlight')):
                    continue
                key = (gd_name.lower(), rel_low) if show_prefix else rel_low
                if key in seen:
                    continue
                seen.add(key)
                stem = os.path.splitext(fn)[0]
                disp = f'[{gd_name}] {stem}' if show_prefix else stem
                entries.append((full, disp, rel))

    entries.sort(key=lambda x: x[1].lower())
    _HUD_HANDS_CACHE = (sig, entries)
    return entries


def is_hud_hands_armature(arm_obj):
    """Return True if arm_obj is a S.T.A.L.K.E.R. HUD hands rig (l_hand/r_hand without full-body legs)."""
    if arm_obj is None or arm_obj.type != 'ARMATURE' or not arm_obj.data:
        return False
    bmap = ik_rig._find_bone_name_map(arm_obj.data)
    has_arms = ('l_hand' in bmap and 'l_forearm' in bmap) or ('r_hand' in bmap and 'r_forearm' in bmap)
    has_legs = ('bip01_l_thigh' in bmap or 'bip01_r_thigh' in bmap)
    return bool(has_arms and not has_legs)


def _resolve_finger_chains(bmap, side):
    """Return list of (finger_name, [orig_bone_0, orig_bone_1, orig_bone_2]) for side 'L' or 'R'."""
    s = side.lower()
    chains = []
    for fname, c0, c1, c2 in _FINGER_TEMPLATES:
        resolved = []
        for cands in (c0, c1, c2):
            hit = None
            for tmpl in cands:
                key = f'{s}_{tmpl}' if '{s}' not in tmpl else tmpl.format(s=s)
                if key in bmap:
                    hit = bmap[key]
                    break
            if hit:
                resolved.append(hit)
        if resolved:
            chains.append((fname, resolved))
    return chains


def _compute_palm_inward_dir(ebones, bmap, side, hand_name, chains):
    """Compute world/armature-space unit vector pointing inward from the palm (direction fingers curl)."""
    hand_pos = ebones[hand_name].head.copy()
    by_name = {fname: bones for fname, bones in chains}
    idx_bones = by_name.get('Index')
    pnk_bones = by_name.get('Pinky')
    mid_bones = by_name.get('Middle') or idx_bones

    if idx_bones and pnk_bones and mid_bones:
        p_idx = ebones[idx_bones[0]].head
        p_pnk = ebones[pnk_bones[0]].head
        p_mid = ebones[mid_bones[0]].head
        across = p_pnk - p_idx
        along = p_mid - hand_pos
        n = across.cross(along)
        if n.length > 1e-5:
            n.normalize()
            # Ensure normal points inward toward body center (X=0):
            # Left hand is at X < 0 -> inward is +X; Right hand is at X > 0 -> inward is -X
            expected_x = 1.0 if side == 'L' else -1.0
            if n.x * expected_x < 0.0:
                n = -n
            return n

    return mathutils.Vector((1.0 if side == 'L' else -1.0, 0.0, 0.0))


def create_hud_hands_ik_rig(arm_obj, default_influence=1.0, auto_snap=True, hide_orig_bones=True):
    """Build non-destructive 2-bone IK arms + properly aligned finger curl chains on HUD hands."""
    if arm_obj is None or arm_obj.type != 'ARMATURE':
        raise ValueError('Active object must be a HUD Hands Armature')
    if not is_hud_hands_armature(arm_obj):
        raise ValueError(f'Armature "{arm_obj.name}" is not a HUD Hands skeleton (expected l_hand / r_hand)')

    if ik_rig.has_ik_rig(arm_obj):
        ik_rig.remove_stalker_ik_rig(arm_obj)

    view_layer = bpy.context.view_layer
    prev_active = view_layer.objects.active
    prev_mode = arm_obj.mode if prev_active == arm_obj else 'OBJECT'
    prev_selected = [o for o in view_layer.objects if o.select_get()]

    if prev_active and prev_active.mode != 'OBJECT':
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except RuntimeError:
            pass

    for o in view_layer.objects:
        o.select_set(False)
    arm_obj.select_set(True)
    view_layer.objects.active = arm_obj

    pole_angles = {}
    created_ctrl_names = []
    created_mch_names = []
    built_arms = []
    finger_bindings = []  # [(orig_bone_name, mch_bone_name)]
    finger_ctrl_names = []

    try:
        bpy.ops.object.mode_set(mode='EDIT')
        arm_data = arm_obj.data
        ebones = arm_data.edit_bones
        bmap = ik_rig._find_bone_name_map(arm_data)
        forward = mathutils.Vector((0.0, 1.0, 0.0))

        # 1. Master Root Control at origin (drives bip01 non-destructively)
        root_ctrl = ebones.new(ik_rig.ROOT_CTRL_NAME)
        root_ctrl.head = mathutils.Vector((0.0, 0.0, 0.0))
        root_ctrl.tail = forward * 0.18
        root_ctrl.use_deform = False
        created_ctrl_names.append(ik_rig.ROOT_CTRL_NAME)

        # 2. Left & Right Arm 2-bone IK + Aligned Finger Chains
        for arm_key, spec in HUD_ARM_SPECS.items():
            if not all(spec[k] in bmap for k in ('upper', 'lower', 'end')):
                continue

            eb_upper = ebones[bmap[spec['upper']]]
            eb_lower = ebones[bmap[spec['lower']]]
            eb_end = ebones[bmap[spec['end']]]
            eb_parent = ebones.get(bmap.get(spec['parent'], '')) if spec.get('parent') else eb_upper.parent

            a = eb_upper.head.copy()
            b = eb_lower.head.copy()
            c = eb_end.head.copy()
            if (b - a).length < 1e-4 or (c - b).length < 1e-4:
                continue

            fallback_dir = mathutils.Vector(spec['pole_fallback']).normalized()
            pole_dir = ik_rig._compute_pole_direction(a, b, c, fallback_dir)
            pole_pos = b + pole_dir * spec['pole_dist']

            # Connected IK solver bones (hidden in MCH layer)
            ik_up = ebones.new(spec['ik_upper'])
            ik_up.head = a
            ik_up.tail = b
            ik_up.parent = eb_parent
            ik_up.use_connect = False
            ik_up.use_deform = False
            ik_rig._align_bone_x_to_dir(ik_up, pole_dir)

            ik_lo = ebones.new(spec['ik_lower'])
            ik_lo.head = b
            ik_lo.tail = c
            ik_lo.parent = ik_up
            ik_lo.use_connect = True
            ik_lo.use_deform = False
            ik_rig._align_bone_x_to_dir(ik_lo, pole_dir)

            pole_angles[arm_key] = ik_rig._compute_signed_pole_angle(ik_up, pole_pos)

            # Hand IK Target
            ik_tgt = ebones.new(spec['ik_target'])
            ik_tgt.head = c
            ik_tgt.tail = c + forward * 0.08
            ik_tgt.parent = root_ctrl
            ik_tgt.use_deform = False

            # Elbow Pole Target
            ik_pole = ebones.new(spec['ik_pole'])
            ik_pole.head = pole_pos
            ik_pole.tail = pole_pos + pole_dir * 0.08
            ik_pole.parent = root_ctrl
            ik_pole.use_deform = False

            # Hidden MCH bones preserving exact original bone rest transforms
            mch_up = ebones.new(spec['mch_upper'])
            ik_rig._copy_edit_bone_transform(mch_up, eb_upper)
            mch_up.parent = ik_up
            mch_up.use_deform = False

            mch_lo = ebones.new(spec['mch_lower'])
            ik_rig._copy_edit_bone_transform(mch_lo, eb_lower)
            mch_lo.parent = ik_lo
            mch_lo.use_deform = False

            mch_end = ebones.new(spec['mch_end'])
            ik_rig._copy_edit_bone_transform(mch_end, eb_end)
            mch_end.parent = ik_tgt
            mch_end.use_deform = False

            created_ctrl_names.extend([spec['ik_target'], spec['ik_pole']])
            created_mch_names.extend([
                spec['ik_upper'], spec['ik_lower'],
                spec['mch_upper'], spec['mch_lower'], spec['mch_end'],
            ])
            built_arms.append(arm_key)

            # 3. Clean Aligned Finger Chains (local +Y along finger, local +Z toward palm -> R+X+X curls!)
            side = spec['side']
            chains = _resolve_finger_chains(bmap, side)
            palm_inward = _compute_palm_inward_dir(ebones, bmap, side, bmap[spec['end']], chains)

            # Find palm center for thumb curl direction
            by_name = {fn: bs for fn, bs in chains}
            if 'Index' in by_name and 'Pinky' in by_name:
                palm_center = (ebones[by_name['Index'][0]].head + ebones[by_name['Pinky'][0]].head) * 0.5
            else:
                palm_center = eb_end.head.copy() + palm_inward * 0.04

            for fname, orig_bones in chains:
                # Compute one shared knuckle hinge axis (local +X) for all 3 phalanges of this finger
                first_head = ebones[orig_bones[0]].head.copy()
                last_head = ebones[orig_bones[-1]].head.copy()
                finger_dir = last_head - first_head
                if finger_dir.length < 1e-4:
                    finger_dir = forward
                else:
                    finger_dir.normalize()

                if fname == 'Thumb':
                    curl_vec = (palm_center + palm_inward * 0.03) - first_head
                    if curl_vec.length < 1e-4:
                        curl_vec = palm_inward
                    else:
                        curl_vec.normalize()
                else:
                    curl_vec = palm_inward

                # local +X = local +Y (finger_dir) x local +Z (curl_vec) -> +X rotation curls inward!
                hinge_x = finger_dir.cross(curl_vec)
                if hinge_x.length < 1e-5:
                    hinge_x = mathutils.Vector((0.0, 0.0, 1.0))
                else:
                    hinge_x.normalize()

                prev_ctrl = eb_end  # Parent finger base directly to l_hand / r_hand (works in both IK & FK!)
                for idx, orig_bn in enumerate(orig_bones):
                    eb_orig = ebones[orig_bn]
                    p_head = eb_orig.head.copy()
                    if idx + 1 < len(orig_bones):
                        p_tail = ebones[orig_bones[idx + 1]].head.copy()
                    else:
                        # Tip phalanx: extrapolate direction from previous segment
                        if idx > 0:
                            prev_seg = p_head - ebones[orig_bones[idx - 1]].head
                            seg_len = max(0.018, prev_seg.length * 0.78)
                            p_tail = p_head + prev_seg.normalized() * seg_len
                        else:
                            p_tail = p_head + forward * 0.025

                    if (p_tail - p_head).length < 1e-4:
                        p_tail = p_head + forward * 0.02

                    ctrl_name = f'{FINGER_PREFIX}{side}_{fname}_{idx + 1:02d}'
                    eb_f = ebones.new(ctrl_name)
                    eb_f.head = p_head
                    eb_f.tail = p_tail
                    eb_f.parent = prev_ctrl
                    eb_f.use_connect = (idx > 0)
                    eb_f.use_deform = False

                    ik_rig._align_bone_x_to_dir(eb_f, hinge_x)

                    # Hidden MCH preserving original crooked bone's exact rest orientation
                    mch_f_name = f'{ik_rig.MCH_PREFIX}Finger_{side}_{fname}_{idx + 1:02d}'
                    eb_mf = ebones.new(mch_f_name)
                    ik_rig._copy_edit_bone_transform(eb_mf, eb_orig)
                    eb_mf.parent = eb_f
                    eb_mf.use_deform = False

                    created_ctrl_names.append(ctrl_name)
                    created_mch_names.append(mch_f_name)
                    finger_ctrl_names.append((ctrl_name, spec['palette']))
                    finger_bindings.append((orig_bn, mch_f_name))
                    prev_ctrl = eb_f

        # Switch to POSE mode to assign collections, colors, exportable=False, and constraints
        bpy.ops.object.mode_set(mode='POSE')
        arm_data = arm_obj.data
        bmap = ik_rig._find_bone_name_map(arm_data)
        pbones = arm_obj.pose.bones

        col_orig = ik_rig._get_or_create_bone_collection(arm_data, ik_rig.ORIG_COLLECTION_NAME, is_visible=not hide_orig_bones)
        col_ik = ik_rig._get_or_create_bone_collection(arm_data, ik_rig.IK_COLLECTION_NAME, is_visible=True)
        col_mch = ik_rig._get_or_create_bone_collection(arm_data, ik_rig.MCH_COLLECTION_NAME, is_visible=False)

        if col_orig is not None:
            for b in arm_data.bones:
                if not ik_rig._is_las_bone_name(b.name):
                    ik_rig._assign_bone_collection(arm_data, b.name, col_orig)

        for bn in created_ctrl_names:
            ik_rig._mark_non_exportable(arm_data, bn)
            ik_rig._assign_bone_collection(arm_data, bn, col_ik)

        for bn in created_mch_names:
            ik_rig._mark_non_exportable(arm_data, bn)
            ik_rig._assign_bone_collection(arm_data, bn, col_mch)

        # Link root bone (bip01) to LAS_IK_Root
        if ik_rig.ROOT_CTRL_NAME in pbones:
            ik_rig._set_pose_bone_color(pbones[ik_rig.ROOT_CTRL_NAME], 'THEME09')
            skel_root = ik_rig._find_skeleton_root_bone(arm_data, bmap)
            if skel_root and skel_root in pbones:
                rcon = pbones[skel_root].constraints.new(type='CHILD_OF')
                rcon.name = ik_rig.CON_PREFIX + 'ROOT_FOLLOW'
                rcon.target = arm_obj
                rcon.subtarget = ik_rig.ROOT_CTRL_NAME
                rcon.use_location_x = rcon.use_location_y = rcon.use_location_z = True
                rcon.use_rotation_x = rcon.use_rotation_y = rcon.use_rotation_z = True
                rcon.use_scale_x = rcon.use_scale_y = rcon.use_scale_z = False
                rcon.inverse_matrix = arm_data.bones[ik_rig.ROOT_CTRL_NAME].matrix_local.inverted()

        # Wire arm IK + COPY_ROTATION
        for arm_key in built_arms:
            spec = HUD_ARM_SPECS[arm_key]
            ik_rig._set_pose_bone_color(pbones[spec['ik_target']], spec['palette'])
            ik_rig._set_pose_bone_color(pbones[spec['ik_pole']], spec['palette'])

            pb_lo = pbones[spec['ik_lower']]
            ik_con = pb_lo.constraints.new(type='IK')
            ik_con.name = ik_rig.CON_PREFIX + 'SOLVER'
            ik_con.target = arm_obj
            ik_con.subtarget = spec['ik_target']
            ik_con.pole_target = arm_obj
            ik_con.pole_subtarget = spec['ik_pole']
            ik_con.pole_angle = pole_angles.get(arm_key, 0.0)
            ik_con.chain_count = 2
            ik_con.use_tail = True

            for orig_k, mch_k in (('upper', 'mch_upper'), ('lower', 'mch_lower'), ('end', 'mch_end')):
                orig_name = bmap[spec[orig_k]]
                con = pbones[orig_name].constraints.new(type='COPY_ROTATION')
                con.name = f'{ik_rig.CON_PREFIX}{arm_key}'
                con.target = arm_obj
                con.subtarget = spec[mch_k]
                con.target_space = 'WORLD'
                con.owner_space = 'WORLD'
                con.influence = float(default_influence)

        # Wire aligned finger controls
        for ctrl_name, pal in finger_ctrl_names:
            if ctrl_name in pbones:
                ik_rig._set_pose_bone_color(pbones[ctrl_name], pal)
        for orig_bn, mch_bn in finger_bindings:
            con = pbones[orig_bn].constraints.new(type='COPY_ROTATION')
            con.name = f'{ik_rig.CON_PREFIX}fingers'
            con.target = arm_obj
            con.subtarget = mch_bn
            con.target_space = 'WORLD'
            con.owner_space = 'WORLD'
            con.influence = float(default_influence)

        arm_obj['las_hud_rig'] = True
        arm_obj.show_in_front = True
        view_layer.update()

        if auto_snap and built_arms:
            snap_hud_ik_to_pose(arm_obj)

    finally:
        if not built_arms:
            try:
                bpy.ops.object.mode_set(mode='OBJECT')
            except RuntimeError:
                pass
            for o in view_layer.objects:
                o.select_set(o in prev_selected)
            if prev_active:
                view_layer.objects.active = prev_active
                if prev_mode != 'OBJECT':
                    try:
                        bpy.ops.object.mode_set(mode=prev_mode)
                    except RuntimeError:
                        pass

    return {
        'arms': built_arms,
        'fingers': len(finger_bindings),
        'controls': created_ctrl_names,
    }


def snap_hud_ik_to_pose(arm_obj):
    """Snap HUD arm IK targets & poles onto the current underlying animated pose."""
    if not ik_rig.has_ik_rig(arm_obj):
        raise ValueError('Build HUD Hands IK Rig first')

    view_layer = bpy.context.view_layer
    arm_data = arm_obj.data
    bmap = ik_rig._find_bone_name_map(arm_data)
    pbones = arm_obj.pose.bones

    muted_prev = []
    for pb in pbones:
        for con in pb.constraints:
            if con.name.startswith(ik_rig.CON_PREFIX) and con.type in ('COPY_ROTATION', 'CHILD_OF'):
                muted_prev.append((con, con.mute))
                con.mute = True
    view_layer.update()

    snapped = 0
    try:
        samples = {}
        for arm_key, spec in HUD_ARM_SPECS.items():
            if spec['ik_target'] not in pbones or spec['upper'] not in bmap:
                continue
            pb_up = pbones[bmap[spec['upper']]]
            pb_lo = pbones[bmap[spec['lower']]]
            pb_end = pbones[bmap[spec['end']]]
            samples[arm_key] = {
                'a': pb_up.matrix.translation.copy(),
                'b': pb_lo.matrix.translation.copy(),
                'c': pb_end.matrix.translation.copy(),
                'end_rot': pb_end.matrix.to_3x3().copy(),
                'up_rot': pb_up.matrix.to_3x3().copy(),
            }

        if ik_rig.ROOT_CTRL_NAME in pbones:
            pb_root = pbones[ik_rig.ROOT_CTRL_NAME]
            pb_root.location = (0.0, 0.0, 0.0)
            pb_root.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
            pb_root.rotation_euler = (0.0, 0.0, 0.0)
            pb_root.scale = (1.0, 1.0, 1.0)
        view_layer.update()

        for arm_key, data in samples.items():
            spec = HUD_ARM_SPECS[arm_key]
            pb_tgt = pbones[spec['ik_target']]
            pb_pole = pbones[spec['ik_pole']]
            mch_end_bone = arm_data.bones[spec['mch_end']]

            r_ctrl_rest = pb_tgt.bone.matrix_local.to_3x3()
            r_mch_rest = mch_end_bone.matrix_local.to_3x3()
            r_ctrl_pose = data['end_rot'] @ r_mch_rest.inverted() @ r_ctrl_rest
            pb_tgt.matrix = mathutils.Matrix.Translation(data['c']) @ r_ctrl_pose.to_4x4()

            a, b, c = data['a'], data['b'], data['c']
            ac = c - a
            if ac.length_squared > 1e-8:
                t = (b - a).dot(ac) / ac.length_squared
                bend = b - (a + ac * t)
            else:
                bend = mathutils.Vector((0.0, 0.0, 0.0))

            if bend.length > 0.005:
                pole_dir = bend.normalized()
            else:
                rest_up_bone = arm_data.bones[bmap[spec['upper']]]
                rest_pole_dir = (pb_pole.bone.head_local - arm_data.bones[bmap[spec['lower']]].head_local).normalized()
                delta_rot = data['up_rot'] @ rest_up_bone.matrix_local.to_3x3().inverted()
                pole_dir = (delta_rot @ rest_pole_dir).normalized()

            pole_pos = b + pole_dir * spec['pole_dist']
            pb_pole.matrix = (
                mathutils.Matrix.Translation(pole_pos)
                @ pb_pole.bone.matrix_local.to_3x3().to_4x4()
            )
            snapped += 1
    finally:
        for con, was_muted in muted_prev:
            con.mute = was_muted
        view_layer.update()

    return snapped
