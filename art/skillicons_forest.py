"""Icons of the Forest set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


VINE = ramp('10281c 1f4a28 3f7d3a 6dab46 a7d65b e8f7b0')
BARK = ramp('1a1012 33201a 54382a 7a5638 a37f52 d2b480')
SOIL = ramp('17120f 2c2018 4a3524 6b4a2b 94703f c0a068')
PETAL = ramp('6a1f50 b04a86 e88abc ffb8d8 ffdcec ffffff')
LEAF = ramp('2f572f 6fa24a a7d65b d9f59a ffffe0')
SPINE = ramp('54382a 9a7a44 d9d27a f6ffc0')


@icon('forest_vine', 0)
def f(c):
    c.bg(B_FOREST, 28, 22, 32, .7, seed=1)
    c.put(line([(3, 44), (14, 41), (26, 42), (37, 38), (43, 27), (38, 14), (26, 8), (14, 13), (11, 23)], [6.4, 6, 5.4, 5, 4.4, 3.6, 2.6]), VINE, 2.4)
    with at(11, 22, 142, 1.05): leaf(c, 18, 11, LEAF, stem=False)


@icon('forest_vine', 1)
def f(c):
    c.bg(B_FOREST, 26, 24, 36, 1.05, rays=8, seed=2)
    p = [(2, 45), (14, 40), (26, 41), (38, 37), (43, 26), (38, 12), (25, 6), (12, 12), (9, 23)]
    for x, y, a in ((8, 41, -20), (18, 38, 0), (28, 39, 0), (36, 36, -30), (41, 28, -70), (41, 19, -90), (36, 11, 220), (27, 8, 180), (18, 9, 160), (43, 33, 110), (44, 20, 80), (40, 11, 50), (31, 5, 20), (19, 6, -20), (10, 13, -50)): thorn(c, x, y, a, 8, 5, SPINE)
    c.halo(line(p, 7), 'a7d65b', 4, .5)
    c.put(line(p, [9, 8.6, 8, 7.4, 6.4, 5.4, 3.4]), VINE, 3.2)
    with at(9, 22, 140, 1.2): leaf(c, 18, 11, LEAF, stem=False)
    for x, y, r in ((13, 46, 2), (33, 46.4, 2.6), (44, 41, 2.2), (29, 18, 2.2)): droplet(c, x, y, r, ramp('1c6b3a 45b53f 8ff05c eaffb8'))


@icon('forest_sap')
def f(c):
    c.bg(B_FOREST, 34, 18, 34, .9, seed=3)
    c.put(rect(-6, -4, 17, 52, 4), BARK, 9, tex=.24, seed=4, grain=(.7, 5))
    c.flat(line([(3, 6), (4, 20), (2, 34)], [.6, 1.8, .6]), BARK[0], .4); c.flat(line([(11, 28), (10, 40)], [1.6, .6]), BARK[0], .4)
    c.put(line([(12, 12), (30, 15)], [6, 4.6], False), WOOD, 2.6); c.put(line([(21, 13), (21, 6)], 3), IRON, 1.6); c.put(line([(17, 6), (25, 6)], 3), IRON, 1.6)
    SAP = ramp('a85a14 e8962a ffc84a ffe98a ffffff')
    c.halo(line([(30, 16), (31, 30)], 3), 'ffc84a', 6, .6)
    c.put(poly((18, 28), (44, 28), (41, 46), (21, 46)), WOOD, 5, tex=.18, seed=5, grain=(.7, 4))
    for y in (33, 41.4): c.put(rect(18.6 + (y - 30) * .1, y, 43.4 - (y - 30) * .1, y + 2.6), IRON, 1.4)
    c.put(line([(43, 31), (47, 34), (46, 40), (42, 42)], 3), WOOD, 1.6)
    c.put(ell(31, 28, 13, 3.8), WOOD, 1.4, v=.08); c.put(ell(31, 28.4, 10.6, 2.4), SAP, 2, out=None)
    c.put(line([(30, 15.6), (31.6, 19), (31, 28)], [3.4, 3, 3.6]), SAP, 1.8, out='7a3c10')
    c.twinkle(26, 27, 2, 'fff3a6')


def bloom_stem(c, y, thorns=False):
    c.put(line([(23, 50), (25, 40), (24, y)], 4), VINE, 2)
    if thorns:
        for x, yy, a in ((22.6, 44, -80), (26.4, 41, 80), (26, 46.6, 80), (23, 38.6, -80)): thorn(c, x, yy, a, 6, 4, SPINE)


@icon('forest_bloom', 0)
def f(c):
    c.bg(B_FOREST, 24, 22, 28, .6, seed=6)
    bloom_stem(c, 28)
    with at(23, 41, -60): leaf(c, 13, 7)
    c.put(blob((24, 9), (24, 9), (28, 16), (30, 23), (27, 30), (21, 30), (18, 23), (20, 16)), PETAL, 5, v=-.06)
    for s in (-1, 1): c.put(blob((24, 32), (24 + s * 8, 28), (24 + s * 7.6, 20), (24 + s * 3, 12.4), (24 + s * 3, 12.4), (24 + s * 3, 22)), VINE, 3)
    c.put(blob((24, 32.6), (28, 27), (24, 17), (24, 17), (20, 27)), VINE, 3, v=.05)


@icon('forest_bloom', 1)
def f(c):
    c.bg(B_FOREST, 24, 20, 32, .95, seed=7)
    bloom_stem(c, 30)
    with at(23, 42, -62): leaf(c, 16, 8)
    with at(25.6, 42, 62): leaf(c, 15, 8)
    for a, L, w, v in ((-24, 25, 13, -.16), (24, 25, 13, -.10), (0, 26, 14, -.05), (-46, 21, 13, 0), (46, 21, 13, .04), (0, 18, 15, .08)):
        with at(24, 31, a): c.put(petal(w, L), PETAL, 5, v=v)
    for a in (-52, 0, 52):
        with at(24, 33, a): c.put(petal(8, 10, 2), VINE, 2.4)


@icon('forest_bloom', 2)
def f(c):
    c.bg(ramp('14261c 2f572f 477a3a 6fa24a a7d65b d6ee92 f6ffd8'), 24, 21, 38, 1.2, rays=10, seed=8)
    bloom_stem(c, 30, True)
    with at(21, 45, -70): leaf(c, 17, 9)
    with at(27, 45, 70): leaf(c, 17, 9)
    c.halo(ell(24, 21, 17), 'fff0f8', 8, .8)
    for i in range(8):
        with at(24, 21, i * 45 + 22): c.put(petal(15, 22.5), PETAL, 5, v=-.10)
    for i in range(8):
        with at(24, 21, i * 45): c.put(petal(13, 17), PETAL, 5, v=.06)
    c.glow(24, 21, 12, 'fff0a0', .9)
    c.put(ell(24, 21, 5.6), ramp('a85a14 e8962a ffc84a ffee9a ffffff'), 4, tex=.2, out='b04a86')
    c.motes(8, 'fff0a0 ffffff', 6, (4, 3, 44, 44), behind=False, big=.2)


@icon('forest_roots')
def f(c):
    c.bg(B_FOREST, 28, 14, 34, .95, seed=9)
    c.put(rect(-2, 42, 50, 50), BARK, 3, v=-.12, tex=.16)
    c.put(blob((13, -4), (31, -4), (30, 8), (29, 18), (13, 18), (13, 8)), ramp('1c2740 2c4a72 4a78a4 7aaccc b4dcec'), 7)
    c.put(blob((13, 14), (29, 14), (29, 26), (33, 32), (41, 35), (44, 40), (42, 43), (14, 43), (11, 36), (13, 26)), ramp('2a1420 54263a 8a3f50 bd6468 e89a88 ffd0b0'), 6)
    c.put(rect(11.6, 13, 30.4, 18, 2), CREAM, 2.4)
    R = ramp('24140f 4a2c1c 7a4d2e a97845 d3a868 f3d9a0')
    for p, v in (([(-2, 34), (6, 24), (17, 22), (28, 24.6), (33, 29)], -.02), ([(50, 32), (42, 24), (30, 27.6), (18, 29), (10, 33)], .03), ([(-2, 46), (5, 35), (16, 34), (26, 36.6), (31, 40)], .06)):
        c.put(line(p, [8, 7.4, 6.4, 5, 1.8]), R, 3, tex=.08, v=v)
    for p in ([(6, 25), (3, 16)], [(42, 25), (46, 16)], [(5, 36), (1, 28)]): c.put(line(p, [3.4, .6]), R, 1.4)


@icon('forest_bramble')
def f(c):
    c.bg(B_FOREST, 24, 20, 34, 1.0, seed=10)
    body = blob((4, 9), (14, 4), (17, 10), (24, 13), (31, 10), (34, 4), (44, 9), (42, 19), (37, 26), (38, 38), (33, 44), (24, 46), (15, 44), (10, 38), (11, 26), (6, 19))
    c.put(body, ramp('163420 23502c 3a7038 5a9548 86bc58'), 8)
    for p, k in (([(2, 17), (20, 21), (40, 34)], BARK), ([(46, 17), (28, 21), (8, 34)], BARK), ([(8, 42), (24, 33), (40, 42)], BARK)): c.put(line(p, 5), k, 2.6, clip=body, v=.12)
    c.put(line([(5, 9), (5.6, 18), (11, 27), (10, 38), (15, 44), (24, 46), (33, 44), (38, 38), (37, 27), (42.4, 18), (43, 9)], 4.4), BARK, 2.2, v=.12)
    c.put(line([(5, 9), (14, 5), (17, 10), (24, 13.6), (31, 10), (34, 5), (43, 9)], 4.4), BARK, 2.2, v=.16)
    for x, y, a in ((4, 14, -80), (44, 14, 80), (11, 29, -100), (37, 29, 100), (10, 38, -90), (38, 38, 90), (14, 19, 20), (34, 19, -20), (24, 24, 0), (17, 29, -30), (31, 29, 30), (24, 34, 0), (9, 6, -20), (39, 6, 20), (16, 45, 200), (32, 45, 160)): thorn(c, x, y, a, 7, 4.4, SPINE)


CAP = ramp('4a1430 8f2a48 cf4f5a f0876a ffc49a ffecd0')
SPORE = ramp('477a3a 7fb34a c4e87a f4ffc8')


def shroom(c, k=1.):
    c.put(blob((-5 * k, 2), (5 * k, 2), (4.6, 12), (7, 21), (-7, 21), (-4.6, 12)), CREAM, 5, v=-.02)
    c.put(blob((-15 * k, 3), (-13 * k, -7 * k), (0, -14 * k), (13 * k, -7 * k), (15 * k, 3), (0, 6)), CAP, 9)
    for x, y, r in ((-7.4, -3.4, 2.8), (1.6, -8.4, 3), (8.6, -2, 2.4), (0, 0, 1.9), (-1.8, -12, 1.3)): c.put(ell(x * k, y * k, r * k, r * .85 * k), CREAM, 1.8, out=None, v=.1)


@icon('forest_spores', 0)
def f(c):
    c.bg(B_FOREST, 24, 16, 32, .7, seed=11)
    c.put(rect(-2, 44, 50, 50), VINE, 2, v=-.1)
    c.put(puff((24, 9, 5), (18, 7, 3.4), (30, 6, 3.6)), SPORE, 4)
    for x, y in ((13, 11), (35, 11), (12, 4), (37, 3), (24, 1)): c.flat(ell(x, y, 1.2), 'c4e87a', .35)
    with at(24, 26): shroom(c)


@icon('forest_spores', 1)
def f(c):
    c.bg(ramp('0c1614 1f3b25 477a3a 6fa24a a7d65b d6ee92 f8ffdc'), 24, 18, 38, 1.15, rays=11, seed=12)
    c.put(rect(-2, 45, 50, 50), VINE, 2, v=-.1)
    c.put(puff((7, 11, 7), (40, 11, 8), (24, 5, 8), (14, 4, 6), (33, 3, 6), (4, 24, 4), (44, 24, 4)), SPORE, 5)
    with at(24, 28): shroom(c, 1.36)
    m = line([(24, 9), (20, 15), (26, 20), (22, 27)], [5, 4.4, 3, .6], False) | line([(24, 10), (31, 15), (35, 22)], [4, 3, .6], False) | line([(24, 10), (15, 15), (11, 23)], [4, 3, .6], False)
    c.fire(m, ramp('6fa24a d6ee92 ffffff'), .9, halo='d6ee92', hr=5)
    g = np.random.default_rng(6)
    for i in range(19):
        a = g.uniform(-3.5, .36); r = g.uniform(17, 27); c.put(ell(24 + r * math.cos(a), 22 + r * math.sin(a), g.choice((1, 1.5, 2.2))), SPORE, 1.4, v=.15)


@icon('forest_oak')
def f(c):
    c.bg(ramp('1f3b25 2f572f 477a3a 6fa24a a7d65b d2ee90 f0fac8'), 28, 10, 38, .95, seed=13)
    c.put(rect(-2, 43, 50, 50), SOIL, 3, tex=.12)
    B = ramp('24130f 4a2c1c 744a2c 9c6d40 c4965c ebcb90')
    c.put(puff((41, 10, 10), (32, 5, 7), (46, 22, 7), (37, 19, 7)), VINE[:5], 6, tex=.16, seed=7)
    with at(17, 32, 56, .92):
        for p in ([(-6, 0), (-13, 2), (-17, -4)], [(-4, 2), (-10, 8), (-19, 8)], [(-2, 2), (-4, 11), (-11, 15)], [(1, 2), (2, 12), (-2, 18)], [(4, 2), (9, 9), (8, 16)], [(6, 0), (13, 3), (17, 9)]): c.put(line(p, [7, 5, 1]), B, 2.6, v=.06)
        c.put(blob((-10, 3), (-7.6, -7), (-7, -28), (7, -28), (7.6, -7), (10, 3), (0, 6)), B, 9, tex=.16, seed=3, grain=(4, 2))
        for p in ([(-3, 0), (-2.4, -10), (-3.4, -22)], [(3, -4), (2, -14), (3, -24)]): c.flat(line(p, [.6, 1.6, .6]), B[1], .4)
    c.put(puff((44, 14, 5), (36, 9, 5), (41, 24, 5)), VINE[:5], 4, tex=.16, seed=8, v=.08)
    for p in ([(12, 9), (20, 3), (28, 1)], [(5, 15), (12, 6), (19, 2)]): c.flat(line(p, [0, 2, .6]), 'f8ffe0', .4)
    for x, y, r in ((7, 44, 2.2), (18, 46, 1.8), (29, 42, 1.4), (4, 37, 1.4)): c.put(ell(x, y, r), SOIL, 1.4, v=.1)
