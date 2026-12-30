"""Icons of the ring room: a chair of his own, a mat, a rope, chalk, and a gong."""
from raster import bezier
from skillicons_alone import *

OWN = {}
B_NIGHT = ramp('141c40 28386c 4c649c 88a4cc c8dcf0 f8ffff')
B_PLUM = ramp('24182c 443050 705478 a48cac d8c8d8 fff8f4')
B_AMBER = ramp('3c1c20 74402c b47838 e4b45c fce4a0 fffcf0')
CHAIRW = ramp('6c3c20 a8683c dc9c60 f8d090 fff0d0')
MATB = ramp('1c3468 3468a4 5c9cd4 a0d0f4 f0fcff')
MATG = ramp('20484c 3c7c80 6cb4b0 b0e4d8 f4fff8')
GOLDG = ramp('6c3c10 b07820 e8b040 fcdc80 fff8d8')
SLATE = ramp('201c30 38344c 504c68 746c8c a49cb8')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


@icon('ringroom_chair')
def f(c):
    c.bg(B_NIGHT, 28, 20, 42, 1.2, seed=1701)
    with at(23, 25, -7):
        [c.put(rect(x, -20, x + 4.4, 20, 1), CHAIRW, 1.6) for x in (-13, 8.6)]; [c.put(rect(-10, y, 10, y + 6, 1.4), CHAIRW, 1.8) for y in (-18, -8)]; c.put(poly((-14, 2), (13, 2), (18, 9), (-18, 9)), CHAIRW, 1.8); c.put(rect(-17, 9, 17, 12, .6), CHAIRW, 1); [c.put(rect(x, 12, x + 4.4, 26, 1), CHAIRW, 1.6) for x in (-16, 11.6)]
    [c.flat(line(p, 2.2), 'fff0c8') for p in (((42, 20), (46, 20)), ((41, 29), (45, 31)))]


@icon('ringroom_mat')
def f(c):
    c.bg(B_PLUM, 24, 24, 42, 1.2, seed=1702)
    with at(25, 25, -20):
        c.put(rect(-20, -11, 14, 12, 2), MATB, 7); [c.put(rect(x, -11.6, x + 4, 12.6, .6), PALE, 4) for x in (-13, 1)]; c.put(ell(14, .5, 8, 11.6), MATB, 3)
        c.flat(line([(14 + (5.8 - .62 * a) * np.cos(a), .5 + (8.8 - .94 * a) * np.sin(a)) for a in np.linspace(0, 8.4, 40)], 1.5), '1c3468')


@icon('ringroom_rope')
def f(c):
    c.bg(B_AMBER, 24, 30, 42, 1.2, seed=1703)
    A = np.array(bezier([(11, 13), (2, 30), (12, 52), (52, 44), (40, 22), (26, 18)], 26)); B = np.array(bezier([(37, 13), (46, 30), (36, 52), (-4, 44), (8, 22), (22, 18)], 26))
    for Q in (B, A): c.put(line(Q, 4.6), MATB, 1.6); [c.put(line(Q[k:k + 4], 4.6), PALE, 1.6) for k in range(1, 24, 6)]
    for x, a in ((11, 24), (37, -24)):
        with at(x, 10, a): c.put(rect(-3.8, -10, 3.8, 5, 2), CHAIRW, 2.4); c.flat(rect(-3.8, 1.4, 3.8, 3, 0), '6c3c20')
    [c.flat(line(p, 2.2), 'fffcf0') for p in (((24, 5), (24, 11)), ((3, 40), (6, 44)), ((45, 40), (42, 44)))]


@icon('ringroom_cross')
def f(c):
    c.bg(SLATE, 24, 20, 44, .9, seed=1704); [c.flat(rect(-2, y, 50, y + 1.4, 0), '241c30') for y in (11, 25, 39)]
    for p in (((10, 10), (38, 38)), ((38, 9), (10, 39))): c.flat(line(p, 7.4), 'dcd8e8'); c.flat(line(p, 4.6), 'ffffff')
    [c.flat(ell(x, y, r, r), 'dcd8e8') for x, y, r in ((8, 25, 1.2), (24, 7, 1), (40, 26, 1.3), (25, 42, 1.2), (15, 43, .9))]


@icon('ringroom_gong')
def f(c):
    c.bg(B_NIGHT, 24, 26, 42, 1.3, rays=11, seed=1705); [c.flat(line([(23 + r * np.cos(a), 25 + r * np.sin(a)) for a in np.linspace(a0, a0 + 1.5, 16)], 2.4), 'fce4a0') for r in (22,) for a0 in (2.4, 5.5)]
    c.put(ell(23, 25, 16.4, 16.4), GOLDG, 2.4); c.put(ell(23, 25, 12.4, 12.4), GOLDG, 6); c.put(ell(23, 25, 5.4, 5.4), GOLDG, 3)
    with at(37, 37, -46): c.put(rect(-1.6, 0, 1.6, 20, .6), CHAIRW, 1.2); c.put(ell(0, -2, 6, 6), PALE, 4)


PAINT = OWN                                                                     # what skills.py asks for
