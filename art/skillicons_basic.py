"""Icons of the Basic set. One painter per picture, in the order of the stages."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('basic_blade', 0)
def f(c):
    c.bg(B_DUSK, 30, 16, 34, .75, seed=2)
    with at(15, 35, 43): sword(c, 37, 9.5)
    c.twinkle(29, 21, 3)


@icon('basic_blade', 1)
def f(c):
    c.bg(B_DUSK, 38, 24, 34, 1.0, seed=3)
    cut(c, (2, 14), (30, 16), 2, ramp('8a6a70 c9a08a')); cut(c, (6, 35), (28, 33), 2, ramp('8a6a70 c9a08a'))
    with at(13, 25, 90): sword(c, 27, 10)
    cut(c, (32, 24.6), (47, 24.6), 3, ramp('ffc05c fff3bd ffffff'), halo='ffa437')
    c.twinkle(40, 24, 7, 'ffd271')


@icon('basic_blade', 2)
def f(c):
    c.bg(B_AMBER, 30, 30, 38, 1.0, seed=4)
    a = ell(17, 33, 31) & ~ell(11, 37, 29.5)
    c.fire(a & ~rect(0, 40, 48, 48), ramp('d9541c ff8a26 ffc05c ffeeb0 ffffff'), 1.0, halo='ff8a26', hr=6)
    blade = ramp('b8401a f0731f ffa437 ffd06a fff3bd ffffff')
    with at(19, 19, 135):
        c.put(line([(-1, 5), (-11, 20)], [8, 10]), BLUE, 4, v=-.05); c.put(line([(1, 12), (11, 24)], [8, 10]), BLUE, 4, v=.1)
        sword(c, 31, 10.5, blade, glow='ffa437')
        for y in (2.4, 8.4): c.put(rect(-5, y, 5, y + 6, 2.8), SKIN, 2.8, v=.06)
    c.motes(12, 'ffd271 fff3bd', 3, (20, 4, 46, 40)); c.twinkle(39, 39, 5, 'ffe9a0')


@icon('basic_jab')
def f(c):
    c.bg(B_WARM, 26, 20, 32, .95, rays=9, seed=5)
    with at(23, 27, -6, 1.12):
        fist(c, SKIN, CREAM)
        for x in (-11, -3.8, 3.6, 10.6): c.flat(line([(x - 2.6, -7.4), (x + 2.8, -9)], 1), CREAM[2], .4)
    c.halo(ell(33, 14, 2), 'ffffff', 6, .9)
    c.flat(star(33, 14, 9, 2.8, 4), 'ffffff'); c.flat(star(33, 14, 5, 2.4, 4, -45), 'ffffff'); c.px(33, 14, 'ffffff')


@icon('basic_breather')
def f(c):
    c.bg(B_COOL, 26, 8, 34, .8, seed=6)
    c.put(blob((-4, 50), (-2, 28), (9, 20), (19, 17), (30, 17), (40, 21), (50, 29), (52, 50)), BLUE, 9, v=-.06)
    c.put(blob((17, 18), (24, 14), (32, 18), (28, 25), (24.5, 27), (20, 24)), SKIN, 4, v=-.05)
    c.put(line([(50, 45), (38, 37)], [11, 9]), BLUE, 4, v=.08)
    with at(27, 35, -68, .92): open_hand(c, SKIN, 1.25, back=True)
    s = swirl(29, 9.5, 7.5, 1.25, 100, 3.6)
    c.halo(s, 'bfe6e6', 4, .55); c.flat(s, 'f4fffb', .42)
    for p in ([(16, 16), (11, 13), (13, 8), (9, 4)], [(43, 17), (39, 13), (43, 9), (40, 4)]): c.flat(line(p, [.8, 2, 1.8, .6]), 'b3d6d6', .42)


@icon('basic_recovery')
def f(c):
    c.bg(B_GREEN, 30, 17, 32, .8, seed=7)
    c.halo(ell(33, 14, 7), '7be35a', 12, .7)
    with at(26, 26, 32, 1.35): leaf(c, 17, 11, ramp('1c5236 35a845 7be35a b4f97c eaffb8 ffffff'))
    c.put(blob((20, 40), (34, 37), (46, 38), (47, 44), (34, 44), (20, 45)), CREAM, 3, v=-.08)
    c.put(rect(6, 22, 34, 44, 6), CREAM, 7)
    for y in (28, 33.5, 39): c.flat(line([(18, y), (33, y - 1.5)], 1), CREAM[2], .4)
    c.put(ell(14, 33, 9.4, 11), CREAM, 2, v=.04)
    c.flat(swirl(14, 33, 7.6, 2.2, 20, 1.6, .8), CREAM[1], .42)
    c.twinkle(38, 9, 3, 'ecffb4')


@icon('basic_blood', 0)
def f(c):
    c.bg(B_PINK, 26, 18, 30, .55, seed=8)
    with at(24, 23, 0, 1.0): sickle(c, 14)
    droplet(c, 11, 32, 3.2, RED)


@icon('basic_blood', 1)
def f(c):
    c.bg(B_PINK, 24, 20, 32, .8, seed=9)
    c.glow(24, 21, 24, 'ff6ac1', .5)
    for p, q in (((3, 9), (45, 43)), ((3, 45), (40, 5))): cut(c, p, q, 6, ramp('7d1230 d42440 ff6a6a ffd0c0'), .03, step=.9)
    c.fig[:] = False
    with at(26, 21, 0, 1.0): sickle(c, 18)
    droplet(c, 8, 27, 2.8); droplet(c, 20, 41, 3.2); droplet(c, 6, 40, 2.4)


@icon('basic_blood', 2)
def f(c):
    c.bg(B_PINK, 25, 22, 34, 1.05, rays=7, seed=10)
    with at(25, 23, 8, 1.0): sickle(c, 21.5, ramp('a02a7c f763ae ffa3cf ffd6ea ffffff'), glow='ff8ad0', thin=.76)
    s = line([(20, 10), (9, 14), (5, 24), (8, 35), (16, 37)], [1, 3, 4, 4.4, 5])
    c.fire(s, E_RED, 1, out=INK)
    with at(21, 32, -8): c.put(heart(9.5), ramp('6f1429 c2203a ff4d4d ff8262 ffd0a8 ffffff'), 5, gloss=.3)
    c.flat(line([(15.6, 29), (17.4, 27)], 1.6), 'ffe6f2', .4)
    c.motes(9, 'ffd0ea ff6ac1', 4)


@icon('basic_poison', 0)
def f(c):
    c.bg(B_GREEN, 24, 28, 28, .6, seed=11)
    with at(24, 29): c.put(drop(10.5), GREEN, 8, gloss=.2)
    c.flat(line([(18.5, 31), (18.6, 27), (21, 22.5)], [1, 2.4, 1]), 'f4ffd6', .4)


@icon('basic_poison', 1)
def f(c):
    c.bg(B_GREEN, 24, 28, 32, .85, seed=12)
    cl = ramp('123f33 1f6a3c 3c9a44 6cc552 a8e86a')
    c.put(puff((8, 32, 8), (17, 38, 9), (31, 39, 9), (40, 31, 8), (24, 34, 12)), cl, 5, v=-.12)
    with at(24, 26): c.put(drop(12), GREEN, 8, gloss=.25)
    c.flat(line([(17.5, 27), (18, 22), (21, 17)], [1, 2.6, 1]), 'f4ffd6', .4)
    c.put(puff((13, 41, 6), (24, 43, 7), (35, 41, 6), (5, 42, 4), (43, 42, 4)), cl, 4, v=.05)
    c.put(ell(8, 20, 3), cl, 2); c.put(ell(41, 17, 2.4), cl, 2); c.put(ell(12, 12, 1.6), cl, 2)


@icon('basic_poison', 2)
def f(c):
    c.bg(B_GREEN, 24, 28, 34, 1.15, rays=8, seed=13)
    with at(24, 29): m = drop(16)
    c.halo(m, 'a8e86a', 6, .8)
    c.put(m, ramp('0a2024 0f3a2e 1c5f38 35853d 6abf45 d8ff9a'), 7, v=-.10, rim='d8ff9a')
    c.glow(24, 30, 13, '9dff62', .8)
    with at(24, 28): skull(c, ramp('35a845 7be35a b4f97c e2ffae ffffff'), 9.5, ramp('0a2a20')[0], out='1c5f38')
    for p in ([(24, 1), (22, 7), (25, 11), (23, 16)], [(40, 24), (36, 25), (35, 29)], [(8, 34), (12, 33), (13, 37)], [(31, 43), (30, 39), (33, 36)]):
        c.flat(line(p, [2.4, 1.8, 1], False), 'eaffb8', .4)
    c.motes(10, 'c8ff8c 7be35a', 5)


@icon('basic_kick')
def f(c):
    c.bg(B_WARM, 38, 22, 34, .9, seed=14)
    for y, x0, x1 in ((8, 2, 17), (25, 1, 10), (43, 4, 22)): c.flat(line([(x0 - 4, y), (x1, y)], [.4, 1.6, 2, .6], False), 'f0cfa0', .4)
    with at(28, 25, -72, 1.03): boot(c)
    c.flat(star(44, 25, 5, 1.6, 4), 'ffffff')


@icon('basic_guard')
def f(c):
    c.bg(B_COOL, 32, 14, 34, .8, seed=15)
    c.put(ell(24, 24, 20.5), IRON, 3.4)
    inner = ell(24, 24, 16.6)
    for i, x in enumerate((7, 13.8, 20.6, 27.4, 34.2)):
        c.put(rect(x, 0, x + 6.8, 48) & inner, WOOD, 1.6, tex=.2, seed=20 + i, grain=(5, .6))
    for a in range(0, 360, 45):
        c.put(ell(24 + 18.6 * math.cos(math.radians(a + 22)), 24 + 18.6 * math.sin(math.radians(a + 22)), 1.5), STEEL, 1.2, out=None)
    c.put(ell(24, 24, 7.4), IRON, 2); c.put(ell(24, 24, 5), STEEL, 5, gloss=.4)


@icon('basic_heavy')
def f(c):
    c.bg(B_DUSK, 28, 34, 34, 1., seed=16)
    c.put(poly((-2, 39), (14, 37), (30, 39), (50, 36), (50, 50), (-2, 50)), BROWN, 4, v=-.1, tex=.15)
    crack(c, [(28, 38), (24, 42), (27, 44), (22, 48)], 3.4); crack(c, [(29, 38), (36, 41), (39, 40), (46, 44)], 2.6); crack(c, [(22, 39), (14, 41), (8, 45)], 2.4)
    c.put(line([(4, 5), (27, 25)], 4.6), WOOD, 2.4)
    with at(28, 26, 41):
        c.put(rect(-9, -14, 9, 14, 3), WOOD, 5, tex=.16, seed=6, grain=(1, 4))
        for y in (-10.5, 7.5): c.put(rect(-9.6, y, 9.6, y + 3.4, .6), IRON, 2)
    for x, y, r in ((9, 33, 1.8), (14, 29, 1.2), (43, 32, 2), (39, 27, 1.2), (4, 27, 1.2)): c.put(poly((x - r, y), (x, y - r), (x + r, y), (x, y + r)), STONE, 1)
    c.flat(line([(12, 3), (27, 7), (39, 15)], [0, 2, .6]), 'dba56c', .4); c.flat(line([(18, 1), (33, 4), (44, 12)], [0, 2, .6]), 'b57d5c', .4)


@icon('basic_cry')
def f(c):
    c.bg(ramp('190f1c 2d1424 4a1a2c 742833 a8403c d8664c f79c70 ffd9a8'), 34, 25, 32, .85, seed=17)
    c.put(blob((-6, -4), (10, -2), (17, 3), (20, 9), (26, 14), (26, 17), (21, 18.5), (23, 21), (21, 23), (12, 24), (11, 27), (13, 31), (20, 35), (21, 39), (17, 43), (6, 45), (-6, 52)), SKIN, 6)
    mouth = blob((5, 25), (12, 21.5), (21.5, 21.6), (17, 27), (19, 34.6), (12, 34), (6, 30))
    c.flat(mouth, '3a0c1e', out=None)
    c.put(ell(12.5, 32, 6, 3, 18) & mouth, RED, 2, out=None)
    c.flat(rect(12, 21.4, 21, 24.4) & mouth, 'fff6e0'); c.flat(rect(14, 32.6, 20, 35) & mouth, 'fff6e0')
    c.flat(line([(3, 8), (9, 6), (14, 9)], [1, 3, 2]), '4a2620', .4); c.flat(line([(8, 12), (14, 13)], 1.8), '2a1220', .4)
    for r, w in ((8, 3), (15, 3.8), (22.5, 4.6)): c.fire(arc(20, 28, r, -42, 42, [0, w, w * 1.1, w, 0]), ramp('b5202c ff4338 ff9a70 ffe2c4'), .9, out=INK)


@icon('basic_barbs')
def f(c):
    c.bg(B_PINK, 30, 18, 32, .6, seed=18)
    with at(13, 38, 40):
        c.put(line([(0, 1), (0, 9)], 4), LEATHER, 2)
        for y in (-7, -16, -25):
            c.put(blob((3, y + 3), (8, y + 1), (12.5, y + 5), (12.5, y + 5), (10.5, y - 2), (5, y - 5), (2, y - 5)), STEEL, 2, sharp=True)
        c.put(poly((-4.5, 0), (-4.5, -34), (4, -40), (4.5, 0)), STEEL, 4, sharp=True)
        c.put(rect(-7.6, -1.6, 7.6, 2, 1.6), IRON, 2)
    droplet(c, 35.6, 37, 4.2)
