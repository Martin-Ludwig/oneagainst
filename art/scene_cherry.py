"""Paints the places of the fifty-sixth act: python3 art/scene_cherry.py [place] [layer]

villagebefore  five houses in the morning sun. There is no number on any door, and the bunting is only half up
firstrow       four benches around a ring of chalk, with a crowd of hats. Nobody sees a face
notmet         the same ring from the other side: a table with a cake, and one chair"""
import sys
import numpy as np
import scene_spoon as sp
from scene_knock import *
from scene_jar import INK

low.SCRIPT = 'scene_cherry.py'
low.SEA = low.SEA | {'vgrn': (R('2c5c3c', '549048', '98c464', 'd8ec98'), .05, .10), 'vsto': (R('8c7870', 'bca894', 'e4d4b8', 'fff8e4'), .05, .08), 'vwhi': (R('b0a4a0', 'e8dcc8', 'fffaec'), .1, .03)}
_C = C
C = lambda c: _C(c) if isinstance(c, str) else np.asarray(c, float)
FL = ('3ca49c', 'f0bc40', 'e890a8', '6c98d8')


def morning(img, y0=206):
    n = noise(H, W, 90, 4, 95); img[:] = ramp(clamp(YY / 190 + .12 * (n - .5)), [(0, '74b8dc'), (.55, 'b4e0e4'), (1, 'fff0c8')])
    for x, y, r in ((90, 34, 26), (126, 40, 20), (62, 44, 17), (430, 22, 20), (462, 28, 25), (640, 52, 22), (670, 56, 17)): img[el(x, y, r * 1.5, r * .55)] = C('fffdf0')
    glow(img, 610, 30, 260, 'fff4c0', .5)
    for a, b, c, h, s in ((.013, 1., '8cc4a0', 60, 118), (.019, 3., '6cb088', 40, 146)): m = YY > s - h * .4 * np.sin(XX * a + b); img[m] = (C(c) + (C('e4f4c8') - C(c)) * clamp((YY - s) / 90)[..., None] * .5)[m]
    m = YY > 176 + 4 * np.sin(XX / 60); img[m] = ramp(clamp((YY - 172) / 40 + .3 * (n - .5)), [(0, 'b4dc78'), (1, '78b454')])[m]


def house_(img, x, foot, w, h, wall, roof, door, side=1, light=True):
    """A house with a door that has no number yet, only an empty sign."""
    box(img, x - w / 2 - 2, foot - h - 2, x + w / 2 + 2, foot + 1, INK); m = (np.abs(XX - x) < w / 2) & (YY > foot - h) & (YY < foot); img[m] = ramp(clamp((XX - x) / w * -side + .5), [(0, wall[0]), (.6, wall[1]), (1, wall[2])])[m]; img[m & (YY < foot - h + 6)] *= .82
    for x_ in (x - w / 2 + 2, x + w / 2 - 6): box(img, x_, foot - h, x_ + 4, foot, wall[0])
    rh = w * .52; d = np.abs(XX - x) / (w / 2 + 12); r = (YY < foot - h + 5) & (YY > foot - h + 3 - rh * (1 - d)) & (d < 1); img[(YY < foot - h + 7.5) & (YY > foot - h - .6 - rh * (1 - d) * 1.02) & (d < 1.03)] = C(INK); img[r] = ramp(clamp((foot - h + 5 - YY) / rh), [(0, roof[0]), (.5, roof[1]), (1, roof[2])])[r]; img[r & (((YY - foot + h) % 7) < 1.3)] *= .84; img[r & (np.abs((XX + 6 * (np.floor((YY - foot + h) / 7) % 2)) % 12) < 1)] *= .88
    box(img, x + w * .26, foot - h - rh * .9, x + w * .26 + 10, foot - h - rh * .30, INK); box(img, x + w * .26 + 1.6, foot - h - rh * .9 + 1.6, x + w * .26 + 8.4, foot - h - rh * .36, 'c8b8a4')
    dx = x - w * .18 * side; box(img, dx - 11, foot - 38, dx + 11, foot, INK); box(img, dx - 9, foot - 36, dx + 9, foot, door); box(img, dx - 9, foot - 36, dx - 7, foot, '94c4b4'); box(img, dx - 6, foot - 33, dx + 6, foot - 25, INK); box(img, dx - 5, foot - 32, dx + 5, foot - 26, 'fffaec'); img[el(dx + 5.4, foot - 17, 1.5, 1.5)] = C('f8d060')
    wx = x + w * .22 * side; box(img, wx - 12, foot - 37, wx + 12, foot - 17, INK); box(img, wx - 10, foot - 35, wx + 10, foot - 19, 'fff0b0' if light else 'a4d8e4'); box(img, wx - .9, foot - 35, wx + .9, foot - 19, 'fffaec'); box(img, wx - 10, foot - 27.6, wx + 10, foot - 26, 'fffaec'); box(img, wx - 14, foot - 16, wx + 14, foot - 11, INK); box(img, wx - 13, foot - 15, wx + 13, foot - 12, 'a86c44'); [img.__setitem__(el(wx + d_, foot - 17, 3, 2.6), C(c)) for d_, c in ((-9, 'f0a0b8'), (-3, 'fce080'), (3, 'f0a0b8'), (9, 'fce080'))]


