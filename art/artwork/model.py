"""Takes the figures and things of the game apart into triangles and ellipsoids for trace.Scene.

Model has the methods of raster.Canvas. Whatever art/ draws on a Canvas can be recorded with it and put into a
scene, at any size and seen from any side.
"""
import os, sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection
ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, ART)
import raster
from raster import hexc, rot

V = lambda *v: np.array(v, float)


def unit(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)


def grid_mesh(P, closed=False):
    """Triangles with soft normals for a grid of points (rows, columns, 3). closed: the last column meets the first."""
    if closed: P = np.concatenate([P, P[:, :1]], 1)
    du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0)
    if closed: du[:, 0] = du[:, -1] = (P[:, 1] - P[:, -2]) / 2
    N = unit(np.cross(du, dv)); bad = np.linalg.norm(np.cross(du, dv), axis=-1) < 1e-9
    if bad.any():                                                                      # the tips, where a whole row is one point
        for i in np.unique(np.nonzero(bad)[0]): N[i][bad[i]] = N[min(max(i + (1 if i == 0 else -1), 0), len(P) - 1)][bad[i]]
    a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, :-1], P[1:, 1:]; na, nb, nc, nd = N[:-1, :-1], N[:-1, 1:], N[1:, :-1], N[1:, 1:]
    tri = lambda x, y, z: np.stack([x, y, z], 2).reshape(-1, 3, 3)
    return np.concatenate([tri(a, b, c), tri(b, d, c)]), np.concatenate([tri(na, nb, nc), tri(nb, nd, nc)])


def smooth_path(pts, n):
    """n points on a soft curve through pts."""
    p = np.array(pts, float)
    if len(p) == 2: return p[0] + (p[1] - p[0]) * np.linspace(0, 1, n)[:, None]
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); out = []
    for t in np.linspace(0, len(p) - 1 - 1e-9, n):
        i = int(t); t -= i; a, b, c, d = q[i:i + 4]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


