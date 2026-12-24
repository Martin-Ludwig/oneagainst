"""Icons of the Earth set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


SOIL = ramp('1a1112 33221e 543a2a 7d5a3a aa8150 d6b078')


def maul(c, L=30):
    """Stone hammer, the head on the origin, the handle down."""
    c.put(line([(0, 2), (0, L)], 5.4), WOOD, 2.6)
    for y in (L * .62, L * .74, L * .86): c.flat(line([(-2.8, y), (2.8, y + 1.6)], 1.4), LEATHER[1], .4)
    box(c, 25, 16, 9, STONE)
    c.put(rect(-3.6, -8.4, 3.6, 8.4), IRON, 1.6)
    c.flat(line([(-12, -4), (-8.6, -1), (-9.4, 3)], 1, False), STONE[0], .4); c.flat(line([(11, 6), (8, 3)], 1, False), STONE[0], .4)


@icon('earth_maul', 0)
def f(c):
    c.bg(B_EARTH, 30, 14, 34, .7, seed=1)
    with at(27, 17, 32, 1.05): maul(c)


@icon('earth_maul', 1)
def f(c):
    c.bg(B_EARTH, 24, 32, 38, 1.1, rays=9, seed=2)
    c.glow(24, 40, 26, 'ffb050', .8)
    with at(24, 28, 14, 1.18, 1, 1):
        c.put(line([(0, 0), (0, -34)], 5.4), WOOD, 2.6)
        box(c, 27, 18, 9, STONE)
        c.put(rect(-3.8, -9.4, 3.8, 9.4), IRON, 1.6)
    c.put(poly((-2, 40), (6, 36), (11, 39), (18, 37), (24, 41), (31, 38), (37, 40), (42, 35), (50, 39), (50, 50), (-2, 50)), SOIL, 3, tex=.12)
    for p in ([(24, 40), (20, 44), (22, 48)], [(17, 38), (10, 42), (4, 47)], [(32, 39), (37, 43), (45, 46)], [(27, 41), (31, 45), (30, 48)]): crack(c, p, 2.6, 'ffe08a', 'ff9a3a')
    for x, y, r, s in ((4, 27, 3.4, 1), (43, 26, 4, 2), (11, 18, 2, 3), (38, 14, 1.8, 4), (8, 34, 2, 5), (41, 34, 1.8, 6)): rock(c, x, y, r, seed=s)


@icon('earth_mud')
def f(c):
    c.bg(ramp('14120f 24201a 3a3426 54503a 6f7a56 93a57a c0cfa0 e9efd0'), 24, 12, 34, .85, seed=3)
    MUD = ramp('24130f 43261a 684028 8f6038 b98a4e e2bd84'); MASK = ramp('4a3426 7c5c3c ab8450 cfac72 ecd29c fff2d0'); S = ramp('6a3028 b0664a e0a078 f8cba0 ffe8c8')
    c.put(ell(24, 21, 15, 18), MASK, 9, tex=.07)
    for s in (-1, 1): c.put(ell(24 + s * 15.4, 22, 2.6, 4), S, 2)
    c.put(blob((8, 17), (9, 8), (16, 2), (25, 1), (34, 4), (39, 10), (40, 18), (36.6, 13), (33, 15), (30.6, 10), (27, 14), (23, 9), (19, 13), (15, 11), (12, 16)), MUD, 3, gloss=.8, v=.03)
    for s in (-1, 1):
        c.put(ell(24 + s * 7, 21.4, 5.2, 4), S, 3, v=.08, out='7c5c3c'); c.flat(arc(24 + s * 7, 19.8, 3.8, 20, 160, 1.7), '3a1220', .4)
    c.flat(line([(22, 27), (24, 28.4), (26, 27)], 1.2), MASK[1], .4)
    c.flat(arc(24, 27, 7, 40, 140, 2), '4a1f1c', .4); c.flat(line([(21, 36), (27, 36)], 1.2), MASK[1], .4)
    c.put(blob((-4, 42), (6, 38), (16, 40), (24, 38.6), (33, 40), (42, 37.6), (52, 41), (52, 52), (-4, 52)), MUD, 4, gloss=1.2, v=-.06)
    for x, y, r in ((9, 41, 3), (39, 42, 3.6), (31, 45, 2)): c.put(ell(x, y, r), MUD, 2.4, gloss=.9, v=.1)
    for x, y, r in ((6, 9, 2.2), (43, 7, 2.8)): c.put(ell(x, y, r), ramp('93a57a c0cfa0 ffffff'), 2, k=.7, out='54503a')


@icon('earth_skin')
def f(c):
    c.bg(B_EARTH, 24, 24, 34, 1.3, seed=4)
    c.flat(rect(1, 1, 47, 47), '1c1614')
    c.glow(24, 24, 20, 'e9b060', .55); c.fig[:] = False
    A = ramp('211d2a 3d3a48 60606b 8a8a90 b4b2b0 e4dcc8'); B = ramp('2a1f1c 4a382e 705844 9c7d5a c5a578 eed8a8')
    c.put(poly((1, 2), (22, 1), (26, 7), (24, 14), (29, 19), (25, 24), (13, 26), (1, 23)), A, 4, sharp=True, tex=.16, seed=1)
    c.put(poly((25, 1), (47, 2), (47, 27), (35, 29), (28, 24), (32, 18), (27, 13), (29, 7)), B, 4, sharp=True, tex=.16, seed=2)
    c.put(poly((1, 26), (13, 29), (20, 27), (23, 33), (19, 38), (23, 47), (1, 47)), B, 4, sharp=True, tex=.16, seed=3)
    c.put(poly((23, 27), (27, 26.6), (35, 32), (47, 30), (47, 47), (26, 47), (22, 38), (26, 33)), A, 4, sharp=True, tex=.16, seed=4)
    for p, k in (([(6, 8), (12, 12), (10, 18)], A), ([(41, 7), (37, 14), (40, 20)], B), ([(5, 34), (11, 38), (9, 43)], B), ([(42, 36), (36, 40), (38, 44)], A)): c.flat(line(p, 1.2, False), k[1], .4)
    for p in ([(3, 3), (20, 2.6)], [(30, 3), (45, 3.6)], [(28, 29), (34, 33.6)], [(3, 28), (12, 31)]): c.flat(line(p, 1, False), 'f5e8c8', .4)


@icon('earth_slide', 0)
def f(c):
    c.bg(B_EARTH, 32, 18, 32, .65, seed=5)
    for x, y, r, s in ((15, 14, 5, 3), (34, 20, 6, 5), (18, 35, 6.6, 8)):
        for k in (-2.4, 2.4): c.flat(line([(x - 12, y - 7 + k), (x - 2, y - 1 + k)], [0, 2], False), 'a5835a', .4)
        rock(c, x, y, r, seed=s)


@icon('earth_slide', 1)
def f(c):
    c.bg(B_EARTH, 30, 24, 36, .9, seed=6)
    D = ramp('6a523c 8f7350 b9986a dcc08c')
    c.put(puff((2, 10, 8), (11, 6, 6), (3, 22, 8), (12, 30, 7), (3, 38, 8), (18, 43, 6)), D, 5, out=None, v=.05)
    c.put(puff((22, 4, 5), (14, 17, 5), (27, 45, 4)), D, 4, out=None)
    rock(c, 17, 32, 12, seed=8); rock(c, 32, 16, 13.4, seed=3)
    for x, y, r, s in ((40, 36, 2.6, 2), (34, 42, 2, 5), (45, 30, 1.6, 7)): rock(c, x, y, r, seed=s)


@icon('earth_slide', 2)
def f(c):
    c.bg(ramp('1a1210 33221a 5c3a24 95602f d18f42 f7c268 ffe9a8'), 38, 6, 40, 1.2, seed=7)
    D = ramp('7a5a3c a88458 d3b07a f0d8a4')
    c.put(poly((-2, 4), (12, 12), (50, 42), (50, 50), (-2, 50)), SOIL, 4, tex=.1)
    c.put(puff((44, 40, 7), (34, 45, 7), (47, 30, 5), (22, 46, 7), (8, 46, 8)), D, 5, out=None)
    for x, y, r, s in ((7, 10, 8, 12), (21, 9, 6, 13), (31, 17, 9, 5), (8, 26, 10, 8), (41, 31, 8, 4), (23, 32, 13, 3), (38, 7, 4, 16), (43, 17, 3, 9), (6, 42, 8, 6), (38, 43, 6, 15), (46, 9, 2, 1), (31, 4, 2, 2)): rock(c, x, y, r, seed=s, v=.04)
    c.put(puff((16, 46, 5), (28, 47, 4), (45, 45, 5)), D, 4, out=None, v=.08)


@icon('earth_quake')
def f(c):
    c.bg(B_EARTH, 24, 34, 36, 1., seed=8)
    F = ramp('33191c 6b3a2a 9c5f3c c98e58 ecc088 ffe6bc')
    for s in (-1, 1):
        with at(24, 0, 0, sx=s):
            for x, h, w in ((13, 9, 6), (17.6, 14, 7), (22.6, 21, 8)): c.put(poly((x - w / 2, 42), (x + w * .5, 42 - h), (x + w / 2 + 1, 42)), SOIL, 3, sharp=True, v=.1)
    c.put(rect(-2, 39, 50, 50), SOIL, 3, tex=.12)
    c.put(blob((13, -3), (28, -3), (28, 10), (28, 20), (33, 25), (40, 28), (42, 33), (38, 37), (24, 37.6), (12, 37), (9, 31), (11, 22), (13, 10)), F, 7)
    for x, y, r in ((40.4, 33.6, 3.6), (36, 35, 2.8), (32, 35.6, 2.5), (28.4, 36, 2.2)): c.put(ell(x, y, r, r * .95), F, 2.4)
    c.put(rect(10.6, 2, 30, 8, 2), ramp('2a1a1a 5a2f24 8a4a2c b98a4e e9d3a3'), 2.4); c.flat(ell(16, 23, 2, 2.6), F[2], .4)
    for s in (-1, 1):
        z = [(24 + s * 6, 41), (24 + s * 10, 45), (24 + s * 14, 40), (24 + s * 18, 45), (24 + s * 23, 40)]
        c.fire(line(z, [3.6, 3.6, 3, 2], False), ramp('ff9a3a ffe08a ffffff'), .9, halo='ff9a3a', hr=3, hk=.5)
    for x, y, r, k in ((5, 16, 2.2, 1), (43, 14, 2.6, 2), (38, 20, 1.5, 3), (8, 23, 1.4, 4)): rock(c, x, y, r, seed=k)


@icon('earth_crash')
def f(c):
    c.bg(B_EARTH, 33, 22, 36, .9, seed=9)
    for a, b, w in (((-4, 6), (18, 13), 3), ((-4, 15), (16, 20), 3.6), ((-4, 26), (16, 28), 4), ((-4, 37), (18, 35), 3.4), ((-4, 46), (22, 41), 2.6)): c.flat(line([a, b], [0, w], False), 'e9d3a3', .4)
    def sh(k=1.): return blob((-13 * k, -15 * k), (-13 * k, -15 * k), (0, -18 * k), (13 * k, -15 * k), (13 * k, -15 * k), (13.6 * k, -2 * k), (9 * k, 10 * k), (0, 19 * k), (0, 19 * k), (-9 * k, 10 * k), (-13.6 * k, -2 * k))
    with at(24, 25, 12, 1.08, .94):
        c.put(sh(), STONE, 3, v=-.25, tex=.12)
    with at(29, 23, 12, 1.08, .94):
        c.put(sh(), STONE, 3.4, sharp=True, tex=.14, seed=4)
        c.put(sh(.70), STONE, 2.6, sharp=True, tex=.14, seed=6, v=.06)
        c.put(rect(-2.4, -11, 2.4, 11, .6) | rect(-8.6, -5.4, 8.6, -.8, .6), ramp('5a4632 8f6f48 b98a4e e9d3a3 fff4d0'), 1.4)
        crack(c, [(12, 4), (8, 2), (7, 7), (4, 9)], 1.6); crack(c, [(-6, -17), (-7, -12), (-10, -11)], 1.6)
    for x, y, r, k in ((8, 10, 2.2, 1), (10, 40, 2.4, 2), (4, 31, 1.6, 3)): rock(c, x, y, r, seed=k)