def flags_(img, a, b, sag, n, loose=False):
    """A string of pennants from a to b. loose: its end still hangs down."""
    t = np.linspace(0, 1, 90); P = np.stack([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 4 * sag * t * (1 - t)], 1)
    for p, q in zip(P[:-1], P[1:]): beam(img, *p, *q, .9, '7c5c4c', '7c5c4c')
    for i in range(n): x, y = P[int((i + .6) / (n + .2) * 89)]; k = 7.4; m = lambda g: (np.abs(XX - x) < (k + g) * (1 - (YY - y) / (15 + g))) & (YY > y - g) & (YY < y + 15 + g); img[m(1.4)] = C(INK); img[m(0)] = C(FL[i % 4]); img[m(0) & (YY < y + 2)] = clamp(C(FL[i % 4]) * 1.25)


WALLS = [(('d0b490', 'f4e4c0', 'fffaea'), ('8c4c3c', 'c4785c', 'e8a884'), '3c8c84'), (('a4b8b4', 'd8e8dc', 'f8fff4'), ('34546c', '5484a0', '8cb8cc'), 'c07c3c'), (('d8a87c', 'f4d0a0', 'fff0cc'), ('4c6c44', '7ca060', 'b4cc84'), '6c5ca0'), (('c8a4a8', 'f0d0cc', 'fff0ec'), ('5c4870', '8c70a0', 'bca0c8'), '3c74a0'), (('d0c490', 'f4ecb8', 'fffce4'), ('8c5c34', 'c8904c', 'ecc484'), '4c8c54')]


def far_villagebefore():
    img = np.zeros((H, W, 3)); morning(img)
    for i, (x, w, h, s) in enumerate(((60, 96, 56, 1), (196, 88, 64, -1), (384, 108, 62, 1), (560, 90, 66, 1), (694, 98, 56, -1))): house_(img, x, 200, w, h, *WALLS[i], side=s)
    # a well without a bucket, and bunting that is only half up
    box(img, 280, 176, 316, 204, INK); m = (np.abs(XX - 298) < 16) & (YY > 178) & (YY < 204); img[m] = ramp(clamp((XX - 282) / 32), [(0, '94887c'), (.6, 'd0c4ac'), (1, 'a89c8c')])[m]; img[m & ((YY % 8 < 1) | (np.abs((XX + 5 * (np.floor(YY / 8) % 2)) % 11) < 1))] *= .84; [box(img, x, 146, x + 4, 178, INK) or box(img, x + 1, 147, x + 3, 178, 'a87044') for x in (281, 311)]; beam(img, 272, 152, 298, 134, 4, 'a86c48', 'd8a070'); beam(img, 324, 152, 298, 134, 4, 'a86c48', 'd8a070')
    flags_(img, (52, 108), (206, 98), 18, 9); flags_(img, (206, 98), (384, 84), 22, 10); flags_(img, (384, 84), (470, 196), 26, 6)
    box(img, 468, 128, 473, 204, INK); box(img, 469, 129, 472, 204, 'a87044'); box(img, 0, 203, W, 216, '78b454'); box(img, 0, 203, W, 205, 'cce894'); finish(img, 'villagebefore', .45, .10)


def hatrow(img, y, x0, x1, step, seed=0, k=1.):
    """Shoulders and hats of a row that looks to the ring. All are seen from behind."""
    r = np.random.default_rng(seed)
    for i, x in enumerate(np.arange(x0, x1, step)):
        x += r.uniform(-3, 3); y_ = y + r.uniform(-3, 3); c = ('5470a0', 'a87048', '4c9080', '8c689c', 'c8a050')[int(r.integers(5))]; d = ('34507c', '6c4430', '2c6054', '5c3c74', 'e0c068')[int(r.integers(5))]; q = el(x, y_ + 26 * k, 15 * k, 17 * k); img[el(x, y_ + 26 * k, 16.6 * k, 18.6 * k)] = C(INK); img[q] = C(c); img[q & (XX > x + 5 * k)] = clamp(C(c) * 1.2)
        img[el(x, y_ + 5 * k, 9.4 * k, 9 * k)] = C(INK); img[el(x, y_ + 5 * k, 8 * k, 7.6 * k)] = C(('6c4430', 'c89c5c', '4c342c')[int(r.integers(3))])
        w, h = (9, 15) if i % 3 == 0 else (10, 9); e = lambda g: el(x, y_, (15 + g) * k, (3.4 + g) * k); t = lambda g: (np.abs(XX - x) < (w + g) * k) & (YY > y_ - (h + g) * k) & (YY < y_); img[e(1.4) | t(1.4)] = C(INK); img[e(0) | t(0)] = C(d); img[t(0) & (YY > y_ - 5 * k)] = C('f4e0a8'); img[t(0) & (XX < x - w * k * .5) & (YY < y_ - 5 * k)] = clamp(C(d) * 1.3)


