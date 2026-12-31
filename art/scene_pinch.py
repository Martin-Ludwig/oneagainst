"""Paints the places of the sixtieth act: python3 art/scene_pinch.py [place] [layer]

lowwater       a harbour in which all boats lie in the water up to the rail, and the water comes up to the windows. lowwater_up_far: they are high up again, with ladders
saltworks      the inside of a white tower: hills of salt, and tally marks up to the ceiling
catchoftheday  the net at the head of the pier in the evening, full of fish, and one light. _dark_far: the light is out"""
import sys
import numpy as np
import scene_spoon as sp
from scene_ladle import *

low.SCRIPT = 'scene_pinch.py'
low.SEA = low.SEA | {'psal': (R('8c9cbc', 'c8d4e8', 'f4f8fc', 'ffffff'), .3, .04), 'pblu': (R('1c4464', '3c7ca0', '80bcd0', 'd4f0f0'), .4, .03), 'pora_': (R('8c4c1c', 'd8843c', 'fcbc74', 'fff0cc'), .4, .03), 'prop': (R('5c4430', '9c7c50', 'd4b47c', 'f8e8bc'), .05, .10)}


def boat(img, x, y, s, col, up, d=1, ladder=False):
    """y is the line of the water. up: 0 it lies in there up to its rail, 1 it stands high above it."""
    lift = 26 * up * s + 2; top = y - lift; w = lambda t: 40 * s - 13 * s * t; t = clamp((YY - top) / (32 * s)); m = lambda g: (YY > top - g) & (YY < y + g * 0) & (np.abs(XX - x) < w(t) + g); img[m(1.6)] = C(INK); img[m(0)] = C(col); img[m(0) & (YY < top + 4 * s)] = C('fffaf0'); img[m(0) & (np.abs(YY - top - 12 * s) < .8)] = C(col) * .74
    box(img, x - 16 * s * d - 11 * s, top - 20 * s, x - 16 * s * d + 11 * s, top, INK); box(img, x - 16 * s * d - 9.6 * s, top - 18.6 * s, x - 16 * s * d + 9.6 * s, top - 1, 'f4e4c4'); [img.__setitem__(el(x - 16 * s * d + a * s, top - 9 * s, 3.4 * s, 3.4 * s), C('3c6c8c')) for a in (-5, 5)]; box(img, x - 16 * s * d - 13 * s, top - 23 * s, x - 16 * s * d + 13 * s, top - 19 * s, INK)
    box(img, x + 8 * s * d - 1.4 * s, top - 58 * s, x + 8 * s * d + 1.4 * s, top, '74503c'); f = (YY > top - 58 * s) & (YY < top - 46 * s) & ((XX - x - 8 * s * d) * d > 0) & ((XX - x - 8 * s * d) * d < 17 * s); img[f] = C('f0b04c')
    if ladder: a = x + 30 * s * d; [box(img, a + u - .9, top - 3, a + u + .9, y + 4, '4c3830') for u in (0, 7 * s)]; [box(img, a, v, a + 7 * s, v + 1.6, '4c3830') for v in np.arange(top, y, 6 * s)]
    img[(np.abs(XX - x) < w(clamp(lift / (32 * s))) + 9) & (YY >= y - .8) & (YY < y + 2.4)] = C('ecfaf8')


