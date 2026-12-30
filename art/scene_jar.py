"""Paints the places of the fifty-fourth act: python3 art/scene_jar.py [place] [layer]

cuckoohouse   behind the little door: shelves up to the roof, and in every jar a small moment goes round
notneeded     the same shelves at night, and in the middle half a midnight built of jars, with a painted moon and a small podium
towerdoor     the foot of the tower: all its hands turn, and hundreds of minutes push against the door from inside"""
import sys
import numpy as np
import scene_spoon as sp
from scene_shoes import *
from scene_shoes import INK

low.SCRIPT = 'scene_jar.py'
low.SEA = low.SEA | {'jgla': (R('4c7c94', '8cc4d0', 'd0f0ec', 'ffffff'), .9, .0), 'jlid': (R('6c2c58', 'a44c84', 'd880b0', 'f8bcd8'), .3, .04), 'jin_': (R('d89c50', 'f8cc80', 'fff0b8'), .1, .0), 'jwoo': (R('4c2c28', '84543c', 'b88854', 'e8c088'), .05, .08), 'jpap': (R('b4a084', 'ecdcb8', 'fffaec'), .0, .03)}
KINDS = ('cake', 'dance', 'rain', 'ship', 'snow', 'boat')


def tint(c, k): return C(c) * k


def jar(img, x, foot, w, h, kind='', lid='c06898', k=1., label=True):
    """A jar with a small moment in it. x is its middle, k how bright it is."""
    f = lambda g: (np.abs(XX - x) < w / 2 + g - 3 * clamp((foot - h * .80 - YY) / (h * .1))) & (YY > foot - h * .92 - g) & (YY < foot + g * .4); img[f(1.5)] = C(INK) * k; m = f(0); v = clamp((foot - YY) / h)
    img[m] = ramp(v, [(0, '7cb4c0'), (.5, 'b4dcdc'), (1, 'd8f0ec')])[m] * k; lit = (np.hypot((XX - x) / (w * .40), (YY - foot + h * .44) / (h * .34)) < 1) & m; base = {'cake': 'f8d49c', 'dance': 'f8c8c0', 'rain': '6c94b8', 'ship': '3c3c70', 'snow': '8cb0d8', 'boat': '94d0d4', '': 'c4e4e0'}[kind]; img[lit] = C(base) * k; y = foot - h * .44; a = w / 24
    def put(q, c): img[q & lit] = C(c) * k
    B = lambda x0, y0, x1, y1: (XX >= x + x0 * a) & (XX < x + x1 * a) & (YY >= y + y0 * a) & (YY < y + y1 * a); E = lambda cx, cy, rx, ry: np.hypot((XX - x - cx * a) / (rx * a), (YY - y - cy * a) / (ry * a)) < 1
    if kind == 'cake': put(B(-6, 2, 6, 8), 'a05c38'); put(B(-6, 0, 6, 2.6), 'fffaf0'); [(put(B(d - .7, -4, d + .7, 0), '3ca49c'), put(E(d, -5.4, 1.3, 1.8), 'ff9c34')) for d in (-3.4, 0, 3.4)]
    if kind == 'dance': [(put(B(d - 1.6, -1, d + 1.6, 7), c), put(E(d, -3, 1.9, 2), '8c5838' if d < 0 else 'ecc098')) for d, c in ((-2.4, '34447c'), (2.4, 'fffaff'))]; put(B(-2.4, 1, 2.4, 2.4), 'ecc098')
    if kind == 'rain': [put((np.abs((XX - x) / a - d - ((YY - y) / a) * .3) < .5) & (((YY - y) / a + 3 * d) % 5 < 2.4), 'd8f0fc') for d in (-7, -4, -1, 2, 5, 8)]; put(E(0, 0, 5.6, 4.4) & (YY < y), 'f8c04c'); put(B(-.6, 0, .6, 6), '5c3c2c')
    if kind == 'ship': [put(E(d, e, .9, .9), 'fff8d8') for d, e in ((-6, -5), (5, -6), (2, 5), (-4, 4))]; put(E(0, 0, 6, 2.8), 'd8dce8'); put(E(-1, -1.6, 2.4, 1.8), '5cc0c0'); put(B(4, -3, 6, 0), 'f09c38')
    if kind == 'snow': put(E(0, 5, 11, 4), 'fcfcff'); put(E(0, 1.4, 3, 3), 'ffffff'); put(E(0, -3, 2.1, 2.1), 'ffffff'); put(B(-2, -7, 2, -4.6), '34447c'); [put(E(d, e, .9, .9), 'ffffff') for d, e in ((-6, -4), (6, -2), (5, -7), (-5, 0))]
    if kind == 'boat': put(B(-12, 4, 12, 12), '4c94bc'); put(E(0, 3, 6, 2.6) & (YY > y + 2.4 * a), 'c87838'); put(B(-.6, -6, .6, 3), '5c3c2c'); put((XX > x + .6 * a) & (XX < x + .6 * a + (YY - y + 6 * a) * .7) & (YY < y + 2 * a) & (YY > y - 6 * a), 'fffaf0')
    img[(np.abs(XX - x + w * .36) < max(.9, w * .03)) & (YY > foot - h * .7) & (YY < foot - h * .16)] = C('ffffff') * k; box_(img, x - w * .40 - 1.4, foot - h - 1.4, x + w * .40 + 1.4, foot - h * .86, C(INK) * k); box_(img, x - w * .40, foot - h, x + w * .40, foot - h * .88, C(lid) * k); box_(img, x - w * .40, foot - h, x + w * .40, foot - h * .96, clamp(C(lid) * 1.35) * k)
    if label and w > 15: box_(img, x - w * .20, foot - h * .10 - 2, x + w * .20, foot - 1, C('fff4d8') * k)


