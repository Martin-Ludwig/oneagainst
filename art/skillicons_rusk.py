"""Icons from below the table: jam, bread, butter and sugar."""
import numpy as np
from skillicons_sink import *

OWN = {}
B_TABLE = ramp('341c14 7c4420 bc7c34 ecb464 fce0a0 fffbe4')
B_FIELD = ramp('1c3424 34603c 689c50 a8cc78 e0f0b0 fcfff0')
B_PLUM = ramp('24142c 542c58 8c5090 c48cc0 ecc8e4 fff4ff')
BREAD = ramp('7c3c14 b8702c e4a850 f8d48c fff0c8')
CRUMB = ramp('c89450 ecc888 fcecc4 fffbec')
JAM = ramp('4c1438 842460 c04c88 f08cb4 ffd8e4')
BUTTER = ramp('b88018 ecbc38 fce070 fff8c0')
CUBE = ramp('8c9cc4 c4d4ec f0f8ff ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('crumbs_jam')
def f(c):
    c.bg(B_FIELD, 24, 18, 42, 1.4, seed=4401); c.put(blob((5, 30), (10, 17), (22, 11), (36, 14), (44, 27), (43, 37), (34, 40), (30, 46), (25, 39), (18, 40), (14, 47), (9, 40)), JAM, 6); c.flat(blob((14, 23), (20, 17), (27, 16), (22, 20), (17, 27)), 'ffe4ec'); [c.put(ell(x, y, r, r), JAM, r * .5) for x, y, r in ((7, 8, 3), (42, 7, 2.4), (45, 44, 2.6))]; [c.flat(ell(x, y, 1.6, 1.2), 'fcd0a0') for x, y in ((29, 24), (36, 29), (23, 32), (31, 34))]


@icon('crumbs_roll')
def f(c):
    c.bg(B_TABLE, 24, 20, 44, 1.5, rays=11, seed=4402); c.put(ell(24, 33, 19, 12), BREAD, 7); [c.put(line([(x, 25 + abs(x - 22) * .16), (x + 5, 31), (x + 6, 37)], 3), CRUMB, 1) for x in (11, 20, 29)]; [c.flat(line([(x, 17), (x + 3, 13), (x, 8), (x + 3, 3)], 2.2), 'fffbec') for x in (13, 22, 32)]


@icon('crumbs_loaf')
def f(c):
    c.bg(B_PLUM, 24, 40, 44, 1.5, rays=13, seed=4403); [c.flat(line([(x, y), (x, y + h)], 2), 'fff4ff') for x, y, h in ((7, 0, 14), (17, -2, 8), (32, -2, 9), (42, 1, 13))]; c.put(poly((4, 25), (9, 15), (36, 9), (45, 16), (44, 29), (13, 37), (5, 33)), BREAD, 7); c.put(blob((4, 25), (8, 17), (14, 18), (17, 26), (14, 36), (6, 33)), CRUMB, 2); [c.put(line([(x, 13 - (x - 20) * .2), (x + 4, 20 - (x - 20) * .2)], 3), CRUMB, 1) for x in (20, 28, 36)]; [c.flat(ell(x, y, r, r * .8), 'fcecc4') for x, y, r in ((12, 43, 2), (24, 41, 1.6), (36, 38, 2), (30, 46, 1.4))]


@icon('crumbs_spread')
def f(c):
    c.bg(B_FIELD, 14, 12, 42, 1.4, seed=4404); c.put(blob((2, 14), (16, 12), (24, 22), (32, 35), (48, 38), (50, 50), (-2, 50)), BUTTER, 5); c.flat(line([(8, 18), (17, 18), (25, 32), (33, 42), (46, 44)], 2), 'fffce0'); c.put(poly((5, 4), (17, 1), (21, 9), (18, 15), (6, 16)), BUTTER, 3); [c.flat(line([a, b], 1.8), 'fcfff0') for a, b in (((27, 8), (36, 17)), ((34, 5), (43, 14)), ((37, 21), (45, 28)))]


@icon('crumbs_sugar')
def f(c):
    c.bg(B_TABLE, 24, 24, 44, 1.8, rays=16, seed=4405); c.put(poly((10, 19), (26, 13), (40, 19), (39, 36), (24, 43), (11, 36)), CUBE, 2); c.flat(poly((10, 19), (26, 13), (40, 19), (24, 25)), 'ffffff'); c.flat(poly((24, 25), (40, 19), (39, 36), (24, 43)), 'acbcdc'); c.flat(line([(24, 25), (24, 42)], 1.2), '8c9cc4'); r = np.random.default_rng(3); [c.flat(ell(x, y, .9, .9), '9cacd0') for x, y in zip(r.uniform(12, 23, 10), r.uniform(25, 38, 10))]; [(c.flat(line([(x - q, y), (x + q, y)], 1.6), 'fffbe4'), c.flat(line([(x, y - q), (x, y + q)], 1.6), 'fffbe4')) for x, y, q in ((8, 9, 4), (42, 9, 5), (6, 41, 3), (43, 42, 3.4))]
