"""Icons of the sets of Yesterday: August Lane, Bay at Noon and Supper Square, and of its four bosses."""
from skillparts import *
from skillicons_post import KRAFT, NAVY, PAPER, STRING, WAX, letter, package, speed

PAINT = {}
B_LANE = ramp('2c3c5c 3c6484 5894ac 88c0c0 c0dcac f0ecb4 fff8d8')
B_NOON = ramp('0c3c78 1858a8 2c88d0 5cbce4 a4e4f0 e8fcf8 ffffff')
B_SUPPER = ramp('241834 3c2850 603c68 90587c c48078 f0b47c ffe4a8')
SAND = ramp('6c4430 a4703c d09c54 ecc47c fce4a8 fffce0')
SEA = ramp('0c3468 1c60a4 3494d0 6cc4e8 b8ecf8 ffffff')
CHINA = ramp('485484 8090bc b8c8e4 e4ecf8 ffffff ffffff')
CHECK = ramp('244870 3c6c98 6c9cc0 a0c8dc dcf0f4 ffffff')
MINT = ramp('144c50 2c7c78 50ac98 88d4b4 c8f4d4 f8fff4')
LEMON = ramp('8c5c10 c8941c f0c838 fce470 fff8b4 ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def rope(c, y, up):
    """A skipping rope between its two handles, above the head or below the feet."""
    c.put(line([(9, 28), (5, 24 + y / 2), (24, y), (43, 24 + y / 2), (39, 28)], 3), STRING, 1.4)
    for x, a in ((9, 1), (39, -1)): c.put(line([(x, 26), (x + 2 * a, 37)], 5, False), MINT, 2); c.put(ell(x + 2 * a, 38, 3), GOLD, 1)


def shoes(c, y, gap=0):
    for x in (-7, 7): c.put(blob((24 + x - 5, y), (24 + x - 4, y - 7), (24 + x + 2, y - 7), (24 + x + 6, y - 2), (24 + x + 5, y + 2), (24 + x - 5, y + 2)), KRAFT, 2); c.flat(line([(24 + x - 4, y + 2), (24 + x + 5, y + 2)], 1.6, False), 'fff8e4', .3); c.put(rect(24 + x - 4, y - 13, 24 + x + 1, y - 6, 1), CREAM, 1.4)


@icon('lane_rope')
def f(c): c.bg(B_LANE, 24, 24, 38, 1., seed=601); rope(c, 44, False); shoes(c, 33); speed(c, ((3, 10, 14), (38, 45, 14)))


@icon('lane_rope', 1)
def f(c): c.bg(B_LANE, 24, 20, 38, 1.1, seed=602); rope(c, 4, True); shoes(c, 40); speed(c, ((13, 20, 12), (28, 35, 12)))


@icon('lane_rope', 2)
def f(c): c.bg(B_LANE, 24, 28, 38, 1.1, seed=603); rope(c, 45, False); shoes(c, 28); speed(c, ((14, 20, 36), (28, 34, 36)), 'fff8d8')


@icon('lane_rope', 3)
def f(c):
    c.bg(B_LANE, 24, 26, 38, 1.4, rays=12, seed=604); rope(c, 3, True); c.fire(star(24, 39, 13, 5, 8, -70), E_WHITE, 3, halo='fff0a8', hr=5, hk=.8); shoes(c, 30)


@icon('lane_scrape')
def f(c):
    """A knee with a plaster on it."""
    c.bg(B_LANE, 26, 22, 38, 1.1, seed=605); c.put(blob((3, 15), (20, 7), (36, 12), (39, 25), (33, 46), (15, 46), (18, 28), (4, 32)), SKIN, 7)
    with at(27, 20, -28):
        c.put(rect(-12, -4.6, 12, 4.6, 4), KRAFT, 2, gloss=.2); c.put(rect(-4, -4.6, 4, 4.6), CREAM, 1.4, out=None)
        for x in (-9, -6.6, 6.6, 9): c.flat(ell(x, 0, .8), 'a87c4c', .4)
    with at(39, 9): c.put(heart(6), PINK, 2, gloss=.4)


@icon('lane_kart')
def f(c):
    """A crate on four wheels, and nobody has thought of a brake."""
    c.bg(B_LANE, 32, 20, 38, 1.2, seed=606); speed(c, ((1, 10, 17), (2, 8, 25), (1, 9, 33)))
    with at(26, 27, 12): c.put(poly((-14, -9), (6, -9), (18, 3), (18, 7), (-14, 7)), WOOD, 3, gloss=.2); c.flat(line([(-13, -1), (8, -1)], 1.3, False), '4a2620', .4); c.put(line([(1, -9), (-3, -17)], 2.4, False), IRON, 1); c.put(ell(-4, -17, 5, 2.2), NAVY, 1); [(c.put(ell(x, 9, 6), NAVY, 2), c.put(ell(x, 9, 2.2), GOLD, 1, out=None)) for x in (-8, 11)]


@icon('lane_catapult')
def f(c):
    """A forked branch, a band and a pea."""
    c.bg(B_LANE, 22, 20, 38, 1.1, seed=607); c.put(line([(22, 46), (22, 30), (12, 21), (10, 10)], 6), WOOD, 2.4); c.put(line([(22, 31), (32, 21), (34, 10)], 6), WOOD, 2.4)
    for x in (10, 34): c.put(line([(x, 12), (22 + (x - 22) * .2, 26)], 2.6, False), IRON, 1); c.put(rect(x - 3.6, 9, x + 3.6, 13, 1), LEMON, 1)
    c.fire(ell(39, 6, 5), E_WHITE, 2, halo='e8fcb0', hr=5, hk=.9); speed(c, ((26, 33, 5),), 'fff8d8')


@icon('lane_promise')
def f(c):
    """Two little fingers that hold on to each other."""
    c.bg(B_LANE, 24, 24, 38, 1.3, rays=10, seed=608); DARK = ramp('24141c 4c2c28 7c4834 a86c48 d09468 f0c094')
    c.put(blob((0, 24), (8, 18), (15, 20), (16, 36), (8, 43), (0, 42)), DARK, 4); c.put(blob((48, 24), (40, 18), (33, 20), (32, 36), (40, 43), (48, 42)), SKIN, 4)
    c.put(line([(14, 24), (22, 15), (30, 18), (28, 27)], 6.4), DARK, 2.4); c.put(line([(34, 26), (27, 33), (18, 30), (20, 21)], 6.4), SKIN, 2.4)
    for x, y in ((24, 6), (9, 10), (40, 9)): c.twinkle(x, y, 3)


def spade(c, k=1., load=False):
    """A toy shovel that points up."""
    c.put(line([(0, 22 * k), (0, 0)], 3.6, False), WOOD, 1.6); c.put(rect(-6, 20 * k, 6, 24 * k, 2), WOOD, 1.6); c.put(blob((-8, 0), (-8, -13), (0, -19), (8, -13), (8, 0)), SEA, 3, gloss=.4)
    if load: c.put(blob((-9, -7), (-6, -17), (0, -23), (7, -17), (9, -7)), SAND, 3)


@icon('noon_shovel')
def f(c):
    c.bg(B_NOON, 22, 20, 38, 1., seed=609); c.put(blob((-2, 48), (4, 36), (24, 33), (44, 37), (50, 48)), SAND, 3)
    with at(25, 24, 28, .9): spade(c, 1., True)
    for x, y in ((8, 24), (12, 16), (40, 28)): c.flat(ell(x, y, 1.4), 'fce4a8', .4)


@icon('noon_shovel', 1)
def f(c):
    c.bg(B_NOON, 28, 24, 38, 1.4, rays=12, seed=610); c.fire(star(28, 30, 17, 7, 9, -80), E_WHITE, 3, halo='fff0b0', hr=5, hk=.8)
    with at(19, 17, 128, 1.1): spade(c)
    for x, y, r in ((40, 13, 2.4), (44, 24, 1.8), (10, 38, 2.2), (34, 44, 2), (22, 42, 1.6)): c.put(ell(x, y, r), SAND, 1)


@icon('noon_lemonade')
def f(c):
    c.bg(B_NOON, 24, 22, 38, 1.1, seed=611); c.put(line([(27, 30), (34, 3)], 3.2, False), PINK, 1); c.put(poly((11, 12), (37, 12), (34, 45), (14, 45)), CHINA, 3); c.put(poly((13, 18), (35, 18), (33, 43), (15, 43)), LEMON, 3, gloss=.4, out=None)
    for x, y in ((18, 23), (27, 27)): c.put(rect(x, y, x + 7, y + 7, 1.4), CHINA, 1.6, out=None)
    c.put(ell(12, 12, 8), LEMON, 2); c.flat(ring(12, 12, 5.4, 1.2), 'fff8b4', .3); [c.flat(line([(12, 12), (12 + 5 * math.cos(a), 12 + 5 * math.sin(a))], 1., False), 'fff8b4', .3) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]


@icon('noon_castle')
def f(c):
    c.bg(B_NOON, 24, 16, 38, 1.2, seed=612); c.put(blob((-2, 48), (5, 40), (24, 38), (43, 40), (50, 48)), SAND, 3, v=-.1)
    for x, y, w in ((12, 22, 6), (36, 22, 6), (24, 14, 8)):
        c.put(rect(x - w, y, x + w, 44), SAND, 4)
        for i in (-1, 0, 1): c.put(rect(x + i * w * .72 - 1.8, y - 5, x + i * w * .72 + 1.8, y + 1), SAND, 1.4)
    c.put(blob((20, 44), (20, 34), (24, 30), (28, 34), (28, 44)), NAVY, 1, out=None); c.put(line([(24, 9), (24, 1)], 1.8, False), WOOD, 1); c.put(poly((25, 1), (34, 4), (25, 7)), LEMON, 1)


@icon('noon_splash')
def f(c):
    c.bg(B_NOON, 24, 24, 38, 1.2, seed=613); c.put(blob((3, 46), (6, 22), (2, 10), (13, 21), (16, 4), (23, 19), (32, 3), (33, 20), (46, 10), (42, 25), (45, 46)), SEA, 6, gloss=.4)
    c.put(blob((10, 46), (14, 30), (23, 25), (34, 30), (38, 46)), CHINA, 3, out=None)
    for x, y, r in ((8, 4, 2.4), (25, 4, 2), (41, 4, 2.6)): droplet(c, x, y, r + 1, SEA)


@icon('noon_hat')
def f(c):
    """A straw hat, wide enough for two."""
    c.bg(B_NOON, 34, 10, 38, 1.4, rays=12, seed=614); c.put(ell(24, 32, 22, 8.4, -6), SAND, 3); c.put(blob((11, 31), (13, 16), (24, 11), (35, 14), (38, 28), (25, 34)), SAND, 5)
    c.put(line([(11.6, 29), (24, 32), (37, 26)], 5), MINT, 1.6)
    for a, b in (((6, 33), (14, 37)), ((33, 37), (42, 31))): c.flat(line([a, b], 1.2, False), 'a4703c', .4)


def bread(c, x, y, cut_=False):
    c.put(blob((x - 17, y + 8), (x - 17, y - 5), (x - 6, y - 11), (x + 10, y - 9), (x + 16, y), (x + 14, y + 9)), KRAFT, 5, gloss=.2)
    for i in (-9, -1, 7): c.flat(line([(x + i - 2, y - 6), (x + i + 3, y - 2)], 2, False), 'fff0cc', .4)


def knife(c):
    """A bread knife that points up, with teeth on its right side."""
    c.put(poly((-3, 0), (-3, -26), (0, -30), (4, -25), *[(4 + (1.6 if i % 2 else 0), -23 + 2.6 * i) for i in range(9)], (4, 0)), STEEL, 2, sharp=True); c.put(rect(-3, 0, 4, 15, 2), WOOD, 2)


@icon('supper_knife')
def f(c):
    c.bg(B_SUPPER, 24, 22, 38, 1., seed=615); bread(c, 21, 34)
    with at(36, 28, 14): knife(c)


@icon('supper_knife', 1)
def f(c):
    c.bg(B_SUPPER, 26, 24, 38, 1.1, seed=616); bread(c, 16, 35); c.put(blob((36, 44), (33, 32), (37, 25), (43, 28), (45, 43)), CREAM, 2)
    with at(29, 28, 4): knife(c)
    speed(c, ((38, 45, 10), (39, 46, 16)), 'fff0cc')


@icon('supper_knife', 2)
def f(c):
    c.bg(B_SUPPER, 24, 26, 38, 1.4, rays=12, seed=617); c.fire(star(25, 29, 16, 6, 8, -70), E_WHITE, 3, halo='ffe0a0', hr=5, hk=.8)
    c.put(blob((3, 45), (2, 32), (10, 25), (18, 29), (18, 45)), KRAFT, 4); c.put(blob((30, 45), (30, 30), (38, 25), (46, 32), (45, 45)), CREAM, 3)
    with at(23, 33, -3, 1.05): knife(c)


@icon('supper_bowl')
def f(c):
    """There is always one more, and it steams."""
    c.bg(B_SUPPER, 24, 26, 38, 1.2, seed=618)
    for x in (15, 24, 33): c.flat(line([(x, 19), (x - 3, 14), (x + 3, 9), (x, 3)], 2.2), 'fff4dc', .5)
    c.put(blob((3, 26), (45, 26), (40, 40), (30, 45), (18, 45), (8, 40)), CHINA, 5, gloss=.4); c.put(ell(24, 26, 21, 5.6), CHINA, 1.6); c.put(ell(24, 26, 17.4, 3.8), WAX, 1.6, out=None)
    for x, y in ((17, 26), (27, 25), (32, 27)): c.put(ell(x, y, 2.4, 1.4), GREEN, .8, out=None)
    c.flat(line([(8, 35), (24, 39), (40, 35)], 1.8), '6c94d0', .3)


@icon('supper_ten')
def f(c):
    """A table seen from above, and ten plates on it."""
    c.bg(B_SUPPER, 24, 24, 38, 1.3, rays=10, seed=619); c.put(ell(24, 24, 21), WOOD, 5); c.put(ell(24, 24, 17), CREAM, 2, out=None)
    for i in range(10): a = i * math.pi / 5 - math.pi / 2; c.put(ell(24 + 15.4 * math.cos(a), 24 + 15.4 * math.sin(a), 4), CHINA, 1.4); c.flat(ell(24 + 15.4 * math.cos(a), 24 + 15.4 * math.sin(a), 1.9), 'a8bce0', .3)
    c.halo(ell(24, 24, 4), 'ffd870', 6, .9); c.fire(ell(24, 24, 3.6), E_FIRE, 2)


@icon('supper_swan')
def f(c):
    """Somebody has folded a napkin, and now it wants to leave."""
    c.bg(B_SUPPER, 28, 20, 38, 1.2, seed=620); speed(c, ((1, 9, 22), (2, 8, 30), (1, 10, 38)), 'fff4dc')
    c.put(poly((9, 40), (15, 14), (25, 27), (31, 40)), CHINA, 3); c.put(poly((14, 40), (26, 20), (36, 40)), CHECK, 3, v=.1); c.put(line([(34, 38), (31, 24), (37, 13), (42, 12)], 4.6), CHINA, 2); c.put(poly((41, 9), (48, 14), (41, 15)), GOLD, 1); c.flat(ell(39.6, 11.4, .9), '24182c', .4); c.put(poly((9, 40), (37, 40), (32, 46), (14, 46)), CHINA, 2, v=-.1)


@icon('supper_salt')
def f(c):
    c.bg(B_SUPPER, 20, 20, 38, 1.1, seed=621)
    with at(19, 17, 130): c.put(poly((-8, 14), (-6, -6), (6, -6), (8, 14)), CHINA, 3, gloss=.4); c.put(blob((-7, -5), (-6, -12), (0, -15), (6, -12), (7, -5)), STEEL, 2); [c.flat(ell(x, -11, .9), '2b2d42', .3) for x in (-3, 0, 3)]
    for x, y in ((33, 31), (38, 35), (30, 38), (36, 42), (42, 41), (28, 44)): c.put(rect(x - 1.6, y - 1.6, x + 1.6, y + 1.6), CHINA, 1)
    crack(c, [(24, 47), (28, 40), (25, 35), (32, 30)], 1.6)


# ---------------------------------------------------------------- the bosses

@icon('small_torch')
def f(c):
    c.bg(B_COOL, 34, 16, 38, 1., seed=622); c.flat(poly((22, 24), (44, -4), (54, 26), (29, 32)), 'fff4b0', .8); c.halo(ell(36, 16, 6), 'fff0a0', 9, .7)
    with at(17, 32, 52): c.put(rect(-5, -4, 5, 16, 2), NAVY, 3); c.put(poly((-5, -4), (-9, -13), (9, -13), (5, -4)), NAVY, 3); c.put(ell(0, -13, 9, 2.6), E_FIRE, 1.4); c.put(rect(-2, 2, 2, 7, 1), LEMON, 1)


@icon('small_awake')
def f(c):
    """An eye that nearly closes, and a moon that knows better."""
    c.bg(B_COOL, 24, 26, 38, 1.2, seed=623); c.put(ell(37, 11, 8), LEMON, 2); c.flat(ell(40.4, 9, 6.4), '27324c', .3)
    with at(22, 29): eye(c, 32, BLUE)
    c.put(blob((4, 29), (12, 18), (24, 16), (36, 20), (40, 29), (30, 25), (14, 25)), NAVY, 2); c.put(line([(8, 38), (22, 43), (36, 38)], 2.4), NAVY, 1)


@icon('prince_shovel')
def f(c):
    c.bg(B_NOON, 24, 22, 38, 1.1, seed=624)
    with at(24, 24, 150, 1.1): spade(c)
    c.put(blob((-2, 48), (8, 40), (24, 42), (40, 38), (50, 48)), SAND, 3); [c.put(ell(x, y, 2), SAND, 1) for x, y in ((6, 32), (40, 30), (43, 22))]


@icon('prince_bucket')
def f(c):
    c.bg(B_NOON, 20, 18, 38, 1.2, seed=625); c.put(blob((20, 22), (40, 22), (47, 36), (43, 48), (28, 48), (30, 34)), SEA, 4, gloss=.4)
    with at(18, 17, 118): c.put(poly((-11, -9), (11, -9), (8, 13), (-8, 13)), LEMON, 4); c.put(ell(0, -9, 11, 3), SEA, 1.4); c.put(line([(-11, -8), (0, -20), (11, -8)], 1.8), IRON, 1)
    for x, y in ((44, 26), (40, 14)): droplet(c, x, y, 3, SEA)


def checked(c, m, x0, y0, x1, y1, n=6):
    c.put(m, CHINA, 3)
    for i, x in enumerate(np.arange(x0, x1, n)):
        for j, y in enumerate(np.arange(y0, y1, n)):
            if (i + j) % 2: c.flat(m & rect(x, y, x + n, y + n), '6c9cc0', .2)


@icon('cloth_fold')
def f(c):
    c.bg(B_SUPPER, 24, 24, 38, 1., seed=626); checked(c, poly((4, 40), (12, 12), (44, 8), (40, 36)), 0, 6, 48, 44); c.put(poly((4, 40), (40, 36), (28, 24)), CHECK, 3, v=-.05); c.flat(line([(5, 39), (28, 24), (39, 35)], 1.4, False), 'ffffff', .3)


@icon('cloth_smooth')
def f(c):
    """A cloth runs over everything that lies there."""
    c.bg(B_SUPPER, 24, 20, 38, 1.3, rays=10, seed=627); checked(c, blob((-3, 46), (3, 20), (14, 10), (25, 16), (36, 9), (46, 20), (51, 46)), -2, 6, 50, 48, 7)
    for q in ([(10, 44), (13, 28), (15, 16)], [(25, 46), (25, 30), (26, 20)], [(40, 44), (37, 30), (36, 14)]): c.flat(line(q, 1.6), '3c6c98', .5)


@icon('snail_postmark')
def f(c):
    c.bg(B_COOL, 24, 24, 38, 1.1, seed=628)
    with at(21, 30, -8): letter(c, 36, 24, False)
    c.flat(ring(31, 22, 11, 2), '34508c', .4); c.flat(ring(31, 22, 7, 1.4), '34508c', .4); c.flat(line([(31, 22), (31, 17.6)], 1.8, False), '34508c', .3); c.flat(line([(31, 22), (34.6, 22)], 1.8, False), '34508c', .3)
    for y in (17, 22, 27): c.flat(line([(6, y), (11, y - 1.4), (16, y)], 1.4), '34508c', .4)


@icon('snail_sack')
def f(c):
    c.bg(B_COOL, 24, 28, 38, 1.3, rays=10, seed=629); c.put(blob((5, 40), (7, 24), (17, 17), (31, 17), (41, 24), (43, 40), (34, 46), (14, 46)), KRAFT, 7); c.put(blob((15, 17), (11, 8), (24, 11), (37, 7), (33, 17)), KRAFT, 3); c.put(line([(15, 18), (24, 20), (33, 18)], 3), STRING, 1.2)
    with at(24, 32, -6): letter(c, 18, 12, False)
