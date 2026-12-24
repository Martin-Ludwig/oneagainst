"""Icons of the Frost set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('frost_pick')
def f(c):
    c.bg(B_FROST, 30, 16, 34, .8, seed=1)
    with at(27, 18, 36):
        c.put(poly((-2.6, -6), (2.6, -6), (2.2, 27), (0, 30), (-2.2, 27)), ICE, 2.6, sharp=True, v=-.05)
        for y in (15, 19, 23): c.flat(line([(-2.4, y), (2.4, y + 1.4)], 1.3), ICE[1], .4)
        c.put(blob((-2, -11), (-10, -11), (-15, -13), (-15, -13), (-16, -3), (-16, -3), (-9, -4), (-2, -4)), ICE, 3, sharp=True)
        c.put(blob((0, -11), (9, -11), (17, -6), (21, 4), (21, 4), (13, -2), (7, -4), (0, -4)), ICE, 3, sharp=True, v=.06)
        c.put(rect(-4, -12.4, 4, -2.6, 1), ICE, 2, sharp=True, v=.1)
    c.twinkle(39, 12, 4, 'cdf2ff'); snowflake(c, 9, 10, 3); snowflake(c, 40, 39, 3)


@icon('frost_igloo')
def f(c):
    c.bg(B_FROST, 24, 6, 38, .75, seed=2)
    for x, y in ((6, 8), (14, 4), (38, 5), (43, 13), (30, 3), (3, 17)): c.px(x, y, 'ffffff')
    c.put(blob((-4, 39), (24, 36), (52, 39), (52, 52), (-4, 52)), SNOW, 5, v=-.06)
    dome = blob((3, 41), (4, 27), (12, 15), (24, 11), (36, 15), (44, 27), (45, 41))
    c.put(dome, SNOW, 13)
    for y, ry in ((32, 3.4), (23.6, 2.8), (16.4, 1.6)): c.flat(line([(2, y + 1), (24, y - ry), (46, y + 1)], 1.2) & dome, SNOW[1], .4)
    for x0, y0, x1, y1 in ((11, 31, 10, 40), (37, 31, 38, 40), (15, 23, 13.6, 29), (24, 21, 24, 29), (33, 23, 34.6, 29), (19, 16, 18, 21), (29.4, 16, 30.4, 21)): c.flat(line([(x0, y0), (x1, y1)], 1.1), SNOW[1], .4)
    c.put(blob((13, 45), (13, 34), (18, 27.6), (24, 26), (30, 27.6), (35, 34), (35, 45)), SNOW, 3, v=.04)
    door = blob((17.4, 45), (17.4, 36), (20, 31.6), (24, 30.4), (28, 31.6), (30.6, 36), (30.6, 45))
    c.fire(door, ramp('a8420f f08a26 ffc14a ffe99a fffbe0'), 1.3)
    c.glow(24, 44, 14, 'ff9c2a', .55)


@icon('frost_breath', 0)
def f(c):
    c.bg(B_FROST, 20, 26, 30, .6, seed=3)
    c.put(puff((12, 27, 6), (19, 23, 6.4), (20, 31, 5.4), (26, 27, 5)), SNOW, 6)
    for p in ([(1, 27), (6, 27)], [(2, 32), (12, 35)], [(2, 22), (11, 18)]): c.flat(line(p, [.6, 2]), 'aed6f2', .4)
    snowflake(c, 37, 20, 7.4, w=1.3)


@icon('frost_breath', 1)
def f(c):
    c.bg(B_FROST, 10, 24, 40, .95, seed=4)
    for y0, y1, w in ((9, 4, 3.6), (17, 14, 4), (25, 24, 5), (33, 35, 4), (42, 46, 3.6)): c.fire(line([(-2, 24 + (y0 - 24) * .5), (20, y0), (49, y1)], [w, w * .9, 0]), ramp('3272a8 94d4f7 ffffff'), .9)
    c.put(puff((2, 25, 9), (8, 16, 7), (9, 34, 7), (16, 25, 7.4), (18, 15, 4), (19, 36, 4.2), (24, 26, 3.6)), SNOW, 7, v=.04)
    for x, y, r, a in ((36, 14, 8.4, 0), (37, 34, 8.4, 30)):
        c.dim(ell(x, y, r + 1.4), .5); snowflake(c, x, y, r, w=1.3, a0=a)
    for x, y in ((26, 5), (45, 24), (26, 44), (45, 4), (46, 44), (29, 24)): c.twinkle(x, y, 2, 'cdf2ff')


@icon('frost_icicle')
def f(c):
    c.bg(B_FROST, 24, 30, 36, .95, seed=5)
    for x, L in ((5, 15), (43, 19)): c.put(poly((x - 4, -1), (x + 4, -1), (x + 1, L * .6), (x, L), (x - 2, L * .5)), ICE, 3, sharp=True, v=-.16)
    m = poly((12, -1), (36, -1), (33, 11), (30, 22), (27, 34), (24, 46), (21, 35), (17, 22), (14, 11))
    c.halo(m, '94d6fb', 7, .7)
    c.put(m, ICE, 9, sharp=True)
    c.flat(poly((23, -1), (31, -1), (28, 14), (25.6, 30), (24, 40), (23.4, 24)), 'cdf2ff'); c.flat(line([(29, 1), (26.6, 16), (25, 28)], [2.4, 1.6, .5]), 'ffffff', .4)
    for p in ([(15, 9), (20, 12), (23, 10)], [(18, 22), (22, 24)]): c.flat(line(p, 1.1), ICE[1], .4)
    c.put(blob((-2, -3), (50, -3), (50, 3), (37, 5), (24, 3.4), (10, 5), (-2, 3)), SNOW, 3)
    c.twinkle(24, 44, 4, 'cdf2ff'); c.motes(6, 'ffffff cdf2ff', 4, (4, 26, 44, 45), big=0)


@icon('frost_cube')
def f(c):
    c.bg(B_FROST, 24, 24, 34, .9, seed=6)
    F, T, R = [(5, 15), (34, 15), (34, 45), (5, 45)], [(5, 15), (14, 5), (43, 5), (34, 15)], [(34, 15), (43, 5), (43, 35), (34, 45)]
    c.halo(poly(F[0], T[1], T[2], R[2], F[2], F[3]), '94d6fb', 5, .5)
    c.put(poly(*F), ramp('1f4a74 3272a8 4a90cc 6ab4e8'), 5, sharp=True, k=.6, v=-.05); c.put(poly(*R), ramp('1f4a74 2a63a6 3f86c4'), 2, k=.5, v=-.1); c.put(poly(*T), ramp('94d4f7 cdf2ff ffffff'), 2, k=.6)
    G = ramp('142a30 1f4a44 38705a 5f9a6c 98c88a')
    with at(19, 35, -6, .92):
        c.put(line([(1, 13), (0, 3)], [9, 10]), G, 4)
        for p in ([(-5, 0), (-11, -8), (-8, -15)], [(-2, -2), (-4, -13), (-1, -19)], [(3, -2), (5, -12), (9, -17)], [(6, 3), (13, -3), (15, -9)]):
            c.put(line(p, [5, 4.4, 3.4]), G, 2); x, y = p[-1]
            c.put(poly((x - 1.8, y + 1), (x + 1.8, y + 1), (x + 1.4, y - 5)), CLAW, 1.2)
        c.put(ell(0, 1.4, 7, 6), G, 4)
    for p, a in ((F, .22),): c.flat(poly(*p), '94d6fb', alpha=a)
    c.flat(poly((8, 42), (8, 30), (24, 17), (30, 17)), 'ffffff', alpha=.28); c.flat(poly((24, 43), (32, 34), (32, 40), (29, 43)), 'ffffff', alpha=.22)
    for a, b in ((F[0], F[1]), (F[1], F[2]), (F[1], T[2])): c.flat(line([a, b], 1.2), 'ffffff', .4)
    c.twinkle(34, 15, 3, 'cdf2ff')


@icon('frost_heart')
def f(c):
    c.bg(B_FROST, 24, 24, 34, .85, seed=7)
    with at(24, 25):
        for k in (21, 17.5): c.flat(heart(k + 1) & ~heart(k - .4), '3f8fd0' if k > 20 else '5aa9e6', .5, .55 if k > 20 else .8)
        h = heart(15)
        c.halo(h, '94d6fb', 5, .6)
        c.put(h, ICE, 6, sharp=True, v=.02)
        for p in ([(-12, -5), (-4, -2), (0, 13)], [(12, -5), (4, -3), (0, 13)], [(-4, -2), (0, -6), (4, -3), (-4, -2)], [(-7, -12), (-4, -2)], [(7, -12), (4, -3)]): c.flat(line(p, 1, False) & h, ICE[4], .4)
        c.glow(24, 26, 8, '5aa9e6', .6); c.fire(ell(0, 2, 2.6), ramp('5aa9e6 ffffff'), 1.2)
        c.flat(line([(6, -9), (10, -8), (11, -4)], [1, 2, .8]), 'ffffff', .4)
    c.twinkle(39, 9, 3, 'cdf2ff')


def ball(c, x, y, r, dirt=False):
    m = ell(x, y, r); c.put(m, SNOW, r * .8, tex=.13, seed=int(r))
    g = np.random.default_rng(int(r * 3))
    for _ in range(int(r * .7)):
        a, q = g.uniform(0, 6.3), g.uniform(.1, .75) * r; px, py = x + q * math.cos(a), y + q * math.sin(a)
        c.flat(line([(px - 1.4, py), (px, py + 1), (px + 1.8, py + .4)], 1.1) & grow(m, -1.6), SNOW[1], .4)


@icon('frost_snowball', 0)
def f(c):
    c.bg(B_FROST, 24, 18, 30, .6, seed=8)
    with at(24, 32, 0, 1.1): mitten(c)
    ball(c, 23, 22, 7)


@icon('frost_snowball', 1)
def f(c):
    c.bg(B_FROST, 24, 18, 34, .8, seed=9)
    for s in (-1, 1):
        with at(24, 0, 0, sx=s): c.put(line([(20, 52), (17, 40)], [12, 11]), SNOW, 4, v=-.04)
    ball(c, 24, 21, 15)
    for s in (-1, 1):
        with at(24, 0, 0, sx=s):
            c.put(blob((21, 28), (22, 36), (18, 42), (9, 42), (5, 38), (7, 35), (14, 35), (17, 28)), RED, 4); c.put(line([(12, 34), (8, 29)], [6, 5]), RED, 2.6)


@icon('frost_snowball', 2)
def f(c):
    c.bg(B_FROST, 30, 18, 38, .95, seed=10)
    c.put(blob((-4, 40), (24, 40), (52, 34), (52, 52), (-4, 52)), SNOW, 4, v=-.1)
    for p in ([(20, 6), (12, 9), (7, 17)], [(24, 1), (13, 3), (4, 11)]): c.flat(line(p, [0, 2, 1]), 'cdf2ff', .4)
    ball(c, 30, 23, 18)
    with at(8, 41, 0, 1.12): # the man who pushes it
        c.flat(grow(man(0, 1.2, 3), 1), INK); c.put(man(0, 1.2, 3), RED, 2, v=.03); c.put(ell(1, -17.6, 2.8), SKIN, 2, out=None); c.flat(ell(.6, -19.4, 3, 1.6), CREAM[4], .4)
    for x, y, r in ((44, 42, 2), (38, 44, 1.6), (17, 44, 1.6)): c.put(ell(x, y, r), SNOW, 1.4)


@icon('frost_snowball', 3)
def f(c):
    c.bg(ramp('101c36 1f4a74 3272a8 5aa9e6 94d4f7 d8f6ff ffffff'), 24, 20, 40, 1.05, rays=10, seed=11)
    G = ramp('0f2b2b 1c5236 2f7a44 57a85a 9ad88a')
    with at(36, 14, 34, 1.05):
        c.put(rect(-2, 0, 2, 9), WOOD, 1.6)
        for y, w in ((3, 9), (-3, 7), (-8.4, 5)): c.put(poly((-w, y + 3), (0, y - 6), (w, y + 3)), G, 3)
    ball(c, 24, 30, 19.4)
    c.flat(arc(24, 28, 13, 150, 250, [0, 2, 0]), SNOW[1], .4); c.flat(arc(24, 28, 9, -30, 90, [0, 2, 0]), SNOW[1], .4)
    with at(10.4, 8.4, 168, .68, -1): boot(c, trouser=BLUE)
    c.put(puff((9, 23, 3.2), (13.4, 24.6, 3.4), (18, 22.6, 3)), SNOW, 2.6, v=.06)
    for x, y, r in ((45, 42, 2.8), (40, 46, 2.2), (4, 45, 2.6), (46, 33, 1.7), (3, 36, 1.7)): c.put(ell(x, y, r), SNOW, 2)
    c.motes(8, 'ffffff', 5, big=.2)
