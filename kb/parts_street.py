"""街道道具：自动贩卖机、自行车、垃圾桶、伞架、路灯、电线杆、护栏、路牌、车、小巷"""
import math
import random
from .mesh import MB
from .mats_def import M
from .parts_base import L

SW = L['SW_TOP']
BX0, BX1, BY0, BY1 = L['BX0'], L['BX1'], L['BY0'], L['BY1']
PRODS = ['p_red', 'p_org', 'p_yel', 'p_grn', 'p_blu', 'p_pur', 'p_pnk', 'p_brn', 'p_wht', 'p_tea']


def vending(mb, x0, w, y_front, body, seed=0):
    """自动贩卖机：正面朝 -Y"""
    d = 0.72
    y0, y1 = y_front, y_front + d
    h = 1.82
    rnd = random.Random(seed)
    mb.box(x0, x0 + w, y0, y1, SW, SW + h, body)
    mb.box(x0 - 0.015, x0 + w + 0.015, y0 + 0.02, y1 - 0.02, SW + h, SW + h + 0.05, M['metal_d'])
    # 顶部品牌条
    mb.box(x0 + 0.02, x0 + w - 0.02, y0 - 0.01, y0 + 0.02, SW + h - 0.28, SW + h - 0.03, M['sign_wht'])
    mb.text("Drink", 0.11, (x0 + w / 2, y0 - 0.022, SW + h - 0.155), M['vend_body_r'],
            rot=(math.pi / 2, 0, 0), font="C:/Windows/Fonts/arialbd.ttf", extrude=0.004)
    # 展示窗
    mb.box(x0 + 0.05, x0 + w - 0.05, y0 - 0.03, y0 + 0.01, SW + 0.86, SW + h - 0.34, M['vend_face'])
    for r in range(3):
        zz = SW + 0.92 + r * 0.19
        for c in range(4):
            xx = x0 + 0.09 + c * (w - 0.16) / 4
            mb.box(xx, xx + (w - 0.2) / 4, y0 - 0.06, y0 - 0.02, zz, zz + 0.155, M[PRODS[rnd.randrange(10)]])
    # 按钮区
    mb.box(x0 + 0.05, x0 + w - 0.05, y0 - 0.025, y0 + 0.01, SW + 0.6, SW + 0.84, M['metal_d'])
    for c in range(4):
        xx = x0 + 0.1 + c * (w - 0.2) / 4
        mb.box(xx, xx + 0.07, y0 - 0.035, y0 - 0.02, SW + 0.66, SW + 0.73, M['neon_c'])
    # 取物口
    mb.box(x0 + 0.08, x0 + w - 0.08, y0 - 0.03, y0 + 0.02, SW + 0.18, SW + 0.42, M['metal_d'])
    mb.box(x0 + 0.12, x0 + w - 0.12, y0 - 0.04, y0 - 0.03, SW + 0.22, SW + 0.38, M['p_blk'])
    # 侧面装饰
    mb.box(x0 - 0.005, x0 + 0.005, y0 + 0.05, y1 - 0.05, SW + 0.05, SW + 0.55, M['sign_wht'])
    mb.box(x0 + w - 0.005, x0 + w + 0.005, y0 + 0.05, y1 - 0.05, SW + 0.05, SW + 0.55, M['sign_wht'])


def build_vending():
    v = MB('vending', origin=(-0.6, -1.8, 0), t=0.70, mode='grow', dz=-0.5, dur=22, outline_w=0.018)
    vending(v, -1.36, 0.72, -2.12, M['vend_body_r'], 3)
    vending(v, -0.62, 0.72, -2.12, M['vend_body_b'], 7)
    # 两台之间的缝隙阴影
    v.box(-0.65, -0.60, -2.12, -1.4, SW, SW + 1.82, M['metal_d'])
    v.build()


def wheel(mb, c, R, r, mat, axis='X', seg=14):
    mb.torus(c, R, r, mat, seg=seg, seg2=6, axis=axis)


