"""Icons from the sewing basket: buttons, tea, pins and ribbons."""
import numpy as np
from skillicons_rusk import *

OWN = {}
B_ROSE = ramp('2c1430 64305c a85c84 e098a8 fcd4c8 fff8f0')
B_TEAL = ramp('0c2430 18505c 34888c 7cc8bc c4f0dc f8fff8')
B_PLUM2 = ramp('1c1034 40246c 7448a4 ac84d0 dcc4f0 fcf4ff')
PLUM = ramp('34184c 5c307c 8c58b0 c094dc f0d8fc')
TEAL = ramp('0c4450 18747c 34b0a8 90ecd4 e0fff4')
LACE = ramp('9c98bc d0d0e8 f4f4fc ffffff')
STEEL = ramp('343c58 6c7894 a4b0c8 dce4f0 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('pins_button')
def f(c):
    c.bg(B_ROSE, 30, 22, 42, 1.6, rays=12, seed=4501); [c.flat(line([a, b], w), 'fff8f0') for a, b, w in (((-2, 44), (13, 33), 2.4), ((-2, 34), (9, 26), 1.8), ((8, 49), (20, 40), 1.8))]; c.put(e_(29, 22, 17, 15, -.4), LACE, 5); c.flat(e_(29, 22, 11.6, 10, -.4), 'c4c4e0'); c.put(e_(29, 22, 10.4, 8.8, -.4), LACE, 2); [c.flat(ell(29 + a, 22 + b, 2, 2), '343050') for a, b in ((-3, -4), (4, -2), (-4, 3), (3, 5))]; c.put(line([(26, 18), (24, 7), (30, 1)], 1.6), TEAL, .6)


@icon('pins_tea')
def f(c):
    c.bg(B_TEAL, 24, 14, 42, 1.3, seed=4502); c.put(ell(24, 41, 20, 6), GOLD, 3); c.flat(ell(24, 40.4, 15, 3.6), 'b07c24'); [c.flat(ell(x, 40.6, 1.7, .9), '4c2c10') for x in (10, 38)]; c.put(poly((13, 17), (35, 17), (32, 39), (16, 39)), STEEL, 4); [c.flat(ell(16.6 + 4.6 * i + .9 * (j % 2), 25 + 4.6 * j, 1.1, 1.1), '64708c') for j in range(3) for i in range(4)]; c.put(line([(34, 21), (42, 22), (41, 32), (33, 33)], 3), STEEL, 1.2); c.put(ell(24, 17, 12, 4), STEEL, 1.4); c.put(ell(24, 17.4, 9.4, 2.6), ramp('7c3c14 b8702c e4a04c'), 1); [c.flat(line([(x, 12), (x + 3, 8), (x, 4), (x + 3, 0)], 2), 'f8fff8') for x in (18, 27)]


@icon('pins_cushion')
def f(c):
    c.bg(B_PLUM2, 24, 30, 44, 1.7, rays=15, seed=4503)
    for a, l, m in ((-150, 25, GOLD), (-122, 29, TEAL), (-90, 31, LACE), (-58, 29, GOLD), (-30, 25, TEAL)): t = np.radians(a); p, q = (24 + 9 * np.cos(t), 33 + 6 * np.sin(t)), (24 + l * np.cos(t), 33 + l * np.sin(t)); c.put(line([p, q], 2.4), STEEL, .8); c.put(ell(*q, 3.6, 3.6), m, 1.6)
    c.put(ell(24, 36, 18, 11), PLUM, 7); [c.flat(line([(24, 26), (24 + d, 35), (24 + d * 1.2, 46)], 1.4), 'fce488') for d in (-10, 0, 10)]


@icon('pins_thimble')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, rays=10, seed=4504); c.put(poly((9, 9), (17, 6), (24, 15), (31, 6), (39, 9), (36, 21), (39, 43), (9, 43), (12, 21)), STEEL, 5); [c.flat(ell(13.6 + 4.2 * i + 2.1 * (j % 2), 21 + 4.4 * j, 1.1, 1.1), '5c6884') for j in range(5) for i in range(6 - j % 2) if abs(13.6 + 4.2 * i + 2.1 * (j % 2) - 24) > 1]; c.flat(line([(24, 16), (24, 42)], 1.6), '343c58'); c.put(rect(8, 41, 40, 46, 1), GOLD, 1.4); [c.put(ell(27, y, 1.8, 1.8), GOLD, .8) for y in (23, 30, 37)]; c.put(line([(16, 7), (24, 16), (32, 7)], 2.6), GOLD, 1)


@icon('pins_curtain')
def f(c):
    c.bg(B_ROSE, 24, 20, 42, 1.4, seed=4505); c.put(poly((-2, -2), (13, -2), (10, 14), (4, 28), (-2, 34)), PLUM, 3); c.put(poly((50, -2), (35, -2), (38, 14), (44, 28), (50, 34)), PLUM, 3); c.put(blob((30, 44), (31, 30), (27, 22), (17, 21), (13, 26), (19, 30), (23, 34), (23, 45)), ramp('242c60 3c4c8c 6c80bc a8b8e0'), 3); c.put(ell(12, 30, 6, 5.6), ramp('5c3430 98604c cc9470 ecc4a0'), 2.4); c.put(blob((8, 27), (13, 23), (19, 26), (18, 30), (13, 27)), ramp('341c24 5c3430 8c5848'), 1); c.put(line([(20, 27), (12, 39), (6, 41)], 3), ramp('242c60 3c4c8c 6c80bc a8b8e0'), 1); c.put(poly((2, 39), (10, 43), (8, 47), (0, 43)), ramp('1c1430 342850 6c5c94'), 1); c.flat(line([(2, 46.6), (46, 46.6)], 2), 'fcd4c8')


