# standart modules
import math

# blender modules
import bpy
import mathutils


IK_COLLECTION_NAME = 'LAS_IK'
MCH_COLLECTION_NAME = 'LAS_IK_MCH'
ORIG_COLLECTION_NAME = 'XRay_Bones'

IK_PREFIX = 'LAS_IK_'
POLE_PREFIX = 'LAS_Pole_'
MCH_PREFIX = 'LAS_MCH_'
CON_PREFIX = 'LAS_IK_'

# Standard S.T.A.L.K.E.R. humanoid skeleton bone mapping (lowercase lookup -> canonical name)
LIMB_SPECS = {
    'arm_l': {
        'label': 'Left Arm',
        'parent': 'bip01_l_clavicle',
        'upper': 'bip01_l_upperarm',
        'lower': 'bip01_l_forearm',
        'end': 'bip01_l_hand',
        'ik_upper': 'LAS_IK_UpperArm_L',
        'ik_lower': 'LAS_IK_ForeArm_L',
        'ik_target': 'LAS_IK_Hand_L',
        'ik_pole': 'LAS_Pole_Elbow_L',
        'mch_upper': 'LAS_MCH_UpperArm_L',
        'mch_lower': 'LAS_MCH_ForeArm_L',
        'mch_end': 'LAS_MCH_Hand_L',
        'palette': 'THEME04',  # Blue
        'pole_fallback_sign': -1.0,  # Elbows bend backward (-forward)
        'pole_dist': 0.55,
    },
    'arm_r': {
        'label': 'Right Arm',
        'parent': 'bip01_r_clavicle',
        'upper': 'bip01_r_upperarm',
        'lower': 'bip01_r_forearm',
        'end': 'bip01_r_hand',
        'ik_upper': 'LAS_IK_UpperArm_R',
        'ik_lower': 'LAS_IK_ForeArm_R',
        'ik_target': 'LAS_IK_Hand_R',
        'ik_pole': 'LAS_Pole_Elbow_R',
        'mch_upper': 'LAS_MCH_UpperArm_R',
        'mch_lower': 'LAS_MCH_ForeArm_R',
        'mch_end': 'LAS_MCH_Hand_R',
        'palette': 'THEME01',  # Red
        'pole_fallback_sign': -1.0,
        'pole_dist': 0.55,
    },
    'leg_l': {
        'label': 'Left Leg',
        'parent': 'bip01_pelvis',
        'upper': 'bip01_l_thigh',
        'lower': 'bip01_l_calf',
        'end': 'bip01_l_foot',
        'toe': 'bip01_l_toe0',
        'ik_upper': 'LAS_IK_Thigh_L',
        'ik_lower': 'LAS_IK_Calf_L',
        'ik_target': 'LAS_IK_Foot_L',
        'ik_pole': 'LAS_Pole_Knee_L',
        'mch_upper': 'LAS_MCH_Thigh_L',
        'mch_lower': 'LAS_MCH_Calf_L',
        'mch_end': 'LAS_MCH_Foot_L',
        'palette': 'THEME04',  # Blue
        'pole_fallback_sign': 1.0,  # Knees bend forward (+forward)
        'pole_dist': 0.60,
    },
    'leg_r': {
        'label': 'Right Leg',
        'parent': 'bip01_pelvis',
        'upper': 'bip01_r_thigh',
        'lower': 'bip01_r_calf',
        'end': 'bip01_r_foot',
        'toe': 'bip01_r_toe0',
        'ik_upper': 'LAS_IK_Thigh_R',
        'ik_lower': 'LAS_IK_Calf_R',
        'ik_target': 'LAS_IK_Foot_R',
        'ik_pole': 'LAS_Pole_Knee_R',
        'mch_upper': 'LAS_MCH_Thigh_R',
        'mch_lower': 'LAS_MCH_Calf_R',
        'mch_end': 'LAS_MCH_Foot_R',
        'palette': 'THEME01',  # Red
        'pole_fallback_sign': 1.0,
        'pole_dist': 0.60,
    },
}

HEAD_SPEC = {
    'neck': 'bip01_neck',
    'head': 'bip01_head',
    'head_candidates': ('bip01_head', 'bip01_head1', 'head', 'helmet', 'bip01_neck'),
    'ik_aim': 'LAS_IK_HeadAim',
    'ik_target': 'LAS_IK_LookAt',
    'mch_head': 'LAS_MCH_Head',
    'palette': 'THEME09',  # Yellow
}

EYES_SPEC = {
    'left_candidates': ('eye_left', 'bip01_l_eye', 'l_eye', 'eye_l'),
    'right_candidates': ('eye_right', 'bip01_r_eye', 'r_eye', 'eye_r'),
    'ik_target': 'LAS_IK_Eyes',
    'aim_l': 'LAS_IK_EyeAim_L',
    'aim_r': 'LAS_IK_EyeAim_R',
    'mch_l': 'LAS_MCH_Eye_L',
    'mch_r': 'LAS_MCH_Eye_R',
    'palette': 'THEME06',  # Cyan / Eye Gaze
}

