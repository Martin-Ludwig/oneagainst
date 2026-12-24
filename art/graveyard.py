"""What the figures of the Graveyard have in common: cold light, old cloth and bones."""
import copy
import numpy as np
from raster import hexc

R = lambda *c: [hexc(x) for x in c]
MIST = hexc('1c6a80')   # what the fog on the ground throws back at everything
SOUL = hexc('2cc8bc')   # the same from an open flame

GHOST = {  # from the edge of a cold flame to its heart
    'soul0': (R('1c9c9c'), 'glow'), 'soul1': (R('48dcc8'), 'glow'), 'soul2': (R('a4fce4'), 'glow'), 'soul3': (R('f6fff4'), 'glow'),
    'orb':   (R('1c8c98', '30bcb4', '6cecd0', 'c0fff0', 'ffffff'), 'glow'),
    'dusk':  (R('123c58', '1a5a74', '24888f', '3cbcac', '80f0d4'), 'glow'),
}
BONE = {
    'bone':  (R('4c3e54', '8a7a78', 'c4b498', 'ece0c0', 'fffcec'), .4, .04),
    'gold':  (R('4a2438', '8c4c2c', 'cc8c34', 'f4c850', 'fff4b0'), .6),
    'hole':  (R('0c0814', '140e20', '1c142c', '261c38', '342848'), 0),
    'wood':  (R('1e1626', '3a2a34', '5c4444', '84665a', 'b89c80'), .3),
}


def pose(base, **kw):
    p = copy.deepcopy(base); p.update(kw); return p


def sheet(c, fn, nu, nv, out, inn=None, keep=None):
    """Cloth: the surface fn(u, v) for u and v from 0 to 1. Its inside is of
    another material. out may be a function of u and v, for stripes and seams.
    keep(u, v) tells where there are no holes."""
    us, vs = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)
    P = np.array([[fn(u, v) for v in vs] for u in us], float)
    Q = P @ (c.V @ c.world).T + c.V @ c.shift
    n = np.cross(np.gradient(Q, axis=0), np.gradient(Q, axis=1)) * np.sign(np.linalg.det(c.V)); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    c.new(); front = c.parts; c.new(); back = c.parts
    for i in range(nu):
        for j in range(nv):
            at = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if keep and not keep(*at): continue
            mat = out(*at) if callable(out) else out
            for t in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))):
                _tri(c, [Q[k] for k in t], [n[k] for k in t], mat, inn or mat, front, back)


def _tri(c, v, n, out, inn, front, back):
    """One triangle, shaded smoothly."""
    x0, y0, X, Y = c._box([p[0] for p in v], [p[1] for p in v])
    if X.size == 0: return
    (ax, ay, _), (bx, by, _), (cx, cy, _) = v
    d = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if abs(d) < 1e-6: return
    a = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / d; b = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / d; g = 1 - a - b
    ok = (a >= -.03) & (b >= -.03) & (g >= -.03)
    if not ok.any(): return
    N = a[..., None] * n[0] + b[..., None] * n[1] + g[..., None] * n[2]; N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9
    seen = (n[0] + n[1] + n[2])[2] >= 0
    if not seen: N = -N
    keep = c.parts; c.parts = front if seen else back
    c._put(x0, y0, a * v[0][2] + b * v[1][2] + g * v[2][2], N, ok, out if seen else inn)
    c.parts = keep


def rags(n, seed, deep=.3):
    """A torn edge for sheet: how far down the cloth reaches at u, in n strips."""
    r = np.random.default_rng(seed); cut = 1 - deep * r.random(n + 1); cut[-1] = cut[0]; tip = r.uniform(.3, .7, n + 1)
    def reach(u):
        i = int(u * n) % n; t = u * n % 1; m = tip[i]
        point = t / m if t < m else (1 - t) / (1 - m)      # every strip ends in a point
        return cut[i] - deep * .9 * (1 - point)
    return reach


def wisp(c, foot, height, width, lean=(0, 0), phase=0., heart=3, near=1.):
    """A cold flame: slimmer and calmer than fire, its tip curls. phase 0..1 has no seam."""
    foot = np.array(foot, float); a = 2 * np.pi * phase
    up = np.linalg.inv(c.world) @ np.array([0, 1, 0.]); side = np.linalg.inv(c.V @ c.world) @ np.array([1, 0, 0.])
    tip = up * height + np.array([lean[0], 0, lean[1]])
    def tongue(k, w, bend, col, z):
        pts = [foot + tip * k * t + side * (np.sin(a - t * 3.6) * .20 * height * k * t ** 1.4 + bend * t * t) + c.toward(z) for t in np.linspace(0, 1, 9)]
        c.tube(pts, [w * .70, w, w * .94, w * .68, w * .42, w * .24, .4], col)
    s = np.sin(a)
    tongue(1, width, 0, 'soul0', 0)
    tongue(.55 + .1 * s, width * .5, width * (.9 + .2 * s), 'soul0', 0)
    tongue(.70, width * .68, 0, 'soul1', width * .8 * near)
    if heart > 1: tongue(.46, width * .44, 0, 'soul2', width * 1.6 * near)
    if heart > 2: tongue(.26, width * .26, 0, 'soul3', width * 2.4 * near)


def axis(c, w, h, ox, oy):
    """Where a local point lies, in sprite pixels from the point between the feet."""
    return lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - ox, s[1] - (h - oy)))(c.project(v))]


def spirit(c, at, way, size, phase=0., bend=0.):
    """A small ghost that flies along way: a head with a tail, two eyes and an open mouth."""
    at, way = np.array(at, float), np.array(way, float); way /= np.linalg.norm(way)
    up = np.linalg.inv(c.V @ c.world) @ np.array([0, 1, 0.]); a = 2 * np.pi * phase
    tail = [at - way * size * 4.6 * t + up * size * (np.sin(a + t * 5) * .8 * t + bend * t * t) for t in np.linspace(0, 1, 10)]
    c.tube(tail, [size, size * .92, size * .66, size * .36, .3], 'soul0')
    c.tube([q + c.toward(size * .8) for q in tail[:7]], [size * .72, size * .60, size * .34, .3], 'soul1')
    c.blob(at + way * size * .1 + up * size * .16 + c.toward(size * 1.5), size * .46, 'soul2')
    if size > 2.6:
        ink = hexc('0c3448'); f = at + way * size * .30 + c.toward(size * 2)
        for s in (-1, 1): c.dot(f + up * size * .22 + way * size * .30 * s, 1 + (size > 5), 2 + (size > 5), ink)
        c.dot(f - up * size * .38, 1 + (size > 4), 1 + (size > 5), ink)


def threads(c, foot, way, length, width, phase=0., near=6):
    """Cold air on its way: thin threads that open like a fan along way."""
    foot, way = np.array(foot, float), np.array(way, float); way /= np.linalg.norm(way); a = 2 * np.pi * phase
    up = np.linalg.inv(c.V @ c.world) @ np.array([0, 1, 0.])
    for i, k in enumerate((-1, -.5, 0, .5, 1)):
        n0 = .10 + .16 * ((i * .37 + phase) % 1)
        c.tube([foot + way * length * t * (1 - .12 * abs(k)) + up * width * (k * t ** .8 + .10 * np.sin(a + t * 8 + i)) + c.toward(near) for t in np.linspace(n0, 1, 12)], [1.0, 1.5, 1.1, .4], ('soul0', 'soul1')[i % 2])
