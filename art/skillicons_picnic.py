"""Icons of the Picnic set, and of King Ant."""
from skillparts import *

PAINT = {}
B_CLOTH = ramp('241828 442c44 6c4860 a07084 d49ca8 f4c8c8 fce8e0')
B_MEADOW = ramp('101c24 183438 28584c 48885c 80b86c bce08c f0f8c8')
BREAD = ramp('5c3420 9c6434 d09c54 f0cc84 fce8b4 fffae4')
JAM = ramp('2c0c38 5c2070 8c40a8 bc74d0 e8b4f0 fff0ff')
PAPER = ramp('8c5c14 c88c20 f0b830 fcd858 fff09c ffffff')
WICKER = ramp('3c2018 6c4028 a46c3c d09c5c f0cc8c fff0c4')
ANT = ramp('140c20 2c1c3c 4c3460 745488 a484b0 dcc8e0')
MINT = ramp('0c3c44 1c6c70 40a49c 88d8c4 d8fcec')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def crumb(c, r=8, seed=1):
    """A piece of bread with holes, around the origin."""
    q = np.random.default_rng(seed); m = blob(*[(r * k * np.cos(a), r * k * np.sin(a) * .86) for a, k in zip(np.arange(9) * .698, q.uniform(.84, 1.14, 9))])
    c.put(m, BREAD, r * .7, tex=.2)
    for _ in range(4): a, k = q.uniform(0, 6.283), q.uniform(.1, .6); c.flat(ell(r * k * np.cos(a), r * k * np.sin(a) * .8, r * .13), '9c6434', .3)


def cloth(c, y):
    """The edge of the checkered cloth, from y down."""
    c.put(rect(-2, y, 50, 50), ramp('b88c98 e0bcc0 fce8e4 fff8f4'), 1, out=None)
    for i in range(5):
        for j in range(4):
            if (i + j) % 2: c.flat(rect(-1 + 10 * i, y + 1 + 7 * j, 9 + 10 * i, y + 8 + 7 * j) & rect(-2, y + 1, 50, 50), 'd890a0', .2)


def ant(c, k=1.):
    """An ant that walks to the right, its feet at the origin."""
    with at(0, 0, 0, k):
        for x, a in ((-5, -3), (0, 0), (5, 3)): c.put(line([(x * .5, -6), (x + a, -5), (x + a * 1.3, 0)], 1.5, False), ANT, .6)
        c.put(ell(-6, -7, 5, 3.8), ANT, 3, gloss=.3); c.put(ell(0, -7, 2.6), ANT, 1.6); c.put(ell(5.6, -8.6, 3.6), ANT, 2.4, gloss=.3)
        c.put(line([(7, -11), (9, -15), (12, -15)], 1.1), ANT, .5); c.flat(ell(7, -9, 1.1), 'ffffff', .2)


@icon('picnic_throw')
def f(c):
    c.bg(B_MEADOW, 34, 14, 36, 1., seed=241); c.fire(blob((4, 44), (12, 30), (26, 20), (34, 18), (28, 28), (16, 38)), E_WHITE, 2, halo='fff0b8', hr=4, hk=.5)
    with at(33, 16): crumb(c, 9, 3)
    for x, y, r in ((12, 36, 2), (19, 25, 1.6), (8, 28, 1.3)): c.put(ell(x, y, r), BREAD, 1)


@icon('picnic_throw', 1)
def f(c):
    c.bg(B_MEADOW, 14, 14, 36, 1., seed=242); c.fire(blob((44, 44), (38, 30), (24, 19), (14, 17), (20, 28), (32, 38)), E_WHITE, 2, halo='fff0b8', hr=4, hk=.5)
    with at(15, 16): crumb(c, 10, 5)
    with at(36, 12): crumb(c, 5, 6)
    for x, y, r in ((36, 36, 2), (29, 26, 1.6)): c.put(ell(x, y, r), BREAD, 1)


@icon('picnic_throw', 2)
def f(c):
    c.bg(B_MEADOW, 24, 22, 38, 1.2, rays=10, seed=243)
    with at(24, 23): crumb(c, 16, 7)
    rays(c, 24, 23, 19, 24, 8, 3, 'fff4c0', 20)


@icon('picnic_sandwich')
def f(c):
    c.bg(B_CLOTH, 24, 16, 38, 1., seed=244); cloth(c, 34)
    with at(24, 25, -8):
        c.put(poly((-18, 11), (18, 11), (16, 3), (-13, -13), (-18, -10)), BREAD, 3); c.put(poly((-18, 6), (17, 6), (16, 1), (-17, 0)), JAM, 2); c.put(poly((-18, 1), (16, 1), (-13, -16), (-18, -12)), BREAD, 4, gloss=.2)
        c.put(droplet_mask(11, 9), JAM, 1.6)
    with at(38, 12): c.put(heart(5), RED, 2)


