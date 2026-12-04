"""底座、路面、人行道、标线、排水、积水"""
import math
import random
from .mesh import MB
from .mats_def import M

# ---- 布局常量（供其他模块共享）----
L = {
    'B': 8.5,           # 底座半边长
    'ASPH_TOP': 0.02,
    'SW_TOP': 0.18,
    'S_EDGE': -4.6,     # 南侧路缘
    'W_EDGE': -4.6,     # 西侧路缘
    'BX0': -1.4, 'BX1': 6.6, 'BY0': -1.4, 'BY1': 5.4,
    'WALL_T': 0.24,
    'H1': 3.55,         # 一层檐口
    'FL2_Y': 2.60,      # 二层起始
    'H2': 6.30,         # 二层顶
    'FLOOR_Z': 0.22,
    'PLINTH_TOP': 0.0,
}


def build_base():
    b = L['B']
    p = MB('plinth', origin=(0, 0, -1.15), t=0.0, mode='grow', outline_w=0.03, dz=0.0, dur=16)
    p.box(-b, b, -b, b, -1.15, -0.09, M['plinth'])
    # 顶沿（收边）
    p.box(-b - 0.06, b + 0.06, -b - 0.06, b + 0.06, -0.09, 0.0, M['plinth_rim'])
    p.box(-b - 0.09, b + 0.09, -b - 0.09, b + 0.09, -1.24, -1.15, M['plinth_rim'])
    # 侧面凹槽装饰
    p.box(-b - 0.012, b + 0.012, -b - 0.012, b + 0.012, -0.55, -0.52, M['plinth_rim'])
    p.build()


def build_ground():
    b = L['B'] - 0.05
    g = MB('ground', origin=(0, 0, 0), t=0.05, mode='grow', dz=0.0, dur=16, outline=False)
    g.box(-b, b, -b, b, -0.06, L['ASPH_TOP'], M['asphalt'])
    g.build()

    sw = MB('sidewalk', origin=(0, -1.0, 0), t=0.11, mode='grow', dz=0.0, dur=18, outline_w=0.02)
    s, w = L['S_EDGE'], L['W_EDGE']
    sw.box(w, b, s, L['BY0'], 0.0, L['SW_TOP'], M['concrete'])
    sw.box(w, L['BX0'], L['BY0'], b, 0.0, L['SW_TOP'], M['concrete'])
    # 路缘石
    sw.box(w, b, s, s + 0.18, 0.0, L['SW_TOP'] + 0.012, M['curb'])
    sw.box(w, w + 0.18, s, b, 0.0, L['SW_TOP'] + 0.012, M['curb'])
    # 人行道砖缝
    x = w + 1.0
    while x < b - 0.2:
        sw.box(x, x + 0.025, s + 0.18, L['BY0'] - 0.05, L['SW_TOP'], L['SW_TOP'] + 0.005, M['curb'])
        x += 1.05
    y = L['BY0'] + 0.7
    while y < b - 0.2:
        sw.box(w + 0.18, L['BX0'] - 0.05, y, y + 0.025, L['SW_TOP'], L['SW_TOP'] + 0.005, M['curb'])
        y += 1.05
    # 店门口的台阶
    sw.box(L['BX0'] + 0.2, L['BX1'] - 0.2, L['BY0'] - 0.55, L['BY0'], L['SW_TOP'], L['SW_TOP'] + 0.06, M['concrete'])
    sw.build()


