"""Icons from the first morning: chalk, cake, hats and a second chair."""
import numpy as np
from skillicons_knock import *

OWN = {}
B_MORN = ramp('2c6c94 5ca4c4 9cd0dc d4f0ec fff8dc ffffff')
B_MEAD = ramp('2c5c38 54904c 8cbc64 c4e090 f0fcc4 ffffff')
TEALR = ramp('1c5c5c 2c9488 68ccb4 b4f0d8 f0fffa')
PINKR = ramp('8c3460 c86090 f0a0bc fcd8e4 ffffff')
VIOL = ramp('4c2c6c 7c50a0 ac84cc dcc0f0 faf0ff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def hat_(c, x, y, k, ram, a=0.):
    t = np.radians(a); q = lambda u, v: (x + k * (u * np.cos(t) - v * np.sin(t)), y + k * (u * np.sin(t) + v * np.cos(t))); c.put(poly(q(-6, 1), q(-5.4, -9), q(5.4, -9), q(6, 1)), ram, 2 * k); c.put(poly(q(-6, 1), q(-5.8, -2.6), q(5.8, -2.6), q(6, 1)), GOLD, .6); c.put(poly(q(-10, 0), q(10, 0), q(9, 3), q(-9, 3)), ram, 1)


@icon('villagebefore_line')
def f(c): c.bg(B_MEAD, 24, 20, 42, 1.4, seed=5601); c.put(poly((2, 34), (46, 25), (46, 31), (2, 41)), PAPER, 1); [c.flat(ell(x, y, 1.4, 1), 'ffffff') for x, y in ((9, 43), (22, 41), (35, 34), (43, 22))]; c.put(poly((27, 5), (36, 2), (40, 10), (31, 26), (25, 28), (24, 21)), PAPER, 3); c.put(poly((27, 5), (36, 2), (40, 10), (36, 17), (25.6, 13)), QUILT, 2)


@icon('villagebefore_ribbon')
def f(c):
    c.bg(B_MORN, 24, 20, 42, 1.4, rays=11, seed=5602); [c.put(poly((24 + s * 2, 24), (24 + s * 12, 24), (24 + s * 15, 46), (24 + s * 9.4, 41), (24 + s * 4, 46)), JAM, 2) for s in (-1, 1)]
    for i in range(10): a = i * .6283; c.put(ell(24 + 11 * np.cos(a), 19 + 11 * np.sin(a), 5.2, 5.2), JAM, 1)
    c.put(ell(24, 19, 9.4, 9.4), GOLD, 2); c.flat(poly(*[(24 + (6 if i % 2 == 0 else 2.6) * np.sin(i * .6283), 19 - (6 if i % 2 == 0 else 2.6) * np.cos(i * .6283)) for i in range(10)]), 'fffbe0')


@icon('villagebefore_slice')
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5603); c.put(poly((3, 27), (31, 16), (44, 26), (44, 42), (3, 40)), CRUST, 3); c.put(poly((3, 31), (44, 32), (44, 36.6), (3, 35)), PINKR, 1); c.put(poly((3, 27), (31, 15), (44, 25), (44, 29), (3, 30)), PAPER, 2); c.put(ell(27, 14, 6.4, 6.4), PINKR, 2); c.flat(ell(25, 12, 1.8, 1.6), 'ffffff'); c.put(line([(28, 9), (33, 3)], 1.8), LEAF, .6)


@icon('villagebefore_pin')
def f(c): c.bg(B_MEAD, 24, 24, 42, 1.4, seed=5604); c.put(line([(5, 41), (12, 35)], 5.6), TEALR, 1); c.put(line([(43, 7), (36, 13)], 5.6), TEALR, 1); c.put(poly((7, 32), (31, 7), (41, 16), (17, 42)), PLANK, 5); c.flat(line([(13, 32), (32, 12)], 2), 'fce4b4'); [c.put(ell(x, y, r, r * .8), PAPER, 1) for x, y, r in ((30, 21, 4), (19, 33, 3))]; [c.flat(line(p, 2.2), 'fffff0') for p in ([(3, 22), (9, 16)], [(8, 11), (14, 5)], [(35, 44), (42, 37)])]


