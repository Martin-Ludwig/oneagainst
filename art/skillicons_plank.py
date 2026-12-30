"""Icons from the pier on the day when the harbour was full."""
import numpy as np
from skillicons_scarf import *

OWN = {}
SEA_ = ramp('14385c 1c6498 3c9cc8 88d4e8 e8fcff')
OIL = ramp('8c5c10 cc941c f8cc3c ffec88 fffce0')
CORD = ramp('5c4024 94703c ccaa64 f4dca0 fffcdc')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


drip = lambda x, y, r: poly((x, y - 1.9 * r), (x + .8 * r, y - .4 * r), (x + r, y + .3 * r), (x + .7 * r, y + .9 * r), (x, y + 1.15 * r), (x - .7 * r, y + .9 * r), (x - r, y + .3 * r), (x - .8 * r, y - .4 * r))


@icon('fullharbour_plank')
def f(c): c.bg(B_TEAL, 24, 28, 42, 1.4, seed=5201); c.put(poly((4, 30), (37, 8), (45, 17), (12, 41)), PLANK, 3); [c.flat(line([(10 + d, 32 + d * .9), (38 + d * .7, 13 + d * .9)], .9), '5c3820') for d in (1, 4.4)]; [c.put(drip(x, y, r), SEA_, 1) for x, y, r in ((10, 45, 2), (22, 41, 2.6), (34, 33, 2.4), (41, 26, 2))]; c.flat(line([(17, 24), (25, 18.6)], 2), 'f0fcff')


@icon('fullharbour_spray')
def f(c): c.bg(B_ROSE, 24, 30, 42, 1.4, rays=9, seed=5202); c.put(poly((2, 44), (8, 30), (4, 18), (15, 26), (17, 6), (25, 22), (35, 5), (33, 24), (45, 16), (39, 31), (46, 44)), SEA_, 3); c.put(ell(24, 41, 15, 7), SEA_, 1); [c.put(drip(x, y, r), SEA_, 1) for x, y, r in ((10, 9, 2.2), (26, 6, 2.2), (42, 7, 2.2))]; c.flat(line([(14, 38), (24, 35), (34, 38)], 2.2), 'f0fcff')


@icon('fullharbour_wave')
def f(c): c.bg(B_PLUM2, 30, 16, 42, 1.4, seed=5203); c.put(poly((0, 47), (4, 28), (12, 13), (24, 5), (36, 6), (44, 14), (44, 22), (36, 17), (29, 19), (26, 26), (31, 35), (47, 40), (47, 47)), SEA_, 4); [c.flat(line(P, 1.8), 'a8e4f4') for P in ([(7, 42), (11, 26), (20, 14)], [(15, 42), (18, 28), (25, 17)])]; [c.flat(ell(x, y, r, r), 'fcffff') for x, y, r in ((24, 5, 3.4), (30, 4, 3.6), (37, 6, 4), (43, 11, 4), (45, 18, 3.4), (41, 23, 2.4))]


@icon('fullharbour_net')
def f(c):
    c.bg(B_TEAL, 24, 20, 42, 1.4, seed=5204); g = lambda u, v: (4 + 40 * u - 0 * v, 7 + 33 * v + 7 * np.sin(u * 3.1416) * (.4 + v))
    for i in range(6): u = i / 5; c.put(line([g(u, v) for v in np.linspace(0, 1, 7)], 1.9), CORD, .7); c.put(line([g(v, u) for v in np.linspace(0, 1, 13)], 1.9), CORD, .7)
    [c.put(ell(*g(i / 5, j / 5), 1.9, 1.9), CORD, 1) for i in range(6) for j in range(6)]; [c.put(ell(*g(i / 4, 0), 3.4, 3.4), FIRE, 1) for i in range(5)]


