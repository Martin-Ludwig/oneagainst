"""Mini software renderer for pixel-art sprites.

A figure is built from ellipsoids, swept tubes and flat polygons in 3D, lit from
one fixed side and then reduced to a hand-picked colour ramp per material, with
outlines. That keeps light and proportions consistent over all poses.

Local axes: x forward, y up, z towards the viewer. Feet stand at y = 0.
"""
from contextlib import contextmanager
import numpy as np
from numba import njit
from scipy.ndimage import gaussian_filter

SS = 4  # samples per unit and axis where a unit is one pixel
FINE = 1  # pixels per unit: figures are made in units of two screen pixels and painted with 2, see fine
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


@contextmanager
def fine(n):
    """Everything that is painted inside gets n pixels for every unit, in width and in height. The shapes are computed
    that much finer, no painter has to know."""
    global FINE
    old, FINE = FINE, n
    try: yield
    finally: FINE = old


class Picture(np.ndarray):
    """A finished sprite that knows how many of its pixels make a unit, also when it was turned around or cut."""
    F = 1
    def __array_finalize__(self, a): self.F = getattr(a, 'F', 1)
    def __reduce__(self): f, a, state = super().__reduce__(); return f, a, (state, self.F)          # to another process and back
    def __setstate__(self, state): super().__setstate__(state[0]); self.F = state[1]


def units(h, w):
    """The rows and columns of a picture that is h high and w wide, counted in units."""
    y, x = np.mgrid[0:h * FINE, 0:w * FINE]; return (y, x) if FINE == 1 else (y / FINE, x / FINE)


def empty(h, w): return painted(np.zeros((h * FINE, w * FINE, 4), np.uint8), FINE)


def paste(a, b, x, y, keep=None):
    """Lays the picture b with its upper left corner on x, y of a, in units. keep: how many rows of a are open."""
    F = FINE; X, Y = int(round(x * F)), int(round(y * F)); H, W = a.shape[:2]; H = min(H, H if keep is None else round(keep * F)); ys, xs = np.nonzero(b[..., 3]); k = (ys + Y >= 0) & (ys + Y < H) & (xs + X >= 0) & (xs + X < W)
    a[ys[k] + Y, xs[k] + X] = b[ys[k], xs[k]]


def painted(img, F):
    img = img.view(Picture); img.F = F; return img


