# standart modules
import hashlib
import os
import struct

# third-party modules (bundled with Blender)
import numpy as np

# blender modules
import bpy

# addon modules
from .. import utils


DDS_MAGIC = b'DDS '
DDSD_MIPMAPCOUNT = 0x20000
DDPF_FOURCC = 0x4
DDPF_RGB = 0x40
DDPF_ALPHAPIXELS = 0x1
DDSCAPS2_CUBEMAP = 0x200
DDSCAPS2_CUBEMAP_ALLFACES = 0xFC00

# Cached skybox directory scan: { (dirs_tuple): (timestamp_sig, list_of_entries) }
_SKYBOX_LIST_CACHE = None


def inspect_dds_header(filepath):
    """Read DDS header (first 148 bytes) and return metadata dict or None."""
    try:
        with open(filepath, 'rb') as f:
            hdr = f.read(148)
    except OSError:
        return None

    if len(hdr) < 128 or hdr[:4] != DDS_MAGIC:
        return None

    dw_size, dw_flags, height, width, pitch, depth, mip_count = struct.unpack_from('<7I', hdr, 4)
    if dw_size != 124 or width == 0 or height == 0:
        return None

    pf_size, pf_flags, fourcc_int, rgb_bit_count, r_mask, g_mask, b_mask, a_mask = struct.unpack_from(
        '<8I', hdr, 76
    )
    caps, caps2 = struct.unpack_from('<2I', hdr, 108)

    is_cubemap = bool(caps2 & DDSCAPS2_CUBEMAP)
    has_all_faces = (caps2 & DDSCAPS2_CUBEMAP_ALLFACES) == DDSCAPS2_CUBEMAP_ALLFACES
    fourcc = hdr[84:88] if (pf_flags & DDPF_FOURCC) else b''

    data_offset = 128
    dxgi_format = None
    if fourcc == b'DX10' and len(hdr) >= 148:
        dxgi_format = struct.unpack_from('<I', hdr, 128)[0]
        data_offset = 148

    if not (dw_flags & DDSD_MIPMAPCOUNT) or mip_count == 0:
        mip_count = 1

    return {
        'width': width,
        'height': height,
        'mip_count': mip_count,
        'pf_flags': pf_flags,
        'fourcc': fourcc,
        'dxgi_format': dxgi_format,
        'rgb_bit_count': rgb_bit_count,
        'masks': (r_mask, g_mask, b_mask, a_mask),
        'is_cubemap': is_cubemap,
        'has_all_faces': has_all_faces,
        'data_offset': data_offset,
    }


def is_supported_skybox_dds(filepath):
    """Return True if file is a decodable S.T.A.L.K.E.R. cubemap DDS skybox."""
    info = inspect_dds_header(filepath)
    if not info or not info['is_cubemap']:
        return False
    fourcc = info['fourcc']
    if fourcc in (b'DXT1', b'DXT3', b'DXT5'):
        return True
    if fourcc == b'DX10' and info['dxgi_format'] in (70, 71, 72, 73, 74, 75, 76, 77, 78, 28, 29, 87, 88, 91):
        return True
    if (info['pf_flags'] & DDPF_RGB) and info['rgb_bit_count'] in (24, 32):
        return True
    return False


def _effective_format(info):
    fourcc = info['fourcc']
    if fourcc in (b'DXT1', b'DXT3', b'DXT5'):
        return fourcc.decode('ascii')
    if fourcc == b'DX10':
        fmt = info['dxgi_format']
        if fmt in (70, 71, 72):
            return 'DXT1'
        if fmt in (73, 74, 75):
            return 'DXT3'
        if fmt in (76, 77, 78):
            return 'DXT5'
        if fmt in (28, 29):
            return 'RGBA8'
        if fmt in (87, 88, 91):
            return 'BGRA8'
    if info['pf_flags'] & DDPF_RGB:
        if info['rgb_bit_count'] == 32:
            return 'RAW32'
        if info['rgb_bit_count'] == 24:
            return 'RAW24'
    return None


def _mip_byte_size(w, h, fmt_name):
    if fmt_name == 'DXT1':
        return max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * 8
    if fmt_name in ('DXT3', 'DXT5'):
        return max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * 16
    if fmt_name in ('RGBA8', 'BGRA8', 'RAW32'):
        return w * h * 4
    if fmt_name == 'RAW24':
        return w * h * 3
    raise ValueError('Unsupported DDS format: {}'.format(fmt_name))