def far_lowwater(kind=''):
    up = 1 if kind == 'up' else 0; img = np.zeros((H, W, 3)); air(img, '5090b4', 'acd4dc', 'f4ecd0', 120); hor = 116; img[(YY > 110 - 10 * noise(H, W, 80, 2, 5)) & (XX > 400) & (YY < 118)] = C('94b8a4'); lighthouse(img, 610, 120, 1.3, C('fffaf0'), C('fffbd0')); water(img, hor, 216, 6); y0 = 172 if up else 188; town(img, y0 - 18 if up else y0 + 8)
    if up: quay(img, 0, 250, y0 - 16, 200, 1)
    else:                                                                     # the water stands in front of the doors
        q = (YY > y0 - 20 + 1.2 * np.sin(XX / 9)) & (XX < 262); img[q] = ramp(clamp((YY - y0 + 20) / 50), [(0, '88c4cc'), (1, '3c84a0')])[q]; img[(np.abs(YY - y0 + 20 - 1.2 * np.sin(XX / 9)) < 1.) & (XX < 262)] = C('ecfaf8')
    for x, y, s, c, d in ((330, 138, .62, 'e08c44', 1), (520, 142, .7, '6c9c74', -1), (424, 164, 1., '4c94bc', 1), (690, 170, 1.12, 'a878ac', -1), (566, 194, 1.36, 'e0a048', 1), (290, 200, 1.3, '5c9c94', -1)): boat(img, x, y, s, c, up, d, up and s > .9)
    box(img, 0, 205, W, 216, '8c7868'); box(img, 0, 205, W, 207.4, 'dcc8a8'); finish(img, 'lowwater', .45, .10)


def tally(img, x, y, k, c):
    [box(img, x + 5 * i * k, y, x + 5 * i * k + 1.6, y + 13 * k, c) for i in range(4)]; beam(img, x - 3 * k, y + 11 * k, x + 18 * k, y + 2 * k, .9, c, c)


def salt_(img, x, foot, w, h, seed=1):
    m = lambda g: YY > foot - h * np.exp(-((XX - x) / (w * .5)) ** 2) * (1 + .05 * np.sin(XX / 7 + seed)) - g; q = np.abs(XX - x) < w; img[m(1.8) & q & ~m(0) & (YY < foot)] = C('6c80a8'); t = clamp((YY - foot + h) / h + .3 * (XX - x) / w + .16 * (noise(H, W, 9, 2, seed) - .5)); f = m(0) & q & (YY < foot); img[f] = ramp(t, [(0, 'ffffff'), (.5, 'e4ecf8'), (1, 'b0c0dc')])[f]


def far_saltworks():
    img = np.zeros((H, W, 3)); n = noise(H, W, 70, 4, 60); u = (XX - 384) / 384; img[:] = ramp(clamp(np.abs(u) ** 1.6 * .8 + .24 * (n - .5) + .12 * YY / H), [(0, 'a4b4d0'), (.6, '7c90b8'), (1, '4c608c')]); [img.__setitem__(np.abs(YY - y - 9 * u * u) < 1, C('6c80ac')) for y in range(26, 200, 26)]
    for r in range(7): [img.__setitem__((np.abs(XX - 384 - 384 * np.sin(a)) < 1) & (YY > 26 * r + 9 * u * u) & (YY < 26 * r + 26 + 9 * u * u), C('6c80ac')) for a in np.arange(-1.5 + .12 * (r % 2), 1.5, .24)]
    r = np.random.default_rng(6)
    for i in range(9):
        for j in range(5):
            x = 34 + 80 * i + 8 * (j % 2)
            if abs(x - 384) < 66 or r.random() < .08: continue
            tally(img, x, 12 + 27 * j + 9 * ((x - 384) / 384) ** 2, .9, 'dce8f8')
    # light falls through the holes of the lid
    box(img, 322, 0, 446, 9, INK); [box(img, x - 6, 0, x + 6, 8, 'fffbe0') for x in (340, 362, 384, 406, 428)]; [beam_(img, x, 8, 206) for x in (340, 384, 428)]; [salt_(img, *q) for q in ((130, 208, 170, 84, 1), (640, 208, 180, 96, 2), (384, 210, 190, 58, 3), (20, 212, 120, 56, 4), (760, 212, 110, 60, 5), (270, 214, 110, 30, 6), (520, 214, 120, 34, 7))]
    # a shovel in one of the hills, and a ladder
    beam(img, 246, 120, 226, 176, 2, '8c5c3c', 'c08c58'); box(img, 216, 172, 234, 192, INK); box(img, 218, 174, 232, 190, '7c94b4'); [beam(img, a, 70, a - 14, 176, 1.6, '8c5c3c', 'c08c58') for a in (560, 578)]; [box(img, 557 - 14 * t, 70 + 106 * t, 577 - 14 * t, 72.6 + 106 * t, 'a87448') for t in np.arange(.08, .95, .11)]; box(img, 0, 208, W, 216, 'd4dcec'); finish(img, 'saltworks', .45, .10)


