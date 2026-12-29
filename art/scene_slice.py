"""Paints Cakebridge: python3 art/scene_slice.py [layer]

cakebridge   a bridge with houses on it, seen from the bank. Its railing is painted with icing, and on it stands a slice of cake. Below the arch somebody lives who thinks that nobody knows"""
import os, sys
import numpy as np
import scene_low as low
from clock import disc, drum
from minihopper import small
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_harbour import lit
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky
from scene_peak import ground_, mount
from whiteside import QUIET

low.SCRIPT = 'scene_slice.py'
low.SEA = {k: v for k, v in QUIET.items() if k not in low.SEA} | low.SEA
FOOT = 236
DECK = lambda x: 118 - 12 * np.exp(-((x - 360) / 170) ** 2)                    # the bridge has a back like a cat


def icing(img, m, y0, x0, x1, drop=7, seed=1, col=('d0c8ec', 'fffcff')):
    """Icing that has run down a little before it set. y0: its upper edge, as an array over x."""
    low_ = y0 + drop * (.7 + .5 * np.sin(XX / 4.6 + seed) + .4 * np.sin(XX / 11 + 2 * seed)); q = m & (YY > y0) & (YY < low_) & (XX > x0) & (XX < x1); img[q] = C(col[1]); e = q & (YY > low_ - 2); img[e] = C(col[0])


def house(img, x, w, h, col, roof, lamp=True, seed=1):
    y = DECK(np.array(float(x))) - 13; box(img, x - w - 1, y - h - 1, x + w + 1, y, '4c4474'); box(img, x - w, y - h, x + w, y, col); m = (XX > x + w * .3) & (XX < x + w) & (YY > y - h) & (YY < y); img[m] *= .88
    r = (YY > y - h - w * .95 + np.abs(XX - x) * .8) & (YY < y - h + 3) & (np.abs(XX - x) < w + 5); img[r] = C(roof); s = r & (YY < y - h - w * .95 + np.abs(XX - x) * .8 + 7 + 3 * np.sin(XX / 3.4 + seed)); img[s] = C('fffcff'); e = s & (YY > y - h - w * .95 + np.abs(XX - x) * .8 + 5 + 3 * np.sin(XX / 3.4 + seed)); img[e] = C('d0c8ec')
    box(img, x - w * .62, y - h * .74, x - w * .62 + 9, y - h * .74 + 10, '6c5478'); box(img, x - w * .62 + 1, y - h * .74 + 1, x - w * .62 + 8, y - h * .74 + 9, 'ffe098' if lamp else '8c9cc4'); rbox(img, x + w * .08, y - h * .60, x + w * .08 + 9, y, 4, '8c6488'); img[np.hypot(XX - x, YY - y + h + w * .95 + 3) < 3.6] = C('b070ac')


def slice_(img, x, y, k=1.):
    """This year's slice, on its plate."""
    m = np.hypot((XX - x) / (17 * k), (YY - y) / (3.4 * k)) < 1; img[m] = C('7c88b4'); m = np.hypot((XX - x) / (15.4 * k), (YY - y + 1) / (2.6 * k)) < 1; img[m] = C('f4f8ff')
    for a, b, c in ((2, 8, 'f0c878'), (8, 10, 'a05c9c'), (10, 16, 'f8dc98'), (16, 20, 'fffcff')): box(img, x - 10 * k, y - b * k, x + 9 * k, y - a * k, c)
    box(img, x + 6 * k, y - 20 * k, x + 9 * k, y - 2 * k, 'd8b078')


