"""便利店建筑主体：墙体、玻璃幕墙、自动门、雨棚、招牌、屋顶设备"""
import math
from .mesh import MB, FONT_JP, FONT_JP_R
from .mats_def import M
from .parts_base import L

BX0, BX1, BY0, BY1 = L['BX0'], L['BX1'], L['BY0'], L['BY1']
WT = L['WALL_T']
H1, H2 = L['H1'], L['H2']
GLASS_TOP = 2.80
FASCIA_Z0, FASCIA_Z1 = 2.85, 3.55
ENT_X0, ENT_X1 = 1.35, 3.45
FL2 = L['FL2_Y']


def build_shell():
    w = MB('shell_walls', origin=(BX0, BY0, 0), t=0.30, mode='grow', dz=-0.75, dur=26, outline_w=0.03)
    w.box(BX0, BX1, BY1 - WT, BY1, 0, H1, M['wall'])
    w.box(BX1 - WT, BX1, BY0, BY1, 0, H1, M['wall2'])
    w.box(BX0, BX0 + WT, FL2 - 0.05, BY1, 0, H1, M['wall'])
    w.box(BX0, BX0 + WT, BY0, BY0 + WT, 0, H1, M['wall'])
    w.box(BX0, BX1, BY0, BY0 + WT, GLASS_TOP, H1, M['wall'])
    # 窗下矮墙
    w.box(BX0, BX1, BY0, BY0 + WT, 0, 0.30, M['wall'])
    w.box(BX0, BX0 + WT, BY0, FL2, 0, 0.30, M['wall'])
    # 檐口线
    w.box(BX0 - 0.02, BX1 + 0.02, BY0 - 0.04, BY0, FASCIA_Z0 - 0.02, FASCIA_Z0 + 0.04, M['frame_d'])
    w.box(BX0 - 0.04, BX0, BY0, FL2, FASCIA_Z0 - 0.02, FASCIA_Z0 + 0.04, M['frame_d'])
    w.build()

    r = MB('shell_roof', origin=(BX0, BY0, 0), t=0.42, mode='grow', dz=-0.6, dur=24, outline_w=0.03)
    r.box(BX0, BX1, BY0, FL2, H1, H1 + 0.14, M['roof'])
    # 女儿墙
    r.box(BX0, BX1, BY0, BY0 + 0.14, H1 + 0.14, H1 + 0.52, M['wall2'])
    r.box(BX0, BX0 + 0.14, BY0, FL2, H1 + 0.14, H1 + 0.52, M['wall2'])
    r.box(BX0 - 0.02, BX1 + 0.02, BY0 - 0.02, BY0 + 0.16, H1 + 0.50, H1 + 0.56, M['frame_d'])
    # 二层
    r.box(BX0, BX1, FL2, BY1, H1, H2, M['wall2'])
    r.box(BX0 - 0.04, BX1 + 0.04, FL2 - 0.04, BY1 + 0.04, H2, H2 + 0.18, M['roof'])
    # 二层窗
    for (y0, y1, lit) in ((2.85, 3.45, True), (3.75, 4.35, False)):
        r.box(BX0 - 0.05, BX0, y0, y1, 4.45, 5.45, M['frame_d'])
        r.box(BX0 - 0.065, BX0 - 0.05, y0 + 0.07, y1 - 0.07, 4.52, 5.38,
              M['window_lit'] if lit else M['window_dark'])
    r.box(1.1, 2.5, FL2 - 0.05, FL2, 4.5, 5.5, M['frame_d'])
    r.box(1.17, 2.43, FL2 - 0.065, FL2 - 0.05, 4.57, 5.43, M['window_dark'])
    # 二层外挂机 + 管道
    r.box(3.3, 4.05, FL2 - 0.42, FL2 - 0.05, 3.9, 4.45, M['metal'])
    r.cyl((3.67, FL2 - 0.44, 4.17), 0.19, 0.04, M['metal_d'], seg=14)
    r.cyl((BX0 + 0.06, 3.05, H1), 0.05, H2 - H1, M['metal_d'], seg=8)
    r.cyl((BX0 + 0.06, 5.2, H1), 0.05, H2 - H1, M['metal_d'], seg=8)
    # 二层竖向灯箱
    r.box(BX0 - 0.34, BX0 - 0.02, 3.62, 4.42, 3.75, 5.95, M['sign_panel'])
    r.box(BX0 - 0.35, BX0 - 0.34, 3.66, 4.38, 3.79, 3.95, M['brand'])
    r.box(BX0 - 0.35, BX0 - 0.34, 3.66, 4.38, 5.75, 5.91, M['brand'])
    for i, ch in enumerate("ほしまーと"):
        r.text(ch, 0.19, (BX0 - 0.355, 4.02, 5.62 - i * 0.21), M['brand'],
               rot=(math.pi / 2, 0, math.pi / 2), extrude=0.008)
    # 二层小窗雨篷
    r.box(BX0 - 0.3, BX0, 2.8, 3.5, 5.48, 5.54, M['metal_d'])
    # 二层墙面壁灯
    r.box(BX0 - 0.16, BX0 - 0.02, 4.6, 4.75, 3.55, 3.62, M['metal_d'])
    r.box(BX0 - 0.14, BX0 - 0.04, 4.62, 4.73, 3.5, 3.55, M['warm_light'])
    r.build()

    eq = MB('roof_equip', origin=(2.0, 0.6, H1), t=0.62, mode='grow', dz=-0.4, dur=20, outline_w=0.022)
    for (x, y) in ((0.0, 0.75), (1.35, 0.75)):
        eq.box(x, x + 0.95, y, y + 0.42, H1 + 0.14, H1 + 0.82, M['metal'])
        eq.box(x + 0.05, x + 0.9, y - 0.012, y + 0.015, H1 + 0.2, H1 + 0.76, M['metal_d'])
        eq.cyl((x + 0.47, y + 0.02, H1 + 0.48), 0.24, 0.02, M['metal_d'], seg=16)
        eq.box(x + 0.05, x + 0.15, y, y + 0.42, H1 + 0.14, H1 + 0.2, M['metal_d'])
        eq.box(x + 0.8, x + 0.9, y, y + 0.42, H1 + 0.14, H1 + 0.2, M['metal_d'])
    for (x, y, h) in ((3.05, 1.6, 0.9), (3.6, 1.0, 0.55)):
        eq.cyl((x, y, H1 + 0.14), 0.13, h, M['metal'], seg=12)
        eq.cyl((x, y, H1 + 0.14 + h), 0.2, 0.07, M['metal_d'], seg=12)
    eq.cyl((4.5, 1.75, H1 + 0.14), 0.09, 0.5, M['metal_d'], seg=10)
    eq.cyl((4.5, 1.75, H1 + 0.64), 0.3, 0.1, M['metal'], seg=14)
    eq.cyl((5.4, 0.45, H1 + 0.14), 0.035, 1.5, M['metal_d'], seg=8)
    for i in range(4):
        eq.box(5.15, 5.65, 0.43, 0.47, H1 + 1.1 + i * 0.12, H1 + 1.13 + i * 0.12, M['metal_d'])
    for i in range(2):
        eq.box(2.3 + i * 0.07, 2.85 - i * 0.07, 1.25, 1.6, H1 + 0.14 + i * 0.17, H1 + 0.29 + i * 0.17, M['p_blu'])
    eq.build()


