"""Paints the places of the fifty-second act: python3 art/scene_plank.py [place] [layer]

fullharbour   the harbour of Low Tide while it still had its sea: fresh paint, all boats afloat, chairs on the pier
frontseats    behind the last row of chairs on the same pier, two small fighters at the front
bucketchain   the ramp in the evening: half the sea is gone, and there are boxes with a wave on them

Every place has a second sky `_low`, only the water is another one."""
import sys
import numpy as np
import scene_spoon as sp
from scene_scarf import *
from scene_scarf import INK
from scene_low import lighthouse

low.SCRIPT = 'scene_plank.py'
low.SEA = low.SEA | {'pwoo': (R('5c3c2c', '9c6c44', 'd0a068', 'f4d8a0'), .05, .08), 'pcan': (R('2c5c84', '4c94bc', '94ccdc', 'e0f4f4'), .05, .05), 'pwhi': (R('9ca4b4', 'd8dce0', 'f8f8f4', 'ffffff'), .05, .04), 'pora': (R('a04c18', 'dc8030', 'f8b464', 'ffe4a8'), .3, .04), 'prop_': (R('6c5030', 'ac8c50', 'e0c484', 'fff0c0'), .05, .06), 'pbox': (R('6c5038', 'a88454', 'd8b480', 'f8e0b4'), .02, .06)}
SEA_ = [(0, '8cd4dc'), (.35, '4c9cc0'), (1, '2c6494')]


def air(img, top='4890b0', mid='a8d4dc', end='f0e8c8', hor=126):
    img[:] = ramp(clamp(YY / hor), [(0, top), (.6, mid), (1, end)]); c = clamp((noise(H, W, 90, 4, 12) - .56) * 5) * np.interp(YY, [6, 30, 80, 112], [0, 1, .7, 0]); img[:] = img + (C('fffaf0') - img) * (.8 * c)[..., None]


def water(img, y0, y1, seed=3, cols=SEA_):
    m = (YY > y0) & (YY < y1); t = clamp((YY - y0) / 74); img[m] = ramp(t, cols)[m]; g = noise(H, W, 14, 2, seed); w = np.sin(YY * (1.3 - .6 * t) + 5 * noise(H, W, 34, 2, seed + 1)); img[m & (g > .60) & (w > .5)] = C('f4fcf8') * .97
    box(img, 0, y0 - .8, W, y0 + .8, 'e8f4ec')


def house(img, x, foot, w, h, col, roof, seed=0):
    """A house with fresh paint: one can see it by the light edges."""
    r = 22 + w * .1; t = foot - h; img[(np.abs(XX - x) < (YY - t + r) * (w / 2 + 6) / r) & (YY > t - r) & (YY < t + 1)] = C(INK); img[(np.abs(XX - x) < (YY - t + r - 3) * (w / 2 + 5) / r) & (YY > t - r) & (YY < t - .6)] = C(roof)
    box(img, x - w / 2 - 1.4, t, x + w / 2 + 1.4, foot, INK); box(img, x - w / 2, t + 1.4, x + w / 2, foot, col); box(img, x - w / 2, t + 1.4, x - w / 2 + 3, foot, 'fffaf0'); q = quad(x - w / 2, t + 1.4, x + w / 2, t + 6); img[q] = img[q] * .8
    for i in (-1, 1):
        for y in np.arange(t + 12, foot - 24, 24): a = x + i * w * .23; box(img, a - 6.4, y - 1.4, a + 6.4, y + 13.4, INK); box(img, a - 5, y, a + 5, y + 12, 'fffaf0'); box(img, a - 4, y + 1, a + 4, y + 11, '3c6c8c'); box(img, a - .7, y, a + .7, y + 12, 'fffaf0')
    box(img, x - 6, foot - 19, x + 6, foot, INK); box(img, x - 4.6, foot - 17.6, x + 4.6, foot, roof); img[el(x + 2.4, foot - 9, 1, 1)] = C('f8d078')


