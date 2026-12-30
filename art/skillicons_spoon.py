"""Icons from behind the stove: spoons, pepper, matches, and a light in somebody's pocket."""
import numpy as np
from skillicons_bill import *

OWN = {}
PAINT = OWN                                                                     # what skills.py asks for
B_HARB = ramp('0e1230 1c2850 34508c 6484bc a4c4e4 e4f4ff')
B_LAMP = ramp('341c14 7c3c1c cc7c2c f8b850 ffe498 fffbe0')
B_SOOT = ramp('14142c 2c2c50 505080 8484b0 bcbcdc f0f0ff')
B_MOSS = ramp('143028 24584c 4c8c70 8cc49c c8ecc0 f8fff0')
TIN = ramp('343c58 6c7894 a4b0c8 dce4f0 ffffff')
MATCH = ramp('6c4830 b08858 e4c090 fce8c4')
HEAD = ramp('7c3410 c86420 f4983c fcd088')
FLAME = ramp('d86418 f89830 ffcc54 fff0a0 fffff0')
SOUP = ramp('8c4818 d08030 f4b450 fce49c')
ROPE = ramp('5c4428 9c7c4c d8b87c fce8b8')
LEAF = ramp('1c4030 34704c 5ca858 a4dc84 e4fcc0')
CARD = ramp('4c3c40 8c7464 c4a88c f0dcc0')
BOX = ramp('1c2c58 34548c 6488c0 a8c8ec')
GOLD = ramp('6c4014 b07c24 ecb840 fce488 fffcd8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def spoon(c, x, y, a, k=1.):
    """A teaspoon, its bowl at x, y, the handle leads away along a (degrees)."""
    t = np.radians(a); d = np.array([np.cos(t), np.sin(t)]); n = np.array([-d[1], d[0]]); o = np.array([x, y], float); q = lambda u, v: tuple(o + d * u * k + n * v * k); c.put(line([q(7, 0), q(36, 0)], 4.4 * k), TIN, 1.6); c.put(line([q(31, 0), q(38, 0)], 6.4 * k), TIN, 2)
    e = np.linspace(0, 6.283, 25)[:-1]; c.put(poly(*[q(11 * np.cos(i), 8 * np.sin(i)) for i in e]), TIN, 3); c.flat(poly(*[q(7.6 * np.cos(i) - .6, 5 * np.sin(i)) for i in e]), '7c88a4'); c.flat(poly(*[q(5 * np.cos(i) - 1.8, 2.8 * np.sin(i) + .8) for i in e]), 'c4d0e0')


def flame(c, x, y, k=1.):
    c.put(blob((x, y - 17 * k), (x + 5 * k, y - 8 * k), (x + 8 * k, y), (x + 4 * k, y + 7 * k), (x - 4 * k, y + 7 * k), (x - 8 * k, y), (x - 4 * k, y - 7 * k)), FLAME, 3); c.flat(blob((x, y - 7 * k), (x + 3.4 * k, y + 1 * k), (x, y + 5.6 * k), (x - 3.4 * k, y + 1 * k)), 'fffbd8')


def match(c, a, b, w=3.4):
    a, b = np.array(a, float), np.array(b, float); c.put(line([tuple(a), tuple(b)], w), MATCH, 1.2); d = (b - a) / np.hypot(*(b - a)); e = np.linspace(0, 6.283, 17)[:-1]; n = np.array([-d[1], d[0]]); c.put(poly(*[tuple(b + d * (w * 1.3 * np.cos(i)) + n * w * .95 * np.sin(i)) for i in e]), HEAD, 1.6)


@icon('sootport_oar')
def f(c):
    c.bg(B_HARB, 14, 34, 42, 1.4, rays=11, seed=4201); spoon(c, 15, 34, -48, 1.05); [c.flat(ell(x, y, r, r * 1.2), 'f4b450') for x, y, r in ((5, 24, 2.4), (24, 43, 2.8), (31, 36, 1.8), (6, 45, 2))]; c.put(blob((2, 46), (14, 41), (30, 45), (30, 52), (2, 52)), SOUP, 2)


@icon('sootport_oar', 1)
def f(c):
    c.bg(B_LAMP, 26, 24, 44, 1.8, rays=14, seed=4202); a = np.linspace(-2.6, .3, 15); c.put(poly(*[(24 + 22 * np.cos(t), 27 + 20 * np.sin(t)) for t in a], *[(24 + 14 * np.cos(t), 27 + 13 * np.sin(t)) for t in a[::-1]]), SOUP, 2); spoon(c, 36, 30, 158, 1.12); [c.flat(ell(x, y, r, r), 'fff0c0') for x, y, r in ((44, 14, 2.4), (45, 41, 2), (36, 43, 1.6))]


@icon('sootport_knot')
def f(c):
    c.bg(B_HARB, 24, 22, 42, 1.4, rays=10, seed=4203); match(c, (24, 52), (24, 6), 6); [c.put(line([(9, y + 3), (39, y - 3)], 6.4), ROPE, 2) for y in (24, 31, 38)]; c.put(blob((14, 27), (24, 23), (35, 27), (34, 36), (24, 40), (14, 36)), ROPE, 4); c.put(line([(17, 35), (31, 27)], 4.4), ROPE, 1.4); c.put(line([(30, 37), (39, 44), (47, 42)], 5), ROPE, 1.6)


@icon('sootport_soup')
def f(c):
    c.bg(B_LAMP, 24, 14, 42, 1.3, seed=4204); c.put(poly((10, 19), (38, 19), (34, 45), (14, 45)), TIN, 4); [c.flat(ell(13.4 + 4.6 * i + .6 * (j % 2), 28 + 5 * j, 1.2, 1.2), '64708c') for j in range(3) for i in range(5)]; c.put(ell(24, 19.4, 15.4, 5.4), TIN, 1.6); c.put(ell(24, 19.6, 12.4, 3.8), SOUP, 1.2); c.put(line([(12, 44), (36, 44)], 3), GOLD, 1); [c.flat(line([(x, 13), (x + 3, 9), (x, 5), (x + 3, 1)], 2.2), 'fff8e4') for x in (15, 23, 31)]


@icon('sootport_pepper')
def f(c):
    c.bg(B_SOOT, 28, 22, 42, 1.4, seed=4205); [c.put(ell(x, y, r, r * .86), ramp('303048 5c5c78 9494ac d4d4e0'), 3.4) for x, y, r in ((38, 16, 9), (36, 32, 10), (24, 38, 9), (15, 28, 8.4), (22, 15, 9), (27, 26, 11))]; r = np.random.default_rng(4); [c.flat(ell(x, y, q, q), '1c1c34') for x, y, q in zip(r.uniform(6, 45, 22), r.uniform(6, 45, 22), r.uniform(.8, 1.7, 22))]


@icon('sootport_leaf')
def f(c):
    c.bg(B_HARB, 32, 20, 42, 1.4, rays=9, seed=4206); match(c, (14, 50), (14, 5), 3.4); c.put(blob((16, 8), (34, 9), (45, 22), (40, 36), (24, 42), (16, 41), (22, 26)), LEAF, 4); c.flat(line([(17, 9), (30, 21), (25, 40)], 1.6), '24543c'); [c.flat(line([a, b], 1.2), '24543c') for a, b in (((25, 16), (37, 14)), ((30, 22), (42, 24)), ((29, 30), (38, 34)))]; c.flat(line([(2, 14), (9, 14)], 1.8), 'e4f4ff'); c.flat(line([(0, 26), (8, 26)], 1.8), 'e4f4ff'); c.flat(line([(3, 37), (9, 37)], 1.8), 'e4f4ff')


@icon('match_strike')
def f(c):
    c.bg(B_LAMP, 32, 16, 44, 1.8, rays=14, seed=4207); match(c, (6, 47), (29, 22), 5); flame(c, 32, 17, 1.35); [c.flat(line([a, b], 1.8), 'fffbe0') for a, b in (((44, 26), (48, 29)), ((17, 12), (12, 9)), ((42, 6), (45, 2)))]


@icon('match_cup')
def f(c):
    c.bg(B_MOSS, 24, 28, 42, 1.4, seed=4208); [c.put(ell(33 - 4.4 * abs(i - 1.5) ** 1.3 * .4 + 2 * i, 4 + 4.4 * i, 2.2, 2.6), GOLD, .8) for i in range(4)]; c.put(ell(23, 31, 14.4, 14), TIN, 5); [c.flat(ell(12.6 + 5.2 * i + 2.6 * (j % 2), 24.5 + 5 * j, 1.3, 1.3), '343c58') for j in range(4) for i in range(5) if np.hypot(12.6 + 5.2 * i + 2.6 * (j % 2) - 23, 24.5 + 5 * j - 31) < 11.6]; c.put(line([(8.6, 31), (37.4, 31)], 2.4), GOLD, .8); c.put(line([(33, 19), (37, 21)], 3.4), TIN, 1); [c.flat(line([(x, 13), (x - 3, 9), (x, 5)], 2), 'f8fff0') for x in (12, 20)]


@icon('match_box')
def f(c):
    c.bg(B_LAMP, 24, 18, 44, 1.8, rays=16, seed=4209); [flame(c, x, y, k) for x, y, k in ((10, 19, 1.), (38, 19, 1.), (24, 15, 1.4))]; [match(c, (x0, 36), (x1, 20), 3) for x0, x1 in ((14, 10), (19, 18), (29, 30), (34, 38))]; c.put(poly((4, 30), (44, 30), (41, 46), (7, 46)), BOX, 3); c.put(poly((4, 27), (44, 27), (44, 32), (4, 32)), CARD, 1.4); c.put(ell(24, 39, 8, 4.6), ramp('b07c24 ecb840 fce488'), 1); c.flat(ell(24, 39, 3, 2.6), 'c86420')


@icon('match_lit')
def f(c):
    c.bg(B_SOOT, 24, 24, 30, .8, seed=4210); [c.flat(rect(x, y, x + 11, y + 7, 0), '1c1c38') for x, y in ((-3, 2), (10, 0), (38, 2), (-6, 41), (8, 43), (26, 43), (40, 41), (-4, 20), (42, 22))]; c.flat(ell(24, 24, 18, 19), 'a86428'); c.flat(ell(24, 24, 15.4, 16.4), 'dc9438'); c.put(rect(12, 10, 36, 38, 1), CARD, 2.4); c.flat(rect(15, 13, 33, 35, 0), 'fcd468'); c.flat(rect(17, 15, 27, 27, 0), 'fff4c0'); c.flat(line([(24, 13), (24, 35)], 2), '8c7464'); c.flat(line([(15, 24), (33, 24)], 2), '8c7464'); c.put(rect(9, 37, 39, 42, 1), CARD, 1.4)


@icon('match_ember')
def f(c):
    c.bg(B_HARB, 24, 18, 42, 1.5, rays=11, seed=4211); flame(c, 24, 22, 1.5); [c.flat(ell(x, 23, 1.5, 2.4), '5c1c10') for x in (20.6, 27.4)]; c.flat(line([(22.4, 28), (25.6, 28)], 1.4), '5c1c10'); c.put(blob((8, 32), (40, 32), (38, 44), (31, 48), (17, 48), (10, 44)), ramp('5c3c28 9c6c40 d8a468 f8d8a0'), 3); c.flat(line([(12, 36), (36, 36)], 1.4), 'fcecc0'); c.put(ell(24, 40, 2.6, 2.6), GOLD, 1); c.put(line([(9, 33), (3, 22), (10, 12)], 2), ROPE, .8)