def wash(img, x0, x1, y):
    """Her washing: a towel, two aprons, and a very small sock."""
    yl = lambda x: y + 7 * np.sin(np.pi * (x - x0) / (x1 - x0)); m = (np.abs(YY - yl(XX)) < .9) & (XX > x0) & (XX < x1); img[m] = C('e8dcc8')
    for t, w, h, a, b in ((.18, 8, 24, '9cc0e0', 'd8ecf8'), (.42, 9, 20, 'e8bc68', 'fff4cc'), (.64, 6, 22, 'bcb4d8', 'fcfaff'), (.82, 3.4, 11, '84d0b0', 'f0fff4')):
        x = x0 + t * (x1 - x0); u = (YY - yl(XX)) / h; m = (u > 0) & (u < 1 + .06 * np.sin(XX)) & (np.abs(XX - x - 1.4 * np.sin(u * 3)) < w * (.9 + .14 * u)); img[m] = C(b); img[m & (np.floor((YY - yl(x)) / 5) % 2 == 1)] = C(a)


def far():
    img = sky((0, 'a4b4e4'), (.4, 'ccd4f4'), (.7, 'f4e4f0'), (1, 'e4e8f8')); glow(img, 150, 40, 150, 'fff0dc', .12); ground_(img, 150, 24, 5, 'f4f8ff', 'c8d4f0', 90); ground_(img, 178, 20, 8, 'ffffff', 'd4dcf4', 70)
    [img.__setitem__(np.hypot((XX - x) / 1.4, YY - y) < r, C('ffffff') * .96) for x, y, r in ((90, 34, 13), (112, 40, 9), (610, 28, 15), (586, 34, 10))]
    y = DECK(XX); n = noise(H, W, 14, 3, 5) - .5
    # the bridge: sponge outside, and stones that somebody has cut with a cake knife
    a = np.hypot((XX - 360) / 118, (YY - 240) / 98) < 1; b = [np.hypot((XX - x) / 58, (YY - 240) / 66) < 1 for x in (150, 570)]; hole = a | b[0] | b[1]; m = (YY > y) & (YY < FOOT + 4) & ~hole
    img[m] = ramp(clamp(.72 - (YY - 110) / 300 + .22 * n + .06 * np.sin(XX / 3)), [(0, '9c7890'), (.5, 'd8b0a8'), (1, 'f8e0c4')])[m]; row = np.floor((YY - y) / 15); j = m & ((((YY - y) % 15) < 1.5) | (((XX + 13 * (row % 2)) % 27) < 1.5)) & (YY > y + 16); img[j] = C('b48c9c')
    for c_, rx, ry in ((360, 118, 98), (150, 58, 66), (570, 58, 66)): d = np.hypot((XX - c_) / rx, (YY - 240) / ry); q = m & (d < 1 + 11 / ry); img[q] = C('f8f0ff'); q = m & (d < 1 + 3 / ry); img[q] = C('c0b0d4')
    for c_ in (255, 465): box(img, c_ - 17, 150, c_ + 17, FOOT + 4, 'c89ca4'); box(img, c_ - 17, 150, c_ - 11, FOOT + 4, 'f4dcc4'); box(img, c_ - 21, 144, c_ + 21, 151, 'fcf4ff')
    # below: winter light at the far end, and her home in the shade of the arch
    q = b[0] | b[1]; img[q] = ramp(clamp((YY - 170) / 70), [(0, '9ca8d4'), (1, 'dce4f8')])[q]; img[a] = ramp(clamp(.2 + .5 * np.hypot((XX - 360) / 118, (YY - 240) / 98) + .2 * n), [(0, '8c84b4'), (1, '544c80')])[a]; back = np.hypot((XX - 360) / 84, (YY - 240) / 78) < 1; img[back] = ramp(clamp((YY - 160) / 76), [(0, '9094c4'), (1, 'bcc4e8')])[back]
    m = back & (YY > 214 + 5 * np.sin(XX / 17)); img[m] = C('d0d8f4'); wash(img, 284, 436, 168)
    rbox(img, 398, 184, 450, FOOT + 2, 10, '3c3460'); rbox(img, 401, 187, 447, FOOT + 2, 8, '9c7458'); [box(img, x, 190, x + 2, FOOT + 2, '7c5444') for x in (412, 424, 436)]; rbox(img, 407, 196, 424, 212, 6, 'ffd888'); box(img, 395, 180, 453, 187, 'c8b4dc'); box(img, 395, 180, 453, 183, 'fffcff'); box(img, 440, 162, 446, 181, '6c6488')                             # a door, a lamp and a stovepipe
    for i in range(3): img[np.hypot((XX - 442 - 3 * i) / (4 + 2 * i), (YY - 154 + 10 * i) / (3.4 + i)) < 1] = C('d8d4f0')
    img[(np.hypot((XX - 304) / 17, (YY - 226) / 9) < 1) & a] = C('7c94bc'); img[np.hypot((XX - 304) / 15, (YY - 221) / 4) < 1] = C('e4f4ff')                                                              # the tub, and there is always something in it
    lit(img, 415, 206, 60, 'ffc870', .42) if False else glow(img, 415, 206, 46, 'ffc870', .34)
    # the houses, and then the railing in front of them
    for q in ((52, 21, 42, 'f8d4d8', 'b48cc4'), (104, 17, 30, 'd4ecdc', '7cb4a4'), (210, 22, 46, 'fcecc4', 'c89468'), (262, 16, 30, 'dcdcf8', '8c94c8'), (468, 17, 34, 'd4ecdc', '7cb4a4'), (520, 23, 48, 'f8d4d8', 'b48cc4'), (622, 19, 36, 'fcecc4', 'c89468'), (676, 21, 44, 'dcdcf8', '8c94c8')): house(img, *q, seed=q[0] / 9)
    m = (YY > y - 15) & (YY < y + 5); p = m & (np.abs((XX % 17) - 8) < 2.6 + 1.4 * np.cos((YY - y + 6) / 3.4)); img[p] = C('fcf8ff'); e = p & (XX % 17 > 9.6); img[e] = C('d0c8ec'); r = np.abs(YY - y + 16) < 3; img[r] = C('fffcff'); r = np.abs(YY - y + 13.6) < 1; img[r] = C('c4b8e4'); r = np.abs(YY - y - 3) < 4; img[r] = C('fff8ff'); icing(img, np.ones_like(m), y + 5, 0, W, 11, 1.4)
    slice_(img, 360, 87, 1.24); small(img, XX, YY, C, 356, 63, 2, False); box(img, 316, 72, 338, 88, '6c5478'); box(img, 317, 73, 337, 87, 'fff4d8'); [box(img, 320, q, 334, q + 1.4, '8c6c94') for q in (77, 81)]; box(img, 326, 88, 328, 92, '6c5478')
    finish(img, 'cakebridge', .5, .10)


