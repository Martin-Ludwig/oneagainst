"""Icons from the market and the larder: apples, a silver rosette, coats of an onion, a loaf with one good minute."""
import numpy as np
from skillicons_twelve import *

OWN = {}
GREEN = ramp('2c4424 54782c 88b044 bcd86c e8f4b0 ffffff')
SKIN_ = ramp('6c3824 a86434 dc9c54 f4cc88 fff0cc ffffff')
SILV = ramp('343c54 68748c a0acc0 d0d8e4 f0f4fa ffffff')
B_MARK = ramp('3c4848 5c706c 8ca094 c0ccb4 ecf0d4 ffffff')
B_LARD = ramp('2c2040 4c3860 78588c ac88b0 e0c4d8 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def apple(c, x, y, r, lean=0):
    c.put(line([(x, y - r * .7), (x + r * .3 + lean, y - r * 1.45)], [2, 1.5]), PLANK, 1); c.put(ell(x - r * .32, y, r * .74, r * .92) | ell(x + r * .32, y, r * .74, r * .92), GREEN, r * .5); c.put(ell(x + r * .72 + lean, y - r * 1.22, r * .46, r * .24), LEAF, 1); c.flat(ell(x - r * .5, y - r * .38, r * .2, r * .28), 'fbffe0')


@icon('tasteless_apple', 0)
def f(c): c.bg(B_ROSE, 24, 25, 42, 1.4, seed=5801); apple(c, 24, 28, 14.4)


@icon('tasteless_apple', 1)
def f(c): c.bg(B_ROSE, 24, 25, 42, 1.4, rays=9, seed=5802); apple(c, 33, 18, 9.4); apple(c, 17, 32, 11.6)


@icon('tasteless_apple', 2)
def f(c):
    c.bg(B_ROSE, 14, 34, 46, 1.4, rays=13, seed=5803); [apple(c, x, y, 5.8) for x, y in ((29, 16), (22, 21), (15, 27))]
    c.put(poly((26, 5), (45, 16), (32, 38), (13, 27)), PLANK, 3); [c.flat(line([(26 + 19 * 0 - 4.3 * i, 5 + 7.3 * i), (45 - 4.3 * i, 16 + 7.3 * i)], 1.6), '4c2c24') for i in (1, 2)]; [apple(c, x, y, r) for x, y, r in ((17, 35, 6.4), (8, 41, 6.2), (7, 27, 5.4))]


@icon('tasteless_radish')
def f(c):
    c.bg(B_TEAL, 24, 20, 42, 1.4, rays=12, seed=5804); [c.put(poly((24 + 2 * s, 26), (24 + 11 * s, 26), (24 + 15 * s, 46), (24 + 9 * s, 42), (24 + 5 * s, 46)), SEA_, 2) for s in (-1, 1)]
    c.put(np.any([ell(24 + 12 * np.cos(a), 19 + 12 * np.sin(a), 4.4, 4.4) for a in np.arange(0, 6.28, .628)], 0), SILV, 1.6); c.put(ell(24, 19, 11, 11), SILV, 3); c.put(ell(24, 19, 7.6, 7.6), PAPER, 1); c.flat(line([(20.6, 16), (23.4, 13.8), (27, 15), (26.4, 18.4), (21, 24), (28, 24)], 2.4), '4c5878')


@icon('tasteless_price')
def f(c):
    c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=5805); c.put(line([(9, 5), (14, 8), (16, 14)], 2), CORD, 1); c.put(poly((10, 17), (20, 9), (43, 27), (30, 44)), PAPER, 3); c.flat(ell(17.6, 16.4, 2.4, 2.4), '3c2440'); [c.flat(line(p, 2), '8c7c9c') for p in ([(22, 24), (31, 31)], [(20, 29), (28, 35.4)])]; c.put(line([(9, 38), (42, 13)], 4.2), TEALR, 1.6)


@icon('tasteless_awning')
def f(c):
    c.bg(B_MARK, 24, 30, 42, 1.4, seed=5806); [c.flat(line([(x, y), (x - 2.4, y + 6)], 1.7), 'f4fcff') for x, y in ((9, 2), (20, 0), (31, 3), (42, 1), (46, 10), (4, 11))]; [c.put(line([(24 + 16 * s, 26), (24 + 16 * s, 46)], 3), PLANK, 1) for s in (-1, 1)]
    for i in range(5): x0, x1 = 9 + 6 * i, 15 + 6 * i; X0, X1 = 3 + 8.4 * i, 11.4 + 8.4 * i; c.put(poly((x0, 13), (x1, 13), (X1, 27), (X0, 27)) | ell((X0 + X1) / 2, 27, 4.2, 4.2), PAPER if i % 2 else TEALR, 1.6)


