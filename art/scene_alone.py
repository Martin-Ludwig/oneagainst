"""Paints the places of the thirty-first act: python3 art/scene_alone.py [place] [layer]

ringboats   thirty boats lie in a ring round a very small island, and a pot steams in every one of them
oneroom     the only room on that island, and there is exactly one of everything. oneroom_philippa_far is the same room without the piano, because she brings her own"""
import os, shutil, sys
import numpy as np
import scene_low as low
from clock import disc, drum
from minihopper import small
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky
from whiteside import QUIET

low.SCRIPT = 'scene_alone.py'
low.SEA = {k: v for k, v in QUIET.items() if k not in low.SEA} | low.SEA
FOOT = 236
BOATS = (('7cacd0', '5080ac', 'b8d8ec'), ('e8c070', 'b88840', 'fcecb8'), ('94ccb4', '5c9c88', 'd4f0dc'), ('c8a0c8', '94709c', 'ecd0ec'), ('d8a484', 'a47054', 'f8dcc0'))


def steam_(img, x, y, h, w, k=.42, seed=0.):
    t = clamp((y - YY) / h); m = (YY < y) & (YY > y - h); d = np.abs(XX - x - w * .9 * np.sin(YY / (h * .19) + seed) * t) / (w * (.5 + .7 * t)); a = (clamp(1.2 - d) * (1 - t) ** .7 * k * m)[..., None]; img[:] = img * (1 - a) + C('fff8f0') * a


def boat(img, x, y, s, i, pot=True, dim=0.):
    """A rowing boat from the side, and in it a pot that somebody has carried there with both hands."""
    c, d, l = BOATS[i % 5]; mix = lambda q: C(q) * (1 - dim) + C('d4dcec') * dim; u = (XX - x) / (24 * s); v = (YY - y) / (9 * s)
    img[(np.abs(u) < 1.02) & (v > .55) & (v < 1.0)] *= .82
    if pot: q = lambda a, b, e, g, col: img.__setitem__((np.abs(XX - x - a * s) < b * s) & (YY > y + e * s) & (YY < y + g * s), mix(col)); q(0, 9.4, -15.6, -3, '4c4c74'); q(0, 8.4, -14, -3, ('f4f0fc', 'a4c4e0', 'f0d8a8')[i % 3]); q(0, 10, -15.6, -13.4, '6c7098'); q(0, 2, -18, -15, '6c7098')
    hull = (np.abs(u) < 1 - .22 * np.clip(v, 0, 1) ** 1.4) & (v > -.52 * np.abs(u) ** 3.2) & (v < .74); img[hull] = mix(c); img[hull & (v > .38)] = mix(d); img[hull & (v < -.52 * np.abs(u) ** 3.2 + .24)] = mix(l); img[hull & (np.abs(v - .30) < .05)] = mix(d)