PELVIS_SPEC = {
    'pelvis': 'bip01_pelvis',
    'ik_ctrl': 'LAS_IK_Pelvis',
    'mch_pelvis': 'LAS_MCH_Pelvis',
    'palette': 'THEME03',  # Green (COG / Hips)
}

ROOT_CTRL_NAME = 'LAS_IK_Root'


def _find_skeleton_root_bone(arm_data, bmap):
    """Find the top-most original X-Ray skeleton root bone (e.g. root_stalker or bip01)."""
    for candidate in ('bip01_pelvis', 'bip01', 'root_stalker'):
        actual = bmap.get(candidate)
        if actual and actual in arm_data.bones:
            b = arm_data.bones[actual]
            while b.parent is not None and not _is_las_bone_name(b.parent.name):
                b = b.parent
            return b.name
    for b in arm_data.bones:
        if not _is_las_bone_name(b.name) and b.parent is None:
            return b.name
    return None


def _is_las_bone_name(name):
    return (
        name.startswith(IK_PREFIX)
        or name.startswith(POLE_PREFIX)
        or name.startswith(MCH_PREFIX)
        or name.startswith('LAS_Finger_')
    )


def _find_bone_name_map(arm_data):
    """Case-insensitive bone name lookup map {lower: actual_name}."""
    return {b.name.lower(): b.name for b in arm_data.bones}


def has_ik_rig(arm_obj):
    if arm_obj is None or arm_obj.type != 'ARMATURE' or not arm_obj.data:
        return False
    return any(_is_las_bone_name(b.name) for b in arm_obj.data.bones)


def detect_supported_limbs(arm_obj):
    """Return list of limb keys present in arm_obj."""
    if arm_obj is None or arm_obj.type != 'ARMATURE' or not arm_obj.data:
        return []
    bmap = _find_bone_name_map(arm_obj.data)
    found = []
    for key, spec in LIMB_SPECS.items():
        if spec['upper'] in bmap and spec['lower'] in bmap and spec['end'] in bmap:
            found.append(key)
    return found


def _get_or_create_bone_collection(arm_data, name, is_visible=True):
    if not hasattr(arm_data, 'collections'):
        return None
    col = arm_data.collections.get(name)
    if col is None:
        col = arm_data.collections.new(name)
    col.is_visible = is_visible
    return col


def _assign_bone_collection(arm_data, bone_name, col):
    if col is None:
        return
    bone = arm_data.bones.get(bone_name)
    if bone is None:
        return
    # Remove from other collections first so visibility toggles work cleanly
    for existing in list(bone.collections):
        existing.unassign(bone)
    col.assign(bone)


def _detect_character_forward(ebones, bmap):
    """Detect character forward unit vector in armature local space (typically +Y in S.T.A.L.K.E.R.)."""
    for foot_k, toe_k in (('bip01_l_foot', 'bip01_l_toe0'), ('bip01_r_foot', 'bip01_r_toe0')):
        fn = bmap.get(foot_k)
        tn = bmap.get(toe_k)
        if fn and tn:
            v = ebones[tn].head - ebones[fn].head
            v.z = 0.0
            if v.length > 1e-3:
                return v.normalized()
    return mathutils.Vector((0.0, 1.0, 0.0))


def _compute_pole_direction(a, b, c, fallback_dir):
    """Compute exact geometric bend unit vector in the plane of (A, B, C).

    Returns unit vector perpendicular to (C - A) pointing toward the mid-joint B.
    Falls back to `fallback_dir` (projected perpendicular to C - A) if limb is straight.
    """
    ac = c - a
    ac_len_sq = ac.length_squared
    if ac_len_sq < 1e-8:
        return fallback_dir.normalized()

    t = (b - a).dot(ac) / ac_len_sq
    proj = a + ac * t
    bend = b - proj
    if bend.length > 0.004:
        return bend.normalized()

    ac_n = ac.normalized()
    fb = fallback_dir - ac_n * fallback_dir.dot(ac_n)
    if fb.length > 1e-4:
        return fb.normalized()
    return mathutils.Vector((0.0, 1.0, 0.0))


def _align_bone_x_to_dir(ebone, target_x_dir):
    """Orient ebone roll so its local +X axis points directly along target_x_dir.

    In Blender EditBone.align_roll(v), +Z is aligned toward v.
    For a right-handed basis (X, Y, Z), Z = X x Y, so passing (target_x_dir x bone_y)
    aligns local +X straight onto target_x_dir!
    """
    bone_y = (ebone.tail - ebone.head).normalized()
    z_vec = target_x_dir.cross(bone_y)
    if z_vec.length > 1e-6:
        ebone.align_roll(z_vec.normalized())