def build_glass():
    g = MB('glass', origin=(0, BY0, 0), t=0.50, mode='grow', dz=-0.6, dur=24, outline=False)
    z0, z1 = 0.30, GLASS_TOP
    g.box(BX0 + WT, ENT_X0, BY0 + 0.07, BY0 + 0.10, z0, z1, M['glass'])
    g.box(ENT_X1, BX1, BY0 + 0.07, BY0 + 0.10, z0, z1, M['glass'])
    g.box(BX0 + 0.07, BX0 + 0.10, BY0 + WT, FL2 - 0.05, z0, z1, M['glass'])
    # 自动门
    g.box(ENT_X0 + 0.07, 2.36, BY0 + 0.06, BY0 + 0.09, z0 + 0.02, 2.72, M['glass_door'])
    g.box(2.48, ENT_X1 - 0.07, BY0 + 0.06, BY0 + 0.09, z0 + 0.02, 2.72, M['glass_door'])
    # 玻璃高光
    for (xa, xb) in ((0.0, 2.1), (2.9, 5.0)):
        g.poly([(xa, BY0 + 0.062, 0.6), (xa + 0.5, BY0 + 0.062, 0.6),
                (xa + 0.5, BY0 + 0.062, 2.55), (xa, BY0 + 0.062, 2.55)], M['glass_hl'])
    g.build()

    f = MB('window_frames', origin=(BX0, BY0, 0), t=0.52, mode='grow', dz=-0.6, dur=22, outline_w=0.014)
    z0, z1 = 0.28, GLASS_TOP
    for x in (BX0 + WT, 0.15, 1.35, ENT_X0, ENT_X1, 4.6, 5.7, BX1 - 0.06):
        f.box(x - 0.045, x + 0.045, BY0 + 0.05, BY0 + 0.14, z0, z1, M['frame'])
    f.box(BX0 + WT, BX1 - 0.06, BY0 + 0.05, BY0 + 0.14, z0, z0 + 0.10, M['frame'])
    f.box(BX0 + WT, BX1 - 0.06, BY0 + 0.05, BY0 + 0.14, z1 - 0.10, z1, M['frame'])
    f.box(BX0 + WT, BX1 - 0.06, BY0 + 0.05, BY0 + 0.14, 2.28, 2.34, M['frame'])
    for y in (BY0 + WT, 0.85, 1.7, FL2 - 0.05):
        f.box(BX0 + 0.05, BX0 + 0.14, y - 0.045, y + 0.045, z0, z1, M['frame'])
    f.box(BX0 + 0.05, BX0 + 0.14, BY0 + WT, FL2 - 0.05, z0, z0 + 0.10, M['frame'])
    f.box(BX0 + 0.05, BX0 + 0.14, BY0 + WT, FL2 - 0.05, z1 - 0.10, z1, M['frame'])
    f.box(BX0 + 0.05, BX0 + 0.14, BY0 + WT, FL2 - 0.05, 2.28, 2.34, M['frame'])
    # 自动门框
    f.box(ENT_X0, ENT_X0 + 0.07, BY0 + 0.04, BY0 + 0.13, z0, 2.78, M['frame_d'])
    f.box(ENT_X1 - 0.07, ENT_X1, BY0 + 0.04, BY0 + 0.13, z0, 2.78, M['frame_d'])
    f.box(ENT_X0, ENT_X1, BY0 + 0.04, BY0 + 0.13, 2.70, 2.82, M['frame_d'])
    f.box(ENT_X0, ENT_X1, BY0 + 0.04, BY0 + 0.13, z0, z0 + 0.05, M['frame_d'])
    f.box(2.28, 2.56, BY0 + 0.04, BY0 + 0.13, 2.62, 2.70, M['metal_d'])
    f.box(2.34, 2.50, BY0 + 0.03, BY0 + 0.04, 2.64, 2.68, M['neon_c'])
    f.build()


