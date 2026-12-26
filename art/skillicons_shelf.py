"""Icons of the Shelf set and of its boss: blue shells, warm brass and a chain that holds."""
from skillparts import *

PAINT = {}
B_DEEP = ramp('081028 0e1e48 183868 28609c 4890c4 84c4e0 d4f4fc')
B_LAMP = ramp('1c1430 3c2440 6c3c48 a8643c e0a04c f8d888 fff8d8')
SHELL = ramp('0a1230 142456 1e3c88 3464bc 5c98e4 a4d4fc f0fcff')
CLAM = ramp('4c2c1c 80502c b8844c e0b87c f8e4b4 fffae8')
CHINA = ramp('54506c 948ca4 ccc4d0 f0e8e4 fffaf4 ffffff')
BROTH = ramp('1c4028 34743c 68a848 a8d468 e4f8a4')
KELP = ramp('0c3428 1c5c3c 388c4c 74bc5c c4e88c')
CLOTH = ramp('28305c 4860a0 6c9ce8 a4c8fc e0f4ff ffffff')
PILLOW = ramp('7c6480 b49cac dccccc f8ece0 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def bubbles(c, *at_):
    for x, y, r in at_: c.flat(ring(x, y, r, 1.1), 'd4f4fc', .8); c.flat(ell(x - r * .4, y - r * .4, .9), 'ffffff', .9)


def razor(c, gape):
    """Half of a long narrow shell above the hinge at the origin and half below."""
    for s in (-1, 1):
        with at(0, 0, s * gape): c.put(poly((-2, 0), (0, s * 7), (31, s * 7.4), (34, s * 4), (33, 0)), CLAM, 3, v=.06 * s * -1); [c.flat(line([(x, s * 1.4), (x + 1, s * 6.4)], .9, False), '80502c', .45) for x in (9, 16, 23)]
    c.put(ell(-1, 0, 3.4, 4.4), IRON, 1.6)


@icon('shelf_clam')
def f(c):
    c.bg(B_DEEP, 32, 18, 38, 1.1, seed=701)
    with at(9, 34, -34): razor(c, 17)
    bubbles(c, (38, 38, 3), (43, 30, 2))


@icon('shelf_clam', 1)
def f(c):
    c.bg(B_DEEP, 24, 24, 38, 1.2, rays=10, seed=702)
    with at(8, 36, -38):
        razor(c, 3); c.halo(ell(36, 0, 5), 'fff0fa', 7, .8); c.put(ell(37, 0, 5), PILLOW, 3, gloss=.5)
        for a in (-50, 0, 50): c.flat(line([(44 + 1 * abs(a) / 50, .16 * a), (50 - 2 * abs(a) / 50, .3 * a)], 2, False), 'ffffff', .9)


@icon('shelf_broth')
def f(c):
    c.bg(B_LAMP, 24, 16, 36, 1.1, seed=703)
    for x, h in ((15, 0), (24, -3), (33, 1)): c.flat(line([(x, 20 + h), (x - 3, 14 + h), (x + 2, 9 + h), (x - 1, 3 + h)], 2.4), 'fff8e0', .55)
    c.put(blob((4, 25), (7, 36), (16, 43), (24, 44), (32, 43), (41, 36), (44, 25)), CHINA, 7); c.put(ell(24, 25, 20, 5.4), CHINA, 1.6, v=.06); c.put(ell(24, 25.6, 16.6, 3.8), BROTH, 1.6)
    c.put(blob((17, 26), (21, 19), (29, 15), (35, 17), (31, 23), (24, 27)), KELP, 2); c.flat(line([(19, 25), (26, 20), (33, 17.6)], 1), 'e4f8a4', .6); c.flat(arc(24, 24, 17, 40, 140, 1.8, 14), '6c9ce8', .8)


@icon('shelf_nap')
def f(c):
    c.bg(B_DEEP, 32, 14, 36, .9, seed=704)
    with at(23, 30, -7):
        c.put(blob((-13, -1), (-14, -8), (-8, -11), (-2, -9), (0, -2)), PILLOW, 4); c.put(blob((-4, 1), (0, -7), (9, -8), (15, 1)), CLOTH, 4)
        c.put(poly((-20, -3), (20, -3), (14, 9), (-14, 9)), WOOD, 4); c.put(line([(-21, -3), (21, -3)], 3.4, False), CLAM, 1.4); c.flat(line([(-17, 3), (17, 3)], 1.2, False), '4c2c1c', .5)
    c.flat(line([(-2, 43), (8, 40), (18, 43), (28, 40), (38, 43), (50, 40)], 2.6), '84c4e0', .9)
    for x, y, s in ((31, 13, 4), (39, 5, 2.8)): c.flat(line([(x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s)], 2.2, False), 'ffffff', 1)


@icon('shelf_anchor')
def f(c):
    c.bg(B_DEEP, 24, 40, 38, 1.2, seed=705)
    for x in (8, 40): c.flat(line([(x, 2), (x, 20)], 1.6, False), 'd4f4fc', .5)
    with at(25, 24, 10):
        for y in (-23, -17): c.put(ell(0, y, 3, 4.4) & ~ell(0, y, 1.2, 2.4), GOLD, 1)
        c.put(ell(0, -11, 4.6) & ~ell(0, -11, 2), STEEL, 1.4); c.put(rect(-2.6, -8, 2.6, 17, 1), STEEL, 2); c.put(rect(-10, -5, 10, -.8, 1.6), STEEL, 1.6)
        c.put(arc(0, 3, 15, 12, 168, 5), STEEL, 2.2)
        for s in (-1, 1): c.put(poly((s * 19, 9), (s * 17, -2), (s * 8.6, 6)), STEEL, 1.8)
    bubbles(c, (6, 34, 2), (43, 28, 2.6), (39, 34, 1.6))


@icon('shelf_tight')
def f(c):
    c.bg(B_LAMP, 30, 16, 36, .9, seed=706); link = lambda x, y, a: None
    for x, y, a in ((4, 6, 40), (44, 43, 40)):
        with at(x, y, a): c.put(ell(0, 0, 9, 5.6) & ~ell(0, 0, 5, 2.2), CLOTH, 1.6)
    with at(24, 24, 40): c.halo(ell(0, 0, 15, 10), '8ce4ff', 6, .6); c.put(ell(0, 0, 15, 10) & ~ell(0, 0, 9, 4.6), CLOTH, 2.4, gloss=.5)
    with at(21, 31, 0, .82): fist(c, IRON)


@icon('shelf_plate')
def f(c):
    """Shells lie over each other like the tiles of a roof."""
    c.bg(B_DEEP, 24, 20, 38, 1.2, seed=707); body = blob((6, 9), (16, 5), (24, 9), (32, 5), (42, 9), (41, 28), (24, 45), (7, 28)); c.put(body, SHELL, 5)
    for i, y in enumerate((37, 29, 21, 13)):
        for x in np.arange(-6 + 6 * (i % 2), 54, 12): c.put(ell(x + 6, y, 6.8, 8) & body, SHELL, 2.4, v=.05 * (i % 2), gloss=.35)
    c.flat(line([(9, 11), (16, 7), (24, 11), (32, 7), (39, 11)], 1.6), 'd4f4fc', .8)


@icon('undertow_fold')
def f(c):
    """A wave that is laid together like a sheet."""
    c.bg(B_DEEP, 30, 14, 38, 1.1, seed=708)
    for i, y in enumerate((39, 31, 23)): c.put(blob((3, y), (12, y - 7), (24, y - 5), (36, y - 8), (46, y - 3), (45, y + 4), (34, y + 1), (22, y + 4), (10, y + 1), (3, y + 6)), CLOTH, 3, v=.04 * i)
    c.put(blob((3, 22), (8, 8), (22, 3), (34, 7), (36, 16), (29, 20), (26, 13), (18, 12), (13, 20)), CLOTH, 4, gloss=.3); c.flat(line([(4, 21), (9, 9), (22, 4.4), (33, 8), (35, 15)], 1.6), 'ffffff', .9)


@icon('undertow_tuck')
def f(c):
    """The blanket is pulled up to a chin, and whoever lies there will not get up soon."""
    c.bg(B_LAMP, 24, 10, 36, .8, seed=709); c.put(blob((4, 20), (6, 7), (24, 4), (42, 7), (44, 20), (24, 24)), PILLOW, 5); c.put(ell(24, 17, 9, 9), SKIN, 4)
    for x in (20, 28): c.flat(arc(x, 16, 2.4, 10, 170, 1.4), '30242e', .9)
    c.put(blob((0, 27), (12, 21), (24, 25), (36, 21), (48, 27), (50, 50), (-2, 50)), CLOTH, 5); c.flat(line([(1, 31), (12, 26), (24, 29), (36, 26), (47, 31)], 2), 'ffffff', .8); [c.flat(line([(x, 33), (x + d, 47)], 1.4), '28305c', .4) for x, d in ((11, -3), (24, 1), (37, 4))]