def ship_(img, x, y, s, col, sail, d=1):
    """A boat that floats, y is the line of the water."""
    u = (XX - x) * d / s; v = (YY - y) / s; hull_ = lambda g: (v > -8 - .006 * u * u - g) & (v < 4 + g) & (np.abs(u) < 22 - .7 * v + g); m = hull_(1.4 / s); img[m] = C(INK); img[hull_(0)] = C(col); img[hull_(0) & (v < -4.6 - .006 * u * u)] = C('fffaf0')
    img[(np.abs(u) < .9 + .5 / s) & (v < -8) & (v > -46)] = C('74503c'); w = lambda g: (u > 2 - g) & (v > -43 - g) & (v < -12 + g) & (u < 2 + (v + 44) * .62 + g); img[w(1.4 / s)] = C(INK); img[w(0)] = C(sail); img[w(0) & (np.floor(v / 6) % 2 == 0)] = C(sail) * .84
    img[(YY > y + 1) & (np.abs(u) < 26) & (YY < y + 4 * s)] = C('e0f4f0')


def crane(img, x, foot, s, d, c='e0a048'):
    box(img, x - 4 * s, foot - 72 * s, x + 4 * s, foot, INK); box(img, x - 2.6 * s, foot - 70 * s, x + 2.6 * s, foot, c); beam(img, x - 14 * d * s, foot - 60 * s, x + 50 * d * s, foot - 88 * s, 1.8 * s, c, 'f8d890'); box(img, x + 46 * d * s - .8, foot - 86 * s, x + 46 * d * s + .8, foot - 50 * s, INK); box(img, x - 8 * s, foot - 74 * s, x + 8 * s, foot - 60 * s, INK); box(img, x - 6.6 * s, foot - 72.6 * s, x + 6.6 * s, foot - 61.4 * s, 'fffaf0')


ROW = ((26, 46, 74, 'e8b4a0', '8c5c48'), (74, 46, 60, 'a8c8a0', '58707c'), (124, 50, 82, 'f0d08c', '8c6848'), (174, 44, 62, 'b0b8dc', '58648c'), (218, 40, 52, 'f4e4c8', '9c6c4c'))


def town(img, foot, x0=0):
    for x, w, h, c, r in ROW: house(img, x0 + x, foot, w, h, c, r)


def quay(img, x0, x1, y0, y1, wet):
    """The wall of the quay. What the water has left is dark and green."""
    box(img, x0, y0 - 5, x1, y0, INK); box(img, x0, y0 - 4, x1, y0 - .6, 'f0dcb0'); q = quad(x0, y0, x1, y1); img[q] = C('a08c80'); r = np.floor((YY - y0) / 9); img[q & (((YY - y0) % 9 < 1) | (np.abs((XX + 12 * (r % 2)) % 24) < 1))] = C('705c5c')
    if wet: k = clamp((YY - y0 - 10 - 5 * noise(H, W, 22, 2, 8)) / 5) * q; img[:] = img * (1 - .72 * k[..., None]) + C('3c5c50') * .72 * k[..., None]
    for x in np.arange(x0 + 30, x1, 74): [box(img, x + d, y0, x + d + 2.4, y1, '3c2c30') for d in (0, 11)]; [box(img, x, y, x + 13, y + 1.8, '3c2c30') for y in np.arange(y0 + 5, y1, 7)]


def seat(img, x, y, s, col='4c94bc', n=0):
    """A chair from behind."""
    box(img, x - 9 * s, y - 22 * s, x + 9 * s, y - 6 * s, INK); [box(img, x + d * s - 1.5 * s, y - 24 * s, x + d * s + 1.5 * s, y + 9 * s, INK) for d in (-8, 8)]; box(img, x - 7.6 * s, y - 20.6 * s, x + 7.6 * s, y - 7.4 * s, col); box(img, x - 7.6 * s, y - 16 * s, x + 7.6 * s, y - 12 * s, 'fffaf0')


