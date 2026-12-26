"""Icons of the Crystal set, of The Echo and of the Tuner Bat."""
from skillparts import *

PAINT = {}
B_CAVE = ramp('14122c 241f4c 3a3474 5a54a4 8078cc a8b0ec c8f0f4 f4ffff')
GEM = ramp('0c4450 188088 40bcb8 8cecdc d8fff4 ffffff')
VIOLET = ramp('2c1c5c 4c3890 7c60c8 ac98f0 dcd0ff ffffff')
ROCK = ramp('201c38 3c3860 645e90 948ec0 c8c4e8')
SALT = ramp('8478a8 bcb0d4 ece4f8 ffffff ffffff')
DUST = ramp('5c5490 8c84bc bcb4e0 e4dcf8 ffffff')
WING = ramp('2c1838 543060 885490 bc84bc e8bce0')


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


def prism(c, L=26, w=5, cols=GEM):
    """A crystal with its foot at the origin and its point up."""
    b = poly((-w, 0), (-w, -L * .72), (0, -L), (w, -L * .72), (w, 0)); c.put(b, cols, w * .8, sharp=True, v=-.06); c.put(b & rect(-w * .25, -L, w, 1), cols, w * .6, sharp=True, v=.16, out=None, lines=False)


def chisel(c, L=20):
    c.put(poly((-3, 0), (-3, -L * .8), (0, -L), (3, -L * .8), (3, 0)), STEEL, 2, sharp=True); c.put(rect(-4.4, -1, 4.4, 14, 2), WOOD, 2.4); c.put(rect(-5.4, 12.6, 5.4, 16, 1), GOLD, 1.4)


def fork(c, L=22):
    """A tuning fork that points up."""
    c.put(line([(0, 6), (0, 20)], 4), GOLD, 2); c.put(ell(0, 21, 3), GOLD, 1.6)
    c.put(arc(0, 0, 6.6, 0, 180, 4) | rect(-8.6, -L, -4.6, 1, 1.4) | rect(4.6, -L, 8.6, 1, 1.4), STEEL, 2, gloss=.3)


def waves(c, x, y, a0, a1, rs=(8, 13, 18), col='c8fff4'):
    for i, r in enumerate(rs): c.flat(arc(x, y, r, a0, a1, 2.6 - .5 * i), col, .5)


@icon('crystal_chisel')
def f(c):
    c.bg(B_CAVE, 16, 32, 36, 1., seed=241)
    with at(12, 47, -8, 1.): prism(c, 26, 7)
    with at(27, 20, 218): chisel(c, 16)
    c.twinkle(17, 29, 5)


@icon('crystal_chisel', 1)
def f(c):
    c.bg(B_CAVE, 24, 26, 38, 1.2, rays=10, seed=242)
    for x, a in ((17, -16), (31, 16)):
        with at(x, 48, a, 1.05): prism(c, 31, 7)
    with at(24, 10, 180, .8): chisel(c, 18)
    rays(c, 24, 25, 5, 13, 8, 3, 'fff0a8', 12)


@icon('crystal_bath')
def f(c):
    c.bg(B_CAVE, 24, 14, 38, 1.1, rays=8, seed=243); [c.flat(line([(x, 18), (x + 3 * a, 12), (x - 2 * a, 7), (x + a, 1)], [2.6, 2.2, 1]), 'f0ffff', .5) for x, a in ((15, 1), (33, -1))]
    c.put(blob((3, 28), (9, 42), (24, 45), (39, 42), (45, 28)) | rect(3, 25, 45, 31, 2), ROCK, 5); c.put(ell(24, 26, 19, 4.6), GEM, 1.8)
    with at(20, 27, -10, .7): prism(c, 24, 6, SALT)
    with at(30, 27, 14, .55): prism(c, 24, 6, SALT)
    for x, y in ((12, 24), (38, 25), (25, 28)): c.put(ell(x, y, 1.7), SALT, .8)


@icon('crystal_geode')
def f(c):
    c.bg(B_CAVE, 22, 26, 38, 1.15, rays=9, seed=244); m = ell(23, 26, 18.4, 17); c.put(m, ROCK, 7, tex=.2)
    k = ell(26, 25, 12.6, 12); c.put(k, SALT, 2); c.put(ell(26, 25, 10.6, 10), VIOLET, 2, v=-.12)
    for a in range(0, 360, 45):
        with at(26, 25, a): c.put(poly((-3, -10), (0, -2.6), (3, -10)), VIOLET if a % 90 else GEM, 1.6, sharp=True, out=None)
    c.twinkle(26, 25, 5)


@icon('crystal_fork')
def f(c):
    c.bg(B_CAVE, 28, 18, 36, 1., seed=245); waves(c, 27, 16, -62, 22); waves(c, 27, 16, 165, 250)
    with at(23, 24, 20): fork(c)


@icon('crystal_call')
def f(c):
    c.bg(B_CAVE, 14, 26, 38, 1.1, seed=246)
    with at(14, 27):
        c.put(poly((-9, -5), (7, -14), (7, 14), (-9, 5)), GOLD, 4, gloss=.3); c.put(ell(7, 0, 4.6, 14), GOLD, 1.8); c.put(ell(7.6, 0, 2.8, 11), LEATHER, 1.4)
    waves(c, 20, 27, -40, 40, (9, 15)); c.put(line([(42, 12), (45, 27), (36, 37), (29, 38)], 3.4), GEM, 1.4); c.put(poly((31, 31), (31, 45), (22, 38)), GEM, 1.6)


@icon('echo_hum')
def f(c):
    c.bg(B_CAVE, 24, 24, 38, 1., seed=247)
    for r, k in ((20, .35), (14.4, .6), (8.8, 1.)): c.put(ring(24, 24, r, 2.6 + k), DUST, 1.4, v=.3 * k - .2)
    c.put(ell(24, 24, 4), GEM, 2, gloss=.4)


@icon('echo_first')
def f(c):
    c.bg(B_CAVE, 26, 24, 38, 1.2, rays=10, seed=248); c.halo(ell(21, 25, 18, 17), 'c8fff4', 5, .6); c.put(ell(21, 25, 18, 17), DUST, 4); c.put(ell(21, 25, 13.6, 12.6), ramp('0c0c28 1c1840 34285c 4c3c7c'), 3)
    for x in (16, 25): c.put(poly((x - 3, 13), (x + 3, 13), (x, 21)), GEM, 1.6, sharp=True)
    c.put(poly((30, 20), (30, 30), (46, 25)) | rect(16, 23, 31, 27), GOLD, 2, gloss=.2)


@icon('bat_sip')
def f(c):
    c.bg(B_CAVE, 24, 18, 36, 1., seed=249)
    for s in (-1, 1): c.put(poly((24, 26), (24 + 9 * s, 13), (24 + 22 * s, 9), (24 + 20 * s, 21), (24 + 13 * s, 22), (24 + 10 * s, 30)), WING, 4)
    c.put(ell(24, 26, 9, 9.4), WING, 5)
    for s in (-1, 1): c.put(poly((24 + 3 * s, 19), (24 + 9 * s, 19), (24 + 8 * s, 9)), WING, 1.6); c.put(ell(24 + 3.6 * s, 25, 2.4), CREAM, 1); c.flat(ell(24 + 3.6 * s, 25.4, 1.1), '1c1028', .3)
    c.flat(poly((21, 31), (23, 31), (22, 35)) | poly((25, 31), (27, 31), (26, 35)), 'ffffff', .3)
    c.put(ell(12, 41, 4, 3), GEM, 1.6); c.put(line([(15.4, 41), (15.4, 30), (21, 33)], 2), GEM, .8)
