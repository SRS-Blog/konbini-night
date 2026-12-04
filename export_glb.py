import bpy, sys, os
sys.path.insert(0, r"G:/environment/konbini-night")
from kb.build import scene_setup
from kb.mesh import PARTS
from kb.anim import animate_all

sc = scene_setup(res=(800, 600), samples=8, fs=False)
animate_all(PARTS, sc.camera)

def flat_mat(mat):
    rgb = tuple(mat.get("base_rgb", (0.8, 0.8, 0.8)))
    strength = float(mat.get("emit_strength", 0.0))
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
    bsdf.inputs["Roughness"].default_value = 0.85
    bsdf.inputs["Metallic"].default_value = 0.0
    if strength > 0:
        bsdf.inputs["Emission Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
        bsdf.inputs["Emission Strength"].default_value = min(1.5, strength * 0.55)
    else:
        bsdf.inputs["Emission Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
        bsdf.inputs["Emission Strength"].default_value = 0.10
    nt.links.new(bsdf.outputs[0], out.inputs["Surface"])
    mat.surface_render_method = 'DITHERED'
    if "glass" in mat.name or "OUTLINE" in mat.name:
        bsdf.inputs["Alpha"].default_value = 0.30 if "glass" in mat.name else 1.0
        mat.surface_render_method = 'BLENDED'
    return mat

for m in list(bpy.data.materials):
    if m.name == 'OUTLINE':
        continue
    flat_mat(m)

for ob in bpy.data.objects:
    if ob.type == 'LIGHT':
        ob.hide_render = True
    if ob.type == 'CAMERA':
        ob.hide_render = True

bpy.ops.export_scene.gltf(
    filepath=r"G:/environment/konbini-night/konbini.glb",
    export_format='GLB',
    export_animations=True,
    export_animation_mode='SCENE',
    export_apply=True,
    export_yup=True,
    export_cameras=False,
    export_lights=False,
)
print("GLB OK", os.path.getsize(r"G:/environment/konbini-night/konbini.glb") // 1024, "KB")
