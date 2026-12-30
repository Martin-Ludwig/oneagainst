"""Paints the place of the forty-fourth act: python3 art/scene_rusk.py [layer]

crumbs   fields below a table that is the sky, its four legs stand like towers, and round them are shoes. _snow_far: it rains crumbs"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *

low.SCRIPT = 'scene_rusk.py'
low.SEA = low.SEA | {'brea': (R('7c4c24', 'b88040', 'e4b46c', 'f8dca4'), .05, .07), 'breac': (R('4c2414', '84441c', 'b86c2c', 'dc9c50'), .2, .07), 'pars': (R('1c4028', '34743c', '64ac50', 'a8dc80'), .1, .06), 'raspj': (R('4c1c44', '843468', 'bc5c90', 'ec9cbc'), .8, .03), 'wicker': (R('6c4824', 'a87838', 'dcac60', 'f8dca0'), .1, .06)}
WOOD = [(0, '241c30'), (.45, '4c3840'), (.8, '7c5c4c'), (1, 'a88464')]


def seg_(x0, y0, x1, y1): t = clamp(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)); return np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)), t


def tleg(img, x, w, foot, dim=1., sign=False):
    """A table leg: turned wood, rings, and it goes up into the table."""
    r = w * (1 + .16 * np.sin(YY / 23) - .10 * (YY > foot - 40)) / 2; m = (np.abs(XX - x) < r) & (YY < foot); v = clamp((XX - x + r) / (2 * r)); img[(np.abs(XX - x) < r + 2) & (YY < foot + 1)] = C('14101e') * dim; img[m] = ramp(clamp(.95 - 1.0 * v + .06 * np.sin(YY * .7 + XX * .3)), WOOD)[m] * dim
    for y in (30, 62, foot - 36, foot - 12): q = (np.abs(XX - x) < w * .62) & (np.abs(YY - y) < 4.6); img[(np.abs(XX - x) < w * .62 + 2) & (np.abs(YY - y) < 6.4)] = C('14101e') * dim; img[q] = ramp(clamp(1 - (XX - x + w * .62) / (1.24 * w)), WOOD)[q] * dim * 1.1
    if sign: box(img, x - 20, foot - 88, x + 20, foot - 66, '1c1420'); box(img, x - 18, foot - 86, x + 18, foot - 68, 'dcbc88'); [box(img, x - 13, y, x + b, y + 2, '6c4c3c') for y, b in ((foot - 81, 12), (foot - 75, 6))]


def shoe(img, x, y, k, a='4c3c5c', b='7c6488', flip=1, dim=1.):
    """A shoe as large as a hill."""
    u, v = (XX - x) * flip / k, (YY - y) / k; K = lambda c: C(c) * dim; m = (np.hypot(u / 40, (v + 8) / 17) < 1) & (v < 0) | (u > 8) & (u < 38) & (v > -52) & (v < 0); o = (np.hypot(u / 42, (v + 8) / 19) < 1) & (v < 2) | (u > 6) & (u < 40) & (v > -54) & (v < 2); img[o] = K('14101e'); img[m] = K(a); img[m & (v < -8 - .010 * (u + 14) ** 2 * (u < 8)) & (u < 26)] = K(b); img[(np.abs(u) < 43) & (np.abs(v - .5) < 3)] = K('1c1424'); [img.__setitem__((np.abs(v + 18 + 7 * i + (u - 10) * .2) < 1) & (u > 6) & (u < 24), K('dccce4')) for i in range(4)]


def far_crumbs(snow=False):
    img = np.zeros((H, W, 3)) + C('302c4c'); n = noise(H, W, 60, 4, 8); img[:] = ramp(clamp(YY / 200 + .16 * (n - .5)), [(0, '2c2844'), (.6, '5c4c68'), (1, '9c7c80')]); glow(img, 360, 190, 260, 'f4c090', .42)
    # the underside of the table is the sky: boards, very far up, and light along the edge
    q = YY < 34 + 8 * np.abs(XX - 360) / 360; img[q] = ramp(clamp(.2 + .4 * n + YY / 90), WOOD)[q] * .72; [img.__setitem__(q & (np.abs(YY - y - 3 * np.abs(XX - 360) / 360) < .8), C('1c1424')) for y in (10, 22)]; e = np.abs(YY - 34 - 8 * np.abs(XX - 360) / 360); img[e < 1.6] = C('f4cc98')
    tleg(img, 236, 22, 176, .66); tleg(img, 488, 22, 176, .66)
    shoe(img, 300, 186, .8, '3c5070', '6480a4', 1, .74); shoe(img, 420, 186, .8, '6c4c3c', 'a07858', -1, .74)
    # chairs: legs without an end
    for x in (356, 372, 560): box(img, x, 34, x + 7, 184, '1c1424'); box(img, x + 1, 34, x + 5, 184, '5c4448')
    tleg(img, 74, 46, 196, .92, True); tleg(img, 650, 46, 196, .92, True); shoe(img, 160, 200, 1.12, '34583c', '5c8c58', 1, .9)
    # fields up to the horizon
    q = YY > 184 + 3 * np.sin(XX / 40); img[q] = C('8c6c50')[None] * (1 - .2 * ((YY - 184) / 40)[q][:, None])
    for i, (x0, w, c, d) in enumerate(((-10, 96, 'b8945c', 'dcbc80'), (96, 84, '5c7c48', '88a860'), (188, 90, 'a87c50', 'd0a870'), (286, 70, '6c8850', '98b870'), (364, 92, 'b48c58', 'dcb87c'), (464, 80, '587848', '84a45c'), (552, 90, 'ac8454', 'd4ac74'), (650, 80, '64844c', '90b068'))): u = XX - x0 - (YY - 184) * (x0 - 330) * .012; m = q & (u > 2) & (u < w - 3); img[m] = C(c); img[m & (np.sin((u) * 1.1 + YY * .2) > .3)] = C(d)
    r = np.random.default_rng(6); [img.__setitem__(el(x, y, a, a * .7), C(c)) for x, y, a, c in zip(r.uniform(0, W, 34), r.uniform(190, 208, 34), r.uniform(1.4, 4, 34), r.choice(['e4b46c', 'f8dca4', 'c89458'], 34))]
    home(img, 556, 204, 34, 30, 3, (0,), .8, (2, 1), True, .9); home(img, 262, 202, 26, 24, 1, (1,), .7, (2, 1), True, .8)
    # the farm that lives off it: baskets
    for x in (524, 604, 236): img[(np.abs(XX - x) < 8 + (YY - 196) * .2) & (YY > 194) & (YY < 206)] = C('a87838'); img[(np.abs(XX - x) < 9 + (YY - 196) * .2) & (np.abs(YY - 195) < 1.6)] = C('f0c880')
    if snow:
        glow(img, 380, 80, 240, 'fce0b0', .4); r = np.random.default_rng(12)
        for x, y, a in zip(r.uniform(0, W, 120), r.uniform(36, 200, 120), r.uniform(1.2, 4.6, 120)): img[el(x, y, a + .8, a * .8 + .8)] = C('7c4c24'); img[el(x, y, a, a * .8)] = C('f0c884'); img[el(x - a * .2, y - a * .2, a * .5, a * .4)] = C('fff0c8')
    finish(img, 'crumbs', .45, .10)


# ---------------------------------------------------------------- what stands there

def basketful(seed=1):
    def paint(c): c.hull((0, 9, 0), drum(9, 13, 24, 17), 'wicker'); [c.hull((0, y, 0), drum(1.2, 14 + .22 * y, 24), 'breac') for y in (4, 11, 17)]; [c.blob(q, r, 'brea') for q, r in (((-7, 20, 2), 6), ((5, 20, 4), 7), ((0, 25, -1), 6), ((10, 21, -4), 4))]
    return 54, 44, 24, 12, paint, None


def loafend(seed=1):
    def paint(c): c.blob((0, 12, 0), (22, 15, 15), 'breac'); c.hull((-10, 12, 4), slab(3, 11, 11, 2), 'brea', R=rot('y', 20)); [c.blob(q, r, 'brea') for q, r in (((16, 3, 12), 4), ((22, 2, 6), 3), ((8, 2, 16), 3))]
    return 64, 46, 30, 12, paint, None


def parsley(seed=1):
    def paint(c):
        c.tube([(0, 0, 0), (1, 20, 0), (-1, 34, 0)], [2.4, 2, 1.4], 'pars')
        for a, y, l in ((40, 16, 14), (140, 18, 15), (70, 28, 14), (110, 30, 14), (20, 24, 12), (160, 27, 12)): t = np.radians(a); e = np.array([l * np.cos(t), y + l * np.sin(t), 0]); c.tube([(0, y, 0), e], [1.4, 1], 'pars'); [c.blob(e + np.array(d) * 1., 4.4, 'pars') for d in ((-4, 1, 1), (4, 1, 0), (0, 5, 1))]
    return 58, 66, 28, 10, paint, None


def rake(seed=1):
    def paint(c): c.tube([(4, 0, 0), (-2, 50, -2)], [1.8], 'mwood'); c.tube([(-12, 52, -2), (8, 50, -2)], [1.8], 'mwood'); [c.tube([(-11 + 4.6 * i, 52, -2), (-11 + 4.6 * i, 60, -2)], [1.2, .8], 'mtin') for i in range(5)]; [c.blob(q, r, 'brea') for q, r in (((8, 4, 6), 6), ((14, 3, 4), 4), ((0, 3, 9), 4), ((9, 9, 4), 4))]
    return 50, 72, 20, 10, paint, None


low.PLACES |= {'crumbs': ('8c7480', 'd0a488', '1c1828', '6c5450', [(basketful, 6, 1.35, 1), (parsley, 172, .60, 1), (rake, 612, .72, 1), (loafend, 716, 1.25, 2)])}


def field(g):
    """Trodden earth with furrows, and what the last breakfast has left."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (13 + d * .34); k = np.sin(u * 6.283 / 1.6); img = g['pick'](.46 + .13 * k + .16 * (g['fine'] - .5) + .20 * (g['mid_'] - .5) + .16 * g['pool'], '402c34', '604440', '846050', 'a88464', 'd0ac84'); r = np.random.default_rng(3)
    for x, y in zip(r.uniform(0, g['w'], 70), r.uniform(0, 1, 70) ** 1.6 * 90): a = 1.4 + y * .035; m = np.hypot((xx - x) / (a * 1.4), (d - 14 - y) / a) < 1; img[m] = C('e4b878')
    return img


low.FLOORS |= dict(crumbs=field); q0 = ('1c1828', '4c3840', '8c6c58'); low.FRONTS |= dict(crumbs=lambda s, r, a, b: [s.heap(x, 212, 104, 38, [(0, q0[0]), (.55, q0[1]), (1, q0[2])], int(x)) for x in (0, 720)]); low.NEAR |= dict(crumbs=q0[:2]); low.RAYS |= dict(crumbs=('ffdca8', 440, 4, 80, 5))
sp.ALL = ALL = ('crumbs',); sp.SHADE = dict(crumbs='1c1626'); sp.MORE = dict(crumbs={'snow': True}); sp.far_crumbs = far_crumbs


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('crumbs') if t == 'far' else ground('crumbs') if t == 'ground' else getattr(low, t)('crumbs')
