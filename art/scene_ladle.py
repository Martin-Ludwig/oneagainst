"""Paints the place of the fifty-ninth act: python3 art/scene_ladle.py [place] [layer]

queueup  the deck in the morning. A line of people with bowls goes once round the mast, and in the middle of it a pot steams"""
import sys
import numpy as np
import scene_spoon as sp
from scene_course import *

low.SCRIPT = 'scene_ladle.py'
low.SEA = low.SEA | {'lpot': (R('28344c', '4c6484', '88a4bc', 'd4e4ec'), .8, .02), 'lsou': (R('9c5420', 'e09040', 'fcd08c'), .4, .03)}
COATS = ('4c9c98', '6c84b8', 'a874a8', 'd8a048', '7ca868', 'b87c8c', '8c7460'); HEADS = ('ecbc98', '8c5c44', 'd49c78', 'f0d0b0'); HATS = ('5c4478', None, 'd8a048', '3c6c74', None, '8c5c48', '7c98c4')


def folk(img, x, foot, s, i, d=1):
    """Somebody from the village who holds a bowl in front of them. d: where they look."""
    e = lambda a, b, r, t, c: img.__setitem__(el(x + a * d * s, foot + b * s, r * s, t * s), C(c)); [box(img, x + a * s - 1.8 * s, foot - 8 * s, x + a * s + 1.8 * s, foot, '3c3040') for a in (-3, 3)]; e(0, -17, 8.4, 12, INK); e(0, -17, 7.2, 10.8, COATS[i % 7]); e(-2.4, -20, 3, 6, 'ffffff') if False else None; e(0, -33, 7.6, 7.6, INK); e(0, -33, 6.4, 6.4, HEADS[i % 4]); e(3, -33.6, 1, 1.6, INK)
    if HATS[i % 7]: e(0, -38, 7.6, 4.4, INK); e(0, -38, 6.4, 3.2, HATS[i % 7]); u = x + 2 * d * s; box(img, min(u - 9 * s, u + 9 * s), foot - 37.6 * s, u + 9 * s, foot - 35.6 * s, INK)
    else: e(-1.6, -37, 6, 3.6, ('5c4038', 'd8a868', '3c3440')[i % 3])
    bx = x + 11 * d * s; q = lambda g: (YY > foot - 20 * s - g) & (YY < foot - 13 * s + g) & (np.abs(XX - bx) < (6.4 * s + g) * (1 - .4 * (YY - foot + 20 * s) / (7 * s))); img[q(1.2)] = C(INK); img[q(0)] = C(('f0f0e8', '94c8dc', 'f0b060')[i % 3]); beam(img, x + 3 * d * s, foot - 19 * s, bx - 3 * d * s, foot - 15 * s, 1.6 * s, COATS[i % 7], COATS[i % 7])


