# standart modules
import os
import time

# blender modules
import bpy

# addon modules
from . import header
from . import shader
from . import visual
from . import vb
from . import ib
from . import swi
from . import cform
from . import geom
from . import light
from . import glow
from . import sector
from . import portal
from . import name
from .. import fmt
from ... import ogf
from .... import log
from .... import text
from .... import utils
from .... import rw


class Level:
    def __init__(self):
        self.addon_version = utils.addon_version_number()

        self.name = None
        self.file = None
        self.path = None
        self.context = None

        self.xrlc_version = None

        self.materials = None
        self.images = None
        self.shaders = None
        self.textures = None
        self.shaders_or_textures = None

        self.vertex_buffers = None
        self.indices_buffers = None
        self.swis = None

        self.visuals = []
        self.hierrarhy_visuals = []

        self.collections = {}
        self.sectors_objects = {}
        self.loaded_geometry = {}


def _create_level_object(level, level_collection):
    level_object = utils.obj.create_object(level.name, None, False)

    level_collection.objects.link(level_object)
    if not utils.version.IS_28:
        utils.version.link_object(level_object)

    level_object.xray.is_level = True
    level_object.xray.level.object_type = 'LEVEL'

    return level_object


def _create_level_collections(level, skip_junk=False):
    if utils.version.IS_28:
        scene_collection = bpy.context.scene.collection
    else:
        scene_collection = None

    # create main collection
    level_collection = utils.version.create_collection(
        level.name,
        scene_collection
    )
    level.collections[name.LEVEL_MAIN_COLLECTION_NAME] = level_collection

    skip_top = {
        name.LEVEL_CFORM_COLLECTION_NAME,
        name.LEVEL_GLOWS_COLLECTION_NAME,
        name.LEVEL_PORTALS_COLLECTION_NAME,
    } if skip_junk else set()

    # create level collections
    for collection_name in name.LEVEL_COLLECTION_NAMES:
        if collection_name in skip_top:
            continue
        collection = utils.version.create_collection(
            collection_name,
            level_collection
        )
        level.collections[collection_name] = collection

    # create visuals collections
    visuals_collection = level.collections[name.LEVEL_VISUALS_COLLECTION_NAME]
    for collection_name in name.LEVEL_VISUALS_COLLECTION_NAMES:
        if skip_junk and collection_name == name.LEVEL_VISUALS_LOD_COLLECTION_NAME:
            continue
        collection = utils.version.create_collection(
            collection_name,
            visuals_collection
        )
        level.collections[collection_name] = collection

    return level_collection


