"""Icons from the foundry between two shifts."""
import numpy as np
from skillicons_minute import *

OWN = {}
COFFEE = ramp('2c1418 5c3024 94583c c89468 f0d0a0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def lines(c, xs, y0=12, h=9, col='fff8e8'): [c.flat(line([(x + 2 * np.sin(t * 5), y0 - h * t) for t in np.linspace(0, 1, 7)], 1.8), col) for x in xs]


@icon('shifts_shovel')
def f(c): c.bg(B_TEAL, 18, 30, 42, 1.4, seed=5101); c.put(line([(46, 4), (24, 24)], 4.4), PLANK, 1.4); c.put(poly((29, 15), (34, 23), (22, 41), (6, 45), (4, 40), (12, 24)), IRON, 3); [c.put(ell(x, y, r, r * .9), FIRE, 2) for x, y, r in ((12, 33, 6), (20, 28, 6), (19, 36, 6))]; [c.flat(ell(x, y, 1.6, 1.6), 'fff0a0') for x, y in ((8, 20), (14, 14), (5, 28), (24, 12))]


@icon('shifts_lunch')
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5102); c.put(poly((7, 13), (41, 13), (41, 22), (7, 22)), STEEL, 2); c.put(poly((13, 17), (36, 17), (39, 27), (10, 27)), CRUST, 2); c.put(poly((9, 24), (39, 24), (36, 28), (12, 28)), SUN, 1); c.put(poly((4, 28), (44, 28), (42, 45), (6, 45)), STEEL, 3); c.flat(poly((18, 34), (30, 34), (30, 40), (18, 40)), 'fff4dc'); lines(c, (14, 24, 34), 10, 8)


@icon('shifts_whistle')
def f(c): c.bg(B_PLUM2, 24, 24, 42, 1.4, rays=10, seed=5103); c.put(poly((17, 40), (31, 40), (31, 47), (17, 47)), GOLD, 1); c.put(poly((13, 28), (35, 28), (33, 40), (15, 40)), GOLD, 3); c.flat(poly((13, 23), (31, 23), (31, 28), (13, 28)), '3c2410'); c.put(poly((14, 8), (34, 8), (34, 23), (14, 23)), GOLD, 3); c.put(ell(24, 7, 4, 3.4), GOLD, 1); [c.put(ell(x, y, r, r * .9), FLOUR, 2) for x, y, r in ((9, 25, 5), (3, 19, 6), (8, 12, 4))]


@icon('shifts_apron')
def f(c): c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5104); c.put(line([(16, 8), (18, 1), (30, 1), (32, 8)], 2.4), CRUST, .8); c.put(poly((14, 7), (34, 7), (36, 20), (43, 24), (42, 46), (6, 46), (5, 24), (12, 20)), COFFEE, 4); c.put(poly((16, 28), (32, 28), (31, 38), (17, 38)), CRUST, 2); [(c.flat(ell(x, y, 2.8, 2.8), 'f08828'), c.flat(ell(x, y, 1.4, 1.4), 'fff0a0')) for x, y in ((11, 41), (37, 34), (29, 15), (20, 21), (35, 43))]


@icon('shifts_coffee')
def f(c): c.bg(B_PLUM2, 34, 14, 42, 1.4, seed=5105); c.put(ell(35, 13, 10, 10), SUN, 2); c.flat(ell(40, 9.6, 8.6, 8.6), '54408c'); c.put(line([(31, 27), (41, 28), (40, 38), (30, 39)], 3.4), STEEL, 1); c.put(poly((7, 20), (33, 20), (31, 46), (9, 46)), STEEL, 3); c.put(ell(20, 20, 13, 4), COFFEE, 1); lines(c, (14, 24), 15, 10)
