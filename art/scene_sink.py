"""Paints the places of the forty-third act: python3 art/scene_sink.py [place] [layer]

plates   a grey sea in a sink, islands made of plates, foam as high as icebergs. _down_far: a column of water falls from above
whirl    the water turns round a dark drain, a brush drifts along with it. _low_far: the sea is running out"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *

low.SCRIPT = 'scene_sink.py'
low.SEA = low.SEA | {'china': (R('6c7c9c', 'a8b8d0', 'dce4f0', 'ffffff'), .9, .03), 'chinab': (R('1c2c58', '34549c', '6c8cd0', 'acc4f0'), .7, .03), 'foamw': (R('8c98c0', 'c0cce4', 'e8f0fc', 'ffffff'), .1, .08), 'lemon': (R('8c6410', 'd8a424', 'f8d85c', 'fff4b0'), .4, .04), 'spge': (R('8c5c1c', 'cc9430', 'f4c44c', 'fce488'), .03, .08), 'soapg': (R('44806c', '78b89c', 'b4e4c8', 'e8fcf0'), .8, .02)}


def plate(img, x, y, a, blue='5474b0', n=1, dim=1.):
    """An island: n plates in the water, seen from the side."""
    K = lambda q: C(q) * dim
    for i in range(n):
        y_ = y - 6 * i; a_ = a - 5 * i; img[el(x + 3 * (i % 2), y_, a_ + 1.6, a_ * .17 + 1.6) & (YY < y + 4)] = K('3c4868'); img[el(x + 3 * (i % 2), y_, a_, a_ * .17) & (YY < y + 4)] = K('98a4c4'); img[el(x + 3 * (i % 2), y_ - 2, a_, a_ * .16) & (YY < y + 3)] = K('dce4f0'); e = np.hypot((XX - x - 3 * (i % 2)) / a_, (YY - y_ + 2) / (a_ * .16)); img[(np.abs(e - .84) < .06) & (YY < y + 3)] = K(blue); img[(e < .62) & (YY < y + 3)] = K('b8c4dc'); img[(e < .55) & (YY < y + 3)] = K('ccd6e8')


def berg(img, x, y, w, h, seed=1, dim=1.):
    """Foam: many bubbles, one on the other, with light at the upper left."""
    r = np.random.default_rng(seed); K = lambda q: C(q) * dim; B = []
    for i in range(int(w * h / 38)): u = r.uniform(-1, 1); v = r.uniform(0, 1) * (1 - abs(u) ** 1.6); B.append((v, x + u * w / 2, y - v * h, r.uniform(4, 9) * (1 - .3 * v)))
    B.sort(reverse=True)
    for _, bx_, by, q in B: m = np.hypot(XX - bx_, YY - by) < q; m &= YY < y + 2; img[m] = K('8c9cc4'); img[m & (np.hypot(XX - bx_ + 1, YY - by + 1.4) < q - 1.4)] = K('ccd8ec'); img[m & (np.hypot(XX - bx_ + q * .3, YY - by + q * .4) < q * .45)] = K('f8fcff')


def steel(img, top, light=1.):
    """The wall of the sink, smooth and wet."""
    n = noise(H, W, 90, 5, 3); q = YY < top; img[q] = ramp(clamp(.15 + .35 * n + YY / 330), [(0, '262c4c'), (.5, '444c70'), (1, '747c9c')])[q] * light; m = q & (np.sin(XX * .021 + 1.4) > .90); img[m] += .05; [img.__setitem__(q & (np.abs(XX - x - 3 * np.sin(YY * .06 + x)) < 1) & (YY > y0) & (YY < y0 + 60), C('8c98b8') * light) for x, y0 in ((60, 30), (230, 60), (404, 20), (566, 70), (688, 40))]


def sea(img, top, c0='6c7898', c1='2c3454', swing=0.):
    q = YY > top; img[q] = ramp(clamp((YY - top) / 60), [(0, c0), (1, c1)])[q]
    for y in range(int(top) + 3, H, 5): img[q & (np.abs(YY - y - 1.4 * np.sin(XX / 15 + y * 1.3)) < .8) & (np.sin(XX * .045 + y * 2.3) > .25)] = C('a4b0cc') * (1 - (y - top) / 160)


def far_plates(down=False):
    img = np.zeros((H, W, 3)) + C('343c5c'); steel(img, 176); glow(img, 420, 120, 210, 'b8c4e4', .26)
    box(img, 0, 0, W, 16, '1c2040'); box(img, 0, 13, W, 17, '8c98b8')      # the edge of the sink, very far up
    # the tap
    for dx, c in ((0, '1c2040'), (2, '7480a4'), (6, 'b4c0d8')): w = 15 - dx; m = (np.abs(np.hypot((XX - 540) / 1., (YY - 34) / .8) - 46) < w * .7) & (YY < 34); img[m] = C(c); img[(np.abs(XX - 494) < w * .7) & (YY >= 34) & (YY < 62)] = C(c)
    img[(np.abs(XX - 494) < 12) & (np.abs(YY - 63) < 4)] = C('1c2040'); img[(np.abs(XX - 494) < 10) & (np.abs(YY - 63) < 2.6)] = C('d4dcec')
    sea(img, 170)
    for x, y, a, n, d in ((60, 176, 44, 3, .62), (330, 174, 30, 2, .56), (650, 178, 54, 4, .66)): plate(img, x, y, a, n=n, dim=d)
    berg(img, 196, 178, 76, 46, 2, .70); berg(img, 574, 184, 60, 34, 4, .78); berg(img, 700, 190, 80, 62, 8, .88)
    spoonboat(img, 268, 186, .56, '4c8448'); spoonboat(img, 612, 190, .7, '5c7c40', -1)
    plate(img, 128, 196, 78, n=2, dim=.86); berg(img, 30, 204, 90, 70, 6, .92); plate(img, 460, 200, 96, '4c8c8c', 1, .92)
    if down:
        q = (np.abs(XX - 494 - 2 * np.sin(YY * .2)) < 8 + YY * .035) & (YY > 64) & (YY < 200); img[q] = C('a4c0e4'); img[q & (np.sin((XX - 494) * .9 + np.sin(YY * .1)) > .3)] = C('f0f8ff'); berg(img, 494, 206, 170, 62, 11); glow(img, 494, 150, 120, 'e0ecff', .3)
    finish(img, 'plates', .45, .10)


def far_whirl(low_=False):
    img = np.zeros((H, W, 3)) + C('2c3454'); steel(img, 150, .86); glow(img, 340, 90, 200, '98a8d0', .24); box(img, 0, 0, W, 12, '161a34'); box(img, 0, 10, W, 13, '6c7898')
    # the pan that soaks, with the lighthouse of an old lady on it
    x, y = 176, 146; box(img, x - 58, y - 14, x + 58, y + 6, '14162a'); box(img, x - 56, y - 12, x + 56, y + 6, '343850'); box(img, x - 56, y - 12, x + 56, y - 9, '6c7490'); box(img, x - 128, y - 9, x - 56, y - 3, '4c3428'); box(img, x - 128, y - 9, x - 56, y - 7, '8c6448')
    box(img, x + 6, y - 46, x + 26, y - 12, '8c98b8'); box(img, x + 6, y - 46, x + 11, y - 12, 'dce4f0'); box(img, x + 6, y - 32, x + 26, y - 26, '3c5490'); img[el(x + 16, y - 46, 11, 9)] = C('6c7898'); img[el(x + 14, y - 48, 7, 5)] = C('c0ccdc')
    t = 158 if low_ else 150; sea(img, t, '606c90', '242c4c'); box(img, 0, t - 2, W, t, 'a4b0cc') if low_ else None
    # the drain: rings that run into it, seen from the side
    cx, cy = 430, 196
    for i, k in enumerate((250, 214, 180, 148, 118, 90, 64)): e = np.hypot((XX - cx) / k, (YY - cy) / (k * .26)); a = np.arctan2((YY - cy) / .26, XX - cx); m = (np.abs(e - 1 - .035 * np.sin(3 * a + i * 1.4)) < 4.4 / k * (1.2 + np.sin(a * 2 + i * 1.7))) & (YY > t); img[m] = C('b8c8e4') * (.62 + .06 * i)
    for k, c in ((52, '1c2444'), (42, '10142c'), (30, '070918')): img[el(cx, cy, k, k * .27) & (YY > t)] = C(c)
    # a brush drifts in the ring
    for x0, y0, x1, y1, w, c in ((236, 200, 306, 184, 4, '1c2040'), (238, 200, 304, 185, 2.6, 'c89c68'), (300, 187, 344, 178, 9, '1c3c5c'), (302, 186, 342, 178, 7, '5ca4c4')): q = clamp(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)); img[(np.hypot(XX - x0 - q * (x1 - x0), YY - y0 - q * (y1 - y0)) < w) & ((np.sin(XX * 1.4 + YY) > -.4) | (w < 5))] = C(c)
    plate(img, 676, 196, 66, n=3, dim=.84); berg(img, 604, 176, 50, 30, 5, .7); spoonboat(img, 556, 178, .54, '3c7450', -1, .2)
    berg(img, 34, 206, 84, 50, 9, .84); finish(img, 'whirl', .45, .10)


# ---------------------------------------------------------------- what stands there

def cups(seed=1):
    def paint(c): c.hull((-4, 9, 0), drum(9, 15, 28, 17), 'china'); c.hull((-4, 15, 0), drum(1.4, 17.4, 28), 'chinab'); c.tube([(12, 14, 0), (22, 15, 2), (23, 6, 2), (12, 4, 0)], [2], 'china'); c.hull((2, 24, 1), drum(7, 12, 26, 14), 'chinab', R=rot('z', -9)); [c.blob(q, r, 'foamw') for q, r in (((-20, 4, 6), 6), ((-14, 4, 12), 5), ((14, 3, 10), 5))]
    return 64, 50, 24, 12, paint, None


def spongebit(seed=1):
    def paint(c): c.hull((0, 9, 0), slab(18, 8, 12, 2), 'spge', R=rot('y', 14)); c.hull((0, 18.6, 0), slab(18, 2, 12, 1), 'mboxg', R=rot('y', 14)); [c.blob(q, r, 'foamw') for q, r in (((-16, 4, 12), 6), ((-9, 4, 15), 4.6), ((6, 22, 2), 5), ((-1, 23, 4), 4), ((2, 28, 2), 3.6))]
    return 60, 48, 26, 12, paint, None


def teaspoon(seed=1):
    def paint(c): c.tube([(6, 0, -3), (2, 36, -3), (0, 48, -3)], [2.2, 1.7, 2.4], 'mtin'); c.blob((-.4, 59, -3), (9, 13, 3), 'mtin'); c.blob((-.4, 60, -.4), (6.4, 10, 2), 'mtin'); [c.blob(q, r, 'foamw') for q, r in (((-8, 5, 2), 7), ((4, 4, 6), 6), ((13, 3, 2), 5), ((-2, 11, 1), 5))]
    return 50, 84, 18, 12, paint, None


def soapbar(seed=1):
    def paint(c): c.hull((0, 6, 0), slab(20, 6, 12, 4), 'soapg', R=rot('y', -12)); c.hull((-3, 15, 1), slab(13, 4, 9, 3), 'lemon', R=rot('y', 20)); [c.blob(q, r, 'foamw') for q, r in (((18, 4, 9), 5.4), ((12, 3, 14), 4), ((-10, 21, 2), 4))]
    return 62, 40, 26, 12, paint, None


low.PLACES |= {'plates': ('747ca0', 'a8a8c0', '1c2240', '5c688c', [(cups, 6, 1.35, 1), (teaspoon, 172, .60, 1), (spongebit, 612, .70, 1), (soapbar, 716, 1.30, 2)]),
               'whirl': ('5c668c', '949cbc', '141a34', '46507a', [(cups, 6, 1.35, 1), (soapbar, 172, .54, 2), (teaspoon, 610, .72, 1), (spongebit, 716, 1.25, 2)])}


def china(g):
    """One stands on a plate: a pale ground, a blue ring, and in it a thin pattern."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); img = g['pick'](.50 + .10 * (g['fine'] - .5) + .20 * (g['mid_'] - .5) + .16 * g['pool'], '5c688c', '7c88a8', '98a4c0', 'b4bed4', 'd4dcea'); e = np.hypot((xx - g['w'] / 2) / 470, (d - 8) / 62)
    for r, w, c in ((.80, .030, '4c64a0'), (.90, .010, '6c84b8'), (.70, .008, '6c84b8')): img[np.abs(e - r) < w] = C(c)
    a = np.arctan2((d - 8) / 62, (xx - g['w'] / 2) / 560); img[(np.abs(e - .75 - .016 * np.sin(a * 60)) < .010)] = C('6c84b8'); return img


