"""Icons of the Shadow set."""
from skillparts import *

PAINT = {}


def icon(skill, stage=0):
    def reg(f): PAINT[skill, stage] = f; return f
    return reg


GLASS = ramp('2e2654 4a4280 7a70c0 b4acec e8e5ff ffffff')
SLIM = ramp('3a3166 5f55a0 8f86cc bdb6f0 e6e2ff ffffff')
GILT = ramp('4a2a1c 8a5a20 c8942e f2c14e ffe59a fffbe0')


@icon('shadow_dagger', 0)
def f(c):
    c.bg(B_SHADOW, 20, 20, 32, .7, seed=1)
    with at(32, 35, -42, 1.05): dagger(c, 36, 6.4, SLIM, edge='b49aff', grip=SHADE, hilt=GILT, glow='6d5bd0')


@icon('shadow_dagger', 1)
def f(c):
    c.bg(B_SHADOW, 24, 22, 36, .95, rays=8, seed=2)
    c.glow(24, 24, 18, '9a7aff', .8)
    with at(9, 39, 45, 1.1): dagger(c, 40, 7, SLIM, edge='b49aff', grip=SHADE, hilt=GILT)
    with at(39, 39, -45, 1.1): dagger(c, 40, 7, SLIM, edge='b49aff', grip=SHADE, hilt=GILT)
    c.glow(24, 23.6, 8, 'b49aff', .9); c.twinkle(24, 23, 7, 'b49aff')


@icon('shadow_sip')
def f(c):
    c.bg(B_SHADOW, 24, 14, 32, 1.05, seed=3)
    c.put(ell(24, 44, 10.4, 3), SHADE, 2); c.put(line([(24, 32), (24, 43)], [6, 4, 6]), SHADE, 2.4)
    c.put(blob((6, 14), (8, 26), (15, 33), (24, 35), (33, 33), (40, 26), (42, 14)), ramp('0c0a16 17132a 2a2340 463a78 7a6cc8 c9c4f0'), 9)
    c.put(ell(24, 14, 18.6, 8.6), GILT, 2, v=-.05)
    c.put(ell(24, 14.4, 16.4, 6.8), ramp('0e0b1c 1a1534 2a2260 3f3490'), 5, out='4a2a1c', v=-.12)
    m = ell(24, 14.6, 8.6, 5.2) & ~ell(20.6, 13, 7.8, 4.6)
    c.halo(m, 'c9c4f0', 3, .5); c.flat(m, 'fff6d8', .42)
    c.flat(arc(24, 14.4, 13, 100, 170, [0, 1.4, 0], 5.4), '6d5bd0', .36); c.flat(arc(24, 14.4, 13.4, -80, -20, [0, 1.4, 0], 5.6), '6d5bd0', .36)
    for x in (16, 32): c.put(ell(x, 27, 1.9), ramp('8a5a20 f2c14e fffbe0'), 1.4)
    c.put(ell(24, 29, 1.9), ramp('8a5a20 f2c14e fffbe0'), 1.4)


@icon('shadow_step')
def f(c):
    c.bg(B_SHADOW, 27, 12, 34, .75, seed=4)
    for p, w in (([(17, 16), (11, 10), (16, 4), (11, -2)], 5), ([(27, 13), (31, 7), (26, 2), (29, -3)], 6), ([(35, 20), (42, 14), (38, 7), (43, 2)], 5)):
        s = line(p, [w * .6, w, w * .8, w * .3]); c.halo(s, '6d5bd0', 3, .4); c.fire(s, ramp('3a3166 5a4ab0 8a7ae0'), .9)
    with at(23, 28, 12, 1.12):
        sole = blob((-1, -18), (6, -17), (9.6, -10), (8, -2), (5, 4), (-5, 4), (-7.6, -3), (-8.4, -11), (-6.6, -16)); heel = blob((-5, 7), (5, 7), (5.6, 13), (2.6, 17), (-2.6, 17), (-5.6, 13))
        lug = line([(-6, -5), (6.6, -5)], 1.7) | line([(-5, 0), (5.6, 0)], 1.7) | line([(-5.4, -10), (8, -10)], 1.7)
    k = dissolve(sole | heel, 5, 22, 22, 28, 4, .7)
    c.halo(sole | heel, '9a7aff', 4, .6)
    c.put(k, ramp('463a78 7a6cc8 a59af0 d6d0ff ffffff'), 3, v=.10); c.flat(lug & k, '2a2340', .42)
    c.motes(18, 'c9c4f0 e8e5ff 9a8af0', 6, (14, 3, 44, 17), behind=False, big=.3)


