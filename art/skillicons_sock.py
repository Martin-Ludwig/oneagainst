"""Icons from the rug: wool, a large Hopper and a sock."""
import numpy as np
from skillicons_title import *

OWN = {}
WOOLP = ramp('34184c 5c307c 8c58b0 c094dc f0d8fc')
SOCKT = ramp('0c4450 18747c 34b0a8 90ecd4 e0fff4')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('rug_lasso')
def f(c):
    c.bg(B_TEAL, 26, 16, 42, 1.4, rays=10, seed=4601); t = np.linspace(0, 6.283, 33); c.put(poly(*[(27 + 18 * np.cos(a), 15 + 10 * np.sin(a)) for a in t], *[(27 + 12.6 * np.cos(a), 15 + 5.6 * np.sin(a)) for a in t[::-1]]), WOOLP, 2); [c.flat(line([(27 + 17.4 * np.cos(a), 15 + 9.6 * np.sin(a)), (27 + 13 * np.cos(a + .16), 15 + 6 * np.sin(a + .16))], 1), '34184c') for a in np.arange(0, 6.2, .42)]
    c.put(line([(17, 23), (14, 31), (22, 38), (14, 44), (2, 47)], 5), WOOLP, 2); [c.flat(line([(x - 2, y - 1.4), (x + 2, y + 1.4)], 1), '34184c') for x, y in ((16, 27), (16, 33), (21, 38), (15, 43), (8, 45))]; c.put(ell(17, 23, 4.2, 4.2), WOOLP, 1.6)


@icon('rug_nap')
def f(c):
    c.bg(B_PLUM2, 24, 28, 40, 1.4, seed=4602); c.put(ell(23, 29, 18, 16), SOCKT, 7)
    for i, (a, b) in enumerate((((7, 24), (34, 17)), ((5, 31), (39, 24)), ((8, 38), (40, 31)))): c.flat(line([a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2 + 5), b], 1.6), '18747c')
    for a, b in (((16, 14), (12, 43)), ((25, 13), (24, 45)), ((33, 16), (35, 41))): c.flat(line([a, ((a[0] + b[0]) / 2 + 5, 29), b], 1.4), '0c4450')
    c.put(line([(37, 40), (43, 44), (48, 42)], 3), SOCKT, 1); [c.flat(line([(x, y), (x + s, y), (x, y + s), (x + s, y + s)], 1.8), 'fcf4ff') for x, y, s in ((35, 13, 4), (41, 5, 5))]


@icon('rug_gallop')
def f(c):
    G_ = ramp('1c3c14 3c6c20 7ca030 c4d458 f4f8b0'); c.bg(B_ROSE, 22, 24, 42, 1.4, rays=9, seed=4603); [c.flat(line([a, b], 2), 'fff8f0') for a, b in (((40, 14), (47, 11)), ((42, 22), (49, 21)))]
    for a in ([(30, 28), (40, 12), (45, 40), (39, 44)], [(26, 30), (33, 17), (36, 42), (30, 46)]): c.put(line(a, 3.6), G_, 1.2)
    c.put(blob((8, 27), (18, 19), (32, 21), (44, 30), (34, 34), (18, 34)), G_, 4); [c.put(line([(15, 32), (11, 40), (6, 42)], 2.4), G_, 1)]; c.put(blob((2, 22), (6, 12), (15, 12), (18, 20), (14, 28), (6, 28)), G_, 4); [c.put(line([(12, 13), (16, 5), (24, 1)], 1.8), G_, .8), c.put(line([(8, 12), (9, 4), (14, -1)], 1.8), G_, .8)]; c.flat(ell(7, 19, 2, 2.8), '181828'); c.flat(ell(6.4, 18, .9, 1), 'ffffff')
    c.put(blob((20, 21), (23, 15), (28, 18), (34, 15), (35, 23), (33, 30), (22, 30)), PLUM, 2.4); c.flat(line([(21, 28), (34, 28)], 1.6), 'fce488'); c.put(line([(27, 30), (27, 38)], 2), GOLD, .8)


@icon('rug_sock')
def f(c):
    c.bg(B_TEAL, 26, 22, 42, 1.5, rays=11, seed=4604); c.put(blob((20, 4), (37, 4), (37, 18), (36, 31), (28, 42), (13, 45), (4, 39), (6, 30), (16, 28), (20, 20)), MATCH, 5)
    for a, b in (((20, 13), (37, 13)), ((20, 20), (37, 20)), ((18, 27), (36, 27))): c.flat(line([a, b], 3), '8c58b0')
    c.put(blob((27, 41), (13, 45), (4, 39), (6, 30), (12, 29), (13, 37)), PLUM, 3); c.put(rect(18, 2, 39, 8, 2), PLUM, 2); c.flat(ell(33, 33, 3.6, 3), 'dc7c2c'); [c.flat(line([(33 + a, 30), (33 + a, 36)], .9), '5c3c14') for a in (-2, 2)]


@icon('rug_static')
def f(c):
    c.bg(B_PLUM2, 24, 22, 40, 1.8, rays=14, seed=4605); c.put(blob((-3, 34), (6, 29), (12, 33), (18, 30), (24, 36), (31, 32), (38, 36), (51, 31), (52, 52), (-4, 52)), WOOLP, 5); [c.put(line([(x, 36), (x + 3, 30), (x + 8, 31)], 2), WOOLP, .8) for x in (4, 16, 36)]
    S_ = ramp('8c5838 c48c5c ecc090 fce4c4 fff8ec'); c.put(poly((40, -3), (51, -3), (51, 13), (41, 15), (31, 18), (27, 14), (31, 10), (38, 8)), S_, 3); c.flat(line([(29, 14.6), (31, 16)], 2), 'f8d8e0'); [c.put(poly((26, 14), (17, 19), (22, 21), (14, 30), (28, 22), (22.6, 20)), GOLD, 1)]; [c.flat(line([a, b], 1.6), 'fffbd8') for a, b in (((16, 12), (12, 9)), ((22, 9), (20, 4)), ((11, 20), (6, 19)), ((29, 25), (32, 29)))]