@icon('fullharbour_raincape')
def f(c): c.bg(B_PLUM2, 24, 22, 42, 1.4, seed=5205); c.put(poly((16, 14), (32, 14), (45, 30), (39, 36), (35, 30), (38, 46), (10, 46), (13, 30), (9, 36), (3, 30)), OIL, 4); c.put(ell(24, 12, 10.6, 9.6), OIL, 3); c.flat(ell(24, 13.6, 6.4, 6), '54380c'); c.flat(line([(24, 23), (24, 45)], 1.4), 'a0700c'); [c.flat(ell(27.4, y, 1.4, 1.4), '54380c') for y in (28, 35, 42)]; [c.put(drip(x, y, 1.9), SEA_, 1) for x, y in ((6, 10), (42, 12), (44, 43))]


@icon('frontseats_bread')
def f(c): c.bg(B_TEAL, 24, 24, 42, 1.4, seed=5206); c.put(poly((2, 30), (5, 20), (15, 13), (29, 11), (41, 15), (46, 25), (43, 35), (33, 40), (12, 40), (4, 37)), CRUST, 4); [c.flat(ell(x, y, 4.6, 4.6), '8cd0c0') for x, y in ((41, 14), (46, 20), (35, 9))]; c.flat(poly((33, 13), (37, 18), (41, 20), (42, 25), (46, 27), (44, 29), (38, 24), (32, 18)), 'fff0c8'); [c.flat(line([(x, 20), (x + 5, 30)], 2.2), 'fce0a0') for x in (11, 19, 27)]


@icon('frontseats_cushion')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5207); q = poly((4, 8), (24, 11), (44, 8), (41, 25), (44, 42), (24, 39), (4, 42), (7, 25)); c.put(q, PAPER, 3); [c.flat(poly((x, 9.8), (x + 6, 10.4), (x + 6, 39.6), (x, 40.2)), '3c84b4') for x in (9, 33)]; [c.put(ell(x, y, 2.4, 2.4), FIRE, 1) for x in (4, 44) for y in (8, 42)]
    c.flat(line([(20.6, 18), (28, 18), (23, 32)], 3), '2c3450')


@icon('frontseats_bucket')
def f(c): c.bg(B_PLUM2, 18, 18, 42, 1.4, seed=5208); c.put(poly((22, 21), (12, 28), (5, 46), (30, 46), (27, 36), (33, 28)), SEA_, 3); c.put(poly((14, 17), (31, 32), (46, 19), (33, 3)), STEEL, 4); c.put(line([(14, 17), (31, 32)], 3), STEEL, 1); c.flat(line([(23, 13), (34, 23)], 1.6), '54688c'); c.flat(line([(16, 30), (11, 43)], 2), 'e8fcff'); [c.put(drip(x, y, 2.2), SEA_, 1) for x, y in ((5, 32), (36, 42))]


@icon('frontseats_program')
def f(c): c.bg(B_TEAL, 24, 20, 42, 1.4, rays=8, seed=5209); [c.put(line([(x, 6), (x, 46)], 3.4), PLANK, 1) for x in (11, 37)]; c.put(poly((7, 6), (41, 6), (41, 24), (7, 24)), PLANK, 3); c.put(poly((6, 30), (42, 30), (45, 37), (3, 37)), SUN, 2); c.put(ell(24, 15, 7.4, 7.4), PAPER, 1); c.flat(line([(21.6, 13), (24.6, 10.4), (24.6, 19.6)], 2.4), '2c3450')


@icon('frontseats_ices')
def f(c): c.bg(B_ROSE, 24, 22, 42, 1.4, seed=5210); c.put(poly((21, 33), (27, 33), (27, 46), (21, 46)), PLANK, 1); c.put(poly((12, 36), (12, 14), (16, 5), (24, 2), (32, 5), (36, 14), (36, 36)), OIL, 4); [c.flat(line([(x, 12), (x, 31)], 2.2), 'fff8c0') for x in (18.6, 29.4)]; c.put(drip(33, 42, 2.4), OIL, 1); c.flat(ell(36, 7, 5, 5), '94305c'); c.flat(ell(32.4, 10, 1.6, 1.6), 'fffce0')
