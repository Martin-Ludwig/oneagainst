"""Icons of the Fair set, and of the Straight Man."""
from skillparts import *

PAINT = {}
B_TENT = ramp('2c1c1c 543420 8c5c24 c08c34 e4bc58 f8e09c fff8dc')
B_LAWN = ramp('0c2028 143c40 24645c 409480 74c4a4 b0e8cc ecfff0')
B_EVE = ramp('14142c 24264a 3c4070 6468a0 989cc8 ccd0e8 f4f4ff')
MUSTARD = ramp('5c3810 a06c18 d8a02c f8cc58 fff0a0 fffce0')
MINT = ramp('0c3c44 1c6c70 40a49c 88d8c4 d8fcec')
CORN = ramp('a87c4c d8b880 f4e4bc fffcec ffffff')
NAVY = ramp('0c0e20 1c2040 34386c 5c649c 98a0cc dce4f8')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def pin(c, stripe=MINT):
    """A juggling pin, upright around the origin."""
    c.put(blob((-2.2, -15), (2.2, -15), (2.6, -9), (2.2, -4), (6.4, 4), (6, 11), (3, 15), (-3, 15), (-6, 11), (-6.4, 4), (-2.2, -4), (-2.6, -9)), CREAM, 4, gloss=.3)
    c.put(rect(-6, 3, 6, 7.6), stripe, 1.6, out=None); c.put(ell(0, -15, 3.4), stripe, 2)


@icon('fair_pins')
def f(c):
    c.bg(B_TENT, 32, 16, 36, 1., rays=9, seed=301); c.fire(arc(12, 44, 30, -96, -26, 4), E_WHITE, 1., halo='fff0b8', hr=4, hk=.5)
    with at(29, 21, 34, 1.15): pin(c)


@icon('fair_pins', 1)
def f(c):
    c.bg(B_TENT, 16, 16, 36, 1., rays=9, seed=302); c.fire(arc(36, 44, 30, -154, -84, 4), E_WHITE, 1., halo='fff0b8', hr=4, hk=.5)
    with at(16, 19, -38, .92): pin(c)
    with at(35, 27, 22, .92): pin(c, MUSTARD)


@icon('fair_pins', 2)
def f(c):
    c.bg(B_TENT, 24, 24, 38, 1.2, rays=10, seed=303)
    for x, y, a, s in ((11, 22, -26, MINT), (37, 22, 26, NAVY), (24, 26, 0, MUSTARD)):
        with at(x, y, a, 1.02): pin(c, s)
    rays(c, 24, 26, 20, 25, 7, 3, 'fff4c0', 12)


def kernel(c, x, y, k=1.):
    with at(x, y, 0, k): c.put(blob((-5, 1), (-6, -4), (-1, -6), (4, -5), (6, -1), (4, 4), (-1, 5)), CORN, 2.6, gloss=.2); c.flat(ell(0, 0, 1.5), 'e8b84c', .3)


@icon('fair_popcorn')
def f(c):
    c.bg(B_LAWN, 24, 16, 38, 1.1, seed=304)
    for x, y, k in ((17, 12, .9), (31, 11, .9), (24, 6, .8), (10, 18, .9), (38, 17, .9), (24, 15, 1.1), (17, 20, 1.), (31, 20, 1.)): kernel(c, x, y, k)
    m = poly((8, 21), (40, 21), (35, 45), (13, 45)); c.put(m, CREAM, 3)
    for x in (10, 21, 32): c.put(poly((x, 21), (x + 6, 21), (x + 5 - (x - 21) * .1, 45), (x + 1 - (x - 21) * .1, 45)) & m, MUSTARD, 1.4, out=None)
    with at(38, 36): c.put(heart(5), PINK, 2)


