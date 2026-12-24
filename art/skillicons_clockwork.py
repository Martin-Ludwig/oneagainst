"""Icons of the Clockwork set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('clock_gears', 0)
def f(c):
    c.bg(B_CLOCK, 26, 20, 30, .6, seed=1)
    with at(24, 24): gear(c, 13, 8, BRASS, turn=10)


@icon('clock_gears', 1)
def f(c):
    c.bg(B_CLOCK, 20, 20, 36, .9, seed=2)
    with at(32, 31): gear(c, 23, 14, ramp('2a1a16 523222 80542a b07c36 d9aa58 f5ddA0'), hole=.24, turn=4, tooth=.18)
    with at(12, 12): gear(c, 13, 8, BRASS, turn=22)
    for a, L in ((-100, 9), (-40, 11), (160, 11), (100, 9), (200, 7), (-70, 7)):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a))); c.fire(line([(19 + u[0] * 2, 19 + u[1] * 2), (19 + u[0] * L, 19 + u[1] * L)], [2.4, 0]), ramp('ffcf62 ffffff'), .8, th=.34)
    c.glow(19, 19, 11, 'ffcf62', .8); c.twinkle(19, 19, 5, 'ffe99a')


@icon('clock_oil')
def f(c):
    c.bg(B_CLOCK, 20, 18, 34, .85, seed=3)
    c.put(line([(36, 20), (45, 22), (44, 34), (36, 35)], 3.6), BRASS, 1.8, v=-.08)
    c.put(line([(24, 24), (17, 12), (8, 7)], [6.4, 4.4, 2.6]), BRASS, 2.4)
    c.put(blob((21, 16), (33, 16), (36, 24), (41, 42), (14, 42), (18, 24)), BRASS, 8, gloss=.3)
    c.put(rect(20, 13, 34, 18, 2), BRASS, 2); c.put(ell(27, 11.6, 3.4, 2.8), BRASS, 2)
    c.put(rect(12, 40, 43, 46, 2), BRASS, 2.6, v=-.05)
    c.flat(line([(18.4, 31), (27, 32.6), (37, 31)], 1.4), BRASS[1], .4)
    droplet(c, 7, 21, 4, ramp('a8611a e8a02e ffd25a fff0a8 ffffff'))


def base(c, y=42): c.put(rect(9, y, 39, y + 5, 1.6), ramp('17232c 2f4858 4c6a74 8a9a94 c2c8b4'), 2); c.put(rect(13, y - 2.6, 35, y + .6, 1), BRASS, 1.4)


@icon('clock_spring', 0)
def f(c):
    c.bg(B_CLOCK, 24, 22, 28, .5, seed=4)
    base(c); coil(c, 15, 39, 3, 7, 3)
    with at(24, 15): key(c, 1.)


@icon('clock_spring', 1)
def f(c):
    c.bg(B_CLOCK, 24, 24, 32, .75, seed=5)
    base(c); coil(c, 17, 39, 4, 9.6, 3.6)
    with at(24, 16, 0, 1.08): key(c, .55)


@icon('clock_spring', 2)
def f(c):
    c.bg(ramp('17161c 2a2026 4a2c26 7a4426 b0682c e09a3e ffcf6a ffefb8'), 24, 28, 36, .95, rays=8, seed=6)
    c.halo(rect(12, 20, 36, 40), 'ffb04a', 9, .8)
    base(c); coil(c, 20, 39.4, 5, 12.6, 4, HOT)
    with at(24, 18, 0, 1.16): key(c, 1.)


@icon('clock_spring', 3)
def f(c):
    c.bg(ramp('2a2026 7a4426 b0682c e09a3e ffcf6a ffefb8 ffffff'), 24, 26, 38, 1.3, rays=14, seed=7)
    base(c, 43)
    for pts in ([(20, 42), (11, 36), (18, 29), (6, 28), (12, 19), (1, 17), (6, 8)], [(28, 42), (37, 36), (30, 29), (42, 28), (36, 19), (47, 17), (42, 8)]): c.put(line(pts, [4.6, 4.4, 4, 3.4]), HOT, 2, v=.02)
    c.halo(ell(24, 24, 7), 'ffffff', 13, .9)
    c.flat(star(24, 24, 19, 4.6, 4), 'ffffff'); c.flat(star(24, 24, 12, 4.6, 4, -45), 'ffffff')
    with at(29, 7, 34, .8): key(c, 1., HOT)
    c.motes(10, 'ffffff ffefb8', 4, (3, 3, 45, 40), behind=False, big=.3)


@icon('clock_cuckoo')
def f(c):
    c.bg(B_CLOCK, 30, 16, 36, .9, seed=8)
    c.put(rect(-4, 10, 22, 52), WOOD, 3, tex=.16, seed=2, grain=(.7, 5), v=-.12)
    c.put(poly((-8, 14), (6, -4), (12, -4), (28, 14), (25, 17), (9, 3), (-6, 18)), ramp('2a1a16 5a2f22 8a4a2c b8763c e3b070'), 2.4)
    c.flat(rect(4, 18, 18, 38, 6), '0e0a10'); c.put(poly((4, 18), (-3, 14), (-3, 40), (4, 38)), WOOD, 2, v=.06)
    z = [(10, 32)] + [(13 + i * 2.6, 32 + (3.6 if i % 2 else -3.6)) for i in range(6)] + [(29, 31)]
    c.put(line(z, 2.4, False), BRASS, 1.2)
    B = ramp('1f3a48 2f6478 4a98a8 86c8c4 d0f0dc'); 
    c.put(blob((20, 24), (15, 18), (14, 25), (20, 30)), B, 2.4, v=-.12)
    c.put(blob((19, 27), (24, 19), (31, 16), (38, 21), (39, 29), (34, 35), (25, 34)), B, 7)
    c.put(ell(34, 15.4, 7.2, 6.8), B, 5, v=.04)
    c.put(blob((29, 10), (30, 4), (33, 8), (35, 3), (37, 8.4)), RED, 2)
    c.put(poly((40, 12), (47, 9), (41, 15.6)), GOLD, 1.8); c.put(poly((40, 16), (46, 19.6), (39, 19)), GOLD, 1.8, v=-.1)
    c.flat(ell(35.6, 14, 1.7), 'ffffff'); c.flat(ell(36, 14, 1), INK, .4)
    c.put(blob((22, 25), (30, 22), (33, 26), (27, 31)), ramp('17303c 2a5668 3f8494 74b8b8'), 2.4)
    c.flat(blob((33, 26), (37.6, 24), (37.4, 30), (33, 33)), 'f0d8a0')


@icon('clock_rewind')
def f(c):
    c.bg(B_CLOCK, 24, 26, 34, .95, seed=9)
    c.put(ring(24, 5, 3.4, 2.4), BRASS, 1.2); c.put(rect(21, 6, 27, 11, 1), BRASS, 1.6)
    c.put(ell(24, 27, 19.4), BRASS, 3.4); c.put(ell(24, 27, 15.4), ramp('a89a80 d8ccb0 f5ebd0 fffaf0'), 3, k=.5, v=.05)
    for i in range(12):
        a = math.radians(i * 30); r0 = 11.6 if i % 3 == 0 else 13; c.flat(line([(24 + r0 * math.cos(a), 27 + r0 * math.sin(a)), (24 + 14.2 * math.cos(a), 27 + 14.2 * math.sin(a))], 1.4 if i % 3 == 0 else 1), '4a3a2e', .36)
    A = ramp('0f7a80 2fc4bc a8fff0 ffffff')
    s = arc(24, 27, 9.4, -20, -215, [1, 3, 4.6]); u = [24 + 9.4 * math.cos(math.radians(-215)), 27 + 9.4 * math.sin(math.radians(-215))]
    s |= poly((u[0] - 6.4, u[1] - 1.4), (u[0] + 5.4, u[1] - 3), (u[0] + 2.6, u[1] + 8))
    c.fire(s, A, .95, out='0a3a44', halo='2fc4bc', hr=4, hk=.5)
    c.put(line([(24, 27), (32, 24)], [2.6, 1.8], False), ramp('1a1a26 2f4858 4c6a74'), 1); c.put(line([(24, 27), (25, 37)], [2.6, 1.6], False), ramp('1a1a26 2f4858 4c6a74'), 1)
    c.put(ell(24, 27, 2.2), BRASS, 1.6)


def pendulum(c, a, cols, r=10):
    with at(24, 1, a):
        c.put(rect(-1.5, 0, 1.5, 30), BRASS, 1.2); c.put(ell(0, 33, r), cols, r * .7, gloss=.3)
        c.put(ring(0, 33, r * .62, 1.6), cols, 1, out=None, v=.1); c.put(ell(0, 33, r * .24), cols, 2, v=.1)
    c.put(rect(17, -2, 31, 4, 1.4), ramp('17232c 2f4858 4c6a74 8a9a94 c2c8b4'), 2)


@icon('clock_pendulum', 0)
def f(c):
    c.bg(B_CLOCK, 14, 30, 32, .6, seed=10)
    c.fire(arc(24, 1, 33, 92, 104, [0, 4]), ramp('4c6a74 7f8f80'), 2)
    pendulum(c, 24, BRASS)


@icon('clock_pendulum', 1)
def f(c):
    c.bg(B_CLOCK, 34, 30, 38, 1., seed=11)
    for r, w in ((26, 4), (33, 9), (40, 4)): c.fire(arc(24, 1, r, 142, 72, [0, w * .6, w]), ramp('8a5a2a d99a3a ffd56e fff6c8'), 1.4, halo='ffcf62' if r == 33 else None, hr=5, hk=.5)
    with at(24, 1, -24): c.halo(ell(0, 33, 11), 'ffcf62', 7, .9)
    pendulum(c, -24, ramp('8a4a1e c8822e f5b84a ffde86 fff8d8 ffffff'), 11.4)


@icon('clock_shell')
def f(c):
    c.bg(B_CLOCK, 28, 14, 34, .95, seed=12)
    for s in (-1, 1): c.put(line([(24 + s * 10, 10), (24 + s * 13, 1)], 6), LEATHER, 2.4)
    body = blob((9, 5), (15, 4), (18, 9), (24, 12), (30, 9), (33, 4), (39, 5), (40, 13), (44, 18), (43, 29), (39.6, 37), (42, 44), (33, 46), (24, 47), (15, 46), (6, 44), (8.4, 37), (5, 29), (4, 18), (8, 13))
    c.put(body, BRASS, 8, gloss=.2)
    for s in (-1, 1):
        with at(24, 0, 0, sx=s): c.flat(line([(2, 34), (9, 31), (17, 24)], [.8, 1.8, .8]), BRASS[1], .4)
    c.put(line([(8, 38.6), (24, 41), (40, 38.6)], 3), BRASS, 1.4, v=-.04)
    c.put(ell(24, 23, 9), BRASS, 1.6, v=.1); c.flat(ell(24, 23, 7.4), '17161c')
    with at(24, 23): gear(c, 7, 8, ramp('4c4a4a 8a8478 c2b89c f5ebd0 ffffff'), turn=12)
    for x, y in ((12, 9), (36, 9), (8, 20), (40, 20), (10, 30), (38, 30), (12, 43), (20, 44), (28, 44), (36, 43)): c.flat(ell(x, y, 1.6), BRASS[1], .4); c.px(int(x), int(y) - 1, BRASS[5])