def _compute_signed_pole_angle(upper_ebone, pole_pos):
    """Compute exact IK pole_angle so upper_ebone's local +X matches pole_pos with zero rest twist."""
    bone_y = (upper_ebone.tail - upper_ebone.head).normalized()
    bone_x = upper_ebone.x_axis.normalized()

    pole_vec = pole_pos - upper_ebone.head
    pole_perp = pole_vec - bone_y * pole_vec.dot(bone_y)
    if pole_perp.length < 1e-6:
        return 0.0
    pole_perp.normalize()

    dot = max(-1.0, min(1.0, bone_x.dot(pole_perp)))
    angle = math.acos(dot)
    # Positive pole_angle rotates counter-clockwise around +Y (right-hand rule)
    if bone_x.cross(pole_perp).dot(bone_y) < 0.0:
        angle = -angle
    return angle


def _copy_edit_bone_transform(dst, src):
    dst.head = src.head.copy()
    dst.tail = src.tail.copy()
    dst.roll = src.roll


def _set_pose_bone_color(pbone, palette_name):
    if hasattr(pbone, 'color') and hasattr(pbone.color, 'palette'):
        try:
            pbone.color.palette = palette_name
        except TypeError:
            pass


def _mark_non_exportable(arm_data, bone_name):
    bone = arm_data.bones.get(bone_name)
    if bone is None:
        return
    bone.use_deform = False
    if hasattr(bone, 'xray') and hasattr(bone.xray, 'exportable'):
        bone.xray.exportable = False


def _find_head_bone_name(arm_obj, bmap):
    """Find the active head/helmet bone on arm_obj (handles standard bip01_head + custom helmeted rigs)."""
    # Collect meshes deformed by this armature to check if bip01_head actually has weights
    child_meshes = [
        o for o in bpy.data.objects
        if o.type == 'MESH' and o.data is not None and (
            o.parent == arm_obj or any(m.type == 'ARMATURE' and m.object == arm_obj for m in o.modifiers)
        )
    ]

    def _has_weights(bone_name):
        if not child_meshes:
            return True
        for mobj in child_meshes:
            vg = mobj.vertex_groups.get(bone_name)
            if vg is None:
                continue
            idx = vg.index
            for v in mobj.data.vertices:
                for g in v.groups:
                    if g.group == idx and g.weight > 0.05:
                        return True
        return False

    first_existing = None
    for cand in HEAD_SPEC['head_candidates']:
        actual = bmap.get(cand)
        if actual:
            if first_existing is None:
                first_existing = actual
            if _has_weights(actual):
                return actual
    return first_existing


