"""Paints the place of the forty-sixth act: python3 art/scene_sock.py [layer]

rug      a steppe of wool as high as corn, and far away a single shoe stands in it like a castle. _edge_far: where the wool ends, with fringes, and a red thread leads on (the red thread is one of the cloth)"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *

low.SCRIPT = 'scene_sock.py'
low.SEA = low.SEA | {'wool': (R('2c1848', '50306c', '8054a0', 'b48ccc', 'e4c8f0'), .05, .07), 'wooll': (R('5c3c14', 'a07830', 'd8b064', 'f8e0a4'), .05, .07), 'woolt': (R('143c4c', '247080', '50a8ac', 'a4e0d4'), .05, .07)}


def tufts(img, y, h, a, b, step, seed, sway=2.):
    """A row of wool: standing threads side by side, dark below and light at the tips."""
    r = np.random.default_rng(seed)
    for x in np.arange(-6, W + 6, step):
        l = h * r.uniform(.72, 1.18); t = clamp((y - YY) / l); u = XX - x - sway * r.uniform(-1, 1.4) * t ** 2; w = step * .56 * (1 - .45 * t); m = (np.abs(u) < w) & (YY < y) & (YY > y - l); img[m] = (C(a) * (1 - t[..., None]) + C(b) * t[..., None])[m] * r.uniform(.9, 1.1); img[m & (u > w * .4)] *= .74


def castle(img, x, y, k):
    """A child's shoe: towers are its laces, the opening is the yard, and there is a flag on it."""
    u, v = (XX - x) / k, (YY - y) / k; o = lambda g: ((u > -44 - g) & (u < 4 + g) & (v > -64 - g + .10 * (u + 44)) & (v < g)) | (np.hypot((u - 8) / (42 + g), (v + 2) / (34 + g)) < 1) & (v < g) | (u > 0) & (u < 34 + g) & (v < 0) & (v > -60 - g + .9 * u); K = C; img[o(2)] = K('1c1230'); m = o(0); img[m] = ramp(clamp(.95 + v / 90 - u / 190), [(0, '183848'), (.5, '3c7480'), (1, '8cc4bc')])[m]
    img[m & (np.hypot((u - 26) / 26, (v + 2) / 26) < 1)] = K('d8ccd8'); img[(np.abs(u + 20) < 25) & (np.abs(v + 60 - .10 * (u + 44)) < 3)] = K('e8d8c0'); img[(np.abs(u - 2) < 48) & (np.abs(v + 3) < 3.4)] = K('f0e4d8'); [img.__setitem__(np.hypot(u - a, v + b) < 3, K('1c1230')) for a, b in ((3, 51), (12, 43), (21, 35))]; [img.__setitem__((np.abs(v + b + .4 * (u - a)) < 1.6) & (np.abs(u - a) < 10), K('f4ecf0')) for a, b in ((3, 51), (12, 43), (21, 35))]
    [(img.__setitem__(np.hypot((u - a) / 3.4, (v - b) / 5) < 1, K('1c1230')), img.__setitem__(np.hypot((u - a) / 2.4, (v - b) / 4) < 1, K('fcd070'))) for a, b in ((-32, -40), (-18, -40), (-32, -22), (-18, -22))]; img[(np.abs(u + 36) < 1.2) & (v < -62) & (v > -96)] = K('241834'); q = (u > -36) & (u < -12) & (v > -95 + .12 * (u + 36)) & (v < -80 - .10 * (u + 36)); img[q] = K('e8bc54'); glow(img, x - 24 * k, y - 32 * k, 40 * k, 'ffd078', .2)


def far_rug(edge=False):
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 11); img[:] = ramp(clamp(YY / 190 + .18 * (n - .5)), [(0, '34304c'), (.55, '6c6480'), (1, 'c0a4a8')]); glow(img, 520, 170, 260, 'fcd8b0', .44)
    # the kitchen far away: a cupboard with drawers like cliffs, and the legs of a chair
    q = quad(556, 0, 700, 170); img[q] = ramp(clamp(.8 - (XX - 556) / 260 + .06 * np.sin(YY * .5 + 2 * np.sin(XX * .05))), [(0, '403850'), (1, '8c7888')])[q]
    for y in (10, 62, 114): box(img, 566, y, 690, y + 44, '3c344c'); box(img, 568, y + 2, 688, y + 42, '7c6c80'); box(img, 568, y + 2, 688, y + 4, 'b8a0a8'); img[el(628, y + 24, 12, 4)] = C('3c344c'); img[el(628, y + 23, 10, 3)] = C('e0bc80')
    for x in (150, 196, 262): box(img, x, 0, x + 11, 178, '3c344c'); box(img, x + 1.6, 0, x + 8, 178, '74647c')
    box(img, 140, 30, 282, 42, '3c344c'); box(img, 140, 31, 282, 39, '84728c')
    tufts(img, 184, 22, '4c3c68', '9484a8', 5, 1); castle(img, 372, 180, 1.2 if not edge else .9); q = YY > 178; img[q] = ramp(clamp(.2 + .3 * n), [(0, '34205c'), (1, '7c549c')])[q]; tufts(img, 196, 22, '442c64', '9068ac', 6, 2)
    if edge:
        # the wool ends, fringes hang over, boards begin, and a red thread goes on
        q = (XX > 392 + (YY - 170) * .5) & (YY > 170); img[q] = ramp(clamp(.4 + .3 * n + (YY - 170) / 120), [(0, '4c3840'), (1, 'bc9478')])[q]; [img.__setitem__(q & (np.abs(YY - y) < .9), C('34243c')) for y in (178, 190, 206)]
        for y in np.arange(171, 216, 5): x = 392 + (y - 170) * .5; m = (np.abs(YY - y - 1.6 * np.sin(XX * .3 + y)) < 1.7) & (XX > x) & (XX < x + 20 + .5 * (y - 170)); img[m] = C('dcb0e8')
    tufts(img, 212, 24, '34205c', '8054a0', 8, 3, 3.); finish(img, 'rug', .50, .10)


