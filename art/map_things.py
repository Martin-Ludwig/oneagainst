"""What stands on a tilted map (map_tilt.py), with walls on two sides, roofs, ledges and crowns of many parts. They take the place of the plain ones in map.py, with the same names
and arguments, and are measured in the same unit. One looks at a corner of every house, so that its front lies in the light and its left side in the shade or the other way round.
"""
import numpy as np
import map as flat
from clock import disc, drum
from raster import SS, crag, hexc, rot, slab

R = lambda *c: [hexc(x) for x in c]
MATS = dict(flat.MATS) | {
    'leaf': (R('143c34', '1e5440', '34783f', '5c9c44', '93c04e', 'd4de78'), .1), 'deep': (R('10302f', '17463a', '236044', '3c8048', '68a24c', 'a4c860'), .1),
    'rocky': (R('3c3c58', '56587a', '7c7e9c', 'a6a8bc', 'd0d0d4', 'ece8e0'), .1), 'snow': (R('7c8cb4', 'a4b4d4', 'd0dcec', 'f0f4f8', 'fffdf4'), .1),
    'night': (R('1a1c48', '262c64', '364086', '4c5ca6', '7084c8', 'a4b8e8'), .2), 'slate': (R('181838', '2c3060', '4a5092', '747cbc', 'a8b2e4'), .2), 'ledge': (R('20244c', '343c70', '566098', '8490c4', 'b8c4ec'), .2)}
done = lambda c: (c.finish(MATS, front=1)[0], c.ox, c.h - c.oy)
canvas = lambda w, h, yaw=24: flat.canvas(w, h, yaw)                             # the size comes from map_tilt.py


def crown(c, mid, wide, high, mat, seed, n=14):
    """Many round parts that take the light as one large ball."""
    r = np.random.default_rng(seed); mid = np.array(mid, float); c.blob(mid, (wide * .78, high * .8, wide * .78), mat)
    for i in range(n): b = i * 2.4 + seed; v = 1 - 2 * (i + .5) / n; e = np.sqrt(1 - v * v); c.blob(mid + np.array([np.cos(b) * e * wide * .68, v * high * .66, np.sin(b) * e * wide * .68]), r.uniform(.30, .42) * wide, mat, new=i % 3 == 0)
    m = c.m == c.names.index(mat); k = np.linalg.norm(c.world, 2); v = c.view(mid); J, I = np.nonzero(m); N = np.stack([((I + .5) / SS - c.ox - v[0]) / (wide * k * 1.06), (c.h - (J + .5) / SS - c.oy - v[1]) / (high * k * 1.06), np.zeros(len(I))], -1)
    N[:, 2] = np.sqrt(np.maximum(1 - (N[:, :2] ** 2).sum(-1), .02)); N /= np.linalg.norm(N, axis=-1, keepdims=True); N = .6 * N + .4 * c.n[m]; c.n[m] = N / np.linalg.norm(N, axis=-1, keepdims=True)


def trunk(c, h, w=1.3):
    c.tube([(0, 0, 0), (0, h, 0)], [w, w * .75], 'bark')
    for b in (.5, 2.6, 4.4): c.tube([(0, 1, 0), (2 * w * np.cos(b), 0, 2 * w * np.sin(b))], [w * .6, .3], 'bark', new=False)


def tree(seed, mat='leaf', s=1.): h = (1., 1.16, .9, 1.08)[seed % 4] * s; c = canvas(26, 34); trunk(c, 8 * h); crown(c, (0, 14 * h, 0), 7.4 * s, 7.4 * h, mat, seed); return done(c)


def pine(seed, s=1.):
    c = canvas(24, 40); s *= (1., 1.15, .9, 1.06)[seed % 4]; trunk(c, 5 * s, 1.1)
    for i, (y, r) in enumerate(((6.4, 6), (10.6, 4.9), (14.6, 3.7), (18.4, 2.5))): c.hull((0, y * s, 0), [(rot('y', 21 * i) @ np.array(n), d) for n, d in drum(2.9 * s, r * s, 8, .3)], 'deep')
    return done(c)


