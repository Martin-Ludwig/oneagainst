"""Paints the place of the fifty-third act: python3 art/scene_shoes.py [layer]

underneath   below the long table of the feast: a sky of tablecloth with light behind it, and fourteen pairs of shoes"""
import sys
import numpy as np
import scene_spoon as sp
from scene_plank import *
from scene_plank import INK

low.SCRIPT = 'scene_shoes.py'
low.SEA = low.SEA | {'ucru': (R('8c5c30', 'cc9450', 'f0c884', 'fff0c0'), .1, .08), 'ushoe': (R('34243c', '5c4468', '9078a0', 'c8b4d4'), .3, .04), 'ubuc': (R('8c5c14', 'd8a034', 'fce080', 'ffffff'), .8, .0), 'ufru': (R('a04c14', 'e48c2c', 'fcc468', 'fff0b8'), .3, .04), 'usto': (R('3c2820', '6c4830', 'a47850', 'd8b080'), .1, .06)}


def limb(img, x, y0, y1, w, col, bend=0):
    m = (YY > y0) & (YY < y1); u = XX - x - bend * np.sin((YY - y0) / (y1 - y0) * np.pi); img[m & (np.abs(u) < w + 1.6)] = C(INK); q = m & (np.abs(u) < w); img[q] = (C(col) * np.clip(1.12 - (u / w + .3) * .3, .7, 1.25)[..., None])[q]


def shoe(img, x, y, s, col, d=1, kind='', trim='f0c860'):
    """A shoe seen from the side, y is the floor, d where its tip points."""
    u = (XX - x) * d / s; v = (YY - y) / s; f = lambda g: ((np.hypot((u - 6) / (12 + g), (v + 4) / (5.4 + g)) < 1) | (np.abs(u + 3) < 7 + g) & (v > -14 - g)) & (v < g); img[f(1.4 / s)] = C(INK); img[f(0)] = C(col); img[f(0) & (v < -8.4) & (u < 1)] = C(col) * .8; img[f(0) & (v > -1.8)] = C(INK) * 1.4; img[np.hypot((u - 9) / 4.4, (v + 6.6) / 1.6) < 1] = C(col) * 1.35
    if kind == 'buckle': img[(np.abs(u - 4) < 2.6) & (np.abs(v + 8) < 2)] = C(trim)
    if kind == 'cuff': img[f(.8 / s) & (v < -10.6)] = C(trim)
    if kind == 'button': img[np.hypot(u + 1, v + 6) < 1.6] = C(trim); img[np.hypot(u + 1, v + 11) < 1.6] = C(trim)


def pair_(img, x, y, s, leg, col, kind='', trim='f0c860', w=5.4, gap=22, d=1, tail=None):
    """Two legs that come down out of the light, with their shoes."""
    for i in (1, -1): limb(img, x + i * gap * s / 2, 44, y - 8 * s, w * s, leg, 2 * i); shoe(img, x + i * gap * s / 2 + 1.4 * s * d, y, s, col, d, kind, trim)


def paw(img, x, y, s, leg, toe, w=6., gap=22, claws='f8f0dc'):
    for i in (1, -1):
        a = x + i * gap * s / 2; limb(img, a, 44, y - 5 * s, w * s, leg); q = np.hypot((XX - a - 2 * s) / (11 * s), (YY - y + 4 * s) / (5 * s)); img[(q < 1.16) & (YY < y + 1)] = C(INK); img[(q < 1) & (YY < y)] = C(toe); [img.__setitem__(el(a + (6 + 4 * j) * s, y - 2 * s, 1.6 * s, 1.8 * s), C(claws)) for j in range(2)]


