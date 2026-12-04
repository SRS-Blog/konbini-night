"""卡通(三渲二)材质库 —— 所有材质统一走 Diffuse -> ShaderToRGB -> 硬分层 ColorRamp -> Emission 的管线。
这样能在 EEVEE 下得到干净的动画赛璐璐分层，且不受 GI 干扰。"""
import bpy


def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hexc(h, mul=1.0):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (srgb_to_lin(r) * mul, srgb_to_lin(g) * mul, srgb_to_lin(b) * mul, 1.0)


def mix(a, b, t):
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(3)) + (1.0,)


_CACHE = {}


def _nt(mat):
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    return nt


def toon(name, rgb, dark=0.30, mid=0.63, hi=1.02, shadow_tint=(0.22, 0.28, 0.52),
         shadow_amt=0.20, th=(0.14, 0.40, 0.70), rough=0.0):
    """三段式赛璐璐材质。rgb 可为 hex 字符串或线性元组。"""
    key = ('toon', name, rgb, dark, mid, hi, shadow_tint, shadow_amt, th)
    if key in _CACHE:
        return _CACHE[key]
    if isinstance(rgb, str):
        rgb = hexc(rgb)[:3]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.interpolation = 'CONSTANT'

    c0 = mix([c * dark for c in rgb], shadow_tint, shadow_amt)
    c1 = mix([c * mid for c in rgb], shadow_tint, shadow_amt * 0.5)
    c2 = [min(1.0, c * hi) for c in rgb] + [1.0]
    c3 = [min(1.0, c * (hi + 0.10)) for c in rgb] + [1.0]

    els = cr.elements
    els[0].position = 0.0
    els[0].color = c0
    els[1].position = th[0]
    els[1].color = c1
    e2 = els.new(th[1]); e2.color = c2
    e3 = els.new(th[2]); e3.color = c3

    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Strength"].default_value = 1.0
    nt.links.new(dif.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], emi.inputs["Color"])
    nt.links.new(emi.outputs[0], out.inputs["Surface"])
    mat["base_rgb"] = rgb
    _CACHE[key] = mat
    return mat


def toon_warm(name, rgb, **kw):
    kw.setdefault('shadow_tint', (0.30, 0.26, 0.40))
    return toon(name, rgb, **kw)


def emit(name, rgb, strength=1.0):
    key = ('emit', name, rgb, strength)
    if key in _CACHE:
        return _CACHE[key]
    if isinstance(rgb, str):
        rgb = hexc(rgb)[:3]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
    emi.inputs["Strength"].default_value = strength
    nt.links.new(emi.outputs[0], out.inputs["Surface"])
    mat["base_rgb"] = rgb
    mat["emit_strength"] = strength
    _CACHE[key] = mat
    return mat


def emit_grad(name, rgb, strength=1.0, axis='Z'):
    """带柔和高光渐变的自发光（用于灯箱、屏幕、霓虹）"""
    key = ('eg', name, rgb, strength)
    if key in _CACHE:
        return _CACHE[key]
    if isinstance(rgb, str):
        rgb = hexc(rgb)[:3]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (rgb[0] * 0.55, rgb[1] * 0.55, rgb[2] * 0.55, 1)
    ramp.color_ramp.elements[1].color = (min(1, rgb[0] * 1.15), min(1, rgb[1] * 1.15), min(1, rgb[2] * 1.15), 1)
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Strength"].default_value = strength
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs[2 if axis == 'Z' else 1], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], emi.inputs["Color"])
    nt.links.new(emi.outputs[0], out.inputs["Surface"])
    mat["base_rgb"] = rgb
    _CACHE[key] = mat
    return mat


def emit_alpha(name, rgb, strength=1.0, alpha=0.3):
    key = ('ea', name, rgb, strength, alpha)
    if key in _CACHE:
        return _CACHE[key]
    if isinstance(rgb, str):
        rgb = hexc(rgb)[:3]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
    emi.inputs["Strength"].default_value = strength
    mixs = nt.nodes.new("ShaderNodeMixShader")
    mixs.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mixs.inputs[1])
    nt.links.new(emi.outputs[0], mixs.inputs[2])
    nt.links.new(mixs.outputs[0], out.inputs["Surface"])
    mat.surface_render_method = 'BLENDED'
    _CACHE[key] = mat
    return mat


