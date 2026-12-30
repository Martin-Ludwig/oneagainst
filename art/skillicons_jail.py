"""Icons of the unbreakable jail: what holds, and what gets out anyway."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_MEAD = ramp('24543c 408050 70b064 b0d880 e4f4b0 fcfff0')
B_CELL = ramp('141c38 283858 485c84 7c94b4 b8ccdc f4fcff')
B_WARM = ramp('5c3418 985c28 d09440 f0c86c fcecac fffef0')
B_PLUM = ramp('2c1848 4c2c70 7448a0 a478c8 d4b4e8 fcf0ff')
IRON = ramp('182038 3c4c68 7084a0 b4c8dc f4fcff')
DOOR = ramp('1c4454 2c7480 54a8a4 a4dcc8 f0fff0')
CAKE = ramp('8c5424 cc9044 f4c878 fcecb8')
CREAM_ = ramp('b098b0 e4d4e0 fcf8f8 ffffff')
SMOKE = ramp('7c7c98 b4b4c8 e4e4ec ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def bang(c, L, col='ffffff', w=2): [c.flat(line(p, w), col) for p in L]


@icon('outerdoors_knocker')
def f(c):
    c.bg(B_MEAD, 24, 30, 42, 1.4, rays=11, seed=2201); c.put(rect(8, -4, 40, 52, 3), DOOR, 3); c.put(ell(24, 12, 8, 8), GOLDG, 3); t = np.linspace(.5, 2.64, 14); c.put(line([(24 + 12.4 * np.cos(a), 24 + 13 * np.sin(a)) for a in np.linspace(-.9, 4.04, 24)], 5), GOLDG, 1.8); c.put(ell(24, 38, 5.4, 4.6), GOLDG, 2); [c.flat(ell(x, 11, 1.4, 1.7), '4c2c14') for x in (21, 27)]; bang(c, (((12, 40), (8, 44)), ((36, 40), (40, 44)), ((13, 34), (7, 34)), ((35, 34), (41, 34))))


@icon('outerdoors_lunch')
def f(c):
    c.bg(B_MEAD, 24, 14, 42, 1.1, seed=2202); c.put(blob((-2, 40), (24, 35), (50, 40), (50, 54), (-2, 54)), CREAM_, 3)
    for x in (4, 18, 32): c.flat(poly((x, 40), (x + 7, 39), (x + 5, 50), (x - 3, 50)), 'e09848')
    c.put(poly((8, 24), (36, 18), (41, 26), (41, 39), (10, 39)), CAKE, 3); c.put(poly((7, 24), (35, 15), (42, 24), (41, 28), (9, 29)), CREAM_, 2); c.flat(poly((10, 33), (41, 32), (41, 35), (10, 36)), 'c868a0'); c.put(ell(29, 15, 4.4, 4.2), PLUMI, 2)


@icon('outerdoors_bars')
def f(c):
    c.bg(B_CELL, 24, 24, 40, 1.4, seed=2203); c.flat(ell(24, 26, 11, 12), '283858'); [c.flat(ell(x, 24, 2, 2.6), 'fcf0b0') for x in (19.6, 28.4)]; [c.put(line([(x, -4), (x, 52)], 4.6), IRON, 1.8) for x in (9, 19, 29, 39)]; [c.put(rect(2, y, 46, y + 5, 1), GOLDG, 1.8) for y in (7, 38)]


@icon('outerdoors_chain')
def f(c):
    c.bg(B_WARM, 30, 30, 42, 1.4, rays=11, seed=2204); t = np.linspace(2.9, 5.1, 16); c.flat(line([(28 + 24 * np.cos(a), 30 + 25 * np.sin(a)) for a in t], 7), 'fcecac')
    for i, (x, y) in enumerate(((8, 6), (12, 11), (16.4, 15.6), (20.4, 20))):
        with at(x, y, 46): c.put(ell(0, 0, 4.6, 2.8 if i % 2 else 3.4), IRON, 1.4); c.flat(ell(0, 0, 2, 1), '3c2c34')
    c.put(ell(30, 31, 13, 13), IRON, 6); c.flat(ell(25, 26, 3.4, 2.8), 'f4fcff')


@icon('innercell_hairpin')
def f(c):
    c.bg(B_PLUM, 28, 28, 42, 1.3, seed=2205); c.put(ell(30, 29, 15, 15), GOLDG, 5); c.flat(ell(30, 25, 4.6, 4.6), '241430'); c.flat(poly((27.4, 26), (32.6, 26), (35, 39), (25, 39)), '241430'); c.put(line([(3, 4), (9, 14), (15, 14), (19, 22), (29, 26)], 3), IRON, 1.2); c.put(line([(9, 2), (13, 9), (19, 10), (22, 18), (30, 24)], 3), IRON, 1.2); c.flat(ell(29, 25, 1.6, 1.6), 'ffffff'); t = np.linspace(-1.1, .5, 8); c.flat(line([(30 + 19 * np.cos(a), 29 + 19 * np.sin(a)) for a in t], 2), 'fcf0ff')


@icon('innercell_oil')
def f(c):
    c.bg(B_CELL, 24, 14, 42, 1.2, seed=2206); c.put(blob((3, 42), (16, 38), (34, 37), (46, 41), (40, 46), (14, 47)), GOLDG, 2.4); c.flat(ell(18, 41, 6, 1.4), 'fffce0'); c.put(blob((20, 18), (36, 16), (42, 32), (38, 36), (19, 36), (15, 32)), DOOR, 5); c.put(rect(23, 11, 33, 17, 1), IRON, 2); c.put(line([(25, 12), (14, 9), (7, 18)], 3), IRON, 1.2); c.put(line([(38, 20), (45, 21), (45, 30), (41, 31)], 2.6), IRON, 1); c.put(blob((6.6, 20), (9.4, 27), (6.6, 30), (3.8, 27)), GOLDG, 1.8)


@icon('innercell_tea')
def f(c):
    c.bg(B_CELL, 24, 24, 40, 1.1, seed=2207); c.put(rect(-2, -2, 50, 50, 0), IRON, 2); c.flat(rect(6, 9, 42, 36, 2), '141c38'); c.flat(rect(8, 11, 40, 36, 1), 'fcdc94'); c.put(rect(4, 34, 44, 40, 1), GOLDG, 2); c.put(blob((13, 20), (33, 20), (31, 31), (27, 34), (19, 34), (15, 31)), CREAM_, 4); c.put(line([(33, 22), (38, 23), (37, 28), (32, 29)], 2.6), CREAM_, 1); c.put(ell(23, 20.4, 9.6, 2.6), CAKE, 1); [c.flat(line([(x, 16), (x + 2, 13), (x, 10), (x + 1.6, 7)], 1.6), 'ffffff') for x in (19, 26)]


@icon('innercell_bolt')
def f(c):
    c.bg(B_WARM, 24, 24, 42, 1.2, seed=2208); c.put(rect(-3, -2, 51, 50, 0), DOOR, 3); c.flat(rect(23, -2, 25.4, 50, 0), '143440')
    for y, d in ((14, 0), (33, 5)): [c.put(rect(x, y - 7, x + 6, y + 7, 1), GOLDG, 2) for x in (5 + d, 33 + d * .6)]; c.put(rect(1 + d, y - 3.6, 42 + d, y + 3.6, 2), IRON, 2.4); c.put(ell(17 + d, y - 6, 3.4, 3.6), IRON, 1.6)


@icon('innercell_breakout')
def f(c):
    c.bg(B_WARM, 20, 24, 40, 1.7, rays=13, seed=2209); [c.put(ell(x, y, a, b), SMOKE, 3) for x, y, a, b in ((8, 40, 11, 8), (24, 44, 12, 8), (40, 41, 11, 8), (4, 28, 7, 7))]
    with at(29, 20, 24): c.put(rect(-11, -17, 11, 17, 1.6), DOOR, 3); [c.put(rect(-6, y, 6, y + 10, 1), DOOR, 2) for y in (-13, 2)]; c.flat(ell(-7.6, 0, 2, 2), 'fce08c'); [c.put(rect(9, y, 14, y + 4, 0), GOLDG, 1) for y in (-12, 8)]
    bang(c, (((10, 8), (4, 3)), ((13, 16), (4, 15)), ((16, 4), (13, -2))), 'ffffff', 2.4)


PAINT = OWN                                                                     # what skills.py asks for