def create_stalker_ik_rig(arm_obj, default_limb_influence=1.0, default_head_influence=1.0, auto_snap=True):
    """Build a non-destructive IK control layer on top of an imported S.T.A.L.K.E.R. skeleton.

    Original bip01_* bones are NEVER modified in Edit Mode; they are driven purely via
    removable COPY_ROTATION constraints from hidden LAS_MCH_* mechanism bones so that
    imported .omf animations and X-Ray export remain 100% intact.
    """
    if arm_obj is None or arm_obj.type != 'ARMATURE':
        raise ValueError('Active object must be a Character Armature')

    if has_ik_rig(arm_obj):
        remove_stalker_ik_rig(arm_obj)

    supported = detect_supported_limbs(arm_obj)
    if not supported:
        raise ValueError(
            f'Armature "{arm_obj.name}" does not contain standard S.T.A.L.K.E.R. bip01_* limb bones'
        )

    view_layer = bpy.context.view_layer
    prev_active = view_layer.objects.active
    prev_mode = arm_obj.mode if prev_active == arm_obj else 'OBJECT'
    prev_selected = [o for o in view_layer.objects if o.select_get()]

    # Ensure we can enter EDIT mode cleanly on arm_obj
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
    created_ik_ctrl_names = []
    created_mch_names = []
    built_limbs = []
    has_head = False
    has_eyes = False
    has_pelvis = False
    eye_bones_found = []

    try:
        bpy.ops.object.mode_set(mode='EDIT')
        arm_data = arm_obj.data
        ebones = arm_data.edit_bones
        bmap = _find_bone_name_map(arm_data)
        forward = _detect_character_forward(ebones, bmap)

        # 1. Master IK Root Control at armature origin (moves ENTIRE character + all IK targets)
        root_ctrl = ebones.new(ROOT_CTRL_NAME)
        root_ctrl.head = mathutils.Vector((0.0, 0.0, 0.0))
        root_ctrl.tail = forward * 0.25
        root_ctrl.use_deform = False
        created_ik_ctrl_names.append(ROOT_CTRL_NAME)

        # 1b. Pelvis / Torso COG Control (moves/rotates torso independently while feet stay planted)
        if PELVIS_SPEC['pelvis'] in bmap:
            eb_pelv = ebones[bmap[PELVIS_SPEC['pelvis']]]
            pelv_ctrl = ebones.new(PELVIS_SPEC['ik_ctrl'])
            pelv_ctrl.head = eb_pelv.head.copy()
            pelv_ctrl.tail = eb_pelv.head + forward * 0.24
            pelv_ctrl.align_roll(mathutils.Vector((0.0, 0.0, 1.0)))
            pelv_ctrl.parent = root_ctrl
            pelv_ctrl.use_deform = False

            mch_pelv = ebones.new(PELVIS_SPEC['mch_pelvis'])
            _copy_edit_bone_transform(mch_pelv, eb_pelv)
            mch_pelv.parent = pelv_ctrl
            mch_pelv.use_deform = False

            created_ik_ctrl_names.append(PELVIS_SPEC['ik_ctrl'])
            created_mch_names.append(PELVIS_SPEC['mch_pelvis'])
            has_pelvis = True

        # 2. Build 2-bone IK chains + targets + poles + MCH retarget bones per limb
        for limb_key in supported:
            spec = LIMB_SPECS[limb_key]
            eb_upper = ebones[bmap[spec['upper']]]
            eb_lower = ebones[bmap[spec['lower']]]
            eb_end = ebones[bmap[spec['end']]]
            eb_parent = ebones.get(bmap.get(spec['parent'], '')) if spec.get('parent') else eb_upper.parent

            a = eb_upper.head.copy()
            b = eb_lower.head.copy()
            c = eb_end.head.copy()

            if (b - a).length < 1e-4 or (c - b).length < 1e-4:
                continue

            fallback_dir = forward * spec['pole_fallback_sign']
            pole_dir = _compute_pole_direction(a, b, c, fallback_dir)
            pole_pos = b + pole_dir * spec['pole_dist']

            # Connected IK solver bones (hidden in MCH layer)
            ik_up = ebones.new(spec['ik_upper'])
            ik_up.head = a
            ik_up.tail = b
            ik_up.parent = eb_parent
            ik_up.use_connect = False
            ik_up.use_deform = False
            _align_bone_x_to_dir(ik_up, pole_dir)

            ik_lo = ebones.new(spec['ik_lower'])
            ik_lo.head = b
            ik_lo.tail = c
            ik_lo.parent = ik_up
            ik_lo.use_connect = True
            ik_lo.use_deform = False
            _align_bone_x_to_dir(ik_lo, pole_dir)

            pole_angles[limb_key] = _compute_signed_pole_angle(ik_up, pole_pos)

            # Visible IK Target control (Hand or Foot)
            ik_tgt = ebones.new(spec['ik_target'])
            ik_tgt.head = c
            if 'toe' in spec and spec['toe'] in bmap:
                toe_head = ebones[bmap[spec['toe']]].head
                if (toe_head - c).length > 0.02:
                    ik_tgt.tail = toe_head.copy()
                else:
                    ik_tgt.tail = c + forward * 0.16
            else:
                out_dir = (c - b).normalized()
                ik_tgt.tail = c + out_dir * 0.12
            ik_tgt.parent = root_ctrl
            ik_tgt.use_deform = False

            # Visible Pole Target control (Elbow or Knee)
            ik_pole = ebones.new(spec['ik_pole'])
            ik_pole.head = pole_pos
            ik_pole.tail = pole_pos + pole_dir * 0.10
            ik_pole.parent = root_ctrl
            ik_pole.use_deform = False

            # Hidden MCH bones with EXACT rest transform of original bip01_* bones
            mch_up = ebones.new(spec['mch_upper'])
            _copy_edit_bone_transform(mch_up, eb_upper)
            mch_up.parent = ik_up
            mch_up.use_deform = False

            mch_lo = ebones.new(spec['mch_lower'])
            _copy_edit_bone_transform(mch_lo, eb_lower)
            mch_lo.parent = ik_lo
            mch_lo.use_deform = False

            mch_end = ebones.new(spec['mch_end'])
            _copy_edit_bone_transform(mch_end, eb_end)
            mch_end.parent = ik_tgt
            mch_end.use_deform = False

            created_ik_ctrl_names.extend([spec['ik_target'], spec['ik_pole']])
            created_mch_names.extend([
                spec['ik_upper'], spec['ik_lower'],
                spec['mch_upper'], spec['mch_lower'], spec['mch_end'],
            ])
            built_limbs.append(limb_key)

        # 3. Head LookAt Target (supports bip01_head, bip01_head1, head, helmet, or bip01_neck fallback)
        head_bone_name = _find_head_bone_name(arm_obj, bmap)
        if head_bone_name and head_bone_name in ebones:
            eb_head = ebones[head_bone_name]
            eb_neck = eb_head.parent or ebones.get(bmap.get(HEAD_SPEC['neck'], ''))
            h_pos = eb_head.head.copy()

            # Aim helper whose local +Y points straight forward along `forward`
            eb_aim = ebones.new(HEAD_SPEC['ik_aim'])
            eb_aim.head = h_pos
            eb_aim.tail = h_pos + forward * 0.15
            eb_aim.align_roll(mathutils.Vector((0.0, 0.0, 1.0)))
            eb_aim.parent = eb_neck
            eb_aim.use_deform = False

            # Visible LookAt target 1.2m in front of head
            look_pos = h_pos + forward * 1.2
            eb_look = ebones.new(HEAD_SPEC['ik_target'])
            eb_look.head = look_pos
            eb_look.tail = look_pos + mathutils.Vector((0.0, 0.0, 0.14))
            eb_look.parent = root_ctrl
            eb_look.use_deform = False

            # Hidden MCH head matching bip01_head exact rest orientation
            mch_head = ebones.new(HEAD_SPEC['mch_head'])
            _copy_edit_bone_transform(mch_head, eb_head)
            mch_head.parent = eb_aim
            mch_head.use_deform = False

            created_ik_ctrl_names.append(HEAD_SPEC['ik_target'])
            created_mch_names.extend([HEAD_SPEC['ik_aim'], HEAD_SPEC['mch_head']])
            has_head = True

        # 4. Eyes LookAt Target (drives eye_left & eye_right simultaneously; parented to Head LookAt for natural gaze + side-eye)
        eye_l_name = next((bmap[c] for c in EYES_SPEC['left_candidates'] if c in bmap), None)
        eye_r_name = next((bmap[c] for c in EYES_SPEC['right_candidates'] if c in bmap), None)
        eye_pairs = []
        if eye_l_name and eye_l_name in ebones:
            eye_pairs.append(('L', eye_l_name, EYES_SPEC['aim_l'], EYES_SPEC['mch_l']))
        if eye_r_name and eye_r_name in ebones:
            eye_pairs.append(('R', eye_r_name, EYES_SPEC['aim_r'], EYES_SPEC['mch_r']))

        if eye_pairs:
            eye_center = sum((ebones[bn].head.copy() for _, bn, _, _ in eye_pairs), mathutils.Vector((0.0, 0.0, 0.0))) / len(eye_pairs)
            eyes_pos = eye_center + forward * 0.85
            eb_eyes = ebones.new(EYES_SPEC['ik_target'])
            eb_eyes.head = eyes_pos
            eb_eyes.tail = eyes_pos + mathutils.Vector((0.0, 0.0, 0.09))
            eb_eyes.parent = ebones[HEAD_SPEC['ik_target']] if has_head and HEAD_SPEC['ik_target'] in ebones else root_ctrl
            eb_eyes.use_deform = False

            for side, bn, aim_name, mch_name in eye_pairs:
                eb_eye = ebones[bn]
                ep = eb_eye.head.copy()
                eb_aim = ebones.new(aim_name)
                eb_aim.head = ep
                eb_aim.tail = ep + forward * 0.06
                eb_aim.align_roll(mathutils.Vector((0.0, 0.0, 1.0)))
                eb_aim.parent = eb_eye.parent
                eb_aim.use_deform = False

                mch_eye = ebones.new(mch_name)
                _copy_edit_bone_transform(mch_eye, eb_eye)
                mch_eye.parent = eb_aim
                mch_eye.use_deform = False

                created_mch_names.extend([aim_name, mch_name])
                eye_bones_found.append((bn, aim_name, mch_name))

            created_ik_ctrl_names.append(EYES_SPEC['ik_target'])
            has_eyes = True

        # Switch to POSE mode to assign collections, colors, exportable=False, and constraints
        bpy.ops.object.mode_set(mode='POSE')
        arm_data = arm_obj.data
        bmap = _find_bone_name_map(arm_data)
        pbones = arm_obj.pose.bones

        # Organize Bone Collections cleanly (Blender 4/5)
        col_orig = _get_or_create_bone_collection(arm_data, ORIG_COLLECTION_NAME, is_visible=True)
        col_ik = _get_or_create_bone_collection(arm_data, IK_COLLECTION_NAME, is_visible=True)
        col_mch = _get_or_create_bone_collection(arm_data, MCH_COLLECTION_NAME, is_visible=False)

        if col_orig is not None:
            for b in arm_data.bones:
                if not _is_las_bone_name(b.name):
                    _assign_bone_collection(arm_data, b.name, col_orig)

        for bn in created_ik_ctrl_names:
            _mark_non_exportable(arm_data, bn)
            _assign_bone_collection(arm_data, bn, col_ik)

        for bn in created_mch_names:
            _mark_non_exportable(arm_data, bn)
            _assign_bone_collection(arm_data, bn, col_mch)

        # Color Root control & link top X-Ray skeleton root to LAS_IK_Root via non-destructive CHILD_OF
        if ROOT_CTRL_NAME in pbones:
            _set_pose_bone_color(pbones[ROOT_CTRL_NAME], 'THEME09')
            skel_root_name = _find_skeleton_root_bone(arm_data, bmap)
            if skel_root_name and skel_root_name in pbones:
                pb_skel_root = pbones[skel_root_name]
                rcon = pb_skel_root.constraints.new(type='CHILD_OF')
                rcon.name = CON_PREFIX + 'ROOT_FOLLOW'
                rcon.target = arm_obj
                rcon.subtarget = ROOT_CTRL_NAME
                rcon.use_location_x = True
                rcon.use_location_y = True
                rcon.use_location_z = True
                rcon.use_rotation_x = True
                rcon.use_rotation_y = True
                rcon.use_rotation_z = True
                rcon.use_scale_x = False
                rcon.use_scale_y = False
                rcon.use_scale_z = False
                rcon.inverse_matrix = arm_data.bones[ROOT_CTRL_NAME].matrix_local.inverted()

        # Wire Pelvis / Torso COG control (moves/rotates torso while feet stay planted; zero double-transform)
        if has_pelvis:
            _set_pose_bone_color(pbones[PELVIS_SPEC['ik_ctrl']], PELVIS_SPEC['palette'])
            pb_pelv = pbones[bmap[PELVIS_SPEC['pelvis']]]
            pcon = pb_pelv.constraints.new(type='COPY_TRANSFORMS')
            pcon.name = CON_PREFIX + 'pelvis'
            pcon.target = arm_obj
            pcon.subtarget = PELVIS_SPEC['mch_pelvis']
            pcon.target_space = 'WORLD'
            pcon.owner_space = 'WORLD'
            pcon.influence = float(default_limb_influence)

        # Wire limb IK + COPY_ROTATION constraints
        for limb_key in built_limbs:
            spec = LIMB_SPECS[limb_key]
            _set_pose_bone_color(pbones[spec['ik_target']], spec['palette'])
            _set_pose_bone_color(pbones[spec['ik_pole']], spec['palette'])

            # IK solver on ik_lower
            pb_lo = pbones[spec['ik_lower']]
            ik_con = pb_lo.constraints.new(type='IK')
            ik_con.name = CON_PREFIX + 'SOLVER'
            ik_con.target = arm_obj
            ik_con.subtarget = spec['ik_target']
            ik_con.pole_target = arm_obj
            ik_con.pole_subtarget = spec['ik_pole']
            ik_con.pole_angle = pole_angles.get(limb_key, 0.0)
            ik_con.chain_count = 2
            ik_con.use_tail = True

            # Non-destructive COPY_ROTATION onto original bip01_* bones
            for orig_k, mch_k in (
                ('upper', 'mch_upper'),
                ('lower', 'mch_lower'),
                ('end', 'mch_end'),
            ):
                orig_name = bmap[spec[orig_k]]
                pb_orig = pbones[orig_name]
                con = pb_orig.constraints.new(type='COPY_ROTATION')
                con.name = f'{CON_PREFIX}{limb_key}'
                con.target = arm_obj
                con.subtarget = spec[mch_k]
                con.target_space = 'WORLD'
                con.owner_space = 'WORLD'
                con.influence = float(default_limb_influence)

        # Wire Head LookAt constraint
        if has_head and head_bone_name and head_bone_name in pbones:
            _set_pose_bone_color(pbones[HEAD_SPEC['ik_target']], HEAD_SPEC['palette'])
            pb_aim = pbones[HEAD_SPEC['ik_aim']]
            dt = pb_aim.constraints.new(type='DAMPED_TRACK')
            dt.name = CON_PREFIX + 'LOOKAT_TRACK'
            dt.target = arm_obj
            dt.subtarget = HEAD_SPEC['ik_target']
            dt.track_axis = 'TRACK_Y'

            pb_head = pbones[head_bone_name]
            hcon = pb_head.constraints.new(type='COPY_ROTATION')
            hcon.name = CON_PREFIX + 'head'
            hcon.target = arm_obj
            hcon.subtarget = HEAD_SPEC['mch_head']
            hcon.target_space = 'WORLD'
            hcon.owner_space = 'WORLD'
            hcon.influence = float(default_head_influence)
            arm_obj['las_ik_head_bone'] = head_bone_name

        # Wire Eyes LookAt constraints (eye_left & eye_right track LAS_IK_Eyes)
        if has_eyes and EYES_SPEC['ik_target'] in pbones:
            _set_pose_bone_color(pbones[EYES_SPEC['ik_target']], EYES_SPEC['palette'])
            for bn, aim_name, mch_name in eye_bones_found:
                if aim_name in pbones:
                    dt_e = pbones[aim_name].constraints.new(type='DAMPED_TRACK')
                    dt_e.name = CON_PREFIX + 'EYES_TRACK'
                    dt_e.target = arm_obj
                    dt_e.subtarget = EYES_SPEC['ik_target']
                    dt_e.track_axis = 'TRACK_Y'
                if bn in pbones:
                    econ = pbones[bn].constraints.new(type='COPY_ROTATION')
                    econ.name = CON_PREFIX + 'eyes'
                    econ.target = arm_obj
                    econ.subtarget = mch_name
                    econ.target_space = 'WORLD'
                    econ.owner_space = 'WORLD'
                    econ.influence = float(default_head_influence)

        # Make controls easy to see through character mesh
        arm_obj.show_in_front = True
        view_layer.update()

        if auto_snap and built_limbs:
            snap_ik_to_current_pose(arm_obj)

    finally:
        # Stay in POSE mode if we succeeded so user can immediately grab IK handles,
        # otherwise restore previous selection
        if not built_limbs:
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
        'limbs': built_limbs,
        'has_head': has_head,
        'has_eyes': has_eyes,
        'has_pelvis': has_pelvis,
        'controls': created_ik_ctrl_names,
    }