def box_(img, x0, y0, x1, y1, c): img[(XX >= x0) & (XX < x1) & (YY >= y0) & (YY < y1)] = c


LIDS_ = ('c06898', '5c9c94', 'd09848', '7c74b4', 'c88058')


def shelves(img, rows, x0, x1, k=1., seed=1, step=30, gap=.0):
    r = np.random.default_rng(seed)
    for i, (y, h) in enumerate(rows):
        box_(img, x0, y, x1, y + 5, C(INK) * k); box_(img, x0, y + .8, x1, y + 4, C('a87848') * k); box_(img, x0, y + .8, x1, y + 1.8, C('dcac74') * k); x = x0 + 14 + 5 * (i % 3); n = 0
        while x < x1 - 10:
            w = r.uniform(.62, .84) * h
            if r.random() > gap: jar(img, x, y, w, h * r.uniform(.86, 1.), KINDS[(2 * n + 3 * i + int(r.integers(2))) % 6], LIDS_[int(r.integers(5))], k)
            x += w + r.uniform(5, 9); n += 1
    for x in np.arange(x0 + 118, x1, 150): box_(img, x - 3, 0, x + 3, rows[-1][0] + 5, C(INK) * k); box_(img, x - 1.8, 0, x + 1.8, rows[-1][0] + 5, C('8c5c3c') * k)


ROWS = [(40, 30), (80, 32), (124, 35), (172, 38)]


def attic(k=1., tone='5c3c44'):
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 81); img[:] = ramp(clamp(YY / 220 + .2 * (n - .5)), [(0, '3c2838'), (.6, tone), (1, '84584c')]) * k
    for x in range(8, W, 24): img[np.abs(XX - x) < .7] *= .82
    return img