def build_canopy():
    c = MB('canopy', origin=(1.0, BY0, 2.7), t=0.58, mode='grow', dz=-0.45, dur=22, outline_w=0.024)
    x0, x1 = 0.25, 4.75
    c.box(x0, x1, BY0 - 1.35, BY0, 2.70, 2.80, M['frame_d'])
    c.box(x0, x1, BY0 - 1.39, BY0 - 1.31, 2.56, 2.82, M['brand'])
    c.box(x0, x0 + 0.06, BY0 - 1.37, BY0, 2.56, 2.82, M['brand'])
    c.box(x1 - 0.06, x1, BY0 - 1.37, BY0, 2.56, 2.82, M['brand'])
    c.box(x0 + 0.15, x1 - 0.15, BY0 - 1.22, BY0 - 1.12, 2.675, 2.70, M['warm_light'])
    c.box(x0 + 0.05, x1 - 0.05, BY0 - 1.40, BY0 - 1.36, 2.83, 2.86, M['neon_c'])
    # 地垫
    c.box(ENT_X0 + 0.08, ENT_X1 - 0.08, BY0 - 1.08, BY0 - 0.12, L['SW_TOP'] + 0.06, L['SW_TOP'] + 0.085, M['mat_door'])
    c.box(ENT_X0 + 0.16, ENT_X1 - 0.16, BY0 - 1.0, BY0 - 0.2, L['SW_TOP'] + 0.085, L['SW_TOP'] + 0.09, M['mat_door2'])
    c.build()


