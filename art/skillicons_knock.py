"""Icons from the corridor of the old ship at night."""
import numpy as np
from skillicons_jar import *

OWN = {}
MOON = ramp('8c8cb0 c4c4dc ecece8 fffcec ffffff')
QUILT = ramp('244c74 3c7ca8 6cb0d0 acdcec ecfcff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def moon_(c, x, y, r):
    a = np.linspace(.9, 5.4, 22); p = [(x + r * np.cos(t), y + r * np.sin(t)) for t in a]; q = [(x + r * .42 + r * .78 * np.cos(t), y + r * .78 * np.sin(t)) for t in a[::-1]]; c.put(poly(*p, *q), MOON, 2)


@icon('sleepingship_candle')
def f(c): c.bg(B_PLUM2, 24, 14, 42, 1.4, rays=9, seed=5501); c.put(ell(24, 39, 19, 5.6), STEEL, 2); c.flat(ell(24, 37.6, 12, 2.6), 'f4f8ff'); c.put(ell(43, 35, 4, 4), STEEL, 1); c.put(poly((17, 19), (31, 19), (31, 37), (17, 37)), WAX, 3); c.put(drip(30, 27, 3.2), WAX, 1); c.flat(line([(24, 19), (24, 15)], 1.6), '4c3040'); c.put(drip(24, 9, 5.6), FIRE, 2); c.flat(ell(24, 11.4, 2, 2.6), 'fffbe0')


@icon('sleepingship_soup')
def f(c): c.bg(B_TEAL, 24, 26, 42, 1.4, seed=5502); moon_(c, 27, 12, 9.6); c.put(poly((4, 27), (44, 27), (38, 41), (30, 45), (18, 45), (10, 41)), QUILT, 4); c.put(ell(24, 27, 20, 5), PAPER, 1); c.put(ell(24, 27.4, 16.4, 3.4), JAM, 1); [c.flat(ell(x, 27, 1.8, 1), 'fffbe0') for x in (16, 27, 33)]


@icon('sleepingship_snore')
def f(c):
    c.bg(B_PLUM2, 14, 38, 44, 1.4, seed=5503); c.put(poly((0, 30), (8, 27), (17, 33), (21, 41), (15, 46), (0, 47)), CRUST, 4); c.flat(ell(15, 42.4, 3, 1.8), '5c3428')
    for x, y, k in ((20, 28, 3.6), (28, 17, 4.8), (38, 8, 6)): c.put(poly((x - k, y - k), (x + k, y - k), (x + k, y - k * .45), (x - k * .15, y + k * .5), (x + k, y + k * .5), (x + k, y + k), (x - k, y + k), (x - k, y + k * .45), (x + k * .15, y - k * .5), (x - k, y - k * .5)), PAPER, 1)


@icon('sleepingship_tiptoe')
def f(c): c.bg(B_TEAL, 22, 24, 42, 1.4, seed=5504); c.put(poly((17, 2), (34, 3), (33, 20), (31, 30), (22, 41), (12, 45), (7, 41), (9, 35), (17, 26), (18, 16)), QUILT, 4); c.put(poly((16, 1), (35, 2), (35, 10), (16, 9)), PAPER, 1); [c.flat(line([(17.6, y), (33.4, y + 1)], 2.2), 'fff4d8') for y in (15, 20)]; c.put(poly((11, 34), (18, 40), (12, 45), (7, 41)), PAPER, 1); [c.flat(line(p, 2), 'f4fff8') for p in ([(37, 34), (43, 32)], [(34, 41), (41, 41)])]


@icon('sleepingship_quilt')
def f(c):
    c.bg(B_ROSE, 24, 26, 42, 1.4, seed=5505)
    for i, r in enumerate((QUILT, PAPER, QUILT)): y = 40 - 10 * i; c.put(poly((7, y - 6), (40, y - 6), (43, y - 1), (40, y + 4), (7, y + 4), (4, y - 1)), r, 2); c.flat(line([(38, y - 5), (41, y - 1), (38, y + 3)][:2], 1.6), '3c6c94')
    c.put(poly((7, 14), (24, 7), (43, 12), (40, 15)), QUILT, 1); [c.flat(ell(x, y, 1.8, 1.8), 'fce498') for x, y in ((13, 19), (22, 19), (31, 19), (13, 39), (22, 39), (31, 39))]
