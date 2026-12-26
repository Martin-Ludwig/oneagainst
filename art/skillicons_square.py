"""Icons of the Survey set."""
from skillparts import *

PAINT = {}
B_FIELD = ramp('1c2814 2c4018 486020 74882c a8b040 d8d468 f8f4a0')
YEL = ramp('5c3414 9c6018 dca028 ffd040 fff08c fffce0')
PAPER = ramp('6c6068 a89c94 dcd0bc f8f0dc ffffff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('square_pen')
def f(c):
    c.bg(B_FIELD, 30, 14, 36, .9, seed=51)
    with at(20, 30, -8): c.put(rect(-19, -13, 19, 17, 1), PAPER, 2); [c.flat(rect(-15, y, 15, y + 1.6), '8c9cc0', .4) for y in (-8, -2, 10)]
    c.fire(line([(2, 34), (16, 32), (31, 30)], [3, 5, 4]), E_RED, .9, halo='ff4d4d', hr=3, hk=.5)
    with at(31, 29, 38): c.put(poly((-3.4, -8), (3.4, -8), (.6, 0), (-.6, 0)), GOLD, 2); c.put(rect(-4.4, -34, 4.4, -8, 2), RED, 4); c.put(rect(-4.8, -13, 4.8, -10), GOLD, 1.4); c.flat(rect(1, -32, 2.4, -15), 'ffc0b0', .4)


@icon('square_lunch')
def f(c):
    c.bg(B_FIELD, 24, 18, 36, 1., rays=9, seed=52)
    c.put(rect(3, 26, 45, 45, 4), ramp('3c1420 7c2430 c44048 f07868 ffc0a8'), 4); c.put(rect(1, 23, 47, 29, 2.6), STEEL, 2)
    with at(24, 18, -9):
        c.put(poly((-17, 9), (0, -13), (18, 7)), ramp('6c4020 a87030 e0a850 f8d488 fff0c8'), 4); c.put(line([(-18, 8), (-9, 11), (0, 8), (9, 11), (18, 7)], 4.6), GREEN, 2); c.put(rect(-16, 10, 17, 13, 1), RED, 1.2); c.put(rect(-18, 13, 19, 18, 2), ramp('6c4020 a87030 e0a850 f8d488 fff0c8'), 2)
    c.twinkle(38, 9, 5, 'fffce0')


@icon('square_hat')
def f(c):
    c.bg(B_FIELD, 24, 20, 36, 1., rays=12, seed=53)
    c.put(blob((6, 31), (7, 18), (16, 9), (25, 7), (35, 11), (41, 21), (41, 31)), YEL, 10); c.put(blob((20, 31), (19, 16), (21, 6), (28, 6), (30, 16), (30, 31)), YEL, 3, v=.12)
    c.put(blob((1, 33), (8, 29), (26, 28), (42, 29), (47, 33), (42, 37), (24, 38), (6, 37)), YEL, 3); c.flat(line([(11, 25), (13, 17), (18, 12)], [1, 2.4, 1]), 'ffffff', .5); c.twinkle(14, 14, 6, 'ffffff')


@icon('square_weight')
def f(c):
    c.bg(B_FIELD, 24, 20, 36, .85, seed=54)
    for x in (12, 24, 36): c.flat(line([(x, 1), (x, 9)], [.6, 2]), 'fff8c0', .5)
    c.halo(ell(24, 23, 14), 'a0e8ff', 6, .5); c.put(ell(24, 23, 14.4, 13), ramp('144060 2470a0 4cb0dc 98e4f8 e8fcff ffffff'), 11, gloss=.3)
    c.put(blob((18, 27), (20, 20), (24, 25), (24, 17), (28, 24), (31, 20), (30, 28), (24, 30)), E_PINK, 2); c.flat(ell(18, 16, 3.6, 2, -35), 'ffffff', .3); c.put(rect(10, 34, 38, 39, 2), IRON, 2)
    crack(c, [(24, 39), (20, 43), (22, 48)], 2); crack(c, [(24, 40), (31, 42), (37, 47)], 2); crack(c, [(18, 40), (10, 42), (5, 47)], 1.6)


@icon('square_blow')
def f(c):
    c.bg(ramp('1c2814 344818 5c6c20 98982c d8c040 ffe878 fffcd0'), 30, 16, 40, 1.05, seed=55)
    pts = [(3, 44), (10, 25), (22, 30), (28, 12)]
    for a, b in zip(pts, pts[1:]):
        c.put(line([a, b], 6, False), YEL, 2); 
        for t in np.linspace(.15, .85, 5): x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; c.flat(ell(x, y, .8), '4c2410', .3)
    for x, y in pts[1:]: c.put(ell(x, y, 2.4), RED, 1.4)
    with at(27, 33, 40, 1.05): sword(c, 34, 9, glow='fff8a0')
    c.twinkle(45, 6, 6, 'ffffff')
