"""Icons from the icebox: an ice cube down the collar, one spoon of yellow sorbet, and a lemon that somebody has bitten."""
import numpy as np
from skillicons_pinch import *

OWN = {}
ICE = ramp('2c5484 5c94c4 98ccec d0f0fc ffffff ffffff')
LEM = ramp('8c5c14 d49c24 f8d03c fff080 fffcd8 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('icebox_cube')
def f(c):
    c.bg(B_ROSE, 24, 14, 42, 1.4, rays=9, seed=6101); c.put(poly((13, 26), (35, 26), (34, 49), (14, 49)), SKN, 4); c.put(poly((0, 34), (13, 27), (21, 47), (0, 49)), TEALR, 3); c.put(poly((48, 34), (35, 27), (27, 47), (48, 49)), TEALR, 3); c.put(poly((14, 8), (30, 4), (35, 19), (19, 24)), ICE, 4); c.flat(line([(17.4, 11), (27, 8.4)], 2), 'ffffff'); [c.flat(line(q, 1.6), 'fffaf0') for q in ([(7, 6), (9, 14)], [(41, 4), (40, 12)], [(12, 20), (13, 24)])]


@icon('icebox_spoonful')
def f(c):
    c.bg(B_NITE, 28, 18, 42, 1.4, rays=11, seed=6102); c.put(line([(2, 46), (24, 28)], 6), STEEL, 2); c.put(ell(30, 23, 15, 10), STEEL, 4); c.put(ell(30, 17, 13, 11), LEM, 6); c.put(ell(26, 12, 4, 2.4), LEM, 1); [c.put(ell(x, y, 1.8, 1.8), ICE, .8) for x, y in ((8, 12), (13, 25), (41, 38), (31, 40))]


@icon('icebox_lemon')
def f(c):
    c.bg(B_MEAD, 24, 24, 42, 1.4, seed=6103); body = ell(23, 25, 19, 15) | ell(42, 24, 5, 4) | ell(5, 26, 4.6, 3.6)
    bite = ell(34, 13, 7, 6.4) | ell(26, 9, 5.6, 5.4) | ell(40, 20, 5.4, 5.4) | poly((22, 0), (48, 0), (48, 18), (36, 12))
    c.put(body & ~bite, LEM, 7); rim = (ell(33, 14, 11.4, 10.6) | ell(25, 11, 8.6, 8.4) | ell(38, 22, 8.6, 8)) & body & ~bite; c.flat(rim, 'fffbe0'); [c.flat(line(q, 1.4), 'f0c43c') for q in ([(24, 15), (22, 19)], [(31, 20), (29, 24)], [(35, 26), (34, 30)])]; c.put(poly((7, 13), (17, 4), (20, 12)), GREEN, 2)


@icon('icebox_door')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, rays=9, seed=6104); c.put(poly((7, 3), (41, 3), (41, 46), (7, 46)), ICE, 3); c.put(poly((12, 9), (36, 9), (36, 46), (12, 46)), STEEL, 3); c.put(poly((16, 14), (32, 14), (32, 24), (16, 24)), ICE, 2); c.put(poly((25, 28), (38, 28), (38, 33), (25, 33)), GOLD, 1.4); [c.put(poly((x, 2), (x + 7, 2), (x + 3.5, 2 + h)), PAPER, 1) for x, h in ((7, 11), (14, 7), (22, 10), (29, 7), (35, 12))]; c.put(poly((3, 49), (9, 42), (20, 44), (31, 41), (45, 49)), PAPER, 2)


@icon('icebox_shiver')
def f(c):
    c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=6105); x = np.linspace(0, 48, 40)
    for y, w, a in ((13, 4, 4), (25, 7, 6), (38, 4, 4)): c.put(line([(q, y + a * np.sin(q / 4 + y)) for q in x], w), ICE, w * .4)


PAINT = OWN