def far_ringboats():
    img = sky((0, '8cacd8'), (.26, 'bcd0ec'), (.46, 'f0e0dc'), (.52, 'f8ecdc'), (1, 'dce8f4')); glow(img, 520, 110, 190, 'ffe8c4', .16); n, f = noise(H, W, 44, 3, 5) - .5, noise(H, W, 7, 2, 8) - .5
    [img.__setitem__(np.hypot((XX - x) / a, (YY - y) / b) < 1, C('fcf8f8')) for x, y, a, b in ((112, 40, 44, 7), (146, 33, 26, 8), (610, 58, 50, 7), (574, 51, 24, 7))]
    for y0, a, c, s in ((116, 12, 'c4d0e8', 90), (124, 8, 'd8e0f0', 60)): m = (YY > y0 - a * np.sin(XX / s + a) - 5 * np.sin(XX / 31)) & (YY < 132); img[m] = C(c)
    m = YY > 130; img[m] = ramp(clamp((YY - 130) / 106 + .10 * n), [(0, 'c0dcec'), (.4, '8cbcdc'), (1, '6498c4')])[m]; t = (YY - 130) / 106; w = m & (np.sin((YY - 130) ** 1.12 / 2.1 + 1.6 * np.sin(XX / 37) + 2 * n) > .86) & (f > -.06); img[w] = C('d4ecf8') * .8 + img[w] * .2
    P = [(360 + 338 * np.cos(a), 176 + 40 * np.sin(a), i) for i, a in enumerate(np.linspace(0, 6.2832, 31)[:-1] + .1)]; back = sorted((q for q in P if q[1] < 178), key=lambda q: q[1]); front = sorted((q for q in P if q[1] >= 178), key=lambda q: q[1])
    for x, y, i in back: s = .52 + (y - 136) / 90; steam_(img, x, y - 14 * s, 44 * s, 6 * s, .42, i); boat(img, x, y, s, i, dim=.34 - (y - 136) / 160)
    # the island: a house, a tree, a chair. More does not fit, and more was not wanted
    q = np.hypot((XX - 360) / 96, (YY - 172) / 21); img[q < 1.05] = C('b4d0e8'); i_ = (q < 1); img[i_] = ramp(clamp(.9 - (YY - 152) / 44 + .2 * n), [(0, 'a8b8dc'), (.5, 'd8e0f4'), (1, 'fcfcff')])[i_]
    box(img, 367, 116, 421, 162, '7c5448'); [box(img, 367, y, 421, y + 1.4, '64403c') for y in range(122, 160, 8)]; box(img, 411, 116, 421, 162, '94685a'); r = (YY > 90 + np.abs(XX - 394) * .52) & (YY < 119) & (np.abs(XX - 394) < 36); img[r] = C('fcfcff'); img[r & (YY > 114)] = C('c4cce8'); box(img, 409, 88, 416, 106, '6c5c74'); steam_(img, 412, 87, 40, 5, .5, 2)
    box(img, 375, 126, 392, 144, '543840'); box(img, 377, 128, 390, 142, 'ffe4a0'); box(img, 383, 128, 384.4, 142, '543840'); rbox(img, 398, 128, 409, 162, 4, '486c78')
    for a, b, w_ in (((318, 166), (316, 120), 3.4), ((317, 142), (300, 118), 2), ((317, 136), (334, 114), 2), ((316, 124), (306, 100), 1.6), ((316, 124), (326, 98), 1.6)): p, u = np.array(a, float), np.array(b, float) - a; k = clamp(((XX - p[0]) * u[0] + (YY - p[1]) * u[1]) / (u @ u)); img[np.hypot(XX - p[0] - k * u[0], YY - p[1] - k * u[1]) < w_] = C('6c4c4c')
    for x, y, r in ((300, 114, 9), (335, 110, 10), (306, 97, 8), (326, 95, 9), (316, 106, 10)): d = np.hypot((XX - x) / 1.2, YY - y); img[d < r] = C('fcfcff'); img[(d < r) & (YY > y + r * .35)] = C('c8d4f0')
    [box(img, *q_, 'b88444') for q_ in ((330, 158, 341, 160.4), (339.6, 147, 342, 160), (331, 160, 332.6, 167), (339.6, 160, 341.2, 167))]
    for x, y, i in front: s = .86 + (y - 178) / 62; steam_(img, x, y - 15 * s, 58 * s, 8 * s, .36, i); boat(img, x, y, s, i)
    small(img, XX, YY, C, 268, 197, 2, True); boat(img, 270, 200, .74, 2, False)                                             # one boat looks the other way
    finish(img, 'ringboats', .5, .10)


