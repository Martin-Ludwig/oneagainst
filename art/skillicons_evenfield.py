"""Icons of the Plot, Hedge and Hall sets and of the foes who agree: things that come in pairs, one half mint and one half lilac."""
from skillparts import *

PAINT = {}
B_BED = ramp('0c2418 184028 2c6840 549850 98cc6c e0f8a4')
B_MORN = ramp('3c1c34 743c50 b46c60 e8a878 fcdca0 fffce4')
B_BACK = ramp('181c44 303470 5458a0 8c8ccc c8c4f0 f8f4ff')
B_HALL = ramp('241438 442860 6c4490 9c74bc d4b0e4 fff0ff')
MINT = ramp('143c40 24686c 48a098 7cd0bc c0f4dc f8fff8')
LILAC = ramp('30205c 503c8c 8064c0 b094e8 dcc8fc fcf8ff')
HEDGE = ramp('0c3024 1c5434 348044 64b054 a4dc6c e8fcb0')
EARTH = ramp('28142c 4c2830 7c4838 ac7450 d8a878 f8dcb0')
TURNIP = ramp('68305c a8508c e088b4 fcc4d0 fff0e8 ffffff')
PAPER = ramp('8c7c88 c0aca0 e8d8bc fcf4dc ffffff')
SLEEVE = ramp('302c60 4c4c94 7478c4 a8acec dce0ff')
WHITE = ramp('9c98b4 ccc8dc f0ecf4 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def fork(c, tines=4):
    """A garden fork that points up, its middle at the origin."""
    c.put(line([(0, 26), (0, -2)], 4.4), WOOD, 2); c.put(rect(-6, 23, 6, 27, 2), WOOD, 2); c.put(poly((-9, -3), (9, -3), (6, 3), (-6, 3)), STEEL, 2)
    for i in range(tines): x = -9 + 18 * i / (tines - 1); c.put(line([(x, -2), (x, -18), (x * .9, -23)], [3.4, 3, 1.4]), STEEL, 1.6)


def soil(c, y=38):
    c.put(blob((-4, y + 2), (8, y - 2), (20, y + 1), (30, y - 3), (42, y), (52, y - 1), (52, 54), (-4, 54)), EARTH, 5, tex=.16, seed=3)


def crumbs(c, *at_):
    for x, y, r in at_: c.put(ell(x, y, r), EARTH, 1.4)


@icon('plot_fork')
def f(c):
    c.bg(B_MORN, 30, 14, 38, 1., seed=801); soil(c)
    with at(25, 21, 158): fork(c)
    c.put(line([(12, 39), (10, 32), (6, 29)], 2), HEDGE, 1.4); crumbs(c, (37, 34, 2.4), (41, 29, 1.6), (14, 34, 2))


@icon('plot_fork', 1)
def f(c):
    c.bg(B_MORN, 24, 30, 38, 1.1, rays=8, seed=802); soil(c, 41)
    with at(20, 25, 205): fork(c)
    crumbs(c, (30, 33, 3.4), (38, 27, 2.4), (42, 18, 1.8), (35, 18, 1.6), (12, 38, 2.6))


@icon('plot_fork', 2)
def f(c):
    c.bg(B_MORN, 24, 14, 40, 1.3, rays=12, seed=803)
    with at(17, 32, 38): fork(c)
    c.halo(ell(34, 13, 9), 'fff0b0', 7, .8); c.put(blob((23, 13), (27, 3), (38, 2), (45, 9), (42, 20), (31, 22)), EARTH, 6, tex=.16, seed=7)
    for x in (30, 35, 40): c.put(line([(x, 4), (x + 1, 1), (x + 4, -1)], 2), HEDGE, 1.2)
    crumbs(c, (24, 25, 2.4), (43, 27, 2.6), (38, 30, 1.8))


@icon('plot_tea')
def f(c):
    c.bg(B_BED, 24, 14, 36, 1.1, seed=804)
    for x, h in ((17, 0), (26, -4), (34, 0)): c.flat(line([(x, 21 + h), (x - 3, 15 + h), (x + 2, 9 + h), (x, 4 + h)], 2.4), 'e8fcb0', .6)
    with at(23, 26, 0): c.put(blob((-15, 0), (-13, 9), (-7, 16), (0, 17), (7, 16), (13, 9), (15, 0)), MINT, 7); c.put(line([(13, 2), (20, 2), (19, 8), (11, 10)], 3), MINT, 1.6); c.put(ell(0, 0, 15, 4.4), MINT, 1.6, v=.1); c.put(ell(0, .5, 12, 2.8), ramp('28401c 4c6c24 84983c c4c868'), 2)
    with at(24, 24, -28): leaf(c, 13, 7, HEDGE)
    c.flat(ell(15, 34, 2.4), 'f8fff8', .5)


@icon('plot_turnip')
def f(c):
    c.bg(B_MORN, 26, 22, 40, 1.3, rays=12, seed=805); c.halo(ell(24, 28, 15), 'fff0b0', 8, .7)
    for x, a in ((14, -34), (24, -4), (34, 28)):
        with at(24 + (x - 24) * .3, 15, a): leaf(c, 17, 9, HEDGE)
    c.put(blob((8, 25), (12, 16), (24, 14), (36, 16), (40, 25), (35, 35), (27, 41), (24, 47), (21, 41), (13, 35)), TURNIP, 9); c.flat(arc(24, 26, 12, 30, 100, 1.6, 10), 'a8508c', .4); c.flat(ell(16, 23, 3.4, 2.4), 'ffffff', .8)


@icon('plot_beans')
def f(c):
    c.bg(B_BED, 24, 20, 38, .9, seed=806); soil(c, 42)
    for i, x in enumerate((10, 24, 38)):
        c.put(line([(x, 46), (x, 4)], 2.8, False), WOOD, 1.4)
        for y, s in ((36, 1), (27, -1), (18, 1), (9, -1)):
            with at(x, y - 2 * (i % 2), 62 * s): leaf(c, 10, 6.4, HEDGE)
        c.put(line([(x - 4, 24), (x - 5, 30), (x - 3, 35)], [3, 3.6, 2]), MINT if i % 2 else LILAC, 1.4)


@icon('plot_robe')
def f(c):
    c.bg(B_MORN, 24, 18, 38, 1., seed=807)
    c.put(blob((13, 11), (24, 7), (35, 11), (43, 27), (37, 31), (34, 25), (36, 45), (12, 45), (14, 25), (11, 31), (5, 27)), MINT, 6)
    c.put(poly((18, 9), (24, 25), (30, 9), (33, 11), (26, 30), (26, 45), (22, 45), (22, 30), (15, 11)), LILAC, 2.4); c.put(line([(13, 31), (24, 32), (35, 31)], 4, False), LILAC, 1.6); c.put(line([(25, 33), (28, 41)], 2.8), LILAC, 1.4)
    c.flat(ell(33, 20, 2), 'f8fff8', .8)


def shears(c, gape, L=25):
    for s, cols in ((-1, MINT), (1, LILAC)):
        with at(0, 0, s * gape): c.put(poly((-3.4, 2), (3.4, 2), (3.6, -8), (0, -L), (-3.6, -8)), STEEL, 2.4)
        with at(0, 0, s * gape): c.put(line([(0, 1), (-s * 5, 13), (-s * 4, 21)], 4), cols, 2)
    c.put(ell(0, 0, 3), GOLD, 1.4)


@icon('hedge_shears')
def f(c):
    c.bg(B_BED, 32, 16, 38, 1., seed=808)
    with at(20, 27, 34): shears(c, 20)
    for x, y, a in ((37, 14, 20), (41, 27, 80), (30, 7, -30)):
        with at(x, y, a): leaf(c, 8, 5, HEDGE)


@icon('hedge_shears', 1)
def f(c):
    c.bg(B_BED, 30, 16, 40, 1.3, rays=10, seed=809)
    with at(19, 29, 38): shears(c, 4, 29)
    cut(c, (22, 4), (45, 26), 3.4, E_WHITE)
    for x, y, a in ((14, 11, -40), (41, 35, 120)):
        with at(x, y, a): leaf(c, 9, 6, HEDGE)


@icon('hedge_sugar')
def f(c):
    c.bg(B_BACK, 24, 12, 36, 1.1, seed=810); c.halo(ell(24, 24, 14), 'fff4d0', 8, .5)
    for x, y, a in ((18, 17, -12), (29, 15, 14), (24, 9, 30)):
        with at(x, y, a): c.put(rect(-5, -5, 5, 5, 1), WHITE, 1.8); c.flat(rect(-4, -4, 2, -2), 'ffffff', .8)
    c.put(blob((7, 22), (10, 35), (18, 42), (30, 42), (38, 35), (41, 22)), LILAC, 7); c.put(ell(24, 22, 17, 4), LILAC, 1.6, v=.1); c.put(blob((10, 22), (17, 17), (24, 19), (32, 17), (38, 22), (24, 25)), WHITE, 2.4); c.put(ell(24, 34, 4), MINT, 1.6)


@icon('hedge_sweater')
def f(c):
    c.bg(B_BACK, 24, 18, 38, 1.1, rays=8, seed=811)
    c.put(blob((10, 14), (18, 9), (30, 9), (38, 14), (38, 42), (10, 42)), MINT, 5)
    c.put(blob((24.2, 9), (30, 9), (38, 14), (38, 42), (24.2, 42)), LILAC, 5)
    c.put(line([(12, 16), (5, 25), (3, 35)], [8, 7, 6.4]), MINT, 3); c.put(line([(36, 16), (43, 25), (45, 35)], [8, 7, 6.4]), LILAC, 3)
    for x in (18, 30): c.put(ell(x, 10, 5, 2.4), WHITE, 1.2); c.flat(ell(x, 10, 3, 1.2), '302c60', .9)
    for y in (20, 27, 34): c.flat(line([(12, y), (16, y + 3), (20, y), (24, y + 3), (28, y), (32, y + 3), (36, y)], 1.5, False), 'fff8e0', .85)


@icon('hedge_trim')
def f(c):
    c.bg(B_BED, 24, 10, 38, 1.1, seed=812); c.put(blob((3, 27), (5, 18), (14, 16), (24, 15)), HEDGE, 1)
    c.put(rect(2, 22, 46, 50, 2), HEDGE, 5, tex=.22, seed=5)
    for x, y in ((8, 28), (17, 34), (28, 28), (38, 35), (12, 41), (33, 42)): c.flat(ell(x, y, 2.6, 1.6), 'a4dc6c', .7)
    cut(c, (0, 20), (48, 16), 3.6, E_WHITE)
    for x, y, a in ((10, 9, -30), (24, 6, 20), (38, 10, 60)):
        with at(x, y, a): leaf(c, 10, 6, HEDGE)


@icon('hedge_fence')
def f(c):
    c.bg(B_BACK, 24, 16, 38, 1., seed=813)
    for y in (21, 35): c.put(rect(1, y, 47, y + 4, 1), WOOD, 1.6)
    for i, x in enumerate((7, 18, 30, 41)): c.put(poly((x - 4.6, 46), (x - 4.6, 12), (x, 6), (x + 4.6, 12), (x + 4.6, 46)), MINT if i < 2 else LILAC, 2.6); c.flat(ell(x, 23, 1), '302c60', .8); c.flat(ell(x, 37, 1), '302c60', .8)


def mallet(c, L=26):
    c.put(line([(0, 0), (0, L)], 4), WOOD, 2); c.put(rect(-12, -7, 12, 6, 2.4), WOOD, 4); [c.put(rect(x - 1.6, -8, x + 1.6, 7, 1), GOLD, 1.4) for x in (-8, 8)]


@icon('hall_mallet')
def f(c):
    c.bg(B_HALL, 28, 18, 38, 1., seed=814)
    with at(29, 15, 40): mallet(c)
    c.put(ell(13, 41, 12, 4), WOOD, 2.4); c.flat(arc(29, 15, 17, 190, 250, 1.6, 12), 'fff0ff', .6)


@icon('hall_mallet', 1)
def f(c):
    c.bg(B_HALL, 18, 30, 40, 1.4, rays=12, seed=815); c.put(ell(18, 41, 16, 5), WOOD, 2.6)
    c.halo(ell(17, 34, 8), 'fff0b0', 8, .9)
    with at(19, 28, -62): mallet(c, 27)
    for a, b in (((4, 32), (0, 26)), ((8, 22), (5, 14)), ((33, 39), (41, 41)), ((31, 45), (37, 48))): c.flat(line([a, b], 2.2), 'ffffff', .9)


@icon('hall_air')
def f(c):
    c.bg(B_HALL, 24, 20, 36, .8, seed=816); c.put(rect(6, 4, 42, 44, 2), WOOD, 2.4); c.flat(rect(10, 8, 38, 40), 'c0ecfc'); c.flat(ell(30, 15, 5), 'fffce0'); c.flat(blob((10, 40), (10, 33), (20, 29), (30, 33), (38, 30), (38, 40)), '7cc06c')
    c.put(poly((10, 8), (19, 12), (19, 44), (10, 40)), PAPER, 1.6); c.put(poly((38, 8), (45, 13), (45, 45), (38, 40)), PAPER, 1.6)
    for y, w in ((18, 20), (25, 25), (32, 17)): c.flat(line([(46 - w, y), (40 - w / 2, y - 3), (30 - w / 2, y + 2), (4, y - 1)], 2.2), 'ffffff', .95)


@icon('hall_counter')
def f(c):
    c.bg(B_HALL, 24, 22, 40, 1.3, rays=12, seed=817)
    with at(24, 25, -10):
        c.put(rect(-15, -18, 15, 18, 1.4), PAPER, 2); c.flat(line([(-10, 12), (10, 12)], 1.6, False), 'c0aca0')
        c.put(line([(-9, -11), (9, 7)], 5), LILAC, 1.6); c.put(line([(9, -11), (-9, 7)], 5), LILAC, 1.6)
    cut(c, (3, 40), (45, 8), 2.4, E_WHITE)


@icon('hall_point')
def f(c):
    c.bg(B_HALL, 24, 14, 38, 1.1, seed=818); c.halo(line([(24, 20), (24, 5)], 7), 'fff0b0', 7, .7)
    c.put(rect(14, 36, 34, 50, 2), SLEEVE, 3); c.put(rect(13, 33, 35, 38, 1.6), WHITE, 1.6); c.put(line([(23, 24), (23, 6)], [7, 6]), SKIN, 3)
    c.put(blob((14, 24), (17, 20), (31, 20), (34, 25), (32, 34), (17, 34)), SKIN, 5)
    for x in (28, 32): c.put(rect(x - 2.4, 20, x + 2, 29, 2), SKIN, 2)
    c.put(line([(15, 24), (20, 29), (26, 29)], 5), SKIN, 2.4)


@icon('hall_hands')
def f(c):
    c.bg(B_HALL, 24, 12, 40, 1.2, seed=819)
    for x, y, k, cuff in ((11, 26, -10, MINT), (37, 26, 10, LILAC), (24, 23, 0, PAPER)):
        with at(x, y, k, .86): open_hand(c, SKIN, 1, cuff)


# ---------------------------------------------------------------- what the others do

@icon('even_ovation')
def f(c):
    c.bg(B_MORN, 24, 22, 42, 1.5, rays=14, seed=820)
    with at(17, 26, 22): open_hand(c, SKIN, .5, MINT)
    with at(31, 26, -22): open_hand(c, WHITE, .5, LILAC)
    for a, b in (((24, 8), (24, 1)), ((11, 9), (7, 3)), ((37, 9), (41, 3))): c.flat(line([a, b], 2.4), 'ffffff')


@icon('topiary_fan')
def f(c):
    c.bg(B_BED, 24, 32, 40, 1.2, rays=9, seed=821)
    for a in (-64, -32, 0, 32, 64):
        with at(24, 40, a): c.put(blob((-3, 0), (-6, -26), (0, -34), (6, -26), (3, 0)), HEDGE, 3, tex=.2, seed=a + 90); c.put(ell(0, -26, 3.4), MINT if a < 0 else LILAC if a > 0 else GOLD, 1.4)
    c.put(blob((18, 46), (18, 34), (24, 26), (30, 34), (30, 46)), HEDGE, 4)


@icon('topiary_pour')
def f(c):
    c.bg(B_BED, 16, 30, 38, 1.2, seed=822)
    with at(29, 18, -24): c.put(ell(0, 0, 14, 11), HEDGE, 5, tex=.2, seed=4); c.put(line([(-11, 3), (-20, -2), (-23, -8)], [7, 5, 4]), HEDGE, 2.4); c.put(arc(13, 0, 7, -80, 80, 3, 12), HEDGE, 1.4); c.put(ell(0, -12, 3), HEDGE, 1.6)
    c.put(line([(8, 20), (7, 30), (8, 42)], [3, 4, 6]), ramp('6c3414 b06820 e8a840 fce08c fffce0'), 2)
    for x in (4, 13): c.flat(line([(x, 34), (x - 2, 28), (x + 1, 23)], 1.6), 'ffffff', .6)


@icon('twins_tug')
def f(c):
    c.bg(B_BACK, 24, 24, 40, 1.2, rays=10, seed=823)
    c.put(line([(2, 20), (24, 25), (46, 20)], [12, 7, 12]), SLEEVE, 3)
    for x, cols in ((8, MINT), (40, LILAC)): c.put(ell(x, 21, 8, 9), SKIN, 4); c.put(rect(x - 4 - 6 * (x < 24), 12, x + 4 + 6 * (x > 24), 16, 2), cols, 1.6)
    crack(c, [(24, 14), (22, 21), (26, 27), (23, 36)], 2, '181c44', 'ffffff')


@icon('twins_sleeve')
def f(c):
    c.bg(B_BACK, 30, 20, 40, 1.2, seed=824); c.put(line([(-2, 40), (10, 22), (22, 32), (32, 18), (44, 14)], [11, 10, 9, 8, 7]), SLEEVE, 3)
    for x, y in ((8, 26), (18, 30), (29, 23)): c.flat(line([(x - 3, y - 2), (x + 3, y + 3)], 2, False), 'fff8e0', .8)
    c.put(ell(42, 13, 5.4), WHITE, 2.4)


@icon('speaker_bell')
def f(c):
    c.bg(B_HALL, 24, 24, 40, 1.3, rays=10, seed=825); c.put(line([(24, 14), (24, 3)], 5), WOOD, 2); c.put(blob((12, 36), (15, 20), (24, 12), (33, 20), (36, 36)), GOLD, 6); c.put(rect(8, 34, 40, 39, 2), GOLD, 2); c.put(ell(24, 42, 3.6), GOLD, 1.6)
    for s in (-1, 1): c.flat(arc(24, 26, 21, 90 - 90 * s - 22, 90 - 90 * s + 22, 2, 10), 'fff0ff', .8)


@icon('speaker_motion')
def f(c):
    c.bg(B_HALL, 24, 18, 40, 1.2, seed=826)
    for i, a in enumerate((-16, 10, -2)):
        with at(24, 24 + 1 * i, a): c.put(rect(-13, -18, 13, 18, 1.4), PAPER, 2)
    with at(24, 26, -2): [c.flat(line([(-9, y), (w, y)], 1.8, False), '6c4490', .7) for y, w in ((-11, 8), (-5, 5), (1, 8))]; c.put(ell(5, 11, 5), RED, 1.8)


@icon('nod_bob')
def f(c):
    c.bg(B_BACK, 24, 26, 40, 1.2, rays=8, seed=827); c.put(line([(24, 48), (22, 36), (26, 28)], 5), STEEL, 2); c.put(ell(24, 19, 14, 13), PAPER, 6); [c.flat(line([(x - 3, 18), (x, 16), (x + 3, 18)], 1.8, False), '302c60') for x in (18, 30)]; c.flat(arc(24, 19, 7, 25, 155, 1.8, 12), '302c60')
    for s in (-1, 1): c.flat(arc(24, 19, 20, 90 - 90 * s - 30, 90 - 90 * s + 30, 2.2, 10), 'ffffff', .8)


@icon('nod_agreement')
def f(c):
    c.bg(B_MORN, 24, 24, 42, 1.4, rays=12, seed=828)
    with at(15, 24, 64): open_hand(c, SKIN, .4, MINT)
    with at(33, 24, -64): open_hand(c, WHITE, .4, LILAC)
    c.halo(ell(24, 18, 5), 'fff0b0', 9, .8)
