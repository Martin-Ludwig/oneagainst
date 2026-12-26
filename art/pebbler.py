"""Pebbler: sorts pebbles by size, and whoever walks across the square mixes them all up."""
import numpy as np
from raster import crag
from tide import BASE, SEA, Figure, eye, frames as moves, rot, sleepy

MATS = SEA
SIZE = W, H, OX, OY = 146, 116, 78, 12
REST = BASE | dict(handN=(16, 16, 16), handF=(18, 24, -15), footN=(4, 0, 8), footF=(2, 0, -8))


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; j = .8 * p['sway']
    for s in (-1, 1): c.hull(np.array(p['footN' if s > 0 else 'footF']) + f.o * (1, 1, 1) + (0, 3.4, 0), crag(3 + s, 6.6, 3.8, 5), 'dark')
    c.hull(at((0, 14, 0)), crag(11, 15.5, 10, 15.5, 22, .1), 'stone', R=f.T)
    c.hull(at((0, 27, 0)), crag(8, 12.4, 8, 13, 22, .1), 'sand', R=f.T @ rot('y', 20 * j))

    def limb(s):
        a = at((0, 27, 13 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + f.o
        for t, r, k in ((.3, 3.6, 5), (.65, 3.2, 9)): c.hull(a + (hand - a) * t + (0, -3 * np.sin(t * 3.1), 0), crag(k, r, r, r), 'dark')
        c.hull(hand, crag(21 + s, 6.6, 6, 6, 16, .12), 'stone'); return hand
    far = limb(-1); up = far + (3, 8, 0)
    c.hull(up, crag(31, 5.4, 4, 5.4, 18, .08), 'coral')       # the one it was just looking at
    _, F, h = f.head((1, 41, 0)); c.hull(h((0, 0, 0)), crag(14, 11, 8.6, 11.4, 22, .1), 'stone', R=F)
    for s in (-1, 1): c.blob(h((8.4, .6, 4.8 * s)), (2.6, 3.6, 3.2), 'cream', R=F); eye(c, h((11, .4, 4.8 * s)), p['eyes'], 3, 4)
    for s in (-1, 1): c.tube([h((9, 5.4 - (2 if p['eyes'] == 'fierce' else 0), 2 * s)), h((7.6, 5.4, 8 * s))], [1.5], 'dark')
    # smaller and smaller ones on its head, in order
    y = 9
    for i, (r, m) in enumerate(((6, 'sand'), (4.4, 'dark'), (3, 'coral'))):
        wob = (p['loose'] * .5 * (i + 1)); c.hull(h((-1 - wob, y + r * .6, 0)), crag(40 + i, r, r * .7, r, 18, .08), m, R=F); y += r * 1.25
    near = limb(1)
    if p['glow'] > 0:
        for i in range(6): a = i * 1.05 + p['glow'] * 2; c.hull(at((20 * np.cos(a), 40 + 6 * np.sin(2 * a), 20 * np.sin(a))), crag(60 + i, 3, 2.4, 3), 'sand')
    if p['sleep'] >= 0: sleepy(c, h((6, 22, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=26, top=44, low=9, step=9, jump=5)
