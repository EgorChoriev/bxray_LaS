# addon modules
from . import skybox_dds
from . import fog
from . import world
from . import anim
from . import weather
from . import assets
from . import fx
from . import grass
from . import ik_rig
from . import hud_hands
from . import optimizer
from . import culling
from . import sticker
from . import ops
from . import ui


def register():
    assets.register_icons()
    culling.register()
    ops.register()
    ui.register()


def unregister():
    ui.unregister()
    ops.unregister()
    culling.unregister()
    sticker.unregister()
    assets.unregister_icons()
