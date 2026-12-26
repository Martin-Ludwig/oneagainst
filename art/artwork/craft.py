"""The ship for the large pictures: ../ship.py with everything that does not fit into 320 pixels.

It keeps the outline, the colours, the mounts and the measures of the small one, so whatever stands on it stays where it is.
The hull is a soft body with single plates riveted on. Windows and hatch are real holes with a room behind them.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from model import Model, V, grid_mesh, rot, smooth_path, unit                  # first, it opens the way to art/
import ship as small
from clock import disc, drum
from raster import slab

R = lambda *c: [small.hexc(x) for x in c]
MATS = small.MATS | {
    'p0': (R('2c2c48', '50547a', '7c86a6', 'b0bccc', 'eef4f4'), .3, .04, .12), 'p1': (R('292a46', '4a4e74', '747e9e', 'a4b0c2', 'e4ecee'), .25, .02, .12),
    'p2': (R('30304c', '585c80', '8890ac', 'bec8d4', 'f8fcfa'), .3, .05, .12), 'p3': (R('2c2c44', '54586e', '86909a', 'b8c2bc', 'eef0e0'), .2, .02, .14),
    'seam': (R('14121f', '232238', '38385a', '505478'), .1), 'rust': (R('3a1c28', '6c3430', 'a45c3c', 'cc8850', 'e8b478'), .05, 0, .3),
    'bare': (R('343a54', '606c88', '94a4b4', 'c8d4d4', 'ffffff'), .5), 'soot': (R('1c1a2c', '34324a', '4c4c66', '666a84'), .05, 0, .3),
    'inside': (R('3a2434', '704038', 'b87048', 'f0b468', 'ffe0a0'), .1, .15), 'lamp': (R('ffc860', 'ffe494', 'fff6d0', 'ffffff'), 'glow'), 'warm': (R('a85038', 'd88448', 'f8b85c', 'ffdc8c'), 'glow'),
    'rope': (R('4c3430', '8c6848', 'c8a46c', 'ecd4a0'), .05, 0, .2), 'leaf': (R('14383c', '286048', '4c9050', '98c860'), .1), 'clay': (R('582430', '94443c', 'cc7450', 'f0a878'), .1),
    'petal': (R('b03c50', 'f07868', 'ffb898', 'fff0d8'), .1), 'copper': (R('4c2030', '88423c', 'c87850', 'f0b078', 'ffe8c0'), .5), 'heat': (R('282850', '4c4478', '9c6480', 'dca078', 'f8dca0'), .5),
    'dim': (R('201a30', '302844', '443c5c', '5c5678'), .2), 'glassd': (R('0c2038', '17405c', '2c7088', '6cbcc4', 'e4fff4'), .8)}

# ---- the body: half of a cross section at every x, from the middle of the roof (f = 0) down its side to the keel (f = 1)
KEY = np.array([[-99, 33, 30, 63], [-94, 38, 34.5, 62.5], [-84, 41.4, 37.6, 62], [-60, 42.5, 38, 62], [72, 42.5, 38, 62], [84, 40.5, 37, 61], [96, 36, 34.5, 59], [112, 31.5, 32, 57.5], [128, 27, 27, 55.5], [140, 21, 21, 53.5], [148, 13.5, 13.5, 51.5], [152, 3, 3, 50]], float)
XS, FS = np.linspace(-99, 152, 420), np.linspace(0, 1, 320)


def body():
    P = np.zeros((len(XS), len(FS), 3)); t = np.linspace(np.pi / 2, -np.pi / 2, 4001)
    for i, x in enumerate(XS):
        h, d, cy = (float(np.interp(x, KEY[:, 0], KEY[:, k])) for k in (1, 2, 3)); n = np.interp(x, [80, 130], [5.4, 2.8]); s, c = np.sin(t), np.cos(t)
        y = cy + h * np.sign(s) * abs(s) ** (2 / n); z = d * abs(c) ** (2 / n); L = np.r_[0, np.cumsum(np.hypot(np.diff(y), np.diff(z)))]; L /= L[-1]
        P[i, :, 0], P[i, :, 1], P[i, :, 2] = x, np.interp(FS, L, y), np.interp(FS, L, z)
    P[..., 1:] = gaussian_filter(P[..., 1:], (3, 0, 0), mode='nearest'); n = unit(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); n[n[..., 2] < -.2] *= -1
    if n[210, 160, 2] < 0: n = -n
    n[:, 0] = (0, 1, 0); n[:, -1] = (0, -1, 0); return P, n


BODY, NORM = body()


def on(x, f, off=0., side=1):
    """Points on the hull. side -1 is the one away from the viewer."""
    x, f = np.broadcast_arrays(np.asarray(x, float), np.asarray(f, float)); q = [np.clip((x + 99) / 251, 0, 1).ravel() * (len(XS) - 1), np.clip(f, 0, 1).ravel() * (len(FS) - 1)]
    g = lambda A: np.stack([map_coordinates(A[..., k], q, order=1) for k in range(3)], 1).reshape(*x.shape, 3); n = unit(g(NORM)); return (g(BODY) + n * np.asarray(off)[..., None]) * (1, 1, side), n * (1, 1, side)


def row(y):
    """The f at which the side of the middle part is as high as y."""
    i = 210; m = FS > .2; return float(np.interp(-y, -BODY[i, m, 1], FS[m]))


HOLES = [('round', -34, 50, 11.2), ('round', 4, 50, 11.2), ('box', 48, 46, 17.5, 25.5)]


def open_at(p):
    """Where the hull is cut out."""
    m = np.zeros(p.shape[:-1], bool)
    for k, x, y, *r in HOLES:
        a, b = p[..., 0] - x, p[..., 1] - y
        m |= (a * a + b * b < r[0] ** 2) if k == 'round' else (abs(a) < r[0]) & (abs(b) < r[1]) & ((np.maximum(abs(a) - r[0] + 5, 0) ** 2 + np.maximum(abs(b) - r[1] + 5, 0) ** 2) < 25)
    return m & (p[..., 2] > 0)


def noise(x, y, size, seed):
    g = np.random.default_rng(seed).random((64, 64)); return map_coordinates(g, [np.asarray(x) / size % 64, np.asarray(y) / size % 64], order=1, mode='wrap')


def skin(c, x0, x1, f0, f1, mat, off=.55, side=1, step=1.1, keep=None, lip=.35):
    """A piece of plate that follows the hull, with a small slope at its edge."""
    W = 160.; cut = lambda a, b, s, e: np.r_[a, a + e, np.linspace(a + e, b - e, max(int((b - a - 2 * e) / s), 1) + 1)[1:-1], b - e, b]
    x, f = cut(x0, x1, step, lip), cut(f0, f1, step / W, lip / W); X, F = np.meshgrid(x, f, indexing='ij'); o = np.full(X.shape, off); o[[0, -1]] = 0; o[:, [0, -1]] = 0; P, _ = on(X, F, o, side)
    v, n = grid_mesh(P); m = v.mean(1); ok = ~open_at(m)
    if keep is not None: ok &= keep(m)
    if side > 0: n = -n
    face = np.einsum('ij,ij->i', n.mean(1), on(m[:, 0], .5, 0, side)[1] * 0 + unit(m - np.stack([m[:, 0], np.full(len(m), 60.), np.zeros(len(m))], 1))); n[face < 0] *= -1
    if ok.any(): c.mesh(v[ok], n[ok], mat)


def rivets(c, x, f, side=1, r=.42, mat='bare', off=.6):
    P, n = on(np.asarray(x, float), np.asarray(f, float), off, side); P = P[~open_at(P + (0, 0, 0))] if side > 0 else P; c.new()
    for p in P: c.blob(p, r, mat, new=False)


def spin(c, at, prof, mat, T=None, n=40, a0=0., a1=360.):
    """A turned part: prof is a list of (radius, height), the axis is y."""
    T = np.eye(3) if T is None else T; a = np.radians(np.linspace(a0, a1, n + 1)); p = np.array(prof, float)
    c.surface(np.array([[V(*at) + T @ V(r * np.sin(t), h, r * np.cos(t)) for t in a] for r, h in p]), mat)


def ringof(c, at, r, w, mat, T=None, n=40):
    T = np.eye(3) if T is None else T; b = np.radians(np.linspace(0, 360, 11)); spin(c, at, [(r + w * np.cos(q), w * np.sin(q)) for q in b], mat, T, n)


FRONT = rot('x', 90)          # turns the axis of a turned part to the viewer
SIDE = rot('z', -90)          # and to the nose


def pipe(c, pts, r, mat='steel', clips=0, curve=True):
    c.tube(pts, [r], mat, curve=curve); p = smooth_path(pts, 60) if len(pts) > 2 else np.linspace(pts[0], pts[-1], 60)
    for i in np.linspace(6, 53, clips).astype(int) if clips else (): c.tube([p[i] - (p[i + 1] - p[i - 1]) * .35, p[i] + (p[i + 1] - p[i - 1]) * .35], [r * 1.5], 'iron')


def plating(c):
    """The skin of the hull. No plate has the tone of its neighbour, some were replaced."""
    g = np.random.default_rng(11); a, b = row(92.6), row(75.4); rows = [0, .10, .205, a, b, row(60), row(40), row(24), .86, 1]
    for side in (1, -1):
        X, F = np.meshgrid(np.linspace(-98.5, 151.5, 230), np.linspace(0, 1, 150), indexing='ij'); v, n = grid_mesh(on(X, F, -.25, side)[0]); m = v.mean(1); ok = ~open_at(m); out = unit(m - np.stack([m[:, 0], np.full(len(m), 60.), np.zeros(len(m))], 1)); n[np.einsum('ij,ij->i', n.mean(1), out) < 0] *= -1; c.mesh(v[ok], n[ok], 'seam')
        for j, (f0, f1) in enumerate(zip(rows, rows[1:])):
            x = -98.
            while x < 146:
                w = g.uniform(17, 34) if x < 84 else g.uniform(10, 15); x1 = min(x + w, 150.5) if x + w < 140 else 150.5
                if not (x > 95 and f1 <= row(60) + .01 and f1 > 0):                  # up there is the glass of the bridge
                    mat = 'p%d' % g.choice(4, p=(.42, .28, .18, .12)); skin(c, x + .28, x1 - .28, f0 + .0017, f1 - .0017, mat, side=side)
                    if side > 0 or f1 < .3:
                        n, k = max(int((x1 - x) / 4.2), 2), max(int((f1 - f0) * 160 / 4.6), 1); e = 1.5; q = np.linspace(x + e, x1 - e, n); u = np.linspace(f0 + e / 160, f1 - e / 160, k + 1)
                        rivets(c, np.r_[q, q, np.full(k + 1, x + e), np.full(k + 1, x1 - e)], np.r_[np.full(n, f0 + e / 160), np.full(n, f1 - e / 160), u, u], side)
                x = x1
    # the coral line under the roof and a second one low, both worn down to the metal
    worn = lambda seed, t: lambda m: noise(m[:, 0], m[:, 1] * 1.6, 3.4, seed) * .6 + noise(m[:, 0], m[:, 1] * 1.6, 1.1, seed + 1) * .4 > t
    skin(c, -90, 92, .222, .262, 'coral', .85, step=.6, keep=worn(3, .22)); skin(c, -96, 27, row(30.5), row(26.5), 'coral', .85, step=.6, keep=worn(5, .27)); skin(c, 69, 140, row(30.5), row(26.5), 'coral', .85, step=.6, keep=worn(7, .27))
    # chips, rust that ran down from the joints, soot behind the vents
    skin(c, -97, 98, .28, .80, 'bare', .66, step=.55, lip=.05, keep=lambda m: (noise(m[:, 0], m[:, 1], 2.3, 21) * .55 + noise(m[:, 0], m[:, 1], .9, 22) * .45 > .845) & (m[:, 1] < 74))
    for x, y, l, w in ((-71, 74, 17, 1.1), (-19, 41, 13, .9), (19, 41, 12, .8), (26, 72, 22, .9), (72.5, 44, 13, 1), (-58, 40, 11, .8), (83, 52, 16, .9), (-90, 58, 22, 1.2), (-48, 74, 9, .7)):
        skin(c, x - 2.4, x + 2.4, row(y), row(y - l), 'rust', .70, step=.4, lip=.05, keep=lambda m, x=x, y=y, l=l, w=w: abs(m[:, 0] - x - np.sin(m[:, 1] * .7 + x) * .25) < w * (1 - (y - m[:, 1]) / l) * (.5 + noise(m[:, 0], m[:, 1] * .4, .8, 9)))
    skin(c, -97, -66, row(72), row(46), 'soot', .62, step=.7, lip=.05, keep=lambda m: noise(m[:, 0] * .4, m[:, 1], 2.2, 31) * .7 + noise(m[:, 0], m[:, 1], .8, 32) * .3 > .52 + (m[:, 0] + 97) / 62)
    # three patches with fat screws, one of them on another
    for x, y, w, h, m, t in ((-52, 66, 7.5, 5.5, 'copper', 4), (-46, 61, 6, 5, 'p2', -7), (24, 64, 5.5, 6.5, 'p3', 3), (84, 40, 6, 5, 'copper', -4)):
        z = float(on(x, row(y))[0][2]) + .9 + (m == 'p2') * .7; T = rot('z', t); c.hull((x, y, z), slab(w, h, .5, .9), m, R=T)
        for i in (-1, 0, 1):
            for j in (-1, 1): c.blob(V(x, y, z + .5) + T @ V(i * (w - 1.4), j * (h - 1.4), 0), (.75, .75, .4), 'steel')
    # small dents low beside the hatch, each a flat shadow with a bright edge
    for x, y in ((27, 23.5), (31, 18.8), (24.4, 20), (70.5, 22.5)):
        z = float(on(x, row(y), .62)[0][2]); c.blob((x, y, z), (1.5, 1.2, .16), 'soot'); c.tube([(x - 1.3, y - .9, z), (x, y - 1.35, z), (x + 1.3, y - .9, z)], [.12, .24, .12], 'bare', curve=True)


def porthole(c, x, y, cloth, lit, home):
    """A window with a screwed frame and a small room behind it."""
    c.hull((x, y, 21), slab(13, 13, .6), 'warm' if lit else 'dim')
    for s in (-1, 1): c.hull((x + 12.6 * s, y, 28.4), slab(.6, 13, 7.6), 'inside' if lit else 'dim'); c.hull((x, y + 12.6 * s, 28.4), slab(13, .6, 7.6), 'inside' if lit else 'dim')
    if home:
        c.hull((x, y - 6.8, 27), slab(12, .8, 5), 'wood')                               # a shelf below the window
        for dx, h, m in ((-3.6, 3.2, 'copper'), (0, 4.6, 'glassd'), (3.4, 2.6, 'clay')): c.hull((x + dx, y - 6 + h / 2, 29), drum(h / 2, 1.4, 12), m); c.hull((x + dx, y - 5.7 + h, 29), drum(.4, 1.1, 12), 'trim')
        c.tube([(x + 1, y + 12, 28), (x + 1, y + 7.5, 28)], [.25], 'iron'); spin(c, (x + 1, y + 4.6, 28), [(3.4, 0), (2.4, 1.8), (.7, 3)], 'coral'); c.blob((x + 1, y + 4.6, 28), 1.5, 'lamp')
        for s in (-1, 1):                                                              # curtains, gathered at the sides
            u = np.linspace(0, 1, 26); w = np.linspace(0, 1, 14); c.surface(np.array([[V(x + s * (11 - p * (5.6 - 2.4 * np.sin(np.pi * min(q * 1.25, 1)))), y + 10.4 - 20 * q, 35.4 + .8 * np.sin(p * 17)) for p in u] for q in w]), cloth)
            c.tube([(x + s * 11, y - 5.2, 36.4), (x + s * 7.6, y - 5.6, 36.8)], [.6], 'trim')
        c.tube([(x - 11, y + 10.2, 36), (x + 11, y + 10.2, 36)], [.45], 'trim')
    z = 38.4; ringof(c, (x, y, z), 12.4, 1.5, 'plate', FRONT); ringof(c, (x, y, z + 1.1), 10.9, .7, 'trim', FRONT); ringof(c, (x, y, z), 14.3, .5, 'steel', FRONT)
    for a in np.arange(12) * np.pi / 6 + .2: p = V(x + 12.5 * np.cos(a), y + 12.5 * np.sin(a), z + 1.5); c.hull(p, disc(.35, .85, 6), 'steel', R=rot('y', -90))
    if home:                                                                            # the bar of a window that opens
        c.tube([(x, y - 10.8, z + .6), (x, y + 10.8, z + .6)], [.45], 'trim'); c.tube([(x - 10.8, y + 2.4, z + .6), (x + 10.8, y + 2.4, z + .6)], [.45], 'trim'); c.hull((x + 13.4, y, z + 1.6), slab(1.1, 2.2, .7, .3), 'trim')


def sheet(w, h, d, b=0.):
    """A flat plate with cut corners, its face as large as its back."""
    q = .5 ** .5; return [((1, 0, 0), w), ((-1, 0, 0), w), ((0, 1, 0), h), ((0, -1, 0), h), ((0, 0, 1), d), ((0, 0, -1), d)] + [((i * q, j * q, 0), (w + h - b) * q) for i in (-1, 1) for j in (-1, 1) if b]


def leaf(c, at, T=np.eye(3), wheel=True):
    """The door of the hatch, 34 wide and 50 high, its middle at at."""
    p = lambda *v: V(*at) + T @ V(*v); B = lambda v, h, b=0, m='hull': c.hull(p(*v), sheet(*h, b), m, R=T)
    B((0, 0, 0), (17, 25, 1.4), 4, 'p1'); B((0, 0, 1.1), (15.4, 23.4, .8), 3.4, 'p0')
    for y0, h in ((-13.4, 7.6), (1.6, 5.2)): B((0, y0, 1.9), (12.6, h, .5), 1.6, 'p2')                     # pressed fields
    for y in np.linspace(-17.6, -9.2, 4): B((0, y, 2.6), (10.4, .5, .5), .3, 'bare')
    B((0, 14.4, 1.9), (10, 7.2, .9), 2.6, 'trim'); B((0, 14.4, 2.6), (8.6, 5.9, .6), 2, 'glassd'); B((0, 14.4, 3.1), (.45, 5.8, .3), 0, 'trim')
    for x, l in ((-5.6, 3.4), (-4, 2)): c.tube([p(x - .8, 14.4 - l, 3.4), p(x + 1.6, 14.4 + l, 3.4)], [.28], 'steel')   # light on the glass
    B((0, -5.0, 2.2), (15.2, 1.7, .5), 0, 'coral'); B((0, -21.6, 1.9), (13.4, 1.1, .6), .4, 'copper')
    for s in (-1, 1):
        for y in np.linspace(-21, 21, 12): c.blob(p(15.0 * s, y, 1.9), .5, 'bare', new=False)
    for x in np.linspace(-11, 11, 7):
        for s in (-1, 1): c.blob(p(x, 22.6 * s, 1.9), .5, 'bare', new=False)
    if wheel:
        w = (4.6, 1.4, 5.4); c.tube([p(4.6, 1.4, 1.5), p(*w)], [1.3], 'iron'); ringof(c, p(*w), 5, .75, 'trim', T @ FRONT)
        for a in np.radians((90, 210, 330)): c.tube([p(*w), p(4.6 + 5 * np.cos(a), 1.4 + 5 * np.sin(a), 5.4)], [.55], 'trim')
        c.blob(p(4.6, 1.4, 5.9), 1.3, 'copper')
    for y in (-17, 17):                                                                                 # bolts that run into the frame
        c.tube([p(9.6, y, 2.4), p(18, y, 2.4)], [.95], 'steel'); B((12, y, 2.2), (1.3, 1.9, 1.2), .4, 'iron')
        for d in (-1.7, 1.7): c.hull(p(-17.6, y + d, 2.4), drum(1.5, 1.5, 12), 'iron', R=T)
        B((-13.4, y, 2.3), (4.4, 1.5, .6), .5, 'iron')
    B((-8, 1.6, 2.6), (3.2, 2.4, .3), .3, 'trim'); B((-8, 1.6, 2.9), (2.4, .5, .3), 0, 'dark')                   # a slot for letters


def hatchway(c, have):
    """The frame in the side, and either the door or a look into the ship."""
    x, y, z = 48, 46, 38.6; P = []
    for a in np.linspace(0, 2 * np.pi, 65): s, k = np.sin(a), np.cos(a); P.append((x + np.sign(k) * abs(k) ** .34 * 19, y + np.sign(s) * abs(s) ** .26 * 27))
    P = np.array(P); prof = [(-1.6, -.6), (-1.6, 1.6), (-.6, 2.4), (.9, 2.4), (1.7, 1.4), (1.7, -.6)]; e = unit(P - (x, y)); c.surface(np.array([[V(*(q + d * a), z + h) for q, d in zip(P, e)] for a, h in prof]), 'trim')
    for i in range(0, 64, 4): c.blob((*(P[i] + e[i] * .2), z + 2.6), .55, 'copper', new=False)
    if have: c.hull((x, y, z - 1.4), sheet(19, 27, .6, 4), 'plate'); leaf(c, (x, y, z + .2))
    else:
        B = lambda at, h, m, b=0: c.hull(at, slab(*h, b), m)
        B((x, y, 4), (19, 27, .6), 'inside'); B((x, 19.6, 22), (19, .8, 18), 'wood'); B((x, 73, 22), (19, .8, 18), 'dim')
        for s in (-1, 1): B((x + 18.6 * s, y, 22), (.6, 27, 18), 'inside')
        for q in range(-3, 4): c.tube([(x + q * 5.4, 20.6, 5), (x + q * 5.4, 20.6, 38)], [.18], 'dark')
        for q in (-6, 6): c.tube([(x + 6 + q, 20, 7), (x + 6 + q, 72, 7)], [.9], 'iron')                          # the ladder to the round room
        for q in np.arange(25, 70, 6.5): c.tube([(x, q, 7), (x + 12, q, 7)], [.7], 'iron')
        c.tube([(x - 6, 73, 24), (x - 6, 67, 24)], [.3], 'iron'); spin(c, (x - 6, 63, 24), [(4.4, 0), (3.2, 2.4), (.9, 4.2)], 'coral'); c.blob((x - 6, 63, 24), 2, 'lamp')
        B((x - 14, 34, 7), (3.4, 6, 2.6), 'copper', .6); c.tube([(x - 17.8, 56, 20), (x - 14, 56, 20)], [.6], 'trim'); c.tube([(x - 15, 55, 20), (x - 14.4, 47, 21), (x - 15, 40, 20)], [2, 2.8, 2], 'cloth1', curve=True)   # a coat on a hook
        for q in (30, 46, 62): c.tube([(x + 18, q, z + 1), (x + 21.6, q + 3, z + 4.4)], [.9], 'steel'); c.blob((x + 21.6, q + 3, z + 4.4), 1.2, 'bare')
    # what is around it: hinge plates, a lamp over the door, a bell, a handle on each side
    for q in (30, 46, 62): c.hull((x - 21.6, q, z), slab(2.4, 3.2, .7, .6), 'iron'); c.tube([(x - 20.4, q - 2.4, z + 1.6), (x - 20.4, q + 2.4, z + 1.6)], [1.1], 'steel')
    c.tube([(x - 24.6, 36, z), (x - 24.6, 36, z + 3), (x - 24.6, 54, z + 3), (x - 24.6, 54, z)], [.7], 'copper'); c.tube([(x + 25, 32, z), (x + 25, 32, z + 3), (x + 25, 52, z + 3), (x + 25, 52, z)], [.7], 'copper')
    c.tube([(x + 14, 75.4, z - 1), (x + 14, 77, z + 5), (x + 14, 74.8, z + 6.4)], [.5], 'iron', curve=True); spin(c, (x + 14, 71.4, z + 6.4), [(2.4, 0), (2.1, 1.4), (1.2, 2.8), (.4, 3.4)], 'trim'); c.blob((x + 14, 71, z + 6.4), .7, 'iron')
    # the ramp: boards on two beams, held by chains
    a, b = V(x, 19.4, 40), V(x + 2, 2.4, 66); d = b - a; T = np.stack([V(1, 0, 0), -unit(np.cross(V(1, 0, 0), d)), unit(d)], 1); L = np.linalg.norm(d)
    if T[1, 1] < 0: T[:, 1] *= -1
    for i in range(9): c.hull(a + d * (i + .5) / 9 + T @ V(0, .9, 0), slab(15.6 - .3 * (i % 3), .8, L / 18 - .22, .25), 'wood', R=T)
    for s in (-1, 1): c.hull(a + d / 2 + T @ V(12 * s, -.7, 0), slab(1.1, 1, L / 2, .2), 'iron', R=T); q = a + V(17.4 * s, 16, -1); r = a + d * .86 + T @ V(15 * s, 1.4, 0); c.tube([q, (q + r) / 2 - (0, 3, 0), r], [.42], 'steel', curve=True)


def bridge(c, lit):
    """The glass of the nose, held by a frame, with the seats of two behind it."""
    fr = [0, .13, .26, row(76), row(61)]; xs = [96, 109, 122, 134, 145]
    for side in (1, -1):
        for i, (f0, f1) in enumerate(zip(fr, fr[1:])):
            for j, (x0, x1) in enumerate(zip(xs, xs[1:])):
                w = lit and (i, j) in ((3, 0), (2, 0), (3, 1)); skin(c, x0, x1, f0, f1, 'warm' if w else 'glassd' if (i + j) % 2 else 'glass', .2, side=side)
        for f in fr: c.tube(list(on(np.linspace(96, 145, 16), f, .5, side)[0]), [.95 if f in (0, fr[-1]) else .65], 'plate')
        for x in xs: c.tube(list(on(np.full(16, x), np.linspace(0, fr[-1], 16), .5, side)[0]), [1.1 if x in (96, 145) else .65], 'plate')
        for x in xs[:-1]:
            for f in fr[1:]: c.blob(on(x, f, 1.2, side)[0], .8, 'trim')
        skin(c, 141, 150.5, .02, .98, 'coral', .9, side=side)                                    # the tip
    p = on(136, .30, .8)[0]; c.tube([p, p + (3, 5, 1), p + (9, 3, 1)], [.35], 'iron')                          # a wiper
    q = on(113, .5, 0)[0]; ringof(c, q + (0, 0, 0), 4, .8, 'trim', FRONT); c.blob(q + (0, 0, .6), (3.4, 3.4, 1.6), 'lamp' if lit else 'glassd')
    for x in (124, 130, 136): p, n = (k for k in on(x, .55, .4)); c.hull(p, slab(2.1, .5, .5, .2), 'dark')


def roundroom(c, lit):
    """The room that is on no plan: a ring of windows under a copper roof."""
    X = -32; spin(c, (X, 0, 0), [(31, 99), (35.6, 100.4), (35.6, 102.4), (33.4, 103.2), (33.4, 104.6)], 'plate', n=72); spin(c, (X, 0, 0), [(31.4, 103), (31.4, 116)], 'warm' if lit else 'dim', n=60)
    for a in np.arange(0, 360, 15):
        T = rot('y', a); d = T @ V(0, 0, 1); c.hull(V(X, 109.6, 0) + d * 33, slab(1.0, 6.2, 1.5, .4), 'trim', R=T)
        h = rot('y', a + 7.5); q = V(X, 109.6, 0) + h @ V(0, 0, 32.4); c.hull(q, slab(.28, 5.4, .3), 'iron', R=h); c.hull(q + (0, 1.4, 0), slab(4, .28, .3), 'iron', R=h)
        for s in (-1, 1): c.hull(q + h @ V(3.6 * s, 4.6, .3), [((0, 0, 1), .5), ((0, 0, -1), .5), ((0, 1, 0), 1.2), ((s, 0, 0), 1), ((-s, -1, 0), 1.0)], 'trim', R=h)
        c.blob(V(X, 101.4, 0) + d * 35.7, .6, 'bare', new=False); c.tube([V(X, 118.6, 0) + d * 34.2, V(X, 121.4, 0) + d * 34.2], [.4], 'iron')
    if lit:
        for a, w in ((-28, 1.), (34, .8), (62, 1.)): h = rot('y', a); c.hull(V(X, 106.4, 0) + h @ V(0, 0, 32), slab(2 * w, 2.4, .3, .8), 'inside', R=h)     # books and jars on the sill
    spin(c, (X, 0, 0), [(33, 114.8), (36.6, 115.4), (37.4, 116.8), (36.6, 118.2), (33, 118.6)], 'coral', n=72); ringof(c, (X, 121.4, 0), 34.2, .45, 'rope', n=60)
    dome = lambda r: 118.4 + 10.6 * (1 - (r / 33.2) ** 2.2); rr = np.linspace(33.2, 5, 14)
    for i in range(16):
        a = i * 22.5; spin(c, (X, 0, 0), [(r, dome(r)) for r in rr], ('p0', 'p1', 'p2', 'copper')[(0, 1, 0, 2, 1, 0, 1, 2, 0, 1, 0, 2, 3, 0, 1, 2)[i]], n=6, a0=a + .4, a1=a + 22.1); T = rot('y', a); c.tube([V(X, dome(r) + .3, 0) + T @ V(0, 0, r) for r in rr[::2]], [.5], 'trim')
        for r in (30, 22, 14): c.blob(V(X, dome(r) + .2, 0) + rot('y', a + 11) @ V(0, 0, r), .4, 'bare', new=False)
    spin(c, (X, 0, 0), [(5.6, 128.4), (5.8, 130), (4.6, 130.6), (0, 130.8)], 'trim', n=30)


def roof(c, have):
    """What two people put on a roof in the course of 400 cases."""
    Y = 104.6; B = lambda at, h, m, b=.2, R_=None: c.hull(at, slab(*h, b), m, **({} if R_ is None else {'R': R_}))
    for i in range(17): B((12 + i * 4.1, Y + .9, 2), (1.9, .55, 13 + .6 * np.sin(i * 2.4)), 'wood')                                 # a deck of boards
    for z in (-10, 12): B((44, Y, z), (35, .6, 1.2), 'iron')
    g = [(x, Y, 17.6) for x in (10, 27, 44, 61, 78)]
    for x, y, z in g: c.tube([(x, y - 1, z), (x, y + 8.4, z)], [.6], 'trim'); c.blob((x, y + 9, z), .95, 'copper')
    for h in (4.4, 8): c.tube([q for a, b in zip(g, g[1:]) for q in (V(*a) + (0, h, 0), (V(*a) + V(*b)) / 2 + (0, h - 1.3, 0))] + [V(*g[-1]) + (0, h, 0)], [.36], 'rope', curve=True)
    # chimney, or its clean mount
    spin(c, (28, 0, 0), [(8.4, 103.6), (8.4, 106.4), (7, 107.4), (5.6, 107.6)], 'iron')
    for a in np.arange(8) * 45: c.blob(V(28, 106.6, 0) + rot('y', a) @ V(0, 0, 7.4), .7, 'bare')
    if 'hearth' in have:
        spin(c, (28, 0, 0), [(4.8, 106), (4.8, 117)], 'iron'); c.tube([(28, 114, 0), (28, 121, 0), (31.6, 125.6, 0), (38, 126.6, 0)], [4.8], 'iron', curve=True); spin(c, (38, 126.6, 0), [(4.6, 0), (5.8, 1.2), (6, 3), (4.8, 3.2), (3.8, 1)], 'copper', SIDE)
        for y in (110, 116.6): spin(c, (28, y, 0), [(4.8, -1.2), (5.9, -1), (5.9, 1), (4.8, 1.2)], 'copper')
        for a in (40, 160, 280): c.tube([V(28, 118, 0) + rot('y', a) @ V(0, 0, 5), V(28, 104.6, 0) + rot('y', a) @ V(0, 0, 14)], [.28], 'steel')
    else:
        spin(c, (28, 0, 0), [(5.6, 107.6), (4.6, 106.4), (0, 106.2)], 'dark')
        for a in (70, 190, 310): d = rot('y', a) @ V(0, 0, 1); c.tube([V(28, 107, 0) + d * 7, V(28, 113.6, 0) + d * 9.8], [1], 'steel'); c.blob(V(28, 114, 0) + d * 10, 1.4, 'bare')
    # the mount of the voice, empty as ever, with a cap against rain
    spin(c, (62, 0, 0), [(7.4, 103.6), (7.4, 106.2), (6, 107), (0, 107.2)], 'iron')
    for a in (60, 180, 300): d = rot('y', a) @ V(0, 0, 1); c.tube([V(62, 106.6, 0) + d * 6.4, V(62, 112.6, 0) + d * 8.8], [.9], 'steel'); c.blob(V(62, 113, 0) + d * 9, 1.3, 'bare')
    # a box with herbs, a barrel for the rain, a rolled rope and a crate
    B((44.5, 108.2, 12), (7, 2.4, 2.8), 'wood', .4); B((44.5, 110.4, 12), (6.4, .4, 2.2), 'dark'); r = np.random.default_rng(3)
    for i in range(26): x, h, m = 38.6 + r.random() * 12, r.uniform(2.4, 6), r.normal(0, 1.2); z = 12 + r.normal(0, 1); c.tube([(x, 110.4, z), (x + m * .4, 110.4 + h * .6, z), (x + m, 110.4 + h, z + .4)], [.32, .2], 'leaf', curve=True); c.blob((x + m, 110.4 + h, z + .4), (1.1, .6, .9) if i % 3 else .85, 'leaf' if i % 3 else 'petal')
    spin(c, (75, 0, 4), [(5, 105.6), (6, 109), (6.2, 112), (5.8, 116), (5.2, 118), (4.6, 118), (4.6, 116.6), (0, 116.4)], 'wood'); [spin(c, (75, y, 4), [(q, -.7), (q + .35, 0), (q, .7)], 'iron') for y, q in ((108, 5.9), (115.6, 6.0))]
    for i in range(4): ringof(c, (16.5, 106.6 + i * 1.3, 11), 4.2 - .15 * i, .72, 'rope')
    B((-79, 107, 14), (6, 4, 5), 'wood', .4); B((-79, 107, 19.2), (5.4, .6, .4), 'iron'); [B((-79 + s * 4.4, 107, 19.2), (.7, 3.8, .4), 'iron') for s in (-1, 1)]
    # mast with a bowl for the news, a line to the fin
    c.tube([(88, 98, -12), (88, 128, -12)], [1, .6], 'steel'); D = rot('z', 34) @ rot('x', 40); spin(c, V(88, 122, -9), [(8, 3.6), (7.6, 3), (5, 1.2), (0, .2)], 'p2', D); spin(c, V(88, 122, -9), [(8.2, 3.6), (7.8, 2.6), (5, .8), (0, -.3)], 'plate', D); c.tube([V(88, 122, -9), V(88, 122, -9) + D @ V(0, 7, 0)], [.35], 'iron'); c.blob(V(88, 122, -9) + D @ V(0, 7.4, 0), .9, 'coral')
    for y, w in ((116, 5), (112.4, 3.6)): c.tube([(88 - w, y, -12), (88 + w, y, -12)], [.35], 'steel')
    # ladder at the side, from the ramp to the deck
    for x in (76, 84.4): c.tube([(x, 30, 40.6), (x, 88, 41), (x, 103, 36), (x, 113, 30)], [.75], 'copper', curve=True)
    for y in np.arange(33, 100, 6.2): z = 41 if y < 90 else 41 - (y - 90) * .3; c.tube([(76, y, z), (84.4, y, z)], [.6], 'copper')


def tail(c, have):
    """The engine with everything that leads to it, or the place where somebody took it off with care."""
    at = lambda x: V(x, 63, 0)
    spin(c, at(-99), [(0, 0), (31, 0), (32, .8), (30, 2)], 'iron', SIDE, 48); ringof(c, at(-99.6), 27, 1.4, 'plate', SIDE)
    for a in np.arange(20) * 18: c.hull(at(-100) + rot('x', a) @ V(0, 29.6, 0), disc(.9, 1.1, 6), 'bare')
    if 'engine' not in have:
        ringof(c, at(-100), 20, 1.2, 'trim', SIDE); spin(c, at(-99.4), [(0, 0), (19, -.2)], 'dark', SIDE)
        for a in (20, 90, 160, 230, 310): d = rot('x', a) @ V(0, 1, 0); c.tube([at(-99) + d * 25, at(-108) + d * 25.6, at(-115) + d * 29], [1.7], 'steel', curve=True); c.blob(at(-115.6) + d * 29.2, 2.1, 'bare')
        for a, m in ((40, 'coral'), (60, 'trim'), (200, 'cloth2')): d = rot('x', a) @ V(0, 1, 0); c.tube([at(-99) + d * 12, at(-106) + d * 12, at(-109) + d * 8 - (0, 6, 0), at(-107) + d * 8 - (0, 12, 0)], [1], m, curve=True); c.hull(at(-107) + d * 8 - (0, 13.6, 0), drum(1.4, 1.5, 10), 'copper')
        return
    engine_body(c, -100, 63, 1.)


def engine_body(c, x, y, k, flip=1):
    """The engine lies along x and blows to the left. x is where it is bolted on."""
    at = lambda q, r=0., a=0.: V(x - q * k * flip, y, 0) + rot('x', a) @ V(0, r * k, 0); S = (SIDE if flip > 0 else rot('z', 90)) @ np.diag([k, -k, k]); s = lambda q, prof, m, n=60: spin(c, V(x - q * k * flip, y, 0), prof, m, S, n)
    s(0, [(29, 0), (31, 1), (31, 5), (29, 6)], 'coral'); s(6, [(27.4, 0), (29.4, 3), (29.8, 9), (27.8, 13)], 'p0')
    for i in range(18): T = rot('x', i * 20); c.hull(at(12.4, 29.4, i * 20), slab(4.6 * k, .5 * k, 1.1 * k, .2), 'plate', R=T); c.blob(at(3, 31, i * 20 + 10), .8 * k, 'bare', new=False)
    for a in range(0, 360, 60): c.hull(at(10, 30.6, a + 12), slab(5 * k, 1.4 * k, 3 * k, .8), 'copper' if a % 120 else 'iron', R=rot('x', a + 12)); c.tube([at(1, 32, a + 32), at(6, 34, a + 34), at(14, 32.4, a + 40), at(20, 27.6, a + 44)], [.9 * k], 'copper' if a % 120 else 'steel', curve=True)
    s(19, [(28, 0), (28.6, 1.2), (27.8, 2.4)], 'trim')
    n = 14                                                                                                              # petals of the nozzle, browned by the heat
    for i in range(n):
        A = np.radians(np.linspace(i * 360 / n + 1, (i + 1) * 360 / n - 1, 7)); q = [(21, 27.4), (26, 26.6), (31, 24.6), (34.4, 22.6)]; c.surface(np.array([[V(x - a * k * flip, y, 0) + V(0, r * k * np.cos(t), r * k * np.sin(t)) for t in A] for a, r in q]), 'heat'); c.surface(np.array([[V(x - a * k * flip, y, 0) + V(0, (r - 1) * k * np.cos(t), (r - 1) * k * np.sin(t)) for t in A] for a, r in q]), 'soot'); c.tube([at(20, 28.4, i * 360 / n), at(29, 26.6, i * 360 / n)], [.6 * k], 'steel')
    s(24, [(25, 0), (17, 1.4), (15, 1.6)], 'iron'); s(25, [(19, 0), (8, 1.8), (0, 2.2)], 'cold')
    for i in range(12): a = i * 30; c.poly([at(26.6, 5, a), at(28.4, 20, a - 6), at(26.4, 20.6, a + 8), at(25.8, 5, a + 14)], 'steel', normal=(-flip, .2, .3))
    s(26.4, [(6, 0), (5, 3), (2.4, 5.4), (0, 6.2)], 'trim'); ringof(c, at(27), 20.6 * k, .8 * k, 'trim', S / k)


def fin(c):
    """The fin: ribs under tin, a warm edge, a lamp at the top."""
    pts = [(-92, 98), (-86, 117), (-81.4, 133.4), (-77.4, 134.6), (-60, 121), (-46, 109), (-44, 101)]; q = np.array(pts, float); m = q.mean(0); t = lambda p: 1.1 + 2.4 * np.clip((134 - p[1]) / 34, 0, 1)
    for s in (-1, 1):
        e = [V(*p, s * .6) for p in q]; i = [V(*(m + (p - m) * .86), s * t(p)) for p in q]
        for a in range(len(q)): b = (a + 1) % len(q); c.poly([e[a], e[b], i[b], i[a]], 'coral', normal=unit(V(*(q[a] + q[b] - 2 * m), 0)) * .5 + V(0, 0, s * .85), new=a == 0)
        c.poly(i, 'coral', normal=(0, 0, s), new=False)
    for a, b in (((-84, 104), (-78, 128)), ((-74, 104), (-70.6, 124)), ((-64, 104), (-61.6, 117)), ((-85, 112), (-54, 110))): c.tube([(*a, t(a) + .2), (*b, t(b) + .2)], [.35], 'clay'); [c.blob((*(V(*a) * (1 - u) + V(*b) * u), t(a) + .55), .5, 'trim', new=False) for u in np.linspace(.04, .96, 8)]
    c.tube([(*p, 0) for p in pts[:4]], [1], 'trim', curve=True); c.tube([(-79.4, 134.6, 0), (-79.4, 137.4, 0)], [.8], 'iron'); c.blob((-79.4, 139, 0), 1.7, 'lamp')
    c.hull((-68, 114, 3.4), slab(4.6, 3.4, .4, .6), 'cloth1', R=rot('z', -12)); [c.tube([V(-68, 114, 4) + rot('z', -12) @ V(x, 3 * s, 0), V(-68, 114, 4) + rot('z', -12) @ V(x + .3, 4.4 * s, 0)], [.22], 'rope') for x in np.linspace(-3.6, 3.6, 6) for s in (-1, 1)]    # sewn on


def belly(c, have):
    """Pipes, tanks and the keel below."""
    B = lambda at, h, m, b=.2: c.hull(at, slab(*h, b), m); B((0, 17, 0), (76, 5, 9), 'plate', 2)
    for x in np.arange(-70, 74, 14.): B((x, 18.4, 0), (1.6, 4.4, 26), 'iron', .5)
    for x0, m in ((-66, 'copper'), (-26, 'p3')):
        c.tube([(x0, 17.4, 25), (x0 + 28, 17.4, 25)], [6.4], m)
        for x in (x0 + 5, x0 + 23): spin(c, (x, 17.4, 25), [(6.5, -1.3), (7, -1.1), (7, 1.1), (6.5, 1.3)], 'iron', SIDE)
        c.tube([(x0 + 14, 23, 28), (x0 + 14, 25.6, 32), (x0 + 14, 31, 38.6)], [.8], 'steel', curve=True); ringof(c, (x0 + 14, 17.4, 31.6), 2.4, .5, 'coral', FRONT); c.tube([(x0 + 14, 17.4, 30), (x0 + 14, 17.4, 32)], [.7], 'iron')
    pipe(c, [(-96, 38, 39.4), (-70, 38, 40), (-62, 33, 40.4), (22, 33, 40.4), (25, 28, 40), (25, 20, 36)], 1.15, 'copper', 7); pipe(c, [(-96, 41.6, 39.4), (-68, 41.6, 40), (-60, 36.6, 40.4), (-52, 36.6, 40.4), (-50, 44, 40), (-50, 72, 39.6)], .8, 'steel', 6)
    c.hull((-80, 38, 40.6), slab(3.4, 4.2, 1.6, .8), 'p1'); ringof(c, (-80, 39, 42.4), 2.2, .4, 'trim', FRONT); c.blob((-80, 39, 42.2), (2, 2, .3), 'pillow'); c.tube([(-80, 39, 42.8), (-79, 40.4, 42.8)], [.2], 'coral')                          # a gauge
    # vents at the back, with slats
    for x in (-86, -73): B((x, 62, 38.8), (5.2, 9.4, .6), 'plate', .8); B((x, 62, 39.2), (4.2, 8.2, .5), 'dark'); [c.hull((x, y, 39.8), slab(4.2, .9, .35, .2), 'p1', R=rot('x', 38)) for y in np.linspace(55.4, 68.8, 7)]
    # a ring to hold on to in the water, on its hook, and a mailbox
    ringof(c, (-14.5, 61.5, 40.2), 5, 1.5, 'coral', FRONT); [spin(c, (-14.5, 61.5, 40.2), [(5 + 1.65 * np.cos(q), 1.65 * np.sin(q)) for q in np.radians(np.linspace(0, 360, 11))], 'pillow', FRONT, 5, a - 13, a + 13) for a in (0, 90, 180, 270)]
    # the scanner, or its mount
    P = V(118, 27.4, 14); spin(c, P, [(7.4, 2.6), (7.4, -1.4), (6, -2.6), (0, -2.8)], 'iron')
    if 'scanner' in have:
        c.tube([(118, 26, 14), (121, 20.6, 15), (126, 22, 16)], [2.8], 'iron', curve=True); c.blob((132, 22, 17), (11.4, 7.4, 7.4), 'p0'); c.tube([(124.6, 22, 17), (126.4, 22, 17)], [7], 'coral'); ringof(c, (140.4, 21.6, 17.6), 4.8, .9, 'trim', SIDE); c.blob((142, 21.4, 17.8), 4, 'cold')
        for a in (10, 40, 70): c.hull(V(131, 22, 17) + rot('x', a) @ V(0, 7.3, 0), slab(3, .4, .5, .2), 'dark', R=rot('x', a))
        c.tube([(128, 28.6, 17), (125, 36, 19)], [.5, .3], 'steel'); c.blob((124.8, 36.6, 19.1), 1, 'ring')
    else:
        for a in (60, 180, 300): d = rot('y', a) @ V(0, 0, 1); c.tube([P + d * 6 - (0, 1.4, 0), P + d * 8.6 - (0, 7, 0)], [.9], 'steel'); c.blob(P + d * 8.8 - (0, 7.4, 0), 1.2, 'bare')


def nameplate(c, words):
    """The words, lit by small lamps. Left and right of them a plate is gone, and one sees the ribs."""
    z = 38.2; c.hull((0, 84, z), slab(90, 8.8, .5, .6), 'plate'); c.hull((0, 84, z + .4), slab(84, 8, .5), 'name')
    if not words: return
    for x, w in ((-74, 10), (62, 21.4)):
        c.hull((x, 84, z + .8), slab(w, 8, .3), 'dark')
        for q in np.arange(x - w + 5, x + w - 2, 7.): c.hull((q, 84, z + 1.1), slab(.5, 7.6, .3), 'seam')
        for q in (80.6, 87.4): c.hull((x, q, z + 1.1), slab(w - .6, .4, .3), 'seam')
        for dx in (-1, 1):
            for y in (78, 90): c.blob((x + dx * (w - 1.7), y, z + 1.3), .95, 'trim'); c.tube([(x + dx * (w - 1.7) - .5, y - .4, z + 2.1), (x + dx * (w - 1.7) + .5, y + .4, z + 2.1)], [.16], 'dark')
    words(c, 'ONE AGAINST', (-61.5, 89.8, z + 1.5), small.hexc('fff4d8'), small.hexc('14122a'))
    for x in (-50, -22, 8, 32): c.tube([(x, 94.4, z - .4), (x, 98, z + 3), (x, 97.4, z + 6)], [.5], 'iron', curve=True); spin(c, (x, 95, z + 6.4), [(2.5, 0), (1.8, 1.8), (.6, 2.8)], 'coral'); c.blob((x, 95, z + 6.4), 1.1, 'lamp')


def craft(have=(), words=None):
    """The whole ship. words draws the name, None leaves it unreadable."""
    c = Model(); c.mats.update(MATS); lit = 'core' in have
    plating(c); belly(c, have); tail(c, have); fin(c); roundroom(c, lit); roof(c, have); bridge(c, lit); nameplate(c, words); hatchway(c, 'hatch' in have)
    for x, m in ((-34, 'cloth1'), (4, 'cloth2')): porthole(c, x, 50, m, 'bunks' in have and lit, 'bunks' in have)
    return c


# ---- the parts by themselves

def hatch():
    c = Model(); c.mats.update(MATS); B = lambda at, h, m='hull', b=.3: c.hull(at, slab(*h, b), m)
    B((0, 1.6, 0), (25, 1.8, 10), 'plate', .8); B((0, 3.6, 0), (20, .9, 7.4), 'copper', .4)
    for x in np.linspace(-17, 17, 12): B((x, 4.6, 0), (.5, .4, 6.4), 'trim', .1)
    for s in (-1, 1):
        B((19.4 * s, 37, 0), (3, 34, 4.6), 'trim', 1); B((19.4 * s, 37, 4.4), (1.9, 32, .8), 'copper', .5); B((16.2 * s, 37, 0), (.7, 33, 2), 'iron', .2)
        for y in np.linspace(8, 66, 14): c.blob((19.4 * s, y, 5.4), .75, 'bare')
        for y in (12, 60): B((22 * s, y, 0), (1.6, 3.4, 5.4), 'iron', .6)
        for y in (20, 38, 56): c.tube([(22 * s, y, -3), (26 * s, y + 3, -5)], [1.2], 'steel'); c.blob((26 * s, y + 3, -5), 1.6, 'bare')
    B((0, 71.4, 0), (23.4, 3.2, 5.2), 'trim', 1.4); B((0, 71.4, 5), (17, 1.8, .7), 'copper', .5); [c.blob((x, 71.4, 5.9), .65, 'bare') for x in np.linspace(-15, 15, 8)]
    c.tube([(-7, 68, 3), (-7, 65.6, 6)], [.5], 'iron'); spin(c, (-7, 62.6, 6), [(2.6, 0), (2.3, 1.6), (1.2, 3), (.4, 3.6)], 'trim'); c.blob((-7, 62, 6), .8, 'iron')
    for a, m in ((-1, 'coral'), (0, 'steel'), (1, 'copper')): c.tube([(-23, 66 + a * 1.6, -2), (-27, 65 + a, -3), (-28.4, 58 + a * 2, -3)], [.6], m, curve=True)              # cables that lead nowhere now
    D = rot('y', -8); at = V(22, 37, 5) + D @ V(17.6, 0, 0); T = D @ np.diag([1., 1.24, 1.]); leaf(c, at, T)
    for y in (-24, 0, 24): c.hull(V(21.6, 37 + y, 5.4), drum(3.6, 2, 14), 'iron'); c.blob(V(21.6, 41 + y, 5.4), 1.4, 'trim')
    small.arc(c, (0, 72, 5), 19, 20, 160, np.diag([1, .35, 1])); return c


def engine():
    c = Model(); c.mats.update(MATS); B = lambda at, h, m='iron', b=1: c.hull(at, slab(*h, b), m); B((0, 3, 0), (24, 3, 17)); B((0, 6.4, 0), (22, .8, 15), 'copper', .3)
    for x in (-10, 8): B((x, 13, 0), (2.6, 9, 13)); B((x, 21, 0), (3.2, 1.6, 17), 'plate'); [c.blob((x, 8, z), 1, 'bare') for z in (-15.4, 15.4)]
    engine_body(c, -14, 44, .92, -1)
    for a in range(0, 360, 60): d = rot('x', a) @ V(0, 1, 0); c.tube([V(-14, 44, 0) + d * 24, V(-23, 44, 0) + d * 25, V(-28, 44, 0) + d * 28], [1.5], 'steel', curve=True)
    spin(c, (-15, 44, 0), [(27, 0), (12, 2.4), (0, 2.8)], 'plate', rot('z', 90)); small.arc(c, (14, 44, 0), 28, 20, 130, rot('y', 90)); return c


def dressed(name):
    """The other parts keep their shape and get what a second look finds."""
    from model import record
    if name in ('hatch', 'engine'): return globals()[name]()
    c = record(small, small.PARTS[name]); c.mats.update(MATS); B = lambda at, h, m='iron', b=.3, R_=np.eye(3): c.hull(at, slab(*h, b), m, R=R_); dots = lambda ps, r=.6, m='bare': [c.blob(p, r, m) for p in ps]
    if name == 'hearth':
        dots([(x * s, y, 16.4) for s in (-1, 1) for x in (17, 22.6) for y in (10, 16, 22, 28)]); dots([(x, 43, 19.2) for x in np.linspace(-26, 26, 14)], .7, 'copper'); B((18, 27, 16.6), (3.4, 5, .5), 'plate', .6); B((-18.6, 27, 16.6), (3, 5, .5), 'copper', .6)
        for y in (32, 11): B((-14.4, y, 17.6), (2, 1.4, 1), 'iron')
        c.tube([(12.4, 24, 18.6), (12.4, 24, 21.4), (12.4, 17, 21.4), (12.4, 17, 18.6)], [.8], 'copper'); B((0, 6.4, 17), (13, 1.2, 2.4), 'copper', .4); c.tube([(-25, 38, 20), (25, 38, 20)], [.8], 'trim'); [c.tube([(x, 38, 16), (x, 38, 20)], [.7], 'trim') for x in (-22, 22)]
        c.surface(np.array([[V(-21 + 8 * u, 38.4 - 12 * v, 21 + .5 * np.sin(u * 14) + .3) for u in np.linspace(0, 1, 20)] for v in np.linspace(0, 1, 8)]), 'cloth2'); spin(c, (18.6, 28, 17.4), [(2.4, 0), (2.4, .6), (1.8, .9)], 'trim', FRONT); c.blob((18.6, 28, 17.8), (1.9, 1.9, .4), 'pillow'); c.tube([(18.6, 28, 18.4), (19.8, 29, 18.4)], [.2], 'coral')
        for y in (50, 66): c.tube([(-14, y - .8, -8), (-14, y + .8, -8)], [5.9], 'copper')
        dots([(-19.4, y, -5) for y in (53, 56)], .5); c.tube([(-22, 45.6, 4), (-22, 47, 4)], [4.4], 'copper'); c.tube([(-25, 50.6, 4), (-22, 54, 4), (-19, 50.6, 4)], [.6], 'iron', curve=True)
    if name == 'bunks':
        for y, m in ((14, 'cloth2'), (50, 'cloth1')):
            dots([(x, y - 3.4, 14.4) for x in np.linspace(-39, 39, 20)], .55); dots([(x, y + 3.4, 14.4) for x in np.linspace(-10, 39, 13)], .55); B((0, y - 6, 0), (42, .7, 13), 'wood', .2)
            for i in range(9): x = -20 + i * 7; c.tube([(x, y + 12, 12), (x + 1.5, y + 9, 14.4), (x, y + 4.6, 14.8)], [.35], m, curve=True)                       # quilted
            c.tube([(-22, y + 11.8, -11), (-22, y + 11.8, 11)], [1.5], 'pillow'); B((16, y + 5, 14.8), (4, 3, .4), 'petal' if y > 30 else 'copper', .4); [c.tube([(16 + q, y + 2 * s + 5, 15.2), (16 + q, y + 4 * s + 5, 15.2)], [.2], 'rope') for q in (-3, 0, 3) for s in (-1, 1)]
        for x in (-42, 42):
            for z in (-13, 13): c.blob((x, 80, z), 3, 'copper'); [c.tube([(x, y - 1.4, z), (x, y + 1.4, z)], [3.2], 'copper') for y in (7, 24, 44, 60)]
        c.tube([(-41, 72, -12), (-36, 70, -8)], [.5], 'iron'); spin(c, (-34, 65, -6), [(4, 0), (2.8, 2.6), (.8, 4.4)], 'coral'); c.blob((-34, 65, -6), 1.7, 'lamp'); B((36, 64, -10), (4, .7, 3), 'wood'); [B((33.4 + i * 1.7, 67 + (i % 2) * .4, -10), (.7, 2.6, 2), ('coral', 'cloth2', 'trim', 'name')[i]) for i in range(4)]
    if name == 'scanner':
        T = rot('z', 12); at = lambda *v: V(0, 40, 0) + T @ V(*v); [dots([at(-4 + x, y, 12.2) for x in np.linspace(-13, 13, 8)], .5) for y in (-10, 10)]; B(at(-8, -2, 12.4), (6, 4, .6), 'plate', .8, T); [B(at(-8, y, 13), (4.8, .5, .4), 'dark', .1, T) for y in (-4, -2, 0)]
        for x, m in ((2, 'coral'), (5.4, 'trim'), (8.8, 'cold')): c.blob(at(x, -4.4, 12.4), 1.1, m)
        ringof(c, at(26.4, .4, 0), 5.2, 1, 'trim', T @ SIDE); ringof(c, at(12, -1.6, 0), 8.6, .9, 'copper', T @ SIDE); c.tube([at(-19, 6, 6), at(-25, 0, 8), at(-21, -12, 8), at(-8, -14, 6)], [1], 'copper', curve=True); B(at(-4, 13, 0), (6, 1.4, 5), 'iron', .6, T); c.tube([at(-9, 14, 0), at(-7, 19, 0), at(-1, 19, 0), at(1, 14, 0)], [1], 'copper', curve=True)
        for a in (-120, 0, 120): p = V(17 * np.cos(np.radians(a)), 1.6, 15 * np.sin(np.radians(a))); c.blob(p, (3, 1.6, 3), 'copper'); c.tube([p * .5 + (0, 12, 0), p * .5 + (0, 14.4, 0)], [2.9], 'plate')
    if name == 'core':
        for y, r in ((4, 19), (65, 16)):
            for a in np.arange(12) * 30: c.blob(rot('y', a) @ V(0, y, r + .2), .9, 'bare')
        for y in (22, 38, 54): ringof(c, (0, y, 0), 13.6, .55, 'trim')
        for a in (15, 135, 255): p = lambda y, r=14.: V(r * np.cos(np.radians(a)), y, r * np.sin(np.radians(a))); [c.tube([p(y), p(y + 2.6)], [2.9], 'copper') for y in (13, 60)]
        c.tube([(-7, 84, 0), (7, 84, 0)], [2.9], 'rope'); [c.tube([(x, 84, 0), (x + .4, 84, 0)], [3.2], 'copper') for x in (-6, 0, 6)]; spin(c, (0, 11, 14.6), [(3, 0), (3, .8), (2.2, 1.1)], 'trim', FRONT); c.blob((0, 11, 15.4), (2.3, 2.3, .4), 'pillow'); c.tube([(0, 11, 16), (1.4, 12, 16)], [.25], 'coral')
        for a in range(8): c.hull(rot('y', a * 45 + 20) @ V(0, 71, 11), slab(1.4, 2, .4, .3), 'dark', R=rot('y', a * 45 + 20))
    return c