def build_bikes():
    b = MB('bikes', origin=(-2.1, 1.4, 0), t=0.80, mode='grow', dz=-0.45, dur=20, outline_w=0.012)
    for i, (cx, cy, col, rz) in enumerate(((-1.95, 0.75, M['bike'], 0), (-1.95, 2.0, M['bike_red'], 0))):
        # 车架（面向 +Y）
        wheel(b, (cx, cy - 0.52, SW + 0.33), 0.32, 0.028, M['bike'], 'X')
        wheel(b, (cx, cy + 0.52, SW + 0.33), 0.32, 0.028, M['bike'], 'X')
        b.tube([(cx, cy - 0.52, SW + 0.33), (cx, cy - 0.06, SW + 0.62), (cx, cy + 0.1, SW + 0.62),
                (cx, cy + 0.52, SW + 0.33)], 0.022, col, seg=5)
        b.tube([(cx, cy - 0.06, SW + 0.62), (cx, cy - 0.12, SW + 0.33)], 0.02, col, seg=5)
        b.tube([(cx, cy + 0.1, SW + 0.62), (cx, cy + 0.22, SW + 0.34), (cx, cy + 0.52, SW + 0.33)], 0.02, col, seg=5)
        # 车把 / 座垫
        b.cylx(cx - 0.17, cx + 0.17, cy - 0.1, SW + 0.95, 0.018, M['metal_d'], seg=6)
        b.box(cx - 0.055, cx + 0.055, cy + 0.1, cy + 0.3, SW + 0.66, SW + 0.72, M['p_blk'])
        b.cyl((cx, cy - 0.1, SW + 0.62), 0.02, 0.33, M['metal_d'], seg=6)
        # 前车筐
        b.box(cx - 0.15, cx + 0.15, cy - 0.72, cy - 0.42, SW + 0.55, SW + 0.78, M['basket'])
        b.box(cx - 0.13, cx + 0.13, cy - 0.7, cy - 0.44, SW + 0.57, SW + 0.76, M['metal_d'])
        # 后货架
        b.box(cx - 0.11, cx + 0.11, cy + 0.28, cy + 0.6, SW + 0.62, SW + 0.65, M['metal'])
    b.build()


def build_bins():
    d = MB('bins', origin=(0.6, -1.7, 0), t=0.74, mode='grow', dz=-0.4, dur=18, outline_w=0.012)
    for i, (col, lab) in enumerate(((M['p_blu'], "かん"), (M['p_grn'], "ペット"), (M['p_org'], "もえる"))):
        x = 0.62 + i * 0.26
        d.box(x, x + 0.24, -1.95, -1.55, SW, SW + 0.72, col)
        d.box(x + 0.01, x + 0.23, -1.97, -1.93, SW + 0.5, SW + 0.68, M['paper'])
        d.text(lab, 0.055, (x + 0.12, -1.985, SW + 0.59), M['p_blk'], rot=(math.pi / 2, 0, 0), extrude=0.003)
        d.box(x - 0.01, x + 0.25, -1.96, -1.54, SW + 0.72, SW + 0.75, M['metal_d'])
        d.box(x + 0.06, x + 0.18, -1.96, -1.9, SW + 0.58, SW + 0.72, M['p_blk'])
    # 伞架
    d.box(3.62, 4.02, -1.92, -1.52, SW, SW + 0.5, M['metal'])
    for i in range(3):
        d.cyl((3.68 + i * 0.11, -1.72, SW + 0.1), 0.035, 0.62, M['umbrella_a' if i % 2 == 0 else 'umbrella_b'], seg=6)
        d.cyl((3.68 + i * 0.11, -1.72, SW + 0.72), 0.055, 0.16, M['umbrella_a' if i % 2 == 0 else 'umbrella_b'], seg=6)
    d.build()