def far_oneroom(piano=True):
    """There is one of everything, and everything is where she wants it."""
    n, f = noise(H, W, 60, 3, 4) - .5, noise(H, W, 5, 2, 8) - .5; s = (XX / 24) % 1; img = ramp(clamp(.66 - .20 * (YY / H) + .10 * n + .03 * f + .05 * (np.abs(s - .5) < .25)), [(0, '586c60'), (.5, '88a488'), (1, 'c4d4ac')]); k = (np.hypot((XX % 48) - 24, ((YY + 18 * (np.floor(XX / 48) % 2)) % 36) - 18) < 2.4) & (YY < 170); img[k] = img[k] * 1.12
    m = (YY > 172); img[m] = ramp(clamp(.62 + .1 * n - (YY - 172) / 260 + .05 * (np.abs((XX % 30) - 15) < 13)), [(0, '4c3430'), (.6, '8c6448'), (1, 'b88c60')])[m]; box(img, 0, 169, W, 174, 'd0a878'); box(img, 0, 174, W, 176, '5c4038'); box(img, 0, 229, W, FOOT + 4, '6c4a3c')
    # the window: water, a tree, and one chair
    box(img, 256, 28, 464, 170, '5c4038'); box(img, 260, 32, 460, 166, 'dcb484'); box(img, 268, 40, 452, 158, '5c4038'); w = (XX > 270) & (XX < 450) & (YY > 42) & (YY < 156); img[w] = ramp(clamp((YY - 42) / 66), [(0, 'a4c4e4'), (1, 'f8ecdc')])[w]; q = w & (YY > 104); img[q] = ramp(clamp((YY - 104) / 40 + .2 * n), [(0, 'c8e0f0'), (1, '84b4d8')])[q]; q &= np.sin(YY * 1.1 + 2 * np.sin(XX / 14)) > .84; img[q] = C('e4f4fc')
    [boat(img, x, 109, .30, i, dim=.4) for i, x in enumerate(range(280, 450, 21))]; q = w & (YY > 140 - 9 * np.sin((XX - 262) / 62)); img[q] = C('f4f6ff'); q &= YY > 147; img[q] = C('d0dcf4')
    for a, b, w_ in (((406, 146), (404, 98), 4), ((405, 122), (386, 92), 2.4), ((405, 116), (424, 88), 2.4), ((404, 102), (398, 68), 1.8), ((404, 102), (414, 66), 1.8)): p, u = np.array(a, float), np.array(b, float) - a; k = clamp(((XX - p[0]) * u[0] + (YY - p[1]) * u[1]) / (u @ u)); img[w & (np.hypot(XX - p[0] - k * u[0], YY - p[1] - k * u[1]) < w_)] = C('745450')
    for x, y, r in ((386, 88, 10), (426, 84, 11), (396, 64, 10), (416, 62, 10), (405, 76, 11)): d = np.hypot((XX - x) / 1.15, YY - y); img[w & (d < r)] = C('fcfcff'); img[w & (d < r) & (YY > y + r * .35)] = C('ccd8f4')
    [box(img, *q_, 'b07c40') for q_ in ((346, 130, 362, 133), (359, 112, 362, 133), (347, 133, 349.4, 143), (359, 133, 361.4, 143))]
    [box(img, *q_, 'dcb484') for q_ in ((357, 40, 363, 158), (268, 88, 452, 92))]; box(img, 250, 166, 470, 173, 'f0d0a0'); box(img, 250, 173, 470, 175, '5c4038')
    # curtains that are never drawn
    for x0, x1 in ((234, 262), (458, 486)): u = (XX - x0) / (x1 - x0); m = (u > 0) & (u < 1) & (YY > 22) & (YY < 182 + 3 * np.sin(XX / 3)); img[m] = ramp(clamp(.62 + .28 * np.sin(u * 15) + .1 * n), [(0, '64506c'), (.5, 'a488a8'), (1, 'dcc4d8')])[m]
    box(img, 226, 18, 494, 23, '6c4838'); [img.__setitem__(np.hypot(XX - x, YY - 20) < 5, C('d8a850')) for x in (225, 495)]
    # a shelf with one cup, one hat, and a great many books
    box(img, 70, 52, 196, FOOT, '4c3430'); box(img, 73, 55, 193, FOOT, '6c4a3c'); r = np.random.default_rng(6); cols = ('b8806c', '7c98a8', 'd0b070', '849c80', 'a080a4', 'd8c8ac')
    for j, y in enumerate((94, 134, 174, 214)):
        x = 78
        while x < 186:
            w_ = r.uniform(5, 10); h_ = r.uniform(20, 31)
            if not (j == 0 and 116 < x < 160 or j == 2 and x > 142): box(img, x, y - h_, x + w_, y, cols[r.integers(6)]); box(img, x, y - h_ * .8, x + w_, y - h_ * .8 + 2, 'e8d8b8'); box(img, x + w_ - 1, y - h_, x + w_, y, '4c3430')
            x += w_
        box(img, 73, y, 193, y + 4, 'a07854')
    box(img, 128, 80, 144, 94, 'f0f4fc'); box(img, 144, 84, 149, 90, 'c0cce4'); img[np.hypot((XX - 166) / 18, (YY - 171) / 3.4) < 1] = C('d8b468'); img[(np.hypot((XX - 166) / 10, (YY - 168) / 11) < 1) & (YY < 171)] = C('e8c880')
    if piano:                                                  # the piano from the front, and its stool
        box(img, 526, 118, 672, 124, '7c4c3c'); box(img, 530, 124, 668, FOOT, '442c30'); box(img, 533, 126, 665, FOOT, '6c4038'); [box(img, a, 132, b, 164, '7c5044') for a, b in ((539, 578), (584, 614), (620, 659))]; [box(img, a, 132, b, 134, '4c2c30') for a, b in ((539, 578), (584, 614), (620, 659))]; box(img, 522, 172, 676, 179, '8c5844'); box(img, 527, 179, 671, 188, 'fcf8ec'); [box(img, x, 179, x + .9, 188, 'b0a49c') for x in range(533, 671, 6)]; [box(img, 531 + 6 * i, 179, 534 + 6 * i, 184.6, '342430') for i in range(23) if i % 7 not in (2, 6)]; box(img, 522, 188, 676, 192, '543430'); [box(img, x, 192, x + 7, FOOT, '543430') for x in (526, 665)]
        box(img, 582, 140, 616, 170, 'f8f4e4'); [box(img, a, y, a + 11, y + 1, '7c7490') for y in (146, 151, 156, 161) for a in (585, 602)]; box(img, 598.4, 140, 599.6, 170, 'c8bca8'); box(img, 582, 204, 618, 211, 'a07ca4'); box(img, 596, 211, 604, 229, '543430'); box(img, 586, 228, 614, 233, '543430')
    box(img, 556, 104, 570, 118, 'c07c58'); [img.__setitem__(np.hypot((XX - 563 - a) / 5, (YY - 94 - b) / 8) < 1, C(c)) for a, b, c in ((-6, 2, '5c9464'), (6, 2, '5c9464'), (0, -3, '80b87c'))] if piano else None
    piano or box(img, 556, 104, 570, 118, '88a488')
    glow(img, 360, 110, 200, 'fff4dc', .10); finish(img, 'oneroom', .5, .06)


