"""主构建脚本：装配场景、灯光、相机、渲染"""
import bpy
import sys
import os
import math
import time
from mathutils import Vector, Euler

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kb import mats_def, mesh, parts_base, parts_store, parts_interior, parts_street
from kb.parts_base import L
from kb.mats_def import M

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.render.fps = 24
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.film_transparent = False
    return sc


def setup_world():
    sc = bpy.context.scene
    w = bpy.data.worlds.new("night")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.016, 0.022, 0.048, 1)
    bg.inputs["Strength"].default_value = 1.0
    nt.links.new(bg.outputs[0], out.inputs["Surface"])


def add_light(name, kind, loc, energy, color=(1, 1, 1), size=1.0, rot=None, shadow=True):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if kind == 'AREA':
        ld.size = size
        ld.shape = 'RECTANGLE'
    if kind == 'SUN':
        ld.angle = math.radians(size)
    ob = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(ob)
    ob.location = loc
    if rot:
        ob.rotation_euler = rot
    ob.visible_shadow = shadow
    return ob


def setup_lights():
    s = add_light("moon", 'SUN', (-14, -18, 24), 2.2, (0.52, 0.66, 1.0), size=1.2)
    s.rotation_euler = Euler((math.radians(46), 0, math.radians(-42)))
    add_light("fill", 'AREA', (-11, -13, 7), 180, (0.42, 0.56, 0.95), size=16,
              rot=Euler((math.radians(62), 0, math.radians(-32))))
    for (x, y) in ((0.2, 0.6), (3.0, 0.6), (0.2, 3.0), (3.0, 3.0)):
        add_light("store_light", 'AREA', (x, y, 2.86), 380, (1.0, 0.90, 0.74), size=2.6)
    add_light("canopy_light", 'POINT', (2.4, -2.1, 2.45), 60, (1.0, 0.80, 0.55))
    add_light("spill", 'POINT', (2.4, -3.0, 1.6), 35, (1.0, 0.86, 0.66))
    add_light("sign_light", 'POINT', (2.0, -2.0, 3.3), 40, (1.0, 0.95, 0.85))
    add_light("door_light", 'POINT', (2.4, -0.6, 2.3), 45, (1.0, 0.88, 0.7))
    add_light("fridge_light", 'AREA', (2.6, 3.6, 2.1), 150, (0.80, 0.92, 1.0), size=4.5,
              rot=Euler((math.radians(90), 0, 0)))
    add_light("vend_light", 'POINT', (-0.6, -2.4, 1.4), 45, (0.75, 0.9, 1.0))
    # 橱窗溢光（在地面形成暖色光池）
    for xx in (0.2, 4.6):
        add_light("window_spill", 'POINT', (xx, -1.9, 1.5), 95, (1.0, 0.86, 0.64))
    add_light("window_spill2", 'POINT', (-1.6, 0.6, 1.5), 70, (1.0, 0.86, 0.64))
    add_light("lamp_light", 'POINT', (-5.6, -5.6, 4.65), 70, (1.0, 0.78, 0.5))


def setup_camera(az=225.0, el=26.0, dist=44.0, target=(0.2, 0.8, 2.05), lens=62.0):
    cd = bpy.data.cameras.new("cam")
    cd.lens = lens
    cam = bpy.data.objects.new("cam", cd)
    bpy.context.collection.objects.link(cam)
    a = math.radians(az)
    e = math.radians(el)
    t = Vector(target)
    pos = t + Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * dist
    cam.location = pos
    d = pos - t
    cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    bpy.context.scene.camera = cam
    return cam


def setup_compositor():
    sc = bpy.context.scene
    sc.use_nodes = True
    nt = sc.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new("CompositorNodeRLayers")
    gl = nt.nodes.new("CompositorNodeGlare")
    gl.glare_type = 'BLOOM'
    gl.quality = 'HIGH'
    gl.threshold = 0.78
    gl.mix = -0.18
    gl.size = 8
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt.links.new(gl.outputs["Image"], comp.inputs["Image"])


def setup_freestyle(thickness=1.4, crease=True):
    sc = bpy.context.scene
    sc.render.use_freestyle = True
    vl = sc.view_layers[0]
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(132)
    fs.use_culling = True
    ls = fs.linesets[0]
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new("LS")
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = crease
    ls.select_contour = False
    ls.select_external_contour = False
    ls.select_material_boundary = False
    ls.select_edge_mark = False
    ls.select_suggestive_contour = False
    ls.select_ridge_valley = False
    ls.linestyle.color = (0.018, 0.020, 0.034)
    ls.linestyle.thickness = thickness


def setup_render(res=(1920, 1440), samples=64):
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.eevee.taa_render_samples = samples
    try:
        sc.eevee.use_raytracing = False
    except Exception:
        pass
    try:
        sc.eevee.use_shadows = True
        sc.eevee.shadow_ray_count = 2
        sc.eevee.shadow_step_count = 6
    except Exception:
        pass
    sc.render.use_persistent_data = True


def build_all():
    mats_def.build_materials()
    from kb.mat import outline_mat
    outline_mat()
    parts_base.build_base()
    parts_base.build_ground()
    parts_base.build_markings()
    parts_base.build_drains()
    parts_base.build_puddles()
    parts_store.build_shell()
    parts_store.build_glass()
    parts_store.build_canopy()
    parts_store.build_signs()
    parts_store.build_wall_extras()
    parts_interior.build_interior_room()
    parts_interior.build_shelves()
    parts_interior.build_fridge()
    parts_interior.build_int_details()
    parts_street.build_vending()
    parts_street.build_bikes()
    parts_street.build_bins()
    parts_street.build_lamp()
    parts_street.build_pole()
    parts_street.build_wires()
    parts_street.build_signs_street()
    parts_street.build_guardrail()
    parts_street.build_van()
    parts_street.build_alley()
    parts_street.build_props_small()
    parts_street.build_streaks()
    parts_street.build_neon()


def scene_setup(res=(1920, 1440), samples=64, fs=True):
    sc = reset()
    setup_world()
    build_all()
    setup_lights()
    setup_camera()
    setup_compositor()
    setup_render(res, samples)
    if fs:
        setup_freestyle()
    return sc


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    t0 = time.time()
    sc = scene_setup(res=(1920, 1440), samples=64, fs='--nofs' not in argv)
    print("BUILD %.1fs  objects=%d" % (time.time() - t0, len(bpy.data.objects)))
    if '--save' in argv:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "konbini.blend"))
    if '--still' in argv:
        os.makedirs(os.path.join(OUT, "render"), exist_ok=True)
        sc.render.filepath = os.path.join(OUT, "render", "hero.png")
        bpy.ops.render.render(write_still=True)
        print("STILL %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