def far_cuckoohouse():
    img = attic(); shelves(img, ROWS, 0, W, .92, 4)
    # a round window like the hole of a cuckoo clock, and a ladder that rolls along the shelves
    img[el(384, 96, 78, 78)] = C(INK); img[el(384, 96, 74, 74)] = C('b88050'); img[el(384, 96, 66, 66)] = C(INK); m = el(384, 96, 63, 63); img[m] = ramp(clamp((YY - 34) / 124), [(0, 'fce4b0'), (.6, 'f8c0a0'), (1, 'd88898')])[m]; wheel(img, 384, 100, 34, 11, c='a86c50', lit='d09868', a=.2, spokes=6); img[(np.abs(XX - 384) < 1.6) & m] = C(INK); img[(np.abs(YY - 96) < 1.6) & m] = C(INK); glow(img, 384, 96, 190, 'ffd8a0', .36)
    for a in (236, 262): beam(img, a, 0, a - 14, 206, 2, '74482c', 'c08c58')
    for y in range(12, 206, 17): beam(img, 236 - y * .068, y, 262 - y * .068, y, 1.4, '74482c', 'c08c58')
    # the roof beams of a very small house that is very large inside
    beam(img, -10, 34, 200, -20, 7, '3c7464', '68b094'); beam(img, W + 10, 34, W - 200, -20, 7, '3c7464', '68b094')
    box(img, 0, 204, W, 216, '6c4438'); box(img, 0, 203, W, 204.6, 'd0a070'); finish(img, 'cuckoohouse', .45, .10)


def half_midnight(img, k=1.):
    """A tower of jars, not quite finished, a round face and one hand, a painted moon on a rope, stars on threads."""
    box(img, 312, 0, 314, 40, 'a89070'); img[el(313, 54, 21, 21)] = C(INK); img[el(313, 54, 19, 19)] = C('fcecb0'); img[el(322, 49, 15, 15) & el(313, 54, 19, 19)] = C('4c4c88')
    for x, y in ((262, 34), (470, 24), (510, 60), (238, 84)): box(img, x - .5, 0, x + .5, y, 'a89070'); [beam(img, x - 5 * np.cos(a), y - 5 * np.sin(a), x + 5 * np.cos(a), y + 5 * np.sin(a), 1., 'fce48c', 'fff8d0') for a in (0, 1.05, 2.1)]
    for i, (y, h, n) in enumerate(((204, 34, 7), (166, 32, 6), (130, 30, 6), (96, 28, 5), (66, 26, 3))):
        w = h * .74; [jar(img, 400 + (j - (n - 1) / 2) * (w + 2) + (4 if n == 3 else 0), y, w, h, KINDS[(j * 5 + i) % 6], LIDS_[(i + 2 * j) % 5], 1.02) for j in range(n)]; box(img, 400 - n * (w + 2) / 2 - 3, y, 400 + n * (w + 2) / 2 + 3, y + 3.4, '3c3468')
    img[el(400, 112, 34, 34)] = C(INK); img[el(400, 112, 31, 31)] = C('e0b050'); img[el(400, 112, 27, 27)] = C('fff4d8'); [img.__setitem__(el(400 + 22 * np.sin(a), 112 - 22 * np.cos(a), 1.7, 1.7), C(INK)) for a in np.arange(0, 6.2, .5236)]; beam(img, 400, 112, 397, 94, 1.6, '34285c', '34285c'); beam(img, 400, 112, 399, 100, 2.2, '34285c', '34285c')


def far_notneeded():
    img = attic(.62, '4c3854'); shelves(img, ROWS, 0, W, .5, 9, gap=.22); m = np.abs(XX - 384) < 178; img[m] = ramp(clamp(YY / 204), [(0, '1c1c48'), (.6, '3c3878'), (1, '6c5c9c')])[m]; [box(img, x, 0, x + 5, 206, INK) for x in (203, 560)]; [box(img, x + 1, 0, x + 4, 206, 'a87848') for x in (203, 560)]
    for x in range(222, 556, 26): img[np.abs(XX - x - 3 * np.sin(YY / 30)) < .9] *= .84      # the night is a cloth
    half_midnight(img); glow(img, 400, 110, 170, 'ffe0a0', .32)
    # the small podium
    box(img, 484, 182, 540, 204, INK); box(img, 486, 184, 538, 203, 'b07848'); box(img, 480, 178, 544, 185, INK); box(img, 481, 179, 543, 183.6, 'e0b070'); img[el(512, 194, 5, 5)] = C('f0c850')
    box(img, 0, 204, W, 216, '4c3448'); box(img, 0, 203, W, 204.6, 'a88070'); finish(img, 'notneeded', .45, .10)