def benchrow(img, x, y, w): box(img, x - w / 2 - 2, y - 2, x + w / 2 + 2, y + 9, INK); box(img, x - w / 2, y, x + w / 2, y + 7, 'c88c54'); box(img, x - w / 2, y, x + w / 2, y + 2, 'f0c48c'); [box(img, x_ - 3, y + 8, x_ + 3, y + 20, INK) or box(img, x_ - 1.6, y + 8, x_ + 1.6, y + 19, '8c5c3c') for x_ in (x - w / 2 + 12, x + w / 2 - 12)]


def far_firstrow():
    img = np.zeros((H, W, 3)); morning(img)
    for i, (x, w, h, s) in enumerate(((40, 80, 44, 1), (236, 74, 48, -1), (560, 78, 46, 1), (716, 76, 44, -1))): house_(img, x, 160, w, h, *WALLS[(i + 1) % 5], side=s)
    m = YY > 158; img[m] = ramp(clamp((YY - 158) / 50), [(0, 'c8e88c'), (1, '88bc5c')])[m]; flags_(img, (60, 74), (384, 58), 24, 17); flags_(img, (384, 58), (712, 74), 24, 17)
    box(img, 381, 50, 387, 160, INK); box(img, 382, 51, 386, 160, 'a87044'); hatrow(img, 146, 80, 340, 28, 3, .86); hatrow(img, 146, 436, 700, 28, 5, .86); [benchrow(img, x, 178, 236) for x in (208, 566)]
    # one of them stands on the bench, and hands are in the air
    for x, a in ((120, -.3), (206, .2), (292, .3), (470, -.2), (552, .3), (640, -.1)): beam(img, x, 164, x + 26 * np.sin(a), 118, 4.4, INK, INK); beam(img, x, 164, x + 26 * np.sin(a), 118, 2.8, '4c7ca8', '6c9cc4'); img[el(x + 26 * np.sin(a), 114, 4.6, 4.6)] = C('d8a478')
    box(img, 0, 206, W, 216, '88b85c'); box(img, 0, 205, W, 206.6, 'd4ec98'); finish(img, 'firstrow', .45, .10)


def far_notmet():
    img = np.zeros((H, W, 3)); morning(img)
    for i, (x, w, h, s) in enumerate(((70, 84, 48, 1), (690, 88, 50, -1), (216, 70, 40, -1))): house_(img, x, 168, w, h, *WALLS[(i + 3) % 5], side=s)
    m = YY > 166; img[m] = ramp(clamp((YY - 166) / 44), [(0, 'd4ec98'), (1, '90c464')])[m]; flags_(img, (90, 78), (384, 56), 22, 14); flags_(img, (384, 56), (672, 80), 22, 14); hatrow(img, 160, 116, 230, 27, 8, .74); hatrow(img, 160, 560, 660, 27, 9, .74); [benchrow(img, x, 188, 128) for x in (172, 612)]
    table = np.zeros((H, W, 3)) - 1
    # the table with the cake, a cloth over it, and one chair
    [box(table, x, 176, x + 5, 206, INK) for x in (338, 446)]; q = quad(328, 146, 462, 182); table[quad(326, 144, 464, 184)] = C(INK); table[q] = C('fffaf0'); table[q & (YY > 176 - 3 * np.abs(np.sin((XX - 328) / 9)))] = C('8cc8c8'); table[q & (np.abs((XX - 328) % 26 - 13) < 1.4)] *= .93
    ell = lambda x, y, a, b, c: table.__setitem__(el(x, y, a, b), C(c)); ell(394, 145, 36, 6, INK); ell(394, 144, 34, 4.8, 'dce8f0'); box(table, 368, 116, 420, 143, INK); box(table, 370, 118, 418, 141, 'f4d0a0'); box(table, 370, 126, 418, 131, 'e08c98'); box(table, 368, 112, 420, 121, INK); box(table, 370, 113.6, 418, 120, 'fffaf4'); [ell(x, 121, 4, 4.6, 'fffaf4') for x in (374, 384, 394, 404, 414)]; [(ell(x, 109, 4.4, 4.4, INK), ell(x, 109, 3.2, 3.2, 'e87898'), beam(table, x, 106, x + 3, 100, .8, '5c8c3c', '5c8c3c')) for x in (376, 394, 412)]
    box(table, 480, 142, 484, 206, INK); box(table, 484, 172, 510, 178, INK); [box(table, x, 176, x + 4, 206, INK) for x in (482, 505)]; box(table, 481, 143, 483.4, 206, 'c88c54'); box(table, 484, 173.4, 509, 176.8, 'e8b880'); [box(table, 480, y, 487, y + 6, INK) or box(table, 481, y + 1, 486, y + 5, 'e8b880') for y in (146, 156)]
    d = 56; m = np.roll(table[..., 0] >= 0, -d, 1); glow(img, 400 - d, 120, 160, 'fff8d0', .5); img[m] = np.roll(table, -d, 1)[m]
    box(img, 0, 206, W, 216, '90c060'); box(img, 0, 205, W, 206.6, 'dcf0a0'); finish(img, 'notmet', .45, .10)