def far_fullharbour(kind=''):
    lo = kind == 'low'; hor = 128 if not lo else 140; img = np.zeros((H, W, 3)); air(img); img[(YY > 120 - 10 * noise(H, W, 80, 2, 5)) & (XX > 440)] = C('94b8a4')
    lighthouse(img, 604, 130, 1.5, C('fffaf0'), C('fffbd0')); water(img, hor, 212); [crane(img, x, 130, s, d) for x, s, d in ((676, 1., -1),)]
    y = 160 if not lo else 184; ship_(img, 340, y - 20, .8, 'e08c44', 'fff8e4'); ship_(img, 520, y - 14, 1.0, '4c94bc', 'f8dca0', -1); ship_(img, 426, y + 2, 1.35, '6c9c74', 'fffaf0')
    quay(img, 0, 262, 146, 214, lo); town(img, 142); quay(img, 640, W, 160, 214, lo); [seat(img, x, 146, .9, c) for x, c in ((662, '4c94bc'), (690, 'e0a048'), (716, '4c94bc'))]
    # a bunting from the houses to the mast at the ring
    u = clamp((XX - 236) / 430); yy = 66 + 44 * 4 * u * (1 - u) * .7; on = (XX > 236) & (XX < 666); img[on & (np.abs(YY - yy) < .9)] = C(INK); q = (XX - 236) % 26; f = on & (YY > yy) & (YY < yy + 13) & (np.abs(q - 13) < 6.4 - (YY - yy) * .5); i = np.floor((XX - 236) / 26) % 3; [img.__setitem__(f & (i == j), C(c)) for j, c in enumerate(('f0b04c', 'fffaf0', '4c94bc'))]
    box(img, 0, 208, W, 216, '8c6848'); box(img, 0, 208, W, 209.6, 'f0dcb0'); finish(img, 'fullharbour', .45, .10)


def tiny(img, x, foot, s, col, head, d, extra=''):
    """One of the two small ones at the front."""
    img[el(x, foot - 17 * s, 5.4 * s, 9 * s)] = C(INK); [beam(img, x + e * 3 * s, foot - 9 * s, x + e * 5 * s, foot, 1.4 * s, '3c3040', '3c3040') for e in (-1, 1)]; beam(img, x, foot - 20 * s, x + d * 12 * s, foot - 24 * s, 1.2 * s, col, col); img[el(x, foot - 17 * s, 4.2 * s, 7.8 * s)] = C(col); img[el(x, foot - 31 * s, 6.4 * s, 6.4 * s)] = C(INK); img[el(x, foot - 31 * s, 5.2 * s, 5.2 * s)] = C(head)
    if extra == 'scarf': beam(img, x - 4 * s, foot - 25 * s, x + 4 * s, foot - 25 * s, 1.8 * s, 'd84038', 'f88070'); beam(img, x - d * 4 * s, foot - 25 * s, x - d * 15 * s, foot - 29 * s, 1.5 * s, 'd84038', 'f88070')
    if extra == 'helmet': img[el(x, foot - 33 * s, 6 * s, 5 * s)] = C('e0a838'); box(img, x - 6 * s, foot - 33 * s, x + 6 * s, foot - 31.6 * s, INK); beam(img, x, foot - 38 * s, x, foot - 41 * s, 1.2 * s, 'f8d880', 'f8d880')


def far_frontseats(kind=''):
    lo = kind == 'low'; img = np.zeros((H, W, 3)); air(img, hor=112); hor = 108 if not lo else 122; img[(YY > 104 - 10 * noise(H, W, 80, 2, 5)) & (XX < 300)] = C('94b8a4'); lighthouse(img, 90, 112, 1.2, C('fffaf0'), C('fffbd0')); water(img, hor, 212)
    [ship_(img, x, y + (14 if lo else 0), s, c, 'fffaf0', d) for x, y, s, c, d in ((196, 126, .8, 'e08c44', 1), (604, 130, .95, '6c9c74', -1), (694, 122, .7, '4c94bc', 1))]
    # the ring at the head of the pier, with an awning of white cloth above it
    q = (np.abs(XX - 384) < 96 + (YY - 128) * 4.4) & (YY > 128); img[q] = ramp(clamp((YY - 128) / 84), [(0, 'f0cc90'), (1, 'c08c54')])[q]; img[q & (np.floor((YY - 128) ** .8 / 3.4) != np.floor((YY - 129) ** .8 / 3.4))] = C('8c6040'); img[(np.abs(np.abs(XX - 384) - 96 - (YY - 128) * 4.4) < 1.6) & (YY > 128)] = C(INK)
    if lo: [box(img, x - 4, 176, x + 4, 212, '3c5c50') for x in (30, 738)]
    box(img, 300, 117, 468, 129, INK); box(img, 302, 118.4, 466, 127.6, 'fff4d8'); [box(img, x, 119, x + 9, 127.6, 'e0a048') for x in range(306, 462, 18)]
    for x in (306, 462): beam(img, x, 120, x, 38, 2.4, 'b07c50', 'f0cc90'); img[el(x, 35, 4, 4)] = C('f0b04c')
    m = (YY > 40) & (YY < 58 + 4 * np.abs(np.sin((XX - 306) / 13 * np.pi / 2))) & (np.abs(XX - 384) < 78); img[m] = np.where((np.floor((XX - 306) / 26) % 2 == 0)[..., None], C('fffaf0'), C('4c94bc'))[m]; box(img, 304, 38, 464, 41, INK)
    tiny(img, 352, 117, 1.15, '3c6c94', '6c4430', 1, 'scarf'); tiny(img, 418, 117, 1.15, '4c5470', 'e0a838', -1, 'helmet')
    for row, (y, s, n) in enumerate(((146, .72, 11), (166, .98, 11), (192, 1.32, 11))):
        for i in range(n):
            x = 384 + (i - (n - 1) / 2) * 34 * s * 1.05
            if row < 2 and i % 3 != 2 and i % 5 != 4: c = ('c8a060', '7ca08c', '8c84b4', 'e0b090', '6c94b0')[(3 * i + row) % 5]; img[el(x, y - 24 * s, 7.6 * s, 9 * s)] = C(INK); img[el(x, y - 24 * s, 6.4 * s, 7.8 * s)] = C(c); img[el(x, y - 37 * s, 6.2 * s, 6.4 * s)] = C(INK); img[el(x, y - 37 * s, 5 * s, 5.2 * s)] = C(('5c4030', 'c89860', '3c3040')[(i + row) % 3])
            seat(img, x, y, s, 'e0a048' if (i + row) % 2 else '4c94bc')
    finish(img, 'frontseats', .45, .10)


