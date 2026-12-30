"""Icons from the drawer: rubber bands, a battery, keys and a manual."""
import numpy as np
from skillicons_sock import *

OWN = {}
BAND = ramp('7c380c c4701c f0a040 fcd490 fff4dc')
B_OAK = ramp('241828 54343c 8c5c4c c89470 f0ccA0 fff4dc'.lower())
CELL = ramp('142450 2c4c90 5c84c8 a0c4f0 e4f4ff')
PAGE = ramp('a89880 dccca8 f8f0d8 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def loop(c, pts, w, m, shade): c.put(line(pts + [pts[0], pts[1]], w), m, shade)


def key(c, o, a, k=1., m=GOLD):
    """A key: o the middle of its bow, a the direction of the shaft in degrees."""
    o = np.array(o, float); d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); n = np.array([-d[1], d[0]]); q = lambda u, v: tuple(o + (d * u + n * v) * k); c.put(line([q(6, 0), q(28, 0)], 4.4 * k), m, 1.4); [c.put(line([q(u, 0), q(u, 7)], 4 * k), m, 1.2) for u in (19, 26)]; t = np.linspace(0, 6.283, 25); c.put(poly(*[tuple(o + 9 * k * np.array([np.cos(i), np.sin(i)])) for i in t], *[tuple(o + 4.2 * k * np.array([np.cos(i), np.sin(i)])) for i in t[::-1]]), m, 2)


@icon('bands_tangle')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, rays=11, seed=4701); loop(c, [(8, 14), (22, 6), (40, 12), (42, 28), (28, 40), (10, 36)], 4.4, BAND, 1.6); loop(c, [(16, 40), (6, 24), (20, 16), (38, 22), (34, 42)], 4.4, PLUM, 1.6); c.put(line([(12, 34), (24, 24), (40, 16)], 4.4), BAND, 1.6)


@icon('bands_plaster')
def f(c):
    c.bg(B_ROSE, 24, 18, 42, 1.3, seed=4702); S_ = ramp('8c5838 c48c5c ecc090 fce4c4 fff8ec'); c.put(poly((14, -2), (34, -2), (32, 50), (16, 50)), S_, 6)
    for i, y in enumerate((6, 14, 22, 30, 38)): c.put(poly((11, y + 3), (37, y - 2), (37, y + 6), (11, y + 11)), PAGE, 2)
    c.put(rect(22, 20, 31, 27, 1), TEAL, 1.4); [c.flat(line([(12, y), (36, y - 5)], .9), 'c4b494') for y in (8, 16, 24, 32, 40)]


@icon('bands_charge')
def f(c):
    c.bg(B_PLUM2, 24, 24, 44, 1.8, rays=15, seed=4703); c.put(rect(18, 1, 30, 8, 1), STEEL, 2); c.put(rect(11, 6, 37, 46, 3), CELL, 6); c.put(rect(11, 6, 37, 17, 3), BAND, 3); c.put(poly((28, 9), (14, 29), (23, 29), (18, 45), (36, 23), (26, 23), (33, 9)), GOLD, 2); [c.flat(line([a, b], 2), 'fffbd8') for a, b in (((6, 14), (1, 11)), ((42, 14), (47, 11)), ((6, 34), (1, 37)), ((42, 34), (47, 37)))]


@icon('bands_ink')
def f(c):
    INKG = ramp('0c2c28 145048 208074 48b8a0 a8f0d4'); c.bg(B_ROSE, 16, 16, 42, 1.3, seed=4704); c.put(blob((-2, 36), (10, 28), (26, 20), (32, 14), (38, 20), (30, 28), (16, 38), (2, 46)), INKG, 3); [c.flat(line([(x, y), (x + 9, y - 7)], 1), '48b8a0') for x, y in ((3, 40), (12, 34), (20, 28))]; c.put(poly((30, 12), (38, 20), (43, 13), (37, 7)), ramp('0c2c28 145048 208074'), 1.4); c.put(poly((37, 7), (43, 13), (52, 3), (47, -3)), LACE, 2); [c.put(ell(x, y, 2, 2), INKG, .8) for x, y in ((8, 23), (22, 42), (36, 32))]


@icon('bands_belt')
def f(c):
    c.bg(B_TEAL, 24, 18, 42, 1.4, rays=9, seed=4705); c.put(poly((12, -2), (36, -2), (34, 20), (40, 50), (8, 50), (14, 20)), CELL, 5)
    for y, m in ((18, BAND), (24, GOLD), (30, BAND)): c.put(line([(9, y), (24, y + 3), (39, y)], 6), m, 1.8)
    c.put(rect(17, 17, 31, 36, 2), STEEL, 2); c.flat(rect(20.4, 21, 27.6, 32, 1), '343c58'); c.put(line([(24, 20), (24, 33)], 2.6), GOLD, .8)


def ring_(c, x, y, r=15): t = np.linspace(0, 6.283, 33); c.put(poly(*[(x + r * np.cos(i), y + r * np.sin(i)) for i in t], *[(x + (r - 3.6) * np.cos(i), y + (r - 3.6) * np.sin(i)) for i in t[::-1]]), STEEL, 1.4)