def glass(name="glass", tint=(0.70, 0.85, 0.95), alpha=0.10):
    key = ('glass', name, tint, alpha)
    if key in _CACHE:
        return _CACHE[key]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    # 菲涅尔边缘增强 + 基础透明
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.22
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = 'MULTIPLY_ADD'
    mul.inputs[1].default_value = 0.20
    mul.inputs[2].default_value = alpha
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (tint[0], tint[1], tint[2], 1)
    emi.inputs["Strength"].default_value = 0.14
    mixs = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lw.outputs["Fresnel"], mul.inputs[0])
    nt.links.new(mul.outputs[0], mixs.inputs[0])
    nt.links.new(tr.outputs[0], mixs.inputs[1])
    nt.links.new(emi.outputs[0], mixs.inputs[2])
    nt.links.new(mixs.outputs[0], out.inputs["Surface"])
    mat.surface_render_method = 'BLENDED'
    mat.use_backface_culling = False
    try:
        mat.use_transparent_shadow = True
    except Exception:
        pass
    _CACHE[key] = mat
    return mat


def outline_mat():
    if 'OUTLINE' in _CACHE:
        return _CACHE['OUTLINE']
    mat = bpy.data.materials.new("OUTLINE")
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = 'DOT_PRODUCT'
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = 'LESS_THAN'
    gt.inputs[1].default_value = 0.0
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (0.010, 0.012, 0.024, 1)
    emi.inputs["Strength"].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mixs = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(geo.outputs["Normal"], dot.inputs[0])
    nt.links.new(geo.outputs["Incoming"], dot.inputs[1])
    nt.links.new(dot.outputs["Value"], gt.inputs[0])
    nt.links.new(gt.outputs[0], mixs.inputs[0])
    nt.links.new(tr.outputs[0], mixs.inputs[1])
    nt.links.new(emi.outputs[0], mixs.inputs[2])
    nt.links.new(mixs.outputs[0], out.inputs["Surface"])
    mat.surface_render_method = 'BLENDED'
    mat.use_backface_culling = True
    mat.use_transparent_shadow = True
    _CACHE['OUTLINE'] = mat
    return mat


def flat(name, rgb, strength=1.0):
    """无光照纯色（用于地面涂装等，避免被阴影打脏）"""
    key = ('flat', name, rgb, strength)
    if key in _CACHE:
        return _CACHE[key]
    if isinstance(rgb, str):
        rgb = hexc(rgb)[:3]
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1)
    emi.inputs["Strength"].default_value = strength
    nt.links.new(emi.outputs[0], out.inputs["Surface"])
    mat["base_rgb"] = rgb
    _CACHE[key] = mat
    return mat


def floor_checker(name, c1, c2, scale=0.55):
    """地砖：程序化棋盘 + 卡通分层，用于店内地面"""
    key = ('chk', name, c1, c2, scale)
    if key in _CACHE:
        return _CACHE[key]
    a = hexc(c1)[:3] if isinstance(c1, str) else c1
    b = hexc(c2)[:3] if isinstance(c2, str) else c2
    mat = bpy.data.materials.new(name)
    nt = _nt(mat)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Color1"].default_value = (a[0], a[1], a[2], 1)
    ck.inputs["Color2"].default_value = (b[0], b[1], b[2], 1)
    ck.inputs["Scale"].default_value = 1.0
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = 'CONSTANT'
    ramp.color_ramp.elements[0].color = (0.35, 0.33, 0.36, 1)
    ramp.color_ramp.elements[1].position = 0.3
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type = 'RGBA'
    mul.blend_type = 'MULTIPLY'
    mul.inputs[0].default_value = 1.0
    emi = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    nt.links.new(mp.outputs[0], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], dif.inputs["Color"])
    nt.links.new(dif.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], ramp.inputs[0])
    nt.links.new(ck.outputs["Color"], mul.inputs[6])
    nt.links.new(ramp.outputs["Color"], mul.inputs[7])
    nt.links.new(mul.outputs[2], emi.inputs["Color"])
    nt.links.new(emi.outputs[0], out.inputs["Surface"])
    _CACHE[key] = mat
    return mat
