"""Paints the places of the forty-fifth act: python3 art/scene_title.py [place] [layer]

pins      the gate of a castle that is a sewing basket, needles stick everywhere like lances, and every window has a light. _dark_far: afterwards
ribbons   a bright hall full of ribbons, with hundreds of candles. _dark_far: one candle was blown out, and then all the others"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *

low.SCRIPT = 'scene_title.py'
low.SEA = low.SEA | {'wick': (R('5c3418', '9c6830', 'd8a45c', 'fcdc9c'), .1, .06), 'reelt': (R('14484c', '247c7c', '54b8ac', 'a8ecd4'), .3, .03), 'reelp': (R('3c1c50', '6c3c88', 'a06cbc', 'd8acec'), .3, .03), 'reelg': (R('6c4414', 'b07c28', 'e8bc54', 'fcecac'), .3, .03), 'pinb': (R('343c58', '7c88a8', 'c4d0e4', 'ffffff'), 1.3, .02), 'candl': (R('a89c98', 'd8d0c4', 'f8f0e0', 'ffffff'), .1, .05)}


def candle(img, x, y, k=1., lit=True):
    """A birthday candle on a button."""
    img[quad(x - 2 * k, y - 15 * k, x + 2 * k, y)] = C('d8d0c4'); img[quad(x - 2 * k, y - 15 * k, x - .4 * k, y)] = C('fffaf0'); img[el(x, y, 5 * k, 1.8 * k)] = C('c49038')
    if lit: img[el(x, y - 19 * k, 2.2 * k, 4 * k)] = C('f89c38'); img[el(x, y - 18.4 * k, 1.4 * k, 2.8 * k)] = C('fff4b8'); glow(img, x, y - 18 * k, 17 * k, 'ffc868', .32)


def wicker(img, x0, y0, x1, y1, a='7c4c28', b='b88044', c='dcac68', dim=1.):
    q = quad(x0, y0, x1, y1); r = np.floor((YY - y0) / 7); w = np.sin((XX - x0) / 9 * np.pi + np.pi * (r % 2)); img[q] = ramp(clamp(.5 + .42 * w - .22 * (((YY - y0) % 7) / 7)), [(0, a), (.55, b), (1, c)])[q] * dim; img[q & ((YY - y0) % 7 < 1)] = C('3c2018') * dim


def pin(img, x, y, l, k, col, tilt=0.):
    """A pin as a lance: x, y the foot."""
    t = clamp((y - YY) / l); u = XX - x - tilt * t * l; m = (np.abs(u) < 1.5 * k) & (YY < y) & (YY > y - l); img[(np.abs(u) < 1.5 * k + 1.2) & (YY < y) & (YY > y - l)] = C('14122a'); img[m] = C('a8b4d0'); img[m & (u < 0)] = C('f0f6ff'); hx_ = x + tilt * l; img[el(hx_, y - l, 6 * k + 1.2, 6 * k + 1.2)] = C('14122a'); img[el(hx_, y - l, 6 * k, 6 * k)] = C(col); img[el(hx_ - 2 * k, y - l - 2 * k, 2.2 * k, 2.2 * k)] = C('fffbe8')


def arch(x, y, w, h): return (np.abs(XX - x) < w) & (YY < y) & ((YY > y - h + w) | (np.hypot(XX - x, YY - y + h - w) < w))


def far_pins(dark=False):
    img = np.zeros((H, W, 3)) + C('161a34'); iron(img, 210, '141834', '232850', 3); L = 0 if dark else 1
    if L: glow(img, 380, 110, 280, 'e8a060', .50)
    # the basket: a wall of wicker with towers made of reels
    d = .42 if dark else 1.
    for x, w, top, c0, c1 in ((206, 28, 60, '3c1c50', 'a06cbc'), (560, 28, 60, '14484c', '54b8ac'), (300, 18, 34, '6c4414', 'e8bc54'), (468, 18, 34, '3c1c50', '9c68b8')):
        img[quad(x - w - 2, top, x + w + 2, 190)] = C('14122a'); q = quad(x - w, top, x + w, 190); img[q] = ramp(clamp(1 - (XX - x + w) / (2 * w) + .16 * np.sin(YY * 1.4)), [(0, c0), (1, c1)])[q] * d; box(img, x - w - 7, top - 7, x + w + 7, top + 2, '3c2418'); box(img, x - w - 6, top - 6, x + w + 6, top, 'c49458' if L else '5c4438'); q = (np.abs(XX - x) < (YY - top + 40) * .8) & (YY < top - 7) & (YY > top - 40); img[q] = C('7c4c8c' if L else '34244c')
        for y in range(top + 22, 170, 34): img[arch(x, y + 9, 6, 19)] = C('3c2018'); img[arch(x, y + 8, 4.6, 16)] = C('fcd070' if L else '1c1c38'); L and glow(img, x, y, 20, 'ffc060', .3)
    wicker(img, 90, 84, 670, 194, dim=d); box(img, 84, 76, 676, 86, '3c2018'); box(img, 84, 78, 676, 84, 'e0b070' if L else '6c5040')
    for x in (124, 164, 240, 520, 600, 644): img[arch(x, 142, 9, 32)] = C('3c2018'); img[arch(x, 141, 7, 28)] = C('fcd070' if L else '1a1c36'); img[(np.abs(XX - x) < .8) & (YY > 114) & (YY < 141)] = C('7c4c28'); L and glow(img, x, 128, 30, 'ffc060', .3)
    # the gate, and a cushion above it. Red belongs to the cloth, so it is plum
    img[arch(380, 200, 47, 98)] = C('3c2018'); img[arch(380, 200, 43, 92)] = C('d8a45c') * d; img[arch(380, 200, 36, 84)] = C('fce0a0' if L else '14142c'); q = arch(380, 200, 36, 84); img[q & (np.abs(XX - 380) > 20)] = C('5c307c' if L else '241c40'); img[q & (np.abs(XX - 380) > 20) & (np.sin(XX * .9) > .3)] = C('8c58b0' if L else '34285c'); L and glow(img, 380, 160, 70, 'ffe0a0', .4)
    img[el(380, 90, 50, 21)] = C('1c1230'); img[el(380, 89, 47, 18)] = C('6c3c88') * d; img[el(368, 82, 28, 8)] = C('a470c0') * d; [pin(img, 380 + a, 84, 34 + b, .8, c, a / 90) for a, b, c in ((-34, 4, 'e8bc54'), (-17, 14, '54b8ac'), (0, 20, 'f4f0e8'), (17, 14, 'e8bc54'), (34, 4, '54b8ac'))]
    # needles along the wall
    for x, l, k, c, t in ((40, 128, 1.2, 'e8bc54', .10), (72, 96, 1., 'a06cbc', -.10), (262, 84, .9, '54b8ac', .08), (316, 74, .8, 'e8bc54', -.06), (444, 74, .8, 'e8bc54', .06), (496, 84, .9, 'a06cbc', -.08), (690, 122, 1.2, '54b8ac', -.12), (656, 90, 1., 'e8bc54', .08)): pin(img, x, 204, l, k, c, t)
    box(img, 0, 200, W, 216, '4c3444'); box(img, 0, 200, W, 201.6, 'a88478' if L else '5c5068'); q = quad(330, 200, 430, 216); img[q] = C('8c58b0' if L else '3c2c5c'); [candle(img, x, 206, .8, bool(L)) for x in (318, 442)]; finish(img, 'pins', .45, .10)


def far_ribbons(dark=False):
    L = not dark; d = .30 if dark else 1.; img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 6); img[:] = ramp(clamp(.25 + YY / 260 + .16 * (n - .5)), [(0, '8c6884'), (.6, 'd8a8a0'), (1, 'fce0b8')]); wicker(img, 0, 0, W, 62, '6c4430', 'a87450', 'd4a070'); img[:] = img * d
    # columns made of reels
    for x, c0, c1 in ((90, '14484c', '7cd4c4'), (232, '6c4414', 'fcd888'), (508, '6c4414', 'fcd888'), (640, '3c1c50', 'c494dc')): w = 17 if 200 < x < 520 else 23; img[quad(x - w - 1.6, 0, x + w + 1.6, 200)] = C('2c1830'); q = quad(x - w, 0, x + w, 200); img[q] = ramp(clamp(1 - (XX - x + w) / (2 * w) + .13 * np.sin(YY * 1.5)), [(0, c0), (1, c1)])[q] * d; [(box(img, x - w - 7, y, x + w + 7, y + 10, '3c2418'), box(img, x - w - 6, y + 1, x + w + 6, y + 8, 'e0b478' if L else '4c3c40')) for y in (40, 186)]
    # ribbons hang from the ceiling in bows
    for x0, x1, y, c in ((-20, 180, 14, '9c5cb4'), (130, 330, 8, '34a498'), (290, 470, 14, '9c5cb4'), (430, 610, 8, 'd8a43c'), (570, 760, 14, '34a498')):
        t = clamp((XX - x0) / (x1 - x0)); e = YY - y - 38 * np.sin(np.pi * t) ** .8; m = (XX > x0) & (XX < x1) & (np.abs(e) < 7.4); img[(XX > x0) & (XX < x1) & (np.abs(e) < 9)] = C('2c1830'); img[m] = C(c) * d; img[m & (e < -3)] = C(c) * d * 1.4; [img.__setitem__((np.abs(XX - x - 3 * np.sin(YY / 13)) < 6) & (YY > y) & (YY < y + 78), C(c) * d * .84) for x in (x1 - 14,)]
    # windows, a mirror of candles, and a table far away
    for x in (160, 300, 440, 574): img[arch(x, 160, 23, 74)] = C('4c2c3c'); img[arch(x, 158, 19, 68)] = C('2c2c54') * (1 if L else .6); img[(np.abs(XX - x) < 1) & (YY > 92) & (YY < 158)] = C('d8a468') * d
    [candle(img, x, y, k, L) for x, y, k in [(q, 176, .8) for q in range(136, 620, 24) if abs(q - 232) > 20 and abs(q - 508) > 20] + [(q, 196, 1.) for q in (60, 124, 196, 268, 472, 544, 604, 676)]]
    # a chandelier made of a button on threads
    x = 370; [img.__setitem__(np.abs(XX - x - a * (YY / 74)) < .9, C('f4dcb0') * d) for a in (-44, 44) if True]; img[(YY > 74) & (np.abs(XX - x) < 46)] = img[(YY > 74) & (np.abs(XX - x) < 46)]; img[el(x, 78, 52, 8)] = C('3c2418'); img[el(x, 77, 50, 6.4)] = C('e8bc54') * d; [candle(img, x + a, 76 + .06 * abs(a), .9, L) for a in (-42, -25, -8, 8, 25, 42)]
    if L: img *= .80; glow(img, 370, 60, 190, 'ffd890', .24); glow(img, 370, 180, 300, 'ffe0b0', .10)
    box(img, 0, 200, W, 216, '7c4c54' if L else '241a34'); box(img, 0, 200, W, 201.6, 'fcd8b0' if L else '4c4060'); finish(img, 'ribbons', .45, .10)


# ---------------------------------------------------------------- what stands there

def cushion(seed=1):
    def paint(c):
        c.blob((0, 13, 0), (22, 14, 17), 'reelp'); [c.tube([(0, 26, 0), (15 * np.cos(a), 20, 13 * np.sin(a)), (20 * np.cos(a), 8, 16 * np.sin(a))], [1], 'reelg') for a in np.arange(.4, 6.5, 1.05)]
        for x, z, l, m in ((-9, 4, 22, 'reelg'), (-2, 0, 30, 'reelt'), (7, 3, 24, 'reelg'), (13, -4, 17, 'candl')): c.tube([(x * .8, 18, z), (x * 1.3, 24 + l, z)], [1], 'pinb'); c.blob((x * 1.3, 25 + l, z), 3, m)
    return 62, 76, 30, 12, paint, None


def reels(seed=1):
    def paint(c):
        for x, y, z, r, h, m in ((-7, 0, 0, 13, 12, 'reelt' if seed % 2 else 'reelp'), (-6, 28, 0, 10, 9, 'reelg'), (17, 0, 6, 9, 8, 'reelp' if seed % 2 else 'reelt')): c.hull((x, y + 2, z), drum(2, r, 24), 'wick'); c.hull((x, y + h + 3, z), drum(h, r * .74, 22), m); c.hull((x, y + 2 * h + 4, z), drum(2, r, 24), 'wick')
        c.tube([(22, 6, 12), (28, 2, 14), (20, 1.4, 20), (6, 1.4, 18)], [1.1], 'reelp' if seed % 2 else 'reelt')
    return 64, 68, 26, 12, paint, None


def pinlamp(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 50, 0)], [1.7], 'pinb'); c.hull((0, 2, 0), drum(2, 8, 20, 6), 'reelg'); c.hull((0, 50, 0), drum(1.4, 7, 18), 'reelg'); [c.tube([(x, 51, 0), (x, 60, 0)], [1.8], 'candl') for x in (-4, 4)]; [c.blob((x, 63, 0), (1.7, 3, 1.7), 'mglow') for x in (-4, 4)]
    return 46, 82, 22, 10, paint, None


def buttons(seed=1):
    def paint(c): [c.hull((x, y, z), drum(2, r, 26), m) for x, y, z, r, m in ((0, 2, 0, 15, 'reelg'), (2, 6, 1, 14, 'reelt'), (-2, 10, 0, 14.4, 'candl'), (1, 14, 1, 13, 'reelp'))]; c.hull((20, 11, 6), drum(2, 11, 24), 'reelg', R=rot('z', 66) @ rot('y', 10)); [c.blob((1 + a, 16.4, 1 + b), 1.4, 'msoot') for a in (-3, 3) for b in (-3, 3)]
    return 64, 40, 24, 12, paint, None


low.PLACES |= {'pins': ('6c5878', 'bc8c88', '161430', '4c3c58', [(reels, 6, 1.35, 1), (pinlamp, 172, .58, 1), (cushion, 610, .72, 1), (buttons, 716, 1.25, 2)]),
               'ribbons': ('c49498', 'f4ccac', '241830', '7c5460', [(buttons, 6, 1.35, 1), (pinlamp, 172, .58, 1), (reels, 612, .70, 2), (cushion, 716, 1.2, 2)])}


def cloth(a, *c, run=None):
    """Woven, with a runner of velvet in the middle."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (3 + d * .10); v = np.log(d) * 13; k = np.sin(u * 3.14) * np.sin(v * 3.14); img = g['pick'](.50 + .12 * k + .10 * (g['fine'] - .5) + .20 * (g['mid_'] - .5) + .16 * g['pool'], *c)
        if run: e = np.abs(xx - g['w'] / 2) / (120 + d * 2.2); m = e < 1; img[m] = g['pick'](.5 + .12 * k + .16 * (g['mid_'] - .5) + .14 * g['pool'], *run)[m]; img[np.abs(e - .95) < .02] = C('dcac50')
        return img
    return paint


low.FLOORS |= dict(pins=cloth('241c34', '2c2440', '443658', '5c4c70', '7c688c', 'a08cac'), ribbons=cloth('4c2c3c', '6c4450', '8c5c60', 'ac7c74', 'd0a08c', 'f0c8a8', run=('3c1c50', '542c6c', '6c3c88', '8c58a8', 'b484cc')))
F_ = dict(pins=('161430', '34284c', '6c5880'), ribbons=('241830', '5c3850', 'a8707c'))
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in F_.items()}; low.NEAR |= {p: q[:2] for p, q in F_.items()}; low.RAYS |= dict(pins=('ffd090', 380, 4, 70, 5), ribbons=('fff0c8', 380, 5, 80, 6))
sp.ALL = ALL = ('pins', 'ribbons'); sp.SHADE = dict(pins='141228', ribbons='28182c'); sp.MORE = dict(pins={'dark': True}, ribbons={'dark': True}); sp.far_pins, sp.far_ribbons = far_pins, far_ribbons


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
