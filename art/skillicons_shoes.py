"""Icons from under the long table."""
import numpy as np
from skillicons_plank import *

OWN = {}
WAX = ramp('b07c4c e4bc84 fce8c0 fffaf0 ffffff')
SHOE = ramp('241c3c 44346c 7058a4 a890d8 e0d0f8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('underneath_crumbs')
def f(c): c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=5301); [c.put(poly(*[(x + r * np.cos(a + t) * (1 - .22 * (i % 2)), y + r * np.sin(a + t)) for i, a in enumerate(np.linspace(0, 6.283, 7)[:-1])]), CRUST, 2) for x, y, r, t in ((14, 32, 9, .3), (33, 27, 8, 1), (24, 12, 6.4, .6), (8, 14, 4, 0), (40, 11, 4.4, .8), (37, 42, 4.4, .2), (23, 44, 3, 0))]; [c.flat(line([(x, y), (x + 2, y + 6)], 1.6), 'fce8c0') for x, y in ((14, 18), (33, 14), (41, 32), (7, 41))]


@icon('underneath_shoe')
def f(c):
    c.bg(B_TEAL, 28, 24, 42, 1.4, seed=5302); c.put(poly((14, 10), (30, 5), (33, 17), (44, 24), (46, 32), (39, 36), (24, 33), (17, 27)), SHOE, 4); c.put(poly((16, 28), (24, 33), (39, 36), (46, 32), (47, 36), (40, 41), (22, 38), (14, 33)), PLANK, 1); c.put(poly((13, 10), (30, 4), (31, 10), (15, 16)), PAPER, 1); c.put(ell(31, 22, 4, 3.4), GOLD, 1); c.flat(ell(31, 22, 1.6, 1.2), '44346c'); [c.flat(line([(2, y), (11, y - 3)], 2.2), 'f0fff8') for y in (18, 27, 38)]


@icon('underneath_feast')
def f(c):
    c.bg(B_ROSE, 24, 22, 42, 1.4, rays=9, seed=5303); c.put(poly((4, 23), (24, 13), (27, 27), (8, 34)), CRUST, 3); c.put(poly((4, 23), (24, 13), (25, 18), (5, 27)), PAPER, 1); c.put(ell(14, 14, 3.6, 3.6), FIRE, 1)
    c.put(ell(36, 14, 9.6, 6), STEEL, 2); c.flat(ell(36, 13.6, 6, 3.4), 'f4f8ff'); c.put(ell(35, 34, 7.6, 7.6), FIRE, 2); c.put(line([(35, 27), (37, 23)], 2), PLANK, .6); c.put(ell(18, 41, 4.4, 4.4), LEAF, 1); [c.flat(line([(x, y), (x, y + 6)], 1.8), 'fff0d8') for x, y in ((26, 3), (45, 24), (6, 39), (28, 40), (3, 8))]


@icon('underneath_wax')
def f(c): c.bg(B_PLUM2, 24, 28, 42, 1.4, seed=5304); c.put(poly((2, 0), (46, 0), (46, 8), (38, 14), (33, 9), (30, 9), (28, 18), (20, 18), (18, 9), (13, 9), (9, 17), (2, 11)), WAX, 3); c.put(drip(24, 33, 9.4), WAX, 3); c.flat(ell(21, 34, 2, 3.4), 'ffffff'); c.put(ell(24, 45.4, 12, 2.4), WAX, 1)


@icon('underneath_cloth')
def f(c):
    c.bg(B_TEAL, 24, 38, 42, 1.4, seed=5305); c.put(poly((1, 0), (47, 0), (47, 27), (1, 27)), PAPER, 2); [c.put(ell(x, 28, 5.6, 7.6), PAPER, 1) for x in (5.6, 17.8, 30.2, 42.4)]; [c.flat(ell(x, 29, 2, 2.6), '2c8c8c') for x in (5.6, 17.8, 30.2, 42.4)]; [c.flat(line([(x, 0), (x + 1, 20)], 1.8), 'd0b48c') for x in (11, 24, 37)]; c.flat(line([(1, 21), (47, 21)], 1.8), 'e08c3c'); [c.put(poly((x, 47), (x, 41), (x + 5, 39), (x + 8, 43), (x + 13, 44), (x + 13, 47)), SHOE, 1) for x in (8, 26)]