def palm(seed):
    c = canvas(30, 34); top = np.array([1.5, 16, 0]); c.tube([(0, 0, 0), (-.6, 7, 0), top], [1.3, .9], 'bark')
    for i in range(9): a = i * .7 + seed; d = np.array([np.cos(a), 0, np.sin(a)]); c.tube([top, top + d * 4.6 + (0, 1.8, 0), top + d * 8 + (0, -1, 0), top + d * 9.6 - (0, 4.4, 0)], [1.5, 1.2, .4], 'deep', new=i % 2 == 0)
    return done(c)


def mountain(seed, s=1.):
    """Peaks with sharp ridges, and snow where they are high."""
    r = np.random.default_rng(seed); c = canvas(70, 64, 24)
    def peak(x, z, h, w):
        sides = [(a + r.uniform(-.2, .2), r.uniform(.85, 1.15)) for a in np.arange(7) * 2 * np.pi / 7]; cone = [(np.array([np.cos(a) * h, w * q, np.sin(a) * h]) / np.hypot(h, w * q), h * w * q / np.hypot(h, w * q)) for a, q in sides]
        c.hull((x, 0, z), cone + [((0, -1, 0), 0)], 'rocky'); c.hull((x, .25, z), [(n, d + .12) for n, d in cone] + [((.2, -.96, .18), -h * .64)], 'snow', new=False)
    peak(0, -3, 36 * s, 15 * s); peak(-10 * s, 2, 22 * s, 11 * s); peak(11 * s, 1, 26 * s, 12 * s); peak(3 * s, 7 * s, 13 * s, 8 * s); return done(c)


def rock(seed, mat='brick', s=1.):
    c = canvas(28, 24); c.hull((0, 4 * s, 0), crag(seed, 7 * s, 8 * s, 6 * s, 12), mat); c.hull((5 * s, 1.6 * s, 4 * s), crag(seed + 1, 3 * s, 3 * s, 3 * s, 12), mat); return done(c)


def tomb(seed):
    c = canvas(16, 18, 30 if seed % 2 else -28); c.hull((0, 3.4, 0), slab(2.4, 4.2, 1.2, 1.4), 'stone'); c.hull((0, .5, 2.4), slab(2.9, .6, 3), 'stone'); return done(c)


def gable(c, w, d, y, h, mat, over=1.1): flat.roof(c, 0, y, 0, w + over, d + over, h, mat)


def house(wall='wall', top='roof', yaw=28, w=5, lit='lamp'):
    """A cottage: a stone foot, a steep roof that hangs over, a chimney, windows on two sides and a step at the door."""
    side = 1 if yaw > 0 else -1; c = canvas(40, 40, 42 * side); w += 1.2; d = 5
    c.hull((0, .7, 0), slab(w + .5, .9, d + .5), 'stone'); c.hull((0, 4.6, 0), slab(w, 4.2, d), wall); gable(c, w, d, 8.4, 7.4, top, 1.5); c.hull((0, 8.6, 0), [((0, -1, 0), 0), ((1, 0, 0), w + .05), ((-1, 0, 0), w + .05), ((0, d, 6.2) / np.hypot(d, 6.2), d * 6.2 / np.hypot(d, 6.2)), ((0, d, -6.2) / np.hypot(d, 6.2), d * 6.2 / np.hypot(d, 6.2))], wall, new=False)
    c.hull((-w * .5, 15, -1.4), slab(1.2, 3.6, 1.2), 'brick'); c.hull((-w * .5, 18.8, -1.4), slab(1.6, .5, 1.6), 'stone')
    c.hull((-1.6, 3.4, d), slab(1.4, 2.7, .4), 'bark'); c.hull((-1.6, .6, d + 1.4), slab(1.9, .6, 1.1), 'stone'); c.hull((2.9, 4.8, d), slab(1.5, 1.5, .3), 'bark'); c.hull((2.9, 4.8, d + .2), slab(1, 1, .3), lit)
    c.hull((side * w, 5, 0), slab(.3, 1.5, 1.5), 'bark'); c.hull((side * (w + .2), 5, 0), slab(.3, 1, 1), lit); return done(c)


