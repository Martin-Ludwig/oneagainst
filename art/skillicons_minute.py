"""Icons from the first yesterday: the mill and the meadow from behind."""
import numpy as np
from skillicons_sunrise import *

OWN = {}
FLOUR = ramp('a094ac d4cccc f4ece0 fffcf4 ffffff')
CRUST = ramp('6c3418 b06c30 dca050 f8d48c fff4cc')
LEAF = ramp('1c5038 3c8848 74bc58 b4e47c f0ffc0')
SUN = ramp('b86c18 eca430 fcd458 fff09c ffffff')
PAPER = ramp('8c8ca4 c8ccdc f4f4f8 ffffff ffffff')
SKIN = ramp('8c5034 c4845c ecb488 fcdcb4 fff4dc')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def cogwheel(c, x, y, r, n, mat, hole=B_TEAL): c.put(poly(*[(x + (r if i % 4 < 2 else r * .8) * np.cos(a), y + (r if i % 4 < 2 else r * .8) * np.sin(a)) for i, a in enumerate(np.linspace(0, 6.283, 4 * n + 1)[:-1])]), mat, 2.4)


@icon('millworks_scoop')
def f(c): c.bg(B_TEAL, 26, 20, 42, 1.4, seed=5001); c.put(line([(44, 6), (30, 20)], 6), PLANK, 1.6); c.put(poly((33, 13), (37, 21), (20, 42), (5, 38), (5, 27)), PLANK, 3); c.put(ell(15, 30, 12, 8), FLOUR, 3); c.put(ell(20, 25, 7, 6), FLOUR, 2)


@icon('millworks_scoop', 1)
def f(c):
    c.bg(B_OAK, 24, 24, 42, 1.4, rays=12, seed=5002); [c.put(ell(24 + d * np.cos(a), 25 + d * np.sin(a), r, r * .92), FLOUR, 2) for a, d, r in ((.3, 15, 6), (1.5, 14, 7), (2.7, 15, 6), (3.9, 15, 7), (5.2, 15, 6))]; c.put(ell(24, 25, 13, 12), FLOUR, 4); [c.flat(ell(x, y, 1.6, 1.6), 'ffffff') for x, y in ((6, 8), (41, 7), (44, 40), (5, 42))]


@icon('millworks_flour')
def f(c): c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=5003); [c.put(ell(x, y, r, r * .86), FLOUR, 4) for x, y, r in ((11, 29, 10), (37, 29, 10), (17, 19, 11), (31, 18, 11), (24, 29, 13))]; [c.flat(line([(x, 41), (x + w, 41)], 1.8), 'd4cccc') for x, w in ((8, 9), (22, 14))]; [c.flat(line([(x, 45), (x + w, 45)], 1.8), 'b8b0c0') for x, w in ((14, 12), (32, 6))]


@icon('millworks_bread')
def f(c): c.bg(B_TEAL, 24, 24, 42, 1.4, rays=10, seed=5004); c.put(ell(24, 27, 20, 16), CRUST, 5); c.flat(line([(14, 19), (34, 19)], 4), '6c3418'); c.flat(line([(24, 19), (24, 36)], 4), '6c3418'); c.flat(line([(14, 18), (34, 18)], 1.6), 'fff4cc'); [c.flat(line([(x + 2 * np.sin(t * 5), 9 - 8 * t) for t in np.linspace(0, 1, 7)], 1.8), 'fff8e8') for x in (15, 24, 33)]


@icon('millworks_turn')
def f(c): c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=5005); cogwheel(c, 24, 25, 17, 9, PLANK); c.put(ell(24, 25, 6, 6), GOLD, 2); c.flat(ell(24, 25, 2.4, 2.4), '3c2418'); c.flat(line([(24 + 21.4 * np.cos(a), 25 + 21.4 * np.sin(a)) for a in np.linspace(-2.7, -.5, 12)], 2.4), 'fff4c8'); c.flat(poly((46, 20), (38, 15), (45, 9)), 'fff4c8')