def build_lamp():
    lp = MB('street_lamp', origin=(-4.2, -4.2, 0), t=0.76, mode='grow', dz=-0.5, dur=20, outline_w=0.016)
    x, y = -4.2, -4.2
    lp.cyl((x, y, SW), 0.075, 4.6, M['pole'], seg=10)
    lp.cyl((x, y, SW), 0.14, 0.16, M['metal_d'], seg=10)
    # 弯臂
    pts = []
    for i in range(7):
        a = i / 6.0
        pts.append((x - a * 1.55, y - a * 1.55, SW + 4.6 + math.sin(a * math.pi * 0.5) * 0.55))
    lp.tube(pts, 0.055, M['pole'], seg=7)
    # 灯头
    lx, ly = x - 1.55, y - 1.55
    lp.box(lx - 0.26, lx + 0.26, ly - 0.16, ly + 0.16, SW + 5.02, SW + 5.16, M['metal_d'])
    lp.box(lx - 0.22, lx + 0.22, ly - 0.12, ly + 0.12, SW + 4.98, SW + 5.02, M['lamp_glow'])
    # 灯杆上的防犯灯箱
    lp.box(x + 0.07, x + 0.14, y - 0.02, y + 0.02, SW + 3.0, SW + 3.6, M['metal_d'])
    lp.box(x + 0.14, x + 0.2, y - 0.14, y + 0.14, SW + 3.1, SW + 3.5, M['neon_c'])
    lp.build()


def build_pole():
    p = MB('utility_pole', origin=(-4.25, 1.2, 0), t=0.66, mode='grow', dz=-0.6, dur=24, outline_w=0.016)
    x, y = -4.25, 1.2
    p.cyl((x, y, SW), 0.13, 7.4, M['pole'], seg=12, r_top=0.1)
    # 横担
    for zz in (6.2, 6.75):
        p.box(x - 0.9, x + 0.9, y - 0.05, y + 0.05, SW + zz, SW + zz + 0.08, M['metal_d'])
        for i in range(4):
            xx = x - 0.78 + i * 0.52
            p.cyl((xx, y, SW + zz + 0.08), 0.03, 0.14, M['metal'], seg=6)
    # 变压器
    p.cyl((x + 0.02, y - 0.3, SW + 5.0), 0.26, 0.7, M['metal'], seg=12)
    p.cyl((x + 0.02, y - 0.3, SW + 5.7), 0.28, 0.08, M['metal_d'], seg=12)
    p.box(x - 0.28, x + 0.28, y - 0.32, y - 0.05, SW + 4.9, SW + 5.0, M['metal_d'])
    # 爬钉
    for i in range(8):
        p.box(x - 0.16, x - 0.1, y - 0.02, y + 0.02, SW + 1.2 + i * 0.6, SW + 1.24 + i * 0.6, M['metal_d'])
    # 杆号牌
    p.box(x - 0.2, x + 0.2, y - 0.15, y - 0.13, SW + 2.4, SW + 2.7, M['sign_wht'])
    p.build()


def build_wires():
    w = MB('wires', origin=(0, 0, 0), t=0.95, mode='grow', dz=-0.4, dur=20, outline=False)
    x, y = -4.25, 1.2
    z1, z2 = SW + 6.24, SW + 6.79

    def sag(p0, p1, s=0.45, n=10):
        pts = []
        for i in range(n + 1):
            t = i / n
            px = p0[0] + (p1[0] - p0[0]) * t
            py = p0[1] + (p1[1] - p0[1]) * t
            pz = p0[2] + (p1[2] - p0[2]) * t - math.sin(t * math.pi) * s
            pts.append((px, py, pz))
        return pts

    # 沿街纵向电线（往北出画 / 往南）
    for i in range(3):
        w.tube(sag((x - 0.5 + i * 0.5, y, z1), (x - 0.5 + i * 0.5, 8.4, z1 - 0.1), 0.5), 0.018, M['wire'], seg=4)
        w.tube(sag((x - 0.5 + i * 0.5, y, z2), (x - 0.5 + i * 0.5, -4.5, z2 - 0.2), 0.55), 0.018, M['wire'], seg=4)
    # 引入线（沿人行道接入二层墙角，不横切招牌）
    w.tube(sag((x, y, z1), (BX0 + 0.08, 2.9, 6.15), 0.35), 0.014, M['wire'], seg=4)
    # 街灯线（沿人行道外侧走）
    w.tube(sag((-4.35, -4.3, SW + 4.9), (-4.35, -0.2, SW + 6.1), 0.5), 0.014, M['wire'], seg=4)
    w.build()