# ---------------------------------------------------------------- what stands there

def cakestand(seed=1):
    """A stand for a cake that is never eaten."""
    def paint(c): c.hull((0, 2, 0), drum(2, 13, 24, 8), 'china_'); c.tube([(0, 3, 0), (0, 20, 0)], [3, 2.4], 'china_'); c.hull((0, 21, 0), drum(1.4, 23, 30), 'china_'); [c.hull((0, y, 0), drum(h, 17, 28), m) for y, h, m in ((26, 4, 'spongec'), (31, 1, 'berryc'), (36, 4, 'spongec'))]; c.hull((0, 42, 0), drum(2, 17.8, 28, 16), 'icing_'); [c.tube([(17.4 * np.sin(a), 41, 17.4 * np.cos(a)), (17.8 * np.sin(a), 35 - 3 * np.sin(3 * a), 17.8 * np.cos(a))], [2.4, 1.6], 'icing_') for a in np.arange(-1.5, 1.6, .42)]; [c.blob((12 * np.sin(a), 46, 12 * np.cos(a)), 2.6, 'berryc') for a in np.arange(0, 6.2, 1.05)]
    return 62, 62, 18, 12, paint, None


def tub_(seed=1):
    """She washes everything that comes near her."""
    def paint(c): c.hull((0, 10, 0), drum(10, 17, 26, 20), 'dishc'); [c.tube([(r * np.sin(a), y, r * np.cos(a)) for a in np.linspace(0, 6.283, 33)], [1.2], 'silver') for y, r in ((4, 18.4), (16, 20.2))]; [c.blob((x, 21, z), q, 'icing_') for x, z, q in ((-11, 5, 6), (-2, 9, 7), (9, 6, 6.4), (3, -4, 7), (-8, -5, 6), (13, -2, 5))]; c.hull((7, 27, 0), slab(8, 11, 1.4, .8), 'planks', R=rot('z', -14)); [c.tube([(1 + .3 * y, y + 20, 1.8), (13 + .3 * y, y + 17, 1.8)], [.8], 'planks2') for y in (4, 8, 12)]
    return 56, 52, 18, 12, paint, None


