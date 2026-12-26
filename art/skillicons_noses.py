"""Icons of the Carrot Trade set, and of the Nose Dealer."""
from skillparts import *

PAINT = {}
B_MARKET = ramp('1c1838 342c5c 584884 8868a8 bc8cb8 e8b8b8 ffe4cc')
CARROT = ramp('742c14 b8501c f0802c ffb050 ffe0a0')
CARD = ramp('6c5464 ac9484 e4d0a8 fff4d4 ffffff')
SPICE = ramp('241c28 443848 706070 a094a0 d8d0d8')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def root(c, L=28, w=8, bite=False):
    """A carrot that points down, its thick end at the origin."""
    for a, l in ((-28, 11), (0, 13), (26, 10)):
        with at(0, 0, a): leaf(c, l, 4.6, vein=False)
    b = blob((-w, 3), (-w * .6, 0), (w * .6, 0), (w, 3), (w * .5, L * .6), (0, L), (0, L), (-w * .5, L * .6))
    if bite: b = b & ~ell(w * .9, L * .62, 6.4) & ~ell(-w * .4, L + 1, 7)
    c.put(b, CARROT, w * .8, gloss=.2)
    for y, x0, x1 in ((7, -w * .8, -1), (12, 1, w * .5), (17, -w * .5, 0)): c.flat(line([(x0, y), (x1, y + .6)], 1.1, False) & b, 'b8501c', .3)


@icon('noses_tag')
def f(c):
    c.bg(B_MARKET, 32, 14, 36, 1., seed=211); c.fire(arc(18, 34, 25, -92, -8, 3.6), E_WHITE, 1., halo='ffd8b0', hr=4, hk=.6); c.put(line([(8, 6), (12, 11), (15, 17)], 1.6), CREAM, .8)
    with at(24, 27, 38):
        m = poly((-16, 0), (-9, -9), (15, -9), (15, 9), (-9, 9)) & ~ell(-10, 0, 2.2); c.put(m, CARD, 3); c.flat(rect(-3, -5.4, 11, -3.4) | rect(-3, 3.6, 7, 5.4), '8c7478', .3)
        with at(4, 0, -90, .34): root(c, 26, 8)


@icon('noses_carrot')
def f(c):
    c.bg(B_GREEN, 24, 18, 36, 1., rays=8, seed=212)
    with at(27, 15, 24, 1.05): root(c, 30, 8.4)


@icon('noses_drop')
def f(c):
    c.bg(B_MARKET, 24, 36, 38, 1.2, rays=9, seed=213)
    for x in (9, 24, 39): c.fire(line([(x, 0), (x, 9 + 4 * (x == 24))], [1, 3]), E_WHITE, 1.)
    with at(24, 26, -9):
        for x, a in ((-9, -16), (-2, 4), (6, 14), (11, 26)):
            with at(x, -8, a + 180, .5): root(c, 18, 7)
        box(c, 28, 17, 8, WOOD); c.flat(rect(-14, -3, 14, -2), '4a2620', .3); c.flat(rect(-14, 3.6, 14, 4.6), '4a2620', .3)
    crack(c, [(8, 44), (18, 41), (25, 45), (33, 41), (42, 45)], 1.8)


@icon('noses_pepper')
def f(c):
    c.bg(B_AMBER, 14, 32, 36, .95, seed=214); r = np.random.default_rng(4)
    c.put(puff((11, 37, 7), (19, 34, 7), (15, 42, 7), (25, 41, 6)), SPICE, 5)
    for _ in range(26): x, y = 6 + r.uniform(0, 27), 28 + r.uniform(0, 17); c.flat(ell(x, y, r.uniform(.8, 1.5)), ('fff4e0', '241c28', 'f0802c')[int(r.integers(3))], .3)
    with at(31, 17, -138, 1.):
        c.put(poly((-6, 11), (6, 11), (4, 1), (5, -6), (-5, -6), (-4, 1)), WOOD, 4, gloss=.3); c.put(rect(-6.4, 7, 6.4, 13, 1.6), WOOD, 2); c.put(ell(0, -9, 5.4, 4.4), IRON, 3); c.put(ell(0, -14, 2.2), GOLD, 1.4)


@icon('noses_haggle')
def f(c):
    c.bg(B_MARKET, 24, 20, 38, 1.1, rays=10, seed=215)
    with at(13, 27, 56, .74): open_hand(c, SKIN, .7, BLUE)
    with at(36, 25, -56, .74): open_hand(c, ramp('503838 88644c c0986c e8c898 fff0d0'), .7, ramp('1c1c3c 34305c 544c84 7c74b0'))
    c.halo(ell(24, 12, 7), 'ffe08c', 4, .8); c.put(ell(24, 12, 7), GOLD, 2.4, gloss=.4); c.put(ell(24, 12, 4.4), GOLD, 1.2, v=-.12)


@icon('dealer_kick')
def f(c):
    c.bg(B_DUSK, 30, 24, 38, 1.1, rays=9, seed=216); FUR = ramp('503838 88644c c0986c e8c898 fff0d0')
    for y, a in ((14, -6), (31, 8)):
        with at(8, y, a): c.put(line([(-8, 0), (8, 0), (17, -1)], [12, 9, 8]), FUR, 4); c.put(blob((14, -8), (23, -9), (30, -4), (30, 5), (22, 8), (14, 6)), FUR, 4); c.put(ell(25, 0, 3.6, 4.4), PINK, 1.4)
    rays(c, 40, 23, 3, 9, 7, 3, 'fff0a8', 0)


@icon('dealer_carrot')
def f(c):
    c.bg(B_GREEN, 24, 20, 36, 1., seed=217)
    with at(28, 13, 28, 1.1): root(c, 30, 8.4, True)
    for x, y, r in ((9, 31, 2.4), (15, 41, 2), (36, 39, 2.2), (6, 21, 1.6)): c.put(ell(x, y, r), CARROT, 1.2)
