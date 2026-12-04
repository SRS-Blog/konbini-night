"""全局材质定义"""
from . import mat as K

M = {}


def build_materials():
    m = M
    # ---- 底座 / 地面 ----
    m['plinth'] = K.toon('plinth', '#1c1f27', dark=0.55, mid=0.8, th=(0.30, 0.55, 0.78))
    m['plinth_rim'] = K.toon('plinth_rim', '#22262f', dark=0.55, mid=0.8)
    m['asphalt'] = K.toon('asphalt', '#1a1d24', dark=0.45, mid=0.72, shadow_tint=(0.16, 0.19, 0.34), shadow_amt=0.35, th=(0.10, 0.35, 0.62))
    m['asphalt_wet'] = K.toon('asphalt_wet', '#1a1d26', dark=0.5, mid=0.78, shadow_tint=(0.14, 0.18, 0.36), shadow_amt=0.4)
    m['concrete'] = K.toon('concrete', '#6b7180', dark=0.45, mid=0.75, shadow_tint=(0.20, 0.24, 0.42), shadow_amt=0.3)
    m['curb'] = K.toon('curb', '#868c9b', dark=0.45, mid=0.75, shadow_tint=(0.20, 0.24, 0.42), shadow_amt=0.28)
    m['paint'] = K.toon('paint', '#d3d8dd', dark=0.52, mid=0.82, shadow_tint=(0.25, 0.30, 0.50), shadow_amt=0.22)
    m['paint_y'] = K.toon('paint_y', '#e3bf5c', dark=0.5, mid=0.8)
    m['gutter'] = K.toon('gutter', '#33373f', dark=0.5, mid=0.8)
    m['grate'] = K.toon('grate', '#4a4f5c', dark=0.5, mid=0.85)
    m['puddle'] = K.toon('puddle', '#2a3550', dark=0.55, mid=0.9, shadow_tint=(0.18, 0.26, 0.5), shadow_amt=0.5, th=(0.2, 0.5, 0.8))
    m['manhole'] = K.toon('manhole', '#4d515c', dark=0.5, mid=0.8)

    # ---- 建筑 ----
    m['wall'] = K.toon('wall', '#c4bba6', dark=0.42, mid=0.74, shadow_tint=(0.22, 0.24, 0.44), shadow_amt=0.3)
    m['wall2'] = K.toon('wall2', '#ada490', dark=0.42, mid=0.74, shadow_tint=(0.22, 0.24, 0.44), shadow_amt=0.3)
    m['wall_dark'] = K.toon('wall_dark', '#7b7365', dark=0.45, mid=0.75, shadow_tint=(0.2, 0.22, 0.4), shadow_amt=0.35)
    m['roof'] = K.toon('roof', '#3f4450', dark=0.45, mid=0.75, shadow_tint=(0.18, 0.2, 0.38), shadow_amt=0.35)
    m['metal'] = K.toon('metal', '#8d95a4', dark=0.42, mid=0.74, shadow_tint=(0.2, 0.24, 0.44), shadow_amt=0.3)
    m['metal_d'] = K.toon('metal_d', '#33363f', dark=0.5, mid=0.8, shadow_tint=(0.18, 0.2, 0.36), shadow_amt=0.4)
    m['frame'] = K.toon('frame', '#d5d1c4', dark=0.45, mid=0.76, shadow_tint=(0.22, 0.25, 0.45), shadow_amt=0.25)
    m['frame_d'] = K.toon('frame_d', '#6a6e79', dark=0.45, mid=0.75)
    m['rubber'] = K.toon('rubber', '#22242b', dark=0.6, mid=0.85)
    m['brick'] = K.toon('brick', '#7a6a60', dark=0.45, mid=0.75, shadow_tint=(0.2, 0.2, 0.36), shadow_amt=0.35)

    # ---- 品牌 / 发光 ----
    m['brand'] = K.emit('brand', '#2fae90', 1.15)
    m['brand_w'] = K.emit('brand_w', '#fff6e2', 1.55)
    m['brand_c'] = K.emit('brand_c', '#ff7d5c', 1.3)
    m['sign_panel'] = K.emit_grad('sign_panel', '#fff3d8', 1.9)
    m['neon_c'] = K.emit('neon_c', '#5ce8ff', 3.2)
    m['neon_p'] = K.emit('neon_p', '#ff5f9e', 2.6)
    m['neon_o'] = K.emit('neon_o', '#ffa63d', 2.4)
    m['warm_light'] = K.emit('warm_light', '#ffd9a4', 3.4)
    m['cool_light'] = K.emit('cool_light', '#dff0ff', 2.6)
    m['lamp_glow'] = K.emit('lamp_glow', '#ffe0b0', 5.0)
    m['screen'] = K.emit_grad('screen', '#9fe8ff', 1.8)

    # ---- 店内 ----
    m['int_floor'] = K.floor_checker('int_floor', '#b8b2a2', '#a7a191', scale=0.75)
    m['int_wall'] = K.toon('int_wall', '#ece2c8', dark=0.58, mid=0.84, shadow_tint=(0.35, 0.33, 0.42), shadow_amt=0.14, th=(0.08, 0.3, 0.62))
    m['int_ceil'] = K.toon('int_ceil', '#efe7d2', dark=0.6, mid=0.86, th=(0.08, 0.3, 0.62))
    m['ceiling_light'] = K.emit('ceiling_light', '#fffaf0', 4.2)
    m['shelf'] = K.toon('shelf', '#e4e2d8', dark=0.6, mid=0.85, shadow_tint=(0.35, 0.34, 0.42), shadow_amt=0.12)
    m['shelf_d'] = K.toon('shelf_d', '#b9b8b0', dark=0.6, mid=0.85)
    m['fridge_glow'] = K.emit_grad('fridge_glow', '#eaf7ff', 1.9)
    m['counter'] = K.toon('counter', '#d9cfbc', dark=0.6, mid=0.86, shadow_tint=(0.35, 0.32, 0.4), shadow_amt=0.12)
    m['counter_top'] = K.toon('counter_top', '#8b8578', dark=0.6, mid=0.88)
    m['wood'] = K.toon('wood', '#a3764f', dark=0.5, mid=0.8, shadow_tint=(0.24, 0.2, 0.3), shadow_amt=0.25)

    # ---- 商品色 ----
    m['p_red'] = K.toon('p_red', '#d94f3d', dark=0.7, mid=0.9)
    m['p_org'] = K.toon('p_org', '#e8943a', dark=0.7, mid=0.9)
    m['p_yel'] = K.toon('p_yel', '#e8c84a', dark=0.7, mid=0.9)
    m['p_grn'] = K.toon('p_grn', '#4aa863', dark=0.7, mid=0.9)
    m['p_blu'] = K.toon('p_blu', '#3f77c4', dark=0.7, mid=0.9)
    m['p_pur'] = K.toon('p_pur', '#7a5fc0', dark=0.7, mid=0.9)
    m['p_pnk'] = K.toon('p_pnk', '#e07aa0', dark=0.7, mid=0.9)
    m['p_brn'] = K.toon('p_brn', '#8a5c3c', dark=0.7, mid=0.9)
    m['p_wht'] = K.toon('p_wht', '#f0f0ec', dark=0.7, mid=0.9)
    m['p_blk'] = K.toon('p_blk', '#3a3a42', dark=0.7, mid=0.9)
    m['p_tea'] = K.toon('p_tea', '#c98b3a', dark=0.7, mid=0.9)

    # ---- 街道道具 ----
    m['vend_body_r'] = K.toon('vend_body_r', '#c8402f', dark=0.5, mid=0.78, shadow_tint=(0.2, 0.2, 0.36), shadow_amt=0.3)
    m['vend_body_b'] = K.toon('vend_body_b', '#2f5fa8', dark=0.5, mid=0.78, shadow_tint=(0.2, 0.2, 0.36), shadow_amt=0.3)
    m['vend_face'] = K.emit_grad('vend_face', '#eaf6ff', 1.35)
    m['bike'] = K.toon('bike', '#4a4f5e', dark=0.5, mid=0.8)
    m['bike_red'] = K.toon('bike_red', '#b8443c', dark=0.5, mid=0.8)
    m['basket'] = K.toon('basket', '#c9cdd6', dark=0.5, mid=0.8)
    m['guard'] = K.toon('guard', '#a8b0bd', dark=0.45, mid=0.78, shadow_tint=(0.2, 0.24, 0.44), shadow_amt=0.3)
    m['pole'] = K.toon('pole', '#8d949f', dark=0.45, mid=0.78, shadow_tint=(0.2, 0.22, 0.4), shadow_amt=0.32)
    m['wire'] = K.toon('wire', '#15171d', dark=0.7, mid=0.9)
    m['sign_blue'] = K.toon('sign_blue', '#2f5aa8', dark=0.55, mid=0.85)
    m['sign_red'] = K.toon('sign_red', '#c03a32', dark=0.55, mid=0.85)
    m['sign_wht'] = K.toon('sign_wht', '#eef0f2', dark=0.6, mid=0.88)
    m['mirror'] = K.emit('mirror', '#cfe6f2', 1.1)
    m['plant'] = K.toon('plant', '#3f7a4e', dark=0.45, mid=0.75, shadow_tint=(0.15, 0.24, 0.3), shadow_amt=0.3)
    m['pot'] = K.toon('pot', '#a06048', dark=0.45, mid=0.75)
    m['van'] = K.toon('van', '#7e8590', dark=0.45, mid=0.78, shadow_tint=(0.2, 0.24, 0.44), shadow_amt=0.3)
    m['van_glass'] = K.toon('van_glass', '#2a3a4e', dark=0.6, mid=0.9)
    m['umbrella_a'] = K.toon('umbrella_a', '#3d6fa8', dark=0.5, mid=0.8)
    m['umbrella_b'] = K.toon('umbrella_b', '#c85a6a', dark=0.5, mid=0.8)
    m['paper'] = K.toon('paper', '#efe9dc', dark=0.62, mid=0.88)
    m['window_lit'] = K.emit('window_lit', '#ffc98a', 0.75)
    m['window_dark'] = K.toon('window_dark', '#1c2230', dark=0.6, mid=0.9)
    m['glass_hl'] = K.emit_alpha('glass_hl', '#dff2ff', 0.85, 0.15)
    m['mat_door'] = K.toon('mat_door', '#3b3b44', dark=0.55, mid=0.85)
    m['mat_door2'] = K.toon('mat_door2', '#5e5e68', dark=0.55, mid=0.85)
    m['fridge_body'] = K.toon('fridge_body', '#dcdcd6', dark=0.6, mid=0.88, shadow_tint=(0.34, 0.33, 0.42), shadow_amt=0.12)
    m['glass'] = K.glass('glass', tint=(0.88, 0.93, 0.99), alpha=0.04)
    m['glass_door'] = K.glass('glass_door', tint=(0.78, 0.9, 1.0), alpha=0.05)

    # ---- 湿地面反光条 ----
    for nm, col in (('st_w', '#ffd9a0'), ('st_c', '#6ce8ff'), ('st_p', '#ff6fa8')):
        for i, a in enumerate((0.22, 0.10, 0.04)):
            m['%s%d' % (nm, i)] = K.emit_alpha('%s%d' % (nm, i), col, 1.7, a)
    return m