@icon('millworks_cog')
def f(c): c.bg(B_ROSE, 24, 22, 42, 1.4, seed=5006); c.put(poly((8, 6), (16, 3), (32, 3), (40, 6), (42, 30), (24, 46), (6, 30)), IRON, 3); c.put(line([(9, 5), (17, 16)], 4), PLANK, 1); c.put(line([(39, 5), (31, 16)], 4), PLANK, 1); cogwheel(c, 24, 25, 13.4, 8, GOLD); c.flat(ell(24, 25, 4.4, 4.4), '343c60')


@icon('backmeadow_tree')
def f(c): c.bg(B_ROSE, 24, 22, 42, 1.4, seed=5007); c.put(poly((20, 26), (28, 26), (29, 47), (19, 47)), PLANK, 2); [c.put(ell(x, y, r, r), LEAF, 3) for x, y, r in ((14, 21, 10), (34, 21, 10), (24, 12, 11), (24, 23, 9))]; [c.flat(line([(x - 3, y + 2), (x, y - 1), (x + 3, y + 2)], 1.6), 'f0ffc0') for x, y in ((14, 18), (32, 16), (23, 10), (25, 24))]; c.put(line([(29, 36), (40, 47)], 3), PLANK, 1)


def sun(c, x, y, r): [c.put(line([(x + r * np.cos(a), y + r * np.sin(a)), (x + r * 1.5 * np.cos(a), y + r * 1.5 * np.sin(a))], 3.4), SUN, .8) for a in np.arange(.2, 6.4, .785)]; c.put(ell(x, y, r, r), SUN, 3)


@icon('backmeadow_rope')
def f(c): c.bg(B_TEAL, 24, 30, 42, 1.4, rays=10, seed=5008); c.put(line([(24, 0), (24, 20)], 4), PLANK, 1); [c.flat(line([(22.6, y + 2), (25.6, y)], 1.4), '744428') for y in (2, 7, 12)]; sun(c, 24, 31, 10.4); c.put(ell(24, 19, 3.4, 3.4), IRON, 1)


@icon('backmeadow_tea')
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, seed=5009); c.put(poly((9, 17), (39, 17), (34, 46), (14, 46)), PAPER, 3); c.put(ell(24, 17, 15.6, 4.4), CRUST, 1.4); c.flat(poly((11.4, 27), (36.6, 27), (35.4, 34), (12.6, 34)), '50a48c'); c.put(line([(32, 17), (37, 27)], 1.6), PAPER, .5); c.put(poly((34, 26), (41, 26), (41, 34), (34, 34)), SUN, 1); [c.flat(line([(x + 2 * np.sin(t * 5), 11 - 9 * t) for t in np.linspace(0, 1, 7)], 1.8), 'fff8e8') for x in (17, 27)]


@icon('backmeadow_sun')
def f(c): c.bg(B_PLUM2, 24, 30, 42, 1.4, seed=5010); [c.flat(line(q, 2), 'fff0b0') for q in ([(12, 3), (15, 14)], [(24, 1), (24, 10)], [(36, 3), (33, 14)])]; sun(c, 24, 28, 10.4); c.flat(line([(6, 46), (42, 46)], 2.4), 'fce8b0')


@icon('backmeadow_cue')
def f(c):
    c.bg(B_TEAL, 20, 26, 42, 1.4, seed=5011); c.put(poly((0, 4), (14, 6), (19, 16), (22, 22), (18, 25), (18, 38), (8, 46), (0, 46)), SKIN, 3); c.flat(line([(12, 29), (19, 28)], 2.6), '6c2c30'); c.put(poly((19, 12), (26, 9), (31, 18), (30, 40), (23, 44), (20, 34)), SKIN, 2.4); [c.flat(line([(22 + 2 * i, 13 - i), (24.6 + 2 * i, 24)], 1.2), '8c5034') for i in (1, 2)]
    [c.flat(line([(26 + r * np.cos(a), 28 + r * np.sin(a)) for a in np.linspace(-.6, .6, 9)], 2.2), 'fff4c8') for r in (11, 16, 21)]
