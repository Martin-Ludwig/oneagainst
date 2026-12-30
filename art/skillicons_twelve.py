"""Icons from the clock tower: hands, alarm clocks, and things that somebody forgot on Thursday."""
import numpy as np
from skillicons_cherry import *

OWN = {}
B_NITE = ramp('141838 283468 48589c 7c90cc b8c8f0 ffffff')
B_BRAS = ramp('3c2438 6c4450 a87058 dca870 fce4a8 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def hand_(c, x, y, a, L, w, ram, tip=10):
    t = np.radians(a); q = lambda u, v: (x + u * np.sin(t) + v * np.cos(t), y - u * np.cos(t) + v * np.sin(t)); c.put(poly(q(0, -w), q(0, w), q(L - tip, w), q(L - tip, -w)), ram, 1); c.put(poly(q(L - tip - 2, -w * 3), q(L, 0), q(L - tip - 2, w * 3)), ram, 2)


def clock_(c, x, y, r, face=PAPER, rim=GOLD): c.put(ell(x, y, r, r), rim, 3); c.put(ell(x, y, r * .78, r * .78), face, 1); [c.flat(ell(x + r * .64 * np.sin(i * 1.5708), y + r * .64 * np.cos(i * 1.5708), 1.1, 1.1), '4c3860') for i in range(4)]


@icon('lastminute_hands', 0)
def f(c): c.bg(B_NITE, 24, 24, 42, 1.4, seed=5701); hand_(c, 6, 43, 46, 52, 2.6, GOLD, 17); c.put(ell(9, 40, 6, 6), QUILT, 2); c.flat(ell(9, 40, 2, 2), 'fffbe0')


@icon('lastminute_hands', 1)
def f(c): c.bg(B_NITE, 24, 14, 42, 1.4, rays=11, seed=5702); hand_(c, 24, 42, 20, 32, 3.2, STEEL, 12); hand_(c, 24, 42, -8, 40, 2.4, GOLD, 13); c.put(ell(24, 41, 5.4, 5.4), QUILT, 2)


@icon('lastminute_five')
def f(c): c.bg(B_NITE, 24, 24, 42, 1.4, seed=5703); [c.put(line([(24 + 9 * s, 38), (24 + 13 * s, 45)], 4), GOLD, 1) for s in (-1, 1)]; clock_(c, 24, 29, 15.4); c.flat(line([(24, 29), (18, 31)], 2.2), '3c2c58'); c.flat(line([(24, 29), (24, 20)], 2.2), '3c2c58'); c.put(poly((11, 19), (15, 5), (30, 2), (44, 12), (40, 16), (33, 11), (37, 19)), VIOL, 3); c.put(poly((9, 17), (39, 17), (39, 22), (9, 22)), PAPER, 1); c.put(ell(42, 16, 4, 4), PAPER, 1)


@icon('lastminute_alarm')
def f(c):
    c.bg(B_ROSE, 24, 26, 42, 1.4, rays=13, seed=5704); [c.put(line([(24 + 9 * s, 38), (24 + 13 * s, 45)], 4), TEALR, 1) for s in (-1, 1)]; [c.put(ell(24 + 10 * s, 12, 7.6, 6), GOLD, 2) for s in (-1, 1)]; c.put(poly((22, 4), (26, 4), (26, 13), (22, 13)), STEEL, 1); clock_(c, 24, 28, 15, rim=TEALR); c.flat(line([(24, 28), (19, 21)], 2.2), '3c2c58'); c.flat(line([(24, 28), (31, 25)], 2.2), '3c2c58')
    [c.flat(line(p, 2.4), 'fffbe0') for p in ([(6, 8), (2, 4)], [(5, 17), (0, 17)], [(42, 8), (46, 4)], [(43, 17), (48, 17)])]


@icon('lastminute_twelve')
def f(c): c.bg(B_NITE, 24, 24, 42, 1.4, seed=5705); c.put(line([(24, 3), (24, 10)], 4), GOLD, 1); c.put(poly((17, 11), (31, 11), (35, 26), (40, 34), (8, 34), (13, 26)), GOLD, 5); c.put(poly((7, 33), (41, 33), (41, 37), (7, 37)), GOLD, 1); c.put(ell(24, 40, 4.4, 4.4), CRUST, 1); [c.flat(ell(24 + 20.6 * np.sin(i * .5236), 24 - 20.6 * np.cos(i * .5236), 1.9, 1.9), 'fff4b8') for i in range(12)]


@icon('lastminute_gown')
def f(c):
    c.bg(B_MORN, 24, 24, 42, 1.4, seed=5706); c.put(poly((16, 6), (32, 6), (45, 17), (39, 27), (35, 23), (37, 45), (11, 45), (13, 23), (9, 27), (3, 17)), TEALR, 4); [c.flat(line([(x, 10 + abs(x - 24) * .3), (x + (x - 24) * .12, 43)], 2), 'f0fffa') for x in (15, 19.6, 28.4, 33)]; c.put(poly((18, 5), (24, 24), (30, 5), (35, 7), (26, 29), (22, 29), (13, 7)), VIOL, 1); c.put(poly((12, 27), (36, 27), (36, 32), (12, 32)), GOLD, 1); c.put(line([(27, 31), (30, 40)], 3), GOLD, .6)


@icon('timepile_umbrella')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5707); c.put(line([(24, 18), (24, 40), (28, 43), (32, 40)], 3), PLANK, 1); m = lambda a, b: poly((24, 25), *[(24 + 21 * np.cos(np.pi * (1 - t)), 25 - 20 * np.sin(np.pi * (1 - t))) for t in np.linspace(a, b, 7)])
    [c.put(m(i / 4, (i + 1) / 4), FIRE if i % 2 else PINKR, 2) for i in range(4)]; c.put(line([(24, 2), (24, 6)], 2.6), PLANK, .6); [c.flat(line([(x, y), (x - 1.6, y + 5)], 1.8), 'e0f8ff') for x, y in ((8, 32), (14, 39), (38, 31), (42, 40), (4, 6), (43, 5))]


