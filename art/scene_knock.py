"""Paints the place of the fifty-fifth act: python3 art/scene_knock.py [place] [layer]

sleepingship  the corridor of the old ship at night: round windows, and behind each of them somebody sleeps. lit1, lit2, lit3: so many of the windows are bright"""
import sys
import numpy as np
import scene_spoon as sp
from scene_jar import *
from scene_jar import INK

low.SCRIPT = 'scene_knock.py'
WINDOWS = ((76, 98), (232, 98), (536, 98), (692, 98))


def sleeper(img, x, y, r, lit, i=0):
    """A round window of a cabin and the shadow of somebody who sleeps in it. Awake, the shadow sits up."""
    img[el(x, y, r + 9, r + 9)] = C(INK); img[el(x, y, r + 7, r + 7)] = C('5c6c94'); img[el(x, y, r + 7, r + 7) & (YY < y - r * .4)] = C('8ca0c4'); img[el(x, y, r + 2, r + 2)] = C(INK)
    for a in np.arange(.4, 6.3, 1.0472): img[el(x + (r + 4.6) * np.cos(a), y + (r + 4.6) * np.sin(a), 1.7, 1.7)] = C('c8d4e8')
    m = el(x, y, r, r); v = clamp((YY - y + r) / (2 * r)); img[m] = (ramp(v, [(0, 'fff0b8'), (1, 'f8b868')]) if lit else ramp(v, [(0, '3c4c7c'), (1, '26305c')]))[m]; q = np.zeros((H, W), bool); d = 1 if i % 2 else -1
    if lit: q |= el(x + 3 * d, y + r * .05, r * .30, r * .32) | (np.abs(XX - x - 3 * d) < r * .42) & (YY > y + r * .4)
    else: q |= el(x + d * r * .42, y + r * .40, r * .26, r * .24) | (YY > y + r * .52) | el(x - d * r * .25, y + r * .62, r * .62, r * .34)
    if i % 4 == 0: q |= (np.abs(XX - x - (3 * d if lit else d * r * .62)) < 3) & (YY < y + (r * -.1 if lit else r * .5)) & (YY > y - (r * .55 if lit else r * -.05))                    # a nightcap
    img[m & q] = C('8c4c34' if lit else '141a3c')
    if not lit:
        for j, (dx, dy, z) in enumerate(((0, -.02, 4), (.22, -.28, 5.4), (.02, -.58, 7))): X_, Y_ = x + d * r * dx, y + r * dy; img[m & (np.abs(XX - X_) < z) & ((np.abs(YY - Y_ + z) < 1.1) | (np.abs(YY - Y_ - z) < 1.1) | (np.abs(XX - X_ + (YY - Y_)) < 1.3) & (np.abs(YY - Y_) < z))] = C('7c90c4')
    else: glow(img, x, y, r * 3.2, 'ffd890', .42)