# ---------------------------------------------------------------- what stands there

def stalks(seed=1):
    """Threads as high as corn, some of them loops."""
    def paint(c):
        r = np.random.default_rng(seed)
        for i in range(9): x = -22 + 5.6 * i; h = r.uniform(34, 56); b = r.uniform(-7, 9); z = r.uniform(-6, 8); m = 'woolt' if (i + seed) % 5 == 0 else 'wooll' if (i + seed) % 7 == 0 else 'wool'; c.tube([(x, 0, z), (x + b * .2, h * .5, z), (x + b, h, z)] + ([(x + b + 7, h + 3, z), (x + b + 9, h - 9, z)] if i % 3 == 1 else []), [4, 3.8, 3] + ([2.6, 2] if i % 3 == 1 else []), m)
    return 78, 78, 36, 12, paint, None


def saddlepost(seed=1):
    """A post to tie big Hoppers to: a match, a rope and a trough that is a cap."""
    def paint(c): c.tube([(-8, 0, 0), (-8, 34, 0)], [3], 'mwood'); c.tube([(14, 0, 0), (14, 34, 0)], [3], 'mwood'); c.tube([(-14, 30, 0), (20, 30, 0)], [2.8], 'mwood'); c.tube([(2, 30, 3), (1, 18, 5), (6, 12, 5), (9, 19, 5), (3, 24, 5)], [1.5], 'woolt'); c.hull((4, 5, 12), drum(5, 13, 22, 15), 'mtin')
    return 60, 58, 28, 12, paint, None


def cornfluff(seed=1):
    def paint(c): [c.blob(q, r, 'wool') for q, r in (((-9, 10, 0), 12), ((9, 9, 3), 11), ((0, 19, -2), 11))]; [c.tube([(x, y, 9), (x + 5, y + 5, 11), (x + 9, y, 9)], [1.4], 'wooll') for x, y in ((-14, 12), (0, 20), (6, 8))]
    return 62, 46, 30, 12, paint, None


low.PLACES |= {'rug': ('98849c', 'd8b0ac', '1c1430', '6c4c80', [(stalks, 8, 1.2, 1), (cornfluff, 176, .74, 1), (saddlepost, 604, .82, 1), (stalks, 716, 1.35, 2)])}


def wool(g):
    """The pattern of the rug: wide bands, every thread a small stitch."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); s = 1 + d * .05; row = np.floor(d / (1.6 + d * .030)); u = (xx - g['w'] / 2) / s; st = np.abs(((u + 1.6 * (row % 2)) % 3.2) - 1.6); img = g['pick'](.40 + .18 * (st < 1.1) + .16 * (g['fine'] - .5) + .14 * (g['mid_'] - .5) + .18 * g['pool'], '2c1c48', '442c64', '5c4080', '7c5c9c', 'a88cbc')
    for a, b, c in ((22, 29, 'b89454'), (34, 36, '3c7c84'), (62, 74, '3c7c84'), (80, 83, 'b89454')): m = (d > a) & (d < b) & (st < 1.2); img[m] = img[m] * .45 + C(c) * .55
    return img


low.FLOORS |= dict(rug=wool); q0 = ('1c1430', '44285c', '7c5498'); low.FRONTS |= dict(rug=lambda s, r, a, b: [s.heap(x, 212, 104, 38, [(0, q0[0]), (.55, q0[1]), (1, q0[2])], int(x)) for x in (0, 720)]); low.NEAR |= dict(rug=q0[:2]); low.RAYS |= dict(rug=('ffe0c0', 500, 4, 80, 5))
sp.ALL = ALL = ('rug',); sp.SHADE = dict(rug='1c1430'); sp.MORE = dict(rug={'edge': True}); sp.far_rug = far_rug


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('rug') if t == 'far' else ground('rug') if t == 'ground' else getattr(low, t)('rug')