def windmill():
    c = canvas(36, 46, 30); c.hull((0, 1, 0), drum(1.2, 7, 12), 'stone'); c.hull((0, 9, 0), drum(8, 5.8, 12, 3.8), 'wall'); c.hull((0, 7.4, 0), drum(.6, 7.4, 12), 'bark'); c.hull((0, 20.4, 0), drum(3.2, 5.2, 12, .4), 'roof')
    for a in range(0, 360, 45): q = np.radians(a); c.tube([(7 * np.cos(q), 8, 7 * np.sin(q)), (7 * np.cos(q), 9.8, 7 * np.sin(q))], [.35], 'bark', new=False)
    c.hull((0, 3, 5.4), slab(1.5, 2.6, .6), 'bark'); c.hull((0, 12.6, 4.9), slab(.9, 1.2, .5), 'lamp'); return done(c)


def works():
    """The foundry: a hall with a stepped roof, an annex, two high chimneys with iron rings, a great wheel and an oven that glows."""
    c = canvas(84, 92, 34); c.hull((0, 8, 0), slab(14, 8, 9), 'brick'); c.hull((0, .8, 0), slab(14.8, 1, 9.8), 'stone')
    for x in (-9.4, 0, 9.4): c.hull((x, 16, 0), [((0, -1, 0), 0), ((0, 0, 1), 9.8), ((0, 0, -1), 9.8), ((-1, 0, 0), 4.7), ((.8, .6, 0), 3.7)], 'iron'); c.hull((x - 4.6, 18.6, 0), slab(.3, 1.6, 7.6), 'lamp')
    c.hull((19, 5, 1), slab(5, 5, 6.4), 'brick'); flat.roof(c, 19, 10, 1, 5.8, 7.4, 4, 'iron'); c.hull((19, 5, 7.4), slab(1.6, 1.8, .3), 'lamp')
    for x, h in ((-9, 21), (4, 27)):
        c.hull((x, h, -6), drum(h, 4.4, 14, 2.8), 'brick'); c.hull((x, 18, -6), drum(1, 4.6, 14), 'iron')
        for y, q in ((h * 2 - 1, 3.9), (h * 2 - 9, 3.6)): c.hull((x, y, -6), drum(1.3, q, 14), 'iron')
        c.hull((x, h * 2 + .4, -6), drum(.4, 2.8, 12), 'fire')
    c.hull((-6, 5.4, 9), slab(5, 5.4, .9, 2.4), 'iron'); c.hull((-6, 4.8, 9.8), slab(3.6, 4.2, .5, 2), 'fire'); turn = rot('y', -90); at = np.array([7, 9, 10]); c.hull(at, [(turn @ np.array(n), d) for n, d in disc(1, 5.4, 16)], 'copper'); c.hull(at + (0, 0, 1), [(turn @ np.array(n), d) for n, d in disc(.8, 2.2, 10)], 'black')
    for i in range(8): q = np.radians(i * 45 + 10); c.hull(at + 6.2 * np.array([np.cos(q), np.sin(q), 0]), slab(1.2, 1.2, 1), 'copper')
    return done(c)


