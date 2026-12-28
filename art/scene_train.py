"""Paints the night train: python3 art/scene_train.py [place] [layer]

carfour   the corridor of a sleeping car: blue light, luggage nets, and a warm lamp here and there
carnine   the last car, with a seat at the window that is empty. carnine_tunnel_far is the same car while the train is in the tunnel"""
import sys
import numpy as np
import scene_low as low
from clock import disc, drum
from nighttrain import TRAIN
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_low import H, XX, YY, finish, glow
from scene_peak import drift

low.SCRIPT = 'scene_train.py'
low.SEA = {k: v for k, v in TRAIN.items() if k not in low.SEA} | low.SEA


def pane(img, x0, y0, x1, y1, view, r=12, frame='c49a50', wood='101c40'):
    """A window with round corners: brass outside, then what goes past."""
    q = lambda m: np.maximum(np.abs(XX - (x0 + x1) / 2) - (x1 - x0) / 2 + r - m, 0) ** 2 + np.maximum(np.abs(YY - (y0 + y1) / 2) - (y1 - y0) / 2 + r - m, 0) ** 2 < r * r
    img[q(8)] = C(wood); img[q(6)] = C(frame); img[q(6) & (YY > (y0 + y1) / 2)] *= .82; img[q(2)] = C(wood); m = q(0); img[m] = view[m]; g = m & (np.abs((XX - x0) * .8 + (YY - y0) - (x1 - x0) * .62) < 7); img[g] = img[g] * .86 + .10; return m


def snowfall(seed=4, light=1.):
    """Outside it is night, and the snow goes past from the right to the left."""
    img = ramp(clamp(YY / 170), [(0, '0c1440'), (.5, '1c2c6c'), (.8, '3c549c'), (1, '6c88c4')]); h = 118 - 26 * noise(1, W, 90, 3, seed)[0][None, :] + 7 * np.sin(XX / 40); m = YY > h; img[m] = ramp(clamp((YY - h) / 40), [(0, 'a4b8e4'), (1, '5c74b8')])[m]; r = np.random.default_rng(seed)
    for i in range(13): x, k = r.uniform(0, W), r.uniform(.7, 1.3); t = (120 + 9 * k - YY) / (40 * k); f = (t > 0) & (t < 1) & (np.abs(XX - x) < (1 - t) * 10 * k * (.6 + .4 * ((t * 4) % 1 < .5))); img[f] = C('24407c')
    for _ in range(150): x, y, l = r.uniform(0, W), r.uniform(4, 170), r.uniform(5, 16); q = (np.abs(YY - y - (XX - x) * .10) < .9) & (XX > x) & (XX < x + l); img[q] = img[q] * .3 + C('e0ecff') * .7 * light + .0
    return img


def tunnel():
    """In the tunnel there is only the wall, and a lamp that has already gone past."""
    s = noise(H, W, 20, 3, 7); img = ramp(clamp(.2 + .3 * s), [(0, '08081c'), (1, '20203c')]); img[(np.abs(XX % 120 - 60 - .2 * YY) < 2)] = C('08081c'); return img


def wall(night=1.):
    n, f = noise(H, W, 40, 3, 4), noise(H, W, 5, 2, 8); img = ramp(clamp(.62 - .22 * (YY / H) + .10 * (n - .5) + .06 * (f - .5)), [(0, '141c4c'), (.5, '2c4480'), (1, '5074ac')]); lowr = YY > 158; p = np.floor(XX / 60); img[lowr] = ramp(clamp(.52 + .10 * np.sin(p * 4) + .16 * (n - .5) + .08 * np.sin(XX / 9 + 4 * n) - .10 * (YY - 158) / 70), [(0, '2c1c34'), (.5, '644454'), (1, '9c7068')])[lowr]
    e = lowr & (XX % 60 < 1.8); img[e] *= .6; e = lowr & (XX % 60 > 5) & (XX % 60 < 55) & (YY > 168) & (YY < 222) & ((XX % 60 < 7) | (XX % 60 > 53) | (YY < 170) | (YY > 220)); img[e] *= .72; box(img, 0, 155, W, 159, 'c49a50'); box(img, 0, 159, W, 161, '3c2838'); return img