def beam_(img, x, y0, y1): w = 5 + (YY - y0) * .16; m = (np.abs(XX - x - (x - 384) * (YY - y0) * .004) < w) & (YY > y0) & (YY < y1); img[m] = img[m] * .86 + C('fffbe8') * .14


def fish_(img, x, y, s, d, c):
    q = lambda g: (np.hypot((XX - x) / (8 * s + g), (YY - y) / (4.6 * s + g)) < 1) | ((np.abs(YY - y) < ((x - XX) * d - 6 * s) * .7 + g) & ((x - XX) * d > 6 * s - g) & ((x - XX) * d < 13 * s + g)); img[q(1.2)] = C(INK); img[q(0)] = C(c); img[el(x + 4 * d * s, y - 1 * s, 1.4 * s, 1.4 * s)] = C('ffffff'); img[el(x + 4.4 * d * s, y - 1 * s, .8 * s, .8 * s)] = C(INK)


def far_catchoftheday(kind=''):
    dark = kind == 'dark'; img = np.zeros((H, W, 3)); air(img, '1c2454', '504c88', 'c08ca0', 130) if dark else air(img, '2c3870', '7868a4', 'f0b498', 130); water(img, 128, 216, 4, [(0, 'a88cb0'), (.4, '4c6498'), (1, '283c70')]); lighthouse(img, 92, 132, 1., C('dcd4e4'), C('fff0b0'))
    # two posts of the pier with a wide net between them, and in the net is the whole audience
    for x in (196, 572): box(img, x - 8, 26, x + 8, 214, INK); box(img, x - 6, 28, x + 6, 214, '8c6048'); box(img, x - 6, 28, x - 3, 214, 'c89468'); box(img, x - 11, 22, x + 11, 30, INK); box(img, x - 9, 24, x + 9, 28, 'e0b078')
    sag = 40 + 150 * np.sqrt(clamp(1 - ((XX - 384) / 182) ** 2)); net = (np.abs(XX - 384) < 180) & (YY > 40 + 20 * (1 - ((XX - 384) / 182) ** 2)) & (YY < np.minimum(sag, 196)); img[net] = img[net] * .8 + C('20305c') * .2; r = np.random.default_rng(60)
    if not dark: glow(img, 384, 120, 150, 'ffe8a8', .55)
    for i in range(34): a = r.uniform(-150, 150); b = r.uniform(82, 180); abs(a) / 182 < .9 and b < 36 + 150 * np.sqrt(1 - (a / 182) ** 2) and fish_(img, 384 + a, b, r.uniform(.8, 1.25), 1 if a < 0 else -1, ('88b8d4', 'e8b87c', '98ccb4', 'd8a0c0', 'b4b4dc')[i % 5])
    g = (np.abs(np.sin((XX + YY) / 13 * 1.57)) < .10) | (np.abs(np.sin((XX - YY) / 13 * 1.57)) < .10); img[net & g] = img[net & g] * .4 + C('e8d4b0') * .6; e = net ^ (net & np.roll(net, 3, 0) & np.roll(net, -3, 0)); img[e] = C('e8d0a0'); beam(img, 204, 40, 564, 40, 1.8, 'c8a070', 'f0d8a8')
    # a bunting, and boxes to sit on
    for x, s in ((64, 1.), (118, .8), (650, .9), (708, 1.1)): box(img, x - 22 * s, 206 - 30 * s, x + 22 * s, 206, INK); box(img, x - 20 * s, 208 - 30 * s, x + 20 * s, 205, 'a07450'); [box(img, x - 20 * s, y, x + 20 * s, y + 1.6, '6c4838') for y in np.arange(216 - 30 * s, 204, 10)]
    box(img, 0, 205, W, 216, '7c5c5c'); box(img, 0, 205, W, 207.4, 'c89c84'); dark and img.__imul__(np.array([.66, .70, .86])); finish(img, 'catchoftheday', .45, .10)


