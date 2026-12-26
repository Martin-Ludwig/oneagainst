"""Icons of the skills that only the foes of Low Tide have who sit very high or very deep."""
from skillparts import *

PAINT = {}
B_BATH = ramp('10204c 1a3870 2c5c9c 4c90c4 84c4e0 c4ecf4 f4ffff')
B_CLOUD = ramp('16163c 24245c 3c3c84 5c5cb0 8c8cd8 c4c4f4 f0f0ff')
DUCK = ramp('8c4c10 d88c1c ffcc34 ffe884 fffbd8')
FOAM = ramp('8ca0d4 c0d0f0 ecf4ff ffffff ffffff')
WATER = ramp('143c74 2468a4 3ca4d4 84dcf0 e0fcff')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('captain_kite')
def f(c):
    c.bg(B_CLOUD, 30, 14, 36, 1., seed=41)
    c.put(puff((6, 42, 9), (17, 45, 8), (30, 46, 8), (42, 43, 9)), ramp('24245c 3c3c84 5c5cb0 8c8cd8 c4c4f4'), 6)
    c.flat(line([(18, 28), (14, 34), (18, 38), (13, 43)], 1.4), 'f0f0ff', .8)
    A, B2 = ramp('10204c 24407c 4470b4 84acdc d4ecfc'), ramp('6a1430 a82440 dc4050 ff8a78 ffd0b0')
    with at(27, 17, 28, 1.02):
        T, R, B, L, O = (0, -16), (12.6, -3), (0, 16), (-12.6, -3), (0, -3); c.put(poly(T, R, B, L), A, 2)
        for q, k, v in (((T, R, O), A, .08), ((R, B, O), B2, 0), ((B, L, O), A, -.14), ((L, T, O), B2, .05)): c.put(poly(*q), k, 1.6, k=.6, v=v, lines=False)
        c.put(ring(0, -9, 2.4, 1.8), GOLD, 1); c.put(rect(-1, -7, 1, 5), GOLD, 1); c.put(arc(0, 1, 5, 20, 160, 2), GOLD, 1)
    c.fire(bolt([(46, 20), (38, 27), (42, 30), (31, 40)], 5.4), E_BOLT, .9, halo='ffe74a', hr=6, hk=.7); c.twinkle(12, 9, 5, 'fff8b0')


@icon('puddle_duck')
def f(c):
    c.bg(B_BATH, 24, 18, 36, 1., rays=10, seed=42)
    for x, y in ((3, 14), (1, 22), (5, 30)): c.flat(line([(x, y), (x + 9, y - 2)], 1.6), 'e4fcff', .5)
    with at(26, 26, -14, 1.12):
        c.put(blob((-14, -1), (-12, 9), (0, 13), (12, 9), (13, 1), (4, -1), (-5, 1), (-12, -6)), DUCK, 5, v=.05); c.put(ell(7, -7, 8.2, 7.6), DUCK, 5, v=.06)
        c.put(blob((13, -8), (21, -6), (20, -2.6), (13, -3)), ramp('8c2414 d04820 ff8038 ffc088'), 1.6); c.put(blob((-8, 2), (4, 1), (2, 8), (-6, 7)), DUCK, 2.4, v=-.05); c.put(ell(9.6, -9, 1.8, 2.3), ramp('14101c 14101c 2c2838'), 1); c.flat(ell(10.2, -9.8, .8), 'ffffff', 1)
    c.twinkle(11, 9, 4, 'ffffff')


@icon('puddle_bubbles')
def f(c):
    c.bg(B_BATH, 24, 26, 36, 1.05, seed=43)
    for x, y, r, col in ((17, 28, 12, 'ffb8e4'), (34, 17, 9, 'b8f0ff'), (36, 36, 7, 'ffe4a8'), (16, 8, 5, 'c8ffd8'), (43, 27, 3, 'ffffff')):
        c.halo(ell(x, y, r), col, 5, .5); c.flat(ell(x, y, r), mix('4c90c4', col, .45), .6); c.flat(ring(x, y, r - .4, 1.7), col, .5); c.flat(arc(x, y, r - 3, 190, 262, 2.2), 'ffffff', .5); c.flat(ell(x + r * .4, y + r * .42, max(r * .13, .8)), 'ffffff', .6)
    c.motes(8, 'ffffff b8f0ff', 5)


@icon('puddle_spoon')
def f(c):
    c.bg(B_BATH, 26, 18, 36, 1., rays=9, seed=44)
    c.put(blob((-2, 40), (8, 36), (18, 40), (28, 36), (38, 40), (50, 36), (50, 52), (-2, 52)), WATER, 4)
    with at(25, 22, 38, 1.06):
        c.put(line([(0, 22), (0, 0)], [4.4, 2.6], False), STEEL, 1.6); c.put(ell(0, -11, 7.6, 10.4), STEEL, 3); c.flat(ell(.4, -10.6, 5, 7.6), '6c84b8', .5); c.flat(ell(1.6, -8.4, 3.4, 5), '3ca4d4', .5); c.flat(line([(-3, -15), (-3.4, -9)], 1.4), 'ffffff', .6)
    for x, y in ((40, 27), (12, 13), (34, 34)): droplet(c, x, y, 2.6, WATER)


@icon('puddle_water')
def f(c):
    c.bg(B_BATH, 24, 14, 36, 1.05, seed=45)
    c.put(blob((-4, 26), (3, 13), (14, 5), (27, 5), (36, 12), (37, 20), (31, 24), (28, 18), (21, 17), (19, 27), (26, 36), (40, 38), (52, 32), (52, 54), (-4, 54)), WATER, 7, v=.03)
    for p in ([(1, 38), (7, 23), (17, 13)], [(9, 44), (12, 30), (18, 22)], [(20, 44), (32, 45), (46, 40)]): c.flat(line(p, 1.6), 'c4f4ff', .5)
    c.put(puff((14, 6, 4), (21, 4, 4.4), (28, 5.6, 4.2), (34, 10, 4), (36.6, 16, 3.6), (33, 22, 3)), FOAM, 2)
    for x, y in ((41, 8), (44, 17), (40, 26)): droplet(c, x, y, 2, WATER)
