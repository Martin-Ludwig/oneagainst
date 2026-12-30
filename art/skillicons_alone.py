"""Icons of the two sets of the island: pots and peas out on the boats, music and a polite goodbye in the room."""
from skillicons_slice import *

OWN = {}
B_LAKE = ramp('143050 245078 4480a8 7cb4cc b8dce4 f4ffff')
B_HERB = ramp('1c3430 345848 5c8468 90ac88 c4d4ac f8fce4')
B_EVE = ramp('2c1c38 503050 805070 b48090 e4b8a8 fff0d4')
PIANO = ramp('201018 442428 744040 a86c58 e0a88c')
KEYS = ramp('b0a498 e8e0d0 fffcf0 ffffff ffffff')
POTB = ramp('24487c 4c7cb4 8cb8dc c8e4f4 ffffff')
POTG = ramp('24584c 4c9478 88ccac c4f0d8 f8fff8')
OAR = ramp('6c3c20 a86c3c dca468 f8d49c fff0d0')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def pot(c, x, y, w, h, ramp_, lid=True):
    [c.put(ell(x + s * (w + 1), y - h * .66, 3.2, 2), FROST_, 1) for s in (-1, 1)]; c.put(blob((x - w, y - h), (x + w, y - h), (x + w * .92, y), (x - w * .92, y)), ramp_, 3); c.put(rect(x - w - 1, y - h - 2, x + w + 1, y - h + 2, 1), FROST_, 1.2)
    if lid: c.put(ell(x, y - h - 3.4, w * .9, 3), ramp_, 1.6); c.put(ell(x, y - h - 7, 2.4, 2), FROST_, 1)
def note_(c, x, y, col='ffe08c', k=1.): c.flat(ell(x, y, 3.8 * k, 3 * k), col); c.flat(rect(x + 1.8 * k, y - 13 * k, x + 4 * k, y, 0), col); c.flat(poly((x + 2 * k, y - 13 * k), (x + 9 * k, y - 9 * k), (x + 8 * k, y - 6 * k), (x + 2 * k, y - 9 * k)), col)


@icon('ringboats_casserole')
def f(c):
    c.bg(B_LAKE, 24, 14, 42, 1.2, seed=1601); pot(c, 24, 41, 16, 18, POTB, False); [c.put(ell(x, y, 3.6, 3.4), GREEN, 2) for x, y in ((12, 21), (18, 19), (24.6, 20), (31, 19), (36.6, 21), (15.6, 16.4), (22, 14.8), (28.6, 15.4), (33.4, 16.6))]
    [c.flat(line(p, 2.6), 'f8ffff') for p in (((14, 11), (12, 7), (15, 3)), ((25, 9), (23, 5), (26, 1)), ((36, 11), (34, 7), (37, 3)))]


@icon('ringboats_number')
def f(c):
    c.bg(B_EVE, 24, 20, 42, 1.2, seed=1602)
    with at(24, 24, 8):
        c.put(rect(-14, -17, 14, 17, 2), PALE, 1.6); [c.flat(ell(x, -17, 2, 2), '583858') for x in range(-12, 13, 6)]
        for x0, rows in ((-10.6, ('111', '001', '111', '001', '111')), (3.6, ('010', '110', '010', '010', '111'))): [c.flat(rect(x0 + 3 * i, -10 + 4 * j, x0 + 3 * i + 3.1, -10 + 4 * j + 4.1, 0), '6c3c74') for j, r in enumerate(rows) for i, on in enumerate(r) if on == '1']
        c.flat(rect(-9, 12, 9, 13.4, 0), 'b494b4')


@icon('ringboats_oar')
def f(c):
    c.bg(B_LAKE, 14, 34, 42, 1.2, rays=9, seed=1603)
    with at(22, 23, 42): c.put(rect(-2.2, -27, 2.2, 6, 1), OAR, 1.4); c.put(blob((-5.6, 3), (5.6, 3), (7, 16), (4, 23), (-4, 23), (-7, 16)), OAR, 2)
    c.put(blob((-4, 41), (8, 37), (16, 41), (30, 38), (52, 42), (52, 54), (-4, 54)), POTB, 2); [c.put(ell(x, y, r, r * 1.3), FROST_, r * .5) for x, y, r in ((3, 31, 2.6), (11, 26, 2), (24, 33, 2.4), (31, 29, 1.8), (17, 35, 3))]


