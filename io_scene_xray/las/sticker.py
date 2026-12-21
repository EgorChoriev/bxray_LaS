# standart modules
import os
import time

# blender modules
import bpy
import bpy.utils.previews


_STICKER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'imgs', 'sticker')
_STICKER_PREVIEWS = None
_STICKER_KEYS = []
_STICKER_FRAME_IDX = 0
_STICKER_LAST_DRAW = 0.0
_STICKER_TIMER_ACTIVE = False
_STICKER_FPS = 24.0


def _ensure_loaded():
    """Lazily load transparent RGBA sticker frames from las/imgs/sticker/."""
    global _STICKER_PREVIEWS, _STICKER_KEYS
    if _STICKER_PREVIEWS is not None:
        return
    if not os.path.isdir(_STICKER_DIR):
        return
    pcoll = bpy.utils.previews.new()
    keys = []
    for fname in sorted(os.listdir(_STICKER_DIR)):
        if not fname.lower().endswith('.png'):
            continue
        fpath = os.path.join(_STICKER_DIR, fname)
        key = os.path.splitext(fname)[0]
        try:
            pcoll.load(key, fpath, 'IMAGE')
            keys.append(key)
        except Exception:
            pass
    _STICKER_PREVIEWS = pcoll
    _STICKER_KEYS = keys


def _redraw_n_panels():
    wm = getattr(bpy.context, 'window_manager', None)
    if wm is None:
        return
    for win in wm.windows:
        scr = getattr(win, 'screen', None)
        if scr is None:
            continue
        for area in scr.areas:
            if area.type == 'VIEW_3D':
                for reg in area.regions:
                    if reg.type == 'UI':
                        reg.tag_redraw()


def _sticker_timer_tick():
    global _STICKER_FRAME_IDX, _STICKER_TIMER_ACTIVE
    if not _STICKER_KEYS or _STICKER_PREVIEWS is None:
        _STICKER_TIMER_ACTIVE = False
        return None
    # Stop ticking automatically if Info panel hasn't been drawn recently (0% CPU when collapsed!)
    if (time.monotonic() - _STICKER_LAST_DRAW) > 0.65:
        _STICKER_TIMER_ACTIVE = False
        return None
    _STICKER_FRAME_IDX = (_STICKER_FRAME_IDX + 1) % len(_STICKER_KEYS)
    _redraw_n_panels()
    return 1.0 / _STICKER_FPS


def get_current_sticker_icon_id():
    """Return current frame's icon_id for template_icon() and keep animation timer alive while visible."""
    global _STICKER_LAST_DRAW, _STICKER_TIMER_ACTIVE
    _ensure_loaded()
    if not _STICKER_KEYS or _STICKER_PREVIEWS is None:
        return 0

    _STICKER_LAST_DRAW = time.monotonic()
    if not _STICKER_TIMER_ACTIVE and not bpy.app.background:
        _STICKER_TIMER_ACTIVE = True
        try:
            bpy.app.timers.register(_sticker_timer_tick, first_interval=1.0 / _STICKER_FPS)
        except Exception:
            _STICKER_TIMER_ACTIVE = False

    key = _STICKER_KEYS[_STICKER_FRAME_IDX % len(_STICKER_KEYS)]
    icon = _STICKER_PREVIEWS.get(key)
    return icon.icon_id if icon is not None else 0


def get_frame_count():
    _ensure_loaded()
    return len(_STICKER_KEYS)


def unregister():
    global _STICKER_PREVIEWS, _STICKER_KEYS, _STICKER_FRAME_IDX, _STICKER_TIMER_ACTIVE
    _STICKER_TIMER_ACTIVE = False
    try:
        if bpy.app.timers.is_registered(_sticker_timer_tick):
            bpy.app.timers.unregister(_sticker_timer_tick)
    except Exception:
        pass
    if _STICKER_PREVIEWS is not None:
        try:
            bpy.utils.previews.remove(_STICKER_PREVIEWS)
        except Exception:
            pass
    _STICKER_PREVIEWS = None
    _STICKER_KEYS = []
    _STICKER_FRAME_IDX = 0