@icon('fair_cannonball')
def f(c):
    c.bg(B_EVE, 36, 12, 38, 1.2, rays=8, seed=305); c.fire(blob((18, 27), (28, 13), (40, 8), (35, 18), (25, 32)), E_FIRE, 2.4, halo='ffb85c', hr=5, hk=.7)
    with at(16, 32, -42): c.put(rect(-14, -8, 13, 8, 5), NAVY, 5, gloss=.4); c.put(rect(9, -9.6, 14, 9.6, 1.6), MUSTARD, 2); c.put(rect(-7, -8.4, -4, 8.4), MUSTARD, 1.2)
    c.put(ell(12, 40, 6.6), MINT, 3); c.put(ell(12, 40, 2.4), MUSTARD, 1.4)
    with at(38, 11): c.put(ell(0, 0, 6.6), MUSTARD, 3, gloss=.5); c.flat(rect(-6.6, -1.6, 6.6, .8) & ell(0, 0, 6), '1c2040', .3); c.flat(ell(-2.4, 2.6, 1) | ell(2.4, 2.6, 1), '1c2040', .3)


@icon('fair_drumroll')
def f(c):
    c.bg(B_TENT, 24, 18, 38, 1.1, rays=8, seed=306); m = poly((7, 25), (41, 25), (39, 43), (9, 43)); c.put(m, NAVY, 5)
    for i in range(5): c.flat(line([(8 + 7 * i, 27), (11.5 + 7 * i, 41), (15 + 7 * i, 27)], 1.1, False) & m, 'f8cc58', .3)
    c.put(ell(24, 25, 18, 6), CREAM, 2.4); c.put(rect(7, 40, 41, 45, 2), MUSTARD, 1.6)
    for p, q in (((5, 5), (20, 23)), ((43, 5), (28, 23))): c.put(line([p, q], 2.6, False), WOOD, 1.2); c.put(ell(*q, 2.8), CREAM, 1.6)
    for x in (13, 24, 35): c.flat(line([(x, 17), (x + (x - 24) * .15, 12)], 1.5, False), 'fff8dc', .3)


@icon('fair_shoes')
def f(c):
    c.bg(B_LAWN, 24, 26, 38, 1.1, seed=307)
    for x, y, col, k in ((17, 20, MINT, .84), (24, 35, MUSTARD, 1.04)):
        with at(x, y, 0, k):
            c.put(blob((-13, -12), (-4, -12), (-2, -4), (6, -6), (17, -5), (20, 2), (16, 7), (-12, 7)), col, 4, gloss=.4); c.put(rect(-14, 5, 20, 9, 2), CREAM, 1.4)
            c.put(rect(-14, -14, -3, -10, 1.6), NAVY, 1.2)
            for i in range(3): c.flat(line([(-4 + 3.4 * i, -6 + i * .6), (-1.6 + 3.4 * i, -2 + i * .6)], 1.3, False), 'fffcec', .3)


@icon('straight_line')
def f(c):
    """One line, drawn with a ruler."""
    c.bg(B_EVE, 24, 24, 38, 1., seed=308); c.fire(rect(3, 21, 45, 27, 1), E_WHITE, 1.4, halo='ccd0e8', hr=5, hk=.7)
    with at(24, 12): c.put(rect(-10, -6, 10, 5, 1), NAVY, 2); c.put(rect(-14, 3, 14, 6.4, 1.2), NAVY, 1.4); c.put(rect(-10, .6, 10, 3.2), MUSTARD, .8, out=None)
    for i in range(9): c.flat(rect(6 + 4.4 * i, 32, 7.4 + 4.4 * i, 37 + 3 * (i % 4 == 0)), 'ccd0e8', .3)


@icon('straight_bow')
def f(c):
    """He folds like a rule, and the hat stays on."""
    c.bg(B_TENT, 20, 18, 38, 1.2, rays=9, seed=309); c.fire(arc(16, 38, 27, -100, 0, 4.4), E_WHITE, 1.2, halo='fff0b8', hr=5, hk=.6)
    c.put(poly((9, 44), (18, 44), (18, 26), (30, 25), (30, 16), (9, 17)), NAVY, 4); c.put(poly((14, 26), (29, 25), (29, 22), (14, 22)), CREAM, 1.4)
    c.put(ell(33, 22, 6), CREAM, 3); c.put(poly((33, 26), (38, 27), (32, 33)), MUSTARD, 1.4)
    with at(39, 20, 82): c.put(rect(-6, -11, 6, -2, 1), NAVY, 2.4, gloss=.4); c.put(rect(-9, -3, 9, 0, 1), NAVY, 1); c.flat(rect(-6, -5.4, 6, -3.2), 'f8cc58', .3)