class Model:
    def __init__(s, w=0, h=0, ox=0, oy=0, yaw=28, pitch=10, mirror=False):
        s.w, s.h, s.ox, s.oy = w, h, ox, oy; c_, s_ = np.cos(np.radians(yaw)), np.sin(np.radians(yaw)); s.V = rot('x', pitch) @ np.array([[c_, 0, -s_], [0, 1, 0], [s_, 0, c_]])
        if mirror: s.V = np.diag([-1, 1, 1]) @ s.V
        s.z = np.full((max(h, 1) * raster.SS, max(w, 1) * raster.SS), -1e9); s.world, s.shift, s.stretched, s.parts, s.dots, s.names = np.eye(3), np.zeros(3), False, 0, [], []
        s.meshes, s.balls, s.mats, s.inks = [], [], {}, {}; last.append(s)

    view = raster.Canvas.view; project = raster.Canvas.project; toward = raster.Canvas.toward

    def new(s): s.parts += 1
    def w_(s, p): return np.asarray(p, float) @ s.world.T + s.shift

    def blob(s, c, r, mat, R=None, new=True):
        if new: s.new()
        k = 1. if s.stretched else abs(np.linalg.det(s.world)) ** (1 / 3)                          # raster.Canvas does not scale radii by itself
        s.balls.append((s.w_(c), s.world / k @ (np.eye(3) if R is None else R) @ np.diag([r] * 3 if np.isscalar(r) else np.array(r, float)), mat, s.parts))

    def mesh(s, v, n, mat, new=True):
        if new: s.new()
        n = unit(n @ np.linalg.inv(s.world)); s.meshes.append((s.w_(v), n, mat, s.parts))

    def surface(s, P, mat, closed=False, new=True): s.mesh(*grid_mesh(np.asarray(P, float), closed), mat, new)

    def hull(s, c, planes, mat, R=None, new=True):
        n = np.array([p[0] for p in planes], float); d = np.array([p[1] for p in planes], float); k = np.linalg.norm(n, axis=1); n, d = n / k[:, None], d / k; inside = np.zeros(3)
        if d.min() <= 1e-6:
            res = linprog([0, 0, 0, -1], np.c_[n, np.ones(len(n))], d, bounds=[(None, None)] * 3 + [(0, 1e3)])
            if not res.success or res.x[3] < 1e-6: return
            inside = res.x[:3]
        pts = HalfspaceIntersection(np.c_[n, -d], inside).intersections; pts = pts[np.isfinite(pts).all(1)]; tv, tn = [], []
        for a, b in zip(n, d):
            q = pts[abs(pts @ a - b) < 1e-5 * (1 + abs(b))]
            if len(q) < 3: continue
            m = q.mean(0); e = np.cross(a, V(1, 0, 0) if abs(a[0]) < .8 else V(0, 1, 0)); f = np.cross(a, e); q = q[np.argsort(np.arctan2((q - m) @ f, (q - m) @ e))]
            for i in range(len(q)): tv.append((m, q[i], q[(i + 1) % len(q)])); tn.append((a, a, a))
        R = np.eye(3) if R is None else np.asarray(R, float)
        if tv: s.mesh(np.array(tv) @ R.T + np.asarray(c, float), np.array(tn) @ np.linalg.inv(R), mat, new)

    def tube(s, pts, radii, mat, flat=None, new=True, step=.6, sides=22, curve=False):
        """A round rod with soft ends. curve lets it run softly through its points."""
        if new: s.new()
        p = np.array(pts, float)
        if curve and len(p) > 2: p = smooth_path(p, 8 * len(p))
        keep = np.r_[True, np.linalg.norm(np.diff(p, axis=0), axis=1) > 1e-5]; p = p[keep]
        if len(p) < 2: s.blob(p[0], radii[0], mat, new=False); return
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; r = lambda x: np.interp(x, np.linspace(0, L[-1], len(radii)), radii)
        n = max(int(L[-1] / 1.2), 4, 3 * len(radii)); x = np.unique(np.r_[np.linspace(0, L[-1], n), L]); q = np.stack([np.interp(x, L, p[:, k]) for k in range(3)], 1); t = unit(np.gradient(q, x, axis=0))
        e = np.cross(t[0], V(0, 0, 1) if abs(t[0][2]) < .9 else V(1, 0, 0)); rows = []; a = np.arange(sides) * 2 * np.pi / sides
        for i in range(len(q)): e = unit(e - t[i] * (t[i] @ e)); f = np.cross(t[i], e); rows.append(q[i] + r(x[i]) * (np.cos(a)[:, None] * e + np.sin(a)[:, None] * f))
        s.surface(np.array(rows), mat, closed=True, new=False)
        for c, k in ((q[0], r(0)), (q[-1], r(L[-1]))): s.blob(c, float(k), mat, new=False)

    def poly(s, pts, mat, normal=None, new=True):
        v = np.array(pts, float); n = np.cross(v[1] - v[0], v[2] - v[0]); n = n / (np.linalg.norm(n) + 1e-12)
        s.mesh(np.array([(v[0], v[i], v[i + 1]) for i in range(1, len(v) - 1)]), np.broadcast_to(n, (len(v) - 2, 3, 3)), mat, new)

    def dot(s, p, w, h, color, dx=0, dy=0):
        """A pixel of the sprite becomes a small flat tile that looks to where the sprite is seen from."""
        I = np.linalg.inv(s.V); q = s.view(p) + V((dx if w % 2 else dx), -dy, .4); key = '#%02x%02x%02x' % tuple(int(c) for c in color); s.mats.setdefault(key, ([color, color, color], 0, .1)); s.new()
        s.balls.append((I @ q, I @ np.diag([w * .56, h * .56, .5]), key, s.parts))

    def cut(s, row): pass

    def finish(s, mats, front=1, ember=None, crisp=False): s.mats.update(mats); z = np.zeros((max(s.h, 1), max(s.w, 1), 4), np.uint8); return z, z

    def put(s, scene, at=(0, 0, 0), yaw=0., scale=1., T=None, ink=1, tag='', only=None, grain=0., skip=()):
        """Adds it to a scene. yaw turns it to the left as seen from above, 0 looks to the right."""
        T = rot('y', yaw) @ (np.eye(3) if T is None else T) * scale; at = np.array(at, float); base = scene.parts; scene.parts += s.parts + 1; Ni = np.linalg.inv(T)
        def m(name):
            spec = s.mats[name]; gloss = spec[1]; glow = gloss == 'glow'
            return scene.material(f'{tag}{id(spec[0])}{name}', spec[0], 0 if glow else gloss, spec[2] * .6 if len(spec) > 2 and not glow else 0, 1. if glow else 0, spec[3] if len(spec) > 3 else grain)
        for v, n, name, part in s.meshes:
            if name not in skip: scene.triangles(v @ T.T + at, unit(n @ Ni), m(name), base + part, 0 if name[0] == '_' else ink)
        by = {}
        for c, A, name, part in s.balls:
            if name not in skip: by.setdefault(name, []).append((T @ c + at, T @ A, base + part))
        for name, l in by.items(): scene.ellipsoids([b[0] for b in l], [b[1] for b in l], m(name), np.array([b[2] for b in l]), 0 if name[0] == '_' else ink)


FLIP = np.diag([1., 1., -1.])               # for a figure that looks to the left and shows the side it was drawn from
last = []


def cloth(c, fn, nu, nv, out, inn=None, keep=None):
    """graveyard.sheet for a Model: its two sides may be of different materials."""
    us, vs = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1); P = np.array([[fn(u, v) for v in vs] for u in us], float); N = unit(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))); by = {}
    for i in range(nu):
        for j in range(nv):
            at = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if keep and not keep(*at): continue
            mat = out(*at) if callable(out) else out
            for t in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))): by.setdefault((0, mat), []).append(t); by.setdefault((1, inn or mat), []).append(t)
    c.new(); front = c.parts; c.new(); back = c.parts
    for (side, mat), l in by.items():
        l = np.array(l); v, n = P[l[..., 0], l[..., 1]], N[l[..., 0], l[..., 1]]; c.parts = back if side else front; c.mesh(v - n * .12 if side else v + n * .12, n, mat, new=False)
    c.parts = back


def record(module, call):
    """Runs call while module draws on a Model, and returns that Model."""
    import graveyard
    old = module.Canvas; module.Canvas = Model; last.clear(); keep = [(q, q.sheet) for q in {graveyard, module} if getattr(q, 'sheet', None) is graveyard.sheet]
    for q, _ in keep: q.sheet = cloth
    try: got = call()
    except Exception:                                      # what comes after the drawing wants a real picture
        if not last or not (last[0].meshes or last[0].balls): raise
        got = None
    finally:
        module.Canvas = old
        for q, f in keep: q.sheet = f
    return got if isinstance(got, Model) else last[0]