def build_signs_street():
    s = MB('street_signs', origin=(-4.3, -3.4, 0), t=0.84, mode='grow', dz=-0.45, dur=20, outline_w=0.014)
    # 止まれ（倒三角）
    x, y = -4.3, -3.35
    s.cyl((x, y, SW), 0.05, 2.55, M['pole'], seg=8)
    tri = [(x, y - 0.06, SW + 2.55), (x - 0.36, y - 0.06, SW + 2.0), (x + 0.36, y - 0.06, SW + 2.0)]
    s.poly(tri, M['sign_red'])
    tri2 = [(x, y - 0.07, SW + 2.44), (x - 0.27, y - 0.07, SW + 2.06), (x + 0.27, y - 0.07, SW + 2.06)]
    s.poly(tri2, M['sign_wht'])
    s.text("止まれ", 0.11, (x, y - 0.075, SW + 2.2), M['sign_red'], rot=(math.pi / 2, 0, 0), extrude=0.003)
    # 一方通行（蓝底白箭头）
    s.box(x - 0.02, x + 0.34, y - 0.05, y + 0.02, SW + 2.6, SW + 2.95, M['sign_blue'])
    s.box(x + 0.02, x + 0.3, y - 0.06, y - 0.05, SW + 2.66, SW + 2.72, M['sign_wht'])
    s.box(x + 0.22, x + 0.3, y - 0.06, y - 0.05, SW + 2.62, SW + 2.76, M['sign_wht'])
    # 停车牌
    px, py = -4.35, 0.15
    s.cyl((px, py, SW), 0.04, 2.2, M['pole'], seg=8)
    s.box(px - 0.26, px + 0.26, py - 0.04, py + 0.02, SW + 1.75, SW + 2.2, M['sign_blue'])
    s.text("P", 0.3, (px, py - 0.05, SW + 1.98), M['sign_wht'], rot=(math.pi / 2, 0, 0), extrude=0.004)
    s.build()

    # 弯道镜
    m = MB('curve_mirror', origin=(-4.25, 5.0, 0), t=0.88, mode='grow', dz=-0.45, dur=18, outline_w=0.014)
    mx, my = -4.25, 5.0
    m.cyl((mx, my, SW), 0.05, 2.9, M['neon_o'], seg=8)
    m.box(mx - 0.02, mx + 0.42, my - 0.04, my + 0.04, SW + 2.75, SW + 3.15, M['neon_o'])
    m.cyl((mx + 0.42, my, SW + 3.15), 0.42, 0.06, M['metal_d'], seg=18)
    m.cyl((mx + 0.40, my, SW + 3.16), 0.38, 0.03, M['mirror'], seg=18)
    m.build()


def build_guardrail():
    g = MB('guardrail', origin=(5.0, -4.5, 0), t=0.82, mode='grow', dz=-0.4, dur=20, outline_w=0.012)
    # 南侧人行道护栏
    x0, x1 = 4.9, 8.2
    y = -4.48
    n = 5
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        g.cyl((x, y, SW), 0.045, 0.85, M['guard'], seg=8)
    g.box(x0 - 0.04, x1 + 0.04, y - 0.03, y + 0.03, SW + 0.78, SW + 0.86, M['guard'])
    g.box(x0 - 0.04, x1 + 0.04, y - 0.03, y + 0.03, SW + 0.45, SW + 0.51, M['guard'])
    # 西侧护栏
    x = -4.48
    y0, y1 = 2.6, 6.4
    for i in range(4):
        yy = y0 + (y1 - y0) * i / 3
        g.cyl((x, yy, SW), 0.045, 0.85, M['guard'], seg=8)
    g.box(x - 0.03, x + 0.03, y0 - 0.04, y1 + 0.04, SW + 0.78, SW + 0.86, M['guard'])
    g.box(x - 0.03, x + 0.03, y0 - 0.04, y1 + 0.04, SW + 0.45, SW + 0.51, M['guard'])
    g.build()