def _decode_dxt_color_blocks(blocks_8, width, height, handle_1bit_alpha=False):
    """Vectorized numpy decoder for BC1/DXT1 8-byte color blocks -> (H, W, 3) uint8 RGB."""
    bw = (width + 3) // 4
    bh = (height + 3) // 4
    raw = np.frombuffer(blocks_8, dtype=np.uint8).reshape(bh, bw, 8)

    c0 = raw[:, :, 0].astype(np.uint16) | (raw[:, :, 1].astype(np.uint16) << 8)
    c1 = raw[:, :, 2].astype(np.uint16) | (raw[:, :, 3].astype(np.uint16) << 8)

    def _rgb565(c):
        r = ((c >> 11) & 0x1F).astype(np.uint16)
        g = ((c >> 5) & 0x3F).astype(np.uint16)
        b = (c & 0x1F).astype(np.uint16)
        r = (r << 3) | (r >> 2)
        g = (g << 2) | (g >> 4)
        b = (b << 3) | (b >> 2)
        return np.stack((r, g, b), axis=-1)

    rgb0 = _rgb565(c0)  # (bh, bw, 3)
    rgb1 = _rgb565(c1)  # (bh, bw, 3)

    if handle_1bit_alpha:
        gt = (c0 > c1)[:, :, None]
        rgb2 = np.where(gt, (2 * rgb0 + rgb1 + 1) // 3, (rgb0 + rgb1) // 2)
        rgb3 = np.where(gt, (rgb0 + 2 * rgb1 + 1) // 3, 0)
    else:
        rgb2 = (2 * rgb0 + rgb1 + 1) // 3
        rgb3 = (rgb0 + 2 * rgb1 + 1) // 3

    palette = np.stack((rgb0, rgb1, rgb2, rgb3), axis=2).astype(np.uint8)  # (bh, bw, 4, 3)

    idx_bytes = raw[:, :, 4:8]  # (bh, bw, 4) — 4 rows of 4 pixels each (2 bits/pixel)
    # Unpack 2-bit indices for each of the 4 columns
    p0 = idx_bytes & 0x03
    p1 = (idx_bytes >> 2) & 0x03
    p2 = (idx_bytes >> 4) & 0x03
    p3 = (idx_bytes >> 6) & 0x03
    # Shape: (bh, bw, 4 rows, 4 cols)
    indices = np.stack((p0, p1, p2, p3), axis=-1)

    bh_grid = np.arange(bh)[:, None, None, None]
    bw_grid = np.arange(bw)[None, :, None, None]
    # Look up palette -> (bh, bw, 4, 4, 3)
    pixels = palette[bh_grid, bw_grid, indices]
    # Transpose to (bh, 4, bw, 4, 3) and reshape to (bh*4, bw*4, 3)
    img = pixels.transpose(0, 2, 1, 3, 4).reshape(bh * 4, bw * 4, 3)
    return img[:height, :width, :]


def _decode_face(face_bytes, width, height, fmt_name, masks):
    """Decode one cubemap face (mip 0) into (H, W, 3) float32 in [0, 1]."""
    if fmt_name == 'DXT1':
        rgb = _decode_dxt_color_blocks(face_bytes, width, height, handle_1bit_alpha=True)
        return rgb.astype(np.float32) * (1.0 / 255.0)

    if fmt_name in ('DXT3', 'DXT5'):
        bw = (width + 3) // 4
        bh = (height + 3) // 4
        blocks = np.frombuffer(face_bytes, dtype=np.uint8).reshape(bh, bw, 16)
        color_part = np.ascontiguousarray(blocks[:, :, 8:16])
        rgb = _decode_dxt_color_blocks(color_part, width, height, handle_1bit_alpha=False)
        return rgb.astype(np.float32) * (1.0 / 255.0)

    if fmt_name == 'RGBA8':
        arr = np.frombuffer(face_bytes, dtype=np.uint8).reshape(height, width, 4)
        return arr[:, :, :3].astype(np.float32) * (1.0 / 255.0)

    if fmt_name == 'BGRA8':
        arr = np.frombuffer(face_bytes, dtype=np.uint8).reshape(height, width, 4)
        return arr[:, :, 2::-1].astype(np.float32) * (1.0 / 255.0)

    if fmt_name == 'RAW32':
        arr = np.frombuffer(face_bytes, dtype=np.uint32).reshape(height, width)
        r_mask, g_mask, b_mask, _ = masks
        def _extract(mask):
            if mask == 0:
                return np.zeros((height, width), dtype=np.float32)
            shift = (mask & -mask).bit_length() - 1
            max_v = float(mask >> shift)
            return ((arr & mask) >> shift).astype(np.float32) / max_v
        return np.stack((_extract(r_mask), _extract(g_mask), _extract(b_mask)), axis=-1)

    if fmt_name == 'RAW24':
        arr = np.frombuffer(face_bytes, dtype=np.uint8).reshape(height, width, 3)
        r_mask, _, b_mask, _ = masks
        if r_mask == 0xFF0000 and b_mask == 0x0000FF:
            arr = arr[:, :, ::-1]
        return arr.astype(np.float32) * (1.0 / 255.0)

    raise ValueError('Unsupported DDS cubemap format: {}'.format(fmt_name))


def decode_dds_cubemap_faces(filepath):
    """Decode all 6 faces (+X, -X, +Y, -Y, +Z, -Z) of a DDS cubemap."""
    info = inspect_dds_header(filepath)
    if not info or not info['is_cubemap']:
        raise ValueError('Not a valid DDS cubemap: {}'.format(filepath))

    fmt_name = _effective_format(info)
    if not fmt_name:
        raise ValueError('Unsupported DDS format in {}'.format(filepath))

    w, h = info['width'], info['height']
    mip0_size = _mip_byte_size(w, h, fmt_name)
    face_stride = 0
    for m in range(info['mip_count']):
        mw = max(1, w >> m)
        mh = max(1, h >> m)
        face_stride += _mip_byte_size(mw, mh, fmt_name)

    with open(filepath, 'rb') as f:
        f.seek(info['data_offset'])
        raw = f.read(face_stride * 6)

    if len(raw) < face_stride * 5 + mip0_size:
        raise ValueError('Truncated DDS cubemap file: {}'.format(filepath))

    faces = []
    for face_idx in range(6):
        start = face_idx * face_stride
        face_bytes = raw[start:start + mip0_size]
        faces.append(_decode_face(face_bytes, w, h, fmt_name, info['masks']))

    return faces, w, h


def cubemap_to_equirectangular(faces, out_w=None, out_h=None, projection='AUTO'):
    """Project 6 DirectX cubemap faces (+X,-X,+Y,-Y,+Z,-Z) to (out_h, out_w, 4) float32 RGBA.

    In S.T.A.L.K.E.R. (X-Ray Engine), skybox cubemaps are rendered on an upper-hemisphere
    half-cube (x,z in [-1,1], y in [0,1]) where the bottom edge of the 4 side faces sits
    on the horizon (y=0) and the -Y face holds a flat horizon/nadir color.

    projection:
        'AUTO'            - uses X-Ray half-cube projection when -Y face is flat (std < 0.04),
                            otherwise standard full-cube projection.
        'XRAY_HEMISPHERE' - always use X-Ray half-cube projection.
        'FULL_CUBE'       - standard 360-degree cube projection.

    Returns array in Blender image layout (bottom-to-top rows, RGBA in [0, 1]).
    """
    fh, fw = faces[0].shape[:2]
    if out_w is None or out_h is None:
        out_w = min(4096, max(1024, fw * 4))
        out_h = out_w // 2

    if projection == 'AUTO':
        use_xray_hemi = float(faces[3].std()) < 0.04
    else:
        use_xray_hemi = (projection == 'XRAY_HEMISPHERE')

    # Pixel centers in [0, 1]
    u = (np.arange(out_w, dtype=np.float32) + 0.5) / float(out_w)
    # Row 0 in our computation = top (zenith, v=0); we flip vertically at the end for Blender
    v = (np.arange(out_h, dtype=np.float32) + 0.5) / float(out_h)

    phi = (u - 0.5) * (2.0 * np.pi)       # [-pi, pi]
    theta = (0.5 - v) * np.pi              # [+pi/2 (top), -pi/2 (bottom)]

    cos_t = np.cos(theta)[:, None]         # (out_h, 1)
    sin_t = np.sin(theta)[:, None]         # (out_h, 1)
    cos_p = np.cos(phi)[None, :]           # (1, out_w)
    sin_p = np.sin(phi)[None, :]           # (1, out_w)

    # DirectX / X-Ray Y-up left-handed direction vector
    dx = cos_t * sin_p
    dy = np.broadcast_to(sin_t, (out_h, out_w))
    dz = cos_t * cos_p

    if use_xray_hemi:
        # Intersect ray with X-Ray half-cube: x in [-1, 1], z in [-1, 1], y in [0, 1]
        above = dy > 0.0
        max_xz = np.maximum(np.abs(dx), np.abs(dz))
        t = np.where(above, 1.0 / np.maximum(max_xz, np.maximum(dy, 1e-8)), 1.0)
        hx = np.where(above, t * dx, dx)
        hy = np.where(above, t * dy, 0.0)
        hz = np.where(above, t * dz, dz)

        # Map half-cube y in [0, 1] -> cubemap lookup cy in [-1, +1]
        cx = np.where(above, hx, dx)
        cy = np.where(above, 2.0 * hy - 1.0, -1.0)
        cz = np.where(above, hz, dz)

        ax, ay, az = np.abs(cx), np.abs(cy), np.abs(cz)
        is_y = (~above) | ((ay >= ax) & (ay >= az))
        is_x = above & (~is_y) & (ax >= az)
        is_z = above & (~is_y) & (~is_x)

        masks = [
            is_x & (cx >= 0.0),                 # 0: +X
            is_x & (cx < 0.0),                  # 1: -X
            is_y & above & (cy >= 0.0),         # 2: +Y
            (~above) | (is_y & (cy < 0.0)),     # 3: -Y (nadir / below horizon)
            is_z & (cz >= 0.0),                 # 4: +Z
            is_z & (cz < 0.0),                  # 5: -Z
        ]
    else:
        cx, cy, cz = dx, dy, dz
        ax, ay, az = np.abs(cx), np.abs(cy), np.abs(cz)
        is_x = (ax >= ay) & (ax >= az)
        is_y = (~is_x) & (ay >= az)
        is_z = ~(is_x | is_y)

        masks = [
            is_x & (cx >= 0.0),  # 0: +X
            is_x & (cx < 0.0),   # 1: -X
            is_y & (cy >= 0.0),  # 2: +Y
            is_y & (cy < 0.0),   # 3: -Y
            is_z & (cz >= 0.0),  # 4: +Z
            is_z & (cz < 0.0),   # 5: -Z
        ]

    # Standard D3D cubemap UV formulas (row 0 = top)
    sc_tc_ma = [
        (-cz, -cy, ax),                    # +X
        (cz, -cy, ax),                     # -X
        (cx, cz, ay),                      # +Y
        (cx, -cz, np.maximum(ay, 1e-8)),   # -Y
        (cx, -cy, az),                     # +Z
        (-cx, -cy, az),                    # -Z
    ]

    out_rgb = np.empty((out_h, out_w, 3), dtype=np.float32)

    for face_idx in range(6):
        mask = masks[face_idx]
        if not np.any(mask):
            continue
        if use_xray_hemi and face_idx == 3:
            # Clean solid horizon/nadir color from -Y face center
            out_rgb[mask] = faces[3][fh // 2, fw // 2]
            continue

        sc, tc, ma = sc_tc_ma[face_idx]
        inv_ma = 1.0 / np.maximum(ma[mask], 1e-8)
        fu = np.clip(0.5 * (sc[mask] * inv_ma + 1.0) * (fw - 1), 0.0, float(fw - 1))
        fv = np.clip(0.5 * (tc[mask] * inv_ma + 1.0) * (fh - 1), 0.0, float(fh - 1))

        # Bilinear sampling on face
        x0 = np.floor(fu).astype(np.int32)
        y0 = np.floor(fv).astype(np.int32)
        x1 = np.minimum(x0 + 1, fw - 1)
        y1 = np.minimum(y0 + 1, fh - 1)

        fx = (fu - x0)[:, None]
        fy = (fv - y0)[:, None]

        face = faces[face_idx]
        c00 = face[y0, x0]
        c10 = face[y0, x1]
        c01 = face[y1, x0]
        c11 = face[y1, x1]

        top = c00 * (1.0 - fx) + c10 * fx
        bot = c01 * (1.0 - fx) + c11 * fx
        out_rgb[mask] = top * (1.0 - fy) + bot * fy

    # Flip vertically for Blender's bottom-up pixel order and add Alpha=1.0
    out_rgba = np.ones((out_h, out_w, 4), dtype=np.float32)
    out_rgba[:, :, :3] = out_rgb[::-1, :, :]
    return out_rgba


def _get_cache_dir():
    cache_dir = bpy.utils.user_resource('DATAFILES', path='bxray_skyboxes', create=True)
    if not cache_dir:
        cache_dir = os.path.join(os.path.expanduser('~'), '.cache', 'bxray_skyboxes')
    os.makedirs(cache_dir, exist_ok=True)
    return cache_dir


def get_or_convert_skybox_image(dds_filepath, projection='AUTO'):
    """Convert a S.T.A.L.K.E.R. DDS cubemap skybox to a cached Equirectangular PNG & load into Blender."""
    abs_dds = os.path.abspath(dds_filepath)
    if not os.path.isfile(abs_dds):
        raise FileNotFoundError('Skybox file not found: {}'.format(abs_dds))

    mtime = int(os.path.getmtime(abs_dds))
    key_hash = hashlib.md5(f'v2:{projection}:{abs_dds.lower()}:{mtime}'.encode('utf-8')).hexdigest()[:10]
    base_name = os.path.splitext(os.path.basename(abs_dds))[0]
    cache_dir = _get_cache_dir()
    out_png = os.path.join(cache_dir, f'{base_name}_{key_hash}.png')

    if not os.path.isfile(out_png):
        faces, fw, fh = decode_dds_cubemap_faces(abs_dds)
        equi_rgba = cubemap_to_equirectangular(faces, projection=projection)
        out_h, out_w = equi_rgba.shape[:2]

        temp_img = bpy.data.images.new(
            name=f'__tmp_sky_{base_name}',
            width=out_w,
            height=out_h,
            alpha=False,
        )
        try:
            temp_img.colorspace_settings.name = 'sRGB'
            temp_img.pixels.foreach_set(equi_rgba.ravel())
            temp_img.filepath_raw = out_png
            temp_img.file_format = 'PNG'
            temp_img.save()
        finally:
            bpy.data.images.remove(temp_img)

    img = bpy.data.images.load(out_png, check_existing=True)
    img.name = f'{base_name}.png'
    try:
        img.colorspace_settings.name = 'sRGB'
        img.alpha_mode = 'STRAIGHT'
    except (AttributeError, TypeError, ValueError):
        pass
    return img


def get_sky_folders(include_secondary=False):
    """Return list of existing gamedata/textures/sky directories (Main Gamedata first)."""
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

    for _, sky_dir, _ in utils.ie.get_all_sub_dirs('textures/sky', include_secondary=include_secondary):
        _add(sky_dir)

    tex_dir, tex_mod_dir, _, _ = utils.ie.get_tex_dirs()
    for base in (tex_mod_dir, tex_dir):
        if base:
            _add(os.path.join(base, 'sky'))
    return folders


def scan_gamedata_skyboxes(force_refresh=False, include_all_gamedatas=False):
    """Scan configured gamedata textures/sky folders and return list of (id, name, abs_path, resolution)."""
    global _SKYBOX_LIST_CACHE

    sky_folders = get_sky_folders(include_secondary=include_all_gamedatas)
    if not sky_folders:
        _SKYBOX_LIST_CACHE = ((), [])
        return []

    sig = (bool(include_all_gamedatas), tuple((f.lower(), int(os.path.getmtime(f))) for f in sky_folders))
    if not force_refresh and _SKYBOX_LIST_CACHE and _SKYBOX_LIST_CACHE[0] == sig:
        return _SKYBOX_LIST_CACHE[1]

    show_prefix = len(sky_folders) > 1
    entries = []
    seen_rel = set()

    for folder in sky_folders:
        gd_name = os.path.basename(os.path.dirname(os.path.dirname(folder.rstrip(os.sep)))) or 'Gamedata'
        for dirpath, _, filenames in os.walk(folder):
            for fn in sorted(filenames):
                low = fn.lower()
                if not low.endswith('.dds'):
                    continue
                if '#small' in low or '_small' in low:
                    continue
                full_path = os.path.join(dirpath, fn)
                rel = os.path.relpath(full_path, folder).replace('\\', '/')
                rel_key = (gd_name.lower(), rel.lower()) if show_prefix else rel.lower()
                if rel_key in seen_rel:
                    continue
                if not is_supported_skybox_dds(full_path):
                    continue
                info = inspect_dds_header(full_path)
                res_str = f"{info['width']}x{info['height']}" if info else ''
                display = os.path.splitext(rel)[0]
                if show_prefix:
                    display = f'[{gd_name}] {display}'
                seen_rel.add(rel_key)
                entries.append((full_path, display, full_path, res_str))

    entries.sort(key=lambda item: item[1].lower())
    _SKYBOX_LIST_CACHE = (sig, entries)
    return entries