def wet(g):
    """Steel with a hand of water on it, and the water turns."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); img = g['pick'](.42 + .12 * (g['fine'] - .5) + .24 * (g['mid_'] - .5) + .18 * g['pool'], '242c4c', '343e64', '4c587c', '66749a', '8c9cbc'); x = (xx - g['w'] * .62) / 330; y = (d - 6) / 62; e = np.hypot(x, y); a = np.arctan2(y, x)
    for i, r in enumerate((.42, .66, .92, 1.2, 1.5, 1.85)): m = (np.abs(e - r - .06 * np.sin(2 * a + i)) < .018 + .012 * np.sin(a * 3 + i * 2)); img[m] = C('a4b8d8') * (1 - .09 * i)
    return img


low.FLOORS |= dict(plates=china, whirl=wet); F_ = dict(plates=('1c2240', '3c4870', '8c98bc'), whirl=('141a34', '2c3660', '6c7ca4'))
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in F_.items()}; low.NEAR |= {p: q[:2] for p, q in F_.items()}; low.RAYS |= dict(plates=('e4ecff', 440, 4, 80, 5), whirl=('c8d8fc', 420, 4, 66, 4))
sp.ALL = ALL = ('plates', 'whirl'); sp.SHADE = dict(plates='1c2238', whirl='10152c'); sp.MORE = dict(plates={'down': True}, whirl={'low': True})
sp.far_plates, sp.far_whirl = far_plates, far_whirl


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
