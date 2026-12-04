"""便利店内部：地面、吊顶灯、货架、冷柜、收银台、杂志架、吊旗"""
import math
import random
from .mesh import MB
from .mats_def import M
from .parts_base import L

BX0, BX1, BY0, BY1 = L['BX0'], L['BX1'], L['BY0'], L['BY1']
WT = L['WALL_T']
IX0, IX1 = BX0 + WT, BX1 - WT
IY0, IY1 = BY0 + WT, BY1 - WT
FZ = L['FLOOR_Z']
CZ = 2.95

PRODS = ['p_red', 'p_org', 'p_yel', 'p_grn', 'p_blu', 'p_pur', 'p_pnk', 'p_brn', 'p_wht', 'p_tea']


def build_interior_room():
    r = MB('int_room', origin=(IX0, IY0, 0), t=0.36, mode='grow', dz=-0.7, dur=24, outline=False)
    r.box(IX0 - 0.02, IX1 + 0.02, IY0 - 0.02, IY1 + 0.02, FZ - 0.08, FZ, M['int_floor'])
    r.box(IX0 - 0.02, IX1 + 0.02, IY0 - 0.02, IY1 + 0.02, CZ, CZ + 0.1, M['int_ceil'])
    r.box(IX0 - 0.02, IX1 + 0.02, IY1 - 0.05, IY1, FZ, CZ, M['int_wall'])
    r.box(IX1 - 0.05, IX1, IY0, IY1, FZ, CZ, M['int_wall'])
    r.box(IX0, IX1, IY1 - 0.06, IY1 - 0.02, FZ, FZ + 0.1, M['shelf_d'])
    # 沿玻璃内侧的暖光灯槽
    r.box(IX0, IX1, IY0 - 0.02, IY0 + 0.06, CZ - 0.16, CZ - 0.06, M['warm_light'])
    r.box(IX0 - 0.02, IX0 + 0.06, IY0, IY1, CZ - 0.16, CZ - 0.06, M['warm_light'])
    r.build()

    lt = MB('int_lights', origin=(IX0, IY0, 0), t=0.46, mode='grow', dz=-0.3, dur=18, outline=False)
    xs = [IX0 + 0.55, IX0 + 2.55, IX0 + 4.55]
    ys = [IY0 + 0.85, IY0 + 2.1, IY0 + 3.35]
    for x in xs:
        for y in ys:
            lt.box(x, x + 1.25, y, y + 0.34, CZ - 0.045, CZ, M['ceiling_light'])
            lt.box(x - 0.035, x + 1.285, y - 0.035, y + 0.375, CZ - 0.025, CZ, M['frame'])
    for x in xs:
        lt.box(x + 0.55, x + 0.65, IY0, IY1, CZ - 0.035, CZ, M['frame_d'])
    lt.build()


def _products(mb, x0, x1, y0, y1, z, seed=0, dens=0.13):
    rnd = random.Random(seed)
    x = x0 + 0.03
    while x < x1 - 0.05:
        w = rnd.uniform(0.055, dens)
        if x + w > x1 - 0.03:
            break
        h = rnd.uniform(0.08, 0.19)
        d0 = y0 + rnd.uniform(0, 0.02)
        d1 = y1 - rnd.uniform(0, 0.02)
        mb.box(x, x + w, d0, d1, z, z + h, M[rnd.choice(PRODS)])
        x += w + 0.012


def gondola(mb, x0, x1, y0, y1, z0, h=1.35, tiers=4, seed=1, along='x'):
    yc = (y0 + y1) / 2
    xc = (x0 + x1) / 2
    mb.box(x0, x1, y0, y1, z0, z0 + 0.12, M['shelf_d'])
    if along == 'x':
        mb.box(x0 + 0.01, x1 - 0.01, yc - 0.025, yc + 0.025, z0 + 0.12, z0 + h, M['shelf'])
    else:
        mb.box(xc - 0.025, xc + 0.025, y0 + 0.01, y1 - 0.01, z0 + 0.12, z0 + h, M['shelf'])
    for t in range(tiers):
        zz = z0 + 0.12 + (h - 0.12) * t / tiers
        if along == 'x':
            mb.box(x0, x1, y0 + 0.01, yc - 0.02, zz, zz + 0.03, M['shelf'])
            mb.box(x0, x1, yc + 0.02, y1 - 0.01, zz, zz + 0.03, M['shelf'])
            _products(mb, x0, x1, y0 + 0.04, yc - 0.03, zz + 0.03, seed * 7 + t, 0.11)
            _products(mb, x0, x1, yc + 0.03, y1 - 0.04, zz + 0.03, seed * 13 + t, 0.11)
        else:
            mb.box(x0 + 0.01, xc - 0.02, y0, y1, zz, zz + 0.03, M['shelf'])
            mb.box(xc + 0.02, x1 - 0.01, y0, y1, zz, zz + 0.03, M['shelf'])
            _products(mb, x0 + 0.04, xc - 0.03, y0, y1, zz + 0.03, seed * 7 + t, 0.11)
            _products(mb, xc + 0.03, x1 - 0.04, y0, y1, zz + 0.03, seed * 13 + t, 0.11)
    if along == 'x':
        mb.box(x0, x1, y0 - 0.02, y0 + 0.01, z0 + h - 0.07, z0 + h - 0.02, M['p_yel'])
        mb.box(x0, x1, y1 - 0.01, y1 + 0.02, z0 + h - 0.07, z0 + h - 0.02, M['p_yel'])


