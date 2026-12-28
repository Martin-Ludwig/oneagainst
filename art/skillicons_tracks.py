"""Icons of the sets along the tracks. Like all others they fill the round button: few large shapes on a calm ground."""
from skillicons_peak import *

OWN = {}
B_GLASS = ramp('0c2c30 184c4c 2c7468 58a88c a0dcb8 e8ffe8')
B_SAND = ramp('3c2c28 6c4c38 a07c50 d0ac70 f0d8a0 fff8dc')
GLASS = ramp('144844 2c7c6c 60b498 a8e4c4 f4fff4')
STEEL = ramp('242c48 4c5878 8894ac c4d0dc ffffff')
GLUE = ramp('a07c4c d0ac74 f4dca8 fff4d4 ffffff')
CORK = ramp('5c3420 94603c c88c58 e8bc84 fce4b8')
ROPE = ramp('6c4c30 a88050 dcb880 fce8b8')
BRASS = ramp('5c380c a87418 e8b434 fce474 fffcd0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def tweezer(c, gap=7., n=1.):
    """Points down to the left, the joint is at the upper right."""
    for s in (-1, 1): c.put(line([(17, -19), (6 + s * gap * .8, -5 + s * gap * .5), (-12 + s * gap * .36, 13 + s * gap * .30)], 4.6), STEEL, 1.7)
    c.put(line([(12, -14), (19, -21)], 7), BRASS, 2.4)


@icon('bottleneck_tweezers')
def f(c):
    c.bg(B_GLASS, 14, 32, 40, 1.1, seed=1001)
    with at(28, 21): tweezer(c, 5)
    c.put(line([(9, 44), (18, 21)], 2.2), CORK, 1); c.put(poly((17.4, 22), (4, 17), (7, 25), (2, 30), (14.6, 32)), BRASS, 2)


@icon('bottleneck_tweezers', 1)
def f(c):
    c.bg(B_GLASS, 14, 34, 42, 1.2, rays=9, seed=1002)
    with at(30, 18): tweezer(c, 1.4)
    [c.flat(line(p, 2.4), 'fffcd0') for p in (((9, 27), (4, 22)), ((22, 37), (27, 42)), ((8, 37), (3, 41)), ((15, 41), (15, 46)))]; c.put(ell(16.5, 32.5, 3, 3), BRASS, 1.2)


@icon('bottleneck_tweezers', 2)
def f(c):
    c.bg(B_WARM, 14, 32, 42, 1.2, seed=1003); c.put(blob((-4, 34), (12, 31), (26, 37), (38, 50), (-4, 52)), CORK, 6); c.flat(ell(13, 37, 4, 1.8), '5c3420')
    with at(32, 12): tweezer(c, 2)
    c.put(poly((11.6, 37), (17.6, 17), (21.6, 19), (15, 38)), ramp('5c3010 a86424 f0b050 ffecb0'), 1.2); [c.flat(line(p, 2.), 'fff8dc') for p in (((6, 26), (3, 20)), ((24, 34), (30, 32)))]


@icon('bottleneck_plaster')
def f(c):
    c.bg(B_WOOL, 24, 22, 42, 1.1, seed=1004)
    with at(24, 21, -28): c.put(rect(-20, -8, 20, 8, 7), ramp('9c5c3c d0905c f0c490 fce4bc fff8e4'), 3.4); c.put(rect(-7, -7, 7, 7, 1.6), GLUE, 1.6); [c.flat(ell(x, y, 1.1, 1.1), '9c5c3c') for x in (-15.6, -11.4, 11.4, 15.6) for y in (-3, 3)]; [c.flat(ell(x, y, 1, 1), 'c8a070') for x in (-3, 3) for y in (-3, 3)]
    c.put(line([(31, 18), (32, 28)], 4), GLUE, 1.6); c.put(blob((32, 26), (36.6, 34), (36, 39), (32, 41), (28, 39), (27.4, 34)), GLUE, 3)


@icon('bottleneck_anchor')
def f(c):
    c.bg(B_ICE, 24, 24, 42, 1., seed=1005); c.put(line([(24, 11), (30, 6), (24, 1), (32, -4)], 1.8), ROPE, .8); c.put(ell(24, 14, 5, 5) & ~ell(24, 14, 2.4, 2.4), STEEL, 1.6); c.put(line([(24, 18), (24, 40)], 4.2), STEEL, 1.8); c.put(line([(15.6, 22), (32.4, 22)], 3.8), STEEL, 1.6)
    c.put(line([(9.6, 30), (12.6, 37), (18, 41), (24, 42), (30, 41), (35.4, 37), (38.4, 30)], 4.2), STEEL, 1.8); [c.put(poly((x - 5, 32), (x, 24.6), (x + 5, 32)), STEEL, 1.6) for x in (10, 38)]


@icon('bottleneck_cork')
def f(c):
    c.bg(B_WARM, 30, 14, 42, 1.2, rays=10, seed=1006)
    with at(15, 36, 40): c.put(rect(-6.6, -10, 6.6, 26, 2), GLASS, 3); c.put(rect(-8.4, -13, 8.4, -8, 1.6), GLASS, 1.8)
    with at(33, 13, 52): c.put(poly((-7, -7.6), (7, -7.6), (5.4, 8), (-5.4, 8)), CORK, 2.6); [c.flat(ell(x, y, .9, .9), '94603c') for x, y in ((-2, -3), (3, 0), (-1, 4))]
    [c.flat(line(p, 2.2), 'fffcd0') for p in (((19, 16), (22, 21)), ((32, 25), (28, 23.4)), ((14, 20), (17, 23)), ((33, 32), (29, 29.6)))]


@icon('bottleneck_glass')
def f(c):
    c.bg(B_GLASS, 18, 26, 42, 1., seed=1007); inner = ell(8, 25, 25, 34); c.put(ell(8, 25, 33, 42) & ~inner, GLASS, 4.4); c.flat(line([(33, 10), (36.6, 19), (37, 30)], 2.4), 'ffffff'); c.flat(line([(33.6, 40), (35.4, 36)], 2.2), 'ffffff')
    c.put(line([(15, 10), (15, 34)], 2.6), WOOD_, 1); c.put(poly((17, 12), (28, 28), (17, 29)), SNOW, 2.4); c.put(poly((12.6, 15), (4, 28), (12.6, 29)), SNOW, 2); c.put(blob((2, 33), (15, 34), (29, 33), (25, 41), (15, 42), (6, 41)), WOOD_, 3)                                                  # and behind it the little ship is quite safe
    [c.flat(line(p, 2.2), 'e8ffe8') for p in (((46, 14), (42, 17)), ((47, 25), (43, 25)), ((46, 36), (42, 33)))]


@icon('bottleneck_stool')
def f(c):
    c.bg(B_SAND, 24, 16, 40, 1., seed=1008); c.halo(ell(24, 18, 15, 11), 'ffe8a8', 12, .7); c.flat(ell(24, 42, 17, 3.4), '6c4c38')
    [c.put(line(p, 4.2), WOOD_, 1.7) for p in (((24, 24), (24, 38)), ((15, 24), (10.6, 42)), ((33, 24), (37.4, 42)))]; c.put(line([(12.8, 34), (35.2, 34)], 2.8), WOOD_, 1.2); c.put(ell(24, 23, 15.4, 5.4), WOOD_, 2); c.put(ell(24, 20.6, 15.4, 5), ramp('6c3834 a05c40 d8a064 f4cc90 ffecc0'), 2.4)
