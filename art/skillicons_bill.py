"""Icons of the first two sets of the golden saga: what falls out of a tree, and what is written on a bill."""
import numpy as np
from skillicons_chair import *

OWN = {}
B_LEAF = ramp('1c4038 34684c 5c9458 98bc68 d8dc90 fcf8d4')
B_GOLD = ramp('6c3c1c a46c28 d8a03c f4cc60 fceca0 fffce4')
B_INK = ramp('1c1c40 343868 585c98 8c90c8 c4c8ec f4f4ff')
IRON = ramp('242c4c 485478 8090b0 c0cce0 f8fcff')
SILV = ramp('4c5880 8894b8 c4d0e4 f4f8ff ffffff')
PIANO = ramp('241424 48283c 744058 a86c7c dca8a8')
PAPER = ramp('a48c78 d4c0a0 f4e8c8 fffaec ffffff')
COAT = ramp('10142c 20284c 38447c 6070ac a4b4e0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def bar_iron(c, k=1.):
    """A crowbar: one end bent like a goose's neck."""
    c.put(line([(0, 22), (0, -8), (.6, -13), (4, -17), (9, -16.4), (12, -12)], 5.4 * k), IRON, 2.2); c.put(poly((-3, 18), (3, 18), (4.6, 25), (-4.6, 25)), IRON, 1.6)


@icon('drop_crowbar')
def f(c):
    c.bg(B_LEAF, 24, 20, 42, 1.1, seed=1901)
    with at(21, 23, 28): bar_iron(c, 1.15)


@icon('drop_crowbar', 1)
def f(c):
    c.bg(B_GOLD, 18, 32, 42, 1.5, rays=11, seed=1902); c.put(rect(-4, 34, 52, 54, 0), BOOTI, 3); c.flat(poly((16, 33), (22, 33), (20, 40), (24, 47), (15, 47), (18, 40)), '241424')
    with at(24, 23, 44): bar_iron(c, 1.15)
    for p in (((6, 28), (3, 18), (10, 25)), ((12, 20), (13, 8), (17, 18)), ((26, 38), (36, 32), (31, 41)), ((37, 26), (46, 23), (41, 31))): c.put(poly(*p), WOOL, 1.4)


@icon('drop_shower')
def f(c):
    c.bg(B_LEAF, 24, 6, 44, 1.3, rays=9, seed=1903)
    for x, y, a, k in ((11, 16, 8, .82), (37, 14, -10, .82), (24, 27, 4, 1.12)):
        with at(x, y, a): c.put(line(((0, -15 * k), (0, 6 * k)), 3.4 * k), SILV, 1.4); c.put(ell(0, 10 * k, 5.8 * k, 8 * k), SILV, 2.4); c.flat(ell(-1.4 * k, 9 * k, 1.8 * k, 4 * k), 'ffffff')


@icon('drop_bucket')
def f(c):
    c.bg(B_GOLD, 24, 12, 42, 1., seed=1904); c.put(line([(24 + 18 * np.cos(a), 22 - 13 * np.sin(a)) for a in np.linspace(.1, 3.04, 24)], 2.4), IRON, 1.2); c.put(poly((6, 20), (42, 20), (36, 44), (12, 44)), IRON, 5); c.put(ell(24, 20, 18.6, 5.4), SILV, 1.4); c.flat(ell(24, 20.4, 15.4, 3.6), 'a85c24'); c.flat(ell(21, 20, 8, 1.8), 'e09844')
    [c.flat(line(p, 2.6), 'fffcf0') for p in (((17, 14), (15, 9), (18, 4)), ((25, 13), (27, 8), (24, 3)), ((33, 14), (31, 9), (34, 4)))]


@icon('drop_piano')
def f(c):
    c.bg(B_LEAF, 24, 4, 44, 1.4, rays=9, seed=1905)
    with at(24, 26, -14):
        c.put(poly((-17, -14), (12, -14), (8, -8), (13, -3), (7, 3), (12, 8), (8, 14), (-17, 14)), PIANO, 3); c.put(rect(-20, 1, 9, 6, 1), PALE, 1.4); [c.flat(rect(x, 1, x + 2.2, 4, 0), '241424') for x in (-16, -11, -3, 2)]; c.flat(rect(-13, -10, 4, -3, 1), 'a86c7c'); [c.put(rect(x, 13, x + 4, 20, 1), PIANO, 1.4) for x in (-16, 2)]
        [c.flat(line(((x, y), (x + 9, y - 3)), 1.4), 'fce4a0') for x, y in ((11, -8), (10, 2), (11, 10))]
    [c.flat(line(((x, 1), (x, y)), 1.8), 'f8fcd8') for x, y in ((10, 9), (20, 6), (34, 8))]


@icon('drop_helmet')
def f(c):
    c.bg(B_GOLD, 24, 24, 42, 1.1, seed=1906)
    for x, a in ((9, -38), (16.4, -18), (24, 0), (31.6, 18), (39, 38)):
        with at(x, 14 + abs(x - 24) * .42, a): c.put(rect(-3.4, -5, 3.4, 4, 1), SILV, 1.2); [c.put(line(((q, -12), (q, -4)), 1.9), SILV, .8) for q in (-2.8, 0, 2.8)]
    c.put(blob((6, 35), (7, 24), (15, 16), (33, 16), (41, 24), (42, 35)), IRON, 6); c.put(rect(3, 33, 45, 39, 2), GOLDG, 2); [c.put(ell(x, 36, 1.5, 1.5), PALE, 1) for x in (10, 24, 38)]


@icon('ledger_gloves')
def f(c):
    c.bg(B_INK, 24, 24, 42, 1.1, seed=1907)
    for x, y, a, s in ((16, 25, -14, 1), (33, 25, 14, -1)):
        with at(x, y, a): [c.put(line(((q * s, -3), (q * s * 1.14, -t)), 4), PALE, 1.4) for q, t in ((-5, 13), (-1, 16), (3, 14.6))]; c.put(line(((6 * s, 6), (11 * s, -1)), 4.4), PALE, 1.5); c.put(rect(-7.4, -4, 7.4, 11, 3), PALE, 3); c.put(rect(-8, 11, 8, 16, 1), GOLDG, 1.6)


@icon('ledger_tab')
def f(c):
    c.bg(B_GOLD, 24, 24, 42, 1., seed=1908); c.put(poly((14, 8), (38, 8), (38, 30), (34, 40), (10, 40), (14, 30)), PAPER, 1.8); [c.flat(rect(17, y, 17 + w, y + 1.8, 0), '6c5470') for y, w in ((13, 11), (18, 9), (23, 12), (28, 8))]; [c.flat(rect(31, y, 35.4, y + 1.8, 0), 'a85c34') for y in (13, 18, 23, 28)]
    c.put(rect(9, 3, 42, 10, 3.4), PAPER, 2.6); c.put(rect(4, 36, 37, 44, 4), PAPER, 3); c.flat(ell(7.6, 40, 1.8, 2), 'a48c78')


@icon('ledger_interest')
def f(c):
    c.bg(B_INK, 38, 10, 44, 1.3, seed=1909)
    for x, h_ in ((4, 9), (14, 15), (24, 23)): c.put(rect(x, 45 - h_, x + 8, 45, 1), GOLDG, 2)
    c.put(rect(34, 9, 42, 45, 1), GOLDG, 2); c.put(poly((38, 0), (47, 12), (29, 12)), GOLDG, 2); [c.flat(line(p, 3), 'fffcf0') for p in (((5, 13), (19, 13)), ((12, 6), (12, 20)))]


@icon('ledger_handprint')
def f(c):
    c.bg(B_INK, 24, 24, 40, 1.1, rays=9, seed=1910)
    with at(23, 26, 6): [c.flat(line(((x, 0), (x * 1.5, -y)), 5.6), 'ffffff') for x, y in ((-8, 14), (-2.6, 19.4), (3.4, 18.6), (8.6, 13))]; c.flat(line(((8, 9), (18, 1)), 5.8), 'ffffff'); c.flat(blob((-11, -2), (11, -2), (12, 9), (7, 18), (-7, 18), (-12, 8)), 'ffffff'); [c.flat(line(p, 1.4), '8c90c8') for p in (((-7, 5), (0, 2), (7, 4)), ((-6, 10), (1, 8), (6, 11)))]


@icon('ledger_nightdress')
def f(c):
    c.bg(B_GOLD, 24, 20, 42, 1.1, seed=1911); c.put(poly((15, 7), (33, 7), (43, 17), (37, 23), (35, 21), (37, 45), (11, 45), (13, 21), (11, 23), (5, 17)), COAT, 3.4); c.flat(poly((19, 7), (29, 7), (24, 24)), 'fcf8ec'); c.put(poly((15, 7), (20, 6), (24, 24), (20, 21)), COAT, 1.2); c.put(poly((33, 7), (28, 6), (24, 24), (28, 21)), COAT, 1.2); [c.put(ell(24, y, 1.4, 1.4), GOLDG, 1) for y in (29, 35, 41)]
    with at(33, 32, 8): c.put(line([(0, 6), (0, -7), (2, -10), (5, -9)], 2.6), SILV, 1)
    c.put(rect(29, 32, 36, 41, 1), COAT, 1.4)


PAINT = OWN                                                                     # what skills.py asks for