def droplet_mask(x, y): return ell(x, y, 2.6, 4)


@icon('picnic_basket')
def f(c):
    c.bg(B_CLOTH, 24, 24, 38, 1.2, rays=9, seed=245)
    c.put(arc(24, 24, 15, 180, 360, 3.6, 18), WICKER, 1.6); c.put(ell(17, 21, 5), BREAD, 2.4); c.put(ell(31, 20, 5), GREEN, 2.4, gloss=.3)
    m = poly((5, 23), (43, 23), (38, 43), (10, 43)); c.put(m, WICKER, 5)
    for j in range(4):
        for i in range(8): x = 6 + 5 * i + 2.5 * (j % 2); c.flat(rect(x, 27 + 4 * j, x + 2.6, 28.6 + 4 * j) & m, '6c4028', .3)
    c.put(rect(3, 21, 45, 26, 1.6), WICKER, 2); c.put(poly((17, 22), (33, 22), (25, 35)), CREAM, 1.4)
    rays(c, 24, 26, 22, 26, 6, 3, 'fff0c0', 0)


@icon('picnic_jar')
def f(c):
    c.bg(B_CLOTH, 24, 20, 38, 1., seed=246); cloth(c, 38)
    c.put(blob((4, 41), (12, 36), (30, 37), (45, 40), (40, 46), (16, 46)), JAM, 2, gloss=.4)
    with at(24, 24, 16):
        c.put(rect(-10, -8, 10, 15, 3), JAM, 5, gloss=.5); c.put(rect(-11, -14, 11, -8, 1.6), MINT, 2); c.put(rect(-6, -3, 6, 8, 1), CREAM, 1); c.put(ell(0, 2.6, 2.8), JAM, 1.4)


@icon('picnic_line')
def f(c):
    c.bg(B_MEADOW, 24, 14, 38, 1., seed=247); cloth(c, 37)
    with at(15, 39): ant(c, .92)
    with at(35, 39): ant(c, .92)
    with at(14, 21): crumb(c, 6.4, 4)
    with at(34, 20): crumb(c, 7.4, 9)


def crown(c, k=1.):
    with at(0, 0, 0, k):
        c.put(poly((-17, 12), (-19, -8), (-9, 1), (0, -14), (9, 1), (19, -8), (17, 12)), PAPER, 3); c.put(rect(-17, 8, 17, 13), PAPER, 1.4); c.flat(line([(-4, -7), (-3, 7)], .9, False) | line([(9, 1), (8, 8)], .9, False), 'c88c20', .3)


@icon('picnic_crown')
def f(c):
    c.bg(B_CLOTH, 24, 22, 38, 1.2, rays=10, seed=248)
    with at(24, 25, -8): crown(c)
    with at(38, 9): c.twinkle(0, 0, 5)


@icon('ant_crumb')
def f(c):
    c.bg(B_MEADOW, 30, 16, 36, 1., seed=249); c.fire(arc(20, 34, 23, -110, 0, 4), E_WHITE, 1., halo='fff0b8', hr=4, hk=.6)
    with at(33, 19): crumb(c, 8, 11)
    with at(14, 42): ant(c, 1.)


@icon('ant_lift')
def f(c):
    """All three, one on top of the other."""
    c.bg(B_CLOTH, 24, 14, 38, 1.2, rays=9, seed=250); c.put(line([(15, 26), (18, 38)], 2.4), ANT, 1); c.put(line([(33, 26), (29, 38)], 2.4), ANT, 1)
    m = poly((10, 11), (38, 11), (35, 27), (13, 27)); c.put(arc(24, 12, 10, 180, 360, 3, 9), WICKER, 1.4); c.put(m, WICKER, 4)
    for j in range(3):
        for i in range(6): x = 11 + 4.6 * i + 2.3 * (j % 2); c.flat(rect(x, 14 + 4 * j, x + 2.4, 15.4 + 4 * j) & m, '6c4028', .3)
    c.put(rect(8, 9, 40, 13, 1.4), WICKER, 1.6); c.put(ell(24, 40, 7, 6), ANT, 4, gloss=.3)
    for x in (21, 27): c.flat(ell(x, 38, 1.7), 'ffffff', .2); c.flat(ell(x, 38, .8), '140c20', .2)
    for x, y in ((8, 32), (41, 33)): c.flat(ell(x, y, 1.6, 2.4), 'c4ecff', .3)