def _import_level_steps(level, context, chunks, chunks_ids, level_object, step_budget_sec=0.08):
    """Time-sliced generator yielding (progress_0_to_1, status_text) so Blender stays responsive."""
    skip_junk = getattr(context, 'skip_junk_collections', True)
    merge_lights = getattr(context, 'merge_close_lights', True)
    merge_dist = getattr(context, 'light_merge_distance', 1.5)
    split_meshes = getattr(context, 'split_combined_meshes', True)
    split_gap = getattr(context, 'split_cluster_gap', 1.5)
    split_pivot = getattr(context, 'split_pivot_mode', 'BOTTOM_CENTER')
    lvl_tag = f'[{level.name}]'

    # 1. Shaders & Materials (5% -> 22%)
    yield (0.05, f'{lvl_tag} Loading materials & shaders...')
    if level.xrlc_version >= fmt.VERSION_12 and chunks_ids.SHADERS in chunks:
        sh_data = chunks.pop(chunks_ids.SHADERS)
        packed_reader = rw.read.PackedReader(sh_data)
        shaders_count = packed_reader.uint32()
        level.materials = []
        level.images = []
        t_tick = time.perf_counter()
        for idx in range(shaders_count):
            sh_str = packed_reader.gets()
            if sh_str:
                bpy_mat, bpy_img = shader.import_shader(level, context, sh_str)
            else:
                bpy_mat = None
                bpy_img = None
            level.materials.append(bpy_mat)
            level.images.append(bpy_img)
            if (idx + 1) % 8 == 0 and (time.perf_counter() - t_tick) >= step_budget_sec:
                frac = 0.05 + 0.17 * ((idx + 1) / max(1, shaders_count))
                yield (frac, f'{lvl_tag} Materials: {idx + 1}/{shaders_count}')
                t_tick = time.perf_counter()
    else:
        shader.import_shaders(level, context, chunks, chunks_ids)
        shader.import_textures(level, chunks, chunks_ids)

    # 2. Geometry Buffers: VB / IB / SWI (22% -> 30%)
    yield (0.23, f'{lvl_tag} Reading vertex buffers...')
    vb.import_vertex_buffers(level, chunks, chunks_ids)

    yield (0.28, f'{lvl_tag} Reading index & SWI buffers...')
    ib.import_indices_buffers(level, chunks, chunks_ids)
    swi.import_swi_buffers(level, chunks, chunks_ids)

    # 3. Visuals — progressive batch import (30% -> 90%)
    vis_data = chunks.pop(chunks_ids.VISUALS)
    vis_list = list(rw.read.ChunkedReader(vis_data))
    total_vis = len(vis_list)
    yield (0.30, f'{lvl_tag} Building geometry: 0/{total_vis}')

    t_tick = time.perf_counter()
    for done, (visual_id, visual_chunk) in enumerate(vis_list, 1):
        ogf.imp.main.import_level_visual(visual_chunk, visual_id, level)
        if done % 25 == 0 and (time.perf_counter() - t_tick) >= step_budget_sec:
            frac = 0.30 + 0.60 * (done / max(1, total_vis))
            pct = int(round(100.0 * done / max(1, total_vis)))
            yield (frac, f'{lvl_tag} Loading geometry: {done}/{total_vis} ({pct}%)')
            t_tick = time.perf_counter()

    yield (0.91, f'{lvl_tag} Linking hierarchy & sectors...')
    visual._set_hierrarhy_children(level)
    sector.import_sectors(level, level_object, chunks, chunks_ids)

    # 4. Portals, Glows, CForm (only when skip_junk is False)
    if not skip_junk:
        yield (0.93, f'{lvl_tag} Importing portals & glows...')
        portal.import_portals(level, level_object, chunks, chunks_ids)
        glow.import_glows(level, level_object, chunks, chunks_ids)

    # 5. Lights (95%)
    yield (0.95, f'{lvl_tag} Importing lights...')
    light.import_lights(level, level_object, chunks, chunks_ids)

    if not skip_junk:
        yield (0.97, f'{lvl_tag} Importing CForm...')
        cform.import_cform(context, level, chunks, chunks_ids)

    # 6. Merge overlapping lights
    if merge_lights:
        yield (0.86 if split_meshes else 0.98, f'{lvl_tag} Merging overlapping lights...')
        from ....las import optimizer as las_opt
        lights_col = level.collections.get(name.LEVEL_LIGHTS_COLLECTION_NAME)
        if lights_col is not None:
            bpy.context.view_layer.update()
            las_opt.merge_overlapping_lights(
                distance=merge_dist,
                lights_pool=list(lights_col.objects),
            )

    # 7. Split combined level meshes into spatially separate objects & set proper pivots
    if split_meshes:
        from ....las import culling as las_cull
        mesh_objs = [o for o in level.visuals if o is not None and o.type == 'MESH']
        yield from las_cull.split_and_fix_pivots_steps(
            mesh_objs,
            cluster_gap=split_gap,
            pivot_mode=split_pivot,
            step_budget_sec=step_budget_sec,
            progress_start=0.88,
            progress_end=0.99,
            label_prefix=f'{lvl_tag} Splitting objects & pivots',
        )

    yield (1.0, f'{lvl_tag} Import finished!')


def _import_main_steps(context, level):
    lvl_tag = f'[{level.name}]'
    yield (0.01, f'{lvl_tag} Reading level file chunks...')
    chunks = rw.utils.get_file_chunks(level.file)
    header.get_version(level, chunks, context.filepath)

    yield (0.03, f'{lvl_tag} Reading level.geom...')
    geom.read_geom(level, chunks, context)
    chunks_ids = fmt.ver_chunks[level.xrlc_version]

    skip_junk = getattr(context, 'skip_junk_collections', True)
    level_collection = _create_level_collections(level, skip_junk=skip_junk)
    level_object = _create_level_object(level, level_collection)

    yield from _import_level_steps(level, context, chunks, chunks_ids, level_object)


def _get_level_name(file_path):
    dir_path = os.path.dirname(file_path)
    return os.path.basename(dir_path)


def _check_levels_folder(context):
    if not context.lvl_mod_folder and not context.lvl_folder:
        log.warn(text.warn.level_folder_not_spec)


def import_file_steps(imp_ctx):
    """Generator version of import_file for responsive modal progress bar in Blender UI."""
    saved_ctx = log._context
    log._context = log._LoggerContext({log.CONTEXT_NAME: 'import-game-level'}, saved_ctx)
    try:
        utils.stats.status('Import File', imp_ctx.filepath)

        level = Level()
        level.context = imp_ctx
        level.file = imp_ctx.filepath
        level.name = _get_level_name(imp_ctx.filepath)
        level.path = os.path.dirname(imp_ctx.filepath)

        imp_ctx.level_path = os.path.dirname(level.file)
        imp_ctx.level_name = level.name

        _check_levels_folder(imp_ctx)
        yield from _import_main_steps(imp_ctx, level)
    finally:
        log._context = saved_ctx


@log.with_context(name='import-game-level')
@utils.stats.timer
def import_file(imp_ctx):
    for _ in import_file_steps(imp_ctx):
        pass
