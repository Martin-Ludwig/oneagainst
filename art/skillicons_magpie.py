"""Icons of the skills that only the foe of the finale has."""
from skillparts import *

PAINT = {}
B_NIGHT = ramp('120e22 1e1738 32245a 4c3480 7050a8 9c7cd0 ccb0f0 f0e4ff')
PAPER = ramp('5c4438 94785c c8ac80 ecd8a8 fcf0cc ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def hammer(c, cols=GOLD):
    c.put(line([(0, 4), (0, 24)], [3.6, 4.4], False), WOOD, 1.6); c.put(ell(0, 25, 3.2), cols, 1.4)
    c.put(rect(-11, -8, 11, 6, 2.4), cols, 4, gloss=.4)
    for x in (-11, 11): c.put(rect(x - 3.4, -10, x + 3.4, 8, 2), cols, 2.2, gloss=.3)


def label(c, s=1.):
    c.put(poly((0, -14), (8, -6), (8, 14), (-8, 14), (-8, -6)), PAPER, 1.8); c.flat(ell(0, -7, 2.1), INK)
    for y, w in ((1, 5), (5, 4), (9, 5)): c.flat(line([(-w, y), (w, y)], 1.6, False), '8c70a0')


@icon('magpie_gavel', 0)
def f(c):
    c.bg(B_AMBER, 18, 30, 30, .55, seed=41)
    with at(27, 18, 38): hammer(c)
    c.put(rect(4, 39, 30, 45, 1.6), WOOD, 2)


@icon('magpie_gavel', 1)
def f(c):
    c.bg(B_AMBER, 16, 36, 36, .9, rays=8, seed=42)
    c.put(rect(3, 39, 33, 45, 1.6), WOOD, 2)
    with at(20, 27, 78): hammer(c)
    c.glow(17, 37, 11, 'ffcf62', .8); c.twinkle(12, 36, 5, 'fff3bd')


@icon('magpie_auction')
def f(c):
    c.bg(B_NIGHT, 24, 24, 38, .9, rays=10, seed=43)
    c.halo(ell(24, 24, 14, 16), 'ffcf62', 8, .7)
    with at(17, 27, 14, 1.12): label(c)
    with at(31, 17, 34, .86): hammer(c)


@icon('magpie_shiny')
def f(c):
    c.bg(B_NIGHT, 24, 26, 34, .8, seed=44)
    c.halo(ell(24, 28, 13), 'a884f0', 7, .8)
    c.put(ell(24, 28, 14), GOLD, 4, gloss=.5); c.put(ell(24, 28, 9.4), ramp('5a2c1c 8c4c22 b8692a dc963c f0b850'), 1.4)
    with at(24, 28): crystal(c, [(0, -8), (6, -1), (0, 8), (-6, -1)], ramp('3a1c6c 6a3cb0 a070e8 d0b0ff ffffff'), [(0, -8), (0, 8)])
    c.twinkle(35, 15, 8, 'e4d8ff'); c.twinkle(13, 14, 4, 'fff3bd')


@icon('magpie_print')
def f(c):
    c.bg(B_NIGHT, 24, 22, 32, .6, seed=45)
    with at(24, 24, -7):
        c.put(rect(-13, -19, 13, 19, 1.4), PAPER, 1.6); c.flat(rect(-9, -15, 5, -11.6), '5c3474')
        for i in range(9): c.flat(line([(-9.5, -7 + i * 2.7), (9.5 - 4 * (i % 3 == 2), -7 + i * 2.7)], 1.1, False), '6c5c80')
    c.put(ell(33, 34, 6.4), ramp('3a1450 6a2c88 9a50b8 c888e0 f0c8ff'), 2.4, gloss=.4)