def far_sleepingship(kind=''):
    n = noise(H, W, 60, 4, 91); img = np.zeros((H, W, 3)); img[:] = ramp(clamp(YY / 210 + .14 * (n - .5)), [(0, '20284c'), (.6, '343e68'), (1, '4c5880')])
    for x in range(0, W + 1, 78): img[np.abs(XX - x) < 1.4] = C('1c2244'); img[(XX > x + 1.4) & (XX < x + 3)] *= 1.22
    for y in (14, 186):
        img[(YY > y) & (YY < y + 10)] = C('1c2244'); img[(YY > y + 1.4) & (YY < y + 8)] = C('5c4c5c'); img[(YY > y + 1.4) & (YY < y + 3)] = C('94808c'); [img.__setitem__(el(x, y + 5, 1.7, 1.7), C('b8a4a8')) for x in range(20, W, 39)]
    # at the end of the corridor a large window with a moon
    img[el(384, 98, 72, 72)] = C(INK); img[el(384, 98, 69, 69)] = C('5c6c94'); img[el(384, 98, 69, 69) & (YY < 70)] = C('8ca0c4'); img[el(384, 98, 60, 60)] = C(INK); m = el(384, 98, 57, 57); img[m] = ramp(clamp((YY - 40) / 116), [(0, '0c1030'), (1, '2c3870')])[m]; r = np.random.default_rng(5); [img.__setitem__(el(r.uniform(336, 432), r.uniform(48, 150), 1.1, 1.1) & m, C('fff8e0')) for _ in range(26)]
    img[el(366, 84, 21, 21) & m] = C('f4f0dc'); img[el(360, 79, 5, 4) & m] = C('d0ccc4'); img[el(372, 92, 4, 3.4) & m] = C('d0ccc4'); [img.__setitem__((np.abs((XX if s else YY) - (384 if s else 98)) < 1.8) & m, C('5c6c94')) for s in (0, 1)]; glow(img, 366, 84, 150, 'c8d8ff', .30)
    k = int(kind[3:]) if kind else 0; order = (1, 2, 0)
    for i, (x, y) in enumerate(WINDOWS): sleeper(img, x, y, 36, i in order[:k], i)
    # a pipe under the ceiling, slippers on the boards
    img[(YY > 26) & (YY < 36)] = C('1c2244'); img[(YY > 27.4) & (YY < 34)] = C('7c5c54'); img[(YY > 27.4) & (YY < 29.4)] = C('bc9080'); [box(img, x, 23, x + 8, 39, '1c2244') or box(img, x + 1.4, 24.4, x + 6.6, 37.6, 'a07c70') for x in (150, 306, 456, 612)]
    box(img, 0, 206, W, 216, '2c2c4c'); box(img, 0, 205, W, 206.6, '7c7490'); finish(img, 'sleepingship', .45, .10)


def slippers(seed=1):
    """A chest, a pair of slippers on it and a folded blanket."""
    def paint(c): c.hull((0, 9, 0), slab(20, 9, 11, 1.2), 'jwoo'); c.hull((0, 19, 0), slab(21, 1.6, 12, .6), 'jwoo'); [c.hull((-6, 22 + 3 * i, 0), slab(11 - .6 * i, 1.5, 7, 1.), m) for i, m in enumerate(('jgla', 'jpap', 'jgla'))]; [(c.blob((10 + 6 * i, 22.6, 2), (3, 2, 5.4), 'jlid'), c.blob((10 + 6 * i, 24, 5), (3, 2.4, 3), 'jlid')) for i in (0, 1)]
    return 58, 46, 28, 12, paint, None


def pipes(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 40, 0), (-10, 52, 0), (-10, 84, 0)], [4.4], 'jwoo'); [c.hull((0, y, 0), drum(2, 6, 18), 'jgla') for y in (6, 30)]; c.hull((6, 22, 4), drum(1, 6.4, 18), 'jgla', R=rot('x', 88)); c.tube([(6, 22, 6), (6, 27, 6)], [.8], 'jlid')
    return 48, 100, 24, 12, paint, None


low.PLACES |= {'sleepingship': ('4c5c80', 'c0d0f0', '141828', '34385c', [(slippers, 4, 1.4, 1), (slippers, 184, .76, 1), (pipes, 616, .8, 2), (pipes, 718, 1.35, 2)])}
low.FLOORS |= dict(sleepingship=wide('1c1c38', '34304c', '504460', '6c5c78', '9c8ca0'))
q0 = {'sleepingship': ('10142c', '2c3458', '5c6890')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(sleepingship=('b8c8ff', 366, 4, 60, 4))
sp.ALL = ALL = ('sleepingship',); sp.SHADE = {**sp.SHADE, 'sleepingship': '10142c'}; sp.MORE = {**sp.MORE, 'sleepingship': {k: k for k in ('lit1', 'lit2', 'lit3')}}; sp.far_sleepingship = far_sleepingship


if __name__ == '__main__':
    n = [a for a in sys.argv[1:] if a in ALL] or ALL; t_ = [a for a in sys.argv[1:] if a not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in n:
        for t in t_: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