@icon('shadow_smoke')
def f(c):
    c.bg(B_SHADOW, 22, 26, 36, 1.15, seed=5)
    S = ramp('0a0814 151126 241c40 3a2f62 57488e')
    G = ramp('4a4280 7a70c0 a9a0ec d6d2ff ffffff ffffff')
    c.put(puff((40, 10, 7), (32, 5, 6), (45, 20, 7), (25, 4, 4)), S, 4)
    with at(19, 27, -20):
        body = ell(0, 3, 14.4) | rect(-4.6, -19, 4.6, -6)
        c.halo(body, 'c9c4f0', 5, .5)
        c.put(rect(-3.6, -26, 3.6, -19, 1), ramp('4a2a1c 8a5a34 c89458 eccb90'), 2)
        c.put(body, G, 4, v=-.12); c.put(rect(-6.4, -20.6, 6.4, -16.6, 1.6), G, 1.6)
        c.put(ell(0, 5, 11, 9.4), S, 5, out=None, v=.02); c.put(ell(0, 0, 9.6, 2.6), S, 2, out=None, v=.25)
        c.flat(line([(-10, 0), (-8, -5.4), (-4, -8)], [1, 2.4, 1]), 'ffffff', .4)
    c.put(poly((24, 26), (27, 20), (32, 17), (40, 24), (40, 36), (32, 40), (27, 34)), S, 3)
    c.put(puff((34, 24, 6), (40, 31, 7), (36, 38, 6), (44, 41, 6), (30, 44, 4)), S, 4, v=.08)
    for p in ([(29, 11), (36, 12), (32, 18)], [(40, 23), (47, 24), (43, 29)], [(26, 38), (33, 41), (27, 46)], [(41, 44), (46, 45), (44, 48)]): c.put(poly(*p), G, 1.4, sharp=True, v=.1)
    for p in ([(26, 19), (19, 24), (21, 30), (15, 34)], [(28, 35), (22, 34)]): c.flat(line(p, [1.8, 1.4, .8], False), 'ffffff', .4)


@icon('shadow_end')
def f(c):
    c.bg(B_SHADOW, 24, 24, 34, .8, seed=6)
    def lamp():
        c.put(arc(0, -15, 5.4, 170, 370, 2.4), GILT, 1.4)
        c.put(blob((-9, -9), (-4, -15), (4, -15), (9, -9)), GILT, 3); c.put(rect(-9.6, -10, 9.6, -7, 1), GILT, 1.6)
        c.put(rect(-8, -7, 8, 11), ramp('b06a1c f2c14e ffe59a fffbe0'), 6, k=.7)
        c.fire(blob((0, -4), (3.4, 2), (3.6, 6), (0, 9), (-3.6, 6), (-3.4, 2)), ramp('e8962a ffd25a ffffff'), 1.3)
        for x in (-7.4, 7.4): c.put(rect(x - 1.4, -7, x + 1.4, 11), GILT, 1.2)
        c.put(rect(-10, 11, 10, 15.4, 1), GILT, 2)
    half = poly((-6, 40), (54, 6), (54, -30), (-6, -30))
    c.glow(24, 24, 20, 'f2c14e', .5); base = c.a.copy()
    parts = []
    for dx, dy, rot in ((-4.6, -4.4, -8), (4.6, 4.4, 5)): # the lamp twice, one half of each
        c.a[:] = base; c.fig[:] = False
        with at(24 + dx, 24 + dy, rot, 1.12): lamp()
        o = nd.binary_dilation(c.fig); parts.append((c.a.copy(), o))
    u = low(half.astype(float)) >= .5; c.a[:] = base; c.fig[:] = False
    for (a, o), side in zip(parts, (u, ~u)): c.a[o & side] = a[o & side]; c.fig |= o & side
    s = line([(-2, 39.6), (24, 23.6), (50, 7)], [1, 5.4, 1], False)
    c.fire(s, ramp('6d5bd0 c9c4f0 ffffff'), .9, halo='c9c4f0', hr=5, hk=.8)
    c.motes(9, 'ffe59a f2c14e', 4, (8, 8, 42, 42), behind=False, big=.2)


