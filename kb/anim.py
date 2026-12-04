"""入场动画：所有部件按时间片从地面生长/弹出，相机缓慢环绕，灯光渐亮"""
import bpy
import math
from mathutils import Vector

TOTAL = 168


def _fcurves(ob):
    ad = ob.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    try:
        fcs = list(act.fcurves)
        if fcs:
            return fcs
    except Exception:
        pass
    try:
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    return list(cb.fcurves)
    except Exception:
        pass
    return []


def _ease(ob, frame, interp='BACK', easing='EASE_OUT'):
    for fc in _fcurves(ob):
        for kp in fc.keyframe_points:
            if abs(kp.co[0] - frame) < 0.5:
                kp.interpolation = interp
                kp.easing = easing


def animate_parts(parts, total=TOTAL):
    for (ob, t, mode, dz, dur) in parts:
        f0 = 6.0 + t * 116.0
        z0 = ob.location.z
        d = max(12.0, dur)
        # 起始：极小 + 埋入地下
        ob.scale = (0.0012, 0.0012, 0.0012)
        ob.location.z = z0 + dz
        ob.keyframe_insert('scale', frame=f0)
        ob.keyframe_insert('location', frame=f0)
        # 过冲
        ob.scale = (1.055, 1.055, 1.055)
        ob.location.z = z0 + 0.035
        ob.keyframe_insert('scale', frame=f0 + d * 0.62)
        ob.keyframe_insert('location', frame=f0 + d * 0.62)
        # 落位
        ob.scale = (1.0, 1.0, 1.0)
        ob.location.z = z0
        ob.keyframe_insert('scale', frame=f0 + d)
        ob.keyframe_insert('location', frame=f0 + d)
        _ease(ob, f0, 'BACK', 'EASE_OUT')
        _ease(ob, f0 + d * 0.62, 'QUAD', 'EASE_OUT')


def animate_camera(cam, total=TOTAL):
    keys = [(1, 232.0, 33.0, 55.0), (56, 228.5, 29.5, 49.0),
            (112, 226.0, 27.0, 45.5), (total, 225.0, 26.0, 44.0)]
    target = Vector((0.2, 0.8, 2.05))
    for (f, az, el, dist) in keys:
        a, e = math.radians(az), math.radians(el)
        pos = target + Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * dist
        cam.location = pos
        d = pos - target
        cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        cam.keyframe_insert('location', frame=f)
        cam.keyframe_insert('rotation_euler', frame=f)
    _ease(cam, 1, 'SINE', 'EASE_IN_OUT')


def animate_lights(f_start=30, f_end=100, world_from=0.55):
    for ob in bpy.data.objects:
        if ob.type != 'LIGHT':
            continue
        e = ob.data.energy
        ob.data.energy = e * 0.55
        ob.data.keyframe_insert('energy', frame=1)
        ob.data.energy = e * 0.62
        ob.data.keyframe_insert('energy', frame=f_start)
        ob.data.energy = e
        ob.data.keyframe_insert('energy', frame=f_end)
        ob.data.energy = e
        ob.data.keyframe_insert('energy', frame=TOTAL)
    w = bpy.context.scene.world
    if w and w.use_nodes:
        bg = w.node_tree.nodes.get("Background")
        if bg:
            bg.inputs["Strength"].default_value = 0.0
            bg.inputs["Strength"].keyframe_insert('default_value', frame=1)
            bg.inputs["Strength"].default_value = world_from
            bg.inputs["Strength"].keyframe_insert('default_value', frame=f_start)
            bg.inputs["Strength"].default_value = 1.0
            bg.inputs["Strength"].keyframe_insert('default_value', frame=f_end)


def animate_all(parts, cam):
    animate_parts(parts)
    animate_camera(cam)
    animate_lights()
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = TOTAL