@icon('timepile_snow')
def f(c): c.bg(B_MEAD, 24, 24, 42, 1.4, seed=5708); [c.put(ell(x, y, a, b), PAPER if i < 3 else QUILT, 2) for i, (x, y, a, b) in enumerate(((14, 15, 9.4, 7.4), (34, 16, 9.4, 7), (24, 11, 11, 9)))]; c.put(poly((7, 17), (41, 17), (37, 22), (11, 22)), PAPER, 1); [c.flat(ell(x, y, 2, 2), 'ffffff') for x, y in ((13, 27), (22, 30), (31, 26), (17, 35), (28, 35), (36, 33))]; c.put(ell(24, 44, 15, 5.4), PAPER, 2)


@icon('timepile_luggage')
def f(c):
    def case(x, y, w, h, a, ram): t = np.radians(a); q = lambda u, v: (x + u * np.cos(t) - v * np.sin(t), y + u * np.sin(t) + v * np.cos(t)); c.put(poly(q(-4, -h - 4), q(4, -h - 4), q(4, -h), q(-4, -h)), PLANK, .6); c.put(poly(q(-w, -h), q(w, -h), q(w, h), q(-w, h)), ram, 3); [c.put(poly(q(u - 1.5, -h), q(u + 1.5, -h), q(u + 1.5, h), q(u - 1.5, h)), GOLD, .5) for u in (-w * .55, w * .55)]
    c.bg(B_BRAS, 24, 24, 42, 1.4, seed=5709); case(34, 12, 9, 6, 24, VIOL); case(15, 20, 10, 6.6, -18, TEALR); case(29, 37, 13, 7.4, 7, FIRE); [c.flat(line([(x, y), (x - 1, y + 7)], 2), 'fffbe0') for x, y in ((6, 3), (19, 2), (45, 23))]


@icon('timepile_egg')
def f(c): c.bg(B_MORN, 24, 24, 42, 1.4, seed=5710); c.put(ell(24, 37, 22, 7), STEEL, 2); c.put(poly((7, 19), (12, 12), (36, 12), (41, 19), (38, 37), (10, 37)), CRUST, 3); c.put(poly((11, 20), (14, 16), (34, 16), (37, 20), (34, 33), (14, 33)), PLANK, 1); [c.put(ell(x, y, a, b), PAPER, 1) for x, y, a, b in ((21, 24, 11, 7.4), (30, 27, 7, 5.4))]; c.put(ell(22, 23, 5.6, 5), GOLD, 3); c.flat(ell(20.4, 21.4, 1.6, 1.2), 'fffff0')


@icon('timepile_queue')
def f(c):
    c.bg(B_BRAS, 24, 20, 42, 1.4, seed=5711)
    for x, h, ram, sk in ((39, 5, VIOL, PLANK), (25, 0, TEALR, CRUST), (10, -5, FIRE, PLANK)): c.put(poly((x - 5.6, 46), (x - 6.4, 29 + h), (x, 25 + h), (x + 6.4, 29 + h), (x + 5.6, 46)), ram, 3); c.put(ell(x, 20 + h, 5.6, 5.8), sk, 2)
    c.flat(line([(2, 46), (46, 46)], 2), 'fce4a8'); [c.flat(ell(8 + 3.4 * i, 6, 1.2, 1.2), 'fffbe0') for i in range(3)]