def treehouse(s=1., yaw=24):
    """A hut on a platform round a thick trunk, with a railing, a ladder and the crown behind and above it."""
    c = canvas(56, 74, 36 if yaw > 0 else -34); c.tube([(0, 0, 0), (0, 22 * s, 0)], [3.8 * s, 2.8 * s], 'bark')
    for a in (0, 2.1, 4.2): c.tube([(0, 2, 0), (6.4 * s * np.cos(a), 0, 6.4 * s * np.sin(a))], [2 * s, .8], 'bark', new=False); c.tube([(0, 11 * s, 0), (8 * s * np.cos(a + .6), 16 * s, 8 * s * np.sin(a + .6))], [.9 * s], 'bark')
    c.hull((0, 17 * s, 0), drum(1.1, 10.4 * s, 14), 'bark')
    for a in np.arange(14) * 2 * np.pi / 14: c.tube([(9.8 * s * np.cos(a), 17 * s, 9.8 * s * np.sin(a)), (9.8 * s * np.cos(a), 20.6 * s, 9.8 * s * np.sin(a))], [.4], 'bark', new=False)
    c.hull((0, 21.6 * s, 0), slab(5 * s, 4 * s, 4.8 * s), 'wall'); c.hull((0, 28 * s, 0), [(rot('y', 45) @ np.array(n), d) for n, d in drum(3.8 * s, 6.8 * s, 4, .4)], 'green'); c.hull((1.8 * s, 21.6 * s, 4.9 * s), slab(1.3 * s, 1.4 * s, .3), 'lamp'); c.hull((-2 * s, 20.6 * s, 4.9 * s), slab(1.2 * s, 2.6 * s, .3), 'bark'); c.hull((5.1 * s, 21.6 * s, 0), slab(.3, 1.4 * s, 1.3 * s), 'lamp')
    for x in (-1.2, 1.2): c.tube([(x - 5 * s, 0, 9.6 * s), (x - 5 * s, 17 * s, 9.2 * s)], [.35], 'bark')
    for y in range(2, int(17 * s), 2): c.tube([(-1.2 - 5 * s, y, 9.6 * s), (1.2 - 5 * s, y, 9.6 * s)], [.3], 'bark', new=False)
    crown(c, (-1 * s, 35 * s, -8 * s), 12 * s, 9 * s, 'leaf', int(s * 50), 16); return done(c)


def chapel():
    """A ruin: one half of the roof is gone, the tower still stands."""
    c = canvas(62, 74, -38); c.hull((2, .8, 0), slab(12, 1, 8), 'stone'); c.hull((3, 7.6, 0), slab(9.6, 7, 6), 'stone'); c.hull((6.6, 14.6, 0), slab(5, 1.2, 4.6), 'black'); flat.roof(c, -2, 14.6, 0, 4.6, 7.2, 7, 'slate')
    for z in (-6, 6):
        for x in (4, 9.6): c.hull((x, 6, z * 1.1), slab(1, 6, 1), 'stone')
    c.hull((11.6, 15.6, -2), slab(1, 3, 3.4), 'stone'); c.hull((-10, 12, 0), slab(4.8, 12, 4.8), 'stone'); c.hull((-10, 23.4, 0), slab(5.6, .9, 5.6), 'stone'); c.hull((-10, 31, 0), [(rot('y', 45) @ np.array(n), d) for n, d in drum(7, 7.2, 4, .2)], 'slate')
    for x in (1.4, 6.8): c.hull((x, 7.6, 6), slab(1.1, 3, .4, .8), 'teal')
    c.hull((-10, 17, 4.9), slab(1.3, 2.4, .4, .8), 'teal'); c.hull((-10, 4, 4.9), slab(1.9, 3.4, .4, 1), 'black'); c.hull((-14.9, 17, 0), slab(.4, 2.4, 1.3, .8), 'teal'); c.tube([(-10, 38, 0), (-10, 43.6, 0)], [.55], 'brass'); c.tube([(-12, 41.4, 0), (-8, 41.4, 0)], [.55], 'brass'); return done(c)


def windows(c, r, w, h, d, low=3, gap=4., share=.55):
    """Lit ones on the two walls that one sees."""
    for y in np.arange(low, h - 1.4, gap):
        for x in np.arange(-w + 1.9, w - 1, 3.1): c.hull((x, y, d), slab(.8, 1.05, .25), 'lamp' if r.random() < share else 'slate', new=False)
        for z in np.arange(-d + 1.9, d - 1, 3.1): c.hull((w, y, z), slab(.25, 1.05, .8), 'lamp' if r.random() < share * .8 else 'slate', new=False)


