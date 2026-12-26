"""Icons of the Office set."""
from skillparts import *

PAINT = {}
B_DESK = ramp('0c1c20 14302f 204c46 347060 589878 94c89c d8f0c8')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')
TEAL = ramp('0c2428 184440 2c7464 54a884 a0dcac e4fcd8')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('office_staple')
def f(c):
    c.bg(B_DESK, 30, 20, 36, .95, seed=71)
    c.put(line([(5, 41), (42, 41)], 6, False), IRON, 2.4); c.put(blob((3, 38), (3, 27), (12, 23), (26, 17), (40, 9), (45, 12), (43, 19), (28, 27), (14, 34)), RED, 6); c.put(line([(8, 34), (24, 29), (41, 21)], 4, False), STEEL, 1.6); c.put(ell(9, 33, 3.4), GOLD, 2)
    for x, y, a in ((37, 30, 12), (27, 35, -14)):
        with at(x, y, a): c.halo(rect(-5, -3, 5, 3), 'ffffff', 3, .5); c.put(rect(-5, -3, 5, -.4) | rect(-5, -3, -2.8, 5) | rect(2.8, -3, 5, 5), STEEL, 1.2)


@icon('office_decaf')
def f(c):
    c.bg(B_DESK, 24, 14, 36, 1., seed=72)
    for x, a in ((17, 1), (25, -1), (32, 1)): c.flat(line([(x, 11), (x + 3 * a, 7), (x - 2 * a, 3), (x + a, -2)], [2.6, 2.2, 1]), 'f4fff0', .5)
    c.put(poly((10, 16), (38, 16), (34, 46), (14, 46)), PAPER, 6); c.put(poly((11.4, 24), (36.6, 24), (35, 37), (13, 37)), TEAL, 6); c.put(rect(8, 11, 40, 17, 2.4), ramp('2c1814 54301c 885030 c08850 ecc890'), 2.4)
    with at(24, 30.6): c.put(ell(0, 0, 4.4, 5.4, 25), ramp('5c3414 a06428 e0a850 f8dc98'), 2); c.flat(line([(1.6, -4.4), (-.8, 0), (-1.6, 4.4)], 1.2), '5c3414', .3)


@icon('office_form')
def f(c):
    c.bg(B_DESK, 24, 20, 36, 1., seed=73)
    with at(24, 25, -10):
        c.put(rect(-15, -20, 15, 20, 1), PAPER, 2); c.flat(rect(-11, -16, 3, -13.6), '4c4458', .3); [c.flat(rect(-11, y, 11, y + 1.4), 'a8a0a8', .3) for y in (-9, -4, 1, 6, 11)]; c.flat(rect(5, -17, 12, -11) & ~rect(6, -16, 11, -12), '4c4458', .3)
    for a, b in (((9, 12), (39, 40)), ((39, 11), (10, 41))): c.fire(line([a, b], [4, 7, 5]), E_RED, .9, halo='ff4d4d', hr=3, hk=.5)


@icon('office_cabinet')
def f(c):
    c.bg(B_DESK, 24, 16, 36, .95, seed=74); c.put(rect(9, 2, 39, 47, 1.6), TEAL, 4)
    for y in (5, 34): c.put(rect(12, y, 36, y + 11, 1), TEAL, 2.4, v=.05); c.put(rect(19, y + 6, 29, y + 8, 1), GOLD, 1)
    for i, x in enumerate((9, 15, 21, 27, 33)): c.put(rect(x, 13 + (i % 2) * 2, x + 6.4, 26), PAPER if i != 2 else RED, 1.4)
    c.put(rect(6, 20, 42, 35, 1.6), TEAL, 3, v=.14); c.put(rect(17, 29, 31, 31.6, 1), GOLD, 1.2); c.put(rect(17, 23, 31, 27, .6), PAPER, 1)


@icon('office_stamp')
def f(c):
    c.bg(ramp('0c1c20 1c3430 345048 6c7058 b09c6c e8cc90 fff4d0'), 24, 30, 38, 1.05, rays=11, seed=75)
    m = ell(24, 40, 21, 6.4); c.fire(m & ~ell(24, 40, 17, 4.4), E_RED, .8, halo='ff4d4d', hr=3, hk=.5); c.flat(rect(12, 38.6, 36, 41.4) & m, 'ff9a7a', .4)
    c.put(ell(24, 5, 7.4, 6.4), WOOD, 5); c.put(poly((20.6, 9), (27.4, 9), (29.4, 20), (18.6, 20)), WOOD, 3); c.put(rect(9, 18, 39, 29, 2), WOOD, 4); c.put(rect(8, 28, 40, 33, 1), RED, 2); c.put(rect(9, 20, 39, 22.4), GOLD, 1)
    for x in (5, 43): c.flat(line([(x, 12), (x, 25)], [.6, 2.2]), 'fff4d0', .4)