def build_shelves():
    s = MB('int_shelves', origin=(1.0, 2.0, FZ), t=0.56, mode='grow', dz=-0.5, dur=22, outline_w=0.014)
    gondola(s, 0.10, 5.35, 1.35, 2.35, FZ, h=1.35, tiers=4, seed=3)
    gondola(s, 0.25, 1.15, 2.75, 4.25, FZ, h=1.30, tiers=4, seed=11, along='y')
    gondola(s, 2.45, 3.35, 2.75, 4.25, FZ, h=1.30, tiers=4, seed=17, along='y')
    # 端头堆头
    s.box(5.45, 6.25, 1.4, 2.15, FZ, FZ + 0.55, M['p_org'])
    s.box(5.49, 6.21, 1.44, 2.11, FZ + 0.55, FZ + 0.62, M['p_yel'])
    for i in range(4):
        s.box(5.52 + i * 0.17, 5.66 + i * 0.17, 1.46, 2.09, FZ + 0.62, FZ + 0.88, M[PRODS[(i * 3) % 10]])
    s.build()

    c = MB('int_counter', origin=(4.6, 0.4, FZ), t=0.62, mode='grow', dz=-0.5, dur=22, outline_w=0.014)
    cx0, cx1, cy0, cy1 = 4.75, 6.28, -0.40, 0.95
    c.box(cx0, cx1, cy0, cy1, FZ, FZ + 0.92, M['counter'])
    c.box(cx0 - 0.05, cx1 + 0.02, cy0 - 0.05, cy1 + 0.02, FZ + 0.92, FZ + 0.99, M['counter_top'])
    c.box(cx0 - 0.06, cx0 - 0.03, cy0, cy1, FZ + 0.86, FZ + 0.90, M['warm_light'])
    # 收银机
    c.box(5.45, 5.8, 0.15, 0.52, FZ + 0.99, FZ + 1.06, M['metal_d'])
    c.box(5.48, 5.77, 0.2, 0.3, FZ + 1.06, FZ + 1.30, M['screen'])
    c.box(5.4, 5.85, 0.55, 0.72, FZ + 0.99, FZ + 1.22, M['metal_d'])
    # 热食柜
    c.box(4.8, 5.3, -0.34, 0.55, FZ + 0.99, FZ + 1.05, M['metal_d'])
    c.box(4.82, 5.28, -0.32, 0.53, FZ + 1.05, FZ + 1.44, M['glass'])
    c.box(4.84, 5.26, -0.30, 0.51, FZ + 1.05, FZ + 1.08, M['warm_light'])
    for i in range(3):
        c.box(4.87 + i * 0.13, 4.98 + i * 0.13, -0.24, 0.45, FZ + 1.09, FZ + 1.20, M['p_org'])
    # 关东煮
    c.cyl((5.95, -0.12, FZ + 0.99), 0.17, 0.12, M['metal'], seg=14)
    c.cyl((5.95, -0.12, FZ + 1.11), 0.15, 0.03, M['warm_light'], seg=14)
    # 后柜 / 烟架
    c.box(6.02, 6.3, 1.1, 3.9, FZ, FZ + 0.85, M['counter'])
    c.box(6.02, 6.3, 1.1, 3.9, FZ + 0.85, FZ + 0.90, M['counter_top'])
    c.box(6.2, 6.32, 1.2, 3.8, FZ + 1.35, FZ + 2.35, M['metal_d'])
    for i in range(6):
        for j in range(3):
            c.box(6.2, 6.27, 1.25 + j * 0.78, 1.95 + j * 0.78, FZ + 1.45 + i * 0.145,
                  FZ + 1.56 + i * 0.145, M[PRODS[(i + j * 3) % 10]])
    c.box(5.95, 6.3, 2.75, 3.2, FZ + 0.90, FZ + 1.55, M['metal_d'])
    c.box(5.97, 6.28, 2.77, 2.81, FZ + 1.2, FZ + 1.5, M['screen'])
    c.build()