@icon('villagebefore_fence')
def f(c):
    c.bg(B_MORN, 24, 20, 42, 1.4, seed=5605); [c.put(poly((0, y), (48, y), (48, y + 5), (0, y + 5)), PAPER, 1) for y in (22, 34)]; [c.put(poly((x, 45), (x, 14), (x + 4.4, 8), (x + 8.8, 14), (x + 8.8, 45)), PAPER, 2) for x in (3, 15, 27, 39)]; [c.flat(ell(x, y, 2.6, 2.6), k) for x, y, k in ((13.6, 42, 'f0a0c0'), (36, 43, 'f8c850'), (25.6, 42, '6c98d8'))]


@icon('firstrow_cheer')
def f(c):
    c.bg(B_ROSE, 34, 18, 42, 1.4, rays=9, seed=5606); c.put(poly((6, 27), (28, 9), (36, 34), (10, 35)), GOLD, 4); c.put(poly((26, 7), (31, 7), (39, 35), (34, 37)), TEALR, 1); c.put(poly((13, 35), (20, 35), (22, 45), (16, 46)), TEALR, 1); c.put(ell(7.4, 31, 4.4, 5.4), TEALR, 1)
    for x, y, r in ((38, 8, 5.4), (43, 21, 4), (31, 43, 3.6)): c.put(poly(*[(x + (r if i % 2 == 0 else r * .45) * np.sin(i * .6283), y - (r if i % 2 == 0 else r * .45) * np.cos(i * .6283)) for i in range(10)]), PAPER, .6)


@icon('firstrow_hats')
def f(c): c.bg(B_MORN, 24, 26, 42, 1.4, seed=5607); hat_(c, 14, 14, 1.05, QUILT, -18); hat_(c, 35, 18, 1.1, VIOL, 16); hat_(c, 12, 34, .95, TEALR, 12); hat_(c, 30, 41, 1.1, PLANK, -10); [c.flat(line([(x, y), (x, y + 5)], 1.8), 'ffffff') for x, y in ((24, 20), (22, 4), (44, 30), (43, 4))]


@icon('firstrow_seat')
def f(c): c.bg(B_MEAD, 24, 20, 42, 1.4, seed=5608); [c.put(poly((x, 14), (x + 4, 14), (x + 4, 44), (x, 44)), PLANK, 1) for x in (5, 39)]; [c.put(poly((2, y), (46, y), (46, y + 7), (2, y + 7)), CRUST, 2) for y in (10, 19)]; c.put(poly((1, 33), (47, 33), (47, 38), (1, 38)), CRUST, 2); c.put(poly((5, 27), (22, 27), (23, 33), (4, 33)), TEALR, 2); c.put(poly((26, 27), (43, 27), (44, 33), (25, 33)), PINKR, 2)


@icon('firstrow_water')
def f(c): c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5609); c.put(poly((10, 5), (38, 5), (34, 44), (14, 44)), GLASS, 2); c.put(poly((12, 17), (36, 17), (33, 42), (15, 42)), QUILT, 3); c.put(ell(24, 17, 12, 2.6), GLASS, 1); [c.flat(ell(x, y, r, r), 'ecfcff') for x, y, r in ((20, 27, 1.6), (28, 33, 2), (24, 22.6, 1.2))]; c.flat(line([(14, 9), (16.6, 38)], 2.2), 'ffffff')


@icon('firstrow_chair')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5610); c.put(line([(12, 44), (31, 6)], 3.4), STEEL, 1); c.put(line([(20, 45), (36, 9)], 3.4), STEEL, 1); c.put(poly((24, 9), (33, 3), (39, 7), (30, 16)), TEALR, 2); c.put(poly((13, 30), (24, 20), (31, 24), (21, 35)), TEALR, 2); [c.flat(line(p, 2.4), 'fffbe0') for p in ([(6, 12), (13, 16)], [(3, 24), (10, 25)], [(41, 27), (46, 24)], [(38, 36), (45, 38)])]