@icon('keys_bunch')
def f(c): c.bg(B_OAK, 24, 16, 40, 1.3, seed=4706); ring_(c, 24, 13, 13); key(c, (14, 23), 112, .82, STEEL); key(c, (34, 23), 68, .82, BAND); key(c, (24, 26), 90, .82)


@icon('keys_bunch', 1)
def f(c): c.bg(B_ROSE, 24, 16, 42, 1.5, rays=11, seed=4707); ring_(c, 30, 12, 13); key(c, (24, 25), 128, .82, BAND); key(c, (17, 16), 160, .72, STEEL); key(c, (36, 27), 100, .82); [c.flat(line([a, b], 2), 'fff8f0') for a, b in (((45, 24), (48, 31)), ((46, 38), (43, 45)), ((3, 34), (6, 41)))]


@icon('keys_bunch', 2)
def f(c):
    c.bg(B_TEAL, 26, 26, 44, 1.8, rays=15, seed=4708); c.put(rect(22, 9, 47, 43, 5), GOLD, 6); c.put(ell(33, 24, 5.6, 5.6), ramp('241828 3c2c40'), .6); c.put(poly((31, 26), (35, 26), (37.6, 37), (28.4, 37)), ramp('241828 3c2c40'), .6); key(c, (8, 24), 0, .94, STEEL); [c.flat(line([a, b], 2), 'fffbd8') for a, b in (((18, 9), (14, 4)), ((18, 40), (14, 45)), ((24, 4), (23, 0)))]


@icon('keys_scratch')
def f(c):
    c.bg(B_PLUM2, 20, 24, 40, 1.4, seed=4709); c.put(rect(4, 5, 32, 45, 5), STEEL, 5); D = ramp('18142c 342c48'); c.put(ell(18, 20, 6, 6), D, .6); c.put(poly((16, 22), (20, 22), (23, 36), (13, 36)), D, .6); [c.flat(line([a, b], 1.8), 'f8fcff') for a, b in (((6, 12), (15, 9)), ((22, 30), (30, 26)), ((7, 41), (16, 38)))]; [c.put(poly((x, y), (x + a, y + b), (x + a * .5 + 3, y + b * .5 + 3)), GOLD, .8) for x, y, a, b in ((27, 18, 14, -10), (28, 24, 18, -1), (26, 28, 14, 12))]; [c.flat(ell(x, y, 1.4, 1.4), 'fce488') for x, y in ((44, 14), (46, 32), (38, 42))]


@icon('keys_oil')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.5, rays=12, seed=4710); t = np.arange(0, 6.283, 6.283 / 64); R_ = lambda i: 19 if (i // 4) % 2 else 14.6; c.put(poly(*[(24 + R_(i) * np.cos(a), 24 + R_(i) * np.sin(a)) for i, a in enumerate(t)]), GOLD, 4); c.put(ell(24, 24, 9.6, 9.6), BAND, 2); c.put(ell(24, 24, 4.4, 4.4), ramp('241828 4c3440'), .8); c.flat(ell(17, 15, 3, 2), 'fffbe0')


@icon('keys_manual')
def f(c):
    c.bg(B_TEAL, 24, 30, 42, 1.4, seed=4711); K = lambda x, y: (24 + x * np.cos(.35) - y * np.sin(.35), 21 + x * np.sin(.35) + y * np.cos(.35)); c.put(poly(K(-17, -15), K(17, -15), K(17, 17), K(-17, 17)), PAGE, 3); [c.flat(line([K(-16, y), K(16, y)], .8), 'a89880') for y in (10, 12.6, 15.2)]; c.put(poly(K(-19, -17), K(17, -17), K(17, 7), K(-19, 7)), GOLD, 4); [c.flat(poly(K(x, y), K(x + 6, y), K(x + 6, y + 4.4), K(x, y + 4.4)), m) for x, y, m in ((-15, -12, '34b0a8'), (-7, -12, '8c58b0'), (1, -12, '5c84c8'), (-15, -5, 'dc7c2c'), (-7, -5, '64a054'), (1, -5, 'f8f0d8'))]; c.put(poly(K(9, -17), K(17, -17), K(17, -9)), PAGE, 1); [c.flat(line([a, b], 2), 'f8fff8') for a, b in (((6, 6), (4, 0)), ((14, 3), (13, -2)), ((40, 7), (43, 1)))]


@icon('keys_ring')
def f(c):
    c.bg(B_PLUM2, 24, 18, 42, 1.4, rays=10, seed=4712); c.put(poly((15, 5), (33, 5), (42, 18), (39, 48), (9, 48), (6, 18)), CELL, 6); c.put(line([(15, 5), (24, 14), (33, 5)], 4), STEEL, 1.4); c.flat(line([(24, 15), (24, 48)], 1.4), '142450'); [key(c, q, 90, .46, m) for q, m in (((13, 18), GOLD), ((19, 27), STEEL), ((12, 34), BAND), ((30, 21), BAND), ((36, 28), GOLD), ((30, 35), STEEL))]
