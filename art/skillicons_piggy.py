"""Icons of the small room: toys that somebody only used on Sundays."""
import numpy as np
from skillicons_bill import *

OWN = {}
B_ROOM = ramp('38544c 5c8474 8cb498 bcd4ac e4ecc8 fcfce8')
B_LAV = ramp('3c2c58 644c88 9478b0 c0a4d0 e4d0ec fcf4ff')
B_DUSK = ramp('141c48 28387c 4c60ac 8494d0 c4ccf0 f4f4ff')
TOY = ramp('5c3024 945438 c88454 ecb880 fce4b8')
BLUEG = ramp('142c58 2c5c94 54a0cc a4e0f0 ffffff')
COCOA = ramp('4c2418 844428 b8704c d89c78')
PINK = ramp('8c4870 cc7c9c f4b0c4 fce0e4 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('nursery_marbles')
def f(c):
    c.bg(B_ROOM, 24, 18, 42, 1.1, seed=2001); c.flat(blob((-4, 38), (52, 32), (52, 54), (-4, 54)), '5c8474')
    for x, y, r, m, t in ((14, 31, 10.5, BLUEG, 'fcd868'), (34, 32, 8.6, PLUMI, '94e0d0'), (26, 14, 7, GOLDG, '8c5098')):
        c.put(ell(x, y, r, r), m, r * .6); c.flat(line([(x - r * .55, y + r * .3), (x, y - r * .1), (x + r * .5, y + r * .35)], r * .28), t); c.flat(ell(x - r * .38, y - r * .42, r * .24, r * .2), 'ffffff')
    [c.flat(line(p, 1.8), 'fcfce8') for p in (((42, 24), (46, 22)), ((44, 30), (48, 29)), ((34, 10), (38, 8)))]


@icon('nursery_milk')
def f(c):
    c.bg(B_LAV, 24, 16, 42, 1.1, seed=2002)
    for s in (-1, 1):
        with at(24 + 8 * s, 12, 12 * s): c.put(ell(0, 0, 4.8, 11), PALE, 2.4); c.flat(ell(0, 1, 2, 7.4), 'f4b0c4')
    c.put(line([(36, 25), (44, 25), (44, 36), (35, 37)], 4), PALE, 1.4); c.put(rect(9, 18, 38, 43, 6), PALE, 5); c.put(ell(23.4, 19.6, 14, 4.2), COCOA, 1.4); [c.flat(ell(x, 30, 1.7, 2.2), '3c2850') for x in (17, 30)]; c.flat(ell(23.5, 34, 2, 1.4), 'f08ca8'); [c.flat(ell(x, 35, 2.4, 1.6), 'f8c8d4') for x in (13.6, 33.4)]


@icon('nursery_lid')
def f(c):
    c.bg(B_GOLD, 24, 14, 42, 1.4, rays=11, seed=2003)
    with at(41, 29, 24): c.put(rect(-3, -21, 3, 2, 1), TEAL_, 2)
    for i in range(4): c.put(line([(15 + 1.2 * i, 30 - 4.4 * i), (31 - 1.2 * i, 28 - 4.4 * i)], 3.2), SILV, 1.2)
    c.put(rect(8, 30, 40, 46, 1), TEAL_, 3); c.put(rect(6, 28, 42, 33, 1), GOLDG, 1.6); c.flat(poly((24, 34), (29, 39), (24, 44), (19, 39)), 'fce89c'); c.put(ell(23, 9, 9, 8), GOLDG, 3); [c.flat(line(((x - 1.8, 8.6), (x, 6.8), (x + 1.8, 8.6)), 1.5), '3c2028') for x in (19, 27)]; c.flat(line(((18, 11.4), (23, 14), (28, 11.4)), 1.7), '3c2028')


@icon('nursery_horse')
def f(c):
    c.bg(B_ROOM, 24, 20, 42, 1.1, seed=2004); c.put(line([(4, 34), (12, 41), (24, 43.6), (36, 41), (44, 34)], 4), TOY, 1.6); [c.put(line(p, 4.4), PALE, 1.6) for p in (((16, 28), (13, 41)), ((32, 28), (35, 41)))]; c.put(blob((12, 22), (24, 20), (36, 21), (38, 28), (32, 32), (16, 32), (11, 28)), PALE, 4); c.put(poly((12, 28), (20, 24), (17, 9), (11, 8)), PALE, 2.4); c.put(ell(9, 12, 8, 4.8), PALE, 2.4); c.put(blob((12, 3), (17, 5), (22, 16), (22, 24), (17, 16)), TOY, 2); c.put(line([(37, 24), (43, 28), (42, 35)], 4), TOY, 1.4); c.put(rect(20, 17, 30, 23, 2), BLUEG, 1.8); c.flat(ell(8.4, 10.6, 1.3, 1.5), '3c2028')


@icon('nursery_fort')
def f(c):
    c.bg(B_DUSK, 24, 14, 42, 1.1, seed=2005)
    for x, y, w, h_, m in ((4, 33, 20, 13, PINK), (24, 33, 20, 13, PALE), (0, 21, 15, 13, PALE), (33, 21, 15, 13, PINK), (13, 9, 22, 13, BLUEG)): c.put(rect(x, y, x + w, y + h_, 5), m, 4)
    c.flat(blob((18, 46), (18, 28), (24, 22.6), (30, 28), (30, 46)), '141838'); c.flat(blob((20, 46), (20, 32), (24, 27), (28, 32), (28, 46)), 'ffc860'); c.put(rect(23, 0, 25, 11, 0), TOY, 1); c.put(poly((25, 1), (35, 4), (25, 7)), GOLDG, 1.4)


@icon('nursery_lamp')
def f(c):
    c.bg(B_DUSK, 24, 20, 30, 1.5, rays=9, seed=2006); c.put(rect(14, 38, 34, 45, 2), TOY, 2); c.flat(ell(24, 23, 16.6, 16.6), 'fff4b8'); c.put(ell(24, 23, 14.6, 14.6), GOLDG, 7); c.flat(ell(30.4, 19, 11, 11), 'fffce0'); c.flat(ell(24, 23, 0, 0), 'fffce0'); [c.flat(line(((x - 2.2, 24), (x, 25.8), (x + 2.2, 24)), 1.5), '7c4c18') for x in (25, 34)]


PAINT = OWN                                                                     # what skills.py asks for
