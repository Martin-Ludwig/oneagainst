"""Mini software renderer for pixel-art sprites.

A figure is built from ellipsoids, swept tubes and flat polygons in 3D, lit from
one fixed side and then reduced to a hand-picked colour ramp per material, with
outlines. That keeps light and proportions consistent over all poses.

Local axes: x forward, y up, z towards the viewer. Feet stand at y = 0.
"""
import numpy as np
from scipy.ndimage import gaussian_filter

SS = 4  # samples per sprite pixel and axis
SUN = np.array([0.55, 0.62, 0.42]); SUN /= np.linalg.norm(SUN)


def hexc(s):
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def lerp(a, b, t):
    return a + (b - a) * t


def rot(axis, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    if axis == 'x': return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'y': return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def bezier(pts, n):
    pts = [np.array(p, float) for p in pts]
    out = []
    for t in np.linspace(0, 1, n):
        q = pts
        while len(q) > 1:
            q = [lerp(q[i], q[i + 1], t) for i in range(len(q) - 1)]
        out.append(q[0])
    return out


def ik(a, b, l1, l2, bend):
    """Middle joint of a two-bone limb from a to b, bent towards bend.
    Returns the joint and the (maybe shortened) end."""
    a, b, bend = (np.array(v, float) for v in (a, b, bend))
    d = b - a; dist = np.linalg.norm(d) + 1e-6; u = d / dist
    if dist > l1 + l2 - .05:
        dist = l1 + l2 - .05; b = a + u * dist
    x = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = np.sqrt(max(l1 * l1 - x * x, 0))
    n = bend - u * (bend @ u); n /= np.linalg.norm(n) + 1e-6
    return a + u * x + n * h, b


def mix(a, b, t):
    """The pose between two poses. Words change half way."""
    out = {}
    for k in a:
        if isinstance(a[k], str): out[k] = a[k] if t < .5 else b[k]
        elif isinstance(a[k], tuple): out[k] = tuple(lerp(np.array(a[k], float), np.array(b[k], float), t))
        else: out[k] = lerp(a[k], b[k], t)
    return out


def slab(x, y, z, bevel=0):
    """Planes of a box with half sizes x, y, z for Canvas.hull, its edges cut by bevel."""
    out = [(np.eye(3)[i] * s, r) for i, r in enumerate((x, y, z)) for s in (-1, 1)]
    if bevel:
        r = (x, y, z)
        for i, j in ((0, 1), (1, 2), (0, 2)):
            for a in (-1, 1):
                for b in (-1, 1):
                    n = np.zeros(3); n[i], n[j] = a, b
                    out.append((n / 2 ** .5, (r[i] + r[j] - bevel) / 2 ** .5))
    return out


def crag(seed, x, y, z, n=16, rough=.22):
    """Planes of a broken stone that fits into the ellipsoid x, y, z."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):  # spread evenly over the sphere, then shaken
        h = 1 - 2 * (i + .5) / n; a = i * 2.399963
        v = np.array([np.sqrt(1 - h * h) * np.cos(a), h, np.sqrt(1 - h * h) * np.sin(a)]) + r.normal(0, .16, 3)
        v /= np.linalg.norm(v)
        out.append((v, np.linalg.norm(v * (x, y, z)) * (1 - rough * r.random())))
    return out


class Canvas:
    def __init__(self, w, h, ox, oy, yaw=28, pitch=10, mirror=False):
        """ox, oy: where the local origin lies, in sprite pixels from bottom left."""
        self.w, self.h, self.ox, self.oy = w, h, ox, oy
        W, H = w * SS, h * SS
        self.z = np.full((H, W), -1e9)
        self.n = np.zeros((H, W, 3))
        self.m = np.full((H, W), -1, int)
        self.part = np.zeros((H, W), int)
        self.dots = []; self.sockets = []; self.marks = {}
        self.names = []
        c, s = np.cos(np.radians(yaw)), np.sin(np.radians(yaw))
        V = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
        self.V = rot('x', pitch) @ V
        if mirror:
            self.V = np.diag([-1, 1, 1]) @ self.V
        self.parts = 0
        self.world = np.eye(3); self.shift = np.zeros(3)  # body transform, for falling over
        self.stretched = False  # set if world also squashes the body

    def view(self, p):
        return self.V @ (self.world @ np.array(p, float) + self.shift)

    def project(self, p):
        v = self.view(p)
        return v[0] + self.ox, self.h - (v[1] + self.oy)

    def toward(self, d):
        """The local step that brings something d closer to the viewer."""
        return np.linalg.inv(self.V @ self.world) @ np.array([0, 0, d], float)

    def new(self):
        self.parts += 1

    def _put(self, x0, y0, z, n, ok, mat):
        h, w = z.shape
        zz = self.z[y0:y0 + h, x0:x0 + w]
        ok = ok & (z > zz)
        zz[ok] = z[ok]
        self.n[y0:y0 + h, x0:x0 + w][ok] = n[ok]
        if mat not in self.names: self.names.append(mat)
        self.m[y0:y0 + h, x0:x0 + w][ok] = self.names.index(mat)
        self.part[y0:y0 + h, x0:x0 + w][ok] = self.parts

    def _box(self, xs, ys, r=0):
        W, H = self.w * SS, self.h * SS
        x0 = int(np.clip(np.floor((min(xs) - r + self.ox) * SS), 0, W))
        x1 = int(np.clip(np.ceil((max(xs) + r + self.ox) * SS) + 1, 0, W))
        y0 = int(np.clip(np.floor((self.h - (max(ys) + r + self.oy)) * SS), 0, H))
        y1 = int(np.clip(np.ceil((self.h - (min(ys) - r + self.oy)) * SS) + 1, 0, H))
        gx = (np.arange(x0, x1) + .5) / SS - self.ox
        gy = self.h - (np.arange(y0, y1) + .5) / SS - self.oy
        return x0, y0, *np.meshgrid(gx, gy)

    def blob(self, c, r, mat, R=None, new=True):
        """Ellipsoid with radii r, turned by R."""
        if new: self.new()
        r = np.array([r] * 3 if np.isscalar(r) else r, float)
        A = self.V @ self.world @ (np.eye(3) if R is None else R)
        M = A @ np.diag(1 / r ** 2) @ A.T
        c = self.view(c)
        ext = r.max()
        if self.stretched:
            I = np.linalg.inv(A); M = I.T @ np.diag(1 / r ** 2) @ I; ext *= np.linalg.norm(A, 2)
        x0, y0, X, Y = self._box([c[0]], [c[1]], ext)
        if X.size == 0: return
        dx, dy = X - c[0], Y - c[1]
        a = M[2, 2]; b = 2 * (M[0, 2] * dx + M[1, 2] * dy)
        q = M[0, 0] * dx * dx + 2 * M[0, 1] * dx * dy + M[1, 1] * dy * dy - 1
        D = b * b - 4 * a * q
        ok = D > 0
        dz = (-b + np.sqrt(np.maximum(D, 0))) / (2 * a)
        n = np.stack([dx, dy, dz], -1) @ M
        n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
        self._put(x0, y0, dz + c[2], n, ok, mat)

    def hull(self, c, planes, mat, R=None, new=True):
        """Convex body with flat faces, given by planes (normal, distance) around c."""
        if new: self.new()
        I = np.linalg.inv(self.V @ self.world @ (np.eye(3) if R is None else R))
        c = self.view(c); ext = 1.8 * max(d for _, d in planes) / np.linalg.norm(I, -2)
        x0, y0, X, Y = self._box([c[0]], [c[1]], ext)
        if X.size == 0: return
        dx, dy = X - c[0], Y - c[1]
        front, back = np.full(X.shape, 1e9), np.full(X.shape, -1e9)
        n = np.zeros(X.shape + (3,)); ok = np.ones(X.shape, bool)
        for v, d in planes:
            v = I.T @ np.array(v, float); q = d - v[0] * dx - v[1] * dy
            if v[2] > 1e-6:
                z = q / v[2]; m = z < front; front[m] = z[m]; n[m] = v / np.linalg.norm(v)
            elif v[2] < -1e-6: back = np.maximum(back, q / v[2])
            else: ok &= q > 0
        self._put(x0, y0, front + c[2], n, ok & (front > back), mat)

    def tube(self, pts, radii, mat, flat=None, new=True, step=.6):
        """Swept sphere along pts; radii are spread evenly over the points."""
        if new: self.new()
        pts = [np.array(p, float) for p in pts]
        L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])])
        rt = np.linspace(0, L[-1], len(radii))
        for s in np.linspace(0, L[-1], max(2, int(L[-1] / step) + 1)):
            p = np.array([np.interp(s, L, [q[k] for q in pts]) for k in range(3)])
            self.blob(p, float(np.interp(s, rt, radii)), mat, new=False)

    def poly(self, pts, mat, normal=None, new=True):
        """Flat convex polygon, seen from both sides."""
        if new: self.new()
        v = [self.view(p) for p in pts]
        n = np.cross(v[1] - v[0], v[2] - v[0]); n /= np.linalg.norm(n) + 1e-9
        if n[2] < 0: n = -n
        shade = n
        if normal is not None:
            shade = self.V @ self.world @ np.array(normal, float); shade /= np.linalg.norm(shade)
        x0, y0, X, Y = self._box([p[0] for p in v], [p[1] for p in v])
        if X.size == 0 or abs(n[2]) < 1e-3: return
        sign, ok = None, np.ones(X.shape, bool)
        area = sum(v[i][0] * v[(i + 1) % len(v)][1] - v[(i + 1) % len(v)][0] * v[i][1] for i in range(len(v)))
        for i in range(len(v)):
            a, b = v[i], v[(i + 1) % len(v)]
            e = (b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])
            ok &= (e * np.sign(area)) >= -.02
        z = v[0][2] - (n[0] * (X - v[0][0]) + n[1] * (Y - v[0][1])) / n[2]
        self._put(x0, y0, z, np.broadcast_to(shade, X.shape + (3,)), ok, mat)

    def dot(self, p, w, h, color, dx=0, dy=0):
        """Hand-set pixels (eyes, buttons), painted last over the finished sprite."""
        x, y = self.project(p)
        self.dots.append((int(np.floor(x - w / 2 + .5)) + dx, int(np.floor(y - h / 2 + .5)) + dy, w, h, color))

    def eye(self, p, w, tall, iris, brow, lift=0, lash=False, shut=False):
        """An eye that belongs to the head: see socket."""
        x, y = self.project(p); self.sockets.append((int(np.floor(x - w / 2 + .5)), int(np.floor(y - tall / 2 + .5)), w, tall, iris, brow, lift, lash, shut))

    def socket(self, img, MM, LV, mats, eye):
        """Paints an eye into the finished head. It takes the light of the skin around it, its corners are round, the lid throws
        a shadow on it, and lid and brow lie below the hair: where hair is in front they are only its darkest tone."""
        x, y, w, tall, iris, brow, lift, lash, shut = eye; h, wide = MM.shape; names = self.names
        on = lambda X, Y: 0 <= X < wide and 0 <= Y < h and MM[Y, X] >= 0
        if w < 3 and on(x, y + tall // 2) and not on(x + w, y + tall // 2): x -= 1                     # the far eye leaves a pixel of cheek at the edge of the face
        below = [MM[Y, X] for X in range(x, x + w) for Y in range(y + tall, y + tall + 2) if on(X, Y)]
        if not below or not on(x, y + tall // 2): return
        face = max(set(below), key=below.count); ramp = [np.array(c, float) for c in mats[names[face]][0]]; top = len(ramp) - 1
        near = [LV[Y, X] for X in range(x - 1, x + w + 1) for Y in range(y, y + tall + 2) if on(X, Y) and MM[Y, X] == face]
        light = .74 + .26 * min(1, (np.mean(near) if near else top) / max(top - 1, 1)); dark = ramp[0]
        def put(X, Y, c, hair=False):
            if not on(X, Y): return
            if MM[Y, X] != face and hair: c = np.array(mats[names[MM[Y, X]]][0][0], float) * .62
            img[Y, X] = (*np.clip(c, 0, 255).astype(int), 255)
        ink = dark * .45 + np.array([14, 8, 20]) * .55; iris = np.array(iris, float)
        if shut:
            for X in range(x, x + w): put(X, y + tall // 2 + 1, ink, True)
            return
        white = np.array([250, 246, 244.]) * light; shade = white * .87 + dark * .1
        for X in range(x, x + w):
            for Y in range(y, y + tall):
                edge = X == x and w > 2
                if edge and Y == y + tall - 1: continue                       # round below
                if w < 3 or x + 1 < X + (w < 4): c = iris * (.6 if Y == y else 1) + (np.array([26, 32, 34]) * light if Y > y + tall // 2 else 0)
                else: c = shade if Y == y else white
                put(X, Y, c)
        if lash:
            for X in range(x, x + w): put(X, y - 1, ink, True)
            put(x - 1, y, ink, True)
        if lift:
            for X in range(x, x + w):
                if on(X, y - lift) and MM[y - lift, X] == face: put(X, y - lift, np.array(brow) * .8 + dark * .2)

    def mark(self, p, tone, near=1.2):
        """A single pixel on a surface, for seams, rivets and wear: tone is a number of steps on the ramp of what lies
        there, or a colour. Unlike a dot it is hidden by whatever stands in front of it."""
        v = self.view(p); x, y = int(np.floor(v[0] + self.ox)), int(np.floor(self.h - v[1] - self.oy))
        if 0 <= x < self.w and 0 <= y < self.h: self.marks[(y, x)] = (v[2] + near, tone)

    def cut(self, row):
        """Takes away what would lie in the ground, below a row of the sprite."""
        self.m[row * SS:] = -1; self.z[row * SS:] = -1e9

    def finish(self, mats, front, ember=None, crisp=False):
        """Returns the sprite and its light twin (RGBA arrays).
        mats: name -> (ramp from dark to light, gloss). front: x direction to the foe.
        A material with 'glow' for its gloss shines by itself. ember is the colour
        such a material and a hot ground throw on everything near it. crisp draws the
        edge of what is well in front as dark as an outline."""
        names = self.names
        w, h = self.w, self.h
        # ambient occlusion and creases from the depth buffer
        z = np.where(self.m >= 0, self.z, np.nan)
        def low(a): return a.reshape(h, SS, w, SS).swapaxes(1, 2).reshape(h, w, SS * SS)
        zl, ml, pl = low(z), low(self.m), low(self.part)
        cover = (ml >= 0).mean(-1)
        solid = cover >= .5
        img = np.zeros((h, w, 4), np.uint8); twin = np.zeros((h, w, 4), np.uint8)
        N = self.n
        key = N @ SUN
        occl = np.zeros(z.shape)
        zf = np.where(self.m >= 0, self.z, -1e3)
        for dx, dy, k in ((2, -2, .5), (4, -5, .3), (0, -5, .35), (-3, -2, .15)):  # is something nearer towards the light?
            sh = np.roll(zf, (-dy * SS, -dx * SS), (0, 1))
            occl += k * np.clip((sh - zf - 1.0) / 4, 0, 1)
        val = .30 + .52 * np.clip(key, -.25, 1) + .16 * N[..., 1] + .10 * N[..., 2] - .34 * np.clip(occl, 0, 1)
        rim = np.clip(1 - N[..., 2], 0, 1) ** 1.5 * np.clip(N @ np.array([.75, .62, -.2]), 0, 1)
        Lf = np.array([.80 * front, .10, .59])
        fl = np.clip(N @ Lf, 0, 1) - .35 * np.clip(occl, 0, 1)
        kl, rl, nl = low(val), low(rim), low(fl)
        zmean = np.where(solid, np.nan_to_num(np.nanmax(np.where(ml >= 0, zl, -1e3), -1)), -1e3)
        P = np.zeros((h, w), int); MM = np.full((h, w), -1); LV = np.zeros((h, w), int)
        nzl = low(N[..., 2]); glows = np.zeros((h, w), bool)
        for y in range(h):
            for x in range(w):
                if not solid[y, x]: continue
                ids = ml[y, x]; ids = ids[ids >= 0]
                m = np.bincount(ids).argmax(); sel = ml[y, x] == m
                ramp, gloss = mats[names[m]][:2]
                pp = pl[y, x][sel]; P[y, x] = np.bincount(pp).argmax()
                sel2 = sel & (pl[y, x] == P[y, x])
                if gloss == 'glow':  # brightest where it faces the viewer
                    glows[y, x] = True; MM[y, x] = m; twin[y, x, 3] = 255
                    LV[y, x] = int(np.clip(nzl[y, x][sel2].mean() ** 1.5 * len(ramp), 0, len(ramp) - 1))
                    continue
                v = kl[y, x][sel2].mean()
                r = rl[y, x][sel2].mean()
                if len(mats[names[m]]) > 2: v += mats[names[m]][2]
                v += gloss * max(v - .62, 0) * 1.5
                k = int(np.clip(v * len(ramp), 0, len(ramp) - 1))
                if r > .34: k = len(ramp) - 1
                MM[y, x], LV[y, x] = m, k
                f = nl[y, x][sel2].mean()
                twin[y, x, 3] = int(np.clip([0, 70, 150, 255][int(np.clip(f * 4.2, 0, 3))], 0, 255))
        # single stray pixels look like noise: give them the level of their neighbours
        for _ in range(2):
            L2 = LV.copy()
            for y in range(1, h - 1):
                for x in range(1, w - 1):
                    if MM[y, x] < 0: continue
                    nb = [LV[y + b, x + a] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if P[y + b, x + a] == P[y, x]]
                    if len(nb) >= 3 and LV[y, x] not in nb:
                        L2[y, x] = max(set(nb), key=nb.count)
            LV = L2
        paint = {}
        for (y, x), (depth, tone) in self.marks.items():
            if MM[y, x] < 0 or zmean[y, x] > depth or glows[y, x]: continue
            if isinstance(tone, tuple): paint[(y, x)] = tone
            else: LV[y, x] = int(np.clip(LV[y, x] + tone, 0, len(mats[names[MM[y, x]]][0]) - 1))
        for y in range(h):
            for x in range(w):
                if MM[y, x] < 0: continue
                ramp = mats[names[MM[y, x]]][0]
                k = LV[y, x]
                # crease: a part in front casts a dark line on the one behind
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + a, y + b
                    if glows[y, x] or 0 <= X < w and 0 <= Y < h and glows[Y, X]: continue
                    if 0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0 and P[Y, X] != P[y, x] and zmean[Y, X] - zmean[y, x] > 1.6:
                        k = 0 if crisp and zmean[Y, X] - zmean[y, x] > 2.6 else max(0, min(k, 2) - 1); break
                img[y, x] = (*paint.get((y, x), ramp[min(k, len(ramp) - 1)]), 255)
        if ember is not None:  # in three steps, so that it stays pixel art
            spill = np.maximum(gaussian_filter(glows * 1., 1.6) * 1.9, gaussian_filter(glows * 1., 5) * 1.5)
            foot = np.clip(1 - (h - self.oy - np.arange(h)) / 46, 0, 1)[:, None]
            below = np.clip(low(N @ np.array([.1, -.85, .30])).mean(-1), 0, 1) * foot * 1.25
            step = np.ceil(np.clip(np.maximum(spill, below), 0, 1) * 3.99 - .8).clip(0, 3) / 3
            lit = img[..., :3] + step[..., None] * np.array(ember) * (.20 + .24 * img[..., :3].max(-1, keepdims=True) / 255)
            m = (MM >= 0) & ~glows; img[m, :3] = np.clip(lit, 0, 255)[m]
        # outline in the darkest tone of what it surrounds
        ink = {}
        for y in range(h):
            for x in range(w):
                if MM[y, x] >= 0: continue
                for a, b in ((0, 1), (-1, 0), (1, 0), (0, -1)):
                    X, Y = x + a, y + b
                    if 0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0:
                        c = np.array(mats[names[MM[Y, X]]][0][0]) * .42 + np.array([10, 6, 18]) * .6
                        if glows[Y, X]: c = np.array(mats[names[MM[Y, X]]][0][0]) * (.62, .42, .5)
                        ink[(y, x)] = (*c.astype(int), 255); break
        for (y, x), c in ink.items(): img[y, x] = c
        for e in self.sockets: self.socket(img, MM, LV, mats, e)
        for x, y, ww, hh, c in self.dots:
            for Y in range(y, y + hh):
                for X in range(x, x + ww):
                    if 0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0: img[Y, X] = (*c, 255)
        # the twin holds the colour that comes back when light falls on the front
        a = twin[..., 3:4] / 255.
        alb = np.zeros((h, w, 3))
        for y in range(h):
            for x in range(w):
                if MM[y, x] >= 0: alb[y, x] = mats[names[MM[y, x]]][0][-2:][0]
        twin[..., :3] = (np.clip(alb * .6 + 70, 0, 255) * a).astype(np.uint8)
        twin[..., 3] = np.where(MM >= 0, 255, 0)
        return img, twin
