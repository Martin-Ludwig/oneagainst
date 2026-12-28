"""Icons of the Queue set and of the Doorman. They fill the round button: what counts lies inside the circle of the picture, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
B_ROAD = ramp('3c2c44 6c4c58 a07868 d0a880 f4d8a4 fffce4')
B_PASS = ramp('142c48 24507c 4480ac 7cb4d0 bce0ec f8ffff')
B_TENT = ramp('0c3038 1c5454 3c847c 74b8a4 b4e4c8 f8fff0')
B_DUSK = ramp('241438 442860 6c4490 9c74bc d4b0e4 fff0ff')
CANE = ramp('34182c 5c2c30 8c4c38 c07c4c f0b880 fff0cc')
FELT = ramp('14243c 24486c 3c749c 64a4c4 a4d4e4 f0ffff')
LILAC = ramp('30205c 503c8c 8064c0 b094e8 dcc8fc fcf8ff')
MINT = ramp('143c40 24686c 48a098 7cd0bc c0f4dc f8fff8')
WHITE = ramp('9c98b4 ccc8dc f0ecf4 ffffff')
SHOE = ramp('201430 3c2850 604878 9c84ac e4d4f0 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def cane(c, L=40):
    """A walking stick that points up from its crook, its middle at the origin."""
    h = L / 2; c.put(line([(0, -h), (0, h - 6), (-1, h + 1), (-7, h + 4), (-13, h), (-12.6, h - 6)], 5.4), CANE, 2.4); c.put(rect(-2.6, -h - 2, 2.6, -h + 5), GOLD, 1.8); c.put(rect(-3.6, h - 14, 3.6, h - 10.4), GOLD, 1.6)


def glove(c, cuff=LILAC):
    """A white glove that shows the way: four fingers together, the thumb up. The wrist lies at the origin, it points to the right."""
    c.put(rect(-12, -7.4, -4, 7.4, 1.6), cuff, 2.4); c.put(blob((-5, -7), (5, -8), (9, -5), (8, 6), (0, 8), (-5, 7)), WHITE, 4)
    for y, l in ((5, 17), (1.4, 21), (-2.6, 20)): c.put(line([(5, y), (l, y - 1)], 4.6), WHITE, 2)
    c.put(line([(1, -6), (4, -12), (8, -15)], 5), WHITE, 2)


def hat(c, band=GOLD, s=1.):
    """A tall hat, the brim at the origin."""
    c.put(blob((-10, 0), (-11, -20), (0, -22), (11, -20), (10, 0), (0, 2)), FELT, 5); c.put(ell(0, -20, 11, 3), FELT, 1.4, v=.14); c.put(blob((-10.4, -7), (0, -4.6), (10.4, -7), (10.2, -1), (0, 1.6), (-10.2, -1)), band, 2.4); c.put(ell(0, 0, 18, 4.4), FELT, 2.4)


@icon('queue_stick')
def f(c):
    c.bg(B_ROAD, 30, 16, 38, 1., seed=901)
    with at(26, 23, 42): cane(c)


@icon('queue_stick', 1)
def f(c):
    c.bg(B_ROAD, 18, 18, 40, 1.1, rays=8, seed=902); cut(c, (9, 15), (38, 38), 3.6, E_WHITE, bend=6)
    with at(25, 23, 118): cane(c)


@icon('queue_stick', 2)
def f(c):
    c.bg(B_ROAD, 24, 36, 40, 1.4, rays=12, seed=903); c.halo(ell(24, 38, 9), 'fff0b0', 8, .9); c.put(star(24, 38, 13, 5.6, 8), GOLD, 2)
    with at(26, 18, 180): cane(c, 36)


@icon('queue_after')
def f(c):
    c.bg(B_TENT, 30, 20, 38, 1.1, seed=904); c.halo(ell(30, 25, 13), 'f4ffe4', 7, .5)
    with at(18, 27, -8, 1.12): glove(c)


@icon('queue_tip')
def f(c):
    c.bg(B_PASS, 24, 30, 38, 1.2, seed=905); c.halo(ell(24, 35, 10), 'fffbe0', 6, .6)
    with at(25, 30, 18, 1.02): hat(c)
    for x, a in ((13, -30), (22, -8), (31, 16)):
        with at(x, 41, a): c.put(rect(-1.4, -3.4, 1.4, 3), GOLD, 1)


@icon('queue_push')
def f(c):
    c.bg(B_DUSK, 34, 24, 40, 1.4, rays=12, seed=906)
    for x, m in ((30, MINT), (39, FELT)): c.put(blob((x - 6, 42), (x - 6, 24), (x, 20), (x + 6, 24), (x + 6, 42)), m, 4); c.put(ell(x, 15, 5.4), SKIN, 3)
    c.put(poly((3, 17), (18, 17), (18, 8), (36, 25), (18, 42), (18, 33), (3, 33)), GOLD, 3.4)


@icon('queue_rope')
def f(c):
    c.bg(B_DUSK, 24, 16, 38, 1.1, seed=907)
    for x in (10, 38): c.put(rect(x - 2.2, 14, x + 2.2, 39), GOLD, 1.8); c.put(ell(x, 40, 6, 2.6), STEEL, 1.6); c.put(ell(x, 11, 4.2), GOLD, 2.6)
    c.put(line([(10, 17), (15, 27), (24, 31), (33, 27), (38, 17)], 7), LILAC, 3)


@icon('queue_turn')
def f(c):
    c.bg(B_ROAD, 28, 30, 38, 1.1, seed=908); c.put(blob((-2, 39), (24, 37), (50, 39), (50, 50), (-2, 50)), ramp('4c3844 846454 c0987c e8cca0'), 3)
    c.put(blob((10, 8), (24, 8), (25, 24), (39, 28), (44, 34), (43, 38), (9, 38), (8, 24)), SHOE, 6); c.put(rect(8, 36.4, 44, 40, 1.4), ramp('140c20 2c1c34 54385c 7c5c7c'), 1.2); c.put(rect(11, 35.6, 20, 40, .6), ramp('140c20 2c1c34 54385c 7c5c7c'), 1.2); c.flat(line([(29, 29), (36, 31)], 2.4), 'ffffff', .9); c.flat(line([(14, 12), (13, 22)], 2), 'e4d4f0', .7)
    for y in (13, 18): c.put(line([(16, y), (25, y + 1)], 1.8, False), GOLD, .8)


@icon('doorman_aside')
def f(c):
    c.bg(B_PASS, 30, 24, 40, 1.2, seed=909)
    for x in (8, 40): c.put(rect(x - 2.4, 12, x + 2.4, 42), GOLD, 2); c.put(ell(x, 9, 4.4), GOLD, 2.4)
    c.put(line([(8, 16), (15, 23), (24, 25), (33, 23), (40, 16)], 7), LILAC, 3)
    with at(17, 36, 10, .95): glove(c, GOLD)


@icon('doorman_insist')
def f(c):
    c.bg(B_ROAD, 24, 24, 42, 1.4, rays=14, seed=910); c.halo(ell(24, 26, 14), 'fff0b0', 8, .7)
    with at(26, 32, 34, 1.24): hat(c, LILAC)
    with at(10, 38, -58, .7): glove(c)
