"""Icons of the sets Slope, Cable and Huts. They fill the round button: what counts lies inside the circle of the picture, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
B_ICE = ramp('142450 24487c 3c78b0 6cacd4 a8dcf0 e8fcff')
B_NIGHT = ramp('10143c 1c2860 344888 5c74b4 94acd8 dce8fc')
B_WARM = ramp('2c1830 5c3044 94504c cc8458 f0bc78 fff0c0')
B_WOOL = ramp('142c40 1c4c5c 2c7478 58a49c a0d4c0 e8fce8')
B_DUSK = ramp('2c2454 503c80 8464a8 bc94c0 ecc0c4 fff0dc')
SNOW = ramp('6078b0 94aed8 ccdcf0 f0f6fc ffffff')
ICE = ramp('1c4c84 3c84b8 74bce0 b8e8f8 ffffff')
CAST = ramp('1c2034 3c425c 666e88 98a0b4 ccd2dc ffffff')
PINE = ramp('4c2c1c 8c5830 c48c4c e8b870 fcdc9c fff4cc')
WOOD_ = ramp('3c1c28 6c3834 a05c40 cc8c54 f0c884')
GOLD_ = ramp('5c380c a87418 e8b434 fce474 fffcd0')
MITT = ramp('5c380c 98641c d09830 f0c860 fff0b0')
TEAL_ = ramp('0c3440 185c64 2c8c8c 60bcb0 b4ecd8')
FLEECE = ramp('8c7480 bca49c e4d4bc fcf4dc ffffff')
CLOTH = ramp('56102c 8c1a34 c62c38 ec5240 ff9660')
CARD = ramp('ac9478 dcc8a4 f8ecd0 fffcf0')
NIGHT_ = ramp('0c1440 142458 1c3068 284078 3c5890')
SKIN_A, SKIN_B = ramp('42201f 663427 8a4e32 bc7a4c'), ramp('b06850 e09c70 fccca0 ffecc8')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def dots(c, pts, col='ffffff'): [c.flat(ell(x, y, r, r), col) for x, y, r in pts]


def pick(c):
    """The head is at 0, 0, its beak points down to the left, and the shaft runs down to the right."""
    c.put(line([(0, 0), (22, 23)], 4.6), PINE, 1.8); c.put(poly((2, -3), (10, -12), (15, -7), (5, 3)), CAST, 2); c.put(blob((4, -4), (-6, -3), (-15, 5), (-19, 17), (-12, 11), (-5, 6), (3, 4)), CAST, 3)


@icon('slope_axe')
def f(c):
    c.bg(B_ICE, 20, 20, 42, 1., seed=961); c.put(poly((-2, 32), (8, 28), (17, 33), (26, 30), (50, 42), (50, 50), (-2, 50)), ICE, 4)
    with at(24, 12): pick(c)
    [c.flat(line(p, 1.8), 'ffffff') for p in (((2, 24), (-1, 19)), ((8, 24), (9, 17)), ((13, 28), (18, 23)))]


@icon('slope_axe', 1)
def f(c):
    c.bg(B_ICE, 16, 30, 42, 1.2, rays=9, seed=962); c.put(poly((-2, 24), (10, 21), (20, 25), (30, 26), (50, 38), (50, 50), (-2, 50)), ICE, 4)
    with at(26, 14): pick(c)
    c.flat(line([(8, 31), (12, 38), (9, 45)], 2), '1c4c84'); c.flat(line([(12, 36), (20, 41)], 1.8), '1c4c84'); [c.put(poly((x - r, y), (x, y - r * 1.6), (x + r, y + r * .5)), ICE, 1.2) for x, y, r in ((8, 13, 4), (15, 7, 3), (4, 21, 3), (20, 20, 2.6))]


@icon('slope_barrel')
def f(c):
    c.bg(B_WARM, 24, 24, 40, 1.1, seed=963); c.halo(ell(24, 14, 12, 9), 'ffd890', 9, .7)
    c.put(blob((8, 25), (12, 19), (24, 17.6), (36, 19), (40, 25), (40, 35), (36, 41), (24, 42.4), (12, 41), (8, 35)), WOOD_, 5); [c.put(rect(x, 17.6, x + 4, 42.6, 1), GOLD_, 1.6) for x in (12, 32)]; [c.flat(line([(16.6, y), (31.4, y)], 1), '6c3834') for y in (25, 34)]
    c.put(ell(24, 30, 3.4, 3.4), GOLD_, 1.6); [c.flat(line([(x, 14), (x - 2.4, 10), (x + 1.6, 6), (x, 2)], 2.2), 'fff4dc') for x in (17, 24, 31)]


@icon('slope_shake')
def f(c):
    c.bg(B_WOOL, 24, 22, 42, 1., rays=8, seed=964)
    with at(24, 21, 16):
        c.put(poly((-13, 13), (13, 13), (16, 23), (-16, 23)), WOOD_, 3); c.put(ell(0, 0, 16.6, 16.6), NIGHT_, 5); c.flat(ell(0, 0, 14.6, 14.6) & ~rect(-20, -20, 20, 6), 'ccdcf0'); c.flat(rect(-7, -1, 3, 8), '8c5040'); c.flat(poly((-9, 0), (-2, -7), (5, 0)), 'f0f6fc'); c.flat(rect(-4, 2, -.4, 6), 'ffd878'); c.put(rect(-14, 12, 14, 15.4, 1), GOLD_, 1.2)
        dots(c, ((-10, -3, 1.3), (-6, -10, 1.6), (1, -12, 1.1), (7, -8, 1.7), (11, -1, 1.2), (8, 4, 1.), (3, -5, 1.)))
    [c.flat(line(p, 2.2), 'e8fce8') for p in (((4, 12), (2, 19), (4, 26)), ((44, 14), (46, 21), (44, 28)))]


@icon('slope_breath')
def f(c):
    c.bg(B_ICE, 24, 24, 42, 1.1, seed=965); c.put(blob((10, 13), (24, 6), (38, 13), (43, 26), (39, 38), (24, 43), (9, 38), (5, 26)), ICE, 6); [c.put(ell(x, 29, 9, 8.4), ICE, 4) for x in (12.6, 35.4)]
    [c.flat(line([(x - 4, 19), (x, 17), (x + 4, 19)], 2.2), '142450') for x in (15.6, 32.4)]; c.put(ell(24, 32, 3, 2.6), B_ICE, 1); [c.flat(ell(x, 25, 2.2, 1.4), 'ffffff') for x in (10, 33)]


def mitten(c, m, k=1.): c.put(blob((-7 * k, 10 * k), (-8 * k, -3 * k), (-4 * k, -12 * k), (4 * k, -12 * k), (8 * k, -3 * k), (7 * k, 10 * k)), m, 4 * k); c.put(blob((6 * k, 5 * k), (8 * k, -3 * k), (14 * k, -7 * k), (15 * k, -2 * k), (9 * k, 8 * k)), m, 2.6 * k); c.put(rect(-9 * k, 9 * k, 9 * k, 15 * k, 2.4), FLEECE, 2)


@icon('cable_mitten')
def f(c):
    c.bg(B_NIGHT, 28, 22, 42, 1., seed=966)
    with at(28, 24, 12): mitten(c, MITT, 1.45)
    with at(10, 33, -14): mitten(c, TEAL_, .68)


@icon('cable_card')
def f(c):
    c.bg(B_WOOL, 24, 24, 42, 1., seed=967)
    with at(24, 21, -12): c.put(poly((-19, -11), (13, -11), (19, -5), (19, 11), (-19, 11)) & ~ell(-11, 4, 3, 3) & ~ell(-2, 4, 3, 3) & ~ell(7, 4, 3, 3), ramp('6c74b0 98a4d4 c4d0ec ecf4fc ffffff'), 1.6); c.flat(rect(-15, -7, 10, -4.4), '5c64a0'); [c.flat(line([(x, 9), (x + 3, 9)], 1.2), '8890c4') for x in (-15, -8, -1, 6)]
    [c.put(ell(x, y, 3.2, 3), ramp('6c74b0 98a4d4 c4d0ec ecf4fc ffffff'), 1.) for x, y in ((12, 40), (24, 43), (36, 38))]


@icon('cable_cabin')
def f(c):
    c.bg(B_NIGHT, 26, 26, 42, 1.2, rays=10, seed=968); c.flat(line([(-2, 3), (50, 21)], 2.2), 'dce8fc')
    with at(26, 30, 14): c.put(line([(0, -18), (0, -10)], 3), CAST, 1); c.put(rect(-15, -11, 15, 12, 4), MITT, 4); c.put(rect(-16.6, -13, 16.6, -9, 1.6), CAST, 1.4); [c.put(rect(a, -6, a + 11, 3, 1), NIGHT_, 1) for a in (-12.6, 1.6)]; c.flat(rect(-10, -4, -4, 1), 'ffe8a8')
    [c.flat(line(p, 2), 'dce8fc') for p in (((2, 16), (8, 21)), ((3, 25), (8, 29)), ((9, 10), (15, 14)))]


@icon('cable_line')
def f(c):
    c.bg(B_ICE, 24, 24, 42, 1., rays=8, seed=969); c.put(line([(-2, 42), (12, 32), (24, 24), (36, 16), (50, 6)], 5.4), CLOTH, 2.2); [c.flat(line([(x, 24 - (x - 24) * .68 - 2.6), (x + 2.6, 24 - (x - 24) * .68 + 1.4)], 1.4), '7c1c34') for x in range(2, 48, 5)]
    with at(12, 32, 56): c.put(blob((-8, -7), (8, -7), (9, 5), (0, 9), (-9, 5)), TEAL_, 4); c.put(blob((-4, -8), (3, -9), (5, 0), (-2, 1)), TEAL_, 2); c.put(rect(-8, 6, 8, 11, 2), FLEECE, 2)
    with at(36, 15, -124): c.put(blob((-8, -7), (8, -7), (9, 5), (0, 9), (-9, 5)), MITT, 4); c.put(blob((-4, -8), (3, -9), (5, 0), (-2, 1)), MITT, 2); c.put(rect(-8, 6, 8, 11, 2), FLEECE, 2)
    c.put(line([(24, 24), (17, 14), (23, 12), (25, 22)], 3.4), CLOTH, 1.4); c.put(line([(24, 24), (31, 35), (25, 37), (23, 26)], 3.4), CLOTH, 1.4); c.put(ell(24, 24, 4.6, 4.4), CLOTH, 2)


@icon('huts_stool')
def f(c):
    c.bg(B_WARM, 34, 22, 42, 1.2, seed=970); c.put(rect(29, 6, 50, 42, 2), CAST, 4); c.put(rect(33, 18, 50, 33, 3), B_WARM, 1); c.halo(rect(34, 20, 50, 32, 2), 'ffb040', 9, .9); c.put(blob((36, 32), (37, 25), (41, 20), (45, 26), (50, 32)), ramp('d84c18 f88424 ffb440 ffdc78 fff4b8'), 2)
    [c.put(line(p, 3.4), WOOD_, 1.4) for p in (((11, 27), (7, 43)), ((25, 27), (29, 43)), ((18, 28), (18, 44)))]; c.put(line([(9, 36), (27, 36)], 2.4), WOOD_, 1); c.put(ell(18, 25, 13.6, 4.8), PINE, 2.6); [c.flat(line([(x, 18), (x - 2, 14), (x + 1.6, 10)], 2), 'ffe0b0') for x in (13, 21)]


@icon('huts_boots')
def f(c):
    c.bg(B_DUSK, 26, 22, 42, 1.1, seed=971)
    with at(26, 22, -28): c.put(blob((-5, -16), (8, -16), (8, 4), (9, 13), (-18, 13), (-18, 7), (-6, 2)), PINE, 4); c.put(rect(-7, -18, 10, -12, 2), FLEECE, 2); c.put(rect(-19, 12, 10, 16, 1.4), CAST, 1.4); c.put(ell(-8, 8, 3.4, 2.8), B_DUSK, 1); c.flat(line([(-4, -4), (6, -4)], 1.6), '8c5830')
    [c.flat(line(p, 2.2), 'fff0dc') for p in (((36, 34), (42, 40)), ((30, 38), (34, 45)), ((40, 27), (46, 31)))]


@icon('huts_slide')
def f(c):
    c.bg(B_NIGHT, 20, 18, 42, 1.1, seed=972); c.put(rect(22, 24, 50, 50, 0), WOOD_, 4); c.put(rect(31, 30, 42, 41, 1), ramp('fcb840 ffdc78 fff4bc'), 1); c.put(poly((52, 0), (10, 27), (14, 33), (52, 11)), WOOD_, 2.4)
    c.put(blob((52, -6), (36, -2), (28, 5), (17, 9), (9, 18), (3, 22), (1, 32), (8, 36), (14, 31), (19, 25), (31, 20), (52, 6)), SNOW, 6); [c.put(ell(x, y, r, r * .9), SNOW, 2) for x, y, r in ((8, 42, 5), (17, 40, 3.4), (3, 36, 3))]; [c.flat(line(p, 2), 'dce8fc') for p in (((8, 8), (3, 14)), ((17, 3), (11, 8)))]


@icon('huts_light')
def f(c):
    c.bg(B_NIGHT, 26, 12, 42, 1.1, seed=973); c.put(poly((-2, 46), (14, 24), (19, 27), (27, 8), (36, 23), (40, 21), (50, 38), (50, 50), (-2, 50)), NIGHT_, 5); c.flat(poly((27, 8), (20.6, 21), (24, 19), (27, 23), (30, 19), (35, 22)), 'dce8fc')
    c.halo(ell(26, 30, 5, 5), 'ffd060', 13, 1.); c.put(rect(21, 25, 31, 36, .6), ramp('fcb840 ffdc78 fff4bc ffffff'), 1.2); c.flat(line([(26, 25), (26, 36)], 1.4), '6c3834'); c.flat(line([(21, 30.4), (31, 30.4)], 1.4), '6c3834'); dots(c, ((8, 10, 1.2), (14, 16, .9), (41, 9, 1.2), (36, 14, .8)), 'fff8dc')