def ruler(c, a, b, w=9):
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); q = lambda u, v: tuple(a + d * u + n * v); L = np.hypot(*(b - a)); c.put(poly(q(0, -w / 2), q(L, -w / 2), q(L, w / 2), q(0, w / 2)), MATCH, 2); [c.flat(line([q(u, w / 2 - .6), q(u, w / 2 - (4.4 if i % 2 else 2.6))], 1.1), '5c3820') for i, u in enumerate(np.arange(3, L - 1, 3.4))]


@icon('ribbons_ruler')
def f(c): c.bg(B_ROSE, 24, 24, 40, 1.3, seed=4506); ruler(c, (3, 42), (44, 9), 12); [c.flat(line([p, q], 1.8), 'fff8f0') for p, q in (((6, 24), (16, 15)), ((12, 14), (18, 8)))]


@icon('ribbons_ruler', 1)
def f(c):
    c.bg(B_TEAL, 15, 34, 44, 1.8, rays=15, seed=4507); c.put(ell(15, 34, 12, 12), GOLD, 3); c.put(ell(15, 34, 8, 8), LACE, 2); c.put(ell(15, 34, 4, 4), PLUM, 1.4); ruler(c, (17, 32), (49, 3), 11); [c.flat(line([p, q], 2), 'f8fff8') for p, q in (((4, 19), (0, 14)), ((15, 17), (14, 11)), ((2, 47), (-1, 50)), ((29, 41), (35, 44)))]


@icon('ribbons_loop')
def f(c):
    c.bg(B_PLUM2, 24, 22, 42, 1.4, rays=10, seed=4508); [c.put(poly((24 + s * 2, 25), (24 + s * 9, 33), (24 + s * 15, 47), (24 + s * 7, 44), (24 + s * 2, 47)), TEAL, 2) for s in (-1, 1)]; [c.put(blob((24 + s * 2, 20), (24 + s * 10, 9), (24 + s * 21, 9), (24 + s * 22, 23), (24 + s * 14, 30), (24 + s * 4, 26)), TEAL, 4) for s in (-1, 1)]; [c.flat(blob((24 + s * 8, 20), (24 + s * 13, 15), (24 + s * 17, 17), (24 + s * 15, 23)), '0c4450') for s in (-1, 1)]; c.put(rect(18.4, 16, 29.6, 28, 2), TEAL, 3); c.flat(line([(1, 20), (-2, 20)], 2), 'fcf4ff')


@icon('ribbons_lace')
def f(c):
    c.bg(B_ROSE, 24, 20, 42, 1.4, rays=9, seed=4509)
    for a, b in (((8, 15), (24, 5)), ((24, 5), (40, 15)), ((40, 15), (36, 38)), ((36, 38), (23, 45)), ((23, 45), (9, 37)), ((9, 37), (8, 15))): [c.put(ell(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 3.6, 3.6), LACE, 1.4) for t in np.linspace(0, 1, 5)]; [c.flat(ell(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 1.2, 1.2), 'a85c84') for t in np.linspace(0, 1, 5)]
    c.put(poly((10, 16), (24, 8), (38, 16), (34, 36), (23, 42), (12, 35)), LACE, 4); c.flat(line([(24, 10), (23, 26), (13, 34)], 1.4), 'c4c4e0'); c.flat(line([(23, 26), (33, 34)], 1.4), 'c4c4e0'); c.put(ell(30, 19, 2.6, 2.6), PLUM, 1); c.put(ell(30, 19, 1, 1), GOLD, .5)


@icon('ribbons_shears')
def f(c):
    c.bg(B_PLUM2, 30, 14, 44, 1.6, rays=13, seed=4510)
    for s in (-1, 1):
        d = np.array([np.cos(-.86 - .34 * s), np.sin(-.86 - .34 * s)]); n = np.array([-d[1], d[0]]) * s * -1; o = np.array([18., 31.]); q = lambda u, v: tuple(o + d * u + n * v); c.put(poly(q(-2, -2), q(8, -5), q(36, -3), q(40, 2), *[q(36 - 3.4 * i, 2 if i % 2 else 5.4) for i in range(10)], q(0, 3)), STEEL, 2.4)
    for x, y in ((8, 36), (17, 42)): t = np.linspace(0, 6.283, 25); c.put(poly(*[(x + 7.4 * np.cos(i), y + 6.4 * np.sin(i)) for i in t], *[(x + 3.6 * np.cos(i), y + 2.9 * np.sin(i)) for i in t[::-1]]), TEAL, 2)
    c.put(ell(18, 31, 3.2, 3.2), GOLD, 1.4)


@icon('ribbons_bow')
def f(c):
    c.bg(B_ROSE, 18, 14, 42, 1.4, seed=4511); V = ramp('1c1034 342058 5c3c8c 8c68bc c4a4e4'); c.put(blob((14, 9), (24, 7), (35, 10), (44, 24), (48, 36), (47, 46), (38, 42), (31, 47), (23, 41), (14, 46), (5, 40), (8, 24)), V, 5); [c.flat(line(p, 1.8), '1c1034') for p in ([(20, 14), (17, 28), (15, 43)], [(27, 14), (29, 28), (31, 44)], [(33, 15), (39, 28), (46, 42)])]; c.put(line([(12, 11), (20, 14), (30, 14), (37, 11)], 5), LACE, 2); c.put(ell(24, 14, 3.4, 3.4), GOLD, 1.4)