@icon('tasteless_coats')
def f(c):
    c.bg(B_ROSE, 24, 28, 42, 1.4, rays=9, seed=5807); [c.put(line([(24, 14), (24 + 6 * s, 4)], [3, 1.4]), GREEN, 1) for s in (-1, 0, 1)]
    for s, w in ((-1, 0), (1, 0)): c.put(poly((24 + 3 * s, 14), (24 + 14 * s, 19), (24 + 22 * s, 30), (24 + 20 * s, 43), (24 + 14 * s, 45), (24 + 15 * s, 33), (24 + 8 * s, 24)), SKIN_, 2)
    c.put(poly((24, 10), (29, 18), (36, 27), (34, 38), (28, 43), (20, 43), (14, 38), (12, 27), (19, 18)), VIOL, 4); [c.flat(line([(24 + 1.6 * s, 15), (24 + 5.4 * s, 27), (24 + 3.6 * s, 40)], 1.4), 'f4e4fc') for s in (-1, 1)]


def cushion_(c, y, k=1.): c.put(poly((24 - 19 * k, y - 5 * k), (24 - 8 * k, y - 7 * k), (24 + 8 * k, y - 7 * k), (24 + 19 * k, y - 5 * k), (24 + 17 * k, y + 2 * k), (24 + 19 * k, y + 8 * k), (24, y + 9 * k), (24 - 19 * k, y + 8 * k), (24 - 17 * k, y + 2 * k)), VIOL, 4 * k); [c.put(ell(24 + 20 * k * s, y + t * k, 2.8 * k, 2.8 * k), GOLD, 1) for s in (-1, 1) for t in (-5, 8)]


@icon('larder_cushion')
def f(c):
    c.bg(B_LARD, 24, 24, 42, 1.4, rays=10, seed=5808); cushion_(c, 29, 1.)
    [c.put(poly((24, 25), (24 + 13 * s, 14), (24 + 15 * s, 29)), GOLD, 2) for s in (-1, 1)]; [c.put(poly((24, 26), (24 + 3 * s, 41), (24 + 9 * s, 39)), GOLD, 1) for s in (-1, 1)]; c.put(ell(24, 25, 4, 4), GOLD, 1.5)


@icon('larder_cover')
def f(c):
    c.bg(B_LARD, 24, 22, 42, 1.4, rays=12, seed=5809); m = ell(24, 23, 15, 15) | poly((9, 23), (39, 23), (39, 38), (9, 38)); c.put(m, GLASS, 5); c.put(ell(24, 34, 9, 4.4), VIOL, 2); c.put(ell(24, 26, 6.6, 6.6), GREEN, 3); c.flat(line([(14, 32), (13.4, 22), (17, 14.6)], 2.4), 'ffffff'); c.put(poly((5, 37), (43, 37), (40, 44), (8, 44)), GOLD, 2); c.put(ell(24, 6.4, 3.6, 3.6), GOLD, 1)


@icon('larder_minute')
def f(c):
    c.bg(B_BRAS, 24, 30, 42, 1.4, rays=11, seed=5810); [c.flat(line([(x + 2 * np.sin(t * 6), 17 - 14 * t) for t in np.linspace(0, 1, 8)], 2.2), 'fff8e8') for x in (13, 24, 35)]
    c.put(ell(24, 32, 20, 12.4), SKIN_, 6); [c.put(line([(x + 3, 24), (x - 3, 31)], 3.4), GOLD, 1) for x in (14, 24, 34)]; c.flat(ell(12, 27, 2.4, 1.6), 'fffbe8')


@icon('larder_list')
def f(c):
    c.bg(B_MEAD, 24, 24, 42, 1.4, seed=5811); c.put(poly((12, 5), (38, 3), (36, 42), (31, 45), (26, 42), (21, 45), (15, 42)), PAPER, 3); [c.flat(line([(18, y), (32 - 3 * (y > 28), y - .8)], 2.2), '6c7894') for y in (13, 29, 35)]; c.flat(line([(18, 21), (32, 20.4)], 2.2), '6c7894'); c.put(line([(8, 25), (43, 15)], 3.6), TEALR, 1.4)


@icon('larder_jar')
def f(c):
    c.bg(B_ROSE, 28, 26, 42, 1.4, seed=5812); [c.flat(line(p, 2.2), 'fff4ec') for p in ([(2, 15), (9, 15)], [(1, 24), (7, 24)], [(3, 33), (10, 33)])]
    a = np.radians(34); q = lambda u, v: (29 + u * np.cos(a) - v * np.sin(a), 25 + u * np.sin(a) + v * np.cos(a)); c.put(poly(q(-12, -10), q(12, -10), q(14, -6), q(14, 13), q(10, 17), q(-10, 17), q(-14, 13), q(-14, -6)), GLASS, 3); c.put(poly(q(-11, -4), q(11, -4), q(11, 11), q(8, 14), q(-8, 14), q(-11, 11)), JAM, 4); c.put(poly(q(-12, -17), q(12, -17), q(12, -10), q(-12, -10)), GOLD, 2); c.put(poly(q(-6, 0), q(6, 0), q(6, 9), q(-6, 9)), PAPER, 1); c.put(line([(5, 45), (43, 45)], 2.4), PLANK, 1)


PAINT = OWN