def far_underneath():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 71); img[:] = ramp(clamp((YY - 40) / 160 + .2 * (n - .5)), [(0, '7c4838'), (.45, '54302c'), (1, '3c2428')]); u = np.sin(XX / 21) + .5 * np.sin(XX / 9 + 1)
    glow(img, 384, 40, 330, 'ffb060', .30)
    # far away: the other side of the table, legs in the half dark
    for i, x in enumerate(range(20, 770, 58)): c = ('6c4840', '64463c', '745044')[i % 3]; [limb(img, x + d, 40, 150, 4, c) for d in (-8, 8)]; [shoe(img, x + d + 2, 156, .72, ('5c3c38', '4c3440')[i % 2], 1 if i % 2 else -1) for d in (-8, 8)]
    box(img, 0, 156, W, 158, '8c5c40')
    # the sky: a tablecloth with light behind it, folds and a hem of lace
    hem = 50 + 5 * np.sin(XX / 33) + 3 * np.sin(XX / 12 + 2); m = YY < hem; img[m] = ramp(clamp(1 - YY / 74 + .12 * u), [(0, 'd87c48'), (.4, 'f0a860'), (.8, 'fcd48c'), (1, 'ffecb8')])[m]; img[m & (np.abs((XX + 6 * np.sin(YY / 14)) % 41 - 20) < 1.4)] *= .88
    for x, r in ((150, 24), (300, 17), (470, 28), (620, 18)): img[el(x, 14, r, r * .42) & m] = C('e09454'); img[el(x, 14, r * .7, r * .3) & m] = C('e8a464')          # the plates show through
    a = (XX % 14 - 7) / 7; l = (YY >= hem - 2) & (YY < hem + 8 * np.sqrt(clamp(1 - a * a))); img[l] = C('fff4d8'); img[l & (np.hypot(XX % 14 - 7, YY - hem - 2.6) < 1.8)] = C('a05c44'); img[(YY > hem - 5) & (YY < hem - 2)] = C('fff8e4'); img[(np.abs(YY - hem - 8 * np.sqrt(clamp(1 - a * a))) < .9) & (YY > hem)] = C(INK)
    # the guests, by their feet: the mother, the mayor, himself, her, the king, the stag, the inspector
    pair_(img, 48, 204, 1.5, '4c5468', '3c4458', 'cuff', 'e89040', 9, 26); [img.__setitem__(el(48 + d, 178, 4, 3), C('f08c38')) for d in (-20, 20)]
    pair_(img, 140, 202, 1.15, '5878a8', '2c3c64', 'buckle', 'e8ecf8', 6)
    pair_(img, 226, 206, 1.35, '7c88a4', '7c4c30', 'cuff', 'b07c50', 6.4, 24, 1); pair_(img, 556, 206, 1.35, '8c98ac', '6c4430', 'cuff', 'f0e0c0', 6, 24, -1)
    paw(img, 636, 204, 1.3, 'c08850', '744830', 5, 24, '3c2820'); pair_(img, 722, 204, 1.45, '6c7484', '94683c', 'button', 'f0c860', 9, 28, -1); pair_(img, 474, 200, 1.05, 'a8644c', '54303c', 'button', 'f8d880', 5.4, 20, -1); paw(img, 312, 200, 1., '3c4c7c', 'e8a040', 2.6, 20)
    # a chair that looks empty: two small feet do not reach the floor
    for x in (372, 414): box(img, x - 3.4, 58, x + 3.4, 200, INK); box(img, x - 2, 58, x + 2, 200, 'a87850')
    box(img, 366, 96, 420, 105, INK); box(img, 367, 97.4, 419, 103.6, 'c89060'); [ (img.__setitem__(el(x, 112, 6.4, 5), C(INK)), img.__setitem__(el(x, 111.6, 5, 3.8), C('f8d8a0'))) for x in (386, 401)]; box(img, 384, 98, 404, 108, 'f8f4ec')
    [img.__setitem__(el(x, y, 1.8, 1.3), C('f0c884')) for x, y in ((92, 206), (180, 209), (270, 208), (344, 207), (448, 208), (520, 209), (598, 208), (680, 209))]
    box(img, 0, 208, W, 216, '5c3830'); box(img, 0, 207, W, 208.6, 'b07850'); finish(img, 'underneath', .45, .10)


def shoes(seed=1):
    """One pair that nobody is wearing just now."""
    def paint(c): [(c.hull((x, 5, z), slab(13, 4, 5.4, 3), 'ushoe'), c.hull((x + 7, 10, z), slab(6, 7, 5, 2.4), 'ushoe', new=False), c.hull((x, 1, z), slab(14, 1, 6, .8), 'usto'), c.hull((x - 1, 9.4, z + 1), slab(3, 1.4, 5, .4), 'ubuc')) for x, z in ((-16, -5), (12, 5))]
    return 76, 38, 36, 12, paint, None


def cherry(seed=1):
    """An orange that has rolled off the table, and crumbs."""
    def paint(c): c.blob((-5, 8, 0), 8.4, 'ufru'); c.blob((-5, 16, 0), (2, 1.2, 2), 'mwoo'); [c.hull((x, 2, z), slab(3, 2, 3, .8), 'ucru', R=rot('y', 30 * i)) for i, (x, z) in enumerate(((9, 3), (16, -3), (13, 8), (22, 2)))]
    return 56, 34, 22, 10, paint, None


def leg(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 8, 0), (0, 14, 0)], [6, 8, 5], 'usto'); c.hull((0, 15, 0), drum(1.6, 8, 18), 'usto'); c.tube([(0, 17, 0), (0, 34, 0), (0, 54, 0)], [7, 11, 7], 'usto'); c.hull((0, 56, 0), drum(1.6, 8.4, 18), 'usto'); c.hull((0, 72, 0), slab(8, 16, 8, 1), 'usto')
    return 40, 100, 20, 10, paint, None


low.PLACES |= {'underneath': ('a06848', 'fcc078', '1c1418', '5c3830', [(leg, 2, 1.2, 1), (cherry, 178, .8, 1), (shoes, 606, .8, 2), (shoes, 716, 1.3, 2)])}
low.FLOORS |= dict(underneath=wide('301c1c', '6c4030', '8c5840', 'ac7450', 'd89c68')); q0 = {'underneath': ('1c1418', '44282a', '8c5840')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(underneath=('ffcc88', 384, 5, 60, 5))
sp.ALL = ALL = ('underneath',); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, **{p: {} for p in ALL}}; sp.far_underneath = far_underneath


if __name__ == '__main__':
    for q in ALL:
        for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