def build_signs():
    s = MB('signs', origin=(2.0, BY0, 3.0), t=0.72, mode='grow', dz=-0.5, dur=22, outline_w=0.03)
    # 主招牌灯箱
    z0, z1 = 2.92, 3.48
    s.box(BX0 + 0.04, BX1 - 0.04, BY0 - 0.12, BY0 - 0.02, z0, z1, M['sign_panel'])
    s.box(BX0 + 0.04, BX1 - 0.04, BY0 - 0.135, BY0 - 0.12, z0, z0 + 0.15, M['brand'])
    s.box(BX0 + 0.04, BX1 - 0.04, BY0 - 0.135, BY0 - 0.12, z1 - 0.05, z1, M['brand'])
    # 星形 logo
    star = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = 0.15 if i % 2 == 0 else 0.065
        star.append((-0.62 + math.cos(a) * rr, BY0 - 0.145, 3.22 + math.sin(a) * rr))
    s.poly(star, M['brand_c'])
    s.text("HOSHI MART", 0.29, (1.25, BY0 - 0.15, 3.24), M['brand'],
           rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.014)
    s.text("OPEN 24 HOURS", 0.095, (1.25, BY0 - 0.15, 3.03), M['brand_c'],
           rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.01)
    s.text("24H", 0.30, (5.55, BY0 - 0.15, 3.24), M['brand_c'],
           rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.014)

    # 转角竖招牌（袖看板）
    sx0, sx1 = BX0 + 0.12, BX0 + 0.82
    sy0, sy1 = BY0 - 0.78, BY0 - 0.66
    s.box(sx0, sx1, sy0, sy1, 2.50, 4.40, M['sign_panel'])
    s.box(sx0 + 0.02, sx1 - 0.02, sy0 - 0.005, sy0, 2.54, 2.74, M['brand'])
    s.box(sx0 + 0.02, sx1 - 0.02, sy0 - 0.005, sy0, 4.16, 4.36, M['brand'])
    for i, ch in enumerate("ほしまーと"):
        s.text(ch, 0.27, ((sx0 + sx1) / 2, sy0 - 0.012, 4.02 - i * 0.30), M['brand'],
               rot=(math.pi / 2, 0, 0), extrude=0.012)
    for zz in (2.55, 4.32):
        s.box(sx0 + 0.15, sx1 - 0.15, BY0 - 0.02, sy1, zz, zz + 0.07, M['metal_d'])
    s.build()

    # 立杆招牌
    p = MB('pylon_sign', origin=(-3.2, -4.0, 0), t=0.86, mode='grow', dz=-0.6, dur=22, outline_w=0.022)
    px, py = -3.3, -3.9
    p.box(px - 0.09, px + 0.09, py - 0.09, py + 0.09, L['SW_TOP'], 1.5, M['metal'])
    p.box(px - 0.60, px + 0.60, py - 0.13, py + 0.13, 1.5, 2.8, M['sign_panel'])
    p.box(px - 0.60, px + 0.60, py - 0.145, py - 0.13, 1.5, 1.66, M['brand'])
    p.box(px - 0.60, px + 0.60, py - 0.145, py - 0.13, 2.66, 2.8, M['brand'])
    p.text("HOSHI", 0.23, (px, py - 0.16, 2.32), M['brand'],
           rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.012)
    p.text("MART", 0.23, (px, py - 0.16, 1.94), M['brand'],
           rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.012)
    p.box(px - 0.38, px + 0.38, py - 0.15, py - 0.145, 1.74, 1.80, M['brand_c'])
    p.build()


def build_wall_extras():
    e = MB('wall_extras', origin=(BX0, 0, 0), t=0.78, mode='grow', dz=-0.5, dur=20, outline_w=0.02)
    x = BX0 - 0.05
    # 西墙海报栏
    e.box(x - 0.04, x, 2.75, 4.15, 1.0, 2.05, M['metal_d'])
    e.box(x - 0.06, x - 0.04, 2.80, 4.10, 1.05, 2.0, M['paper'])
    for i in range(3):
        e.box(x - 0.075, x - 0.06, 2.86 + i * 0.42, 3.12 + i * 0.42, 1.25, 1.85,
              [M['p_pnk'], M['p_yel'], M['p_blu']][i])
    # 小巷侧空调外机
    e.box(BX1, BX1 + 0.45, 0.5, 1.3, 0.35, 0.95, M['metal'])
    e.box(BX1 + 0.45, BX1 + 0.47, 0.56, 1.24, 0.4, 0.9, M['metal_d'])
    e.cyl((BX1 + 0.47, 0.9, 0.65), 0.22, 0.02, M['metal_d'], seg=14)
    e.box(BX1, BX1 + 0.45, 2.2, 3.0, 2.25, 2.85, M['metal'])
    e.box(BX1 + 0.45, BX1 + 0.47, 2.26, 2.94, 2.3, 2.8, M['metal_d'])
    # 落水管
    for (px, py) in ((BX0 + 0.06, 4.05), (BX1 - 0.08, 3.1)):
        e.cyl((px, py, 0), 0.05, H1, M['metal_d'], seg=8)
    # 配电箱
    e.box(BX1 + 0.02, BX1 + 0.22, 3.1, 3.55, 1.4, 2.0, M['metal_d'])
    # 后门
    e.box(BX1 - 0.02, BX1 + 0.04, 1.55, 2.45, 0.22, 2.1, M['metal'])
    e.box(BX1 + 0.04, BX1 + 0.06, 1.6, 2.4, 0.3, 2.0, M['metal_d'])
    e.box(BX1 + 0.02, BX1 + 0.07, 2.3, 2.38, 1.15, 1.2, M['metal'])
    e.build()
