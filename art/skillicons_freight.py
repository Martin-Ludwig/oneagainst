"""Icons of the Freight set."""
from skillparts import *

PAINT = {}
B_SEA = ramp('081828 0c3044 145468 24808c 50b0ac 98dccc e4fff0')
GLASS = ramp('0c2c2c 185048 2c8068 58b48c a4e4b8 f0fff0')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')
FOAM = ramp('2c6880 5ca4b8 a0d8dc e0f8f4 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def hook(c):
    c.put(line([(0, -10), (0, 32)], 4, False), WOOD, 1.8); c.put(rect(-3, -13, 3, -6, 1), GOLD, 1.2)
    c.put(line([(0, -13), (0, -22)], [4, 2], False), STEEL, 1.6); c.put(line([(0, -13), (6, -14), (11, -19), (9, -25), (4, -25)], [4, 4, 3, 1.4]), STEEL, 1.6)


def waves(c, y, seed=0):
    m = blob((-6, y + 4), (3, y), (10, y + 4), (18, y), (26, y + 4), (34, y), (42, y + 4), (52, y), (56, 56), (-8, 56))
    c.put(m, BLUE, 4); c.flat(line([(-4, y + 4), (3, y + 1), (10, y + 5), (18, y + 1), (26, y + 5), (34, y + 1), (42, y + 5), (50, y + 1)], 1.6), 'e4fff8', .4)


@icon('freight_hook')
def f(c):
    c.bg(B_SEA, 32, 14, 36, .95, seed=121); waves(c, 37)
    with at(22, 24, 34): hook(c)


@icon('freight_hook', 1)
def f(c):
    c.bg(B_SEA, 40, 24, 38, 1.15, rays=9, seed=122); waves(c, 39)
    with at(17, 26, 84, 1.1): hook(c)
    c.fire(star(42, 20, 9, 3.4, 8), E_WHITE, 1.2, halo='e4fff0', hr=5, hk=.8)
    for y in (10, 34): c.flat(line([(2, y), (18, y)], [.6, 2]), 'e4fff0', .4)


@icon('freight_bottle')
def f(c):
    c.bg(B_SEA, 26, 16, 36, 1.05, seed=123)
    with at(25, 23, 32):
        m = rect(-9, -9, 9, 19, 5) | poly((-9, -5), (-4, -14), (4, -14), (9, -5)) | rect(-4, -20, 4, -12, 1)
        c.halo(m, 'a4ffd0', 5, .6); c.put(m, GLASS, 5, gloss=.4); c.put(rect(-4.6, -5, 4.6, 14, 1), PAPER, 2); c.put(rect(-4.6, 3, 4.6, 5.6), RED, .8); c.put(rect(-3.4, -25, 3.4, -18, 1), WOOD, 1.2)
    waves(c, 40)


@icon('freight_short')
def f(c):
    c.bg(B_SEA, 36, 12, 38, 1.1, seed=124); c.put(rect(5, 6, 43, 43, 1.6), PAPER, 3); c.put(blob((5, 30), (16, 26), (22, 33), (30, 30), (43, 36), (43, 43), (5, 43)), BLUE, 2)
    for p in ((11, 36), (12, 29), (10, 22), (13, 15), (21, 11), (30, 11)): c.flat(ell(*p, 1.3), '8c7c78', .3)
    c.fire(line([(11, 38), (35, 15)], [3, 5], False) | poly((28, 9), (42, 8), (39, 22)), E_RED, .9, halo='ff8a70', hr=3, hk=.5)


@icon('freight_express')
def f(c):
    c.bg(B_SEA, 38, 26, 40, 1.2, rays=11, seed=125)
    for y, w in ((11, 3), (20, 4), (30, 4), (39, 3)): c.fire(line([(-4, y), (24, y - 1)], [.6, w], False), E_WHITE, .9)
    with at(30, 24, -8): c.put(ell(0, 0, 15, 14), WOOD, 6); c.put(ell(3, 0, 10.6, 11.6), ramp('4a2620 71402a 9a6237 c48a4f e3b679 f8dca8'), 3); c.put(ring(0, 0, 15, 2.6, 14), IRON, 1.2); c.put(ell(4, 1, 3), IRON, 1.4)
    for x, y, r in ((5, 43, 5), (14, 45, 6), (24, 46, 5), (34, 44, 5)): c.put(ell(x, y, r, r * .8), FOAM, 3)
