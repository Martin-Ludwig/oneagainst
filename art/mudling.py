"""Mudling: the last wet mud of the quarry. It hides from the Admiral and breathes through a reed."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, disc, drum, eye, frames as moves, rot, sleepy

MATS = SEA
SIZE = W, H, OX, OY = 152, 112, 80, 12
REST = BASE | dict(handN=(16, 15, 18), handF=(20, 22, -17), lean=2)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; t = p['phase'] * 6.283
    for i in range(8):                                       # a puddle that stands up
        a = i * .785; r = 19 + 2.6 * np.sin(i * 2.3 + t); v = np.array([np.cos(a), 0, np.sin(a)]); c.blob(f.o * (.8, 0, 1) + v * r * .8 + (0, 1.6, 0), (7.4, 2.8, 7), 'mud', new=i == 0)
    c.tube([at((-1, 3, 0)), at((0, 14, 0)), at((2, 27, 0))], [18, 15.5, 12.5], 'mud', new=False)

    def limb(s):
        a = at((1, 24, 11 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; m = (a + hand) / 2 + (0, -3, 3 * s)
        c.tube(bezier([a, m, hand], 7), [5.4, 4, 5.6], 'mud'); c.blob(hand, (6.4, 5.8, 6), 'mud', new=False)
        for i in (0, 1): d = 3 + 2.4 * ((p['phase'] + i * .5) % 1); c.tube([hand + (3 * i - 2, -4, 1), hand + (3 * i - 2, -5 - d, 1)], [1.7, 1.1], 'mud', new=False)
        return hand
    far = limb(-1); _, F, h = f.head((3, 34, 0)); c.blob(h((0, 0, 0)), (13, 10.4, 13), 'mud', R=F)
    for s in (-1, 1):
        c.blob(h((8.6, 4.4, 5.8 * s)), (4.4, 5, 4.8), 'cream', R=F); eye(c, h((13, 4.2, 5.8 * s)), p['eyes'], 3, 5)
    m = p['mouth']; c.dot(h((13, -4, 0)), 7, 2 + int(3 * m), (28, 18, 48))
    c.tube([h((-2, 8, 0)), h((-3 - 2 * p['sway'], 20, 0)), h((-1 - 3 * p['sway'], 23, 0))], [1.6], 'fresh')        # the reed
    k = h((-2, 10, 5)); c.hull(k, drum(.9, 5, 12), 'leaf', R=F @ rot('z', 8))                                    # and a leaf, to hide under
    near = limb(1)
    if p['glow'] > 0:
        for i in range(5): a = i * 1.257 + 2 * p['glow']; c.blob(at((22 * np.cos(a), 22 + 10 * i * p['glow'] * .5, 22 * np.sin(a))), 2 + 1.8 * p['glow'], 'mud')
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=26, top=42, low=9, step=11, jump=4, sink=6)
