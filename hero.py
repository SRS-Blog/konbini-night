import bpy, sys, time
sys.path.insert(0, r"G:/environment/konbini-night")
from kb.build import scene_setup
from kb.mesh import PARTS
from kb.anim import animate_all
sc = scene_setup(res=(1920, 1440), samples=64, fs=True)
animate_all(PARTS, sc.camera)
sc.frame_set(168)
t = time.time()
sc.render.filepath = r"G:/environment/konbini-night/render/hero.png"
bpy.ops.render.render(write_still=True)
print("HERO %.1fs" % (time.time()-t))
bpy.ops.wm.save_as_mainfile(filepath=r"G:/environment/konbini-night/konbini.blend")
print("BLEND SAVED")
