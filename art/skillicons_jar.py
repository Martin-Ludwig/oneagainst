"""Icons from behind the little door."""
import numpy as np
from skillicons_shoes import *

OWN = {}
GLASS = ramp('3c7c9c 7cc0d4 b4e4ec e4f8f8 ffffff')
LID = ramp('6c2c58 a44c84 d880b0 f8bcd8 fff0f8')
JAM = ramp('9c4c10 d87820 f8a83c fcd880 fffbe0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def bell(c, x, y, k):
    c.put(poly((x - 11 * k, y + 8 * k), (x - 7.4 * k, y - 2 * k), (x - 5 * k, y - 9 * k), (x + 5 * k, y - 9 * k), (x + 7.4 * k, y - 2 * k), (x + 11 * k, y + 8 * k)), GOLD, 3 * k); c.put(ell(x, y - 10 * k, 2.6 * k, 2.6 * k), GOLD, 1); c.put(poly((x - 12 * k, y + 7 * k), (x + 12 * k, y + 7 * k), (x + 12 * k, y + 10 * k), (x - 12 * k, y + 10 * k)), GOLD, 1); c.put(ell(x, y + 12.6 * k, 3 * k, 3 * k), PLANK, 1)


def jar_(c, x, y, k, tilt=0):
    a = np.radians(tilt); q = lambda u, v: (x + k * (u * np.cos(a) - v * np.sin(a)), y + k * (u * np.sin(a) + v * np.cos(a))); c.put(poly(q(-7, -6), q(7, -6), q(8, 8), q(6, 10), q(-6, 10), q(-8, 8)), GLASS, 2 * k); c.put(poly(q(-7, -10), q(7, -10), q(7, -6), q(-7, -6)), LID, 1); c.flat(poly(q(-4, 2), q(4, 2), q(4, 7), q(-4, 7)), 'fff4d8')


@icon('cuckoohouse_hammer')
def f(c): c.bg(B_TEAL, 20, 26, 42, 1.4, seed=5401); c.put(line([(42, 43), (22, 18)], 3), PLANK, 1); c.put(poly((9, 20), (24, 7), (31, 15), (16, 28)), STEEL, 3); c.put(poly((9, 20), (13, 16.6), (20, 24.6), (16, 28)), GOLD, 1); [c.flat(line(p, 2.2), 'f4fff8') for p in ([(3, 28), (8, 30)], [(6, 38), (11, 34)], [(3, 14), (7, 17)])]


@icon('cuckoohouse_hammer', 1)
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5402); bell(c, 24, 24, 1.2); [c.flat(line(p, 2.2), 'fff8e0') for p in ([(5, 16), (9, 21)], [(43, 16), (39, 21)])]


@icon('cuckoohouse_hammer', 2)
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.4, rays=11, seed=5403); bell(c, 24, 25, 1.56)
    for s in (-1, 1): [c.flat(line([(24 + s * (18 + 4 * i), 5 + 2 * (1 - i)), (24 + s * (20.6 + 4 * i), 14), (24 + s * (18 + 4 * i), 23 - 2 * (1 - i))][:3], 2.2), 'fff8d8') for i in (0, .8)]


@icon('cuckoohouse_lid')
def f(c): c.bg(B_TEAL, 24, 20, 42, 1.4, seed=5404); c.put(poly((13, 24), (35, 24), (38, 32), (37, 46), (11, 46), (10, 32)), GLASS, 3); c.flat(ell(24, 24.6, 9, 2.4), '3c7c9c'); c.put(poly((9, 13), (30, 3), (36, 9), (14, 20)), LID, 3); c.flat(line([(12, 14), (31, 5)], 2), 'fff0f8'); [c.flat(line(p, 2.4), 'fff8d8') for p in ([(22, 21), (21, 18)], [(30, 20), (32, 16)], [(38, 23), (42, 20)], [(9, 24), (6, 21)])]


@icon('cuckoohouse_jam')
def f(c): c.bg(B_PLUM2, 22, 26, 42, 1.4, seed=5405); c.put(line([(45, 44), (28, 32)], 3.4), STEEL, 1); c.put(ell(18, 29, 15, 9.6), STEEL, 2); c.put(ell(18, 26.6, 12.4, 7.4), JAM, 3); c.flat(ell(13, 24.6, 3, 1.6), 'fffbe0'); c.put(poly((17, 11), (22, 11), (22, 26), (17, 26)), GLASS, 1); c.flat(line([(17.6, 21), (21.4, 17)], 1.6), 'd880b0'); c.put(drip(19.5, 6.4, 3.6), FIRE, 1)


@icon('cuckoohouse_shelf')
def f(c): c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5406); c.put(poly((0, 15), (47, 31), (47, 36), (0, 20)), PLANK, 1); jar_(c, 9, 9, .9, 19); jar_(c, 26, 15, .9, 32); jar_(c, 37, 40, .84, 70); jar_(c, 16, 38, .8, -36); [c.flat(line([(x, y), (x, y - 6)], 1.8), 'f0fff8') for x, y in ((26, 32), (6, 32), (43, 22))]


@icon('cuckoohouse_label')
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, rays=9, seed=5407); c.put(line([(12, 13), (4, 8), (3, 1)], 1.8), PLANK, .6); c.put(poly((8, 18), (15, 9), (43, 12), (40, 41), (11, 38)), PAPER, 3); c.flat(ell(14, 17, 2.2, 2.2), '6c4c3c'); h = lambda k: poly(*[(26.5 + k * 16 * np.sin(t) ** 3, 26 - k * (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))) for t in np.linspace(0, 6.283, 40)]); c.flat(h(.72), '6c2c58'); c.flat(h(.58), 'e88cc0')
