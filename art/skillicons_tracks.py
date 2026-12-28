"""Icons of the sets along the tracks. Like all others they fill the round button: few large shapes on a calm ground."""
from skillicons_peak import *

OWN = {}
B_GLASS = ramp('0c2c30 184c4c 2c7468 58a88c a0dcb8 e8ffe8')
B_SAND = ramp('3c2c28 6c4c38 a07c50 d0ac70 f0d8a0 fff8dc')
GLASS = ramp('144844 2c7c6c 60b498 a8e4c4 f4fff4')
STEEL = ramp('242c48 4c5878 8894ac c4d0dc ffffff')
GLUE = ramp('a07c4c d0ac74 f4dca8 fff4d4 ffffff')
CORK = ramp('5c3420 94603c c88c58 e8bc84 fce4b8')
ROPE = ramp('6c4c30 a88050 dcb880 fce8b8')
BRASS = ramp('5c380c a87418 e8b434 fce474 fffcd0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def tweezer(c, gap=7., n=1.):
    """Points down to the left, the joint is at the upper right."""
    for s in (-1, 1): c.put(line([(17, -19), (6 + s * gap * .8, -5 + s * gap * .5), (-12 + s * gap * .36, 13 + s * gap * .30)], 4.6), STEEL, 1.7)
    c.put(line([(12, -14), (19, -21)], 7), BRASS, 2.4)


@icon('bottleneck_tweezers')
def f(c):
    c.bg(B_GLASS, 14, 32, 40, 1.1, seed=1001)
    with at(28, 21): tweezer(c, 5)
    c.put(line([(9, 44), (18, 21)], 2.2), CORK, 1); c.put(poly((17.4, 22), (4, 17), (7, 25), (2, 30), (14.6, 32)), BRASS, 2)


@icon('bottleneck_tweezers', 1)
def f(c):
    c.bg(B_GLASS, 14, 34, 42, 1.2, rays=9, seed=1002)
    with at(30, 18): tweezer(c, 1.4)
    [c.flat(line(p, 2.4), 'fffcd0') for p in (((9, 27), (4, 22)), ((22, 37), (27, 42)), ((8, 37), (3, 41)), ((15, 41), (15, 46)))]; c.put(ell(16.5, 32.5, 3, 3), BRASS, 1.2)


@icon('bottleneck_tweezers', 2)
def f(c):
    c.bg(B_WARM, 14, 32, 42, 1.2, seed=1003); c.put(blob((-4, 34), (12, 31), (26, 37), (38, 50), (-4, 52)), CORK, 6); c.flat(ell(13, 37, 4, 1.8), '5c3420')
    with at(32, 12): tweezer(c, 2)
    c.put(poly((11.6, 37), (17.6, 17), (21.6, 19), (15, 38)), ramp('5c3010 a86424 f0b050 ffecb0'), 1.2); [c.flat(line(p, 2.), 'fff8dc') for p in (((6, 26), (3, 20)), ((24, 34), (30, 32)))]


@icon('bottleneck_plaster')
def f(c):
    c.bg(B_WOOL, 24, 22, 42, 1.1, seed=1004)
    with at(24, 21, -28): c.put(rect(-20, -8, 20, 8, 7), ramp('9c5c3c d0905c f0c490 fce4bc fff8e4'), 3.4); c.put(rect(-7, -7, 7, 7, 1.6), GLUE, 1.6); [c.flat(ell(x, y, 1.1, 1.1), '9c5c3c') for x in (-15.6, -11.4, 11.4, 15.6) for y in (-3, 3)]; [c.flat(ell(x, y, 1, 1), 'c8a070') for x in (-3, 3) for y in (-3, 3)]
    c.put(line([(31, 18), (32, 28)], 4), GLUE, 1.6); c.put(blob((32, 26), (36.6, 34), (36, 39), (32, 41), (28, 39), (27.4, 34)), GLUE, 3)


@icon('bottleneck_anchor')
def f(c):
    c.bg(B_ICE, 24, 24, 42, 1., seed=1005); c.put(line([(24, 11), (30, 6), (24, 1), (32, -4)], 1.8), ROPE, .8); c.put(ell(24, 14, 5, 5) & ~ell(24, 14, 2.4, 2.4), STEEL, 1.6); c.put(line([(24, 18), (24, 40)], 4.2), STEEL, 1.8); c.put(line([(15.6, 22), (32.4, 22)], 3.8), STEEL, 1.6)
    c.put(line([(9.6, 30), (12.6, 37), (18, 41), (24, 42), (30, 41), (35.4, 37), (38.4, 30)], 4.2), STEEL, 1.8); [c.put(poly((x - 5, 32), (x, 24.6), (x + 5, 32)), STEEL, 1.6) for x in (10, 38)]


@icon('bottleneck_cork')
def f(c):
    c.bg(B_WARM, 30, 14, 42, 1.2, rays=10, seed=1006)
    with at(15, 36, 40): c.put(rect(-6.6, -10, 6.6, 26, 2), GLASS, 3); c.put(rect(-8.4, -13, 8.4, -8, 1.6), GLASS, 1.8)
    with at(33, 13, 52): c.put(poly((-7, -7.6), (7, -7.6), (5.4, 8), (-5.4, 8)), CORK, 2.6); [c.flat(ell(x, y, .9, .9), '94603c') for x, y in ((-2, -3), (3, 0), (-1, 4))]
    [c.flat(line(p, 2.2), 'fffcd0') for p in (((19, 16), (22, 21)), ((32, 25), (28, 23.4)), ((14, 20), (17, 23)), ((33, 32), (29, 29.6)))]


@icon('bottleneck_glass')
def f(c):
    c.bg(B_GLASS, 18, 26, 42, 1., seed=1007); inner = ell(8, 25, 25, 34); c.put(ell(8, 25, 33, 42) & ~inner, GLASS, 4.4); c.flat(line([(33, 10), (36.6, 19), (37, 30)], 2.4), 'ffffff'); c.flat(line([(33.6, 40), (35.4, 36)], 2.2), 'ffffff')
    c.put(line([(15, 10), (15, 34)], 2.6), WOOD_, 1); c.put(poly((17, 12), (28, 28), (17, 29)), SNOW, 2.4); c.put(poly((12.6, 15), (4, 28), (12.6, 29)), SNOW, 2); c.put(blob((2, 33), (15, 34), (29, 33), (25, 41), (15, 42), (6, 41)), WOOD_, 3)                                                  # and behind it the little ship is quite safe
    [c.flat(line(p, 2.2), 'e8ffe8') for p in (((46, 14), (42, 17)), ((47, 25), (43, 25)), ((46, 36), (42, 33)))]


@icon('bottleneck_stool')
def f(c):
    c.bg(B_SAND, 24, 16, 40, 1., seed=1008); c.halo(ell(24, 18, 15, 11), 'ffe8a8', 12, .7); c.flat(ell(24, 42, 17, 3.4), '6c4c38')
    [c.put(line(p, 4.2), WOOD_, 1.7) for p in (((24, 24), (24, 38)), ((15, 24), (10.6, 42)), ((33, 24), (37.4, 42)))]; c.put(line([(12.8, 34), (35.2, 34)], 2.8), WOOD_, 1.2); c.put(ell(24, 23, 15.4, 5.4), WOOD_, 2); c.put(ell(24, 20.6, 15.4, 5), ramp('6c3834 a05c40 d8a064 f4cc90 ffecc0'), 2.4)


# --- the night train ---------------------------------------------------------------------------------------------------

B_TRAIN = ramp('0c1434 1c2c5c 344c8c 5c78b8 98b0dc d8e4ff')
B_TEAL = ramp('0c2834 184c58 2c7480 54a0a4 98d0c8 e8fff4')
COPPER = ramp('5c2c1c a05434 d88858 f4bc8c fff0d8')
PLUSH = ramp('4c2c5c 7c5090 b088c0 dcbce4 fff4ff')
LIVERY = ramp('101844 24408c 4870bc 88acE4 e8f4ff')
SEAT = ramp('103848 1c6474 3c94a0 80c8c8 e4fff8')


@icon('carfour_oil')
def f(c):
    c.bg(B_TRAIN, 32, 34, 42, 1.1, seed=1101); c.put(ell(9.6, 26, 7, 8) & ~ell(9.6, 26, 3.6, 4.8), BRASS, 1.6); c.put(line([(23, 18), (31, 9), (41, 13)], 3.6), COPPER, 1.6); c.put(poly((10, 36), (13, 18), (27, 18), (30, 36)), COPPER, 4); c.put(rect(9, 35, 31, 40, 1.6), BRASS, 1.8); c.put(rect(14.6, 14, 25.4, 19, 1.4), BRASS, 1.6)
    c.halo(ell(41, 29, 4, 5), 'ffe890', 8, .8); c.put(poly((41, 18.6), (45.4, 28), (36.6, 28)) | ell(41, 29.6, 4.7, 5), GOLD, 2)


@icon('carfour_slippers')
def f(c):
    c.bg(B_TEAL, 24, 30, 42, 1.1, seed=1102)
    for x, y, a in ((17, 32, -8), (32, 19, -28)):
        with at(x, y, a): c.put(blob((-13, -3), (-6, -7), (0, -4), (8, -6), (14, 0), (13, 6), (0, 7.6), (-13, 6)), PLUSH, 4); c.flat(ell(-5.6, -3, 5.4, 2.7), '3c1c4c'); c.put(rect(-14, 5, 14, 8.6, 1.6), CORK, 1.4); c.put(ell(8, -5.6, 3.6, 3.4), SNOW, 1.8)
    [c.flat(line(p, 2.2), 'e8fff4') for p in (((2, 18), (11, 18)), ((4, 24), (10, 24)), ((14, 8), (22, 8)))]


@icon('carfour_squeak')
def f(c):
    c.bg(B_SAND, 16, 24, 42, 1.1, seed=1103); [c.put(q, BRASS, 2.2) for q in (rect(3, 9, 15, 39, 2), rect(19, 9, 31, 39, 2))]; [c.put(rect(13, y, 21, y + 6.6, 1.6), STEEL, 2) for y in (8, 15.4, 22.8, 30.2)]; c.put(ell(17, 6, 4.4, 3.4), STEEL, 1.8); [c.flat(ell(x, y, 1.8, 1.8), '5c380c') for x in (8, 26) for y in (14.6, 24, 33.4)]
    for r in (8, 14): c.flat(line([(31 + r * np.cos(t), 24 + r * 1.2 * np.sin(t)) for t in np.linspace(-.95, .95, 9)], 2.8), 'fffcf0')


@icon('carfour_rack')
def f(c):
    c.bg(B_TRAIN, 24, 36, 42, 1.1, rays=9, seed=1104); c.put(line([(0, 7), (48, 7)], 4.4), BRASS, 1.8); [c.flat(line([(x, 9), (x + 6 * q, 18)], 1.5), 'c8a878') for x in range(0, 50, 7) for q in (-1, 1)]; c.flat(line([(0, 18), (12, 20), (17, 14)], 2), 'f0d8a8'); c.flat(line([(48, 18), (38, 20), (33, 13)], 2), 'f0d8a8')
    with at(25, 31, 18): c.put(rect(-4.6, -14, 4.6, -8, 2) & ~rect(-2, -11.6, 2, -8, .6), BRASS, 1.2); c.put(rect(-14, -9.6, 14, 9.6, 2.4), COPPER, 3); [c.put(rect(x - 2, -9.6, x + 2, 9.6, .4), CORK, 1.2) for x in (-8, 8)]; c.put(rect(-2.4, -3, 2.4, 1.4, .8), BRASS, 1)


@icon('carnine_thermos')
def f(c):
    c.bg(B_WARM, 24, 26, 42, 1.1, seed=1105); c.put(rect(16, 12, 30, 43, 3), LIVERY, 4); c.put(rect(15, 6, 31, 14, 2), STEEL, 2.6); c.put(rect(16, 24, 30, 29, .4), BRASS, 1.6)
    for x, q in ((7.4, -1), (39.4, 1)): c.put(ell(x + 5.6 * q, 35, 4, 4.4) & ~ell(x + 5.6 * q, 35, 1.8, 2.2), GLUE, 1.2); c.put(poly((x - 6, 28), (x + 6, 28), (x + 4.6, 42), (x - 4.6, 42)), GLUE, 2.6); c.flat(ell(x, 28.4, 5.2, 1.7), '6c3820'); [c.flat(line([(x + d, 24), (x + d + 1.6, 20), (x + d, 16)], 1.8), 'fff8e4') for d in (-2, 2.6)]


@icon('carnine_seat')
def f(c):
    c.bg(B_TRAIN, 30, 14, 42, 1., seed=1106); c.put(rect(19, 3, 46, 25, 3), BRASS, 1.8); c.flat(rect(21.6, 5.6, 43.4, 22.4, 1.6), '1c2c64'); c.flat(rect(21.6, 5.6, 43.4, 22.4, 1.6) & poly((18, 23), (31, 12), (46, 23)), 'a8bce8'); c.flat(ell(38, 10, 2.2, 2.2), 'fff0b8')
    c.put(rect(4, 9, 16, 38, 4), SEAT, 3.4); c.put(rect(5, 29, 42, 39, 3), SEAT, 3); c.put(blob((15, 29), (18, 24), (28, 25.4), (38, 24), (41, 29), (28, 31)), ramp('8c5420 c88c3c f4c874 ffe8b0 fffcec'), 2.6); [c.put(rect(x - 1.8, 38, x + 1.8, 44, .8), BRASS, 1) for x in (9, 38)]


@icon('carnine_brake')
def f(c):
    c.bg(B_TRAIN, 24, 32, 42, 1.2, seed=1107); c.put(rect(20.6, 0, 27.4, 25, 1), STEEL, 2.4); c.halo(line([(9, 30), (39, 30)], 9), 'ffd860', 9, .7)
    with at(24, 30, -8): c.put(line([(0, -8), (0, 0)], 6), GOLD, 2.4); c.put(line([(-14, 0), (14, 0)], 9), GOLD, 3.4)
    [c.flat(poly((x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)), 'fffcd0') for x, y, r in ((9, 17, 4.4), (39.6, 15, 5), (13, 42, 4), (35, 42, 4.6))]


@icon('carnine_express')
def f(c):
    c.bg(B_TRAIN, 14, 30, 34, .8, seed=1108); c.flat(poly((18, 30), (-6, 18), (-6, 46)), 'fff0b0'); c.flat(rect(0, 41, 48, 44, 0), '0c1028'); [c.put(ell(x, 39, 4.4, 4.4), STEEL, 1.6) for x in (21, 31, 42)]
    c.put(rect(22, 2, 30, 15, 1), ramp('0c1028 1c2450 34407c 5c70ac 98acd8'), 2); c.put(blob((13, 36), (13, 22), (18, 13), (30, 12), (52, 12), (52, 37)), ramp('0c1030 182454 2c4080 5070b0 a0bce4'), 4.4); c.flat(rect(24, 19, 48, 21.2, 0), 'd8b060'); [c.flat(rect(x, 23, x + 6, 30, 1), '0c1434') for x in (28, 37, 46)]; c.halo(ell(17, 27, 5, 5), 'fff0a0', 8, .8); c.put(ell(17, 27, 5.4, 5.4), GOLD, 1.8); c.flat(ell(16.6, 27, 2.8, 2.8), 'fffff0')


# --- the harbour with the lamps ----------------------------------------------------------------------------------------

B_DUSK = ramp('1c1c4c 3c3884 6c5ca4 a880b4 e0a8b8 ffdcc0')
B_DEEP = ramp('081430 0c2450 184478 3074a8 68acd0 b4e4f4')
FLAME = ramp('d08020 f4b03c ffd870 fff0b0 fffff0')
ICE_ = ramp('4078b0 74acd8 a8d4f0 dcf4ff ffffff')
CHINA = ramp('8c7888 c8b4b0 f0e4d0 fffaf0 ffffff')


@icon('lamps_hook')
def f(c):
    c.bg(B_DEEP, 30, 14, 42, 1.1, seed=1201); c.put(line([(48, -2), (36, 6), (27, 12)], 5), ROPE, 2); [c.flat(line([(x, y), (x + 3.4, y + 3)], 1.4), '94703c') for x, y in ((31, 6), (36, 3), (41, -.6))]
    c.put(ell(25, 13, 6, 6) & ~ell(25, 13, 2.8, 2.8), BRASS, 1.8); c.put(line([(24, 18), (22, 28), (24, 37), (17, 42), (9, 37), (9, 29)], 6), BRASS, 2.6); c.put(poly((3.4, 31), (9.4, 21), (15, 31)), BRASS, 2)


@icon('lamps_hook', 1)
def f(c):
    c.bg(B_DEEP, 24, 30, 42, 1.1, rays=9, seed=1202); c.put(rect(17, 16, 33, 42, 2), STEEL, 4); c.put(ell(25, 14, 13, 5.4), STEEL, 2.6); c.put(rect(10, 39, 40, 45, 2), WOOD_, 2); c.flat(ell(25, 11.4, 10, 2.4), 'f4f8ff')
    [c.put(line(p, 4.6), ROPE, 1.8) for p in (((-2, 20), (17, 27), (33, 28)), ((-2, 26), (17, 32), (33, 33)))]; [c.flat(line(p, 2.2), 'fffcd0') for p in (((38, 22), (44, 18)), ((39, 30), (46, 30)))]


@icon('lamps_sugar')
def f(c):
    c.bg(B_DUSK, 24, 14, 42, 1.1, seed=1203)
    for x, y, a in ((15, 13, -14), (32, 10, 16)):
        with at(x, y, a): c.put(rect(-7, -7, 7, 7, 1.4), SNOW, 2.4); c.flat(poly((2.4, -5.6), (6, -5.6), (6, 5.6), (2.4, 5.6)), 'a8bce0'); [c.flat(ell(p, q, .8, .8), 'c8d8f0') for p, q in ((-3, -3), (-1, 2), (-4, 4))]
    c.put(ell(39, 34, 6, 6) & ~ell(39, 34, 2.8, 3), CHINA, 1.6); c.put(poly((8, 26), (38, 26), (35, 38), (30, 43), (16, 43), (11, 38)), CHINA, 4); c.put(ell(23, 26, 15, 3.8), CHINA, 1.4); c.flat(ell(23, 26.4, 12.4, 2.6), '8c4c28')


@icon('lamps_ice')
def f(c):
    c.bg(B_DEEP, 24, 26, 30, .8, seed=1204); [c.put(poly(*p), ICE_, 2.4) for p in (((-2, -2), (22, -2), (18, 12), (6, 20), (-2, 18)), ((26, -2), (50, -2), (50, 16), (34, 18), (24, 9)), ((-2, 23), (9, 25), (16, 37), (12, 50), (-2, 50)), ((50, 21), (37, 24), (31, 37), (36, 50), (50, 50)))]; c.put(poly((18, 41), (28, 42), (31, 50), (15, 50)), ICE_, 1.6)
    [c.flat(line(p, 1.6), '4078b0') for p in (((6, 20), (2, 10), (8, 2)), ((34, 18), (40, 9)), ((9, 25), (4, 34)), ((37, 24), (44, 33)))]; c.flat(ell(23, 27, 6, 3), '68acd0'); c.flat(ell(23, 27.8, 5, 2.2), '184478')


@icon('lamps_lantern')
def f(c):
    c.bg(B_DUSK, 24, 18, 42, 1., seed=1205); c.halo(ell(24, 17, 10, 12), 'ffd070', 13, .9); c.put(ell(24, 4.4, 4, 4) & ~ell(24, 4.4, 1.8, 1.8), BRASS, 1.2); c.put(poly((16, 11), (32, 11), (27, 6), (21, 6)), BRASS, 2); c.put(rect(17, 11, 31, 26, 2), FLAME, 4); c.flat(ell(24, 19, 2.6, 4.4), 'ffffff'); c.put(rect(15, 25, 33, 29, 1), BRASS, 1.4)
    c.put(blob((2, 29), (12, 34), (24, 35), (36, 34), (46, 29), (41, 41), (32, 45), (16, 45), (7, 41)), WOOD_, 4); c.flat(line([(5, 34), (14, 38), (24, 39), (34, 38), (43, 34)], 1.6), '5c3828')


@icon('lamps_cup')
def f(c):
    c.bg(B_WARM, 30, 20, 42, 1.1, seed=1206)
    with at(16, 14, 20): c.put(ell(-13, 0, 6, 7) & ~ell(-13, 0, 3, 4), LIVERY, 1.4); c.put(poly((8, -1), (16, -7), (21, -7), (12, 8)), LIVERY, 2); c.put(ell(0, 0, 13, 10.4), LIVERY, 4.4); c.put(ell(0, -9.4, 6, 2.6), BRASS, 1.4); c.put(ell(0, -12.6, 2.2, 2.2), BRASS, 1)
    c.flat(line([(35, 15), (36.6, 20), (36.6, 32)], 2.8), 'a85c2c')
    for x, k in ((36, 1.), (13, .84)): y = 36; c.put(ell(x - 8.6 * k, y, 4 * k, 4 * k) & ~ell(x - 8.6 * k, y, 1.8 * k, 1.8 * k), CHINA, 1); c.put(poly((x - 8.6 * k, y - 6 * k), (x + 8.6 * k, y - 6 * k), (x + 6 * k, y + 8 * k), (x - 6 * k, y + 8 * k)), CHINA, 3); c.flat(ell(x, y - 5.6 * k, 7 * k, 1.8 * k), '8c4c28')


@icon('lamps_foghorn')
def f(c):
    c.bg(B_DEEP, 14, 24, 42, 1.1, rays=11, seed=1207); c.put(rect(29, 34, 40, 45, 1.4), WOOD_, 2); c.put(poly((45, 22), (45, 31), (28, 32), (17, 41), (10, 43), (10, 9), (17, 12), (28, 21)), BRASS, 5); c.put(rect(43, 19, 47.4, 34, 1.4), STEEL, 1.6); c.put(ell(11, 26, 5.4, 17.4), BRASS, 2.2); c.flat(ell(11, 26, 3.2, 14), '3c2408')
    [c.flat(line(p, 2.2), 'e8f8ff') for p in (((4, 15), (0, 12)), ((3, 26), (-2, 26)), ((4, 37), (0, 40)))]


# --- the village in the elbow ------------------------------------------------------------------------------------------

B_SKY = ramp('1c4c84 3478b4 60a8d8 98d0ec d0ecf8 fff8e8')
SKIN_ = ramp('8c4c44 c88470 f0b898 ffdcc0 fff4e4')
CRUST = ramp('6c3418 a85c24 dc9444 f8c878 fff0c4')
BUTTER = ramp('c89030 f0c050 fce080 fff4b8 ffffe8')
WOOL = ramp('1c3c30 2c6044 4c8c5c 80b87c bce0a4')
DOOR_ = ramp('143c4c 1c6470 3c949c 7cc4c0 c4ece0')
STONE_ = ramp('3c3c50 646478 9494a0 c0c0c4 ecece8')


@icon('tallorder_paddle')
def f(c):
    c.bg(B_WARM, 14, 34, 42, 1.1, seed=1301)
    with at(27, 20, 38): c.put(line([(0, 8), (0, 36)], 5), WOOD_, 2); c.put(blob((-13, -8), (-9, -20), (0, -22), (9, -20), (13, -8), (11, 5), (4, 12), (-4, 12), (-11, 5)), WOOD_, 4); [c.flat(line([(x, -14), (x * .8, 4)], 1.2), '8c5434') for x in (-6, 0, 6)]


@icon('tallorder_paddle', 1)
def f(c):
    c.bg(B_WARM, 24, 14, 42, 1.1, rays=9, seed=1302)
    with at(24, 38, 84): c.put(line([(0, 8), (0, 36)], 5), WOOD_, 2); c.put(blob((-8, -10), (-6, -24), (0, -26), (6, -24), (8, -10), (6, 8), (-6, 8)), WOOD_, 3)
    with at(25, 15, -18): c.put(blob((-15, 3), (-13, -6), (-4, -10), (6, -10), (14, -5), (15, 4), (10, 8), (-10, 8)), CRUST, 4.6); [c.flat(line([(x, -7), (x + 4, 1)], 2.2), 'fff0c4') for x in (-9, -1, 7)]
    [c.flat(line(p, 2.2), 'fffcd0') for p in (((9, 27), (6, 21)), ((40, 26), (43, 20)))]


@icon('tallorder_butter')
def f(c):
    c.bg(B_SKY, 24, 30, 42, 1., seed=1303)
    c.put(blob((8, 40), (7, 22), (4, 13), (12, 7), (24, 9), (36, 7), (44, 13), (41, 22), (40, 40), (24, 42)), CRUST, 3.4); c.put(blob((12, 36), (11, 22), (9, 15), (15, 12), (24, 13.4), (33, 12), (39, 15), (37, 22), (36, 36), (24, 38)), ramp('dcac6c f4d49c fce8c0 fff4dc fffcf0'), 2)
    c.put(blob((13, 26), (15, 17), (25, 18), (34, 16), (36, 24), (32, 27), (31, 34), (27, 34), (26, 28), (20, 29), (19, 32), (15, 32)), BUTTER, 3)


@icon('tallorder_push')
def f(c):
    c.bg(B_SKY, 40, 24, 42, 1.1, seed=1304); c.put(rect(35, -2, 52, 50, 4), WOOL, 4); [c.flat(line([(35, y), (52, y)], 1.6), '1c3c30') for y in (9, 22, 35)]
    for x, y, r in ((22, 9, WOOD_), (13, 19, LIVERY), (24, 28, PLUSH), (12, 38, BRASS), (24, 45, DOOR_)):
        c.put(line([(-4, y + 3), (x + 2, y)], 7), r, 2.6); c.put(rect(x + 2, y - 5, x + 8, y + 5, 2.4), SKIN_, 1.8); [c.flat(line([(x + 5, y + q), (x + 9, y + q)], .8), 'c88470') for q in (-2, 1.6)]


@icon('tallorder_door')
def f(c):
    c.bg(B_WARM, 20, 22, 42, 1.1, seed=1305); c.put(rect(6, 3, 34, 39, 2), WOOD_, 2.4); c.flat(rect(10, 7, 30, 39, 1), 'ffe8a0'); c.halo(rect(12, 9, 28, 36, 2), 'fff8d0', 6, .7); c.put(poly((30, 6), (45, 10), (45, 45), (30, 39)), DOOR_, 3); c.put(ell(41.4, 27, 2, 2.2), BRASS, 1); c.put(poly((33, 12), (42, 14.4), (42, 22), (33, 21)), DOOR_, 1.4)
    c.put(rect(3, 36, 33, 46, 2.4), STONE_, 3); [c.flat(ell(x, 40.4, 1.6, 2), '241c2c') for x in (13, 22)]; c.flat(line([(16, 43.6), (19, 43.6)], 1.2), '241c2c')


@icon('tallorder_wave')
def f(c):
    c.bg(B_SKY, 24, 24, 42, 1.1, seed=1306)
    with at(21, 29, 12):
        [c.put(line(p, 7), SKIN_, 2.6) for p in (((-9, -3), (-12, -20)), ((-3, -6), (-3, -25)), ((4, -6), (6, -23)), ((10, -2), (14, -16)))]; c.put(line([(-11, 7), (-20, -3)], 7), SKIN_, 2.6); c.put(rect(-12, -7, 13, 13, 6), SKIN_, 4.4); c.put(rect(-10, 13, 11, 24, 1), WOOL, 2); c.put(rect(-12, 11, 13, 15.4, 1.6), SNOW, 1.4)
    for x, y, a, r in ((40, 9, 24, BRASS), (42, 32, -20, PLUSH)):
        with at(x, y, a): c.put(rect(-8, 1, 8, 3.8, 1), r, 1); c.put(rect(-4.6, -6, 4.6, 2, 1.6), r, 1.8); c.flat(rect(-4.6, -1, 4.6, 1, 0), 'fff4dc')
    [c.flat(line(p, 2), 'ffffff') for p in (((32, 14), (27, 16)), ((34, 38), (29, 37)))]


@icon('tallorder_thumb')
def f(c):
    c.bg(B_SKY, 24, 40, 42, 1.1, rays=10, seed=1307); c.put(blob((14, -6), (38, -6), (37, 14), (35, 27), (30, 34), (22, 35), (15, 31), (13, 20)), SKIN_, 7); c.put(blob((18, 17), (24, 14.4), (31, 17), (31, 26), (28, 31.4), (21, 31.4), (17.4, 26)), ramp('d89c84 f4c8a8 ffe4d0 fff4ec ffffff'), 2.4); [c.flat(line([(17, y), (34, y)], 1.4), 'c88470') for y in (4, 8)]
    c.put(rect(5, 38, 43, 45, 2), WOOL, 2); [c.flat(line(p, 2.4), 'fffcd0') for p in (((9, 34), (4, 29)), ((40, 34), (45, 29)), ((7, 24), (2, 22)), ((42, 24), (47, 22)))]
