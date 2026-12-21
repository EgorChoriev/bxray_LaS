# standart modules
import os

# addon modules
from . import fmt
from ... import rw


# X-Ray SDK STextureParams::ETBumpMode
BUMP_MODE_RESIZED = 0
BUMP_MODE_NONE = 1
BUMP_MODE_USE = 2
BUMP_MODE_USE_PARALLAX = 3


def _read_type(chunks):
    type_chunk = chunks.pop(fmt.ThmChunks.TYPE, None)
    if not type_chunk:
        return None
    packed_reader = rw.read.PackedReader(type_chunk)
    thm_type = packed_reader.getf('<I')[0]
    return thm_type


def _read_version(chunks):
    version_chunk = chunks.pop(fmt.ThmChunks.VERSION, None)
    if not version_chunk:
        return None
    packed_reader = rw.read.PackedReader(version_chunk)
    version = packed_reader.getf('<H')[0]
    return version


def _read_bump_info(chunks):
    bump_chunk = chunks.pop(fmt.ThmTextureChunks.BUMP, None)

    if not bump_chunk:
        return None, None, None

    packed_reader = rw.read.PackedReader(bump_chunk)
    virtual_height, bump_mode = packed_reader.getf('<fI')
    bump_name = packed_reader.gets()

    return bump_mode, bump_name, virtual_height


def _read_bump(chunks):
    _, bump_name, _ = _read_bump_info(chunks)
    return bump_name


def _read_detail_ext(chunks):
    detail_chunk = chunks.pop(fmt.ThmTextureChunks.DETAIL_EXT, None)
    if not detail_chunk:
        return None, 1.0

    packed_reader = rw.read.PackedReader(detail_chunk)
    detail_name = packed_reader.gets()
    detail_scale = 1.0
    if not packed_reader.is_end():
        try:
            detail_scale = packed_reader.getf('<f')[0]
        except Exception:
            detail_scale = 1.0
    if detail_scale <= 0.0:
        detail_scale = 1.0

    return detail_name, detail_scale


def _read_ext_normalmap(chunks):
    nmap_chunk = chunks.pop(fmt.ThmTextureChunks.EXT_NORMALMAP, None)
    if not nmap_chunk:
        return None
    packed_reader = rw.read.PackedReader(nmap_chunk)
    return packed_reader.gets()


def get_texture_params(file_data):
    """Parse full texture parameters (bump + detail) from a .thm binary buffer."""
    chunks = rw.utils.get_chunks(file_data)

    # check type
    thm_type = _read_type(chunks)
    if thm_type != fmt.ThmType.TEXTURE:
        return None

    # check version
    version = _read_version(chunks)
    if version != fmt.ThmVersion.TEXTURE:
        return None

    bump_mode, bump_name, virtual_height = _read_bump_info(chunks)
    detail_name, detail_scale = _read_detail_ext(chunks)
    ext_normal_map = _read_ext_normalmap(chunks)

    return {
        'bump_mode': bump_mode,
        'bump_name': bump_name or None,
        'bump_virtual_height': virtual_height,
        'detail_name': detail_name or None,
        'detail_scale': detail_scale,
        'ext_normal_map': ext_normal_map or None,
    }


def _get_bump_name(file_data):
    params = get_texture_params(file_data)
    if not params:
        return None
    if params['bump_mode'] == BUMP_MODE_NONE:
        return None
    return params['bump_name']


def get_bump_paths(file_data):
    bump_name = _get_bump_name(file_data)
    ext = os.extsep + 'dds'

    if bump_name:
        bump_1_rel = bump_name + ext
        bump_2_rel = bump_name + '#' + ext
        return bump_1_rel, bump_2_rel
    else:
        return None, None