def far_bucketchain(kind=''):
    lo = kind == 'low'; img = np.zeros((H, W, 3)); air(img, '5c7ca8', 'e8b894', 'fce0a8', 124); hor = 130 if not lo else 146; glow(img, 520, 120, 130, 'ffe0a0', .35); img[(YY > 116 - 10 * noise(H, W, 80, 2, 5)) & (XX < 760)] = C('9c9494')
    lighthouse(img, 150, 126, 1.1, C('fff0dc'), C('fffbd0')); water(img, hor, 176, 6, [(0, 'fcd8a8'), (.4, '7ca8b8'), (1, '3c7094')]); line = (150 if not lo else 164) + 12 * noise(H, W, 120, 2, 21) - 8 * np.sin(XX / W * np.pi); m = YY > line; img[m] = ramp(clamp((YY - 140) / 76 + .1 * noise(H, W, 30, 3, 4)), [(0, 'b09478'), (.4, 'dcb888'), (1, 'e8cc98')])[m]; img[np.abs(YY - line) < 1.6] = C('fff8e8')
    ship_(img, 300, 146 + (10 if lo else 0), .8, 'e08c44', 'fff0d8'); img[el(604, 176, 34, 5)] = C('8c6c54'); ship_(img, 604, 172, 1., '6c9c74', 'fff0d8', -1)      # this one lies on the sand already
    # boxes with a wave on them, and the wagon that takes them away
    for x, y, s in ((34, 204, 1.2), (72, 204, 1.2), (52, 176, 1.2), (694, 204, 1.3), (738, 204, 1.3), (714, 174, 1.3)):
        a = 17 * s; box(img, x - a, y - 27 * s, x + a, y, INK); box(img, x - a + 1.6, y - 27 * s + 1.6, x + a - 1.6, y - 1.6, 'c89c64'); box(img, x - a + 1.6, y - 27 * s + 1.6, x + a - 1.6, y - 21 * s, 'e8c48c'); w = y - 10 * s + 2.6 * np.sin((XX - x) / s * .7); img[(np.abs(YY - w) < 1.5) & (np.abs(XX - x) < 11 * s)] = C('3c7ca4')
    [ (box(img, x - 7, 187, x + 7, 201, INK), box(img, x - 5.6, 188.4, x + 5.6, 200, '8c9cb4'), box(img, x - 7, 186, x + 7, 189, 'c8d4e0')) for x in (452, 476, 500)]
    box(img, 0, 206, W, 216, 'c8a470'); finish(img, 'bucketchain', .45, .10)


