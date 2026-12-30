"""Icons of the harbour without a pier: what one finds in a beak that never says no."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_SEA = ramp('0c3458 1c5c88 3c94b0 80ccd0 c8f4e4 fcfff4')
B_SUN = ramp('6c3418 b06428 e8a044 fcd078 fff0b8 ffffff')
B_NIGHT = ramp('181c48 2c3878 4c64ac 80a0d4 bcdcf4 fcffff')
IRON = ramp('182038 3c4c68 7084a0 b4c8dc f4fcff')
FISH = ramp('2c4470 5c84ac 9cc8d8 e0f8f8 ffffff')
WATER = ramp('1c5c88 3c94b0 90dcdc f4ffff')
SOUP = ramp('a05820 e09c40 fcd890 fff8d8')
CREAM_ = ramp('9c98b4 d4d4e0 f8f8fc ffffff')
TEAL_ = ramp('1c4c58 2c7c84 5cb8b0 b4ecd8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('pier_oar')
def f(c):
    c.bg(B_SEA, 30, 16, 42, 1.3, seed=2301); c.put(blob((-2, 36), (12, 32), (26, 36), (38, 32), (50, 36), (50, 52), (-2, 52)), WATER, 3); c.put(line([(6, 44), (36, 9)], 5), WOOD, 1.8); c.put(line([(35, 11), (42, 3)], 3.4), GOLDG, 1.4); c.put(line([(38, 8), (45, 11), (43, 17)], 3), GOLDG, 1.2); c.flat(line([(2, 42), (9, 45), (16, 42)], 1.8), 'ffffff')


@icon('pier_oar', 1)
def f(c):
    c.bg(B_SEA, 22, 24, 42, 1.7, rays=13, seed=2302); [c.put(blob((x, 44), (x + dx - 3, y + 6), (x + dx, y), (x + dx + 4, y + 7), (x + 9, 44)), WATER, 2) for x, dx, y in ((1, -1, 22), (12, 0, 12), (24, 7, 14), (34, 10, 24))]; c.put(blob((-2, 40), (14, 37), (32, 38), (50, 40), (50, 52), (-2, 52)), WATER, 2.4); c.put(line([(-2, 6), (30, 33)], 5.4), WOOD, 1.8); c.put(line([(29, 32), (36, 38)], 4), GOLDG, 1.4); [c.flat(ell(x, y, 1.8, 2.2), 'ffffff') for x, y in ((8, 14), (22, 6), (40, 11))]


@icon('pier_herring')
def f(c):
    c.bg(B_SUN, 22, 26, 42, 1.5, rays=11, seed=2303); c.put(poly((36, 17), (46, 6), (44, 18), (47, 27), (37, 22)), FISH, 2); c.put(blob((3, 32), (12, 21), (28, 14), (39, 18), (32, 30), (17, 37), (6, 37)), FISH, 5); c.put(poly((20, 17), (28, 7), (31, 15)), FISH, 1.8); c.flat(ell(11.6, 30, 2.2, 2.4), '1c2848'); c.flat(line([(17, 25), (20, 29), (19, 34)], 1.6), '5c84ac'); [c.flat(line([(x, y), (x + 5, y - 2)], 1.4), '7ca8c4') for x, y in ((23, 23), (28, 26), (30, 20))]


@icon('pier_chowder')
def f(c):
    c.bg(B_NIGHT, 24, 14, 42, 1.2, seed=2304); c.put(blob((4, 25), (44, 25), (40, 38), (32, 45), (16, 45), (8, 38)), TEAL_, 5); c.put(ell(24, 25, 20, 6.4), CREAM_, 1.6); c.put(ell(24, 25.6, 16.4, 4.4), SOUP, 1.4); c.put(poly((28, 24), (33, 13), (37, 17), (35, 25)), FISH, 1.6); c.put(ell(17, 25, 4, 2.2), ramp('9c4c1c e08c3c fcc478'), 1); [c.flat(line([(x, 17), (x + 2.4, 13), (x, 9), (x + 2, 4)], 2), 'ffffff') for x in (12, 21)]


@icon('pier_tuba')
def f(c):
    c.bg(B_NIGHT, 16, 14, 44, 1.6, rays=11, seed=2305); c.put(line([(34, 16), (37, 30), (31, 41), (18, 41), (13, 32), (15, 20)], 6), GOLDG, 2.2); c.put(blob((3, 9), (26, 3), (24, 13), (19, 23), (12, 23), (6, 17)), GOLDG, 4); c.put(ell(14.6, 6.8, 12.6, 4.4), GOLDG, 1.6); c.flat(ell(14.6, 7, 8.6, 2.4), '6c3c10'); c.put(line([(34, 17), (41, 13)], 3.4), GOLDG, 1.2); [c.put(rect(x, 22, x + 4, 35, 1), IRON, 1.4) for x in (20, 26)]; [c.flat(ell(x, 21, 2.4, 1.6), 'fffad0') for x in (22, 28)]


@icon('pier_plank')
def f(c):
    c.bg(B_SEA, 34, 14, 42, 1.6, rays=11, seed=2306); q = lambda t, d: (2 + 40 * t - 8 * d, 36 - 24 * t - 11 * d)
    [c.put(line([q(t, -.2), (q(t, 0)[0] + 3, q(t, 0)[1] + 13)], 3.6), WOOD, 1.4) for t in (.12, .5, .88)]
    c.put(poly(q(-.05, 0), q(1.06, 0), q(1.06, 1), q(-.05, 1)), WOOD, 2.4); [c.flat(line([q(t, .04), q(t, .96)], 1.4), '5c3418') for t in (.12, .3, .48, .66, .84)]
    [c.flat(line([(x, y), (x + 9, y - 5.4)], 2), 'ffffff') for x, y in ((2, 14), (30, 44), (36, 36))]


@icon('pier_ferry')
def f(c):
    c.bg(B_SUN, 34, 14, 40, 1.3, seed=2307); c.put(rect(22, 5, 24.6, 20, 0), WOOD, 1); c.put(poly((25, 4), (38, 8), (25, 13)), TEAL_, 1.6); c.put(rect(13, 18, 34, 30, 2), CREAM_, 2.4); [c.put(ell(x, 23.6, 2.6, 2.6), WATER, 1) for x in (18, 24, 30)]; c.put(blob((3, 28), (45, 27), (40, 40), (9, 40)), TEAL_, 4); c.put(line([(4, 29), (44, 28)], 2.6), GOLDG, 1); c.put(blob((-2, 39), (10, 36), (24, 39), (38, 36), (50, 39), (50, 52), (-2, 52)), WATER, 2.4)


PAINT = OWN                                                                     # what skills.py asks for