def nets(img, x0, x1, seed, frog=False):
    """A net for luggage under the roof, and what lies in it."""
    r = np.random.default_rng(seed); x = x0 + 10
    while x < x1 - 34:
        w, h = r.uniform(26, 44), r.uniform(10, 17); c, l = (('8c5840', 'c08c60'), ('2c7480', '5cb0ac'), ('6c4c84', 'a07cb4'), ('b08838', 'e4c068'))[r.integers(4)]; box(img, x, 36 - h, x + w, 36, c); box(img, x, 36 - h, x + w, 36 - h + 2, l); [box(img, x + q, 36 - h, x + q + 3, 36, '3c2838') for q in (6, w - 9)]; box(img, x + w / 2 - 4, 33 - h, x + w / 2 + 4, 35 - h, '3c2838'); x += w + r.uniform(3, 18)
    if frog: x = x0 + 62; [img.__setitem__(np.hypot((XX - x - dx) / a, (YY - y) / b) < 1, C(c)) for dx, y, a, b, c in ((0, 29, 8, 7, '4c9c50'), (0, 23, 6.6, 5, '6cbc64'), (-3, 18, 2.6, 2.6, '6cbc64'), (3, 18, 2.6, 2.6, '6cbc64'))]; [box(img, x + d, 17, x + d + 1.6, 19.6, '181428') for d in (-3.6, 2.4)]; box(img, x + 7, 24, x + 16, 29, 'f8ecd0')
    m = (YY > 24) & (YY < 41) & (XX > x0) & (XX < x1); g = m & ((np.abs((XX + YY) % 9 - 4.5) < .7) | (np.abs((XX - YY) % 9 - 4.5) < .7)); img[g] = img[g] * .4 + C('dcc890') * .6; box(img, x0 - 4, 40, x1 + 4, 43, 'd8b060'); box(img, x0 - 4, 43, x1 + 4, 45, '5c4028'); [box(img, x, 36, x + 3, 52, 'b08848') for x in (x0, x1 - 3)]


def lampw(img, x, y, k=1.):
    """A small lamp with a shade, one for every seat."""
    glow(img, x, y + 6, 44, 'ffc878', .34 * k); box(img, x - 1.5, y - 8, x + 1.5, y, 'd8b060'); m = (YY > y) & (YY < y + 11) & (np.abs(XX - x) < 5 + (YY - y) * .4); img[m] = C('ffe4a0' if k else '6c5c5c'); img[m & (YY < y + 2)] = C('c49a50')


def far_carfour():
    img = wall(); view = snowfall(4); img[YY < 12] = C('141c4c'); box(img, 0, 11, W, 14, 'c49a50')
    for x0, x1 in ((26, 146), (182, 302), (420, 540), (576, 696)): pane(img, x0, 62, x1, 140, view)
    nets(img, 14, 316, 5); nets(img, 406, 708, 9, True); [lampw(img, x, 74) for x in (164, 558)]
    # in the middle is the way on to the next car
    box(img, 322, 26, 398, 232, '101838'); box(img, 326, 30, 394, 232, 'c49a50'); box(img, 330, 34, 390, 232, '24386c'); box(img, 334, 38, 386, 232, '2c4888'); box(img, 344, 52, 376, 112, '101838'); box(img, 346, 54, 374, 110, 'ffdc90'); box(img, 359, 54, 361, 110, '2c4888'); glow(img, 360, 82, 46, 'ffd080', .30); box(img, 378, 134, 383, 150, 'e8c060'); m = np.hypot(XX - 360, YY - 142) < 9; img[m] = C('f0e4c8'); box(img, 359, 137, 362, 148, '24386c')
    box(img, 0, 146, W, 149, 'd8b060'); box(img, 0, 149, W, 151, '5c4028'); finish(img, 'carfour', .55, .12)