def deckchair(seed=1):
    def paint(c): [c.tube([(-16, 0, z), (13, 36, z)], [1.6], 'pwoo') for z in (-9, 9)]; [c.tube([(15, 0, z), (-13, 26, z)], [1.6], 'pwoo') for z in (-7, 7)]; [c.hull((-10 + 5.4 * i, 12 + 5.6 * i - 3 * np.sin(i / 4 * 3.14), 0), slab(3.8, 1, 8, .4), 'pcan' if i % 2 else 'pwhi', R=rot('z', 48)) for i in range(5)]
    return 52, 52, 26, 12, paint, None


def bollard(seed=1):
    def paint(c): c.hull((0, 11, 0), drum(11, 8, 20, 7), 'miro'); c.hull((0, 23, 0), drum(2.4, 11, 20, 10), 'miro'); [c.tube([(10.4 * np.cos(a), 5 + 3.4 * i, 10.4 * np.sin(a)) for a in np.linspace(0, 6.28, 15)], [1.9], 'prop_') for i in range(3)]; c.tube([(10, 5, 4), (20, 1, 7), (28, 2, 4)], [1.9], 'prop_')
    return 62, 46, 24, 12, paint, None


def buoys(seed=1):
    """A post with a life ring on it."""
    def paint(c): c.hull((0, 24, 0), slab(2.6, 24, 2.6, .6), 'pwoo'); [c.tube([(11 * np.cos(a), 32 + 11 * np.sin(a), 5) for a in np.linspace(i * .785, i * .785 + .785, 5)], [3.6], 'pora' if i % 2 else 'pwhi') for i in range(8)]
    return 40, 66, 20, 12, paint, None


def seats(seed=1):
    def paint(c): [c.hull((x, 17, 0), slab(8, 1.4, 7, .5), 'pcan' if x < 0 else 'pora') or c.hull((x, 30, -7), slab(8, 6, 1.2, .5), 'pcan' if x < 0 else 'pora') or [c.tube([(x + a, 36 if z < 0 else 17, z), (x + a, 0, z)], [1.3], 'pwoo') for a in (-7, 7) for z in (-7, 6)] for x in (-11, 11)]
    return 56, 54, 28, 12, paint, None


def crate(seed=1):
    """A box with a wave on it and a bucket beside it."""
    def paint(c): c.hull((-6, 12, 0), slab(14, 12, 10, .8), 'pbox'); c.tube([(-16 + 2 * i, 12 + 2.4 * np.sin(i * 1.3), 10.8) for i in range(11)], [1], 'pcan'); c.hull((17, 7, 3), drum(7, 5, 18, 7), 'miro'); c.tube([(17 + 7 * np.cos(a), 14 + 7 * np.sin(a), 3) for a in np.linspace(0, 3.14, 9)], [.8], 'miro')
    return 60, 44, 30, 12, paint, None


low.PLACES |= {'fullharbour': ('7cb0c0', 'f8e8c0', '182430', '6c5040', [(bollard, 10, 1.3, 1), (buoys, 180, .8, 1), (deckchair, 606, .8, 2), (seats, 716, 1.25, 2)]), 'frontseats': ('7cb0c0', 'f8e0b0', '202838', '6c4c38', [(seats, 8, 1.4, 1), (deckchair, 716, 1.35, 2)]), 'bucketchain': ('c8a890', 'fcdca0', '2c2430', '6c5040', [(crate, 10, 1.35, 1), (bollard, 178, .8, 1), (crate, 606, .8, 2), (deckchair, 716, 1.25, 2)])}
low.FLOORS |= dict(fullharbour=wide('54382c', 'a87c54', 'c89c6c', 'e0bc88', 'f4dcac'), frontseats=wide('54382c', 'a07048', 'c09060', 'dcb07c', 'f0d4a0'), bucketchain=wide('5c4838', 'b08c68', 'ccaa7c', 'e0c494', 'f4e0b4'))
q0 = {'fullharbour': ('182430', '3c4c5c', '8c9c9c'), 'frontseats': ('202838', '4c4844', 'b08c5c'), 'bucketchain': ('2c2430', '5c4844', 'b89068')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(fullharbour=('fffbe0', 470, 5, 60, 5), frontseats=('fffbe0', 384, 5, 60, 5), bucketchain=('ffdca0', 520, 4, 70, 5))
sp.ALL = ALL = ('fullharbour', 'frontseats', 'bucketchain'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, **{p: {'low': 'low'} for p in ALL}}; sp.far_fullharbour, sp.far_frontseats, sp.far_bucketchain = far_fullharbour, far_frontseats, far_bucketchain


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
