"""Sprig: three weeks old, and it takes every visitor for a gardener."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, leaf, rot, sleepy

MATS = SEA
SIZE = W, H, OX, OY = 128, 106, 68, 12
REST = BASE | dict(handN=(13, 16, 11), handF=(13, 18, -11), aimN=66.)


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 9, 5 * s), 5.5, 5.5, [2.2, 1.6], 'bark', 'bark', (4, 1.6, 2.4))
    f.arm(-1, (0, 18, -8), 9, 9, [2, 1.5], 'fresh'); far = np.array(p['handF']) + f.o; leaf(c, far, far + (5, 5, 0), 3, 'fresh')
    c.blob(at((0, 17, 0)), (10.5, 11 * f.q, 10.5), 'wood'); c.blob(at((0, 12, 0)), (9.4, 8 * f.q, 9.4), 'sand')   # still half a seed
    _, F, h = f.head((1, 29, 0)); c.blob(h((0, 0, 0)), (10.6, 9.6, 11), 'fresh', R=F)
    for s in (-1, 1): eye(c, h((10, .4, 4.6 * s)), p['eyes'], 3, 5); c.blob(h((8.6, -3.4, 7.4 * s)), (1.4, 1.4, 1.8), 'coral', R=F)
    c.dot(h((11, -4.4, 0)), 3, 1 + int(2 * p['mouth']), (28, 18, 48))
    c.tube([h((0, 8, 0)), h((-1, 14, 0))], [2, 1.5], 'fresh')
    for s in (-1, 1):                                        # its first two leaves are its pride
        d = 4 * p['sway']; a, m, b = h((-1, 13, 0)), h((-1 - d * .5, 21, 9 * s)), h((-3 - d, 17 - 3 * abs(p['sway']), 19 * s)); c.tube(bezier([a, m, b], 9), [1.4, 5, 5.4, .8], 'leaf', step=.8)
    hand, _, _ = f.arm(1, (1, 18, 8), 9, 9, [2, 1.5], 'fresh'); D = rot('x', 24) @ rot('z', p['aimN']); g = lambda v: hand + D @ np.array(v, float)
    whip = bezier([g((0, 0, 0)), g((12, 1, 0)), g((18, 10 + 6 * p['sway'], 2)), g((28, 4 - 8 * p['sway'], 4))], 11); c.tube(whip, [1.8, 1.4, .8], 'leaf')
    for i in (4, 7): leaf(c, whip[i], whip[i] + (1, 5, 1), 2.2, 'fresh')
    if p['glow'] > 0: c.blob(h((-1, 22, 0)), 3.4 * p['glow'], 'spark')
    if p['sleep'] >= 0: sleepy(c, h((6, 12, 8)), p['sleep'])
    return f.finish(MATS, hand, whip[-1], far)


def frames(): return moves(REST, reach=17, top=32, low=9, step=10, jump=9)