@icon('shadow_long')
def f(c):
    c.bg(ramp('2a2340 3a3166 5548a0 7a6cc8 a79cec cfc9f4 f0eeff'), 10, 40, 52, .95, seed=7)
    D = '100c1e'
    c.flat(blob((26, 50), (24, 36), (18, 28), (20, 21), (28, 18), (38, 18), (46, 22), (52, 32), (52, 52)), D)
    c.flat(ell(32, 11, 7, 7.6), D); c.flat(line([(23, 24), (13, 21), (13, 12)], [7, 5.6, 5]), D); c.flat(ell(13, 11, 3.4), D)
    c.flat(blob((14.4, 8), (17, 5), (4, 15), (2, 21), (2, 21), (8, 18)) , D); c.flat(line([(12, 11), (19, 5)], 3), D)
    for x in (29, 35): c.flat(ell(x, 11, 1.5, .9), 'f2c14e', .3)
    c.a[:] = np.where((Y > 41)[..., None], c.a * .72, c.a); c.fig[:] = False
    c.flat(poly((9, 44), (26, 42), (30, 46), (12, 47)), D)
    c.glow(4, 43, 10, 'f2c14e', .7)
    with at(11, 46, 0, .94):
        m = man(0, .2); c.put(m, ramp('4a2a1c 8a5a20 c8942e f2c14e ffe59a'), 1.8); c.put(ell(0, -17.6, 2.7, 2.9), SKIN, 2, out=None)


def knife(c, L=34, hot=False):
    """Throwing knife, point up, one piece of steel with a ring at its end."""
    b = poly((0, -L * .62), (3.6, -L * .30), (3, 0), (-3, 0), (-3.6, -L * .30))
    if hot: c.halo(b, '9a7aff', 5, .9)
    c.put(ring(0, L * .36, 2.6, 2.2), IRON, 1); c.put(line([(0, 0), (0, L * .28)], 3), SHADE, 1.6, v=.06)
    for y in (3, 6): c.flat(line([(-1.6, y), (1.6, y)], 1), 'f2c14e', .4)
    facets(c, b, STEEL, 7.4, L * .62, '9a8af0' if hot else None)
    c.put(rect(-4, -1.6, 4, 1.2, .8), GILT, 1.2)


@icon('shadow_knives', 0)
def f(c):
    c.bg(B_SHADOW, 24, 20, 30, .5, seed=8)
    with at(24, 28, 0, 1.12): knife(c, 38)


@icon('shadow_knives', 1)
def f(c):
    c.bg(B_SHADOW, 24, 18, 34, .75, seed=9)
    for x, a in ((16.6, -24), (31.4, 24)):
        with at(x, 29, a, 1.12): knife(c, 38)


@icon('shadow_knives', 2)
def f(c):
    c.bg(B_SHADOW, 24, 18, 38, 1.05, rays=10, seed=10)
    for x, y, a in ((14.6, 31, -36), (33.4, 31, 36), (24, 29, 0)):
        with at(x, y, a, 1.1): knife(c, 38, True)
    c.twinkle(24, 5, 4, 'c9c4f0'); c.motes(6, 'c9c4f0 9a8af0', 3)