def build_van():
    v = MB('van', origin=(-7.2, 6.4, 0), t=0.90, mode='grow', dz=-0.5, dur=22, outline_w=0.018)
    x0, x1 = -7.95, -6.35
    y0, y1 = 4.7, 8.15
    z0 = L['ASPH_TOP']
    # 车身
    v.box(x0, x1, y0, y1, z0 + 0.28, z0 + 1.75, M['van'])
    v.box(x0 + 0.04, x1 - 0.04, y0 + 0.1, y1 - 0.15, z0 + 1.75, z0 + 1.82, M['van'])
    # 驾驶舱前挡
    v.box(x0 + 0.06, x1 - 0.06, y1 - 0.08, y1 - 0.02, z0 + 1.05, z0 + 1.68, M['van_glass'])
    # 侧窗（贴在外表面外侧，避免被车身盖住）
    v.box(x1, x1 + 0.012, y1 - 1.45, y1 - 0.25, z0 + 1.08, z0 + 1.64, M['van_glass'])
    v.box(x0 - 0.012, x0, y1 - 1.45, y1 - 0.25, z0 + 1.08, z0 + 1.64, M['van_glass'])
    v.box(x0 - 0.014, x0, y1 - 0.85, y1 - 0.35, z0 + 1.08, z0 + 1.64, M['metal_d'])
    # 车门线
    v.box(x1 - 0.02, x1 + 0.01, y0 + 1.2, y0 + 1.23, z0 + 0.3, z0 + 1.7, M['metal_d'])
    # 保险杠 / 灯
    v.box(x0 - 0.02, x1 + 0.02, y1 - 0.12, y1 + 0.02, z0 + 0.2, z0 + 0.42, M['metal_d'])
    v.box(x0 - 0.02, x1 + 0.02, y0 - 0.02, y0 + 0.12, z0 + 0.2, z0 + 0.42, M['metal_d'])
    for xx in (x0 + 0.1, x1 - 0.3):
        v.box(xx, xx + 0.2, y1 - 0.05, y1 + 0.01, z0 + 0.55, z0 + 0.75, M['p_yel'])
    # 车轮
    for (wx, wy) in ((x0 + 0.28, y1 - 0.75), (x1 - 0.28, y1 - 0.75), (x0 + 0.28, y0 + 0.75), (x1 - 0.28, y0 + 0.75)):
        v.cylx(wx - 0.11, wx + 0.11, wy, z0 + 0.33, 0.33, M['p_blk'], seg=12)
        v.cylx(wx - 0.12, wx - 0.1, wy, z0 + 0.33, 0.17, M['metal'], seg=12)
    v.build()


def build_alley():
    a = MB('alley', origin=(7.4, 2.0, 0), t=0.86, mode='grow', dz=-0.45, dur=20, outline_w=0.016)
    # 东侧木栅栏
    x = 8.35
    for i in range(9):
        y = -1.2 + i * 0.78
        a.box(x, x + 0.06, y, y + 0.7, L['ASPH_TOP'], L['ASPH_TOP'] + 1.5, M['wood'])
    a.box(x - 0.02, x + 0.08, -1.2, 5.6, L['ASPH_TOP'] + 0.55, L['ASPH_TOP'] + 0.65, M['wood'])
    a.box(x - 0.02, x + 0.08, -1.2, 5.6, L['ASPH_TOP'] + 1.1, L['ASPH_TOP'] + 1.2, M['wood'])
    # 垃圾箱 / 塑料筐
    a.box(6.9, 7.6, 3.6, 4.3, L['ASPH_TOP'], L['ASPH_TOP'] + 0.95, M['p_grn'])
    a.box(6.88, 7.62, 3.58, 4.32, L['ASPH_TOP'] + 0.95, L['ASPH_TOP'] + 1.02, M['metal_d'])
    for i in range(3):
        a.box(6.95, 7.45, 1.0, 1.5, L['ASPH_TOP'] + i * 0.28, L['ASPH_TOP'] + 0.26 + i * 0.28, M['p_blu'])
    # 杂草
    rnd = random.Random(9)
    for i in range(10):
        gx = 8.1 + rnd.uniform(-0.15, 0.1)
        gy = -1.0 + rnd.uniform(0, 6.4)
        a.sphere((gx, gy, L['ASPH_TOP'] + 0.12), rnd.uniform(0.08, 0.16), M['plant'], seg=6, ring=4)
    # 后门雨棚
    a.box(BX1, BX1 + 0.5, 1.5, 2.5, 2.3, 2.36, M['metal_d'])
    a.build()


