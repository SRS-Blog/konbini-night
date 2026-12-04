"""几何构建器：把一个"部件"内的所有图元合并成一个网格对象，便于整体做入场动画。
所有坐标均为世界坐标；部件原点可单独指定（作为缩放/生长的支点）。"""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix

PARTS = []          # [(obj, t, mode, dz, dur)]
OUTLINE_ENABLED = False
FONT_CACHE = {}

FONT_JP = "C:/Windows/Fonts/YuGothB.ttc"
FONT_JP_R = "C:/Windows/Fonts/YuGothR.ttc"


def get_font(path):
    if path not in FONT_CACHE:
        try:
            FONT_CACHE[path] = bpy.data.fonts.load(path)
        except Exception:
            FONT_CACHE[path] = None
    return FONT_CACHE[path]


class MB:
    def __init__(self, name, origin=(0, 0, 0), t=0.5, mode='grow', outline=True,
                 outline_w=0.012, dz=-0.7, dur=22):
        self.name = name
        self.origin = Vector(origin)
        self.v = []
        self.f = []
        self.mi = []
        self.mats = []
        self.t = t
        self.mode = mode
        self.outline = outline
        self.outline_w = outline_w
        self.dz = dz
        self.dur = dur

    # ---------- 基础 ----------
    def _mat(self, mat):
        for i, m in enumerate(self.mats):
            if m == mat:
                return i
        self.mats.append(mat)
        return len(self.mats) - 1

    def _add(self, verts, faces, mat):
        base = len(self.v)
        mi = self._mat(mat)
        self.v.extend([Vector(p) for p in verts])
        for f in faces:
            self.f.append(tuple(base + i for i in f))
            self.mi.append(mi)

    def poly(self, pts, mat):
        """任意平面多边形（凸）"""
        base = len(self.v)
        mi = self._mat(mat)
        self.v.extend([Vector(p) for p in pts])
        self.f.append(tuple(range(base, base + len(pts))))
        self.mi.append(mi)

    def quad(self, p0, p1, p2, p3, mat):
        self.poly([p0, p1, p2, p3], mat)

    # ---------- 盒体 ----------
    def box(self, x0, x1, y0, y1, z0, z1, mat, rz=0.0, pivot=None):
        x0, x1 = min(x0, x1), max(x0, x1)
        y0, y1 = min(y0, y1), max(y0, y1)
        z0, z1 = min(z0, z1), max(z0, z1)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        sx, sy = (x1 - x0) / 2, (y1 - y0) / 2
        R = Matrix.Rotation(rz, 3, 'Z') if rz else None
        px, py = (pivot if pivot else (cx, cy))
        pts = []
        for dz in (z0, z1):
            for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy)):
                p = Vector((cx + dx, cy + dy, dz))
                if R:
                    p = R @ (p - Vector((px, py, 0))) + Vector((px, py, 0))
                pts.append(p)
        faces = [(0, 1, 2, 3), (7, 6, 5, 4),
                 (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        self._add(pts, faces, mat)

    def boxc(self, c, s, mat, rz=0.0, rx=0.0, ry=0.0):
        """中心+尺寸的盒体，支持绕自身中心旋转"""
        c = Vector(c)
        sx, sy, sz = s[0] / 2, s[1] / 2, s[2] / 2
        M = Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X')
        pts = []
        for dz in (-sz, sz):
            for dx, dy in ((-sx, -sy), (sx, -sy), (sx, sy), (-sx, sy)):
                pts.append(c + M @ Vector((dx, dy, dz)))
        faces = [(0, 1, 2, 3), (7, 6, 5, 4),
                 (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        self._add(pts, faces, mat)

    def prism(self, pts2d, z0, z1, mat, close=True):
        """2D 多边形沿 Z 拉伸"""
        n = len(pts2d)
        v = [Vector((p[0], p[1], z0)) for p in pts2d] + [Vector((p[0], p[1], z1)) for p in pts2d]
        faces = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
        for i in range(n):
            j = (i + 1) % n
            faces.append((i, j, n + j, n + i))
        self._add(v, faces, mat)

    # ---------- 曲面 ----------
    def cyl(self, c, r, h, mat, seg=14, rz=0.0, r_top=None):
        """c=(x,y,z0) 底部中心，沿 Z 向上 h"""
        cx, cy, z0 = c
        rt = r if r_top is None else r_top
        pts = []
        for k in range(seg):
            a = 2 * math.pi * k / seg + rz
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r, z0))
        for k in range(seg):
            a = 2 * math.pi * k / seg + rz
            pts.append((cx + math.cos(a) * rt, cy + math.sin(a) * rt, z0 + h))
        faces = [tuple(range(seg - 1, -1, -1)), tuple(range(seg, 2 * seg))]
        for i in range(seg):
            j = (i + 1) % seg
            faces.append((i, j, seg + j, seg + i))
        self._add(pts, faces, mat)

    def cylx(self, x0, x1, cy, cz, r, mat, seg=10):
        pts, faces = [], []
        for x in (x0, x1):
            for k in range(seg):
                a = 2 * math.pi * k / seg
                pts.append((x, cy + math.cos(a) * r, cz + math.sin(a) * r))
        faces = [tuple(range(seg - 1, -1, -1)), tuple(range(seg, 2 * seg))]
        for i in range(seg):
            j = (i + 1) % seg
            faces.append((i, j, seg + j, seg + i))
        self._add(pts, faces, mat)

    def cyly(self, y0, y1, cx, cz, r, mat, seg=10):
        pts = []
        for y in (y0, y1):
            for k in range(seg):
                a = 2 * math.pi * k / seg
                pts.append((cx + math.cos(a) * r, y, cz + math.sin(a) * r))
        faces = [tuple(range(seg - 1, -1, -1)), tuple(range(seg, 2 * seg))]
        for i in range(seg):
            j = (i + 1) % seg
            faces.append((i, j, seg + j, seg + i))
        self._add(pts, faces, mat)

    def torus(self, c, R, r, mat, seg=16, seg2=8, axis='Y'):
        """环体：axis 为法线方向"""
        cx, cy, cz = c
        verts = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            for j in range(seg2):
                b = 2 * math.pi * j / seg2
                x = (R + r * math.cos(b)) * math.cos(a)
                y = (R + r * math.cos(b)) * math.sin(a)
                z = r * math.sin(b)
                if axis == 'Y':
                    verts.append((cx + x, cy + z, cz + y))
                elif axis == 'X':
                    verts.append((cx + z, cy + x, cz + y))
                else:
                    verts.append((cx + x, cy + y, cz + z))
        faces = []
        for i in range(seg):
            for j in range(seg2):
                i2, j2 = (i + 1) % seg, (j + 1) % seg2
                faces.append((i * seg2 + j, i2 * seg2 + j, i2 * seg2 + j2, i * seg2 + j2))
        self._add(verts, faces, mat)

    def sphere(self, c, r, mat, seg=14, ring=8):
        cx, cy, cz = c
        verts = [(cx, cy, cz + r)]
        for i in range(1, ring):
            phi = math.pi * i / ring
            for j in range(seg):
                th = 2 * math.pi * j / seg
                verts.append((cx + r * math.sin(phi) * math.cos(th),
                              cy + r * math.sin(phi) * math.sin(th),
                              cz + r * math.cos(phi)))
        verts.append((cx, cy, cz - r))
        faces = []
        for j in range(seg):
            faces.append((0, 1 + j, 1 + (j + 1) % seg))
        for i in range(ring - 2):
            for j in range(seg):
                a = 1 + i * seg + j
                b = 1 + i * seg + (j + 1) % seg
                faces.append((a, b, b + seg, a + seg))
        last = len(verts) - 1
        base = 1 + (ring - 2) * seg
        for j in range(seg):
            faces.append((last, base + (j + 1) % seg, base + j))
        self._add(verts, faces, mat)

    def tube(self, pts, r, mat, seg=6, caps=True):
        pts = [Vector(p) for p in pts]
        n = len(pts)
        rings = []
        for i, p in enumerate(pts):
            if i == 0:
                t = pts[1] - pts[0]
            elif i == n - 1:
                t = pts[-1] - pts[-2]
            else:
                t = pts[i + 1] - pts[i - 1]
            t.normalize()
            up = Vector((0, 0, 1))
            if abs(t.dot(up)) > 0.94:
                up = Vector((0, 1, 0))
            x = t.cross(up).normalized()
            y = t.cross(x).normalized()
            rings.append([p + x * math.cos(2 * math.pi * k / seg) * r +
                          y * math.sin(2 * math.pi * k / seg) * r for k in range(seg)])
        verts = [v for ring in rings for v in ring]
        faces = []
        for i in range(n - 1):
            for k in range(seg):
                k2 = (k + 1) % seg
                faces.append((i * seg + k, i * seg + k2, (i + 1) * seg + k2, (i + 1) * seg + k))
        if caps:
            faces.append(tuple(range(seg - 1, -1, -1)))
            faces.append(tuple(range((n - 1) * seg, n * seg)))
        self._add(verts, faces, mat)

    def text(self, body, size, loc, mat, rot=(math.pi / 2, 0, 0), font=FONT_JP,
             extrude=0.02, align='CENTER', spacing=1.0):
        """生成文字网格（默认贴在 XZ 平面，朝向 -Y）"""
        cu = bpy.data.curves.new(name="txt", type='FONT')
        cu.body = body
        cu.size = size
        cu.extrude = extrude
        cu.align_x = align
        cu.align_y = 'CENTER'
        cu.space_line = spacing
        f = get_font(font)
        if f:
            cu.font = f
        ob = bpy.data.objects.new("txt_tmp", cu)
        bpy.context.collection.objects.link(ob)
        ob.location = loc
        ob.rotation_euler = rot
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        ob_eval = ob.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(ob_eval)
        mw = ob.matrix_world
        base = len(self.v)
        mi = self._mat(mat)
        for v in me.vertices:
            self.v.append(mw @ v.co)
        for p in me.polygons:
            self.f.append(tuple(base + i for i in p.vertices))
            self.mi.append(mi)
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.meshes.remove(me)

    # ---------- 输出 ----------
    def build(self, register=True):
        me = bpy.data.meshes.new(self.name)
        bm = bmesh.new()
        vmap = [bm.verts.new(v - self.origin) for v in self.v]
        bm.verts.ensure_lookup_table()
        for f, mi in zip(self.f, self.mi):
            try:
                face = bm.faces.new([vmap[i] for i in f])
                face.material_index = mi
                face.smooth = False
            except ValueError:
                pass
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        for m in self.mats:
            me.materials.append(m)
        ob = bpy.data.objects.new(self.name, me)
        bpy.context.collection.objects.link(ob)
        ob.location = self.origin
        ol = None
        if self.outline and OUTLINE_ENABLED:
            ol = make_outline(ob, self.name + "_OL", self.outline_w)
        if register:
            PARTS.append((ob, self.t, self.mode, self.dz, self.dur))
        return ob


def make_outline(ob, name, w=0.012):
    """外壳描边：顶点沿法线外扩，配合"背面着色"材质只保留轮廓"""
    me = ob.data.copy()
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bm.normal_update()
    for v in bm.verts:
        v.co = v.co + v.normal * (w * 1.72)
    bm.to_mesh(me)
    bm.free()
    me.materials.clear()
    me.materials.append(bpy.data.materials['OUTLINE'])
    for p in me.polygons:
        p.material_index = 0
    ol = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ol)
    ol.location = (0, 0, 0)
    ol.visible_shadow = False
    ol.parent = ob
    ol.matrix_parent_inverse = Matrix.Identity(4)
    return ol