def _get_limb_constraints(arm_obj, limb_key):
    """Return all LAS_IK COPY_ROTATION constraints belonging to a limb ('arm_l'..'head')."""
    if arm_obj is None or arm_obj.type != 'ARMATURE':
        return []
    target_con_name = f'{CON_PREFIX}{limb_key}'
    out = []
    for pb in arm_obj.pose.bones:
        for con in pb.constraints:
            if con.name == target_con_name:
                out.append(con)
    return out


def set_limb_ik_influence(arm_obj, limb_key, value):
    val = max(0.0, min(1.0, float(value)))
    cons = _get_limb_constraints(arm_obj, limb_key)
    for con in cons:
        con.influence = val
    return len(cons)


def get_limb_ik_influence(arm_obj, limb_key, default=1.0):
    cons = _get_limb_constraints(arm_obj, limb_key)
    if cons:
        return float(cons[0].influence)
    return default


def snap_ik_to_current_pose(arm_obj):
    """Snap all LAS IK controls (hands, feet, poles, LookAt) to the character's current FK/animated pose.

    Temporarily mutes LAS_IK_* constraints so we read the exact underlying animation pose,
    solves exact controller transforms so there is zero pop when IK is active, then restores constraints.
    """
    if not has_ik_rig(arm_obj):
        raise ValueError('Build Stalker IK Rig first')

    view_layer = bpy.context.view_layer
    arm_data = arm_obj.data
    bmap = _find_bone_name_map(arm_data)
    pbones = arm_obj.pose.bones

    # 1. Mute all LAS_IK COPY_ROTATION / COPY_TRANSFORMS / CHILD_OF constraints to evaluate raw FK / .omf pose
    muted_prev = []
    for pb in pbones:
        for con in pb.constraints:
            if con.name.startswith(CON_PREFIX) and con.type in ('COPY_ROTATION', 'COPY_TRANSFORMS', 'CHILD_OF'):
                muted_prev.append((con, con.mute))
                con.mute = True

    view_layer.update()

    snapped = 0
    try:
        # 2. Sample raw animated pose matrices of pelvis, limbs, and head
        pelvis_sample = None
        if PELVIS_SPEC['ik_ctrl'] in pbones and PELVIS_SPEC['pelvis'] in bmap:
            pb_pelv = pbones[bmap[PELVIS_SPEC['pelvis']]]
            pelvis_sample = (
                pb_pelv.matrix.translation.copy(),
                pb_pelv.matrix.to_3x3().copy(),
            )

        samples = {}
        for limb_key, spec in LIMB_SPECS.items():
            if spec['ik_target'] not in pbones or spec['upper'] not in bmap:
                continue
            pb_up = pbones[bmap[spec['upper']]]
            pb_lo = pbones[bmap[spec['lower']]]
            pb_end = pbones[bmap[spec['end']]]
            samples[limb_key] = {
                'a': pb_up.matrix.translation.copy(),
                'b': pb_lo.matrix.translation.copy(),
                'c': pb_end.matrix.translation.copy(),
                'end_rot': pb_end.matrix.to_3x3().copy(),
                'up_rot': pb_up.matrix.to_3x3().copy(),
            }

        head_sample = None
        head_bn = arm_obj.get('las_ik_head_bone') or bmap.get(HEAD_SPEC['head'])
        if HEAD_SPEC['ik_target'] in pbones and head_bn and head_bn in pbones:
            pb_head = pbones[head_bn]
            head_sample = (
                head_bn,
                pb_head.matrix.translation.copy(),
                pb_head.matrix.to_3x3().copy(),
            )

        # 3. Reset LAS_IK_Root so local snaps stay clean
        if ROOT_CTRL_NAME in pbones:
            pb_root = pbones[ROOT_CTRL_NAME]
            pb_root.location = (0.0, 0.0, 0.0)
            pb_root.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
            pb_root.rotation_euler = (0.0, 0.0, 0.0)
            pb_root.scale = (1.0, 1.0, 1.0)
        view_layer.update()

        # 3b. Snap LAS_IK_Pelvis onto sampled bip01_pelvis pose
        if pelvis_sample is not None:
            p_pos, p_rot = pelvis_sample
            pb_pelv_ctrl = pbones[PELVIS_SPEC['ik_ctrl']]
            mch_pelv_bone = arm_data.bones[PELVIS_SPEC['mch_pelvis']]
            r_ctrl_rest = pb_pelv_ctrl.bone.matrix_local.to_3x3()
            r_mch_rest = mch_pelv_bone.matrix_local.to_3x3()
            r_ctrl_pose = p_rot @ r_mch_rest.inverted() @ r_ctrl_rest
            pb_pelv_ctrl.matrix = mathutils.Matrix.Translation(p_pos) @ r_ctrl_pose.to_4x4()
            view_layer.update()

        # 4. Place each IK Target & Pole Target onto the sampled pose
        for limb_key, data in samples.items():
            spec = LIMB_SPECS[limb_key]
            pb_tgt = pbones[spec['ik_target']]
            pb_pole = pbones[spec['ik_pole']]
            mch_end_bone = arm_data.bones[spec['mch_end']]

            r_ctrl_rest = pb_tgt.bone.matrix_local.to_3x3()
            r_mch_rest = mch_end_bone.matrix_local.to_3x3()
            # Exact rotation so MCH child matches animated hand/foot orientation with zero jump
            r_ctrl_pose = data['end_rot'] @ r_mch_rest.inverted() @ r_ctrl_rest
            pb_tgt.matrix = mathutils.Matrix.Translation(data['c']) @ r_ctrl_pose.to_4x4()

            # Compute pole position from animated elbow/knee bend plane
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
                # Limb is fully extended: rotate rest pole direction by animated upper limb delta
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

        if head_sample is not None:
            head_bn, h_pos, h_rot = head_sample
            pb_look = pbones[HEAD_SPEC['ik_target']]
            aim_bone = arm_data.bones[HEAD_SPEC['ik_aim']]
            head_bone = arm_data.bones[head_bn]
            rest_fwd = (aim_bone.tail_local - aim_bone.head_local).normalized()
            delta_rot = h_rot @ head_bone.matrix_local.to_3x3().inverted()
            cur_fwd = (delta_rot @ rest_fwd).normalized()
            look_pos = h_pos + cur_fwd * 1.2
            pb_look.matrix = (
                mathutils.Matrix.Translation(look_pos)
                @ pb_look.bone.matrix_local.to_3x3().to_4x4()
            )

        if EYES_SPEC['ik_target'] in pbones:
            pb_eyes = pbones[EYES_SPEC['ik_target']]
            pb_eyes.location = (0.0, 0.0, 0.0)
            pb_eyes.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
            pb_eyes.rotation_euler = (0.0, 0.0, 0.0)
            pb_eyes.scale = (1.0, 1.0, 1.0)

    finally:
        for con, was_muted in muted_prev:
            con.mute = was_muted
        view_layer.update()

    return snapped


