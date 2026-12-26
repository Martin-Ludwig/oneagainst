"""The cabinet of the Archivist: shut, with one drawer open, and on its side."""
from clock import pose
from paper import *

MATS = DESK
SIZE = W, H, OX, OY = 116, 112, 62, 10
REST = BASE | dict(open=0., fell=0.)


def draw(p):
    f = Figure(p, SIZE, 1.); c = f.c; T = rot('z', -80 * p['fell']); o = np.array([-16. * p['fell'], 0, 0]) + (0, 14 * p['fell'], 0); g = lambda v: o + T @ np.array(v, float)
    c.hull(g((0, 38, 0)), slab(14, 38, 16, 1), 'green', R=T); c.hull(g((0, 77, 0)), slab(15, 1.4, 17, .4), 'steel', R=T)
    for i in range(3):
        y = 14 + 24 * i; out = 17 * p['open'] if i == 1 else (13 if p['fell'] and i != 1 else 0)
        if out:
            c.hull(g((14 + out / 2, y - 2, 0)), slab(out / 2 + 1, 7.4, 13, .4), 'black', R=T)
            for k in range(5): c.hull(g((15 + (out - 2) * k / 5, y + 6 + 2 * (k % 2), 0)), slab(.7, 5, 11.6, .1), ('paper', 'old', 'paper', 'stamp', 'paper')[k], R=T @ rot('z', 6 * k - 10))
        c.hull(g((14.6 + out, y, 0)), slab(1.2, 10, 14, .5), 'steel', R=T); c.hull(g((16.4 + out, y + 3.6, 0)), slab(.8, 2.4, 5, .2), 'paper', R=T); c.tube([g((16 + out, y - 3, -5)), g((18.4 + out, y - 3, -4)), g((18.4 + out, y - 3, 4)), g((16 + out, y - 3, 5))], [1.1], 'brass')
    if not p['fell']:                                                       # a plant that is the same on every cabinet
        c.hull(g((-2, 82, 2)), drum(4, 4, 12, 5), 'copper', R=T)
        for i in range(6): a = i * 1.05; c.tube([g((-2, 85, 2)), g((-2 + 6 * np.cos(a), 93 + p['sway'], 2 + 6 * np.sin(a))), g((-2 + 11 * np.cos(a), 90 + p['sway'], 2 + 11 * np.sin(a)))], [1.6, 2, .6], 'leaf')
    else:
        r = np.random.default_rng(7)
        for i in range(9): c.hull((r.uniform(-34, 34), 1 + i * .3, r.uniform(8, 26)), slab(6, .4, 4.4, .1), 'paper' if i % 3 else 'old', R=rot('y', r.uniform(0, 90)))
    q = g((18, 38, 0)); return f.finish(MATS, q, q, q)


def frames():
    P = lambda **kw: pose(REST, **kw)
    return {'idle': [P(), P(sway=.8)], 'open': [P(open=.5), P(open=1.)], 'down': [P(fell=.5), P(fell=1.)]}
