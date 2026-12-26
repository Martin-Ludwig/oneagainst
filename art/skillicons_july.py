"""Icons of the Last Swim set, and what Nana Flake does with wool."""
from skillparts import *

PAINT = {}
B_SEA = ramp('0c2848 14486c 207898 40a8c0 80d4dc c4f4ec fcfff0')
AQUA = ramp('0c4454 1c7c8c 3cb8b8 8ce8dc e0fff8')
SUN = ramp('8c5014 d8982c fcd050 fff098 ffffe0')
CANDY = ramp('702c5c b44c80 f088a8 ffc0cc fff0f0')
SEAL = ramp('202c48 3c5070 6c86a4 a0b8cc dcecf4')
WOOL = ramp('28386c 4860a0 7c98d0 b4ccec e8f4ff')
SHAWL = ramp('3c1c50 6c3c84 a06cb4 d0a0dc f4d8f4')
SNOW = ramp('5468a0 8ca4d0 c4d8f0 f0f8ff ffffff')
B_WOOL = ramp('1c1838 302858 4c4080 7460a8 a88cc8 dcc0e4 fff0f4')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def ball(c, r=12):
    """A beach ball around the origin."""
    m = ell(0, 0, r)
    c.put(m, CREAM, r * .8)
    for k, cols in ((-.62, SUN), (.05, AQUA), (.72, CANDY)): c.put(m & ell(k * r, 0, r * .30, r * 1.02), cols, r * .5, lines=False, out=None)
    c.put(ell(0, -r * .8, r * .26, r * .18), CREAM, 1)


def ripple(c, x, y, w, k=1.):
    for i in range(3): c.flat(ell(x, y, w * (1 - .26 * i), w * .26 * (1 - .26 * i)) & ~ell(x, y, w * (1 - .26 * i) - 1.8, w * .26 * (1 - .26 * i) - 1.3), 'e8fffc', .4)


@icon('july_volley')
def f(c):
    c.bg(B_SEA, 30, 14, 36, 1., seed=221); c.fire(line([(6, 40), (12, 26), (22, 18)], [0, 3, 5]), E_WHITE, 1.)
    with at(30, 17, 20): ball(c, 13)
    with at(13, 39, 30, .6): open_hand(c, SKIN)


@icon('july_volley', 1)
def f(c):
    c.bg(B_SEA, 18, 32, 38, 1.2, rays=10, seed=222); c.fire(line([(44, 2), (34, 13), (24, 25)], [0, 6, 9]), E_FIRE, 1.3, halo='ffd050', hr=5, hk=.7)
    with at(18, 32, -30): ball(c, 14)
    rays(c, 18, 32, 17, 23, 9, 3, 'fff0a8', 8)


@icon('july_icecream')
def f(c):
    c.bg(B_SEA, 24, 16, 36, 1., rays=8, seed=223); cone = poly((12, 25), (36, 25), (24, 47)); c.put(cone, WOOD, 4)
    for x in range(-20, 44, 6): c.flat(line([(x, 24), (x + 24, 48)], 1., False) & cone, '71402a', .3); c.flat(line([(x + 28, 24), (x + 4, 48)], 1., False) & cone, '71402a', .3)
    c.put(ell(16, 20, 8.4), AQUA, 5, gloss=.3); c.put(ell(32, 20, 8.4), SUN, 5, gloss=.3); c.put(ell(24, 11, 9), CANDY, 5, gloss=.3); c.put(ell(24, 2.6, 2.4), GOLD, 1.4)


@icon('july_flop')
def f(c):
    c.bg(B_SEA, 24, 12, 38, 1.1, rays=9, seed=224)
    for x, h, a in ((7, 20, -16), (15, 27, -8), (33, 27, 8), (41, 20, 16)):
        with at(x, 42, a): c.put(tongue(9, h), AQUA, 3)
    with at(24, 19):
        c.put(line([(-13, 5), (-19, 11)], [6, 3.4]) | line([(13, 5), (19, 11)], [6, 3.4]), SEAL, 3); c.put(ell(0, 5, 15, 11), SEAL, 7); c.put(ell(0, 10, 11, 6), ramp('8898b4 c4d0dc f0f4f8 ffffff'), 3)
        c.put(ell(0, -5, 8, 7), SEAL, 4); c.flat(ell(-3.4, -5, 1.4) | ell(3.4, -5, 1.4), '141830', .3); c.put(ell(0, -1.6, 4.4, 2.6), CREAM, 1.4); c.flat(ell(0, -3, 1.6, 1.1), '141830', .3)
    c.put(ell(24, 44, 25, 7), AQUA, 4); ripple(c, 24, 43, 19)