def plates(seed=1):
    """Everybody's plates, and all of them are clean."""
    def paint(c): [c.hull((1.2 * np.sin(i * 1.9), 2 + 3.4 * i, 0), drum(1.2, 15 - .5 * i, 26, 12 - .5 * i), ('china_', 'icing_', 'dishc', 'china_', 'mintc')[i % 5]) for i in range(9 if seed % 2 else 5)]; c.hull((21, 5, 4), drum(5, 5, 16, 6.4), 'dishc'); c.tube([(26, 8, 4), (31, 6, 4), (27, 2, 4)], [1.3], 'dishc')
    return 66, 46, 16, 14, paint, None


def cupcake(seed=1):
    """A lamp post with a hat of icing."""
    def paint(c): c.hull((0, 2, 0), drum(2, 6, 16, 4), 'berryc'); c.tube([(0, 2, 0), (0, 50, 0)], [2.2], 'icing_'); [c.tube([(2.4 * np.cos(a), 6 + 7 * a, 2.4 * np.sin(a)) for a in np.linspace(0, 6.2, 50)], [1.1], 'berryc')]; c.hull((0, 57, 0), drum(6, 6, 16, 9), 'glowy'); [c.hull((0, 65 + 4 * i, 0), drum(2.2, 11 - 3.4 * i, 20, 9.4 - 3.4 * i), 'icing_') for i in range(3)]; c.blob((0, 78, 0), 3, 'berryc')
    return 40, 92, 14, 9, paint, None


low.PLACES |= {'cakebridge': ('c4cce8', 'dce0f4', '3c3c6c', 'b4bcdc', [(cupcake, 14, .98), (plates, 118, .56, 1), (tub_, 254, .40), (plates, 480, .40, 2), (tub_, 588, .56), (cakestand, 700, 1.0)])}


def frosted(g):
    """Snow, trodden and frozen, and somebody has lost sugar sprinkles on it."""
    pick = g['pick']; img = pick(.58 + .34 * g['pool'] + .16 * (g['fine'] - .5) + .12 * (g['big'] - .5), '8490c4', 'a4b0d8', 'c0cae8', 'd8e0f6', 'f0f4ff'); u, v = g['u'], g['v']; t = np.random.default_rng(3); a, b = np.floor(u / 13).astype(int), np.floor(v / 13).astype(int); R = t.random((97, 97, 3)); q = R[a % 97, b % 97]
    m = (q[..., 0] > .86) & (np.hypot(u % 13 - 3 - 7 * q[..., 1], (v % 13 - 6.5) * .8) < 1.5); img[m & (q[..., 2] < .5)] = C('b884c0'); img[m & (q[..., 2] >= .5)] = C('80bcb0'); ice = g['big'] + .3 * g['mid_'] > .88; img[ice] = img[ice] * .55 + C('bcd8f4') * .42; return img


low.FLOORS |= dict(cakebridge=frosted)
def front(s, r, a, b): [s.heap(x, 208, rx, ry, [(0, '4c5490'), (.55, '8c98cc'), (1, 'dce4fa')], int(x)) for x, rx, ry in ((0, 112, 54), (720, 112, 56))]
low.FRONTS |= dict(cakebridge=front); low.NEAR |= dict(cakebridge=('4c5490', '8c98cc')); low.RAYS |= dict(cakebridge=('fff4e4', 84, 60, 60, 7)); ALL = ('cakebridge',); SHADE = dict(cakebridge='7c88bc')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far() if t == 'far' else ground('cakebridge') if t == 'ground' else getattr(low, t)('cakebridge')