def last_car(dark=False):
    img = wall(); view = tunnel() if dark else snowfall(12); img[YY < 12] = C('141c4c'); box(img, 0, 11, W, 14, 'c49a50')
    for x0, x1 in ((18, 118), (602, 702)): pane(img, x0, 62, x1, 140, view)
    pane(img, 262, 48, 458, 144, view, 20); nets(img, 12, 236, 3); nets(img, 484, 708, 7); dark or glow(img, 360, 96, 150, 'a8c8ff', .16)
    for x0, x1 in ((140, 232), (488, 580)):                                    # the backs of the other seats
        m = (np.maximum(np.abs(XX - (x0 + x1) / 2) - (x1 - x0) / 2 + 14, 0) ** 2 + np.maximum(YY * -1 + 118, 0) ** 2 < 14 ** 2) & (YY > 104) & (YY < 236); img[m] = ramp(clamp(1 - (YY - 104) / 130), [(0, '142c4c'), (1, '4c8cac')])[m]; img[m & (np.abs((XX - x0) % 23 - 11.5) < .8)] *= .8; box(img, (x0 + x1) / 2 - 20, 106, (x0 + x1) / 2 + 20, 124, 'f0e4d0')
    # the seat at the window: nobody sits there, and its cushion has kept the shape
    m = (np.maximum(np.abs(XX - 360) - 86 + 16, 0) ** 2 + np.maximum(-YY + 172, 0) ** 2 < 16 ** 2) & (YY < 236); img[m] = ramp(clamp(1 - (YY - 156) / 74), [(0, '1c4460'), (.6, '4c94b0'), (1, 'a0d8dc')])[m]; d = np.hypot((XX - 330) / 26, (YY - 188) / 15); img[d < 1] *= .80; img[(d < 1.06) & (d > .98) & (YY > 188)] += .10; box(img, 270, 208, 450, 212, '1c4460'); [box(img, x, 172, x + 8, 236, '9c7068') for x in (268, 444)]
    box(img, 392, 150, 430, 166, '3c2838'); box(img, 393.5, 151.5, 428.5, 164.5, 'fff4d8'); [box(img, a, y, b, y + 1.6, '3c4c80') for a, b, y in ((398, 424, 155), (404, 418, 160))]                                                                        # the sign: reserved
    [lampw(img, x, 72, 0 if dark else 1) for x in (128, 590)]; lampw(img, 246, 66, 1)
    if dark: k = np.exp(-(((XX - 246) / 120) ** 2 + ((YY - 100) / 90) ** 2)); img = img * (C('343c74') + .12) * (1 - .4 * k[..., None]) + img * k[..., None] * .95
    finish(img, 'carnine_tunnel' if dark else 'carnine', .55, .12)


def far_carnine(): last_car(); last_car(True)


# ---------------------------------------------------------------- what stands there

def case(c, x, y, z, w, h, d, mat, strap='leather'): c.hull((x, y + h, z), slab(w, h, d, 1.6), mat); [c.hull((x + q * w * .6, y + h, z), slab(1.4, h + .5, d + .5, .4), strap) for q in (-1, 1)]; c.tube([(x - 4, y + 2 * h, z), (x - 3, y + 2 * h + 3.4, z), (x + 3, y + 2 * h + 3.4, z), (x + 4, y + 2 * h, z)], [1.1], strap); [c.blob((x + q * w * .6, y + h, z + d + .6), 1.4, 'gold') for q in (-1, 1)]


def cases(seed):
    def paint(c):
        case(c, 0, 0, 0, 22, 9, 9, ('teal', 'leather', 'liner')[seed % 3]); case(c, -3 + 3 * (seed % 2), 18, -1, 16, 6, 8, ('mustard', 'livery', 'teal')[seed % 3]); seed % 2 and case(c, 28, 0, 5, 7, 13, 8, 'liner')
    return 80, 46, 20, 9, paint, None


def bench(seed):
    """Two seats back to back, and somebody has left a pillow."""
    def paint(c):
        c.hull((0, 14, 4), slab(28, 5, 12, 2.6), 'plushb'); c.hull((0, 34, -8), slab(28, 19, 4, 4), 'plushb'); [c.hull((x, 20, 2), slab(3, 9, 13, 2), 'planks2') for x in (-29, 29)]; [c.mark((x, y, -3.6), -1, 3) for x in (-9, 9) for y in np.arange(20, 50, .5)]; c.hull((0, 47, -4.4), slab(17, 5, 1.4, 1.4), 'creamw')
        [c.tube([(x, 9, 10), (x, 0, 12)], [2], 'gold') for x in (-24, 24)]; seed == 1 and c.hull((10, 27, 0), slab(11, 8, 4.4, 3.6), 'creamw', R=rot('z', -14))
    return 78, 62, 20, 9, paint, None


def slippers(seed=1):
    """Whoever gets on takes the shoes off."""
    def paint(c): [(c.blob((x, 4, z), (6, 4.4, 10), m), c.blob((x, 7, z + 6), (5, 3.6, 5), 'creamw')) for x, z, m in ((-20, 0, 'plum'), (-7, 2, 'plum'), (12, -2, 'teal'), (24, 3, 'teal'))]
    return 68, 18, 24, 12, paint, None