def shrunk(im, size):
    """The PIL picture im so many units wide and high, with hard edges."""
    from PIL import Image
    a = np.asarray(im.resize((size[0] * FINE, size[1] * FINE), Image.BOX)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return painted(a, FINE)


class Canvas:
    def __init__(self, w, h, ox, oy, yaw=28, pitch=10, mirror=False):
        """ox, oy: where the local origin lies, in sprite pixels from bottom left."""
        self.w, self.h, self.ox, self.oy = w, h, ox, oy
        self.F = FINE; self.S = S = SS if FINE == 1 else 3 * FINE  # pixels and samples per unit
        W, H = w * S, h * S
        self.z = np.full((H, W), -1e9)
        self.n = np.zeros((H, W, 3))
        self.m = np.full((H, W), -1, int)
        self.part = np.zeros((H, W), int)
        self.dots = []; self.sockets = []; self.marks, self.deep, self.sunk = {}, {}, False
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
        S = self.S; W, H = self.w * S, self.h * S
        x0 = int(np.clip(np.floor((min(xs) - r + self.ox) * S), 0, W))
        x1 = int(np.clip(np.ceil((max(xs) + r + self.ox) * S) + 1, 0, W))
        y0 = int(np.clip(np.floor((self.h - (max(ys) + r + self.oy)) * S), 0, H))
        y1 = int(np.clip(np.ceil((self.h - (min(ys) - r + self.oy)) * S) + 1, 0, H))
        gx = (np.arange(x0, x1) + .5) / S - self.ox
        gy = self.h - (np.arange(y0, y1) + .5) / S - self.oy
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
        self._balls([c], [ext], [M], mat)

    def _balls(self, centers, reach, shapes, mat):
        """centers as they are seen, how far each reaches, and the matrix of each ellipsoid."""
        if mat not in self.names: self.names.append(mat)
        S = self.S; H, W = self.z.shape; i = self.names.index(mat); C = np.array(centers, float); M = np.array(shapes, float); e = np.array(reach, float) * S
        u, v = (C[:, 0] + self.ox) * S, (self.h - (C[:, 1] + self.oy)) * S; box = np.stack([np.clip(k, 0, n) for k, n in ((u - e, W), (u + e + 2, W), (v - e, H), (v + e + 2, H))], -1).astype(np.int64)
        _ball(self.z, self.n, self.m, self.part, box, S, C[:, 0] + self.ox, self.h - self.oy - C[:, 1], C[:, 2], M, i, self.parts)

    def hull(self, c, planes, mat, R=None, new=True):
        """Convex body with flat faces, given by planes (normal, distance) around c."""
        if new: self.new()
        I = np.linalg.inv(self.V @ self.world @ (np.eye(3) if R is None else R))
        c = self.view(c); ext = 1.8 * max(d for _, d in planes) / np.linalg.norm(I, -2)
        S = self.S; H, W = self.z.shape; clip = lambda v, n: min(max(int(v), 0), n)
        x0, x1 = clip(np.floor((c[0] - ext + self.ox) * S), W), clip(np.ceil((c[0] + ext + self.ox) * S) + 1, W)
        y0, y1 = clip(np.floor((self.h - (c[1] + ext + self.oy)) * S), H), clip(np.ceil((self.h - (c[1] - ext + self.oy)) * S) + 1, H)
        if x1 <= x0 or y1 <= y0: return
        if mat not in self.names: self.names.append(mat)
        V = np.array([I.T @ np.array(v, float) for v, _ in planes]); d = np.array([d for _, d in planes], float); U = np.array([v / np.linalg.norm(v) for v in V])
        _hull(self.z, self.n, self.m, self.part, x0, x1, y0, y1, S, self.ox, self.oy, self.h, c, V, U, d, self.names.index(mat), self.parts)

    def tube(self, pts, radii, mat, flat=None, new=True, step=.6):
        """Swept sphere along pts; radii are spread evenly over the points."""
        if new: self.new()
        pts = [np.array(p, float) for p in pts]
        L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])])
        rt = np.linspace(0, L[-1], len(radii))
        step /= self.F                                                         # or its beads show
        at = np.linspace(0, L[-1], max(2, int(L[-1] / step) + 1)); P = np.stack([np.interp(at, L, [q[k] for q in pts]) for k in range(3)], -1); r = np.interp(at, rt, radii)
        A = self.V @ self.world; M = A @ A.T; ext = r
        if self.stretched: I = np.linalg.inv(A); M = I.T @ I; ext = r * np.linalg.norm(A, 2)
        self._balls((self.V @ (self.world @ P.T + self.shift[:, None])).T, ext, M / r[:, None, None] ** 2, mat)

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
        x, y = self.project(p); F = self.F
        self.dots.append((int(np.floor((x - w / 2) * F + .5)) + round(dx * F), int(np.floor((y - h / 2) * F + .5)) + round(dy * F), round(w * F), round(h * F), color)); self.deep[self.dots[-1][:2]] = self.view(p)[2]

    def eye(self, p, w, tall, iris, brow, lift=0, lash=False, shut=False):
        """An eye that belongs to the head: see socket."""
        x, y = self.project(p); F = self.F
        self.sockets.append((int(np.floor((x - w / 2) * F + .5)), int(np.floor((y - tall / 2) * F + .5)), w * F, tall * F, iris, brow, lift * F, lash, self.view(p)[2], shut))

    def socket(self, img, MM, LV, mats, eye):
        """Paints an eye into the finished head. It takes the light of the skin around it, its corners are round, the lid throws
        a shadow on it, and lid and brow lie below the hair: where hair is in front they are only its darkest tone."""
        x, y, w, tall, iris, brow, lift, lash, deep, shut = eye; h, wide = MM.shape; names = self.names; F = self.F
        on = lambda X, Y: 0 <= X < wide and 0 <= Y < h and MM[Y, X] >= 0
        if w < 3 * F and on(x, y + tall // 2) and not on(x + w, y + tall // 2): x -= 1                 # the far eye leaves a pixel of cheek at the edge of the face
        below = [MM[Y, X] for X in range(x, x + w) for Y in range(y + tall, y + tall + 2 * F) if on(X, Y)]
        if not below or not on(x, y + tall // 2): return
        face = max(set(below), key=below.count); ramp = [np.array(c, float) for c in mats[names[face]][0]]; top = len(ramp) - 1
        near = [LV[Y, X] for X in range(x - F, x + w + F) for Y in range(y, y + tall + 2 * F) if on(X, Y) and MM[Y, X] == face]
        light = .74 + .26 * min(1, (np.mean(near) if near else top) / max(top - 1, 1)); dark = ramp[0]
        def put(X, Y, c, hair=False):
            if not on(X, Y) or MM[Y, X] == face and self.near[Y, X] > deep + 5.5: return      # a hand in front of the face
            if MM[Y, X] != face and hair: c = np.array(mats[names[MM[Y, X]]][0][0], float) * .62
            img[Y, X] = (*np.clip(c, 0, 255).astype(int), 255)
        ink = dark * .45 + np.array([14, 8, 20]) * .55; iris = np.array(iris, float)
        if shut:
            for X in range(x, x + w):                                          # the lid hangs a little in the middle
                for i in range(F): put(X, y + tall // 2 + F + i - (F > 1 and X in (x, x + w - 1)), ink, True)
            return
        white = np.array([250, 246, 244.]) * light; shade = white * .87 + dark * .1
        for X in range(x, x + w):
            for Y in range(y, y + tall):
                if w > 2 * F and X == x and Y == y + tall - 1: continue       # round below
                if F > 1 and Y in (y, y + tall - 1) and X in (x, x + w - 1): continue
                if w < 3 * F or X >= x + 2 * F - (w == 3 * F): c = iris * (.6 if Y < y + F else 1) + (np.array([26, 32, 34]) * light if Y > y + tall // 2 else 0)
                else: c = shade if Y < y + F else white
                put(X, Y, c)
        if lash:
            for X in range(x, x + w):
                for i in range(1 if X == x else F): put(X, y - 1 - i, ink, True)
            put(x - 1, y, ink, True)
        if lift:
            for X in range(x, x + w):
                for i in range(F):
                    Y = y - lift - i
                    if on(X, Y) and MM[Y, X] == face: put(X, Y, np.array(brow) * .8 + dark * .2)

    def settle(self, MM):
        """The dots as they are painted in fine pixels. Dots that touch each other are one eye: it is round instead of a bar,
        and the far one of two leaves a pixel of cheek at the edge of the face."""
        h, w = MM.shape; groups = []
        on = lambda X, Y: 0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0
        front = lambda X, Y, d: not self.sunk and on(X, Y) and self.near[Y, X] > self.deep.get(d[:2], 1e9) + 5.5                       # an arm that passes, a stick
        for d in self.dots:
            g = groups[-1] if groups else None
            if g and any(d[0] <= e[0] + e[2] and e[0] <= d[0] + d[2] and d[1] <= e[1] + e[3] and e[1] <= d[1] + d[3] for e in g): g.append(d)
            else: groups.append([d])
        for g in groups:
            x0, y0, x1, y1 = min(d[0] for d in g), min(d[1] for d in g), max(d[0] + d[2] for d in g), max(d[1] + d[3] for d in g); step = slim = 0
            free = lambda X: all(on(X, Y) for Y in range(y0, y1))
            if max(x1 - x0, y1 - y0) >= 2 * self.F and free((x0 + x1) // 2):
                while step > -self.F - 1 and not free(x1 + step) and free(x0 + step - 1): step -= 1
                while step < self.F + 1 and not free(x0 + step - 1) and free(x1 + step): step += 1
                slim = step != 0 and len(g) < 3 and x1 - x0 == 2 * self.F
            eye = any(d[3] >= 3 * self.F and d[2] <= d[3] and max(d[4]) < 64 for d in g)
            for x, y, ww, hh, c in g:
                d = x, y; near = lambda v, n: min(v, n - 1 - v); ww -= slim and ww == x1 - x0; x += slim and step > 0 and ww < x1 - x0 - 1
                cut = 0 if min(ww, hh) < 3 else 1 if min(ww, hh) < 7 else 2; spots = [(X + x + step, Y + y) for Y in range(hh) for X in range(ww) if near(X, ww) + near(Y, hh) >= cut and not (eye and front(X + x + step, Y + y, d))]
                yield spots, c
                if hh >= 3 * self.F and ww <= hh and max(c) < 64:                # a dark eye is round: light gathers in its lower half
                    yield [(X, Y) for X, Y in spots if Y >= y + hh - 1 - hh // 4 and 0 < X - x - step < ww - 1 and Y < y + hh - 1], tuple(int(v * .7 + 34) for v in c)

    def mark(self, p, tone, near=1.2):
        """A single pixel on a surface, for seams, rivets and wear: tone is a number of steps on the ramp of what lies
        there, or a colour. Unlike a dot it is hidden by whatever stands in front of it."""
        v = self.view(p); F = self.F; x, y = int(np.floor((v[0] + self.ox) * F - (F - 1) / 2)), int(np.floor((self.h - v[1] - self.oy) * F - (F - 1) / 2))
        for Y in range(y, y + F):
            for X in range(x, x + F):
                if 0 <= X < self.w * F and 0 <= Y < self.h * F: self.marks[(Y, X)] = (v[2] + near, tone)

    def cut(self, row):
        """Takes away what would lie in the ground, below a row of the sprite."""
        self.m[row * self.S:] = -1; self.z[row * self.S:] = -1e9

    def finish(self, mats, front, ember=None, crisp=False):
        """Returns the sprite and its light twin (RGBA arrays).
        mats: name -> (ramp from dark to light, gloss). front: x direction to the foe.
        A material with 'glow' for its gloss shines by itself. ember is the colour
        such a material and a hot ground throw on everything near it. crisp draws the
        edge of what is well in front as dark as an outline."""
        ys, xs = np.nonzero((self.m >= 0).any(1))[0], np.nonzero((self.m >= 0).any(0))[0]; gap = 22 if ember is not None else 7
        if len(ys):                                                                     # only the part with something in it is worth the time
            S = self.S; x0, x1 = max(xs[0] // S - gap, 0), min(xs[-1] // S + 1 + gap, self.w); y0, y1 = max(ys[0] // S - gap, 0), min(ys[-1] // S + 1 + gap, self.h)
            if (x1 - x0) * (y1 - y0) < .8 * self.w * self.h: return self._part(x0, y0, x1, y1, mats, front, ember, crisp)
        return self._finish(mats, front, ember, crisp)

    def _part(self, x0, y0, x1, y1, mats, *how):
        """The same as finish for the units from x0, y0 to x1, y1, with nothing around them."""
        c = object.__new__(type(self)); c.__dict__ |= self.__dict__; S, F = self.S, self.F; c.w, c.h, c.ox, c.oy = x1 - x0, y1 - y0, self.ox - x0, self.oy - (self.h - y1)
        for k in ('z', 'n', 'm', 'part'): setattr(c, k, getattr(self, k)[y0 * S:y1 * S, x0 * S:x1 * S])
        c.deep = {(x - x0 * F, y - y0 * F): v for (x, y), v in self.deep.items()}; c.dots = [(d[0] - x0 * F, d[1] - y0 * F, *d[2:]) for d in self.dots]; c.sockets = [(d[0] - x0 * F, d[1] - y0 * F, *d[2:]) for d in self.sockets]
        c.marks = {(y - y0 * F, x - x0 * F): v for (y, x), v in self.marks.items() if 0 <= y - y0 * F < c.h * F and 0 <= x - x0 * F < c.w * F}; out = []
        for small in c._finish(mats, *how):
            big = np.zeros((self.h * F, self.w * F, 4), np.uint8); big[y0 * F:y1 * F, x0 * F:x1 * F] = small; out.append(painted(big, F))
        return tuple(out)

    def _finish(self, mats, front, ember, crisp):
        names = self.names; F, S = self.F, self.S; Q = S // F
        w, h = self.w * F, self.h * F
        # ambient occlusion and creases from the depth buffer
        def low(a): return a.reshape(h, Q, w, Q).swapaxes(1, 2).reshape(h, w, Q * Q)
        zl, ml, pl = low(self.z), low(self.m), low(self.part)
        solid = (ml >= 0).mean(-1) >= .5
        img = np.zeros((h, w, 4), np.uint8); twin = np.zeros((h, w, 4), np.uint8)
        N = self.n
        key = N @ SUN
        occl = np.zeros(self.z.shape)
        zf = np.where(self.m >= 0, self.z, -1e3)
        for dx, dy, k in ((2, -2, .5), (4, -5, .3), (0, -5, .35), (-3, -2, .15)):  # is something nearer towards the light?
            sh = np.roll(zf, (-dy * S, -dx * S), (0, 1))
            occl += k * np.clip((sh - zf - 1.0) / 4, 0, 1)
        val = .30 + .52 * np.clip(key, -.25, 1) + .16 * N[..., 1] + .10 * N[..., 2] - .34 * np.clip(occl, 0, 1)
        rim = np.clip(1 - N[..., 2], 0, 1) ** 1.5 * np.clip(N @ np.array([.75, .62, -.2]), 0, 1)
        Lf = np.array([.80 * front, .10, .59])
        fl = np.clip(N @ Lf, 0, 1) - .35 * np.clip(occl, 0, 1)
        zmean = np.where(solid, np.where(ml >= 0, zl, -1e3).max(-1), -1e3)
        P = np.zeros((h, w), int); MM = np.full((h, w), -1); LV = np.zeros((h, w), int); glows = np.zeros((h, w), bool)
        # every pixel belongs to the material and the part that most of its samples show
        ys, xs = np.nonzero(solid); ids, pp = ml[ys, xs], pl[ys, xs]
        best = np.zeros(len(ys), int); m = np.zeros(len(ys), int)
        for i in range(len(names)):
            n = (ids == i).sum(-1); more = n > best; best[more] = n[more]; m[more] = i
        sel = ids == m[:, None]; part = _often(np.where(sel, pp, -1)); sel &= pp == part[:, None]; count = np.maximum(sel.sum(-1), 1)
        mean = lambda a: (low(a)[ys, xs] * sel).sum(-1) / count
        v, r, f, face = mean(val), mean(rim), mean(fl), mean(N[..., 2]); light = np.array([0, 70, 150, 255])[np.clip(f * 4.2, 0, 3).astype(int)]; lv = np.zeros(len(ys), int)
        for i in range(len(names)):
            on = m == i
            if not on.any(): continue
            ramp, gloss = mats[names[i]][:2]; top = len(ramp) - 1
            if gloss == 'glow':  # brightest where it faces the viewer
                glows[ys[on], xs[on]] = True; light[on] = 255; lv[on] = np.clip(np.maximum(face[on], 0) ** 1.5 * len(ramp), 0, top).astype(int); continue
            q = v[on] + (mats[names[i]][2] if len(mats[names[i]]) > 2 else 0); q += gloss * np.maximum(q - .62, 0) * 1.5
            lv[on] = np.where(r[on] > .34, top, np.clip(q * len(ramp), 0, top).astype(int))
        P[ys, xs], MM[ys, xs], LV[ys, xs], twin[ys, xs, 3] = part, m, lv, light
        # single stray pixels look like noise: give them the level of their neighbours
        near = ((1, 0), (-1, 0), (0, 1), (0, -1)); inner = np.zeros((h, w), bool); inner[1:-1, 1:-1] = True; inner &= MM >= 0
        for _ in range(2):
            same = [_beside(P, a, b) == P for a, b in near]; lvs = [_beside(LV, a, b) for a, b in near]
            n = [sum(s & (l == k) for s, l in zip(same, lvs)) for k in range(LV.max() + 1)]; n = np.array(n)
            lone = inner & (sum(s * 1 for s in same) >= 3) & (np.take_along_axis(n, LV[None], 0)[0] == 0); LV = np.where(lone, n.argmax(0), LV)
        paint = {}
        for (y, x), (depth, tone) in self.marks.items():
            if MM[y, x] < 0 or zmean[y, x] > depth or glows[y, x]: continue
            if isinstance(tone, tuple): paint[(y, x)] = tone
            else: LV[y, x] = int(np.clip(LV[y, x] + tone, 0, len(mats[names[MM[y, x]]][0]) - 1))
        # crease: a part in front casts a dark line on the one behind
        K = LV.copy(); open_ = (MM >= 0) & ~glows
        for a, b in near:
            X = _beside(MM, a, b, -1); gap = _beside(zmean, a, b) - zmean
            hit = open_ & (X >= 0) & ~_beside(glows, a, b, True) & (_beside(P, a, b) != P) & (gap > 1.6); open_ &= ~hit
            K = np.where(hit, np.maximum(0, np.minimum(K, 2) - 1), K)
            if crisp: K[hit & (gap > 2.6)] = 0
        for i in range(len(names)):
            on = MM == i
            if on.any(): ramp = np.array(mats[names[i]][0]); img[on, :3] = ramp[np.minimum(K[on], len(ramp) - 1)]
        img[MM >= 0, 3] = 255
        for (y, x), c in paint.items(): img[y, x] = (*c, 255)
        if ember is not None:  # in three steps, so that it stays pixel art
            spill = np.maximum(gaussian_filter(glows * 1., 1.6 * F) * 1.9, gaussian_filter(glows * 1., 5 * F) * 1.5)
            foot = np.clip(1 - (h - self.oy * F - np.arange(h)) / (46 * F), 0, 1)[:, None]
            below = np.clip(low(N @ np.array([.1, -.85, .30])).mean(-1), 0, 1) * foot * 1.25
            step = np.ceil(np.clip(np.maximum(spill, below), 0, 1) * 3.99 - .8).clip(0, 3) / 3
            lit = img[..., :3] + step[..., None] * np.array(ember) * (.20 + .24 * img[..., :3].max(-1, keepdims=True) / 255)
            m = (MM >= 0) & ~glows; img[m, :3] = np.clip(lit, 0, 255)[m]
        # outline in the darkest tone of what it surrounds
        out = MM < 0
        for a, b in ((0, 1), (-1, 0), (1, 0), (0, -1)):
            X, hot = _beside(MM, a, b, -1), _beside(glows, a, b, False); on = out & (X >= 0); out &= ~on
            for i in np.unique(X[on]):
                c = np.array(mats[names[i]][0][0]); q = on & (X == i)
                img[q & ~hot] = (*(c * .42 + np.array([10, 6, 18]) * .6).astype(int), 255); img[q & hot] = (*(c * (.62, .42, .5)).astype(int), 255)
        self.near = zmean
        for e in self.sockets: self.socket(img, MM, LV, mats, e)
        for spots, c in self.settle(MM) if F > 1 else (([(X, Y) for Y in range(y, y + hh) for X in range(x, x + ww)], c) for x, y, ww, hh, c in self.dots):
            for X, Y in spots:
                if 0 <= X < w and 0 <= Y < h and MM[Y, X] >= 0: img[Y, X] = (*c, 255)
        # the twin holds the colour that comes back when light falls on the front
        a = twin[..., 3:4] / 255.
        alb = np.zeros((h, w, 3))
        for i in range(len(names)): alb[MM == i] = mats[names[i]][0][-2:][0]
        twin[..., :3] = (np.clip(alb * .6 + 70, 0, 255) * a).astype(np.uint8)
        twin[..., 3] = np.where(MM >= 0, 255, 0)
        return painted(img, F), painted(twin, F)


@njit(cache=True)
def _hull(Z, N, MM, P, x0, x1, y0, y1, S, ox, oy, h, c, V, U, d, mat, part):
    """A body with flat faces into the buffers: its front is the nearest of the planes that look at the viewer."""
    for y in range(y0, y1):
        dy = h - (y + .5) / S - oy - c[1]
        for x in range(x0, x1):
            dx = (x + .5) / S - ox - c[0]; front, back, face = 1e9, -1e9, -1
            for i in range(len(d)):
                q = d[i] - V[i, 0] * dx - V[i, 1] * dy; z = V[i, 2]
                if z > 1e-6:
                    if q / z < front: front = q / z; face = i
                elif z < -1e-6: back = max(back, q / z)
                elif not q > 0: back = 2e9
                if front <= back: break
            if front <= back or not front + c[2] > Z[y, x]: continue
            Z[y, x] = front + c[2]; MM[y, x] = mat; P[y, x] = part
            for k in range(3): N[y, x, k] = U[face, k] if face >= 0 else 0.


@njit(cache=True)
def _ball(Z, N, MM, P, box, S, left, top, depth, shapes, mat, part):
    """Ellipsoids into the buffers. Most of a figure is made of these, so this loop is compiled."""
    for i in range(len(box)):
        x0, x1, y0, y1 = box[i]; M = shapes[i]; a = M[2, 2]
        for y in range(y0, y1):
            dy = top[i] - (y + .5) / S
            for x in range(x0, x1):
                dx = (x + .5) / S - left[i]; b = 2 * (M[0, 2] * dx + M[1, 2] * dy)
                D = b * b - 4 * a * (M[0, 0] * dx * dx + 2 * M[0, 1] * dx * dy + M[1, 1] * dy * dy - 1)
                if D <= 0: continue
                dz = (-b + D ** .5) / (2 * a)
                if dz + depth[i] <= Z[y, x]: continue
                n0 = dx * M[0, 0] + dy * M[1, 0] + dz * M[2, 0]; n1 = dx * M[0, 1] + dy * M[1, 1] + dz * M[2, 1]; n2 = dx * M[0, 2] + dy * M[1, 2] + dz * M[2, 2]
                k = (n0 * n0 + n1 * n1 + n2 * n2) ** .5 + 1e-9
                Z[y, x] = dz + depth[i]; N[y, x, 0] = n0 / k; N[y, x, 1] = n1 / k; N[y, x, 2] = n2 / k; MM[y, x] = mat; P[y, x] = part


def _beside(a, dx, dy, rest=0):
    """What lies dx, dy further, and rest beyond the edge."""
    out = np.full(a.shape, rest, a.dtype); h, w = a.shape; x0, x1, y0, y1 = max(-dx, 0), w - max(dx, 0), max(-dy, 0), h - max(dy, 0)
    out[y0:y1, x0:x1] = a[y0 + dy:y1 + dy, x0 + dx:x1 + dx]; return out


def _often(a):
    """The number that comes most often in every row, the smallest of several. -1 does not count."""
    a = np.sort(a, -1); run = np.zeros(len(a), int); best = np.zeros(len(a), int); out = np.zeros(len(a), int)
    for j in range(a.shape[1]):
        run = np.where((j > 0) & (a[:, j] == a[:, j - 1]), run + 1, 1); more = (run > best) & (a[:, j] >= 0); best[more] = run[more]; out[more] = a[more, j]
    return out