@icon('ringboats_pots')
def f(c):
    c.bg(B_EVE, 30, 30, 42, 1.1, seed=1604)
    for x, y, a, r, w in ((17, 45, 0, POTB, 12.4), (22, 32, 10, POTG, 11), (31, 21, 24, QUILT, 9.6), (41, 13, 46, POTB, 8)):
        with at(x, y, a): pot(c, 0, 0, w, 9.6, r, False)
    [c.flat(line(p, 2.2), 'fff0d4') for p in (((12, 12), (18, 7)), ((8, 22), (13, 16)))]


@icon('oneroom_goodbye')
def f(c):
    c.bg(B_HERB, 30, 20, 42, 1.1, seed=1605); c.put(rect(-4, -4, 21, 52, 1), WOOD_, 3); c.flat(rect(3, 5, 15, 21, 1), '6c4430'); c.flat(rect(3, 27, 15, 43, 1), '6c4430'); c.flat(rect(21, -4, 24, 52, 0), 'fff0c0')
    with at(33, 26, 14, .56): open_hand(c, SKIN, 1.)
    c.put(poly((22, 34), (33, 31), (36, 40), (22, 44)), TEAL_, 2); [c.flat(line(p, 2.2), 'f8fce4') for p in (((43, 13), (46, 18), (46, 24)), ((25, 13), (26, 10), (29, 7)))]


@icon('oneroom_window')
def f(c):
    c.bg(B_HERB, 24, 24, 42, 1., seed=1606); c.put(rect(11, 5, 37, 40, 1), OAR, 1.8); c.flat(rect(14, 8, 34, 37, 0), '34589c'); c.flat(rect(14, 26, 34, 37, 0), '5c94c8'); c.flat(ell(28, 15, 3.4, 3.4), 'fff4c8')
    c.put(poly((11, 5), (0, 0), (0, 44), (11, 40)), OAR, 1.6); c.flat(poly((8.6, 9), (2.4, 6), (2.4, 38), (8.6, 36)), '9cc4e4'); c.put(poly((37, 5), (48, 0), (48, 44), (37, 40)), OAR, 1.6); c.flat(poly((39.4, 9), (45.6, 6), (45.6, 38), (39.4, 36)), '9cc4e4'); note_(c, 19, 27, 'ffe08c', 1.1); note_(c, 28, 34, 'ffe08c', .9)


@icon('oneroom_lid')
def f(c):
    c.bg(B_EVE, 16, 22, 42, 1.2, rays=9, seed=1607); c.put(rect(-3, 33, 51, 50, 1), PIANO, 2.4); c.flat(rect(-3, 25, 51, 33, 0), 'fffcf0'); [c.flat(rect(x, 25, x + .9, 33, 0), 'a89c94') for x in range(4, 50, 7)]; [c.flat(rect(2 + 7 * i, 25, 6 + 7 * i, 30, 0), '2c1820') for i in range(7) if i not in (2, 6)]
    with at(24, 22, -9): c.put(rect(-30, -8, 30, 1, 1), PIANO, 2.6); c.flat(rect(-30, -8, 30, -6.4, 0), 'e0a88c')
    [c.flat(line(p, 2.4), 'fff0d4') for p in (((14, 9), (14, 3)), ((24, 8), (25, 1)), ((34, 7), (37, 2)))]


@icon('oneroom_piano')
def f(c):
    c.bg(B_EVE, 24, 44, 42, 1.2, rays=9, seed=1608)
    with at(24, 21, -16, 1.):
        c.put(poly((-14, -7), (14, -19), (19, -17), (16, -5)), PIANO, 1.4); c.put(blob((-19, -4), (17, -4), (20, 1), (17, 7), (-19, 7)), PIANO, 3); c.flat(rect(-19, -1, -9, 3.6, 0), 'fffcf0'); [c.flat(rect(-18 + 3 * i, -1, -16.6 + 3 * i, 1.6, 0), '2c1820') for i in range(3)]; [c.put(rect(x, 7, x + 3.4, 18, 0), PIANO, 1.2) for x in (-16, 1, 12)]
    [c.flat(line(p, 2.4), 'fff0d4') for p in (((8, 3), (8, 10)), ((40, 1), (40, 8)), ((24, 0), (24, 4)))]


PAINT = OWN                                                                     # what skills.py asks for