def standl(seed=1):
    """A lamp with a shade on a small table, for whoever cannot sleep."""
    def paint(c): c.hull((0, 20, 0), drum(1.6, 14, 24), 'planks2'); c.tube([(0, 0, 0), (0, 20, 0)], [2.2], 'gold'); c.hull((0, 1.4, 0), drum(1.4, 9, 18), 'gold'); c.tube([(0, 22, 0), (0, 33, 0)], [1.5], 'gold'); c.hull((0, 38, 0), drum(6, 10.4, 20, 6), 'glowy'); c.hull((8, 24, 6), drum(2.4, 2.4, 12, 3.4), 'creamw')
    return 44, 58, 18, 10, paint, None


def bell_(seed=1):
    """The brake: a yellow handle in a box, which is only for emergencies."""
    def paint(c): c.hull((0, 24, 0), slab(3, 24, 3, .6), 'gold'); c.hull((0, 52, 0), slab(11, 10, 4, 1.6), 'livery'); c.hull((0, 52, 4.4), slab(8.6, 7.6, .6, 1), 'creamw'); c.tube([(-6, 55, 7), (6, 55, 7)], [1.8], 'mustard'); [c.tube([(x, 55, 7), (x * .5, 48, 6)], [1.3], 'mustard') for x in (-6, 6)]; c.hull((0, 1.6, 0), drum(1.6, 9, 18), 'gold')
    return 36, 70, 20, 9, paint, None


low.PLACES |= {
    'carfour': ('6c88b8', '94acd0', '182048', '7c90bc', [(bench, 40, .92, 1), (cases, 144, .60, 1), (slippers, 262, .40), (slippers, 470, .36), (cases, 566, .54, 2), (standl, 640, .74), (cases, 716, .96, 3)]),
    'carnine': ('6c80b0', '94a4c8', '182048', '7c8cb8', [(standl, 30, .94), (cases, 122, .56, 2), (slippers, 500, .42), (cases, 604, .58, 1), (bell_, 662, .74), (bench, 716, .98, 2)]),
}


def carpet(edge, mid, line):
    def go(g):
        u, v, pick = g['u'], g['v'], g['pick']; t = np.random.default_rng(3).random((90, 60)); row = np.floor(u / 13); img = pick(.34 + .20 * t[row.astype(int) % 90, np.floor(v / 120 + .4 * (row % 3)).astype(int) % 60] + .22 * (g['fine'] - .5) + .22 * g['pool'], '2c1c34', '44304c', '644858', '846068', 'a4807c'); img[np.abs(u / 13 - row) < .05] = C('241828')
        m = np.abs(v - 146) < 66; img[m] = pick(.40 + .22 * (g['fine'] - .5) + .30 * g['pool'] + .10 * (np.sin(u / 5) * np.sin(v / 9) > .5), *mid)[m]; e = m & (np.abs(np.abs(v - 146) - 58) < 4); img[e] = C(line); e = m & (np.abs(np.abs(v - 146) - 49) < 1.6); img[e] = C(edge); q = m & (np.abs(np.abs((u + 400) % 56 - 28) + np.abs(v - 146) * .5 - 13) < 1.4); img[q] = C(edge); return img
    return go


def banks(s, r, a, b):
    for x, rx, ry in ((0, 104, 54), (720, 108, 58)): s.heap(x, 206, rx, ry, [(0, '1c2850'), (.55, '3c5890'), (1, '88a8d0')], int(x))


BLUE = ('142450', '1c3468', '2c4c84', '4068a0', '6890bc'); TEAL_ = ('143448', '1c4c5c', '2c6c78', '489498', '7cbcb4')
low.FLOORS |= dict(carfour=carpet('88a8d8', BLUE, 'c8a458'), carnine=carpet('a8d8cc', TEAL_, 'c8a458')); low.FRONTS |= dict(carfour=banks, carnine=banks); low.NEAR |= dict(carfour=('141c40', '3c5888'), carnine=('141c40', '3c5888')); low.RAYS |= dict(carfour=('b8d0ff', 84, 20, 44, 9), carnine=('b8d0ff', 60, 60, 130, 9))
SHADE = dict(carfour='34406c', carnine='344468'); ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: globals()['far_' + p]() if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
