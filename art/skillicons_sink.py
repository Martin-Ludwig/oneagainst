"""Icons from the grey sea: foam, plates, a brush, and the water that turns."""
import numpy as np
from skillicons_spoon import *

OWN = {}


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


B_SEA = ramp('141c3c 2c4470 5478a8 94b8d8 d0e8f8 f8fcff')
B_LEM = ramp('3c2c14 8c6420 d0a030 f4d060 fcf0a8 fffce8')
B_DEEP = ramp('0c1c30 14405c 24708c 58a8b8 a8dcdc f0fff8')
B_RUST = ramp('241824 543034 94503c d08850 f4c48c fff0d0')
FOAM = ramp('8c9cc8 bccce8 e4f0fc ffffff')
CHINA = ramp('7c8cb0 b4c4dc e4ecf8 ffffff')
BLUE = ramp('243c7c 4468b0 7ca0dc')
WATER = ramp('2c5c98 4c8cc8 88c4e8 d0f0fc ffffff')
BRIS = ramp('1c4868 3080a8 64b8d4 b0e8f4')
e_ = lambda x, y, a, b, r=0.: poly(*[(x + a * np.cos(t) * np.cos(r) - b * np.sin(t) * np.sin(r), y + a * np.cos(t) * np.sin(r) + b * np.sin(t) * np.cos(r)) for t in np.linspace(0, 6.283, 33)[:-1]])


def foam(c, L):
    for x, y, r in L: c.put(ell(x, y, r, r), FOAM, r * .5)


def brush(c, x, y, a, k=1., more=0):
    """A brush: the head at x, y with its bristles down, the handle leads away along a."""
    t = np.radians(a); d = np.array([np.cos(t), np.sin(t)]); n = np.array([-d[1], d[0]]) * np.sign(d[0]); o = np.array([x, y], float); q = lambda u, v: tuple(o + d * u * k + n * v * k)
    c.put(line([q(10, -2), q(38, -3)], 5 * k), MATCH, 1.6); c.put(poly(q(-14, 0), q(13, 0), q(15, 11), q(-16, 11)), BRIS, 2); [c.flat(line([q(u, 2), q(u * 1.12, 11)], 1.2), '1c4868') for u in (-10, -5, 0, 5, 10)]; c.put(poly(q(-15, -6), q(14, -6), q(14, 1.4), q(-15, 1.4)), MATCH, 2.4)


@icon('plates_grease')
def f(c):
    c.bg(B_LEM, 20, 40, 42, 1.4, seed=4301); c.put(blob((3, 47), (8, 41), (12, 27), (17, 27), (18, 40), (34, 42), (45, 47), (45, 53), (3, 53)), SOUP, 3); c.put(e_(37, 9, 8, 6, .5), CHINA, 2); c.flat(e_(37.6, 9, 4.4, 2.8, .5), 'd4a040'); c.put(poly((10, 24), (17, 12), (29, 9), (40, 15), (37, 28), (24, 31)), CHINA, 4); c.put(line([(12, 23), (19, 14), (29, 11), (39, 16)], 3), BLUE, 1); c.put(poly((8, 28), (10, 21), (20, 18), (20, 26)), CHINA, 2); c.flat(ell(13, 25.6, 3, 2), 'f4b450')


@icon('plates_bath')
def f(c):
    c.bg(B_SEA, 24, 16, 42, 1.3, seed=4302); c.put(poly((5, 26), (43, 26), (36, 45), (12, 45)), CHINA, 5); c.put(line([(9.6, 36), (38.4, 36)], 3), BLUE, 1); foam(c, ((10, 23, 6), (38, 23, 6), (18, 18, 7), (30, 17, 7), (24, 10, 7), (14, 26, 5), (24, 24, 7.4), (33, 26, 5.4))); [c.put(ell(x, y, r, r), WATER, 1.6) for x, y, r in ((41, 9, 3), (8, 10, 2.4), (36, 4, 2))]


