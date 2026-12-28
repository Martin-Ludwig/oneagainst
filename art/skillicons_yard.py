"""Icons of the sets Slag, Pattern and Cooling. They fill the round button: what counts lies inside the circle of the picture, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
M_EMBER = ramp('241428 4c2434 84383c c06448 f0a058 ffe0a0')
M_DUST = ramp('241c34 443450 705470 a4808c d4b0a8 f8e4cc')
M_LOFT = ramp('2c1828 54303c 8c5444 c08858 e8c088 fff0cc')
M_EVE = ramp('14183c 2c386c 505c9c 8488bc c4b4d0 fce8d0')
CAST = ramp('1c2034 3c425c 666e88 98a0b4 ccd2dc ffffff')
SLAG = ramp('140e1c 30222c 544048 7c6064 ac8c88 e0c4b4')
HOT = ramp('d84c18 f88424 ffb440 ffdc78 fff4b8 ffffff')
BELL = ramp('4c280c 8c5018 c88028 f0b448 fce080 fffce0')
PINE = ramp('4c2c1c 8c5830 c48c4c e8b870 fcdc9c fff4cc')
SHAVE = ramp('a87038 dca458 f8d08c fff0c0 ffffff')
PLAN = ramp('102060 2040a0 3868c8 60a0e8 a4d0fc e8f8ff')
SACK = ramp('4c3428 846040 b89060 dcbc88 f4e0b4 fffcdc')
PALE = 'f4faff'


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def sparks(c, pts, col='ffd468'): [c.flat(ell(x, y, r), col) for x, y, r in pts]


def ladle(c, full=True):
    """Its bowl is at 0, 0 and the handle runs up to the right."""
    c.put(line([(7, -5), (27, -23)], 4.4), PINE, 1.8); c.put(blob((-12, -5), (12, -5), (10, 5), (4, 11), (-4, 11), (-10, 5)), CAST, 4); c.put(ell(0, -5, 12.6, 4.6), HOT if full else SLAG, 1.6); c.put(ring(0, -5, 12.6, 1.9), CAST, 1) if False else None


@icon('slag_ladle')
def f(c):
    c.bg(M_EMBER, 22, 24, 40, 1.1, seed=941); c.halo(ell(20, 24, 14, 8), 'ffa840', 10, .8)
    with at(20, 30): ladle(c)
    sparks(c, ((12, 15, 1.4), (21, 12, 1.8), (29, 16, 1.2)))


@icon('slag_ladle', 1)
def f(c):
    c.bg(M_EMBER, 18, 32, 42, 1.3, seed=942); c.halo(ell(14, 34, 9, 12), 'ffa840', 10, .9); c.put(line([(20, 17), (13, 21), (10, 30), (9.4, 44)], 6.4), HOT, 2.6)
    with at(29, 15, 40): ladle(c)
    sparks(c, ((5, 36, 1.6), (16, 39, 1.8), (17, 31, 1.2)))


@icon('slag_toll')
def f(c):
    c.bg(M_DUST, 24, 22, 42, 1.3, rays=10, seed=943)
    with at(26, 22, 20):
        c.put(blob((-5, -17), (5, -17), (10, -8), (11, 4), (16, 13), (0, 16), (-16, 13), (-12, 3), (-9, -9)), BELL, 5); c.put(ell(2, 16.6, 4, 3.4), SLAG, 1.6); [c.put(ell(x, y, a, b), SLAG, 2) for x, y, a, b in ((-8, -7, 4.4, 3.6), (8.6, 4, 4, 5), (-10, 8, 4.4, 3))]; c.flat(line([(-3, -10), (-4.4, 2)], 2), 'fffce0')
    for a, b in (((4, 30), (6, 40)), ((9, 29), (11, 37))): c.flat(line([a, b], 2), 'ffe8a8')


@icon('slag_offcut')
def f(c):
    c.bg(M_DUST, 28, 22, 40, 1.1, seed=944); c.halo(ell(27, 22, 13, 11), 'ff9838', 9, .8)
    with at(27, 22, -18): c.put(poly((-12, -7), (-5, -9), (-2, -17), (3, -9), (11, -14), (10, -4), (17, 2), (9, 5), (6, 13), (-1, 8), (-11, 10)), HOT, 4); c.put(poly((-9, -5), (6, -6), (6, 6), (-9, 7)), CAST, 3)
    for a, b in (((2, 36), (12, 30)), ((5, 43), (17, 35)), ((13, 45), (22, 39))): c.flat(line([a, b], 2), 'ffc45c')


@icon('slag_crust')
def f(c):
    c.bg(M_EMBER, 24, 24, 42, 1., seed=945); c.halo(ell(24, 24, 16, 16), 'ff8c30', 8, .8); c.put(ell(24, 24, 17.6, 17.6), HOT, 5)
    for P in (((7, 20), (10, 11), (19, 7), (21, 16), (14, 22)), ((23, 7), (33, 9), (37, 15), (27, 20), (23, 15)), ((38, 18), (42, 25), (37, 34), (29, 29), (29, 22)), ((7, 24), (14, 25), (20, 33), (17, 40), (9, 34)), ((17, 23), (24, 18), (27, 23), (26, 30), (21, 31)), ((22, 35), (28, 32), (35, 36), (28, 41), (20, 41))): c.put(poly(*P), SLAG, 2.6)


def plane(c):
    """The hand plane, seen from the side. It moves to the left."""
    c.put(rect(-19, 0, 19, 11, 2), PINE, 4); c.put(blob((8, 1), (9, -8), (14, -11), (17, -7), (14, 1)), LEATHER, 2.4); c.put(ell(-13, -2.6, 3.6, 4), LEATHER, 2); c.put(poly((-3, 3), (3, -12), (8, -10), (3, 3)), STEEL, 2); c.flat(rect(-19, 9.4, 19, 11, .4), '5c6480')


def curl(c, x, y, r, a=0., w=3.2): c.put(line([(x + r * (1 - t * .7) * np.cos(a + t * 8.6), y + r * (1 - t * .7) * np.sin(a + t * 8.6)) for t in np.linspace(0, 1, 20)], w), SHAVE, 1.4)


@icon('pattern_plane')
def f(c):
    c.bg(M_EVE, 24, 20, 40, 1., seed=946); c.put(rect(-2, 34, 50, 50, 0), WOOD, 3)
    with at(24, 23): plane(c)


@icon('pattern_plane', 1)
def f(c):
    c.bg(M_EVE, 26, 20, 40, 1., seed=947); c.put(rect(-2, 36, 50, 50, 0), WOOD, 3)
    with at(29, 25, 0, .84): plane(c)
    curl(c, 13, 13, 8, 1.6)


@icon('pattern_plane', 2)
def f(c):
    c.bg(M_EVE, 26, 20, 42, 1.4, rays=10, seed=948); c.put(rect(-2, 38, 50, 50, 0), WOOD, 3)
    with at(25, 28, 0, .78): plane(c)
    curl(c, 12, 14, 6.4, 1.2, 2.8); curl(c, 26, 9.4, 5.6, 2.6, 2.6); curl(c, 38, 15, 5.4, .4, 2.6); curl(c, 9, 40, 4.6, 0, 2.4)


@icon('pattern_glue')
def f(c):
    c.bg(M_LOFT, 24, 20, 40, 1.1, seed=949); c.put(line([(27, 22), (37, 5)], 4.4), PINE, 1.8); c.put(line([(23, 28), (28, 19.6)], 7), CREAM, 2)
    c.put(blob((9, 23), (39, 23), (37, 40), (30, 43), (18, 43), (11, 40)), CAST, 5); c.put(ell(24, 23, 15.4, 4.8), BELL, 2); c.put(line([(14, 24), (13.6, 33)], 4.6), BELL, 2); c.put(line([(20, 25), (20, 29)], 3.8), BELL, 1.6)


@icon('pattern_horse')
def f(c):
    c.bg(M_EVE, 12, 20, 42, 1.4, rays=12, seed=950)
    with at(27, 25, 0):
        [c.put(line([(7, 2), q], 4.4), PINE, 2) for q in ((4, 19), (11, 19))]; [c.put(line([(-8, y), q], 4.4), PINE, 2) for y, q in ((-2, (-21, -9)), (1, (-23, -1)))]; [c.put(ell(*q, 3.4, 3.4), LEATHER, 1.6) for q in ((-22, -10), (-24, -1.4))]
        c.put(line([(-10, -1), (9, 2)], 7.4), PINE, 3); c.put(line([(9, 0), (12, -11)], 5.4), PINE, 2.2); c.put(poly((7, -18), (15, -18), (21, -10), (17, -6.6), (9, -10)), PINE, 2.6); c.flat(ell(14, -13, 1.3), '241838')
    curl(c, 33, 10, 4, 0, 2.2); curl(c, 31, 18, 3.6, 1, 2.2); [c.flat(line([a, b], 2.2), 'fff4c0') for a, b in (((8, 9), (5, 4)), ((3, 13), (-2, 11)), ((3, 30), (-1, 34)))]


@icon('pattern_plan')
def f(c):
    c.bg(M_LOFT, 24, 24, 42, 1.2, seed=951)
    with at(24, 24, -6):
        for i in range(4): x = -17 + 8.6 * i; d = 2 * (i % 2); c.put(poly((x, -15 + d), (x + 8.6, -13 - d), (x + 8.6, 15 - d), (x, 13 + d)), PLAN if i % 2 else ramp('183070 3058b8 4c84dc 80bcf4 c0e4ff f4fcff'), 2.4)
        c.flat(line([(-12, 2), (-7, -5), (6, -5), (13, 1), (6, 7), (-7, 7), (-12, 2)], 1.5), PALE); c.flat(line([(-4, 1), (4, 1)], 1.5), PALE); [c.flat(line([(x, 1), (x, 5)], 1.4), PALE) for x in (-3, 3)]; c.flat(line([(-13, 11), (13, 11)], 1.3), PALE); c.flat(line([(-13, -10), (6, -10)], 1.3), PALE)


@icon('cooling_lamp')
def f(c):
    c.bg(M_EVE, 24, 26, 42, 1.3, seed=952); c.halo(ell(24, 27, 13, 13), 'ffd070', 12, .9); c.put(ring(24, 10, 6, 2.6), BELL, 1.4); c.put(blob((15, 18), (20, 12), (28, 12), (33, 18)), BELL, 3); c.put(rect(15.4, 18, 32.6, 37, 3), HOT, 5); c.put(blob((24, 20.4), (28, 29), (24, 34.4), (20, 29)), ramp('ffd878 fff0b0 ffffff'), 2); [c.put(line([(x, 17), (x, 38)], 2), BELL, 1) for x in (15, 33)]; c.put(rect(12, 36.6, 36, 41.4, 1.6), BELL, 2.4)


@icon('cooling_sandbag')
def f(c):
    c.bg(M_EVE, 24, 28, 42, 1.2, seed=953); c.put(line([(24, -4), (24, 5)], 2.4), STEEL, 1); c.put(line([(24, 4), (29, 8), (24, 12), (20, 10)], 2.6), STEEL, 1.2)
    c.put(blob((18, 20), (30, 20), (38, 28), (38, 39), (30, 44), (18, 44), (10, 39), (10, 28)), SACK, 7); c.put(blob((17, 14), (24, 17), (31, 14), (29, 21), (19, 21)), SACK, 3); c.put(rect(17, 18.4, 31, 21.6, 1.4), LEATHER, 1.2); c.flat(line([(15, 32), (20, 34)], 1.5), '8c6444'); c.flat(line([(28, 37), (33, 36)], 1.5), '8c6444')
    [c.flat(line([(x, 3 + d), (x, 15 + d)], 2), 'e8e0f4') for x, d in ((6, 9), (12, 3), (36, 3), (42, 9))]


@icon('cooling_tongs')
def f(c):
    c.bg(M_EMBER, 18, 18, 42, 1.2, seed=954); K = ramp('0c0c18 242838 444a60 747c94 acb4c4 f0f4f8')
    with at(23, 25, -45):
        for s in (-1, 1): c.put(line([(2 * s, 4), (6 * s, 13), (6.6 * s, 26)], 4.4), K, 2); c.put(line([(-1.6 * s, 4), (9 * s, -4), (9.4 * s, -14), (1.6 * s, -20)], 5), K, 2.2)
        c.put(ell(0, 4, 4.6), BELL, 2); c.put(ell(0, -10.4, 5.4, 5.4), HOT, 2.6)
    [c.flat(line([a, b], 2), 'ffe8a8') for a, b in (((4, 16), (0, 18)), ((14, 5), (13, 0)))]


@icon('cooling_song')
def f(c):
    c.bg(M_EVE, 24, 24, 42, 1.1, seed=955)
    for i, cols in enumerate((ramp('7c1c30 b83440 e85850 ff9484 ffd8c8'), ramp('145058 288c8c 4cc0b0 90e4d0 e0fff4'), ramp('9c94b4 ccc8dc f0ecf4 ffffff ffffff'))):
        y = 12 + 12 * i; c.put(line([(-3 + 3 * k, y + 2.6 * np.sin(k * .62 + i)) for k in range(19)], 9), cols, 2.6); x = (12, 25, 37)[i]; Y = y + 2.6 * np.sin((x + 3) / 3 * .62 + i); c.flat(ell(x, Y + 2, 2.7, 2.2), '241838'); c.flat(line([(x + 2, Y + 1.4), (x + 2, Y - 4.6), (x + 5, Y - 3)], 1.5), '241838')
