bl_info = {
    'name': 'bxray_LaS',
    'author': 'Vakhurin Sergey (igel), Pavel_Blend, Viktoria Danchenko, theysani, EgorChoriev',
    'version': (2, 49, 7),
    'blender': (2, 80, 0),
    'category': 'Import-Export',
    'location': 'File > Import/Export',
    'support': 'COMMUNITY',
    'description': 'Import/Export X-Ray Engine files (S.T.A.L.K.E.R.) with built-in STALKER Shading, LAS Weather/Fog/FX/IK Rig, Animation Studio & Level Optimizer.',
    'wiki_url': 'https://github.com/EgorChoriev/bxray_LaS',
    'doc_url': 'https://github.com/EgorChoriev/bxray_LaS',
    'tracker_url': 'https://github.com/EgorChoriev/bxray_LaS/issues'
}


def register():
    # first import of required blender modules.
    # used in other modules.
    import bpy.utils.previews
    import bpy_extras.io_utils

    # registration
    from . import addon
    addon.register()

    # configuring addon modules.
    from . import utils
    utils.addon_version = bl_info['version']


def unregister():
    # import of required blender modules.
    # used in other modules.
    import bpy.utils.previews
    import bpy_extras.io_utils

    # unregistration
    from . import addon
    addon.unregister()
