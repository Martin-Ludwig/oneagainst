"""Icons of the set Gangway. They fill the round button: what counts lies inside the circle of the picture, few large shapes on a calm ground."""
from skillparts import *

PAINT = {}
M_SKY = ramp('1c3468 3464a0 5c98cc 9cc8e4 dcecec fffcf0')
M_WOOD = ramp('2c1828 54303c 8c5444 c08858 e8c088 fff0cc')
M_TEAL = ramp('183848 2c6470 509494 88c0b4 c8e8d8 f8fff8')
M_NIGHT = ramp('14143c 28306c 485ca0 7c98cc bcd4ec f8fcff')
HEMP = ramp('3c2420 74503c b08450 dcb87c f8e4b4 fffce8')
CREAM_ = ramp('8c7888 c8b4b4 ecdcd0 fcf4e4 ffffff')
SATIN = ramp('245058 48848c 7cb8b4 b8e4d4 f0fff4')
BUTTER = ramp('a86c18 e0a830 fcdc64 fff4a8 ffffe0')
TOAST = ramp('5c2c14 a86028 dca04c f8d488 fff4c0')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def rope(c, pts, w=6.):
    """A line with the furrows of its three strands."""
    c.put(line(pts, w), HEMP, w * .45); q = smooth(pts, n=10); d = 0
    for (x0, y0), (x1, y1) in zip(q, q[1:]):
        l = np.hypot(x1 - x0, y1 - y0); d += l
        if d > 3.6: d = 0; u, v = (x1 - x0) / (l + 1e-6), (y1 - y0) / (l + 1e-6); a = w * .42; c.flat(line([(x1 - v * a - u * 1.3, y1 + u * a - v * 1.3), (x1 + v * a + u * 1.3, y1 - u * a + v * 1.3)], 1.1), '74503c')


def knife(c):
    """Upright, its tip above."""
    c.put(rect(-2.8, 5, 2.8, 22, 2.4), CREAM_, 3); c.put(rect(-3.6, 3, 3.6, 6, 1), GOLD, 1.2); c.put(blob((-4.4, 3), (-5, -8), (-4.4, -17), (0, -21), (4.8, -16), (4, -6), (3.4, 3)), STEEL, 3)


@icon('gangway_knife')
def f(c):
    c.bg(M_WOOD, 26, 20, 38, 1., seed=931)
    with at(24, 25, 38): knife(c); c.put(blob((-8, -4), (0, -3), (1.6, -8), (0, -14), (-8, -13), (-10, -8)), BUTTER, 3)


@icon('gangway_knife', 1)
def f(c):
    c.bg(M_WOOD, 26, 26, 42, 1.4, rays=10, seed=932); c.put(blob((6, 32), (12, 27), (36, 27), (42, 32), (42, 43), (6, 43)), TOAST, 4); c.put(blob((9, 33), (17, 29), (28, 32), (38, 29), (40, 36), (30, 38), (22, 41), (12, 38)), BUTTER, 3)
    with at(27, 19, 66): knife(c)
    cut(c, (6, 24), (40, 40), 2.2)


@icon('gangway_breakfast')
def f(c):
    c.bg(M_TEAL, 24, 18, 40, 1.2, seed=933)
    for x, y, m, r in ((17, 17, CREAM_, IRON), (28, 33, SATIN, GOLD)):
        c.put(ell(x, y, 14.6, 9.4), m, 3); c.flat(ell(x, y, 10.6, 6.4), '4c4060' if m is CREAM_ else '2c6470', alpha=.35); c.put(ell(x - 1, y - 1.4, 7.4, 4.8), WHITE if 'WHITE' in globals() else CREAM_, 2); c.put(ell(x - 1.4, y - 2.4, 3.6, 2.7), GOLD, 2)


@icon('gangway_heave')
def f(c):
    c.bg(M_SKY, 24, 24, 42, 1.4, rays=12, seed=934); rope(c, [(-4, 40), (24, 24), (52, 8)], 8.4)
    for x, y, m, a in ((16, 28.6, ramp('3c2018 74442c a8683c d49860 f4cc9c'), -30), (32, 19.6, SKIN, -30)):
        with at(x, y, a):
            c.put(rect(-6, -7.4, 6, 7.4, 3), m, 4); [c.flat(line([(-6, k), (3, k)], 1.1), '4c2828') for k in (-3.6, 0, 3.6)]


@icon('gangway_hatch')
def f(c):
    c.bg(ramp('1c1c3c 34385c 545c84 8490b0 bcc8d8 f0f8fc'), 24, 24, 40, 1., seed=935); c.put(rect(9, 4, 39, 44, 5), IRON, 3); c.put(rect(12.4, 7.4, 35.6, 41, 4), ramp('303c60 50648c 7890b4 a8c0d4 dcecf4'), 4)
    c.put(ell(24, 16.4, 6.4), GOLD, 2.4); c.put(ell(24, 16.4, 4.2), M_NIGHT, 2); c.put(ring(24, 31, 6, 2.6), ramp('742c1c b8542c f08c48 ffc484 fff0cc'), 1.6); c.put(line([(18, 31), (30, 31)], 2), ramp('742c1c b8542c f08c48 ffc484 fff0cc'), 1); c.put(line([(24, 25), (24, 37)], 2), ramp('742c1c b8542c f08c48 ffc484 fff0cc'), 1)
    for x in (11, 37):
        for y in (10, 24, 38): c.put(ell(x, y, 1.6), STEEL, 1)


@icon('gangway_pillow')
def f(c):
    c.bg(M_NIGHT, 26, 20, 40, 1.2, seed=936); c.halo(ell(24, 26, 15, 10), 'fff4e0', 8, .5)
    with at(24, 26, -9):
        c.put(blob((-19, -11), (-8, -9), (8, -9), (19, -11), (17, 0), (19, 11), (8, 10), (-8, 10), (-19, 11), (-17, 0)), CREAM_, 7); c.flat(line([(-6, -5), (0, -1), (6, -5)], 1.5), 'a8949c'); c.flat(line([(0, -1), (0, 4)], 1.5), 'a8949c')
        for x, y in ((-19, -11), (19, -11), (-19, 11), (19, 11)): c.put(ell(x * .97, y * .97, 2.8), SATIN, 1.6)


@icon('gangway_swing')
def f(c):
    c.bg(M_SKY, 30, 16, 42, 1.3, seed=937); rope(c, [(46, -4), (36, 12), (27, 26)], 5.4); c.put(line([(27, 24), (24, 31), (16, 33)], 5.4), ramp('1c2850 34508c 5c84c4 98bce8'), 2)
    with at(13, 35, 18, .62): boot(c)
    with at(24, 40, -6, .62): boot(c)
    for a, b in (((3, 14), (15, 11)), ((2, 22), (12, 20)), ((8, 7), (20, 4))): c.flat(line([a, b], 1.7), 'fcffff')
