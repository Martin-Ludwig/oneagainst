"""The Agreeable: the second ship. She is larger than the Tiebreaker, white as cream, and has not got a single corner.

She agrees with everybody and leans towards whoever is speaking. All that the Tiebreaker has she has as well, only round:
a round room on the roof, a horn, a chimney, a ramp. python3 art/agreeable.py <file.png> shows her beside her sister."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import ship
from clock import disc, drum
from raster import Canvas, bezier, hexc, rot, slab

R = lambda *c: [hexc(x) for x in c]
MATS = ship.MATS | {
    'milk':  (R('847894', 'b0a0b0', 'd8c8c8', 'f4e6d4', 'fffaf0'), .5, -.02), 'milk2': (R('7c7090', 'a898a8', 'd0c0c0', 'ecdccc', 'fff4e4'), .5, -.02),
    'satin': (R('3c7480', '64a0a4', '90c4bc', 'c0e4d4', 'f0fcf0'), .4, -.02), 'satin2': (R('346874', '5c949c', '84b8b4', 'b4dacc', 'e4f8ea'), .4, -.04), 'honey': (R('8c5c3c', 'c08c50', 'e4b870', 'fce09c', 'fffae0'), .6, .04),
    'peach': (R('a87870', 'd0a08c', 'ecc4a4', 'fce0c0', 'fff6e4'), .3, .06), 'pane': (R('24506c', '3c7c98', '64acb8', 'a4dcd4', 'f0fff8'), .8, -.10), 'glowing': (R('e8a858', 'f8c878', 'ffe4a0', 'fff4cc'), 'glow'),
    'halo':  (R('8cdccc', 'c0f4e0', 'f0fff4', 'ffffff'), 'glow'), 'under': (R('5c5470', '847890', 'aca0ac', 'd0c4c4'), .1, .04), 'bush': (R('4c7c64', '78a87c', 'a4cc94', 'd4ecb4'), .1, .05), 'bloom': (R('c8c0d8', 'f0ecf4', 'ffffff'), .1, .1)}
SIZE = W, H, OX, OY = 430, 232, 206, 16


# ---- her body, a soft thing with more in the middle than at the ends: how high, how deep and how far up its middle is at every x
KEY = np.array([[-150, 6, 6, 84], [-146, 20, 19, 83], [-136, 34, 32, 81], [-118, 47, 43, 79], [-90, 57, 51, 78], [-50, 62, 55, 78], [0, 63, 56, 78], [50, 61, 55, 77], [90, 54, 50, 75], [120, 44, 42, 72], [142, 32, 32, 70], [156, 19, 19, 68], [162, 6, 6, 67]], float)
from scipy.interpolate import PchipInterpolator
FIT = [PchipInterpolator(KEY[:, 0], KEY[:, k]) for k in (1, 2, 3)]; N = 2.35


XS, AS = np.linspace(-150, 162, 313), np.linspace(-89, 89, 179)


def body():
    """Her skin as a grid of points and the ways out of it."""
    h, d, m = (f(XS)[:, None] for f in FIT); t = np.radians(AS)[None]; e = 2 / N; s, c = np.sin(t), np.cos(t)
    P = np.stack([np.repeat(XS[:, None], len(AS), 1), m + h * np.sign(s) * abs(s) ** e, d * abs(c) ** e], -1); n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9); mid = np.concatenate([XS[:, None] * .96, m, 0 * m], 1)[:, None]; n[((P - mid) * n).sum(-1) < 0] *= -1; return P, n


SKIN, OUT = body()


def on(x, a, off=0.):
    """A point of her skin and the way out of it. a: 90 is the roof, 0 the side one sees, -90 the keel."""
    u, v = np.clip(x + 150, 0, 311.99), np.clip(a + 89, 0, 177.99); i, j = int(u), int(v); f, g = u - i, v - j; mix = lambda A: (A[i, j] * (1 - f) + A[i + 1, j] * f) * (1 - g) + (A[i, j + 1] * (1 - f) + A[i + 1, j + 1] * f) * g; n = mix(OUT); n = n / np.linalg.norm(n); return mix(SKIN) + n * off, n


def height(x, y):
    """The angle at which her side is as high as y."""
    return float(np.interp(y, SKIN[int(np.clip(round(x + 150), 0, 312)), :, 1], AS))


def band(c, x0, x1, a0, a1, mat, off=0., nx=4., na=5.):
    X = np.linspace(x0, x1, max(int((x1 - x0) / nx), 1) + 1); A = np.linspace(a0, a1, max(int(abs(a1 - a0) / na), 1) + 1); P = [[on(x, a, off)[0] for a in A] for x in X]; c.new()
    for i in range(len(X) - 1):
        for j in range(len(A) - 1): c.poly([P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]], mat, normal=on((X[i] + X[i + 1]) / 2, (A[j] + A[j + 1]) / 2)[1], new=False)


def seam(c, pts, tone, gap=0., near=.85):
    """A line of single pixels through points (x, a) of her skin."""
    P = np.array([on(x, a, .2)[0] for x, a in pts])
    for p, q in zip(P, P[1:]):
        n = max(int(np.linalg.norm(q - p) / (gap or .5)), 1)
        for t in (np.arange(n) + .5) / n if gap else np.linspace(0, 1, n + 1): c.mark(p + (q - p) * t, tone, near)


def dent(c, at, deep, lip, held=False):
    """A shallow place under the keel, as if somebody had once held the ship in one hand. Both ships have it, and nobody has ever said a word about it.
    at(u, v) is a point just above the skin, u along the ship and v up. deep and lip: the colors of its hollow and of the light on its lower edge. held: a tone clearer, for the one picture in which it may be found."""
    if held: deep = '%02x%02x%02x' % tuple(int(int(deep[i:i + 2], 16) * .74) for i in (0, 2, 4)); lip = '%02x%02x%02x' % tuple(int(255 - (255 - int(lip[i:i + 2], 16)) * .55) for i in (0, 2, 4))
    def hand(u, v): return ((u + 1) / 6.6) ** 2 + ((v + 1.6) / 3.9) ** 2 < 1 or any(abs(u - (-5.8 + 3.4 * i)) < 1.2 and -1 < v < (5, 6.6, 6.2, 4.4)[i] for i in range(4)) or abs((u - 6.4) * .7 - (v - .8) * .7) < 1.3 and 4 < u < 9.4
    for u in np.arange(-10, 11, .5):
        for v in np.arange(-8, 9, .5): hand(u, v) and c.dot(at(u, v), 1, 1, hexc(deep)) or not hand(u, v) and hand(u, v + 1) and c.dot(at(u, v), 1, 1, hexc(lip))


def bow(cx, cy, rx, ry, a, b, n=9): return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in np.linspace(np.radians(a), np.radians(b), n)]


ROUND = bow(.45, .5, .45, .5, 60, 420, 17)
HAND = dict(A=(1.2, [[(0, 0), (.55, 1.8), (1.1, 0)], [(.18, .62), (.92, .66)]]), g=(1., [ROUND, [(.92, 1.)] + bow(.5, -.32, .42, .36, 0, -170)]), r=(.66, [[(0, 1), (.02, 0)], bow(.36, .5, .34, .48, 160, 55, 6)]), e=(.95, [[(.04, .5), (.88, .56)] + bow(.45, .5, .45, .5, 10, 315, 13)]),
    a=(1., [ROUND, [(.92, 1.), (.9, .2), (1.02, 0)]]), b=(1., [[(0, 1.8), (.02, .5)], ROUND]), l=(.4, [[(.04, 1.8), (.04, .24), (.26, 0)]]))


def lettering(c, line, x, y, size, back=False):
    """Her name, written by hand in one soft line, and not a single letter pushes in front of the others."""
    x0, x1 = x, x + sum(HAND[ch][0] + .34 for ch in line) * size
    for ch in line:
        w, strokes = HAND[ch]
        for st in strokes:
            for (a, b), (d, e) in zip(st, st[1:]):
                for t in np.linspace(0, 1, 14):
                    X, Y = x + (a + (d - a) * t) * size, y + (b + (e - b) * t) * size; X = x0 + x1 - X if back else X; p = on(X, height(X, Y), .4)[0]; c.dot(p, 2, 2, hexc('c08c50'))
        x += (w + .34) * size


def agreeable(yaw=-14, lean=0., open_=True, legs=True, eyes=.45, warm=True, sign=True, mirror=False, held=False):
    """Her from the side, her nose on the right. lean: she bends towards somebody, in degrees. eyes: how far the blinds of her bridge are down. mirror: her name for a picture that is turned round afterwards."""
    c = Canvas(W, H, OX, OY, yaw=yaw, pitch=8); c.world = rot('z', lean) if lean else np.eye(3); lit = 'glowing' if warm else 'pane'; g = np.random.default_rng(4)
    if legs:                                                                                                                     # four feet, and each one stands on a cushion
        for x in (-78, 74):
            for z in (-24, 30): c.tube([(x, 26, z * .8), (x + 2, 8, z)], [6, 4.4], 'milk2'); c.blob((x + 2, 4.4, z + 2), (15, 4.6, 11), 'satin'); [c.mark((x + 2 + 12 * np.cos(a), 5, z + 2 + 9.4 * np.sin(a)), -2) for a in np.linspace(.1, 3, 9)]
    band(c, -150, 162, -89, 89, 'milk', nx=5, na=5)
    # the skin: long joints that bend with her, and small buttons of brass where they meet
    long_ = (52, 33, -33)
    for a in long_: seam(c, [(x, a * (1 - .10 * (x / 156) ** 4)) for x in np.arange(-140, 153, 4)], -1); seam(c, [(x, a * (1 - .10 * (x / 156) ** 4) - 1.6) for x in np.arange(-136, 150, 4)], 1)
    for i, x in enumerate(range(-128, 112, 24)):
        s = [(x + 5 * np.sin(np.radians(a)) + 3, a) for a in np.arange(33, 90, 6)]; seam(c, s, -1); seam(c, [(q + 1.6, a) for q, a in s], 1); s = [(x + 10 - 4 * np.sin(np.radians(a)), a) for a in np.arange(-88, -32, 6)]; seam(c, s, -1)
        for a in (52, 33, -33): p, n = on(x + 5 * np.sin(np.radians(a)) + (3 if a > 0 else 12), a, .5); c.blob(p, 1.5, 'honey')
    band(c, -146, 158, -89, -60, 'under', .3)
    # a belt all around her, padded like a sofa, for whoever might bump into her
    for i, x in enumerate(np.arange(-138, 146, 9.4)):
        if 38 < x < 90: continue                                                                                                     # the door stands there
        P = [on(q, -20 - 2 * abs(q / 150) ** 3, 1.4)[0] for q in (x, x + 3, x + 6.4, x + 9)]; c.tube(P, [3.6, 5.4, 5.4, 3.6], ('satin', 'satin2')[i % 2], new=True); p, n = on(x + 9.4, -20 - 2 * abs(x / 150) ** 3, 4.4); c.blob(p, 1.3, 'honey')
    # her bridge: a bubble of glass with bent bars, and blinds that make her look a little sleepy
    band(c, 112, 158, -8, 74, 'pane', 1.2, 3, 4)
    for a in (74, 48, 20, -8): c.tube([on(x, a, 1.8)[0] for x in np.arange(112, 160, 4)], [1.2], 'honey')
    for x in (112, 128, 143): c.tube([on(x, a, 1.8)[0] for a in np.arange(-8, 75, 5)], [1.3], 'honey')
    low_ = 74 - 82 * eyes
    for x0, x1 in ((114, 126.6), (129.6, 141.6)):
        band(c, x0, x1, low_, 72, 'peach', 2.2, 3, 5); [seam(c, [(x0 + 1, a), (x1 - 1, a)], -1) for a in np.arange(low_ + 5, 72, 7)]; P = [on(x, low_ - 2 * np.sin(np.pi * (x - x0) / (x1 - x0)), 3)[0] for x in np.linspace(x0, x1, 9)]; c.tube(P, [1.7], 'honey')
        for x in np.linspace(x0 + 2, x1 - 2, 3): p, n = on(x, low_ - 4, 3); q, _ = on(x + 1.6, low_ - 10, 4); c.tube([p, q], [.7, .4], 'honey')                                        # the tassels of the blinds
    for x, a in ((118, 14), (133, 12)): [c.mark(on(x + i, a + 4 * i, 1.6)[0], hexc('ffffff')) for i in np.arange(0, 3, .4)]
    # her windows: all of the same size, each with the same curtains and the same flower
    for i, x in enumerate((-110, -74, -38, -2)):
        a = height(x, 82); p, n = on(x, a); T = rot('y', np.degrees(np.arctan2(n[0], n[2]))); q = lambda u, v, w=0.: p + T @ np.array([u, v, w], float)
        c.hull(q(0, 0, .8), [((0, 0, s), .9) for s in (-1, 1)] + [((np.cos(b), np.sin(b), 0), 14) for b in np.arange(28) * np.pi / 14], 'honey', R=T); c.hull(q(0, 0, 1.8), [((0, 0, s), .7) for s in (-1, 1)] + [((np.cos(b), np.sin(b), 0), 12) for b in np.arange(28) * np.pi / 14], lit, R=T)
        for s in (-1, 1): c.tube([q(s * 5, 11, 3), q(s * 9, 6, 3), q(s * 10.6, -1, 3), q(s * 9, -7, 3)], [1.6, 2.4, 1.6, 2.6], 'satin', new=True); c.blob(q(s * 10.4, -1.4, 4), 1.4, 'honey')
        c.blob(q(0, -7, 3.4), (2.2, 2.8, 1.6), 'peach'); c.tube([q(0, -5, 3.4), q(.4, .6, 3.6)], [.6], 'bush'); [c.blob(q(.4 + 2.2 * np.cos(b), 2.4 + 2.2 * np.sin(b), 4), 1.5, 'bloom', new=False) for b in np.arange(5) * 1.257]; c.blob(q(.4, 2.4, 5), 1.1, 'honey')
        c.tube([q(u, -17, 3.4) for u in np.linspace(-12, 12, 9)], [2.4], 'milk2', new=True)
        for j in range(8): u = -10.6 + 3 * j; c.blob(q(u, -14.4, 4.2), (2.4, 2, 1.8), 'bush', new=j % 3 == 0); j % 2 or c.blob(q(u + .6, -12.8, 5.2), 1.4, 'bloom')
    # the door is as round as a coin, its step is a carpet, and somebody has lit the lamps already
    X = 68; a = height(X, 57); p, n = on(X, a); T = rot('y', np.degrees(np.arctan2(n[0], n[2]))); q = lambda u, v, w=0.: p + T @ np.array([u, v, w], float); ring_ = lambda r, w, m: c.hull(q(0, 0, w), [((0, 0, s), .9) for s in (-1, 1)] + [((np.cos(b), np.sin(b), 0), r) for b in np.arange(36) * np.pi / 18], m, R=T)
    ring_(29, 2.4, 'honey'); ring_(26.6, 3.4, lit if open_ else 'milk2')
    if open_:
        for s, k in ((-1, 1), (1, 1)): c.tube([q(s * 6, 25, 3), q(s * 16, 14, 3), q(s * 21, -2, 3), q(s * 18, -17, 3)], [2, 5, 3.4, 4.6], 'satin', new=True); c.tube([q(s * 15.4, -2, 5.6), q(s * 24, -3, 5)], [1.3], 'honey')
        c.tube([q(0, 24, 4), q(0, 17, 4)], [.6], 'honey'); c.blob(q(0, 14, 4), (4, 3.4, 3), 'milk'); c.blob(q(0, 11.6, 4), 2, 'bloom')                              # a lamp in the hall
        c.blob(q(-7, -18, 5), (5, 4.4, 3), 'peach'); c.blob(q(-7, -11, 4), (5, 6, 2.4), 'peach'); c.blob(q(-7, -17, 7), (4.4, 2.6, 2), 'milk')                         # and an armchair that waits
    else: ring_(8, 3, 'pane'); [c.tube([q(9 * np.cos(b), 9 * np.sin(b), 3), q(24 * np.cos(b), 24 * np.sin(b), 2.6)], [.6], 'milk') for b in np.arange(8) * .785]; c.blob(q(19, -2, 4), 2, 'honey')
    if open_ and legs:
        f, e = q(0, -24, 2), np.array([X + 4, 2, 92.]); n_ = 14
        for i in range(n_):
            t0, t1 = i / n_, (i + 1) / n_; P = [f + (e - f) * t - (0, 3 * np.sin(np.pi * t), 0) for t in (t0, t1)]; wd = [15 + 3 * t for t in (t0, t1)]; c.poly([P[0] - (wd[0], 0, 0), P[0] + (wd[0], 0, 0), P[1] + (wd[1], 0, 0), P[1] - (wd[1], 0, 0)], ('satin', 'satin2')[i % 2], normal=(.1, .85, .5), new=i == 0)
            for s in (-1, 1): c.blob(P[1] + (s * wd[1], .6, 0), 1.7, 'honey', new=False)
        [c.tube([e + (x, .4, 0), e + (x, -.6, 4)], [.8], 'honey') for x in np.arange(-17, 18, 3.4)]
        for s in (-1, 1): m = f + (e - f) * .9 + (s * 24, 0, 0); c.hull(m, drum(1.4, 5, 14), 'milk2'); c.tube([m, m + (0, 20, 0)], [1.2], 'honey'); c.blob(m + (0, 24, 0), (4.4, 5, 4.4), 'glowing'); c.blob(m + (0, 28.6, 0), (3.4, 1.4, 3.4), 'honey')
    # the round room on the roof, like the one of her sister, with a roof like a beaten egg white
    m = np.array([-34, 138., 0]); c.blob(m + (0, -3, 0), (50, 7, 40), 'milk2'); c.hull(m + (0, 6, 0), drum(7, 40, 36), lit)
    for b in np.arange(-90, 91, 18): d = np.array([np.sin(np.radians(b)), 0, np.cos(np.radians(b))]); c.tube([m + d * 41 + (0, -2, 0), m + d * 41 + (0, 14, 0)], [1.8], 'honey', new=True)
    for i, (y, r) in enumerate(((16, 45), (24, 38), (31, 29), (37, 19), (42, 9))): c.tube([m + (r * np.cos(b), y + 1.2 * np.sin(b * 3 + i), r * .86 * np.sin(b)) for b in np.linspace(0, 6.283, 37)], [6.4 - .5 * i], ('milk', 'milk2')[i % 2], new=True); c.hull(m + (0, y, 0), drum(3, r, 28), 'milk')
    c.tube([m + (0, 44, 0), m + (3, 50, 0), m + (0, 54, 0)], [3.4, 2, .8], 'milk'); [c.blob(m + np.array([46 * np.sin(b), 12.4, 40 * np.cos(b)]), 2.3, 'satin') for b in np.linspace(-1.5, 1.5, 13)]
    # her horn is a flower that opens towards whoever speaks, and her chimney has a cosy on
    b = np.array([74, on(74, 89)[0][1] - 1, 0]); c.blob(b, (9, 3.4, 8), 'honey'); L = bezier([b, b + (0, 20, 0), b + (4, 30, 4), b + (18, 28, 10)], 11); c.tube(L, [2.6, 2.4, 3, 4.6], 'honey'); d = L[-1] - L[-2]; d /= np.linalg.norm(d); D = rot('y', -np.degrees(np.arctan2(d[2], d[0]))) @ rot('z', np.degrees(np.arcsin(d[1])))
    for i in range(7): t = i * .898; v = D @ np.array([0, np.sin(t), np.cos(t)]); c.tube([L[-1] + v * 3, L[-1] + d * 8 + v * 9, L[-1] + d * 11 + v * 14], [3.4, 5.4, 3], ('peach', 'milk')[i % 2], new=True)
    c.blob(L[-1] + d * 7, (4, 6, 6), 'honey', R=D)
    b = np.array([34, on(34, 89)[0][1] - 2, -4]); c.hull(b + (0, 9, 0), drum(10, 6.4, 20, 7), 'milk2'); [c.tube([b + (7.6 * np.cos(t), 4 + 4.4 * i, 7.6 * np.sin(t)) for t in np.linspace(0, 6.283, 21)], [2.4], ('satin', 'peach', 'satin')[i], new=True) for i in range(3)]; c.blob(b + (0, 19, 0), (9, 3, 9), 'honey'); c.blob(b + (0, 22, 0), (2.4, 2.2, 2.4), 'milk')
    # behind: no fin but an ear, and an engine that hums with a ring of light
    e = np.array([-146, 82, 0.]); [c.tube([e + (x, r * np.sin(t), r * np.cos(t)) for t in np.linspace(0, 6.283, 41)], [w], m, new=True) for x, r, w, m in ((2, 26, 5, 'milk2'), (-6, 22, 5.4, 'milk'), (-12, 17, 4, 'honey'))]; c.hull(e + (-11, 0, 0), disc(1.4, 15.6, 28), 'halo')
    for i in range(8): t = i * .785 + .2; v = np.array([0, np.sin(t), np.cos(t)]); c.tube([e + (-13, 0, 0) + v * 3, e + (-13.4, 0, 0) + v * 13], [1.2, 3], 'milk2')
    c.blob(e + (-14, 0, 0), (3, 4.4, 4.4), 'honey')
    for i, (x0, y0, w) in enumerate(((-118, 118, 9), (-124, 128, 8), (-131, 137, 6.4), (-139, 143, 4.6))): c.blob((x0, y0, 0), (w * 1.3, w, w * .7), ('milk', 'milk2')[i % 2], new=True, R=rot('z', -40))
    c.blob((-146, 146, 0), 3, 'glowing')
    if sign: lettering(c, 'Agreeable', -30, 104, 9, mirror)
    dent(c, lambda u, v: on(112 + u, height(112 + u, 43 + v), 1)[0], '74647f', 'c8b8c0', held)
    return c


def finish(c, ember=hexc('ffe8c0')): return c.finish(MATS, ember=ember, front=1)[0]


def tone(img, k): out = img.copy(); out[..., :3] = np.clip(img[..., :3] * np.array(k), 0, 255); return out


def beside(k=2, lean=4., eyes=.45):
    """Both of them on one lawn: the same people have built them, and nobody knows it yet."""
    a, b = finish(agreeable(lean=lean, eyes=eyes, mirror=True))[:, ::-1], ship.finish(ship.ship(ship.ALL, turn=0, name=True)); img = np.zeros((250, 700, 3), np.uint8); y = np.linspace(0, 1, 250)[:, None, None]; img[:] = (np.array(hexc('5c88b8')) * (1 - y) + np.array(hexc('e8c8a8')) * y); img[196:] = hexc('6c9468')
    for q, x, y0 in ((b, -8, 226 - 162), (a, 275, 232 - 216)): h, w = q.shape[:2]; w = min(w, 700 - max(x, 0)); m = q[:250 - y0, max(-x, 0):, 3] > 0; t = img[y0:y0 + h, max(x, 0):max(x, 0) + m.shape[1]]; m = m[:t.shape[0], :t.shape[1]]; t[m] = q[:t.shape[0], max(-x, 0):max(-x, 0) + t.shape[1], :3][m]
    return Image.fromarray(img).resize((700 * k, 250 * k), 0)


if __name__ == '__main__': beside().save(sys.argv[1] if len(sys.argv) > 1 else '/tmp/agreeable.png')