# ---------------------------------------------------------------- what stands there

def pots(seed=1):
    """Clean pots, one inside the other. Each has a name on its bottom."""
    def paint(c):
        for i in range(5 if seed % 2 else 3): m = ('dishc', 'mintc', 'mustard', 'icing_', 'mauve')[(i + seed) % 5]; x = 1.6 * np.sin(i * 2.2); [c.hull((x, 2 + 11 * i + y, 0), drum(1.6, 15 - .6 * i + y * .16, 22), m, new=y == 0) for y in (0, 3, 6)]; c.tube([(x + (16.4 - .6 * i) * np.sin(a), 9.6 + 11 * i, (16.4 - .6 * i) * np.cos(a)) for a in np.linspace(0, 6.283, 33)], [1.2], 'icing_'); [c.tube([(x + 15 * s, 6 + 11 * i, -3), (x + 21 * s, 6.6 + 11 * i, 0), (x + 15 * s, 6 + 11 * i, 3)], [1.5], m) for s in (-1, 1)]
    return 60, 76, 12, 14, paint, None


def moored(seed=1):
    """A boat that somebody has pulled up on the planks. The pot in it is still warm."""
    def paint(c):
        m = ('dishc', 'spongec', 'mintc')[seed % 3]; c.new(); [c.blob((x, 9 + .008 * x * x, 0), (4, 8.4 - .003 * x * x, max(3, 14 - .011 * x * x)), m, new=False) for x in np.arange(-32, 32.1, 2.4)]; [c.tube([(x, 16 + .012 * x * x, s * max(2, 13.4 - .012 * x * x)) for x in np.arange(-33, 33.1, 3)], [1.7], 'planks') for s in (-1, 1)]; [c.hull((x, 14, 0), slab(3, 1.2, 11), 'planks2') for x in (-15, 15)]
        c.hull((0, 20, 0), drum(6, 10, 22, 11), 'icing_'); c.hull((0, 27, 0), drum(1.4, 11.6, 22, 8), 'berryc'); c.blob((0, 30.4, 0), 2, 'gold'); c.tube([(-30, 21, 10), (6, 24, 15), (34, 30, 12)], [1.4], 'planks'); c.blob((38, 31, 12), (5, 3.4, 1.4), 'planks')
    return 100, 56, 24, 16, paint, None


