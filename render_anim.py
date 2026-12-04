import bpy, sys, os, time
sys.path.insert(0, r"G:/environment/konbini-night")
from kb.build import scene_setup
from kb.mesh import PARTS
from kb.anim import animate_all
sc = scene_setup(res=(1024, 768), samples=16, fs=True)
animate_all(PARTS, sc.camera)
sc.render.filepath = r"G:/environment/konbini-night/render/anim/f_"
sc.render.image_settings.file_format = 'PNG'
sc.render.use_overwrite = True
t = time.time()
bpy.ops.render.render(animation=True)
print("ANIM DONE %.1f min" % ((time.time()-t)/60))
