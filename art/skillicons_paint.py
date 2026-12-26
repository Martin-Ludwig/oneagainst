"""Icons of the Paint set."""
from skillicons_shore import ALMOST, B_ALMOST, B_PAPER, PAPER, brush, drips, splash
from skillparts import *

PAINT = {}
GLOW = ramp('6c4418 ac7820 e4ac30 fcd458 fff0a0')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('paint_brush')
def f(c):
    c.bg(B_PAPER, 30, 14, 40, 1.1, seed=321); s = blob((2, 34), (14, 36), (30, 28), (44, 14), (48, 24), (34, 40), (16, 47), (3, 45)); c.put(s, ALMOST, 3, gloss=.4)
    for k in (0, 4, 8): c.flat(line([(5, 37 + k * .9), (17, 38.6 + k), (33, 31 + k)], 1, False), 'e4ecd8', .5)
    with at(33, 17, 40, 1.1): brush(c, ALMOST)


@icon('paint_touch')
def f(c):
    c.bg(B_WARM, 22, 26, 38, 1.1, rays=9, seed=322)
    with at(21, 28): c.put(heart(15), PAPER, 5); c.put(heart(15) & (rect(-20, -20, 1, 20)), ALMOST, 4, gloss=.4)
    with at(34, 15, 44, .82): brush(c, ALMOST, 18)


def tin(c, s=1., cols=STEEL):
    c.put(rect(-7 * s, -7 * s, 7 * s, 8 * s, 1.4), cols, 3, gloss=.3); c.put(rect(-7 * s, -3 * s, 7 * s, 5 * s), ALMOST, 2); c.put(ell(0, -7 * s, 7 * s, 2.2 * s), cols, 1)


@icon('paint_tins')
def f(c):
    c.bg(B_ALMOST, 24, 44, 40, 1.3, rays=9, seed=323)
    for x, y, a, s in ((34, 9, 24, .8), (12, 12, -30, .86), (24, 22, 12, 1), (38, 32, -18, 1), (11, 36, 36, 1.1)):
        with at(x, y, a): tin(c, s)


@icon('paint_primer')
def f(c):
    c.bg(B_COOL, 24, 18, 38, 1.1, seed=324); c.put(blob((6, 8), (24, 3), (42, 8), (40, 28), (24, 46), (8, 28)), STEEL, 5, gloss=.2); m = blob((9, 11), (24, 6), (39, 11), (38, 23), (10, 23)); c.put(m, PAPER, 3, gloss=.4); drips(c, 22, ((13, 5), (20, 11), (28, 6), (34, 9)), PAPER)


@icon('paint_tape')
def f(c):
    c.bg(B_WARM, 24, 24, 38, 1.1, seed=325); TAPE = ramp('8c5c20 c89038 f0c868 ffe8a8 fffce0')
    for a in (38, -38):
        with at(24, 24, a): c.put(rect(-26, -5, 26, 5), TAPE, 2); c.flat(line([(-24, -2.4), (24, -2.4)], 1, False), 'fffce0', .7)
    c.put(ell(24, 24, 13), TAPE, 4, gloss=.2); c.put(ell(24, 24, 7.4), ramp('5c3c18 8c5c28 b07c40'), 2); c.put(ell(24, 24, 5), ramp('1a1220 2c1c2e'), 1)


@icon('paint_knife')
def f(c):
    c.bg(B_PAPER, 14, 36, 40, 1.2, rays=8, seed=326); splash(c, 13, 37, 7, 9, 13, ALMOST)
    with at(25, 23, 45, 1.1): c.put(line([(0, -20), (0, -8)], [5, 4]), WOOD, 2.4); c.put(line([(0, -9), (0, -2)], 2.4), STEEL, 1); c.put(blob((-6, -1), (6, -1), (7, 7), (0, 21), (-7, 7)), STEEL, 4, gloss=.35); c.put(blob((-6, 9), (6.4, 8), (1, 20), (-1, 20)), ALMOST, 2, gloss=.4)
