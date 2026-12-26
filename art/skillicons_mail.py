"""Icons of the Mail set, whose post is asleep."""
from skillparts import *

PAINT = {}
B_SLEEP = ramp('10122c 1c2048 303870 505c9c 7c8cc4 b4c4e8 e8f0ff')
WOOL = ramp('5c5878 9890b0 ccc8dc f0ecf4 ffffff')
FACE = ramp('241c34 3c304c 5c4c6c 84708c')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def sheep(c, awake=True):
    """One around the origin that looks to the right."""
    for x in (-7, -2, 4, 8): c.put(rect(x - 1.3, 5, x + 1.3, 13), FACE, .8)
    c.put(puff((-7, 0, 6), (0, -4, 7), (7, -1, 6), (-3, 4, 7), (5, 4, 6)), WOOL, 5)
    with at(12, -4, 12): c.put(ell(0, 0, 4.4, 5.4), FACE, 2); c.put(ell(-4.6, -2, 3, 1.6, 20), FACE, 1)
    c.flat(ell(13, -5, 1.1) if awake else rect(11.4, -5.4, 14.8, -4.4), 'ffffff', .3)
    c.put(ell(9.6, -9, 3.4, 2.6), WOOL, 2)


@icon('mail_sheep')
def f(c):
    c.bg(B_SLEEP, 36, 10, 36, .95, seed=111); c.put(ell(37, 10, 5.6) & ~ell(40, 8, 5), GOLD, 2)
    with at(22, 24, -10, 1.25): sheep(c)
    c.put(rect(-2, 41, 50, 44) | rect(8, 36, 11, 50) | rect(37, 36, 40, 50), WOOD, 1.4)


@icon('mail_sheep', 1)
def f(c):
    c.bg(B_SLEEP, 14, 12, 36, 1., seed=112)
    with at(31, 14, -14, .95): sheep(c)
    with at(17, 32, 6, 1.1): sheep(c)


@icon('mail_sheep', 2)
def f(c):
    c.bg(B_SLEEP, 28, 26, 38, 1.2, rays=11, seed=113)
    with at(12, 13, 0, .8): sheep(c)
    with at(37, 14, -8, .8): sheep(c)
    c.halo(ell(24, 31, 15, 12), 'ffffff', 6, .7)
    with at(22, 32, 8, 1.4): sheep(c)


@icon('mail_milk')
def f(c):
    c.bg(B_SLEEP, 24, 16, 36, 1., seed=114)
    for x, a in ((17, 1), (25, -1), (32, 1)): c.flat(line([(x, 15), (x + 3 * a, 10), (x - 2 * a, 5), (x + a, 0)], [2.6, 2.2, 1]), 'f0f4ff', .5)
    c.put(ring(38, 30, 7, 3.4), BLUE, 2); c.put(rect(9, 18, 37, 45, 5), BLUE, 6, gloss=.3); c.put(ell(23, 19, 14, 4), WOOL, 2)
    with at(22, 32): c.put(ell(0, 0, 6) & ~ell(3.4, -2, 5.4), GOLD, 2)


@icon('mail_label')
def f(c):
    c.bg(B_SLEEP, 24, 22, 38, 1.05, rays=9, seed=115)
    c.put(line([(9, 9), (4, 4), (2, -2)], 1.4), RED, .8)
    with at(26, 26, 14):
        m = poly((-20, 0), (-12, -12), (19, -12), (19, 12), (-12, 12)) & ~ell(-13, 0, 2.6)
        c.halo(m, 'c4d0ff', 5, .7); c.put(m, PAPER, 3); c.flat(rect(-7, -7, 14, -5) | rect(-7, -1.6, 14, .4) | rect(-7, 4, 5, 6), '4c4458', .3); c.put(rect(9, 3, 16, 9), RED, 1)


@icon('mail_return')
def f(c):
    c.bg(B_SLEEP, 24, 24, 38, 1.1, seed=116)
    with at(20, 28, -8):
        c.put(rect(-15, -10, 15, 11, 1), PAPER, 2); c.flat(line([(-14, -9), (0, 3), (14, -9)], 1.4, False), '8c8090', .3); c.put(ell(9, 5, 3.4), RED, 1.4)
    a = arc(25, 24, 19, -150, 40, 5) | poly((-3, 14), (15, 12), (7, 27))
    c.fire(a, E_RED, 1., halo='ff6a60', hr=4, hk=.6)