def tub(seed=1):
    """Flowers in a wooden tub."""
    def paint(c):
        c.hull((0, 9, 0), drum(9, 14, 24, 16), 'jwoo'); r = np.random.default_rng(seed); [c.blob((x, 20 + r.uniform(0, 5), z), (6, 5, 6), 'vgrn') for x, z in ((-9, 0), (0, 5), (9, 0), (0, -6))]
        for i in range(7): a = i * .9; c.blob((11 * np.cos(a), 26 + r.uniform(0, 6), 8 * np.sin(a)), 2.8, ('jlid', 'jin_', 'vwhi')[i % 3])
    return 48, 52, 24, 10, paint, None


def fence(seed=1):
    def paint(c): [c.hull((x, 13, 0), slab(2.8, 13, 1.4, .4), 'vwhi') for x in range(-24, 28, 10)]; [c.hull((x, 27, 0), slab(2, 2, 1.4, .3), 'vwhi', R=rot('z', 45)) for x in range(-24, 28, 10)]; [c.hull((1, y, 1.8), slab(30, 1.6, .8, .3), 'vwhi') for y in (8, 19)]
    return 76, 42, 38, 10, paint, None


def cans(seed=1):
    """Buckets of chalk and a rolled string of pennants."""
    def paint(c): c.hull((-8, 8, 0), drum(8, 7.4, 20, 9), 'jgla'); [c.tube([(-10 + 4 * i, 14, 0), (-12 + 5 * i, 24 + 2 * i, 0)], [1.8], 'vwhi') for i in range(3)]; c.hull((11, 7, 3), drum(3.4, 7, 22), 'jwoo', R=rot('x', 84)); [c.poly([(4 + 8 * i, 3, 9), (11 + 8 * i, 3, 9), (7 + 8 * i, 1, 16)], m, normal=(0, 1, 0)) for i, m in enumerate(('jlid', 'jin_'))]
    return 56, 40, 28, 10, paint, None


low.PLACES |= {'villagebefore': ('d8c890', 'fff4c8', '3c4c34', '78b454', [(tub, 8, 1.4, 1), (fence, 186, .8, 1), (cans, 606, .8, 2), (tub, 716, 1.35, 2)]), 'firstrow': ('c8c484', 'fff4c8', '3c4c34', '88b85c', [(cans, 8, 1.4, 1), (tub, 180, .72, 1), (tub, 610, .72, 2), (fence, 716, 1.2, 2)]), 'notmet': ('c8d090', 'fff8d8', '3c4c34', '90c060', [(fence, 8, 1.2, 1), (tub, 716, 1.35, 2)])}
low.FLOORS |= dict(villagebefore=slabs('8c7c5c', 'b8a47c', 'd4c094', 'e8d8b0', 'fff4d4'), firstrow=slabs('6c8c4c', '8cac5c', 'a4c470', 'bcd888', 'e0f0b4'), notmet=slabs('6c8c4c', '90b460', 'a8c874', 'c0dc8c', 'e4f4b8'))
q0 = {p: ('2c3c2c', '4c6c3c', '8cb058') for p in ('villagebefore', 'firstrow', 'notmet')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= {p: ('fff4c0', 600, 5, 70, 5) for p in q0}
sp.ALL = ALL = ('villagebefore', 'firstrow', 'notmet'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, **{p: {} for p in ALL}}; sp.far_villagebefore, sp.far_firstrow, sp.far_notmet = far_villagebefore, far_firstrow, far_notmet


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