def far_queueup():
    img = np.zeros((H, W, 3)); air(img, '5890b8', 'b4d8dc', 'fcecc4', 150); glow(img, 384, 170, 260, 'fff0c8', .5); n = noise(H, W, 70, 3, 59); m = YY > 142 - 12 * n; img[m] = ramp(clamp((YY - 128) / 60), [(0, 'f4ecec'), (1, 'd8d4e4')])[m]
    # rail, deck, mast with its sail
    box(img, 0, 128, W, 134, INK); box(img, 0, 129, W, 133, 'c08c58'); [box(img, x - 2.4, 134, x + 2.4, 164, INK) or box(img, x - 1.2, 134, x + 1.2, 164, 'a87448') for x in range(20, W, 46)]; m = YY > 162; img[m] = ramp(clamp((YY - 162) / 54), [(0, 'a4744c'), (1, 'd4a470')])[m]; [box(img, 0, y, W, y + 1.2, '7c5038') for y in (163, 171, 181, 194)]
    box(img, 377, 0, 391, 178, INK); box(img, 379, 0, 389, 178, 'a87448'); box(img, 379, 0, 382, 178, 'dcac74'); [box(img, 376, y, 392, y + 4, 'e8c88c') for y in (58, 132)]; beam(img, 250, 22, 518, 22, 3, 'a87448', 'dcac74'); v = clamp((YY - 24) / 70); sail = (YY > 24) & (YY < 94 + 7 * np.cos((XX - 384) / 40)) & (np.abs(XX - 384) < 120 - 10 * np.sin(v * 3.14)); img[sail] = C('f4e8d0') * .96; img[sail & (np.abs(XX - 384) < 9)] = C('d8c4a8'); [img.__setitem__(sail & (np.abs(XX - x) < 1), C('d4c0a4')) for x in (290, 336, 432, 478)]; e_ = sail ^ ((YY > 25.4) & sail & np.roll(sail, 2, 0) & np.roll(sail, -2, 0) & np.roll(sail, 2, 1) & np.roll(sail, -2, 1)); img[e_] = C(INK)
    beam(img, 389, 20, 740, 130, 1, '6c5040', '6c5040'); beam(img, 379, 20, 28, 130, 1, '6c5040', '6c5040')
    # the line goes behind the mast and comes back in front of it
    for i, x in enumerate(np.linspace(196, 590, 13)): folk(img, x, 176 - 6 * np.sin((x - 196) / 394 * 3.14), .72, i, 1)
    for i, x in enumerate((20, 64, 108, 152)): folk(img, x, 204 - 3 * i, 1.12 - .06 * i, i + 3, 1)
    for i, x in enumerate((624, 666, 708, 750)): folk(img, x, 186 + 6 * i, .84 + .1 * i, i + 6, -1)
    x, y = 384, 206; box(img, x - 40, y - 44, x + 40, y - 2, INK); img[el(x, y - 2, 40, 7)] = C(INK); box(img, x - 38, y - 43, x + 38, y - 3, '58708c'); img[el(x, y - 3, 38, 5.6)] = C('58708c'); box(img, x - 38, y - 43, x - 26, y - 3, '94acc0'); box(img, x + 24, y - 43, x + 38, y - 3, '445870'); img[el(x, y - 44, 43, 8)] = C(INK); img[el(x, y - 44, 41, 6.4)] = C('b4c4d4'); img[el(x, y - 43.6, 36, 4.8)] = C('e09848'); [img.__setitem__(el(x + a, y - 43.6 + b, 4, 1.4), C('fcd494')) for a, b in ((-15, 0), (4, 1.4), (19, -1))]
    [img.__setitem__(np.hypot((XX - x - a - 5 * np.sin(YY / 8 + a)) / 5, 0) < clamp((YY - 100) / 60) * (YY < y - 48), img[np.hypot((XX - x - a - 5 * np.sin(YY / 8 + a)) / 5, 0) < clamp((YY - 100) / 60) * (YY < y - 48)] * .5 + .5) for a in (-20, 2, 22)]
    box(img, 0, 206, W, 216, 'b88858'); box(img, 0, 206, W, 208, 'ecc890'); finish(img, 'queueup', .45, .10)


def bigpot(seed=1):
    def paint(c): c.hull((0, 14, 0), drum(12, 17, 28), 'lpot'); c.hull((0, 27, 0), drum(1.8, 18.6, 28), 'lpot'); c.blob((0, 27, 0), (15.6, 2.6, 15.6), 'lsou'); [c.tube([(17 * s, 20, 0), (23 * s, 21, 0), (23 * s, 15, 0), (17 * s, 14, 0)], [1.8], 'lpot') for s in (-1, 1)]; c.tube([(5, 27, 4), (13, 46, 4)], [1.5], 'mwoo')
    return 60, 60, 30, 10, paint, None


def bowls(seed=1):
    def paint(c): [c.hull((x, 3 + 5 * j, 0), drum(2.8, 6, 20, 10), ('mstr', 'mcre', 'mvel')[(i + j) % 3]) for i, x in enumerate((-13, 11)) for j in range(4 - i)]; c.tube([(-14, 22, 8), (12, 3, 14)], [1.2], 'tbra')
    return 58, 42, 29, 10, paint, None


low.PLACES |= {'queueup': ('b4a898', 'fff0cc', '3c3444', 'c89c68', [(bowls, 8, 1.4, 1), (bigpot, 716, 1.25, 1)])}
low.FLOORS |= dict(queueup=wide('5c3c30', '8c5c40', 'a87850', 'c89868', 'ecc894'))
q0 = {'queueup': ('3c2c34', '6c4c40', 'a87c58')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(queueup=('fff0c8', 560, 5, 70, 5))
sp.ALL = ALL = ('queueup',); sp.SHADE = {**sp.SHADE, **{p: q[0] for p, q in q0.items()}}; sp.MORE = {**sp.MORE, 'queueup': {}}; sp.far_queueup = far_queueup


def main(names, names_of):
    n = [a for a in sys.argv[1:] if a in names] or names; t_ = [a for a in sys.argv[1:] if a not in names] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: names_of['far'](q) if t == 'far' else names_of['ground'](q) if t == 'ground' else getattr(low, t)(q)


if __name__ == '__main__': main(ALL, globals())
