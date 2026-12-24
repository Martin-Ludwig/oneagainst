"""Icons of the Storm set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


@icon('storm_spark')
def f(c):
    c.bg(B_STORM, 34, 14, 32, .85, seed=1)
    c.put(line([(-4, 52), (8, 40)], [17, 16]), BLUE, 6, v=-.05); c.put(rect(2, 34, 14, 40, 2), BLUE, 2, v=.1)
    c.put(blob((6, 30), (14, 24), (22, 27), (24, 35), (19, 43), (10, 44), (5, 38)), SKIN, 5)
    c.put(line([(17, 31), (24, 25), (31, 18)], [8.6, 7.6, 6.4]), SKIN, 3.6, v=.03)
    for a, b in (((21, 33), (27, 34)), ((19, 37.6), (25, 39)), ((16, 41.6), (21, 43))): c.put(line([a, b], [6, 5]), SKIN, 2.6)
    c.put(line([(9, 32), (15, 27.6), (20, 29)], [6, 5.4, 4.6]), SKIN, 2.6, v=.06)
    c.flat(ell(31.6, 16.4, 1.9, 1.5, -45), 'ffecc9', .4)
    c.halo(ell(34, 14, 3), 'ffe74a', 9, .8)
    c.fire(bolt([(33, 15), (39, 14), (37, 9), (45, 3)], 3.4), E_BOLT[1:], .8, th=.36); c.fire(bolt([(33, 14), (31, 9), (34, 7), (31, 2)], 2), E_BOLT[1:3], .8, th=.34); c.fire(bolt([(34, 16), (39, 20), (42, 18), (45, 22)], 2), E_BOLT[1:3], .8, th=.34)
    c.twinkle(33, 14, 3, 'fff8b0')


@icon('storm_rain')
def f(c):
    c.bg(B_STORM, 24, 16, 34, .8, seed=2)
    c.halo(puff((14, 17, 8), (24, 13, 10), (35, 17, 8)), 'ffc84a', 7, .5)
    G = ramp('a85a24 d9923a f8c45a ffe58a fffbdc')
    c.put(puff((11, 19, 7.4), (21, 12, 9.4), (32, 13.6, 8), (39, 20, 6.4), (25, 20, 8)) | rect(9, 18, 41, 26.6, 5), G, 7)
    c.flat(line([(14, 21), (18, 18.6), (22, 20)], [.6, 1.6, .6]), G[1], .4); c.flat(line([(28, 19), (32, 17.6), (35, 20)], [.6, 1.6, .6]), G[1], .4)
    for x, y in ((10, 35), (17.4, 42), (24, 34.6), (31, 42), (38, 35)): droplet(c, x, y, 2.9, ramp('b0501c f08a3a ffc46a fff0b8 ffffff'))


@icon('storm_bolt', 0)
def f(c):
    c.bg(B_STORM, 24, 24, 28, .55, seed=3)
    c.fire(bolt([(31, 1), (20, 19), (28, 21), (17, 46)], 4.4), E_BOLT, .8, halo='6c7bff', hr=5, hk=.6)


@icon('storm_bolt', 1)
def f(c):
    c.bg(B_STORM, 24, 24, 34, .85, seed=4)
    c.fire(bolt([(26, 21), (36, 27), (34, 33), (43, 42)], 4.4), E_BOLT, .9, halo='6c7bff', hr=4, hk=.5); c.fire(bolt([(22, 18), (12, 20), (12, 27), (4, 33)], 3.6), E_BOLT, .9, halo='6c7bff', hr=4, hk=.5)
    c.fire(bolt([(33, -1), (20, 19), (28, 21), (16, 47)], 8.4), E_BOLT, 1.1, halo='8a96ff', hr=7, hk=.8)


@icon('storm_bolt', 2)
def f(c):
    c.bg(ramp('121832 1b2447 2c3a72 4655ac 6c7bff a5b4ff e8f0ff'), 24, 22, 40, 1.05, seed=5)
    cl = ramp('121832 1f2a58 34448a 5a6cd0 8a9aff')
    c.put(puff((3, 3, 9), (12, 1, 7), (2, 14, 6)), cl, 6); c.put(puff((45, 3, 9), (37, 1, 6), (47, 14, 6)), cl, 6)
    for p, w in (([(25, 18), (37, 20), (36, 27), (47, 31)], 6), ([(21, 14), (10, 18), (12, 25), (1, 29)], 6), ([(24, 28), (34, 34), (33, 40), (42, 47)], 5), ([(22, 28), (12, 34), (13, 40), (5, 47)], 5)): c.fire(bolt(p, w), E_BOLT, .9, halo='a5b4ff', hr=4, hk=.6)
    c.fire(poly((19, -2), (39, -2), (30, 13), (40, 13), (29, 29), (37, 29), (19, 51), (22, 35), (12, 35), (20, 20), (10, 20)), ramp('6c7bff ffe74a fff8b0 ffffff'), 1.3, halo='e8f0ff', hr=9, hk=.9)
    c.fire(blob((8, 50), (16, 44), (24, 41), (32, 44), (40, 50)), ramp('ffe74a fff8b0 ffffff'), 1.3)
    c.motes(8, 'ffffff ffe74a', 5)


@icon('storm_kite')
def f(c):
    c.bg(B_STORM, 14, 10, 36, .85, seed=6)
    c.flat(line([(20, 33), (17, 38), (12, 37), (9, 40)], 1.3), 'e8f0ff', .34); c.flat(line([(20, 33), (26, 41), (34, 38), (44, 45)], 1.3), 'e8f0ff', .34)
    K1, K2 = ramp('6a1430 a82440 dc4050 ff8a78 ffd0b0'), ramp('7a4a10 c88a20 ffd23a fff08a ffffff')
    with at(27, 17, 22, 1.02):
        T, R, B, L = (0, -16), (12.6, -3), (0, 18), (-12.6, -3); O = (0, -3)
        c.put(poly(T, R, B, L), K1, 2)
        for q, k, v in (((T, R, O), K2, .05), ((R, B, O), K1, -.02), ((B, L, O), K2, -.14), ((L, T, O), K1, .05)): c.put(poly(*q), k, 1.6, k=.6, v=v, lines=False)
        for a, b in ((T, B), (L, R)): c.flat(line([a, b], 1.5), '4a2620', .4)
    for x, y, a in ((28, 41, 10), (35.6, 38.6, 24), (43, 43.6, 36)): # bows of the tail
        with at(x, y, a): c.put(poly((-3.6, -2), (0, 0), (-3.6, 2)) | poly((3.6, -2), (0, 0), (3.6, 2)), K1, 1.2, v=.1)
    with at(9, 41, 14):
        c.put(ring(0, -1.4, 2.8, 2.2), GOLD, 1.2); c.put(rect(-1.1, 1, 1.1, 8), GOLD, 1); c.put(rect(.6, 4.6, 3.6, 6), GOLD, .8); c.put(rect(.6, 6.8, 3, 8), GOLD, .8)
    c.fire(bolt([(6, -2), (13, 7), (18, 5), (31, 4)], 5.4), E_BOLT, .9, halo='ffe74a', hr=6, hk=.7)
    c.twinkle(32, 4, 5, 'fff8b0')


@icon('storm_sail')
def f(c):
    c.bg(B_STORM, 34, 16, 38, .95, seed=7)
    c.put(rect(-2, 43, 50, 50), ramp('121832 1b2447 2c3a72 4655ac'), 2); 
    c.put(rect(15.4, 0, 19, 46, 1), WOOD, 2)
    S = ramp('5a5a8a 9a94b8 d6cfd8 f6f0e4 ffffff')
    m = blob((13, 8), (13, 8), (30, 8), (41, 5), (41, 5), (45, 14), (45.6, 25), (41, 36), (41, 36), (30, 40), (14, 39), (14, 39), (20, 30), (21, 20))
    c.put(m, S, 11)
    for x in (24, 32): c.flat(line([(x - 2, 8.4), (x + 5, 22), (x - 1, 39)], 1.1), S[1], .4)
    c.put(blob((21, 20), (30, 18.6), (45, 17), (45.6, 26), (31, 28), (20, 29.4)) & m, ramp('9c4a14 d9822a ffb52e ffdc7a'), 11, out=None)
    c.put(line([(9, 8.6), (45, 3.6)], 3.4, False), WOOD, 1.6); c.put(line([(10, 40), (44, 37)], 3, False), WOOD, 1.6)
    for y, L, r in ((14, 14, 3.4), (24, 16, 3.8), (34, 13, 3.2)):
        p = [(-1, y), (L * .6, y)] + arcpts(L, y - r, r, 90, -200, n=12); c.flat(line(p, [1.2, 2.2, 1.8, 1]), 'e8f0ff', .4)


@icon('storm_eye')
def f(c):
    c.bg(B_STORM, 24, 24, 34, .7, seed=8)
    for a0 in (0, 120, 240): # three arms of cloud
        for i in range(9):
            t = i / 8; r = 24 - 13.6 * t; a = math.radians(a0 + 205 * t); c.put(ell(24 + r * math.cos(a), 24 + r * math.sin(a), 6.4 - 2.2 * t), CLOUD, 5, v=-.24 + .2 * t, out='121832' if i < 1 else None)
    c.halo(ell(24, 24, 8), 'ffe74a', 6, .6)
    for a0 in (30, 150, 270): c.flat(line([(24 + r * math.cos(math.radians(a0 + 11 * (24 - r))), 24 + r * math.sin(math.radians(a0 + 11 * (24 - r)))) for r in np.linspace(23, 9, 12)], [.8, 2, 1]), '1b2447', .4)
    c.put(ell(24, 24, 8.6), ramp('1b2447 2c3a72 4655ac'), 3)
    c.fire(ell(24, 24, 7), ramp('6c7bff a5e0ff e8f8ff ffffff'), 1.3)
    c.flat(ell(24, 24, 2.4), 'ffe74a'); c.px(24, 23, 'ffffff')