def block(seed, h, top='slate', sign=None):
    """A house of the big town: a wide foot, ledges, sometimes a smaller upper part, and on its roof a tank, a hut or a mast."""
    r = np.random.default_rng(seed); w, d = 5.6 + seed % 3, 5.8; c = canvas(44, h * 2 + 44, 40); step = h > 12 and seed % 2 == 0; H = 2 * h; low = H * .62 if step else H
    c.hull((0, .9, 0), slab(w + .7, 1, d + .7), 'ledge'); c.hull((0, low / 2, 0), slab(w, low / 2, d), 'night'); c.hull((0, low, 0), slab(w + .8, .8, d + .8), 'ledge'); windows(c, r, w, low, d)
    if step: q = .72; c.hull((0, (H + low) / 2, 0), slab(w * q, (H - low) / 2, d * q), 'night'); c.hull((0, H, 0), slab(w * q + .7, .8, d * q + .7), 'ledge'); windows(c, r, w * q, H, d * q, low + 3)
    else: q = 1.
    if seed % 3 == 0: flat.roof(c, 0, H + .6, 0, w * q + .9, d * q + .9, 6, top)
    elif seed % 3 == 1: c.hull((-w * .3, H + 3, -1), slab(2.4, 2.6, 2.2), top); c.tube([(w * .4, H, -2), (w * .4, H + 11, -2)], [.45], 'iron'); c.blob((w * .4, H + 11, -2), 1, 'pink')
    else:
        for x, z in ((-1.6, 1.6), (1.6, 1.6), (1.6, -1.6), (-1.6, -1.6)): c.tube([(x, H, z), (x, H + 3, z)], [.35], 'iron')
        c.hull((0, H + 5.4, 0), drum(2.6, 2.7, 10), 'bark'); c.hull((0, H + 9, 0), drum(1.2, 3.1, 10, .3), 'slate')
    if sign: c.hull((w + 1, low * .62, d - 1), slab(1, low * .28, 2), sign); c.hull((-.5, low * .8, d + .5), slab(w * .6, 1.5, .5), sign); c.hull((-.5, 4.6, d + 1), slab(w * .8, .4, 1.3), sign)
    return done(c)


def tower():
    """Midnight Tower. The place of the last fight is its roof."""
    c = canvas(72, 108, 40); r = np.random.default_rng(2); c.hull((0, 1.4, 0), slab(14, 1.6, 13), 'ledge'); c.hull((0, 5, 0), slab(11.6, 5, 10.8), 'slate'); c.hull((0, 24, 0), slab(8.4, 24, 8.4), 'night')
    for x, z in ((-8.4, 8.4), (8.4, 8.4), (8.4, -8.4)): c.hull((x, 24, z), slab(1.1, 24, 1.1), 'ledge')
    for y in (10, 27, 47): c.hull((0, y, 0), slab(9.6, 1, 9.6), 'brass')
    c.hull((0, 49, 0), slab(11, 1.5, 11), 'brass')
    for x, z in ((-9.4, 9.4), (9.4, 9.4), (9.4, -9.4), (-9.4, -9.4)): c.hull((x, 53, z), slab(1.2, 3.2, 1.2), 'slate'); c.hull((x, 58, z), drum(2.2, 2, 8, .2), 'green')
    face = lambda at, turn, m, k, t: c.hull(at, [(turn @ np.array(n), d) for n, d in disc(t, k, 20)], m)
    for at, out, turn in ((np.array([0, 37, 8.4]), np.array([0, 0, 1.]), rot('y', -90)), (np.array([8.4, 37, 0]), np.array([1., 0, 0]), np.eye(3))):
        face(at, turn, 'brass', 7.4, .9); face(at + out * .8, turn, 'moon', 6, .6); c.tube([at + out * 2, at + out * 2 + (0, 4.6, 0)], [.6], 'black'); c.tube([at + out * 2, at + out * 2 + (0, 3, 0) + (np.array([-1.6, 0, 0]) if out[2] else np.array([0, 0, -1.6]))], [.7], 'black')
    for x, z in ((-4.4, 4.4), (4.4, 4.4), (4.4, -4.4), (-4.4, -4.4)): c.tube([(x, 50, z), (x, 61, z)], [1], 'slate')
    c.blob((0, 56, 0), (2.8, 3, 2.8), 'brass'); c.hull((0, 61.4, 0), slab(6.4, .8, 6.4), 'slate'); c.hull((0, 66, 0), drum(4.4, 8.2, 8, .4), 'green')
    for lo, hi in ((13, 26),): windows(c, r, 8.4, hi, 8.4, lo, 4.6, .7)
    c.hull((0, 4.4, 10.9), slab(2.2, 3.8, .4, 1), 'lamp'); return done(c)