def post_(seed=1):
    """A bollard with a rope, and a number on it."""
    def paint(c): c.hull((0, 15, 0), drum(15, 6.4, 16), 'planks2'); c.hull((0, 31, 0), drum(2, 8, 16), 'planks'); c.blob((0, 34, 0), (7.4, 3.4, 7), 'snowm'); [c.tube([((7.4 + .3 * i) * np.sin(a), 13 + 3 * i, (7.4 + .3 * i) * np.cos(a)) for a in np.linspace(0, 6.283, 25)], [1.6], 'spongec') for i in range(3)]; c.hull((0, 25, 7), slab(5.4, 3.4, .6, .6), 'icing_')
    return 36, 50, 16, 12, paint, None


def ticket(seed=1):
    """Whoever wants to visit her takes a number."""
    def paint(c): c.tube([(0, 0, 0), (0, 44, 0)], [2.4], 'planks'); c.hull((0, 2, 0), drum(2, 10, 18, 7), 'planks2'); c.hull((0, 53, 0), slab(11, 12, 6, 2), 'mauve'); c.hull((0, 55, 6.4), slab(7, 5, .6, 1), 'icing_'); c.hull((0, 43, 7), slab(3.4, 6, .5, .2), 'cream'); c.blob((0, 66, 0), (12, 3.4, 7), 'snowm')
    return 40, 84, 14, 12, paint, None


def books(seed=1):
    """She is still going to read these, and this one she has just laid down."""
    def paint(c): [c.hull((1.6 * np.sin(i * 2.6), 2.4 + 4.6 * i, 0), slab(13 - .6 * (i % 3), 2.1, 9, .6), m, R=rot('y', 14 * np.sin(i * 3))) for i, m in enumerate(('petrol', 'mustard', 'mauve', 'uphol', 'terra', 'dishc')[:6 if seed % 2 else 4])]; y = 2.4 + 4.6 * (6 if seed % 2 else 4); c.hull((0, y, 0), slab(11, .8, 8, .4), 'icing_', R=rot('y', 20)); c.hull((3, y + 5, 0), drum(4, 4, 14, 5), 'dishc') if seed % 2 else None
    return 44, 52, 16, 14, paint, None


def lamp_(seed=1):
    """One lamp for the evening."""
    def paint(c): c.hull((0, 2, 0), drum(2, 10, 20, 7), 'gold'); c.tube([(0, 3, 0), (0, 62, 0)], [1.8], 'gold'); c.hull((0, 60, 0), drum(4, 6, 16), 'glowy'); [c.hull((0, 60 + 3 * i, 0), drum(1.7, 17 - 1.9 * i, 24), 'mustard', new=i == 0) for i in range(6)]; c.tube([(17.6 * np.sin(a), 58, 17.6 * np.cos(a)) for a in np.linspace(0, 6.283, 33)], [1.1], 'icing_')
    return 50, 94, 10, 12, paint, None


def tea_(seed=1):
    """A round table with one cup, and half a biscuit for later."""
    def paint(c): c.hull((0, 26, 0), drum(1.6, 19, 26), 'planks'); c.tube([(0, 0, 0), (0, 25, 0)], [2.6], 'planks2'); [c.tube([(0, 8, 0), (12 * np.cos(a), 1, 12 * np.sin(a))], [2.2, 1.7], 'planks2') for a in (.4, 2.5, 4.6)]; c.hull((-4, 28.6, 2), drum(.8, 7, 18), 'icing_'); c.hull((-4, 32.4, 2), drum(3.4, 3.6, 16, 5), 'dishc'); c.hull((9, 28.6, 4), drum(1, 3.6, 12), 'spongec')
    return 50, 50, 14, 14, paint, None


