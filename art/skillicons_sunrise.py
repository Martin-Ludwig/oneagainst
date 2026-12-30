"""Icons from the climb up the stove: the oven door and the chimney."""
import numpy as np
from skillicons_broom import *

OWN = {}
IRON = ramp('181c34 343c60 5c6890 94a4c8 dce4f8')
SOOT = ramp('10101f 28284a 4c4e78 8088b4 b8c4e8')
FIRE = ramp('c84c18 f08828 fcc048 fff0a0 ffffff')
BERRY = ramp('4c1434 943060 d8588c f498b8 fce0e8')
FLINT = ramp('283048 546080 8c9cb8 c8d4e4 ffffff')


def icon(skill, stage=0):
    def reg(f): OWN[skill, stage] = f; return f
    return reg


def star(c, x, y, r, n=8): [c.flat(line([(x + r * .3 * np.cos(a), y + r * .3 * np.sin(a)), (x + r * (1 if i % 2 else .7) * np.cos(a), y + r * (1 if i % 2 else .7) * np.sin(a))], 2), 'fff0a0') for i, a in enumerate(np.arange(0, 6.28, 6.283 / n))]; c.put(ell(x, y, r * .34, r * .34), FIRE, 1.4)


@icon('ovendoor_sparks')
def f(c): c.bg(B_TEAL, 24, 22, 42, 1.4, seed=4901); c.put(poly((1, 24), (8, 13), (19, 16), (20, 27), (12, 38), (3, 35)), FLINT, 2); c.put(poly((47, 24), (39, 14), (29, 18), (28, 29), (36, 39), (46, 35)), FLINT, 2); star(c, 24, 14, 13)


@icon('ovendoor_pie')
def f(c):
    c.bg(B_PLUM2, 22, 26, 42, 1.4, seed=4902); c.put(poly((4, 34), (40, 22), (44, 31), (42, 42), (6, 42)), FIRE, 2); c.put(poly((4, 34), (40, 22), (45, 27), (42, 33), (8, 38)), PLANK, 2); c.put(ell(42, 27, 4.6, 6), PLANK, 1.6); [c.flat(line([(x, y), (x + 5, y - 1.6)], 1.6), '744428') for x, y in ((15, 33), (24, 30), (32, 27.4))]
    [c.flat(line([(x + 2.4 * np.sin(t * 5), 21 - 15 * t) for t in np.linspace(0, 1, 9)], 2.4), 'fff4e8') for x in (14, 24, 34)]


@icon('ovendoor_berries')
def f(c):
    c.bg(B_TEAL, 24, 24, 42, 1.4, seed=4903); P = [(24 + 17 * np.cos(a), 27 + 15 * np.sin(a)) for a in np.arange(-.98, 4.13, .5)]; c.flat(line(P, 1.4), 'fce8d0'); [(c.put(ell(x, y, 4.6, 4.6), BERRY, 1.4), c.flat(ell(x - 1.3, y - 1.5, 1.2, 1.2), 'ffffff')) for x, y in P]
    c.put(poly((24, 12), (12, 4), (11, 17)), GOLD, 1.6); c.put(poly((24, 12), (36, 4), (37, 17)), GOLD, 1.6); c.put(line([(24, 12), (19, 24)], 3), GOLD, .8); c.put(line([(24, 12), (29, 24)], 3), GOLD, .8); c.put(ell(24, 12, 3.4, 3.4), GOLD, 1)


@icon('ovendoor_mitten')
def f(c): c.bg(B_ROSE, 24, 24, 42, 1.4, rays=12, seed=4904); c.put(poly((2, 32), (46, 32), (46, 49), (2, 49)), IRON, 2); [c.put(poly((x, 18), (x + 7, 18), (x + 7, 36), (x, 36)), IRON, 1.4) for x in (7, 34)]; c.put(line([(5, 18), (43, 18)], 9), FIRE, 2.4); c.flat(line([(8, 15.8), (38, 15.8)], 1.8), 'ffffff'); [c.flat(line([(x + 1.6 * np.sin(t * 5), 11 - 8 * t) for t in np.linspace(0, 1, 7)], 1.8), 'fff0a0') for x in (14, 24, 34)]