def set_only_ik_bones_visible(arm_obj, only_ik=True):
    """Toggle visibility of original bip01_* bone collection so viewport shows only IK handles."""
    if not has_ik_rig(arm_obj) or not hasattr(arm_obj.data, 'collections'):
        return False
    col_orig = arm_obj.data.collections.get(ORIG_COLLECTION_NAME)
    col_ik = arm_obj.data.collections.get(IK_COLLECTION_NAME)
    col_mch = arm_obj.data.collections.get(MCH_COLLECTION_NAME)
    if col_orig is not None:
        col_orig.is_visible = not only_ik
    if col_ik is not None:
        col_ik.is_visible = True
    if col_mch is not None:
        col_mch.is_visible = False
    return True


def is_only_ik_bones_visible(arm_obj):
    if not has_ik_rig(arm_obj) or not hasattr(arm_obj.data, 'collections'):
        return False
    col_orig = arm_obj.data.collections.get(ORIG_COLLECTION_NAME)
    return bool(col_orig is not None and not col_orig.is_visible)


def remove_stalker_ik_rig(arm_obj):
    """Cleanly remove all LAS IK constraints, helper bones, and bone collections."""
    if arm_obj is None or arm_obj.type != 'ARMATURE':
        return 0

    view_layer = bpy.context.view_layer
    prev_active = view_layer.objects.active
    prev_mode = arm_obj.mode if prev_active == arm_obj else 'OBJECT'
    prev_selected = [o for o in view_layer.objects if o.select_get()]

    # 1. Remove constraints first
    for pb in arm_obj.pose.bones:
        for con in list(pb.constraints):
            if con.name.startswith(CON_PREFIX):
                pb.constraints.remove(con)

    # 2. Remove LAS_* edit bones
    if prev_active and prev_active.mode != 'OBJECT':
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except RuntimeError:
            pass

    for o in view_layer.objects:
        o.select_set(False)
    arm_obj.select_set(True)
    view_layer.objects.active = arm_obj

    removed = 0
    try:
        bpy.ops.object.mode_set(mode='EDIT')
        ebones = arm_obj.data.edit_bones
        to_remove = [eb for eb in ebones if _is_las_bone_name(eb.name)]
        for eb in to_remove:
            ebones.remove(eb)
            removed += 1
        bpy.ops.object.mode_set(mode='OBJECT')

        # 3. Unhide original bones and remove LAS bone collections
        if hasattr(arm_obj.data, 'collections'):
            col_orig = arm_obj.data.collections.get(ORIG_COLLECTION_NAME)
            if col_orig is not None:
                col_orig.is_visible = True
            for cname in (IK_COLLECTION_NAME, MCH_COLLECTION_NAME):
                c = arm_obj.data.collections.get(cname)
                if c is not None:
                    arm_obj.data.collections.remove(c)
    finally:
        for o in view_layer.objects:
            o.select_set(o in prev_selected)
        if prev_active:
            view_layer.objects.active = prev_active
            if prev_mode != 'OBJECT':
                try:
                    bpy.ops.object.mode_set(mode=prev_mode)
                except RuntimeError:
                    pass

    view_layer.update()
    if 'las_hud_rig' in arm_obj:
        del arm_obj['las_hud_rig']
    return removed