def barrels(seed=1):
    """A tub full of water and a teacup for baling."""
    def paint(c): c.hull((0, 11, 0), drum(11, 14, 22, 15.6), 'mwoo'); [c.hull((0, y, 0), drum(1.2, r, 22), 'tbra') for y, r in ((5, 15), (17, 16))]; c.blob((0, 21, 0), (14, 2, 14), 'pblu'); c.hull((14, 27, 6), drum(4, 4, 18, 6), 'mcre', R=rot('z', -24))
    return 56, 48, 28, 10, paint, None


def saltsack(seed=1):
    def paint(c): c.blob((0, 11, 0), (15, 12, 12), 'mcre'); c.hull((0, 21, 0), drum(3, 9.6, 20, 11.6), 'mcre'); c.blob((0, 23, 0), (9.6, 5, 9.6), 'psal'); [c.hull((x, 2, z), slab(2, 2, 2, .4), 'psal') for x, z in ((-18, 7), (17, 9), (-12, 14))]
    return 54, 44, 27, 10, paint, None


def ropes(seed=1):
    def paint(c): [c.tube([(11 * np.cos(a), 3 + 4.6 * i, 11 * np.sin(a)) for a in np.linspace(0, 6.283, 22)], [2.8], 'prop') for i in range(4)]; c.hull((18, 9, 0), slab(6, 9, 6, .5), 'mwoo')
    return 58, 40, 27, 10, paint, None


low.PLACES |= {'lowwater': ('a4b4b8', 'fff4d4', '283c54', '9c8c84', [(barrels, 8, 1.4, 1), (ropes, 716, 1.3, 1)]), 'saltworks': ('b8c0d4', 'fffaf0', '384464', 'd4dcec', [(saltsack, 8, 1.5, 1), (saltsack, 716, 1.4, 2)]), 'catchoftheday': ('9488ac', 'ffe4b0', '20284c', '7c5c5c', [(ropes, 8, 1.4, 1), (barrels, 716, 1.3, 1)])}
low.FLOORS |= dict(lowwater=wide('3c4850', '645c5c', '8c7c70', 'b09c88', 'e0d0b4'), saltworks=slabs('5c6c94', '8c9cc0', 'b0c0dc', 'd4e0f0', 'fcfeff'), catchoftheday=wide('2c2444', '4c3c58', '6c5468', '8c7078', 'c0a098'))
q1 = {'lowwater': ('283844', '4c6470', '84989c'), 'saltworks': ('4c5c84', '94a8cc', 'f0f6ff'), 'catchoftheday': ('201c3c', '443858', '7c647c')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q1.items()}; low.NEAR |= {p: q[:2] for p, q in q1.items()}; low.RAYS |= dict(lowwater=('fff4d4', 600, 5, 70, 5), saltworks=('ffffff', 384, 5, 60, 5), catchoftheday=('ffe8b0', 384, 4, 60, 5))
sp.ALL = ALL = ('lowwater', 'saltworks', 'catchoftheday'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q1.items()}}; sp.MORE = {**sp.MORE, 'lowwater': {'up': 'up'}, 'saltworks': {}, 'catchoftheday': {'dark': 'dark'}}; sp.far_lowwater, sp.far_saltworks, sp.far_catchoftheday = far_lowwater, far_saltworks, far_catchoftheday


if __name__ == '__main__': main(ALL, globals())