def build_markings():
    s, w = L['S_EDGE'], L['W_EDGE']
    b = L['B'] - 0.05
    z0, z1 = L['ASPH_TOP'], L['ASPH_TOP'] + 0.014
    mk = MB('markings', origin=(0, 0, 0), t=0.16, mode='grow', dz=0.0, dur=18, outline=False)

    # 南向斑马线
    x0, x1 = w + 0.25, w + 3.05
    y = s - 0.75
    while y > -8.1:
        mk.box(x0, x1, y - 0.44, y, z0, z1, M['paint'])
        y -= 0.92
    # 西向斑马线
    yy0, yy1 = s + 0.25, s + 3.05
    x = w - 0.75
    while x > -8.1:
        mk.box(x - 0.44, x, yy0, yy1, z0, z1, M['paint'])
        x -= 0.92

    # 停止线
    mk.box(w + 3.5, w + 3.66, -8.0, -6.2, z0, z1, M['paint'])
    mk.box(-8.0, -6.2, s + 3.5, s + 3.66, z0, z1, M['paint'])

    # 中心虚线
    x = w + 4.2
    while x < b - 0.3:
        mk.box(x, x + 1.5, -6.62, -6.48, z0, z1, M['paint_y'])
        x += 2.4
    y = s + 4.2
    while y < b - 0.3:
        mk.box(-6.62, -6.48, y, y + 1.5, z0, z1, M['paint_y'])
        y += 2.4

    # 路侧停车位（西侧）
    py0, py1 = -0.4, 5.6
    mk.box(-8.3, -8.2, py0, py1, z0, z1, M['paint'])
    for yy in (py0, py0 + 2.5, py1):
        mk.box(-8.3, -6.1, yy - 0.06, yy + 0.06, z0, z1, M['paint'])
    # 自行车停放区
    mk.box(2.4, 5.4, -3.75, -3.66, L['SW_TOP'], L['SW_TOP'] + 0.012, M['paint'])
    mk.build()

    # 路面文字（止まれ）
    t = MB('road_text', origin=(0, 0, 0), t=0.18, mode='grow', dz=0.0, dur=14, outline=False)
    t.text("止まれ", 1.0, (0.6, -7.3, z1 + 0.002), M['paint'],
           rot=(0, 0, math.radians(90)), extrude=0.004)
    t.build()


def build_drains():
    s, w = L['S_EDGE'], L['W_EDGE']
    d = MB('drains', origin=(0, 0, 0), t=0.19, mode='grow', dz=0.0, dur=16, outline=False)
    z = L['ASPH_TOP']
    d.box(w + 0.02, L['B'] - 0.1, s - 0.24, s - 0.05, z, z + 0.012, M['gutter'])
    d.box(w - 0.24, w - 0.05, s - 0.22, L['B'] - 0.1, z, z + 0.012, M['gutter'])
    for xx in (-0.6, 2.4, 5.2):
        d.box(xx, xx + 0.58, s - 0.24, s - 0.05, z + 0.012, z + 0.03, M['grate'])
        for i in range(5):
            d.box(xx + 0.05 + i * 0.11, xx + 0.09 + i * 0.11, s - 0.22, s - 0.07, z + 0.03, z + 0.036, M['gutter'])
    for yy in (0.2, 3.0, 5.8):
        d.box(w - 0.24, w - 0.05, yy, yy + 0.58, z + 0.012, z + 0.03, M['grate'])
        for i in range(5):
            d.box(w - 0.22, w - 0.07, yy + 0.05 + i * 0.11, yy + 0.09 + i * 0.11, z + 0.03, z + 0.036, M['gutter'])
    d.cyl((1.1, -7.0, z), 0.36, 0.026, M['manhole'], seg=20)
    d.cyl((1.1, -7.0, z + 0.026), 0.30, 0.012, M['grate'], seg=20)
    d.cyl((-7.0, 2.0, z), 0.34, 0.026, M['manhole'], seg=20)
    d.cyl((-7.0, 2.0, z + 0.026), 0.28, 0.012, M['grate'], seg=20)
    d.build()


def _blob(cx, cy, r, n=9, jitter=0.32, seed=1):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + rnd.uniform(-jitter, jitter))
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.72))
    return pts


def build_puddles():
    z = L['ASPH_TOP'] + 0.004
    p = MB('puddles', origin=(0, -6, 0), t=0.92, mode='grow', dz=-0.35, dur=18, outline=False)
    for i, (cx, cy, r) in enumerate([(-2.6, -6.3, 1.15), (2.2, -5.7, 0.8),
                                    (-6.4, -2.2, 0.95), (4.2, -7.4, 0.65),
                                    (-0.2, -8.2, 0.5), (7.4, 1.6, 0.55)]):
        p.prism(_blob(cx, cy, r, 10, 0.3, i), z, z + 0.008, M['puddle'])
    p.build()
