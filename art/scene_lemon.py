"""Paints the place of the sixty-first act: python3 art/scene_lemon.py [place] [layer]

icebox  the inside of an icebox: walls of frost, a small lamp, and an armchair in the snow"""
import sys
import numpy as np
import scene_spoon as sp
from scene_pinch import *

low.SCRIPT = 'scene_lemon.py'
low.SEA = low.SEA | {'isno': (R('88a8cc', 'c8dcf0', 'f4faff', 'ffffff'), .3, .04), 'iice': (R('4c88b8', '94c8e4', 'd0f0fc', 'ffffff'), 1.1, .0), 'ilem': (R('a87c1c', 'e8bc38', 'fce484', 'fffbd4'), .4, .03), 'icha': (R('34486c', '5c7ca8', '94b4d4', 'd4e8f4'), .1, .06)}


def snow_(img, line, seed=1): m = YY > line; t = clamp((YY - line) / 44 + .3 * (noise(H, W, 40, 3, seed) - .5)); img[m] = ramp(t, [(0, 'ffffff'), (.4, 'e4f0fc'), (1, 'a8c4e4')])[m]; img[np.abs(YY - line) < 1.2] = C('ffffff')


def far_icebox():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 61); f = noise(H, W, 7, 2, 62); img[:] = ramp(clamp(.2 + np.hypot((XX - 384) / 460, (YY - 90) / 260) * .8 + .3 * (n - .5) + .1 * (f - .5)), [(0, 'dcf4fc'), (.4, 'a8d4ec'), (.8, '6ca0cc'), (1, '4c78ac')])
    # the shelves of the box are grids of wire, and everything has a coat of frost
    for y in (58, 116): box(img, 0, y, W, y + 5, '3c6490'); box(img, 0, y, W, y + 2, 'c8e4f4'); [box(img, x, y + 5, x + 1.6, y + 9, '3c6490') for x in range(4, W, 12)]
    for x, y, w, h, c in ((60, 58, 44, 30, 'c8a0c8'), (128, 58, 30, 36, 'f0dc78'), (622, 58, 52, 26, 'a8d0a8'), (700, 58, 34, 38, 'f0b890'), (96, 116, 60, 32, 'f0dc78'), (668, 116, 58, 36, 'b0a8dc')): box(img, x - w / 2 - 1.6, y - h - 1.6, x + w / 2 + 1.6, y, INK); box(img, x - w / 2, y - h, x + w / 2, y, c); box(img, x - w / 2, y - h, x + w / 2, y - h + 8, 'f8fcff'); [img.__setitem__(el(u, y - h + 8, 4, 3 + 2 * ((u // 8) % 2)), C('f8fcff')) for u in np.arange(x - w / 2 + 4, x + w / 2, 8)]
    r = np.random.default_rng(9)
    for x in np.arange(6, W, 21): L = r.uniform(12, 44) * (.5 + abs(x - 384) / 400); q = (np.abs(XX - x) < 6.4 * (1 - YY / L)) & (YY < L); img[q] = C('e4f6fe'); img[q & (XX > x + 1)] = C('9cc8e4')
    # the little lamp
    glow(img, 384, 34, 220, 'fff4c0', .6); box(img, 364, 0, 404, 14, INK); box(img, 367, 0, 401, 12, 'c8dcec'); img[el(384, 22, 15, 13)] = C(INK); img[el(384, 21, 13, 11)] = C('fff8d8')
    snow_(img, 172 - 16 * noise(H, W, 130, 2, 63) + 10 * np.cos((XX - 384) / 130), 64)
    # an armchair, and beside it a small table with a bowl
    x, y = 566, 200; B = lambda a, b, c, d, z: (box(img, x + a - 1.8, y + b - 1.8, x + c + 1.8, y + d + 1.8, INK), box(img, x + a, y + b, x + c, y + d, z)); B(-27, -72, 27, -8, '6888b8'); B(-23, -68, 23, -30, '88a8d0'); B(-38, -42, -24, -4, '5474a4'); B(24, -42, 38, -4, '5474a4'); B(-24, -30, 24, -16, 'a8c4e0'); img[el(0 + x, y - 72, 27, 5)] = C('ffffff'); [img.__setitem__(el(x + a, y - 43, 8, 4), C('ffffff')) for a in (-31, 31)]; [box(img, x + a - 3, y - 4, x + a + 3, y + 4, INK) for a in (-30, 30)]
    x = 632; box(img, x - 16, y - 30, x + 16, y - 26, INK); box(img, x - 2, y - 26, x + 2, y + 2, INK); img[el(x, y - 34, 9, 5)] = C(INK); img[el(x, y - 34.6, 7.6, 3.8)] = C('94c8dc'); img[el(x, y - 39, 6, 4.4)] = C('fce484')
    snow_(img, 198 - 6 * noise(H, W, 60, 2, 65) + 3 * np.sin(XX / 60), 66); finish(img, 'icebox', .45, .10)


def drift(seed=1):
    """A heap of snow with a spoon in it."""
    def paint(c): c.blob((0, 3, 0), (22, 11, 14), 'isno'); c.blob((12, 2, 5), (12, 7, 9), 'isno'); c.tube([(-4, 8, 2), (-9, 30, 2)], [1.4], 'iice'); c.blob((-10.6, 36, 2), (4.6, 7, 2), 'iice', R=rot('z', 14))
    return 62, 56, 30, 10, paint, None


def cubes(seed=1):
    def paint(c): [c.hull((x, y, z), slab(8.4, 8.4, 8.4, 1.6), 'iice', R=rot('y', a)) for x, y, z, a in ((-9, 8.4, 0, 14), (11, 8.4, 3, -20), (1, 25, 0, 30))]; c.blob((3, 34, 0), (8, 3, 8), 'isno')
    return 58, 54, 28, 10, paint, None


low.PLACES |= {'icebox': ('b4d0e4', 'fffbe0', '28446c', 'c8dcf0', [(drift, 8, 1.5, 1), (cubes, 716, 1.3, 1)])}
low.FLOORS |= dict(icebox=slabs('5c88b8', '8cb4d8', 'b4d4ec', 'd8ecf8', 'fcffff'))
q2 = {'icebox': ('4470a4', '94bce0', 'f4fbff')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q2.items()}; low.NEAR |= {p: q[:2] for p, q in q2.items()}; low.RAYS |= dict(icebox=('fffbe0', 384, 5, 60, 5))
sp.ALL = ALL = ('icebox',); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q2.items()}}; sp.MORE = {**sp.MORE, 'icebox': {}}; sp.far_icebox = far_icebox


if __name__ == '__main__': main(ALL, globals())