@icon('ovendoor_ladder')
def f(c):
    c.bg(B_OAK, 30, 20, 42, 1.4, seed=4905); a, b = np.array([8, 5.]), np.array([32, 46.]); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]) * 7.4
    for t in np.linspace(.12, .9, 6): p = a + (b - a) * t; c.put(line([tuple(p - n), tuple(p + n)], 3), PLANK, 1)
    [c.put(line([tuple(a + s * n), tuple(b + s * n)], 4), PLANK, 1.4) for s in (-1, 1)]; [c.flat(line([p, q], 2), 'fff8f0') for p, q in (((4, 22), (8, 30)), ((1, 30), (7, 39)), ((36, 8), (28, 5)))]


@icon('flue_brush')
def f(c): c.bg(B_TEAL, 24, 18, 42, 1.4, rays=11, seed=4906); c.put(line([(24, 20), (24, 50)], 4.4), PLANK, 1.4); [c.put(line([(24, 18), (24 + 16 * np.cos(a), 18 + 14 * np.sin(a))], 2.6), SOOT, .8) for a in np.arange(0, 6.28, .33)]; c.put(ell(24, 18, 6, 6), GOLD, 2)


@icon('flue_brush', 1)
def f(c): c.bg(B_TEAL, 24, 40, 42, 1.4, seed=4907); [c.put(ell(x, y, r, r * .92), SOOT, 3) for x, y, r in ((13, 38, 9), (35, 38, 9), (24, 33, 11), (24, 42, 9))]; [c.put(ell(x, y, r, r), SOOT, 1) for x, y, r in ((14, 14, 4), (30, 9, 5), (38, 20, 3))]; [c.flat(line([(x, y), (x, y + 7)], 1.8), 'f0fcf8') for x, y in ((14, 2), (22, 12), (38, 8))]


@icon('flue_cough')
def f(c):
    c.bg(B_ROSE, 24, 24, 42, 1.4, seed=4908); [c.put(ell(x, y, r, r * .9), SOOT, 4) for x, y, r in ((12, 32, 11), (36, 32, 11), (16, 19, 11), (32, 18, 12), (24, 28, 14))]
    for x in (17.6, 30.4): c.flat(ell(x, 24, 4.6, 5.6), 'fffce8'); c.flat(ell(x - .8, 25, 2.2, 3), '10101e'); c.flat(ell(x - .2, 23.6, 1, 1), 'ffffff')


@icon('flue_warmth')
def f(c): c.bg(B_PLUM2, 24, 24, 42, 1.4, seed=4909); c.put(poly((14, -2), (34, -2), (34, 50), (14, 50)), FIRE, 5); [c.put(poly((11.6, y), (36.4, y), (36.4, y + 5), (11.6, y + 5)), IRON, 1.4) for y in (7, 36)]; [c.flat(line([(x + 2 * np.sin(t * 6), 32 - 18 * t) for t in np.linspace(0, 1, 9)], 2.2), 'fff0a0') for x in (6, 42)]


@icon('flue_echo')
def f(c): c.bg(B_TEAL, 13, 26, 42, 1.4, seed=4910); c.put(ell(12, 26, 7, 7), GOLD, 2); [c.put(line([(12 + r * np.cos(a), 26 + r * np.sin(a)) for a in np.linspace(-.95, .95, 13)], w), LACE, 1.2) for r, w in ((17, 5), (29, 3.4))]


@icon('flue_handprint')
def f(c):
    c.bg(B_OAK, 24, 20, 42, 1.4, seed=4911); c.put(poly((16, 4), (32, 4), (44, 16), (39, 23), (36, 20), (38, 48), (10, 48), (12, 20), (9, 23), (4, 16)), SOOT, 4); c.put(poly((17, 3), (31, 3), (24, 13)), GOLD, 1.2); c.flat(line([(24, 13), (24, 47)], 1.4), '10101e')
    for x, y in ((17.6, 32), (31, 25)): c.flat(ell(x, y, 3.2, 3), 'c8d0ec'); [c.flat(line([(x, y), (x + 5.4 * np.sin(a), y - 5.6 * np.cos(a))], 1.7), 'c8d0ec') for a in (-.9, -.35, .15, .65, 1.3)]