low.PLACES |= {'ringboats': ('b8d0e8', 'e8ecf4', '344870', 'a8c0e0', [(post_, 20, 1.0), (pots, 116, .52, 1), (moored, 250, .36, 1), (pots, 470, .40, 2), (moored, 590, .54, 2), (ticket, 700, .98)]),
               'oneroom': ('b8b490', 'd8ccac', '2c2430', '887860', [(lamp_, 16, .98), (books, 118, .52, 1), (books, 262, .36, 2), (tea_, 470, .40), (books, 610, .54, 2), (lamp_, 706, 1.0)])}


def planks_(g):
    """A landing stage of planks. Many have come here with something hot, so the snow has gone from the middle."""
    row = np.floor(g['v'] / 13); a = g['v'] / 13 - row; r = np.random.default_rng(5).random(997); img = g['pick'](.44 + .20 * g['pool'] + .26 * (r[row.astype(int) % 997] - .5) + .20 * (g['fine'] - .5), '4c4c68', '6c6880', '8c8494', 'b0a4a4', 'd0c4b8'); img[(a < .10)] *= .56; nail = (np.abs((g['u'] % 74) - 37) < 1.3) & (np.abs(a - .5) < .14); img[nail] *= .6
    s = g['mid_'] * .7 + .4 * g['big'] - .30 * g['pool']; m = s > .52; img[m] = g['pick'](.6 + .5 * (g['big'] - .5) + .2 * g['fine'], 'a8b8dc', 'c4d0ec', 'e0e8f8')[m]; return img


def boards(g):
    """Floorboards, and on them a round carpet that has been walked on by two feet only."""
    col = np.floor(g['u'] / 17); a = g['u'] / 17 - col; r = np.random.default_rng(7).random(997); img = g['pick'](.42 + .24 * g['pool'] + .22 * (r[col.astype(int) % 997] - .5) + .16 * (g['fine'] - .5), '4c342c', '6c4c3c', '8c684c', 'ac8860', 'c8a878'); img[a < .07] *= .6
    e = np.hypot(g['u'] / 128, (g['v'] - np.median(g['v'])) / 66) if False else np.hypot((g['xx'] - g['w'] / 2) / 140, (g['yy'] - g['line'] - 6) / 26); m = e < 1; t = g['pick'](.5 + .3 * g['pool'] + .2 * (g['fine'] - .5), '445c5c', '5c7c74', '80a090', 'a8c0a4'); img[m] = t[m]; k = m & ((np.abs(e - .92) < .03) | (np.abs(e - .62) < .02)); img[k] = C('e0d0a4'); return img


low.FLOORS |= dict(ringboats=planks_, oneroom=boards)
def f_boats(s, r, a, b): [s.heap(x, 208, rx, ry, [(0, '44587c'), (.55, '88a4cc'), (1, 'dce8fa')], int(x)) for x, rx, ry in ((0, 104, 44), (720, 104, 46))]
def f_room(s, r, a, b): [s.heap(x, 214, rx, ry, [(0, '2c2430'), (.55, '5c4c50'), (1, '94806c')], int(x)) for x, rx, ry in ((0, 96, 34), (720, 96, 36))]
low.FRONTS |= dict(ringboats=f_boats, oneroom=f_room); low.NEAR |= dict(ringboats=('44587c', '88a4cc'), oneroom=('2c2430', '5c4c50')); low.RAYS |= dict(ringboats=('fff0dc', 84, 60, 60, 7), oneroom=('fff4d8', 60, 70, 60, 6)); ALL = ('ringboats', 'oneroom'); SHADE = dict(ringboats='6c80a0', oneroom='846c58')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    if place == 'oneroom': far_oneroom(False); shutil.move(f'{here}/oneroom_far.png', f'{here}/oneroom_philippa_far.png')
    globals()['far_' + place]()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
