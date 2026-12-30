"""Icons of the last two sets of the saga: snow without a sound, and light behind glass."""
import numpy as np
from skillicons_gong import *

OWN = {}
B_WHITE = ramp('7c94cc a4b8e4 c8d8f4 e4eefc f8fcff ffffff')
B_BLUE = ramp('1c2c64 34509c 5c80c4 94b4e4 ccdff8 f8fcff')
B_LAMP = ramp('542c2c 945038 d08c44 f4c46c fce8ac fffcf0')
SNOWI = ramp('7488c4 b0c4ec e0eafc ffffff ffffff')
WOOL = ramp('7c4c20 c08434 ecb858 fce094 fff8d8')
BOOTI = ramp('3c2028 6c4038 a06c4c d0a070 f4d4a8')
BREAD = ramp('8c5820 c48c3c ecc070 fce4a8 fffce4')
CHEESE = ramp('b87414 f0b428 ffe068 fff8b8')
PLUMI = ramp('3c1c4c 6c3c80 a068b4 d0a0dc f4dcf8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('whitepage_socks')
def f(c):
    c.bg(B_BLUE, 24, 20, 42, 1.1, seed=1801); c.put(blob((-4, 40), (14, 36), (30, 38), (52, 36), (52, 54), (-4, 54)), SNOWI, 2)
    for x, y in ((3, 0), (20, 4)):
        c.put(blob((x + 3, y + 8), (x + 15, y + 8), (x + 15.5, y + 24), (x + 25, y + 28), (x + 26, y + 35), (x + 2, y + 35)), WOOL, 3); c.put(rect(x + 1.4, y + 4, x + 16.6, y + 12, 2), PALE, 2); [c.flat(line(((x + 3.4, y + yy), (x + 15, y + yy)), 1.5), 'a86420') for yy in (17, 21.6)]; c.put(rect(x + 1, y + 34, x + 26.4, y + 38, 1.4), BOOTI, 1.6)


@icon('whitepage_soup')
def f(c):
    c.bg(B_WHITE, 24, 14, 42, 1., seed=1802); c.put(blob((-4, 36), (12, 32), (24, 35), (38, 32), (52, 36), (52, 54), (-4, 54)), SNOWI, 2)
    c.put(blob((6, 22), (42, 22), (37, 36), (30, 41), (18, 41), (11, 36)), TEAL_, 5); c.put(ell(24, 22, 19, 5.6), PALE, 1.4); c.put(ell(24, 22, 15.6, 3.8), CHEESE, 1.4); [c.flat(line(p, 2.6), '7c94cc') for p in (((17, 14), (15, 9), (18, 4)), ((30, 14), (28, 9), (31, 4)))]


@icon('whitepage_track')
def f(c):
    c.bg(B_WHITE, 30, 14, 42, .9, seed=1803)
    with at(24, 24, 16):
        c.flat(blob((-8, -20), (4, -22), (11, -12), (9, 0), (5, 6), (-7, 6), (-10, -6)), 'ffffff'); c.flat(blob((-7, 8), (6, 8), (6, 19), (0, 23), (-7, 19)), 'ffffff')
        c.flat(blob((-5.6, -17), (3, -19), (8.4, -11), (7, -1), (3.4, 3.6), (-5, 3.6), (-7.6, -6)), '4460a4'); c.flat(blob((-5, 10.4), (4, 10.4), (4, 17.6), (0, 20.4), (-5, 17.6)), '4460a4'); [c.flat(rect(-6, y, 7, y + 2.2, 0), '2c4080') for y in (-13, -7.4, -1.8)]; c.flat(rect(-4, 13.4, 3, 15.6, 0), '2c4080')


@icon('whitepage_sweep')
def f(c):
    c.bg(B_BLUE, 34, 14, 42, 1.2, rays=9, seed=1804)
    with at(27, 20, 32): c.put(rect(-2, -28, 2, 8, 1), CHAIRW, 1.4); c.put(rect(-5, 6, 5, 11, 1), TEAL_, 2); c.put(blob((-5, 11), (5, 11), (10, 25), (0, 27), (-10, 25)), WOOL, 2.4); [c.flat(line(((x * .5, 12), (x, 25)), 1.2), 'a86420') for x in (-5, 0, 5)]
    c.put(blob((-4, 46), (4, 34), (14, 40), (22, 44), (22, 54), (-4, 54)), SNOWI, 2); [c.put(ell(x, y, r, r), SNOWI, r * .5) for x, y, r in ((7, 27, 3.4), (3, 18, 2.4), (14, 31, 2.4), (12, 21, 1.8))]


@icon('whitepage_out')
def f(c):
    c.bg(B_WHITE, 24, 24, 34, 1.4, rays=13, seed=1805); c.flat(ell(24, 25, 17, 17), 'ffffff'); c.flat(ell(24, 15, 4.6, 5), '24346c'); c.flat(blob((18.6, 21), (29.4, 21), (31, 34), (17, 34)), '24346c'); [c.flat(rect(x, 33, x + 4, 41, 0), '24346c') for x in (19, 25)]


@icon('windows_half')
def f(c):
    c.bg(B_LAMP, 24, 20, 42, 1.1, seed=1806)
    for P, Q, R_ in (((5, 7), (36, 7), (5, 38)), ((43, 12), (43, 43), (12, 43))):                  # a square that has been cut from corner to corner
        c.put(poly(*[(x + 1, y + 3) for x, y in (P, Q, R_)]), CHEESE, 1.6); c.put(poly(P, Q, R_), BOOTI, 2); m = np.mean([P, Q, R_], 0); c.put(poly(*[tuple(m + (np.array(v) - m) * .66) for v in (P, Q, R_)]), BREAD, 2)
    [c.flat(line(p, 2.2), 'fffcf0') for p in (((41, 4), (44, 1)), ((6, 44), (3, 47)))]


@icon('windows_hat')
def f(c):
    c.bg(B_BLUE, 24, 24, 42, 1.1, seed=1807); c.put(blob((7, 33), (8, 20), (16, 12), (32, 12), (40, 20), (41, 33)), PLUMI, 5); c.flat(line([(x, 21 + (2.6 if i % 2 else -1)) for i, x in enumerate(range(9, 41, 4))], 2), 'fcd468'); c.put(ell(24, 10, 7, 6.6), PALE, 3); c.put(rect(4, 30, 44, 40, 3), PALE, 3); [c.flat(rect(x, 32, x + 1.4, 39, 0), 'b4a4bc') for x in range(9, 42, 5)]


@icon('windows_glass')
def f(c):
    c.bg(B_LAMP, 24, 24, 42, 1., seed=1808); c.put(rect(5, 3, 43, 45, 1), CHAIRW, 2); c.flat(rect(9, 7, 39, 41, 0), 'b8d0ec'); c.flat(poly((9, 7), (24, 7), (9, 24)), 'd8e8fa'); c.flat(blob((18, 25), (29, 24), (31, 32), (27, 37), (20, 36.4)), '34508c')
    [c.flat(line(p, 3.6), '34508c') for p in (((20, 27), (17, 16)), ((23.4, 26), (22.6, 13)), ((26.6, 26), (28, 14)), ((29, 28), (33, 18)), ((20, 32), (14, 28)))]


@icon('windows_trumpet')
def f(c):
    c.bg(B_LAMP, 8, 24, 42, 1.3, rays=11, seed=1809)
    with at(26, 26, 14): c.put(line(((-14, 0), (20, 0)), 4.4), GOLDG, 1.6); c.put(line([(4 + 9 * np.cos(a), 5 + 5.4 * np.sin(a)) for a in np.linspace(0, 6.3, 30)], 3.4), GOLDG, 1.4); c.put(poly((-10, -3), (-24, -13), (-24, 13), (-10, 3)), GOLDG, 4); c.put(rect(-25.4, -14, -22, 14, 1), GOLDG, 1.4); [c.put(rect(x, -8, x + 3, 0, 1), PALE, 1.2) for x in (0, 5, 10)]; c.put(rect(20, -3, 23, 3, 1), GOLDG, 1.2)
    [c.flat(line(p, 2.4), 'fffcf0') for p in (((3, 8), (8, 11)), ((4, 38), (9, 35)))]


PAINT = OWN                                                                     # what skills.py asks for
