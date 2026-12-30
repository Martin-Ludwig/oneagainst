"""Paints the places of the forty-second act: python3 art/scene_spoon.py [place] [layer]

sootport   a dark harbour made of matchboxes, spoons with leaves as sails lie at the quay
match      a street of matchboxes, almost every window is black. _1_far to _3_far: more and more lamps are on
kick       the square below the old sun, a round black lid. The street leads down to a school with a bell. _foot_far: something enormous is lifted above it"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_spoon.py'
STUFF = {'mwood': (R('4c3828', '8c6844', 'c89c68', 'ecc894', 'fce8c0'), .05, .06), 'mhead': (R('54240c', '9c4c18', 'dc7c2c', 'f8ac58'), .3, .04), 'mbox': (R('141c3c', '283c70', '4c68a4', '88a4d0'), .1, .05), 'mboxg': (R('143030', '24544c', '44847c', '8cc0ac'), .1, .05), 'mcard': (R('4c4040', '887468', 'c0a890', 'ecd8bc'), .05, .06), 'mtin': (R('242c44', '48546c', '8490a8', 'c0ccdc', 'f4f8ff'), 1.2, .03), 'mleaf': (R('1c3c28', '34683c', '64a054', 'a8d484'), .1, .06), 'mglow': (R('f0983c', 'fcc858', 'ffeaa0', 'ffffff'), 'glow'), 'mrope': (R('5c4428', '9c7c4c', 'd8b87c'), .1, .06), 'msoot': (R('100f20', '20203a', '3a3a58', '5c5c7c'), .1, .08), 'mnut': (R('3c2018', '744430', 'a8704c', 'd4a078'), .2, .07)}
low.SEA = low.SEA | STUFF
el = lambda x, y, a, b: np.hypot((XX - x) / a, (YY - y) / b) < 1
def quad(x0, y0, x1, y1): return (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)
LIT, DARK = 'fcc868', '14162c'


def home(img, x, y, w, h, c=0, lit=(), k=1., n=(2, 2), door=False, dim=1.):
    """A matchbox on its end: a painted front, a strip to strike on at the side, the drawer as a roof. y is the ground. lit: which windows."""
    a, b, d = (('2c3c68', '3c5088', '1c2848'), ('285450', '387068', '1c3c3c'), ('5c4460', '785c7c', '402f48'), ('6c5844', '8c745c', '4c3c34'))[c % 4]; K = lambda q: C(q) * dim
    img[quad(x - w / 2 - 1.4, y - h - 1.4, x + w / 2 + 9 * k, y)] = K('100f20'); img[quad(x - w / 2, y - h, x + w / 2, y)] = K(a); img[quad(x + w / 2, y - h, x + w / 2 + 7.6 * k, y)] = K('342a34'); q = quad(x + w / 2, y - h, x + w / 2 + 7.6 * k, y) & ((XX * 1.3 + YY) % 3 < 1); img[q] = K('4c3e48')
    img[quad(x - w / 2 + 2, y - h - 7 * k, x + w / 2 + 5 * k, y - h)] = K('8c7860'); img[quad(x - w / 2 + 2, y - h - 7 * k, x + w / 2 + 5 * k, y - h - 5.4 * k)] = K('bca488'); img[quad(x - w / 2, y - h, x - w / 2 + 2, y)] = K(b); img[quad(x - w / 2, y - h, x + w / 2, y - h + 2)] = K(b)
    i = 0
    for r in range(n[1]):
        for q_ in range(n[0]):
            u, v = x - w / 2 + w * (q_ + .5) / n[0], y - h + 10 * k + (h - (24 if door else 14) * k) * (r + .5) / n[1]; ww, hh = min(6 * k, w / n[0] * .34), min(7 * k, h / n[1] * .34); on = i in lit; img[quad(u - ww - 1, v - hh - 1, u + ww + 1, v + hh + 1)] = K(d); img[quad(u - ww, v - hh, u + ww, v + hh)] = C(LIT) if on else K(DARK); img[quad(u - .7, v - hh, u + .7, v + hh)] = K(d)
            if on: glow(img, u, v, 15 * k, 'ffb850', .30)
            i += 1
    if door: img[quad(x - 6 * k, y - 17 * k, x + 6 * k, y)] = K(d); img[quad(x - 4.6 * k, y - 15.6 * k, x + 4.6 * k, y)] = K('8c6844')


def spoonboat(img, x, y, k=1., leaf='4c8448', flip=1, tilt=0.):
    """A spoon on the water: the bowl is the hull, the handle its bow, and a leaf is the sail."""
    u, v = (XX - x) * flip / k, (YY - y) / k; m = np.hypot(u / 23, (v + 3) / 9) < 1; img[m & (v > -6)] = C('64708c'); img[m & (v > -6) & (v < -3.6)] = C('d4dce8'); h = (u > 18) & (u < 58) & (np.abs(v + 6 + (u - 18) * .20) < 1.9 + (u > 52) * 1.6); img[h] = C('8490a8'); img[h & (v + 6 + (u - 18) * .20 < -.4)] = C('d4dce8'); img[(np.abs(u - 1) < 1) & (v < -5) & (v > -52)] = C('8c6844')
    q = np.hypot((u - 1 - 10 * np.cos((v + 30) / 15)) / 13, (v + 30) / 21) < 1; img[q] = C(leaf); img[q & (u > 9)] = C(leaf) * 1.35; img[q & (np.abs(u - 4 - 7 * np.cos((v + 30) / 15)) < .8)] = C(leaf) * .6


def iron(img, top, a='161a30', b='252a46', seed=2):
    """The back of the stove: plates, rivets, and rust where water has run."""
    n = noise(H, W, 60, 4, seed); q = YY < top; img[q] = ramp(clamp(.2 + .5 * n + YY / 700), [(0, a), (1, b)])[q]
    for x in range(-20, W + 60, 118): img[q & (np.abs(XX - x) < 2)] = C('0c0e1e'); img[q & (np.abs(XX - x - 3) < 1)] = C('3c4264'); [img.__setitem__(q & el(x + d, y, 2.4, 2.4), C('444c70')) for d in (-9, 12) for y in range(14, int(top) - 6, 28)]


def lamp(img, x, y, k=1.):
    """A street lamp: a match, and a drop of light in a glass bead."""
    img[quad(x - 1.6 * k, y - 46 * k, x + 1.6 * k, y)] = C('8c6844'); img[quad(x - 1.6 * k, y - 46 * k, x - .4 * k, y)] = C('c89c68'); img[el(x, y - 50 * k, 6 * k, 7 * k)] = C('c87830'); img[el(x, y - 50 * k, 4.6 * k, 5.6 * k)] = C('ffd878'); img[el(x - 1, y - 51 * k, 2.4 * k, 3 * k)] = C('fff8d8'); glow(img, x, y - 50 * k, 44 * k, 'ffb850', .34)


def far_sootport():
    img = np.zeros((H, W, 3)) + C('161a30'); iron(img, 190); glow(img, 380, 170, 190, '5c4c74', .42); glow(img, 610, 150, 90, 'c07838', .30)
    # a pipe along the wall and a gap of light from the kitchen, very far up
    box(img, 0, 34, W, 58, '2c3252'); box(img, 0, 36, W, 42, '4c5480'); [box(img, x, 30, x + 12, 62, '383f64') for x in (90, 330, 580)]; q = (np.abs(XX - 172 - YY * .12) < 5) & (YY < 180); img[q] += C('fcd890') * .10
    # the town: matchboxes on their ends, one on the other
    r = np.random.default_rng(4)
    for i, x in enumerate(range(236, 740, 42)): home(img, x + r.uniform(-5, 5), 196, 32, r.uniform(38, 72), i, (), .7, (2, 3), dim=.58)
    for x, w, h, c, L in ((22, 54, 96, 0, (3,)), (86, 48, 64, 2, ()), (146, 50, 82, 1, (0,)), (640, 60, 108, 3, (2,)), (704, 46, 70, 0, ())): home(img, x, 204, w, h, c, L, 1., (2, 2), True, .86)
    # the water and what lies on it
    q = YY > 196; img[q] = ramp(clamp((YY - 196) / 40), [(0, '34406c'), (1, '1c2444')])[q]; [img.__setitem__(q & (np.abs(YY - y - 1.2 * np.sin(XX / 13 + y)) < .7) & (np.sin(XX * .05 + y * 2.1) > .2), C('5c6c9c')) for y in (200, 205, 211)]; img[q & (np.abs(XX - 610) < 5 + 3 * np.sin(YY)) ] = C('d89850')
    spoonboat(img, 300, 205, .82, '4c8448'); spoonboat(img, 420, 202, .62, '6c8c3c', -1); spoonboat(img, 540, 207, .9, '3c7450', -1); lamp(img, 610, 206, 1.1); lamp(img, 186, 206, .9)
    box(img, 0, 206, 216, 216, '54403c'); box(img, 0, 206, 216, 208, '94785c'); [box(img, x, 208, x + 5, 224, '3c2c30') for x in range(8, 216, 26)]; box(img, 616, 206, W, 216, '54403c'); box(img, 616, 206, W, 208, '94785c'); finish(img, 'sootport', .45, .10)


def far_match(n=0):
    img = np.zeros((H, W, 3)) + C('12142a'); iron(img, 220, '101328', '1c2140', 5); glow(img, 360, 190, 170, '4c4470', .46 + .10 * n); n and glow(img, 360, 150, 260, 'e09048', .10 * n)
    r = np.random.default_rng(9); on = lambda i, m: tuple(int(q) for q in np.random.default_rng(50 + i).permutation(m)[:[0, 1, 3, 5][n]])
    [home(img, x, 196, 26, 40 + 20 * ((i * 7) % 3) / 2, i, on(i, 4)[: n], .6, (2, 2), dim=.50 + .08 * n) for i, x in enumerate(range(270, 470, 30))]
    # two rows of tall fronts that lead to the middle
    for i, (x, w, h) in enumerate(((236, 44, 92), (486, 46, 86), (186, 52, 118), (540, 54, 124), (124, 62, 150), (608, 66, 142), (44, 76, 186), (688, 72, 178))): y = 202 + 2.6 * (i // 2); L = on(20 + i, 6) or ((4,) if i == 3 else ()); home(img, x, y, w, h, i + (i // 2), L, .8 + .1 * (i // 2), (2, 3), True, .66 + .10 * n + .05 * (i // 2))
    # washing and wires between them
    for x0, x1, y in ((150, 590, 60), (210, 520, 96)): t = clamp((XX - x0) / (x1 - x0)); m = (XX > x0) & (XX < x1) & (np.abs(YY - y - 26 * np.sin(np.pi * t)) < .8); img[m] = C('3c4264')
    [lamp(img, x, 212, k) for x, k in ((300, .8), (420, .8), (260, 1.), (462, 1.))[:n + (n > 0)]]
    box(img, 0, 208, W, 216, '1c1f38'); box(img, 0, 208, W, 209.6, '3c4264'); finish(img, 'match', .45, .08)


def beak_foot(img):
    """What hangs over the town: three toes and a leg as thick as a tower, out of the light above."""
    for x, y, a, b in ((318, 74, 92, 20), (350, 60, 74, 26)): img[el(x, y, a + 2, b + 2)] = C('100f20')
    for x0, y0, x1, y1, w in ((390, -20, 376, 60, 21), (376, 58, 250, 88, 15), (376, 60, 320, 100, 14), (376, 58, 440, 86, 13)):
        t = clamp(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)); d = np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)); v = w * (1 - .3 * t); img[d < v + 2] = C('2c1c20'); img[d < v] = C('a8742c'); img[(d < v) & (YY < y0 + t * (y1 - y0) - v * .3)] = C('e0ac48'); img[(d < v) & (np.sin((XX + YY) * .28) > .93)] = C('7c5020')


def far_kick(foot=False):
    img = np.zeros((H, W, 3)) + C('14162c'); iron(img, 230, '12152a', '20264a', 7); glow(img, 360, 180, 230, '5c4c78', .5)
    # the old sun: a round lid, black, and cold
    x, y = 236, 62; img[el(x, y, 92, 52)] = C('0a0b18'); img[el(x, y - 2, 86, 47)] = ramp(clamp((YY - 10) / 100), [(0, '34385c'), (1, '1a1d38')])[el(x, y - 2, 86, 47)]; [img.__setitem__(np.abs(np.hypot((XX - x) / a, (YY - y + 2) / (a * .55)) - 1) < .022, C('484e78')) for a in (76, 56, 34)]; img[el(x, y - 2, 6, 4)] = C('08081a')
    if foot: glow(img, 380, 30, 120, 'fcd890', .36); beak_foot(img)
    r = np.random.default_rng(12); [home(img, q + r.uniform(-3, 3), 198, 30, r.uniform(34, 62), i, (1,) if i in (2, 7) else (), .7, (2, 2), dim=.6) for i, q in enumerate(range(18, 560, 38)) if not 560 < q]
    for q, w, h, c, L in ((34, 60, 92, 2, (1,)), (104, 50, 70, 0, ()), (170, 50, 80, 3, (2,)), (524, 52, 78, 1, ())): home(img, q, 206, w, h, c, L, 1., (2, 2), True, .84)
    # the school, at the end of the street, with a bell
    x = 636; home(img, x, 210, 86, 62, 3, (0, 1, 2), 1.1, (3, 1), True); q = (np.abs(XX - x - 4) < 54 - (141 - YY) * 1.5) & (YY < 141) & (YY > 108); img[q] = C('8c5434'); img[q & (YY % 6 < 1.4)] = C('643828'); box(img, x - 7, 88, x + 15, 114, '4c3038'); box(img, x - 5, 90, x + 13, 114, '20223c'); img[(np.abs(XX - x - 4) < 3 + (YY - 94) * .35) & (YY > 94) & (YY < 107)] = C('e8b048'); img[el(x + 4, 108, 2, 2)] = C('fce494'); q = (np.abs(XX - x - 4) < 16 - (90 - YY) * 1.2) & (YY < 90) & (YY > 77); img[q] = C('8c5434'); lamp(img, x - 62, 212, .8)
    box(img, 0, 208, W, 216, '2c2c48'); box(img, 0, 208, W, 209.6, '5c5c84'); finish(img, 'kick', .45, .08)


# ---------------------------------------------------------------- what stands there

def bollard(seed=1):
    def paint(c): c.hull((0, 10, 0), drum(10, 8, 20), 'mwood'); c.blob((0, 21, 0), (10, 6, 10), 'mhead'); [c.tube([(9.4 * np.cos(a), 9 + 1.4 * i, 9.4 * np.sin(a)) for a in np.linspace(0, 6.283, 17)], [1.3], 'mrope') for i in range(3)]; c.tube([(8, 10, 5), (18, 3, 10), (28, 2, 8)], [1.3], 'mrope')
    return 64, 42, 14, 16, paint, None


def crate(seed=1):
    def paint(c): c.hull((-4, 10, 0), slab(18, 10, 12, 1.4), 'mbox'); c.hull((-4, 20.6, 0), slab(18.6, 1.4, 12.6, .6), 'mcard'); c.hull((-4, 10, 12.4), slab(12, 6, .4, .2), 'mcard'); c.hull((8, 27, 0), slab(10, 6, 8, 1.4), 'mboxg', R=rot('y', 20)); [c.tube([(x, 24, 4), (x + 4, 36, 2)], [1.2], 'mwood') for x in (-14, -9)]; [c.blob((x + 4.4, 37, 2), (2.4, 3, 2.4), 'mhead') for x in (-14, -9)]
    return 62, 58, 18, 14, paint, None


def spoonup(seed=1):
    def paint(c): c.tube([(4, 0, -2), (0, 34, -2), (-2, 46, -2)], [2.2, 1.7, 2.4], 'mtin'); c.blob((-2.4, 56, -2), (8.4, 12.6, 3), 'mtin'); c.blob((-2.4, 57, .4), (6, 9.6, 2), 'mtin'); c.hull((-10, 6, 4), slab(7, 6, 6, 1), 'mcard'); c.tube([(6, 3, 4), (14, 2, 8), (6, 1.6, 12), (-2, 2, 10)], [1.4], 'mrope')
    return 50, 80, 14, 12, paint, None


def matchlamp(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 52, 0)], [2.2], 'mwood'); c.tube([(0, 50, 0), (7, 56, 0), (13, 52, 0)], [1.2], 'mtin'); c.blob((13, 44, 0), (5.4, 6.6, 5.4), 'mglow' if seed % 2 else 'msoot'); c.hull((13, 50, 0), drum(1.4, 5, 16, 2), 'mtin'); c.hull((0, 3, 0), drum(3, 6, 16), 'mtin')
    return 50, 74, 12, 10, paint, None


def boxes(seed=1):
    def paint(c): c.hull((-6, 16, 0), slab(12, 16, 7, 1), 'mboxg' if seed % 2 else 'mbox'); c.hull((-6, 33, 0), slab(10.6, 2, 6, .6), 'mcard'); c.hull((-6, 17, 7.4), slab(8, 10, .4, .2), 'mcard'); c.hull((14, 7, 5), slab(11, 7, 6, 1), 'mbox' if seed % 2 else 'mboxg', R=rot('y', -14)); c.tube([(6, 1.4, 14), (22, 1.4, 12)], [1.2], 'mwood'); c.blob((24, 1.6, 12), (2.8, 2.2, 2.2), 'msoot')
    return 62, 52, 20, 12, paint, None


def gear(seed=1):
    def paint(c):
        c.hull((0, 18, 0), drum(3.4, 13, 24), 'mtin', R=rot('x', 78)); [c.hull((15 * np.cos(a), 18 + 15 * np.sin(a), 0), slab(2.6, 2.8, 3, .6), 'mtin', R=rot('z', np.degrees(a))) for a in np.linspace(0, 6.283, 10)[:-1]]; c.hull((0, 18, 4), drum(1, 4.6, 18), 'msoot', R=rot('x', 78)); c.hull((12, 4, 8), slab(9, 4, 6, 1), 'mcard')
    return 50, 46, 14, 12, paint, None


low.PLACES |= {'sootport': ('4c5078', '8c7c94', '0e1022', '34385c', [(crate, 6, 1.35, 1), (bollard, 176, .56, 1), (spoonup, 604, .70, 1), (bollard, 716, 1.30, 2)]),
               'match': ('44486c', '84748c', '0c0e20', '2c3050', [(boxes, 6, 1.35, 1), (matchlamp, 170, .52, 2), (matchlamp, 610, .74, 1), (boxes, 716, 1.25, 2)]),
               'kick': ('4c4c74', '8c7c98', '0e1022', '343858', [(gear, 6, 1.35, 1), (matchlamp, 176, .52, 2), (boxes, 610, .66, 2), (spoonup, 716, 1.2, 2)])}


def planks(g):
    """The quay is made of matches that lie side by side."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (9 + d * .24); i = np.floor(u); k = np.sin(i * 7.7) * .5; img = g['pick'](.46 + .18 * k + .12 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .14 * g['pool'], '342c3c', '54444c', '7c6458', 'a4866c', 'c8a888'); e = np.abs(u % 1 - .5) > .45; img[e] = C('201c2c'); m = (np.sin(i * 12.9) > .55) & (np.abs(np.log(d) - 2.6 - .9 * np.sin(i * 3.1)) < .05); img[m] = C('b86c30'); return img