@icon('july_snap')
def f(c):
    c.bg(B_SEA, 36, 12, 36, 1.1, seed=225); p = [(3, 44), (9, 30), (22, 31), (28, 19), (38, 11)]; m = line(p, [13, 12, 10, 7, 2]); c.halo(m, 'e8fffc', 4, .6); c.put(m, CREAM, 4)
    for x in range(-40, 60, 11): c.put(poly((x, 48), (x + 5, 48), (x + 27, 0), (x + 22, 0)) & m, AQUA if x // 11 % 2 else SUN, 2, out=None, lines=False)
    rays(c, 39, 10, 3, 9, 8, 2.6, 'fff0a8', 0); c.twinkle(39, 10, 5)


def yarn(c, r=11, cols=SHAWL):
    m = ell(0, 0, r); c.put(m, cols, r * .8)
    for a in (-34, 28, 80):
        with at(0, 0, a):
            for y in (-.5, 0, .5): c.flat(ell(0, y * r, r * 1.1, r * .20) & ~ell(0, y * r - 1.4, r * 1.1, r * .20) & m, 'd0a0dc' if y < 0 else '6c3c84', .4)


def needle(c, L=34):
    c.put(line([(0, 0), (0, L)], [1.2, 3]), WOOD, 1.2); c.put(ell(0, L, 3), GOLD, 1.6)


@icon('nana_needle')
def f(c):
    c.bg(B_WOOL, 14, 14, 36, 1., seed=226); c.fire(line([(46, 44), (26, 26), (9, 9)], [0, 6, 2]), E_WHITE, 1., halo='e8d0ff', hr=4, hk=.6)
    with at(11, 11, -45): needle(c, 34)
    c.twinkle(10, 10, 5)


@icon('nana_knit')
def f(c):
    c.bg(B_WOOL, 24, 16, 38, 1.1, rays=8, seed=227)
    with at(8, 7, -40): needle(c, 36)
    with at(40, 7, 40): needle(c, 36)
    m = rect(10, 17, 38, 43, 2); c.put(m, SHAWL, 3)
    for y in range(20, 43, 5):
        for x in range(12, 38, 5): c.flat(line([(x, y), (x + 2.2, y + 3), (x + 4.4, y)], 1.5, False) & m, 'f4d8f4' if (y - 20) // 5 % 2 else 'd0a0dc', .4)
    with at(38, 40, 0, .72): yarn(c)


@icon('nana_sleeves')
def f(c):
    c.bg(B_WOOL, 26, 18, 38, 1.15, rays=10, seed=228)
    with at(27, 20, -28):
        c.put(line([(-22, 14), (-10, 9), (2, 2)], [15, 14, 12]), SNOW, 6); c.put(line([(-25, 16), (-16, 12)], [19, 18]), SHAWL, 5); c.put(line([(-14, 4), (-9, 17)], 5), SHAWL, 2)
        c.put(ell(8, -1, 10, 9), SNOW, 6)
        for y in (-6, -1, 4): c.put(ell(15, y, 4, 2.8), SNOW, 1.8)
    rays(c, 41, 8, 2, 8, 6, 3, 'fff0a8', 15)


@icon('nana_mitten')
def f(c):
    c.bg(B_WOOL, 24, 22, 36, 1., seed=229); c.flat(line([(2, 6), (12, 3), (18, 14)], 1.6), 'e8f4ff', .4)
    with at(25, 24, 24, 1.1):
        c.put(rect(-8, 8, 8, 17, 2), CREAM, 2.4); c.put(line([(8, 3), (14, -4)], [8, 7]), RED, 3); c.put(blob((-9, 9), (-10, -5), (-5, -15), (4, -15), (9, -5), (8, 9)), RED, 5, gloss=.2)
        with at(-1, -3, 0, .5): c.put(heart(6), CREAM, 1.4)
    for x, y, r in ((7, 34, 2), (40, 14, 1.8), (42, 36, 2.2)): c.put(ell(x, y, r), SNOW, 1.2)