@icon('plates_wave')
def f(c):
    c.bg(B_SEA, 34, 14, 42, 1.4, rays=9, seed=4303); c.put(blob((-2, 52), (0, 26), (10, 9), (26, 3), (40, 9), (43, 20), (36, 26), (35, 17), (27, 15), (22, 24), (26, 36), (48, 42), (52, 52)), WATER, 6); foam(c, ((40, 11, 4.6), (43, 18, 4), (37, 25, 3.6), (32, 6, 4.4), (22, 4, 4)))
    for x, y, a in ((13, 27, .9), (25, 41, .2), (9, 42, -.4)): c.put(e_(x, y, 8.4, 4.6, a), CHINA, 1.6); c.flat(e_(x, y, 5, 2.4, a), '7ca0dc'); c.flat(e_(x, y, 3.8, 1.6, a), 'e4ecf8')


@icon('plates_foam')
def f(c):
    c.bg(B_DEEP, 24, 20, 42, 1.4, rays=10, seed=4304); foam(c, ((8, 12, 5), (40, 12, 5), (7, 21, 6), (41, 21, 6), (13, 8, 4.4), (35, 8, 4.4))); c.put(poly((17, 20), (31, 20), (33, 42), (15, 42)), ramp('343c58 6c7894 a4b0c8'), 4); c.flat(ell(24, 21, 8, 3), '14203c'); foam(c, ((10, 30, 7), (38, 30, 7), (15, 37, 6.4), (33, 37, 6.4), (24, 36, 7.4), (24, 44, 7), (12, 44, 6), (36, 44, 6)))


@icon('plates_saucer')
def f(c):
    c.bg(B_LEM, 28, 22, 42, 1.6, rays=12, seed=4305); [c.flat(line([a, b], w), 'fffce8') for a, b, w in (((-2, 40), (14, 33), 2.6), ((0, 31), (12, 26), 1.8), ((8, 47), (22, 39), 1.8))]; c.put(e_(29, 22, 19, 9.6, -.42), CHINA, 3); c.put(e_(29, 21.4, 15.4, 7, -.42), BLUE, 1); c.put(e_(29, 21.2, 13, 5.6, -.42), CHINA, 1.4); c.flat(e_(29, 21, 6.6, 2.6, -.42), 'a4b4d0'); c.flat(e_(28.6, 20.6, 5, 1.7, -.42), 'f4f8ff')


@icon('whirl_hose')
def f(c): c.bg(B_DEEP, 20, 34, 40, 1.4, seed=4306); brush(c, 19, 27, -32, .95); foam(c, ((8, 42, 5), (16, 44, 4.6), (25, 43, 5), (33, 42, 3.4)))


@icon('whirl_hose', 1)
def f(c): c.bg(B_SEA, 28, 34, 44, 1.6, rays=11, seed=4307); brush(c, 29, 25, 212, .95); foam(c, ((8, 41, 6), (17, 37, 6), (27, 42, 7), (37, 39, 6), (43, 43, 5), (15, 46, 5), (35, 30, 3.6), (42, 28, 3)))


@icon('whirl_hose', 2)
def f(c):
    c.bg(B_LEM, 20, 24, 44, 1.6, rays=13, seed=4308); c.put(blob((-3, 12), (16, 9), (32, 14), (46, 9), (42, 20), (50, 26), (41, 30), (45, 41), (30, 35), (14, 39), (-3, 37)), WATER, 6); [c.flat(line([a, m, b], 2), 'f8fcff') for a, m, b in (((-2, 19), (16, 17), (35, 21)), ((-2, 28), (14, 29), (33, 27)))]; [c.put(ell(x, y, r, r * 1.1), WATER, 1.4) for x, y, r in ((40, 3, 2.6), (46, 35, 2.6), (32, 43, 3), (28, 5, 2))]


