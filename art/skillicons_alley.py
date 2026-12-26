"""Icons of the Paint set: everything is grey, apart from the last red."""
from skillparts import *

PAINT = {}
B_GREY = ramp('16141c 24222c 3a3844 58545e 7c767c a8a09c d8d0c4')
PAINTRED = ramp('5c0c1c 9c1826 dc2c34 ff6050 ffa890 ffe8d8')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def brush(c, w=8):
    c.put(rect(-2, -30, 2, -10, 1.6), WOOD, 2); c.put(rect(-w, -12, w, -5, 1), STEEL, 2); c.put(blob((-w, -5), (w, -5), (w * .9, 3), (w * .3, 8), (-w * .4, 7), (-w * .9, 3)), PAINTRED, 4)


@icon('alley_paint', 0)
def f(c):
    c.bg(B_GREY, 28, 18, 36, .9, seed=61); c.put(line([(3, 38), (14, 36), (25, 31)], [6, 9, 9]), PAINTRED, 3)
    with at(29, 28, 40): brush(c)


@icon('alley_paint', 1)
def f(c):
    c.bg(B_GREY, 24, 22, 36, 1., seed=62); c.put(line([(5, 9), (20, 22), (43, 40)], [8, 11, 7]), PAINTRED, 3, v=-.08); c.put(line([(43, 8), (26, 23), (5, 41)], [8, 11, 7]), PAINTRED, 3, v=.06)
    for x, y in ((11, 45), (38, 45)): droplet(c, x, y - 2, 2, PAINTRED)


@icon('alley_paint', 2)
def f(c):
    c.bg(ramp('24161c 40222c 68343c 98504c c87868 f0b098 ffe8d8'), 24, 24, 38, 1.1, rays=12, seed=63); r = np.random.default_rng(3); p = []
    for i in range(18): a = i * 2 * math.pi / 18; q = 21 if i % 2 else 10.5; q *= r.uniform(.84, 1.08); p.append((24 + q * math.cos(a), 23 + q * math.sin(a)))
    c.put(blob(*p), PAINTRED, 8); c.flat(ell(18, 15, 4.6, 2, -35), 'ffd8c8', .4)
    for x, y, q in ((5, 9, 2.4), (43, 7, 2), (44, 38, 2.6), (7, 41, 2)): c.put(ell(x, y, q), PAINTRED, 1.6)
    droplet(c, 25, 44, 2.6, PAINTRED)


@icon('alley_blanket')
def f(c):
    c.bg(ramp('1c1620 34262c 584038 8c6448 c89860 f4d088 fff4c8'), 24, 18, 36, 1., seed=64)
    for i, y in enumerate((36, 28.4, 20.8)): c.put(rect(5 + i, y, 43 - i, y + 8.6, 4), PAINTRED, 4, v=.05 * i); c.flat(rect(8 + i, y + 6, 40 - i, y + 7), 'ffd0b0', .3)
    c.put(blob((8, 21), (10, 13), (24, 11), (38, 13), (40, 21), (24, 23)), PAINTRED, 5, v=.1); c.put(poly((27, 12), (41, 14), (41, 27)), ramp('8c5c44 c89c70 f4d8a8 fff4d8 ffffff'), 2.4)
    with at(17, 17): c.put(heart(4.4), ramp('c89c70 f4d8a8 fff4d8 ffffff'), 1.6)


@icon('alley_ticket')
def f(c):
    c.bg(B_GREY, 26, 18, 36, 1.05, seed=65); P = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')
    with at(25, 25, 12):
        c.put(poly((-14, -19), (14, -19), (14, 15), (10.5, 19), (7, 15), (3.5, 19), (0, 15), (-3.5, 19), (-7, 15), (-10.5, 19), (-14, 15)), P, 2.4); c.put(rect(-14, -19, 14, -12), PAINTRED, 2)
        for x in (-6.4, 6.4): c.put(ell(x, -1, 4.8, 7.4) & ~ell(x, -1, 1.9, 4.4), ramp('1c1424 2c2438 483c54'), 1.6)
        c.flat(rect(-10, 9.6, 10, 11), '8c8088', .4)
    c.put(ell(21, 5, 3.4), PAINTRED, 2.4)


@icon('alley_print')
def f(c):
    c.bg(B_GREY, 22, 20, 38, 1.05, seed=66); P = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff'); c.put(rect(3, 2, 38, 46, 1), P, 2)
    for y in np.arange(6, 44, 2.6): c.flat(rect(6, y, 35 - 6 * ((y * 7) % 3 > 1.6), y + 1), '9890a0', .3)
    c.put(line([(29, 32), (43, 46)], 6, False), WOOD, 2); g = ell(21, 21, 13); c.put(ell(21, 21, 15.4), GOLD, 2); c.put(g, ramp('b0d8e8 d8f0f8 f4fcff ffffff'), 5, lines=False)
    for i, y in enumerate((13, 19, 25)): c.flat(rect(11 + i % 2, y, (30, 27, 31)[i], y + 3) & g, 'd02c38' if i == 1 else '4c4458', .3)
    c.flat(ell(14, 14, 3.4, 1.6, -45), 'ffffff', .3); c.twinkle(31, 9, 5, 'ffffff')
