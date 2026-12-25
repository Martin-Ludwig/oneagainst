"""What the figures of the Midnight Tower have in common: brass, lacquer, wheels and springs."""
import copy
import numpy as np
from raster import hexc, rot, slab

R = lambda *c: [hexc(x) for x in c]
GLOW = hexc('5a86d8')   # the light of the moon behind the great dial

METAL = {
    'brass':  (R('3c2028', '7c4628', 'c08430', 'f0c454', 'fff4b8'), .6),
    'copper': (R('341828', '6e2e30', 'ae543c', 'e08c5c', 'ffd0a0'), .5),
    'steel':  (R('1a1e38', '363e62', '606c94', '98a8c8', 'e4f0fc'), .6),
    'black':  (R('10101e', '1e2036', '323654', '50587c', '8c98b8'), .5),
    'enamel': (R('6c6478', 'a89c9c', 'dccdb4', 'f6ecd0', 'fffdf0'), .3, .05),
    'lamp':   (R('d8902c', 'ffc84c', 'ffec9c', 'fffce0'), 'glow'),
    'moon':   (R('5c8cd8', '8cc4f4', 'c8f0ff', 'ffffff'), 'glow'),
}


def pose(base, **kw):
    p = copy.deepcopy(base); p.update(kw); return p


def disc(half, r, n=14):
    """Planes of a flat cylinder along x."""
    return [((s, 0, 0), half) for s in (-1, 1)] + [((0, np.cos(a), np.sin(a)), r) for a in np.arange(n) * 2 * np.pi / n]


def drum(half, r, n=14, top=None):
    """Planes of an upright cylinder; with top it narrows to that radius."""
    k = 0 if top is None else (r - top) / (2 * half); m = (r + (top if top is not None else r)) / 2; q = (1 + k * k) ** .5
    return [((0, s, 0), half) for s in (-1, 1)] + [((np.cos(a) / q, k / q, np.sin(a) / q), m / q) for a in np.arange(n) * 2 * np.pi / n]


def gear(c, at, T, r, teeth, turn, mat='brass', hub='copper', half=1.3):
    """A toothed wheel around the local x axis of T."""
    at = np.array(at, float)
    c.hull(at, disc(half, r), mat, R=T)
    for i in range(teeth):
        D = T @ rot('x', turn + i * 360 / teeth)
        c.hull(at + D @ np.array([0, r + .6, 0]), slab(half, 1.7, r * 1.5 / teeth + .5, .4), mat, R=D, new=False)
    if hub: c.hull(at + T @ np.array([half * .8, 0, 0]), disc(half, r * .42, 10), hub, R=T)


def key(c, at, T, turn, size=1., mat='brass'):
    """A winding key that sticks out along the local -x axis of T."""
    at = np.array(at, float); D = T @ rot('x', turn)
    f = lambda v: at + D @ (np.array(v, float) * size)
    c.tube([f((0, 0, 0)), f((-9, 0, 0))], [1.7 * size], 'steel')
    for s in (-1, 1):
        ring = [f((-13 - 4.6 * np.cos(a), s * (5.6 + 5.0 * np.sin(a)), 0)) for a in np.linspace(0, 2 * np.pi, 15)]
        c.tube(ring, [1.7 * size], mat)
    c.blob(f((-10, 0, 0)), 2.7 * size, mat)


def spring(c, a, b, r, turns, mat='steel', wire=.9):
    """A coil from a to b."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d) + 1e-6; d /= L
    u = np.cross(d, (0, 1, .2) if abs(d[1]) < .8 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u)
    ts = np.linspace(0, 1, int(turns * 11) + 2)
    c.tube([a + d * L * t + r * (u * np.cos(t * turns * 2 * np.pi) + v * np.sin(t * turns * 2 * np.pi)) for t in ts], [wire], mat)


def axes(c, W, H, OX, OY):
    """Turns a point into offsets from the point between the feet."""
    def ax(v):
        x, y = c.project(v); return [round(float(x - OX), 1), round(float(y - (H - OY)), 1)]
    return ax


def sheet(idle, mix):
    """Shorthands to go from the idle pose into another and back."""
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = lambda b, **kw: [mix(b, idle, .4) | kw, mix(b, idle, .75) | kw]
    return go, back