def far_towerdoor():
    img = np.zeros((H, W, 3)); n = noise(H, W, 70, 4, 88); img[:] = ramp(clamp(YY / 200 + .12 * (n - .5)), [(0, '141838'), (.6, '343470'), (1, '6c5490')]); r = np.random.default_rng(4); [img.__setitem__(el(r.uniform(0, W), r.uniform(0, 110), 1.1, 1.1), C('fff8e0')) for _ in range(70)]
    # the roofs of the town far behind
    for i, x in enumerate(range(-10, 780, 44)): h = 30 + 16 * ((i * 5) % 4); img[(np.abs(XX - x) < 21) & (YY > 200 - h)] = C('28285c'); img[(np.abs(XX - x) < (YY - 200 + h + 18) * 1.3) & (YY > 200 - h - 18) & (YY < 200 - h + 1)] = C('1c1c48'); (i % 3) or box(img, x - 4, 210 - h, x + 4, 220 - h, 'fcc868')
    # the tower and its large clock, whose hands turn too fast to be seen
    box(img, 212, 0, 556, 216, INK); q = quad(216, 0, 552, 216); img[q] = ramp(clamp((XX - 216) / 336 + .12 * (n - .5)), [(0, '544878'), (.4, '7c6ca0'), (1, '3c3060')])[q]; r_ = np.floor(YY / 13); img[q & ((YY % 13 < 1) | (np.abs((XX + 15 * (r_ % 2)) % 30) < 1))] *= .80
    img[el(384, 38, 76, 76)] = C(INK); img[el(384, 38, 72, 72)] = C('c89844'); img[el(384, 38, 62, 62)] = C(INK); m = el(384, 38, 59, 59); img[m] = C('fcf0d0'); d = np.hypot(XX - 384, YY - 38); a = np.arctan2(YY - 38, XX - 384)
    for t, l, w in ((.4, 52, .30), (2.5, 50, .30), (4.6, 52, .30), (1.5, 34, .4), (3.6, 34, .4), (5.6, 34, .4)): u = (a - t) % 6.283; q = (u < w) & (d < l) & m; img[q] = (C('fcf0d0') * (u / w)[..., None] ** .6 * 1. + C('6c5c94') * (1 - (u / w)[..., None] ** .6))[q]; beam(img, 384, 38, 384 + l * np.cos(t), 38 + l * np.sin(t), 1.8, '34285c', '34285c')
    # the door stands ajar, and it is bright and much too full behind it
    img[(np.abs(XX - 384) < 62) & (YY > 128 - np.sqrt(clamp(1 - ((XX - 384) / 62) ** 2)) * 26)] = C(INK); m = (np.abs(XX - 384) < 57) & (YY > 131 - np.sqrt(clamp(1 - ((XX - 384) / 57) ** 2)) * 24); img[m] = ramp(clamp((YY - 106) / 96), [(0, 'fff8d8'), (.5, 'fcd890'), (1, 'f0a8a0')])[m]; glow(img, 384, 160, 190, 'ffdc9c', .5)
    for i, (x, y) in enumerate(((350, 140), (372, 124), (398, 134), (420, 150), (360, 168), (404, 172), (384, 152), (426, 184), (342, 190))): c = ('5cbcb4', 'c06898', 'fffaf0', '6c94d8', 'f0b040')[i % 5]; img[el(x, y, 7, 7) & m] = C(INK); img[el(x, y, 5.6, 5.6) & m] = C(c)
    d = (XX - 446) / 66; q = (d > 0) & (d < 1) & (YY > 110 + 16 * d); img[q] = C(INK); q = (d > .04) & (d < .95) & (YY > 113 + 16 * d); img[q] = C('8c5c3c'); img[q & (np.abs((d * 4) % 1 - .5) > .42)] = C('54342c'); [img.__setitem__((d > .04) & (d < .95) & (np.abs(YY - y - 10 * d) < 3), C('b8a0c8')) for y in (140, 186)]
    for i in range(3): box(img, 296 - 16 * i, 200 + 5 * i, 472 + 16 * i, 206 + 5 * i, ('9c8cb8', '84749c', '6c5c84')[i])
    box(img, 0, 208, W, 216, '4c4070'); finish(img, 'towerdoor', .45, .10)