def cobbles(a, *c):
    """Peppercorns and lentils, trodden into soot."""
    def paint(g): xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); v = np.log(d) * 6.4; i = np.floor(v); u = (xx - g['w'] / 2) / (10 + d * .30) + .5 * (i % 2); k = np.sin(i * 7.7 + np.floor(u) * 4.3) * .5; img = g['pick'](.46 + .20 * k + .12 * (g['fine'] - .5) + .14 * (g['mid_'] - .5) + .16 * g['pool'], *c); e = np.hypot((u % 1 - .5) / .5, (v % 1 - .5) / .5) > 1.02; img[e] = C(a); return img
    return paint


low.FLOORS |= dict(sootport=planks, match=cobbles('181a30', '282c48', '3c4060', '545878', '74708c', '9c8c98'), kick=cobbles('1c1c34', '30304c', '484868', '646484', '888098', 'b09ca0'))
F_ = dict(sootport=('0e1022', '201c30', '3c3444'), match=('0c0e20', '1a1d38', '343a5c'), kick=('0e1022', '201f3a', '3c3c5c'))
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in F_.items()}; low.NEAR |= {p: q[:2] for p, q in F_.items()}; low.RAYS |= dict(sootport=('ffc878', 610, 4, 60, 4), match=('ffc878', 420, 4, 60, 4), kick=('fce0a8', 460, 4, 66, 5))
ALL = ('sootport', 'match', 'kick'); SHADE = dict(sootport='0c0e1c', match='0a0c1a', kick='0c0e1c'); MORE = dict(sootport={}, match={'1': 1, '2': 2, '3': 3}, kick={'foot': True})


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); fn = globals()[f'far_{place}']
    for k, v in MORE[place].items(): fn(v); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{k}_far.png')
    fn()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