def build_props_small():
    p = MB('props_small', origin=(0.5, -3.0, 0), t=0.9, mode='grow', dz=-0.35, dur=18, outline_w=0.012)
    # 立式广告牌
    x, y = 4.55, -2.55
    p.box(x - 0.35, x + 0.35, y - 0.02, y + 0.02, SW + 0.05, SW + 1.05, M['p_wht'])
    p.box(x - 0.33, x + 0.33, y - 0.03, y - 0.02, SW + 0.5, SW + 1.03, M['p_yel'])
    p.text("本日", 0.12, (x, y - 0.035, SW + 0.85), M['p_red'], rot=(math.pi / 2, 0, 0), extrude=0.003)
    p.text("特価", 0.12, (x, y - 0.035, SW + 0.66), M['p_red'], rot=(math.pi / 2, 0, 0), extrude=0.003)
    p.tube([(x - 0.3, y, SW + 1.05), (x + 0.3, y, SW + 1.05)], 0.018, M['metal_d'], seg=4)
    # 门口绿植
    for (px, py) in ((4.95, -1.95), (-1.15, -2.4)):
        p.cyl((px, py, SW), 0.17, 0.3, M['pot'], seg=10)
        p.sphere((px, py, SW + 0.5), 0.26, M['plant'], seg=8, ring=5)
    # 店前小旗
    p.cyl((1.15, -2.55, SW), 0.02, 2.2, M['metal_d'], seg=6)
    p.box(1.15, 1.55, -2.56, -2.54, SW + 1.6, SW + 2.15, M['brand'])
    p.build()


def build_streaks():
    """湿地面霓虹反光"""
    s = MB('reflections', origin=(0, -5, 0), t=0.96, mode='grow', dz=-0.3, dur=18, outline=False)
    def streak(cx, cy, w, l, mats, tilt=0.0):
        for i, mm in enumerate(mats):
            k = 1 - i * 0.3
            hw = w * k / 2
            pts = [(cx - hw, cy, 0), (cx + hw, cy, 0),
                   (cx + hw + tilt * l * k, cy - l * k, 0), (cx - hw + tilt * l * k, cy - l * k, 0)]
            pts = [(p[0], p[1], L['ASPH_TOP'] + 0.012 + i * 0.0012) for p in pts]
            s.poly(pts, mm)
    streak(-0.9, -4.55, 1.1, 2.6, (M['st_w0'], M['st_w1'], M['st_w2']), 0.5)
    streak(2.7, -4.55, 0.9, 2.2, (M['st_w0'], M['st_w1'], M['st_w2']), 0.4)
    streak(-4.2, -4.6, 0.7, 1.9, (M['st_w0'], M['st_w1'], M['st_w2']), 0.3)
    streak(-5.0, -2.2, 0.6, 1.6, (M['st_c0'], M['st_c1'], M['st_c2']), 0.5)
    s.build()


def build_neon():
    """补充霓虹点缀：贩卖机底光、巷口红灯笼、停车牌灯箱"""
    n = MB('neon_accents', origin=(7.5, 0.5, 0), t=0.94, mode='grow', dz=-0.3, dur=16, outline_w=0.012)
    # 贩卖机底部冷光
    n.box(-1.4, 0.16, -2.16, -2.1, SW + 0.005, SW + 0.03, M['neon_c'])
    n.box(-1.4, 0.16, -2.16, -1.42, SW + 0.005, SW + 0.02, M['neon_c'])
    # 巷口红灯笼招牌（面向街角）
    n.box(7.05, 7.62, -1.62, -1.5, 1.42, 2.30, M['neon_p'])
    n.box(7.09, 7.58, -1.64, -1.62, 1.46, 2.26, M['sign_panel'])
    for i, ch in enumerate("酒処"):
        n.text(ch, 0.17, (7.335, -1.655, 2.05 - i * 0.27), M['sign_red'],
               rot=(math.pi / 2, 0, 0), extrude=0.006)
    n.box(7.30, 7.34, -1.5, -1.44, 2.30, 2.55, M['metal_d'])
    # 停车牌灯箱
    n.box(-6.55, -6.45, 5.55, 6.35, 1.7, 2.3, M['sign_blue'])
    n.text("P", 0.34, (-6.57, 5.95, 2.0), M['sign_wht'],
           rot=(math.pi / 2, 0, -math.pi / 2), extrude=0.008)
    n.build()
