"""Icons of the skills that only the chest of Unsold Acres holds, and of those of the hammer that guards it."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def gavel(c, cols=WOOD):
    c.put(line([(0, 4), (0, 25)], [3.4, 4.2], False), WOOD, 1.6); c.put(ell(0, 25, 3), GOLD, 1.4)
    c.put(rect(-12, -9, 12, 6, 2.4), cols, 4, gloss=.3)
    for x in (-7, 7): c.put(rect(x - 1.8, -10, x + 1.8, 7, 1), GOLD, 1.6, gloss=.4)


@icon('clock_steady')
def f(c):
    c.bg(B_CLOCK, 24, 22, 34, .95, seed=71)
    c.halo(ell(24, 21, 13), 'f5cf78', 8, .7)
    with at(24, 20): gear(c, 14, 10, BRASS)
    c.put(ell(24, 20, 8.6), CREAM, 2); c.flat(line([(24, 20), (24, 14.4)], 1.6, False), INK); c.flat(line([(24, 20), (28.4, 22)], 1.6, False), INK)
    for s in (-1, 1):                                             # two gloves hold it, and nothing shakes
        x = lambda v: 24 + s * v
        c.put(blob((x(3), 47), (x(5), 36), (x(13), 30), (x(16), 20), (x(20), 20), (x(21), 32), (x(16), 42), (x(12), 48)), LEATHER, 4)
        c.put(blob((x(9), 33), (x(3), 31), (x(4), 35), (x(10), 39)), LEATHER, 2, v=.08)


@icon('earth_ram')
def f(c):
    c.bg(B_EARTH, 30, 24, 34, 1., rays=9, seed=72)
    for y in (13, 24, 35): c.flat(line([(1, y), (12, y)], [.4, 2]), 'fae6bd', .5)
    c.put(ell(27, 24, 17, 19), IRON, 5); c.put(ell(27, 24, 13.4, 15.4), RED, 4); c.put(ell(27, 25, 6.4, 8), BONE, 3)
    for s in (-1, 1):
        c.put(line([(27 + s * 4, 19), (27 + s * 11, 14), (27 + s * 13, 22), (27 + s * 8, 25)], [4.6, 4.2, 3.2, 1.2]), GOLD, 2)
        c.flat(ell(27 + s * 2.8, 23, 1.2, 1.8), INK)
    c.flat(line([(25, 29.4), (29, 29.4)], 1.4, False), INK); c.twinkle(41, 10, 6, 'ffffff')


@icon('forest_drip')
def f(c):
    c.bg(B_FOREST, 24, 30, 32, .9, seed=73)
    with at(22, 9, 112, 1.05): leaf(c, 17, 9)
    c.halo(ell(25, 30, 9), '7be35a', 8, .8); droplet(c, 25, 29, 10, E_GREEN)
    for r, k in ((13, .55), (19, .3)): c.flat(ring(25, 44, r, 1.4, r * .24), 'c8ff8c', k)


@icon('wild_straw', 0)
def f(c):
    c.bg(B_WILD, 24, 24, 34, .9, seed=74)
    cut(c, (8, 38), (40, 10), 4, E_WHITE, 4)
    c.put(line([(6, 43), (24, 25), (43, 7)], [3.6, 3.2, 1.4]), GOLD, 1.2)
    for t in (.3, .55, .8): x, y = 6 + 37 * t, 43 - 36 * t; c.put(line([(x, y), (x + 6, y + 1)], [2, .6]), GOLD, .8)


@icon('wild_straw', 1)
def f(c):
    c.bg(B_WILD, 24, 26, 36, 1.05, rays=8, seed=75)
    c.put(blob((3, 47), (6, 36), (13, 34), (18, 25), (24, 33), (31, 23), (37, 34), (44, 38), (46, 47)), BROWN, 5)
    for a, b in (((22, 22), (6, 8)), ((27, 20), (43, 5))): c.put(line([a, b], [3.4, 2.6], False), GOLD, 1.2)
    c.halo(ell(25, 20, 4), 'ffd271', 7, .9); c.twinkle(25, 19, 9, 'ffffff')


@icon('fire_bonfire')
def f(c):
    c.bg(B_FIRE, 24, 28, 36, 1.05, seed=76)
    c.halo(ell(24, 24, 12, 16), 'ff8a26', 9, .8)
    with at(24, 38): c.fire(flames(32, 34, 5, 3), E_FIRE, 2)
    for a, y in ((14, 40), (-14, 40), (0, 44)):
        with at(24, y, a): c.put(rect(-18, -3, 18, 3, 2.6), WOOD, 2.4); c.put(ell(18, 0, 2.6, 3), CREAM, 1)


@icon('ritual_house')
def f(c):
    c.bg(B_RITUAL, 24, 20, 34, 1., seed=77)
    for x, y, r in ((13, 13, -14), (35, 13, 14), (24, 9, 0)):
        with at(x, y, r): wisp(c, 7.4)
        for s in (-1, 1): c.flat(ell(x + s * 2.4, y, 1.1, 1.8), '10262c', .9)
    c.put(poly((14, 34), (24, 25), (34, 34)), RED, 2.4); c.put(rect(16.4, 33, 31.6, 46, 1), CREAM, 2.4)
    c.put(rect(21.4, 37, 26.6, 46, 1), WOOD, 1.4)
    for x in (6, 42): c.fire(ell(x, 38, 5.6, 6.4), GHOST[2:], 1.8); c.flat(ell(x - 1.6, 38, 1, 1.6), '10262c', .9); c.flat(ell(x + 1.6, 38, 1, 1.6), '10262c', .9)


@icon('gavel_tap')
def f(c):
    c.bg(B_WARM, 18, 32, 32, .8, seed=78)
    c.put(rect(3, 39, 33, 45, 1.6), WOOD, 2)
    with at(24, 22, 52): gavel(c)


@icon('gavel_sale')
def f(c):
    c.bg(B_AMBER, 24, 24, 38, .9, rays=10, seed=79)
    c.halo(ell(24, 24, 14, 16), 'ffcf62', 8, .7)
    with at(27, 20, 24, 1.1): gavel(c)
    c.put(blob((2, 26), (22, 25), (23, 40), (12, 41), (6, 47), (7, 40), (2, 39)), CREAM, 2)
    for x in (7, 12.4, 17.8): c.flat(ell(x, 33, 1.7), INK)


@icon('gavel_bang')
def f(c):
    c.bg(B_FIRE, 20, 36, 38, 1.05, rays=12, seed=80)
    c.put(rect(1, 40, 39, 47, 1.6), WOOD, 2)
    with at(23, 25, 84, 1.2): gavel(c)
    c.glow(18, 39, 13, 'ffcf62', .9); c.twinkle(12, 37, 8, 'ffffff'); c.twinkle(30, 40, 5, 'fff3bd')
