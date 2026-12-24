"""Icons of the Ritual set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


BRONZE = ramp('2c1a1c 57392a 8a6238 b98f4a e0c070 fbf0b8')
TOMB = ramp('1c2028 343a44 57606a 828c92 b0b8b4 e6e1cf')
G4 = ramp('38958f 7fe0c3 c4f8e6 ffffff')
DARK = '10262c'


@icon('ritual_bell')
def f(c):
    c.bg(B_RITUAL, 24, 28, 34, .85, seed=1)
    for a0, a1 in ((-52, 42), (138, 232)): c.fire(arc(24, 30, 21, a0, a1, [0, 3, 3.4, 3, 0]), G4[1:], .8, halo='7fe0c3', hr=4, hk=.5)
    with at(24, 25, 10):
        c.put(ell(0, 17, 4, 4), BRONZE, 3, v=-.12)
        c.put(line([(0, -10), (0, -20)], 5), WOOD, 2.6); c.put(ell(0, -21, 3.4), BRONZE, 2.6)
        c.put(blob((-5, -10), (5, -10), (8.6, -3), (9.6, 6), (15, 14), (13, 17.4), (0, 18.4), (-13, 17.4), (-15, 14), (-9.6, 6), (-8.6, -3)), BRONZE, 8, gloss=.2)
        c.flat(line([(-9.4, 6), (0, 8), (9.6, 6)], 1.4), BRONZE[1], .4); c.flat(line([(-13.6, 13.6), (0, 15), (13.6, 13.6)], 1.2), BRONZE[5], .36)
        crack(c, [(4, 18), (1, 12), (5, 8), (2, 3), (4, -2)], 2.4)


@icon('ritual_meal')
def f(c):
    c.bg(B_RITUAL, 24, 20, 34, .95, seed=2)
    c.halo(ell(24, 19, 10), '7fe0c3', 9, .6)
    c.fire(blob((14, 38), (18, 30), (12, 22), (14, 11), (24, 5), (34, 10), (36, 20), (31, 29), (34, 38)), GHOST[1:], 1.6)
    for s in (-1, 1): c.flat(ell(24.4 + s * 4.6, 16, 1.6, 2.3), DARK, .42)
    c.flat(arc(24.4, 19, 4, 20, 160, 1.7), DARK, .4)
    for s in (-1, 1): c.flat(ell(24.4 + s * 8, 20, 1.5, 1), 'ffb0c4', .4)
    for x, s in ((8, 1), (41, -1)): c.flat(line([(x, 30), (x + s * 2.6, 25), (x - s * 1.6, 20), (x + s, 15)], [.6, 2, 1.8, .4]), '7fe0c3', .4)
    c.put(ell(24, 33, 19, 4.4), CLAY, 1.6, v=-.18)
    c.fire(ell(24, 33.4, 15.6, 2.6), GHOST[1:4], 1)
    c.fire(blob((17, 34.6), (19, 28), (29, 28), (31.6, 34.6)), GHOST[2:5], 1.6)
    c.put(blob((5, 34), (14, 37), (24, 37.8), (34, 37), (43, 34), (39, 43), (31, 47), (17, 47), (9, 43)), CLAY, 5)
    c.flat(line([(9, 41), (24, 43.4), (39, 41)], 1.5), 'e6e1cf', .4)


@icon('ritual_call', 0)
def f(c):
    c.bg(B_RITUAL, 24, 26, 26, .55, seed=3)
    with at(24, 28): wisp(c, 10, lean=.3, hk=.5)


@icon('ritual_call', 1)
def f(c):
    c.bg(B_RITUAL, 24, 24, 32, .8, seed=4)
    for a0 in (200, 20): c.fire(arc(24, 24, 18, a0, a0 + 120, [0, 2.4, 4, 5]), GHOST[:4], .9, halo='7fe0c3', hr=4, hk=.4)
    with at(14, 31, -58): wisp(c, 9.4, lean=.4)
    with at(34, 17, 122): wisp(c, 9.4, lean=.4)
    for x, y in ((14, 31), (34, 17)): # the eyes stay upright
        c.fire(ell(x, y + 1, 6.6), GHOST[3:], 2.4)
        for s in (-1, 1): c.flat(ell(x + s * 3, y + .4, 1.4, 2.2), DARK, .42)


@icon('ritual_call', 2)
def f(c):
    c.bg(ramp('0c1015 141a26 35284e 4d3766 4a7a90 55b2a8 7fe0c3 c8fbe8'), 24, 26, 36, 1.05, rays=12, seed=5)
    for x, y, r in ((9.6, 27, 9), (38.4, 27, 9), (24, 25, 12)): c.halo(ell(x, y, r), 'b8f5e0', 6, .6)
    c.fire(line([(4, 39), (13, 43.4), (24, 45), (35, 43.4), (44, 39)], [1, 4.4, 5, 4.4, 1]), GHOST[2:], 1)
    g = GHOST[1:] + [(255, 255, 255)]
    with at(9.6, 28, -14): wisp(c, 8, g, lean=-.2, halo=None)
    with at(38.4, 28, 14): wisp(c, 8, g, lean=.2, halo=None)
    with at(24, 25): wisp(c, 11, g, halo=None, mouth=True)
    for x, y in ((24, 2), (5, 10), (43, 10)): c.twinkle(x, y, 2, 'e8fff6')


@icon('ritual_pact')
def f(c):
    c.bg(B_RITUAL, 24, 22, 32, 1.05, seed=6)
    c.halo(ell(24, 25, 9), '7fe0c3', 10, .6)
    B2 = ramp('2a3040 505c68 8a9a98 b8c8ba e2ead2 ffffff')
    bone(c, (52, 23), (37, 24.6), 5, B2); bone(c, (52, 32), (37, 30.6), 5, B2)
    c.put(blob((38, 20), (39, 33), (30, 35), (20, 33), (20, 20), (30, 18)), B2, 4)
    for i in range(4): # the fingers of the far hand come round below
        y = 33.6 + i * .8; x = 14.5 + i * 5
        c.put(line([(x + 3, 30), (x, y + 2), (x + 1, y + 6)], [4, 3.8, 3.2]), B2, 2)
    bone(c, (-4, 20), (11, 21.4), 5); bone(c, (-4, 29), (11, 28.6), 5)
    c.put(blob((9, 18), (18, 15), (27, 17), (28, 25), (22, 31), (10, 32)), BONE, 5)
    for p in ([(13, 19), (24, 19.6)], [(12, 23.6), (24, 24)], [(12, 28), (20, 28.4)]): c.flat(line(p, 1.1), BONE[1], .4)
    for i in range(4): # and those of the near hand lie over it
        y = 18 + i * 4.4
        c.put(line([(25 - i * .8, y), (32 - i * .6, y + .6)], [4.4, 3.8]), BONE, 2); c.put(line([(33 - i * .6, y + 1), (38.6 - i, y + 3)], [3.9, 3]), BONE, 1.8)
    c.put(line([(12, 17), (18, 11.6)], [4.6, 4]), BONE, 2); c.put(line([(19, 11), (27, 11.4)], [4.2, 3.2]), BONE, 2)


@icon('ritual_howl')
def f(c):
    c.bg(B_RITUAL, 30, 28, 36, .95, seed=7)
    for a, b, w in (((-2, 0), (30, 29), 24), ((10, -4), (36, 22), 13), ((-4, 14), (24, 38), 13), ((22, -2), (38, 22), 6), ((-2, 28), (20, 41), 6)): c.fire(line([a, b], [0, w * .55, w], False), GHOST[:4], 1.9, halo='7fe0c3', hr=4, hk=.3)
    with at(30, 30, -40):
        c.fire(blob((0, -15), (9, -13), (12.6, -3), (11, 8), (6, 15), (-6, 15), (-11, 8), (-12.6, -3), (-9, -13)), GHOST[2:], 1.5, out=GHOST[0])
        for s in (-1, 1): c.flat(blob((s * 2, -3), (s * 4, -11), (s * 9, -9.6), (s * 8, -2)), '0c1a22')
        c.flat(blob((0, .4), (4.6, 4), (4.4, 11), (0, 13.4), (-4.4, 11), (-4.6, 4)), '0c1a22')
        for s in (-1, 1): c.flat(ell(s * 5.8, -6, 1.1), '7fe0c3', .4)


@icon('ritual_ward')
def f(c):
    c.bg(B_RITUAL, 24, 24, 34, 1.0, seed=8)
    c.halo(rect(8, 6, 40, 46), '7fe0c3', 7, .6)
    c.put(blob((11, 48), (11, 16), (13, 8), (19, 4), (27, 4), (34, 8), (37, 16), (38, 48)), TOMB, 4, v=-.26, tex=.1)
    c.put(blob((8, 48), (8, 17), (10, 9), (17, 4), (25, 4), (32, 9), (34.6, 17), (35, 48)), TOMB, 3, tex=.13, seed=3)
    with at(21.4, 28, 0, 1.02):
        m = hand_mask()
        c.flat(grow(m, 1.1), TOMB[1]); c.fire(m, ramp('38958f 7fe0c3 d8fff0'), 1, halo='7fe0c3', hr=4, hk=.5)
    crack(c, [(33, 12), (29, 14), (30, 18)], 1.8); crack(c, [(9, 38), (13, 40), (12, 44)], 1.8)
    c.put(blob((-2, 45), (8, 42), (16, 44), (28, 43), (38, 42), (50, 45), (50, 52), (-2, 52)), ramp('14261f 23443a 3a6a50 5f9a6c'), 2)


@icon('ritual_urn')
def f(c):
    c.bg(B_RITUAL, 24, 12, 34, 1.0, rays=8, seed=9)
    c.fire(blob((17, 20), (14, 10), (19, 3), (17, -4), (32, -4), (30, 4), (35, 10), (31, 20)), GHOST[1:], 1.8, halo='7fe0c3', hr=6)
    with at(35, 9, 28):
        c.put(ell(0, -5.6, 2.6, 2.4), CLAY, 2); c.put(blob((-9, 1), (-6, -4), (0, -5), (6, -4), (9, 1), (0, 2)), CLAY, 3.4, v=.06)
    for s in (-1, 1): c.put(arc(24 + s * 14, 27, 5.4, -90 if s > 0 else 90, 90 if s > 0 else 270, 3.6), CLAY, 1.8, v=-.06)
    c.put(blob((15, 19), (33, 19), (34, 23), (40, 30), (38, 40), (31, 47), (17, 47), (10, 40), (8, 30), (14, 23)), CLAY, 9)
    c.put(ell(24, 19, 10.6, 3), CLAY, 1.6, v=.04); c.fire(ell(24, 19.2, 7.6, 1.6), GHOST[2:5], .8)
    for s in (-1, 1): c.flat(blob((24 + s * 3, 29), (24 + s * 5, 25), (24 + s * 10, 26.4), (24 + s * 8.6, 30)), '1a0c12')
    for s in (-1, 1): c.flat(ell(24 + s * 6.4, 27.8, 1.2), '7fe0c3', .4)
    c.flat(blob((24, 31), (29, 34), (29.4, 40), (24, 44.6), (18.6, 40), (19, 34)), '1a0c12')
    c.fire(blob((24, 35), (26.6, 38), (26, 41.6), (24, 43), (22, 41.6), (21.4, 38)), GHOST[:3], 1)
