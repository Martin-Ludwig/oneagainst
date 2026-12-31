"""Icons from the long queue: bowls, bread, and a very sharp pencil."""
import numpy as np
from skillicons_course import *

OWN = {}
SOUP = ramp('6c3418 a85c24 e09440 f8c878 fff0c4 ffffff')
SKN = ramp('6c3828 a86444 dc9c74 f8cca4 fff0dc ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('queueup_bowl')
def f(c):
    c.bg(B_MORN, 24, 24, 42, 1.4, rays=9, seed=5901); [c.put(line([(24 + 26 * s, 46), (24 + 19 * s, 34), (24 + 13 * s, 30)], [8, 6]), SKN, 2.4) for s in (-1, 1)]; c.put(poly((7, 18), (41, 18), (36, 32), (30, 38), (18, 38), (12, 32)), SEA_, 5); c.put(ell(24, 18, 18, 5), PAPER, 1.4); c.put(ell(24, 18.6, 14, 3.2), STEEL, 1); [c.put(ell(24 + 13 * s, 31 + 3 * i, 4, 2.4), SKN, 1) for s in (-1, 1) for i in (0, 1)]


@icon('queueup_bread')
def f(c):
    c.bg(B_ROSE, 24, 30, 42, 1.4, seed=5902); c.put(poly((23, 2), (43, 11), (29, 35), (12, 26)), CRUST, 3); c.put(poly((25, 7), (38, 13), (27, 30), (16, 25)), PAPER, 2); c.put(ell(24, 33, 21, 8), SEA_, 2); c.put(ell(24, 32.6, 17.4, 5.4), SOUP, 2); c.put(poly((14, 25), (28, 32.6), (25, 35), (13, 31)), SOUP, 1); c.put(poly((4, 34), (44, 34), (36, 47), (12, 47)), SEA_, 4); c.put(ell(39, 25, 2, 3), SOUP, 1); c.put(ell(9, 24, 1.8, 2.6), SOUP, 1)


@icon('queueup_pot')
def f(c):
    c.bg(B_PLUM2, 24, 20, 42, 1.4, rays=11, seed=5903); c.put(poly((13, 26), (35, 26), (40, 41), (33, 47), (14, 47), (8, 40)), SOUP, 4); c.put(poly((8, 6), (40, 6), (38, 26), (10, 26)), STEEL, 5); c.put(ell(24, 26, 16, 4), STEEL, 1.6); c.put(ell(24, 26.6, 12.6, 2.6), SOUP, 1); [c.put(line([(24 + 16 * s, 12), (24 + 21 * s, 12), (24 + 21 * s, 19), (24 + 15 * s, 19)], 2.6), STEEL, 1) for s in (-1, 1)]; [c.put(ell(x, y, 2.6, 2), GOLD, 1) for x, y in ((18, 36), (29, 40), (25, 33))]


@icon('queueup_place')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5904)
    for s in (-1, 1): c.put(line([(24 + 26 * s, 8), (24 + 11 * s, 21), (24 + 27 * s, 41)], [8, 9.4, 8]), VIOL if s < 0 else GOLD, 3)
    c.put(poly((14, 23), (34, 23), (34, 44), (14, 44)), PAPER, 2); c.flat(line([(20, 27.6), (28, 27.6), (24, 32.6), (28.4, 36), (25, 40), (19.6, 39)], 2.8), '3c4c80')


@icon('queueup_review')
def f(c):
    c.bg(B_NITE, 24, 24, 42, 1.4, rays=10, seed=5905); c.put(poly((7, 8), (30, 5), (34, 40), (11, 43)), TEALR, 2.4); c.put(poly((10, 10), (28, 7.6), (31, 37.6), (13, 40)), PAPER, 1); [c.flat(line([(13.6 + .1 * i, 15 + 5 * i), (26 - 3 * (i % 2) + .3 * i, 13.4 + 5 * i)], 1.8), '6c7894') for i in range(5)]
    c.put(poly((40, 3), (46, 8), (27, 32), (21, 27)), GOLD, 2.4); c.put(poly((21, 27), (27, 32), (17, 38)), PAPER, 1); c.flat(poly((19.6, 32), (22.4, 34.4), (17, 38)), '2c2440'); c.put(poly((40, 3), (46, 8), (43.6, 11), (37.6, 6)), PINKR, 1)


PAINT = OWN
