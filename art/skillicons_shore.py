"""Icons of the Shore set, and of the three bosses of Marrow Bay. Nothing here is blue except what belongs to Old Blue."""
from skillparts import *

PAINT = {}
B_PAPER = ramp('2c2636 4c4454 6c6070 94868c b8a8a4 dccdb8 f4ead4 fffaf0')
B_ALMOST = ramp('1c1624 302638 4c3a50 6a546c 8a7488 a994a4 c8b8bc e4ecd8')
B_BLUE = ramp('0a1030 122060 143c98 1c5ccc 3088f0 64b4fc a8dcff e4f8ff')
PAPER = ramp('5c5464 9c8e94 ccbeb4 ece0cc fffaf0 ffffff')
ALMOST = ramp('30243a 58425a 765f76 98869a c2b4bc e4ecd8')
SAND = ramp('5c4434 8c6c50 c09c74 e4c89c fce8c4 ffffff')
TEA = ramp('5c2c14 94501c c8843c e8b868 fce4b0')
WHALE = ramp('0c1c5c 143c98 2c74dc 64b4fc a8dcff f4fcff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def breaker(c, cols, k=1.):
    """A wave that is about to fall over to the left."""
    body = blob((48, 48), (2, 48), (6, 40), (20, 38), (28, 30), (28, 20), (20, 14), (11, 17), (16, 7), (30, 4), (42, 12), (48, 26)); c.put(body, cols, 8, gloss=.25)
    for r, w in ((14, 1.4), (19, 1.8), (24, 2)): c.flat(arc(24, 25, r, -80, 60, w), 'ffffff', .5 * k)
    c.put(puff((12, 17, 4), (17, 12, 4.4), (22, 9, 3.6), (8, 22, 2.6)), CREAM, 3)


def splash(c, x, y, n=7, r0=8, r1=15, cols=PAPER, a0=0):
    for i in range(n): a = np.radians(a0 + i * 360 / n); d = r0 + (r1 - r0) * (i % 2); c.put(ell(x + d * np.cos(a), y + d * np.sin(a), 2.4 - .8 * (i % 2)), cols, 1.2)


def drips(c, y, xs, cols):
    for x, l in xs: c.put(line([(x, y), (x, y + l)], [2.6, 2]), cols, 1); c.put(ell(x, y + l, 1.8, 2.2), cols, 1)


@icon('shore_slap')
def f(c):
    c.bg(B_PAPER, 18, 30, 38, 1.1, rays=9, seed=301); splash(c, 19, 30, 8, 13, 18, PAPER, 12)
    with at(24, 24, -28): open_hand(c, SKIN, .7)


@icon('shore_slap', 1)
def f(c):
    c.bg(B_PAPER, 30, 26, 40, 1.4, rays=12, seed=302); splash(c, 26, 26, 12, 15, 21, PAPER, 5)
    with at(26, 24, 34, 1.12): open_hand(c, SKIN, 1.)


@icon('shore_tea')
def f(c):
    c.bg(B_WARM, 24, 16, 36, 1., seed=303)
    for x, a in ((17, 1), (24, -1), (31, 1)): c.flat(line([(x, 17), (x + 3 * a, 12), (x - 2 * a, 7), (x + a, 3)], [2.8, 2.2, 1]), 'fff8ec', .6)
    c.put(arc(37, 30, 6.4, -80, 80, 3), PAPER, 2); c.put(blob((8, 22), (11, 36), (17, 42), (30, 42), (36, 36), (39, 22)), PAPER, 6, gloss=.25); c.put(ell(23.5, 22, 15.6, 4.6), PAPER, 2); c.put(ell(23.5, 22, 12.8, 3.2), TEA, 1.6)
    with at(23, 32): c.put(heart(3.6), GREEN, 1.2)


@icon('shore_wave')
def f(c): c.bg(B_PAPER, 14, 10, 40, 1.2, rays=8, seed=304); breaker(c, ALMOST)


@icon('shore_wall')
def f(c):
    c.bg(B_WARM, 24, 12, 38, 1.1, seed=305); wall = rect(4, 22, 44, 44, 1)
    for x in (4, 15.5, 27, 38.5): wall = wall | rect(x, 14, x + 7, 24, .8)
    c.put(wall, SAND, 5); [c.flat(line([(5, y), (43, y)], 1, False), '8c6c50', .5) for y in (29, 37)]; c.put(blob((19, 44), (19, 36), (24, 31), (29, 36), (29, 44)), ramp('3a2a28 5c4434 8c6c50'), 1); c.put(ell(37, 40, 3.4, 3), PAPER, 1.6)
    c.put(line([(24, 14), (24, 3)], 1.4), WOOD, .8); c.put(blob((24.6, 3), (35, 6), (24.6, 9)), ALMOST, 1.4)


@icon('shore_driftwood')
def f(c):
    c.bg(B_PAPER, 24, 18, 38, 1., seed=306)
    with at(24, 28, -16): c.put(line([(-20, 1), (-6, -2), (8, 1), (20, -2)], [6, 9.4, 9, 5.4]), WOOD, 5, gloss=.15); c.put(line([(4, -2), (11, -13)], [5, 2.4]), WOOD, 2.4); c.flat(line([(-15, 0), (-4, -2), (8, 1), (16, 0)], 1, False), '4a2620', .6); c.put(ell(-20, 1, 2.8, 4), BONE, 1.4)
    with at(36, 12, 30, .72): leaf(c)
    for x in (6, 17, 29, 40): c.flat(arc(x, 45, 6, 200, 340, 1.6), 'fffaf0', .7)


@icon('shore_undertow')
def f(c):
    c.bg(B_ALMOST, 24, 24, 40, 1.2, seed=307)
    for r, w in ((20, 4.6), (13, 4), (6.6, 3.2)): c.put(swirl(24, 24, r, 1.02, r * 9, w, .5), PAPER if r != 13 else ALMOST, 2.2)
    c.put(ell(24, 24, 3), ramp('120c1c 201828'), 1)


# ---- the bosses

def brush(c, cols, L=20):
    """A broad brush, bristles down."""
    c.put(line([(0, -L), (0, -4)], [3.4, 4.4]), WOOD, 2); c.put(rect(-8, -5, 8, 1, 1), STEEL, 1.6); c.put(blob((-7.6, 1), (7.6, 1), (7, 11), (3, 13), (-2, 11.4), (-7, 13)), cols, 2.4)


@icon('painter_dab')
def f(c):
    c.bg(B_PAPER, 18, 34, 38, 1.1, rays=9, seed=311); splash(c, 17, 36, 7, 8, 12, ALMOST)
    with at(24, 24, 32): brush(c, ALMOST)


@icon('painter_coat')
def f(c):
    c.bg(B_PAPER, 24, 14, 38, 1.1, seed=312); c.put(rect(6, 14, 42, 30, 2), ALMOST, 3, gloss=.5); drips(c, 29, ((10, 6), (17, 13), (25, 8), (32, 15), (38, 5)), ALMOST); c.flat(line([(10, 18), (36, 18)], 1.6), 'e4f0d8', .9)
    with at(35, 13, 90, .8): brush(c, ALMOST)


@icon('painter_bucket')
def f(c):
    c.bg(B_ALMOST, 14, 34, 38, 1.2, seed=313); c.put(blob((26, 18), (16, 22), (4, 34), (3, 46), (24, 47), (22, 36), (32, 27)), ALMOST, 5, gloss=.5); splash(c, 12, 30, 6, 10, 14, ALMOST, 200)
    with at(33, 16, -118): c.put(blob((-9, -9), (9, -9), (7, 10), (-7, 10)), STEEL, 4, gloss=.3); c.put(ell(0, -9, 9, 3), ALMOST, 1); c.put(arc(0, -9, 10, 180, 360, 1.4), IRON, 1)


@icon('bearer_salute')
def f(c):
    c.bg(B_ALMOST, 24, 12, 38, 1.1, rays=10, seed=314); c.put(line([(14, 47), (14, 3)], 3), WOOD, 1.4); c.put(ell(14, 3.6, 2.8), GOLD, 1.4); c.put(blob((15.6, 7), (26, 4), (36, 8), (46, 5), (44, 28), (34, 31), (25, 27), (15.6, 30)), ALMOST, 3)
    c.put(ell(30, 17, 6) & rect(20, 8, 40, 18), PAPER, 1.4); c.flat(line([(22, 21), (27, 19), (32, 22), (38, 20)], 1.8), 'e4ecd8', .9)


@icon('bearer_leg')
def f(c):
    c.bg(B_ALMOST, 24, 42, 38, 1.1, seed=315); leg = ramp('5c4c50 8c787c b8a4a0 e4d4c8'); c.put(puff((24, 5, 12), (12, 4, 8), (36, 4, 8)), PAPER, 6); c.put(line([(24, 14), (22, 27), (24, 41)], [3.6, 4.4, 3]), leg, 1.4); c.put(ell(22, 27, 3.6), leg, 1.6)
    for x in (10, 18, 30, 38): c.put(line([(24, 41), (x, 45)], [2.6, 1.6]), leg, 1)
    c.put(ell(24, 46, 18, 2.4), ALMOST, .8)


@icon('blue_wave')
def f(c): c.bg(B_BLUE, 14, 12, 40, 1.2, rays=8, seed=316); breaker(c, WHALE)


@icon('blue_wide')
def f(c):
    c.bg(B_BLUE, 24, 8, 42, 1.3, seed=317); c.put(blob((-2, 40), (2, 24), (14, 14), (30, 13), (46, 22), (50, 40), (50, 50), (-2, 50)), WHALE, 9, gloss=.25)
    for r, w in ((20, 1.8), (26, 2)): c.flat(arc(26, 40, r, 200, 330, w), 'e4f8ff', .6)
    c.put(ell(13, 30, 4.4, 4.8), PAPER, 1.4); c.put(ell(12, 30.4, 2.4, 3), ramp('0c1430 1c2850'), .8); c.put(puff((22, 12, 4), (28, 8, 4.4), (17, 7, 3), (24, 3, 3)), CREAM, 2.4); c.put(puff((2, 45, 5), (14, 47, 5), (27, 46, 5), (40, 47, 5.6), (48, 44, 5)), CREAM, 3)