def glassy(seed=1):
    """Two jars on a small box."""
    def paint(c): c.hull((0, 7, 0), slab(20, 7, 11, .8), 'jwoo'); [(c.hull((x, 14 + h, 0), drum(h, r, 20), 'jgla'), c.hull((x, 14 + h * .9, r * .5), drum(h * .5, r * .66, 18), 'jin_'), c.hull((x, 15 + 2 * h, 0), drum(1.8, r * .84, 18), 'jlid'), c.hull((x, 14 + h * .4, r), slab(r * .5, 2.4, .6, .2), 'jpap')) for x, r, h in ((-9, 8.4, 11), (10, 7, 8))]
    return 58, 58, 28, 12, paint, None


def ladder(seed=1):
    def paint(c): [c.tube([(x, 0, z), (x * .6, 60, z - 8)], [1.8], 'jwoo') for x, z in ((-10, 5), (10, 5))]; [c.tube([(-10 + 1.0 * i * .55, 8 + 11 * i, 5 - 1.4 * i), (10 - 1.0 * i * .55, 8 + 11 * i, 5 - 1.4 * i)], [1.5], 'jwoo') for i in range(5)]; c.hull((16, 9, 4), drum(9, 7.4, 20), 'jgla'); c.hull((16, 19, 4), drum(1.6, 6.4, 18), 'jlid')
    return 50, 78, 20, 12, paint, None


def labels(seed=1):
    """A roll of labels and a pot of glue."""
    def paint(c): c.hull((-6, 9, 0), drum(4, 9, 24), 'jpap', R=rot('x', 86)); c.hull((-6, 9, 4.4), drum(.6, 4, 18), 'jwoo', R=rot('x', 86)); [c.hull((4 + 9 * i, 1, 4), slab(4, .5, 5, .2), 'jpap') for i in range(3)]; c.hull((14, 7, -5), drum(6, 5.4, 18), 'miro'); c.tube([(14, 12, -5), (19, 23, -5)], [1.2], 'jwoo')
    return 60, 38, 24, 12, paint, None


low.PLACES |= {'cuckoohouse': ('a47868', 'f8d0a0', '30242c', '6c4438', [(glassy, 8, 1.45, 1), (labels, 180, .8, 1), (ladder, 606, .8, 2), (glassy, 716, 1.35, 2)]), 'notneeded': ('5c4c74', 'f0d0a0', '1c1830', '4c3448', [(glassy, 8, 1.4, 1), (labels, 180, .76, 1), (glassy, 606, .74, 2), (ladder, 718, 1.25, 2)]), 'towerdoor': ('6c5c94', 'fcd8a8', '181838', '4c4070', [(bollard, 4, 1.3, 1), (bollard, 716, 1.3, 2)])}
low.FLOORS |= dict(cuckoohouse=wide('3c2428', '7c4c3c', 'a06c4c', 'c48c5c', 'ecc088'), notneeded=wide('28202c', '4c3848', '685060', '846c78', 'b098a0'), towerdoor=slabs('1c1a38', '3c3864', '544c80', '706498', '9c8cb8'))
q0 = {'cuckoohouse': ('30242c', '5c3c38', 'a07050'), 'notneeded': ('1c1830', '3c3048', '7c6478'), 'towerdoor': ('181838', '343060', '746498')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(cuckoohouse=('ffe0a8', 384, 5, 60, 5), notneeded=('d0c8ff', 330, 4, 60, 5), towerdoor=('ffe0a0', 384, 5, 70, 5))
sp.ALL = ALL = ('cuckoohouse', 'notneeded', 'towerdoor'); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, **{p: {} for p in ALL}}; sp.far_cuckoohouse, sp.far_notneeded, sp.far_towerdoor = far_cuckoohouse, far_notneeded, far_towerdoor


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