def build_fridge():
    f = MB('int_fridge', origin=(0.15, IY1, FZ), t=0.60, mode='grow', dz=-0.45, dur=22, outline_w=0.014)
    x0, x1 = 0.10, 5.35
    y0, y1 = IY1 - 0.66, IY1 - 0.02
    h = 2.15
    f.box(x0, x1, y0, y1, FZ, FZ + h, M['fridge_body'])
    f.box(x0 + 0.03, x1 - 0.03, y0 + 0.05, y1 - 0.05, FZ + 0.08, FZ + h - 0.12, M['fridge_glow'])
    for t in range(5):
        zz = FZ + 0.25 + t * 0.38
        f.box(x0 + 0.04, x1 - 0.04, y0 + 0.06, y1 - 0.08, zz, zz + 0.03, M['shelf'])
        x = x0 + 0.08
        while x < x1 - 0.12:
            f.box(x, x + 0.075, y0 + 0.08, y1 - 0.12, zz + 0.03, zz + 0.25, M[PRODS[int(x * 7) % 10]])
            x += 0.095
    n = 5
    for i in range(n):
        gx0 = x0 + (x1 - x0) * i / n
        gx1 = x0 + (x1 - x0) * (i + 1) / n
        f.box(gx0 + 0.015, gx1 - 0.015, y0 - 0.02, y0, FZ + 0.1, FZ + h - 0.1, M['glass'])
        f.box(gx0, gx0 + 0.03, y0 - 0.045, y0 + 0.02, FZ + 0.08, FZ + h - 0.06, M['frame_d'])
        f.box(gx0, gx1, y0 - 0.045, y0 + 0.02, FZ + h - 0.1, FZ + h - 0.04, M['frame_d'])
        f.box(gx0, gx1, y0 - 0.045, y0 + 0.02, FZ + 0.02, FZ + 0.1, M['frame_d'])
    f.box(x1 - 0.03, x1, y0 - 0.045, y0 + 0.02, FZ + 0.08, FZ + h - 0.06, M['frame_d'])
    f.build()


def build_int_details():
    d = MB('int_details', origin=(1.0, 1.0, FZ), t=0.68, mode='grow', dz=-0.45, dur=20, outline_w=0.012)
    # 杂志架（靠西窗）
    d.box(-1.1, -0.42, 0.35, 2.15, FZ, FZ + 0.85, M['shelf'])
    d.box(-1.12, -0.42, 0.35, 2.15, FZ + 0.85, FZ + 0.88, M['shelf_d'])
    for i in range(10):
        y = 0.42 + i * 0.17
        d.box(-1.06, -0.48, y, y + 0.145, FZ + 0.4, FZ + 0.80, M[PRODS[i % 10]])
        d.box(-1.08, -1.04, y + 0.01, y + 0.14, FZ + 0.42, FZ + 0.78, M[PRODS[(i + 4) % 10]])
    # ATM
    d.box(4.0, 4.45, 0.05, 0.5, FZ, FZ + 1.55, M['metal'])
    d.box(4.04, 4.41, 0.02, 0.05, FZ + 0.9, FZ + 1.35, M['screen'])
    d.box(4.04, 4.41, 0.0, 0.02, FZ + 0.62, FZ + 0.78, M['metal_d'])
    # 吊旗
    for i, (txt, col) in enumerate((("おでん", 'p_org'), ("ホット", 'p_red'), ("ATM", 'p_blu'))):
        x = 0.75 + i * 1.6
        d.box(x, x + 0.85, 2.35, 2.38, 2.42, 2.86, M[col])
        d.text(txt, 0.16, (x + 0.425, 2.33, 2.62), M['paper'], rot=(math.pi / 2, 0, 0), extrude=0.004)
    # 窗贴
    d.box(0.35, 1.0, -1.02, -1.0, 1.5, 1.85, M['brand'])
    d.box(-0.75, -0.2, -1.02, -1.0, 2.25, 2.55, M['brand_w'])
    # 天花板指示牌
    d.box(1.5, 3.9, 2.55, 2.58, 2.52, 2.78, M['brand'])
    d.text("レジ", 0.17, (2.7, 2.54, 2.65), M['brand_w'], rot=(math.pi / 2, 0, 0), extrude=0.004)
    # 角落绿植
    d.cyl((5.9, 4.7, FZ), 0.19, 0.32, M['pot'], seg=12)
    d.sphere((5.9, 4.7, FZ + 0.64), 0.31, M['plant'], seg=10, ring=6)
    d.build()
