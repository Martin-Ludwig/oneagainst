"""Paints the place of the fifty-first act: python3 art/scene_scarf.py [layer]

shifts   a foundry from behind: the large furnace glows, lunch tins stand on a bench, and a stair leads up"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_minute import *
from scene_minute import INK

low.SCRIPT = 'scene_scarf.py'
low.SEA = low.SEA | {'iingo': (R('8c3c14', 'd87028', 'fcac48', 'ffe8a0'), .6, .04), 'icoal': (R('14101c', '282434', '443c50', '6c6478'), .2, .08), 'ibri': (R('4c2824', '80443c', 'b46c54', 'd8987c'), .0, .08), 'iblu': (R('24303c', '445464', '6c8090', 'a8bcc8'), .4, .05)}


def far_shifts():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 61); img[:] = ramp(clamp(YY / 210 + .16 * (n - .5)), [(0, '1c1c28'), (.6, '342c38'), (1, '5c4040')])
    for y in range(6, 206, 14): img[np.abs(YY - y) < .8] *= .8
    r = np.floor(YY / 14); img[np.abs((XX + 22 * (r % 2)) % 44) < 1] *= .8
    # a window towards the yard, high up, steam pipes
    for x in (68, 700): box(img, x - 40, 24, x + 40, 62, INK); q = quad(x - 37, 27, x + 37, 59); img[q] = ramp(clamp((YY - 27) / 32), [(0, '5c6c84'), (1, 'e0a070')])[q]; [box(img, x + d, 27, x + d + 2, 59, INK) for d in (-14, 12)]
    beam(img, 0, 12, W, 12, 5, '4c5868', '8c9cac'); beam(img, 236, 12, 236, 200, 5, '4c5868', '8c9cac'); [box(img, 229, y, 243, y + 6, '2c3440') for y in (40, 110, 170)]; beam(img, 540, 12, 540, 70, 4, '4c5868', '8c9cac')
    # the furnace: a round mouth in a wall of iron, and a hood above it
    box(img, 292, 34, 476, 202, INK); q = quad(295, 37, 473, 202); img[q] = ramp(clamp(.3 + .5 * n + (XX - 295) / 500), [(0, '2c3440'), (1, '586878')])[q]
    img[(YY < 38) & (YY > 12) & (np.abs(XX - 384) < 34 + (YY - 12) * 2.2)] = C(INK); img[(YY < 36) & (YY > 14) & (np.abs(XX - 384) < 31 + (YY - 12) * 2.2)] = C('445464')
    for y in (46, 190): [img.__setitem__(el(x, y, 2.6, 2.6), C('a8bcc8')) for x in range(306, 470, 18)]
    img[el(384, 122, 60, 58)] = C(INK); m = el(384, 122, 55, 53); d = np.hypot((XX - 384) / 55, (YY - 140) / 53); img[m] = ramp(clamp(d * .9 + .12 * (n - .5)), [(0, 'fffbd0'), (.35, 'fcd468'), (.7, 'f08c30'), (1, 'a83c18')])[m]
    [box(img, 384 + x - 2.4, 122 - 54, 384 + x + 2.4, 122 + 54, INK) for x in (-28, 0, 28)]; box(img, 328, 118, 440, 123, INK); [img.__setitem__(el(x, 172, a, 9) & m, C(c)) for x, a, c in ((362, 20, '5c2418'), (398, 24, '441c18'), (384, 14, '743018'))]; glow(img, 384, 130, 200, 'ff9438', .52)
    # the bench with lunch tins, each with a name on it
    box(img, 574, 158, 694, 165, INK); box(img, 576, 159, 692, 163.4, 'b07c50'); [box(img, x, 164, x + 6, 201, INK) for x in (584, 678)]; [box(img, x + 1, 164, x + 5, 201, '74503c') for x in (584, 678)]
    for x, c in ((594, '6c94b0'), (622, 'c88840'), (650, '7c9c68'), (676, '9c80a8')): box(img, x - 11, 140, x + 11, 158.6, INK); box(img, x - 9.6, 141.6, x + 9.6, 157.6, c); box(img, x - 9.6, 141.6, x + 9.6, 144.6, 'f0dcb8'); box(img, x - 6, 148.6, x + 6, 154, 'fff4dc'); box(img, x - 4, 150.6, x + 3, 151.8, '54404c'); box(img, x - 5, 136.4, x + 5, 138.4, INK); [box(img, x + s * 5 - 1, 136.4, x + s * 5 + 1, 141, INK) for s in (-1, 1)]
    # hooks with aprons and a clock for the shift
    for x, c in ((604, 'a06c44'), (640, '8c5c4c'), (672, 'a87c50')): box(img, x - 1, 84, x + 1, 92, 'a8bcc8'); img[(np.abs(XX - x) < 8 + (YY - 90) * .16) & (YY > 90) & (YY < 128)] = C(INK); img[(np.abs(XX - x) < 6.4 + (YY - 90) * .16) & (YY > 91.6) & (YY < 126.4)] = C(c)
    box(img, 590, 82, 688, 85, INK)
    # the stair that comes down from the front
    for i in range(9): box(img, 30 + 20 * i, 92 + 12 * i, 56 + 20 * i, 97 + 12 * i, INK); box(img, 31 + 20 * i, 93 + 12 * i, 55 + 20 * i, 95.6 + 12 * i, 'b88050')
    beam(img, 24, 92, 204, 202, 3, '6c4838', 'a87850'); beam(img, 40, 56, 210, 160, 1.6, '8c9cac', 'c8d4dc'); q = quad(0, 44, 34, 96); img[q] = C('f8d090'); box(img, 0, 90, 36, 97, INK); glow(img, 10, 70, 70, 'ffd890', .3)
    for x, s in ((262, 15), (500, 18)): [img.__setitem__(el(x + d, 200, s, s * .8), C(c)) for d, c in ((0, INK), (0, '3c3444'))][:1]; img[el(x, 201, s - 1.6, s * .8 - 1.6)] = C('3c3444'); [img.__setitem__(el(x + d, 196 - abs(d) * .2, 2.6, 2), C('f08c38')) for d in (-6, 1, 7)]
    box(img, 0, 200, W, 216, '4c3c40'); box(img, 0, 200, W, 201.4, 'e08c54'); finish(img, 'shifts', .45, .10)


def ingots(seed=1):
    def paint(c): [c.hull((x, y, z), slab(9, 4, 6, 1.2), 'iingo' if g else 'iblu') for x, y, z, g in ((-11, 4, 0, 0), (10, 4, 2, 0), (0, 12.4, 0, 1))]
    return 60, 40, 30, 10, paint, None


def coalbox(seed=1):
    def paint(c): c.hull((0, 9, 0), slab(18, 9, 11, .8), 'mwoo'); [c.blob((x, 19 + (i % 2) * 2, z), (6.4, 5, 5.4), 'icoal') for i, (x, z) in enumerate(((-11, 0), (-3, 4), (5, -2), (12, 3)))]; c.tube([(10, 18, 4), (20, 44, 0)], [1.7], 'mlat'); c.tube([(15, 45, 0), (25, 43, 0)], [1.7], 'mlat')
    return 62, 62, 28, 12, paint, None


def tins(seed=1):
    """A stool with two lunch tins."""
    def paint(c): c.hull((0, 20, 0), slab(15, 1.8, 9, .5), 'mlat'); [c.tube([(x, 19, z), (x * 1.2, 0, z)], [1.8], 'mwoo') for x in (-11, 11) for z in (-5, 5)]; c.hull((-5, 27, 0), slab(6.4, 5.6, 5, 1), 'iblu'); c.tube([(-8, 33, 0), (-8, 36, 0), (-2, 36, 0), (-2, 33, 0)], [.8], 'miro'); c.hull((8, 25.6, 1), slab(5, 4, 4.4, .8), 'mbra')
    return 48, 52, 24, 12, paint, None


low.PLACES |= {'shifts': ('8c5c50', 'e8a870', '181420', '442c34', [(ingots, 8, 1.35, 1), (tins, 178, .74, 1), (coalbox, 606, .76, 2), (ingots, 718, 1.25, 2)])}


def slabs(dark, a, b, c, d, warm='f0883c'):
    """Stone plates, warm in the middle where the furnace shines."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; z = np.maximum(yy - line + 16, 1); u = (xx - g['w'] / 2) / (34 + z * 1.1); i = np.floor(np.log(z / 16 + 1) * 3.2); j = np.abs((u + .5 * (i % 2) + .5) % 1. - .5); img = g['pick'](.40 + .06 * np.sin(i * 2.4 + np.floor(u + .5 * (i % 2) + .5) * 1.7) + .16 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .30 * g['pool'], dark, a, b, c, d); img[j < .016] = C(dark); e = np.log(z / 16 + 1) * 3.2 % 1; img[e < .07] = C(dark); m = np.exp(-((xx - g['w'] / 2) / (g['w'] * .20)) ** 2 - z / 60)[..., None] * .34; return img * (1 - m) + C(warm) * m
    return paint


low.FLOORS |= dict(shifts=slabs('1c1620', '3c3038', '54424a', '6c565c', '907478')); q0 = {'shifts': ('140f18', '3c2828', '8c5040')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(shifts=('ffb060', 384, 4, 70, 5))
sp.ALL = ALL = ('shifts',); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, **{p: {} for p in ALL}}; sp.far_shifts = far_shifts


if __name__ == '__main__':
    for q in ALL:
        for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
