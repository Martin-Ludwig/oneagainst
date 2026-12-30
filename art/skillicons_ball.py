"""Icons of the guessing ball: what one may do to each other as long as there is music."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_HALL = ramp('1c3c4c 2c5c68 44848c 74b0a8 b0dccc ecfce8')
B_NIGHT = ramp('2c1848 4c2c70 7448a0 a478c8 d4b4e8 fcf0ff')
B_ROSE = ramp('6c3860 a45c88 d48cac f0b8c8 fce0e4 fffaf8')
B_CAND = ramp('5c3418 985c28 d09440 f0c86c fcecac fffef0')
SHOE = ramp('14142c 28305c 485c94 88a0c8 e0ecf8')
TEALB = ramp('1c4c58 2c7c84 54b0ac a4e0d0 f0fff8')
CLOTH = ramp('741828 b42c38 e0504c f89078 ffd4bc')
FRUIT = ramp('8c3c78 c868a0 f0a0c0 fce0e8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def cane(c, p, q, hook=1): c.put(line([p, q], 3.6), SHOE, 1.4); a = np.arctan2(q[1] - p[1], q[0] - p[0]); c.put(ell(p[0], p[1], 5, 5), GOLDG, 2.2); c.put(line([(q[0] - 4 * np.cos(a), q[1] - 4 * np.sin(a)), q], 3.8), PALE, 1.2)
def ring_of(c, x, y, r, col='fcfce8', w=1.6): c.flat(line([(x - r, y), (x - r * .4, y - 3)], w), col); c.flat(line([(x + r, y), (x + r * .4, y - 3)], w), col)


@icon('cheapfloor_cane')
def f(c):
    c.bg(B_HALL, 24, 34, 40, 1.2, seed=2101); c.flat(blob((-4, 40), (52, 40), (52, 54), (-4, 54)), '2c5c68'); cane(c, (13, 9), (30, 39)); [c.flat(line(p, 2), 'fcfce8') for p in (((36, 37), (42, 34)), ((23, 41), (17, 40)), ((37, 42), (43, 43)))]


@icon('cheapfloor_cane', 1)
def f(c):
    c.bg(B_HALL, 24, 34, 40, 1.4, rays=7, seed=2102); c.flat(blob((-4, 40), (52, 40), (52, 54), (-4, 54)), '2c5c68'); c.flat(line([(27, 9), (15, 38)], 2.6), '94d4c4'); cane(c, (17, 8), (33, 39)); [c.flat(line(p, 2), 'fcfce8') for q in (0, -19) for p in (((37 + q, 37), (42 + q, 33)), ((38 + q, 42), (44 + q, 43)))]


@icon('cheapfloor_cane', 2)
def f(c):
    c.bg(B_HALL, 24, 24, 40, 1.5, rays=13, seed=2103)
    for r, w, col in ((18, 5, 'fce08c'), (18, 2, 'ffffff')): t = np.linspace(-.6, 4.4, 26); c.flat(line([(24 + r * np.cos(a), 24 + r * np.sin(a)) for a in t], w), col)
    cane(c, (12, 13), (37, 36)); c.flat(poly((38, 7), (44, 16), (33, 15)), 'fce08c')


@icon('cheapfloor_shoes')
def f(c):
    c.bg(B_ROSE, 26, 30, 42, 1.3, rays=9, seed=2104); c.put(blob((3, 36), (14, 33), (24, 34), (34, 40), (34, 45), (3, 45)), TEALB, 3); c.put(rect(3, 27, 13, 38, 2), TEALB, 2.4)
    with at(27, 22, 24): c.put(blob((-18, 2), (-6, 0), (6, 2), (17, 8), (17, 12), (-18, 12)), SHOE, 3.4); c.put(rect(-19, -14, -6, 5, 3), SHOE, 3); c.flat(line([(-6, 3), (0, 1.6)], 1.6), 'f0f4fc'); c.flat(line([(-4, 6), (3, 4)], 1.6), 'f0f4fc')
    [c.flat(line(p, 2), 'ffffff') for p in (((40, 27), (46, 24)), ((39, 33), (46, 34)))]


@icon('cheapfloor_punch')
def f(c):
    c.bg(B_NIGHT, 24, 16, 42, 1.2, seed=2105); c.put(rect(18, 38, 30, 45, 2), SILV, 2); c.put(blob((4, 20), (44, 20), (40, 34), (30, 41), (18, 41), (8, 34)), SILV, 5); c.put(ell(24, 20, 20.4, 5.6), FRUIT, 2); [c.put(ell(x, y, 3.6, 3.2), m, 1.6) for x, y, m in ((15, 18, GOLDG), (25, 21, B_CAND), (33, 18, TEALB))]; c.put(line([(34, 17), (42, 3)], 3), GOLDG, 1.2); c.flat(line([(10, 27), (14, 35)], 2), 'ffffff')


@icon('cheapfloor_waltz')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.3, seed=2106)
    for r, a0, col, w in ((17, .4, '9c4c84', 5), (17, .4, 'fff4f8', 2.6)): t = np.linspace(a0, a0 + 5.2, 30); c.flat(line([(24 + (r - 1.9 * q) * np.cos(q), 25 + (r - 1.9 * q) * np.sin(q)) for q in t], w), col)
    for x, y, a in ((11, 34, -30), (34, 32, 20), (24, 12, 100)):
        with at(x, y, a): c.put(ell(0, 0, 3.8, 6.4), SHOE, 2); c.put(ell(0, 9.4, 2.8, 2.6), SHOE, 1.2)


@icon('gallery_fan')
def f(c):
    c.bg(B_NIGHT, 24, 40, 44, 1.3, seed=2107)
    for i in range(7): a, b = np.radians(200 + 20 * i), np.radians(220 + 20 * i); c.put(poly((24, 41), (24 + 32 * np.cos(a), 41 + 34 * np.sin(a)), (24 + 32 * np.cos(b), 41 + 34 * np.sin(b))), (PALE, TEALB)[i % 2], 2.2)
    for i in range(8): a = np.radians(200 + 20 * i); c.flat(line([(24, 41), (24 + 17 * np.cos(a), 41 + 18 * np.sin(a))], 1.6), 'e0ac40')
    c.put(ell(24, 41, 3.6, 3.6), GOLDG, 1.6)


@icon('gallery_bid')
def f(c):
    c.bg(B_CAND, 24, 16, 42, 1.4, rays=11, seed=2108); c.put(line([(24, 27), (24, 50)], 5), GOLDG, 1.6); c.put(rect(8, 4, 40, 31, 3), PLUMI, 2); c.flat(rect(11, 7, 37, 28, 2), 'fffaf0'); c.flat(poly((24, 9), (33, 18), (15, 18)), '6c3c98'); c.flat(rect(20.6, 17, 27.4, 26, 0), '6c3c98')
    c.put(blob((15, 38), (22, 35), (32, 37), (33, 45), (17, 46)), SHOE, 3)


@icon('gallery_canape')
def f(c):
    c.bg(B_HALL, 24, 18, 42, 1.2, seed=2109); c.put(ell(24, 37, 22, 7), SILV, 3); c.flat(ell(24, 35.6, 17, 4), 'dce8f4')
    for x, y, m in ((12, 31, GOLDG), (36, 31, GOLDG), (24, 33, GOLDG)): c.put(rect(x - 6.4, y - 4, x + 6.4, y + 4, 2), m, 2); c.put(ell(x, y - 5, 6.4, 2.6), FRUIT if x == 24 else PALE, 1.4); c.flat(line([(x, y - 6), (x, y - 20)], 1.4), '6c4428'); c.put(ell(x, y - 13, 4, 4.4), TEALB if x == 24 else ramp('34441c 5c7428 94a840 ccd878 f4f8c0'), 2)


@icon('gallery_sash')
def f(c):
    c.bg(B_CAND, 24, 20, 42, 1.2, seed=2110); c.put(blob((23, 24), (14, 34), (8, 46), (17, 48), (24, 34)), CLOTH, 2.4); c.put(blob((25, 24), (33, 33), (41, 43), (33, 48), (26, 35)), CLOTH, 2.4)
    for s in (-1, 1): c.put(blob((24, 20), (24 + 9 * s, 9), (24 + 20 * s, 9), (24 + 20 * s, 24), (24 + 10 * s, 27)), CLOTH, 4); c.flat(line([(24 + 5 * s, 19), (24 + 14 * s, 16)], 1.8), 'b42c38')
    c.put(ell(24, 20, 5.4, 6), CLOTH, 2.4)


@icon('gallery_chandelier')
def f(c):
    c.bg(B_NIGHT, 24, 26, 40, 1.5, rays=13, seed=2111)
    with at(24, 24, 12):
        [c.flat(line([(x, -24), (x * .6, -14)], 2), 'd4b4e8') for x in (-9, 0, 9)]; c.put(line([(0, -16), (0, 4)], 4), GOLDG, 1.6); c.put(line([(-18, 0), (-13, 8), (0, 10), (13, 8), (18, 0)], 4), GOLDG, 1.6); c.put(ell(0, 9, 6, 5.4), GOLDG, 2.6)
        for x, y in ((-18, 0), (-7, 5), (7, 5), (18, 0)): c.flat(rect(x - 2, y - 9, x + 2, y, 0), 'fffaf0'); c.flat(ell(x, y - 12.4, 2.6, 4.4), 'fcb040'); c.flat(ell(x, y - 11.6, 1.4, 2.6), 'fffce0')
        c.put(ell(0, 18, 2.4, 3.8), SILV, 1.4)

PAINT = OWN                                                                     # what skillicons.py asks for
