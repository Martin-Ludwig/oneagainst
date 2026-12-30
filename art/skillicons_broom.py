"""Icons from the long floor: a nail, dust, boards and the wind of a broom."""
import numpy as np
from skillicons_crank import *

OWN = {}
PLANK = ramp('3c2018 744428 b0784c e0b080 fce4bc')
RUST = ramp('3c1c14 74341c b0602c e09c58 fcd8a0')
DUSTI = ramp('5c5678 948cac c8c0d8 f4f0fc ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('floor_nail')
def f(c): c.bg(B_TEAL, 20, 28, 42, 1.5, rays=11, seed=4801); c.put(line([(8, 43), (18, 30), (27, 27), (36, 14)], 5), RUST, 2); c.put(poly((4, 48), (7, 39), (12, 43)), RUST, .8); c.put(line([(29, 8), (43, 19)], 5), RUST, 2); [c.flat(line([a, b], 2), 'f8fff8') for a, b in (((14, 18), (9, 13)), ((22, 14), (20, 7)), ((34, 36), (40, 41)))]


@icon('floor_dust')
def f(c):
    c.bg(B_PLUM2, 24, 22, 42, 1.4, seed=4802); [c.put(ell(x, y, a, b), DUSTI, 4) for x, y, a, b in ((12, 31, 11, 10), (36, 31, 11, 10), (17, 20, 10, 9), (31, 19, 11, 10), (24, 30, 13, 12))]; [c.flat(line([(x - 3, 28), (x, 25), (x + 3, 28)], 1.8), '343050') for x in (18, 30)]; c.flat(line([(19, 33), (24, 36.4), (29, 33)], 1.8), '343050'); [c.flat(ell(x, 32, 2.2, 1.4), 'f0a8b8') for x in (14.6, 33.4)]; [c.put(ell(x, y, 2.4, 2.4), DUSTI, .8) for x, y in ((7, 12), (42, 11), (40, 44))]


@icon('floor_plank')
def f(c):
    c.bg(B_ROSE, 24, 14, 42, 1.5, rays=11, seed=4803); c.put(poly((-2, 38), (50, 38), (50, 50), (-2, 50)), PLANK, 2); c.flat(poly((10, 38), (32, 38), (32, 44), (10, 44)), '241018'); c.put(poly((8, 38), (15, 38), (41, 9), (32, 3)), PLANK, 4); [c.flat(line([a, b], 1.1), '744428') for a, b in (((14, 34), (33, 10)), ((13, 37), (37, 9)))]; c.put(ell(34, 8.6, 1.8, 1.8), STEEL, .8); [c.flat(line([a, b], 2), 'fff8f0') for a, b in (((40, 22), (46, 28)), ((32, 30), (37, 35)), ((24, 6), (18, 2)))]


@icon('floor_gust')
def f(c):
    c.bg(B_TEAL, 14, 24, 42, 1.3, seed=4804)
    for y, w, r in ((13, 28, 6), (25, 36, 7), (37, 24, 5)): t = np.linspace(1.57, -2.6, 13); c.put(line([(1, y), (w - 6, y), *[(w + r * np.cos(a), y - r + r * np.sin(a)) for a in t]], 4), DUSTI, 1.4)
    [c.put(ell(x, y, 2.4, 2), GOLD, .8) for x, y in ((40, 34), (34, 43), (44, 8))]; [c.flat(ell(x, y, 1.4, 1.4), 'f8fff8') for x, y in ((8, 19), (14, 31), (6, 43))]


@icon('floor_board')
def f(c):
    c.bg(B_OAK, 24, 10, 40, 1.2, seed=4805); c.put(poly((-2, 6), (19, 6), (13, 50), (-2, 50)), PLANK, 3); c.put(poly((29, 6), (50, 6), (50, 50), (35, 50)), PLANK, 3); c.flat(poly((19.6, 6), (28.4, 6), (34, 50), (14, 50)), '10101e'); [c.flat(line([a, b], 1), '744428') for a, b in (((9, 8), (4, 46)), ((14, 8), (9, 44)), ((39, 8), (45, 46)), ((34, 8), (40, 44)))]
    for x, y, k in ((24, 24, 1), (24.6, 39, 1.2)):
        for d in (-3.2, 3.2): c.flat(ell(x + d * k, y, 2.4 * k, 2.9 * k), 'fff8e0'); c.flat(ell(x + d * k + .5, y + .4, 1.1 * k, 1.5 * k), '10101e')
