"""Icons of the skills of Old Bolster, the boss of the first ambush."""
from skillparts import *

PAINT = {}
B_BED = ramp('120e22 1e1738 32245a 4c3480 7050a8 9c7cd0 ccb0f0 f0e4ff')
LINEN = ramp('5c5478 8c84ac bcb4d4 e0dcf0 f8f6ff ffffff')
MOON = ramp('6a4a1c b08434 e8c464 fff0b0 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def pillow(c, w=13, h=9, cols=LINEN):
    c.put(poly((-w, -h), (0, -h + 2), (w, -h), (w - 2, 0), (w, h), (0, h - 2), (-w, h), (-w + 2, 0)), cols, 5, gloss=.3)
    for y in (-3, 3): c.flat(line([(-w + 5, y), (w - 5, y)], 1.3, False), 'a884f0')


def feather(c, x, y, a):
    with at(x, y, a):
        c.put(ell(0, 0, 2, 5), LINEN, 1.4); c.flat(line([(0, -4), (0, 7)], .9, False), '8c84ac')


@icon('bolster_swing', 0)
def f(c):
    c.bg(B_BED, 30, 18, 34, .7, seed=61)
    c.flat(line([(6, 40), (12, 16), (34, 7)], [1, 3, 1], True), '9c7cd0')
    with at(29, 26, -32, 1.1): pillow(c)


@icon('bolster_swing', 1)
def f(c):
    c.bg(B_BED, 22, 30, 38, .95, rays=9, seed=62)
    with at(23, 27, 38, 1.25): pillow(c)
    for x, y, a in ((9, 10, 40), (39, 12, -30), (40, 36, 70)): feather(c, x, y, a)


@icon('bolster_night')
def f(c):
    c.bg(B_BED, 24, 16, 36, .8, seed=63)
    c.halo(ell(24, 15, 10), 'ffe8a0', 8, .7)
    c.put(ell(24, 15, 10), MOON, 4)
    for x, y, r in ((9, 9, 4), (40, 8, 3), (38, 23, 3)): c.twinkle(x, y, r, 'fff3bd')
    with at(24, 33, 0, 1.35): pillow(c)


@icon('bolster_fluff')
def f(c):
    c.bg(B_BED, 24, 26, 36, .7, seed=64)
    c.halo(ell(24, 27, 15, 11), 'ccb0f0', 7, .8)
    with at(24, 28, 0, 1.3): pillow(c, 13, 11)
    for x, y, a in ((9, 11, 30), (24, 8, -10), (39, 12, -35)): feather(c, x, y, a)