@icon('whirl_rust')
def f(c):
    c.bg(B_SEA, 24, 24, 38, .9, seed=4309); c.put(rect(3, 5, 45, 43, 3), TIN, 3); [c.flat(line([(x, 8), (x - 3, 40)], 1), 'c4ccdc') for x in (12, 36, 41)]; [c.put(ell(x, y, 2, 2), TIN, 1) for x, y in ((8, 10), (40, 10), (8, 38), (40, 38))]; c.put(blob((13, 17), (22, 11), (33, 15), (37, 25), (31, 35), (20, 36), (12, 28)), ramp('6c2c18 a04c20 d07c34 f0b468'), 5); c.flat(blob((19, 21), (26, 18), (31, 24), (26, 30), (19, 28)), '5c2014'); [c.flat(ell(x, y, r, r), 'b45c24') for x, y, r in ((39, 31, 2), (11, 34, 1.7), (30, 40, 1.8), (9, 22, 1.4))]


@icon('whirl_breath')
def f(c):
    c.bg(B_DEEP, 24, 14, 44, 1.4, seed=4310); c.put(e_(24, 28, 18.4, 15.4), ramp('5c3430 98604c cc9470 ecc4a0 fce4cc'), 6); c.put(blob((8, 18), (14, 9), (26, 7), (38, 11), (41, 19), (30, 15), (16, 16)), ramp('341c24 5c3430 8c5848'), 2); [c.flat(line([(x - 3, 24), (x, 26), (x + 3, 24)], 1.8), '2c141c') for x in (17, 31)]; [c.put(ell(x, 33, 6, 5.4), ramp('d08864 f4b48c fcd8b8'), 2) for x in (11.4, 36.6)]; c.put(ell(24, 35, 2.8, 2.2), ramp('6c2c2c a05048'), .8); [c.put(ell(x, y, r, r), WATER, r * .5) for x, y, r in ((41, 7, 3.4), (45, 14, 2), (6, 8, 2.6), (36, 2, 2))]


@icon('whirl_scrub')
def f(c):
    c.bg(B_DEEP, 24, 24, 40, 1.2, seed=4311)
    for j in range(3):
        a = np.linspace(0, 4.6, 26); r = 23 - 4.6 * a; b = a + j * 2.094; c.put(poly(*[(24 + (q + 2.8 - .3 * i) * np.cos(t), 24 + (q + 2.8 - .3 * i) * np.sin(t)) for i, q, t in zip(a, r, b)], *[(24 + (q - 2.8 + .3 * i) * np.cos(t), 24 + (q - 2.8 + .3 * i) * np.sin(t)) for i, q, t in list(zip(a, r, b))[::-1]]), WATER, 2)
    c.flat(ell(24, 24, 6.6, 6.6), '0c1c30'); c.flat(ell(24, 24, 3.4, 3.4), '040a18'); foam(c, ((8, 12, 3), (42, 18, 3.4), (31, 43, 3), (12, 38, 2.4)))


@icon('whirl_spin')
def f(c):
    c.bg(B_SEA, 24, 18, 42, 1.4, rays=10, seed=4312); o = lambda r0, r1: poly(*[(24 + r0 * np.cos(t), 23 + r0 * .92 * np.sin(t)) for t in np.linspace(0, 6.283, 40)], *[(24 + r1 * np.cos(t), 23 + r1 * .92 * np.sin(t)) for t in np.linspace(6.283, 0, 40)]); c.put(o(18.6, 9.4), CHINA, 4)
    for q in (.785, 2.356, 3.927, 5.498): t = np.linspace(q - .24, q + .24, 7); c.put(poly(*[(24 + 19.4 * np.cos(i), 23 + 17.8 * np.sin(i)) for i in t], *[(24 + 8.6 * np.cos(i), 23 + 7.9 * np.sin(i)) for i in t[::-1]]), ramp('8c5c14 d09c28 f4d058 fff4b4'), 2)
    c.put(blob((-2, 42), (8, 37), (18, 41), (28, 37), (38, 41), (50, 37), (50, 54), (-2, 54)), WATER, 3); foam(c, ((10, 38, 2.6), (30, 38, 2.4), (42, 39, 3)))
