"""Deckhand: keeps the sails set in case the sea comes back, and hands a bucket to everyone who climbs up."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, drum, eye, frames as moves, ring, rot, sleepy

MATS = SEA | {'shirt': SEA['white'], 'stripe': SEA['red'], 'pants': SEA['navy']}
SIZE = W, H, OX, OY = 176, 142, 98, 12
REST = BASE | dict(handN=(16, 21, 15), handF=(17, 30, -12), footN=(6, 0, 9), footF=(-3, 0, -8), aimN=62., lean=5)


def draw(p):
    f = Figure(p, SIZE, 1.12); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 17, 5.6 * s), 9, 9, [5, 4.4], 'pants', 'skin', (6.4, 2.2, 3.4))
    far, _, _ = f.arm(-1, (1, 38, -11), 12, 12, [4.6, 3.6, 3.2], 'shirt'); c.blob(far, 3.4, 'skin')
    b = far + (2, -8, 0)                                     # the bucket for whoever comes
    c.tube([b + (0, 3, -5), far, b + (0, 3, 5)], [.8], 'steel'); c.hull(b + (0, -2, 0), drum(5, 4.4, 14, 6.4), 'wood'); c.hull(b + (0, 0, 0), drum(.8, 6.2, 14), 'steel'); c.hull(b + (0, 3.2, 0), drum(.5, 5.4, 14), 'deep')
    c.tube([at((0, 18, 0)), at((0, 28, 0)), at((1, 38, 0))], [8.6, 9.4, 9], 'shirt')
    for y in (22, 27, 32, 37): ring(c, at((.4, y, 0)), f.T @ np.array([1., 0, 0]), (0, 0, 1), 9 + .3 * (y > 24), 1.25, 'stripe', 19)
    c.hull(at((0, 18, 0)), drum(1.6, 9.4, 16), 'wood', R=f.T); c.blob(at((9.4, 18, 0)), 1.8, 'gold')
    c.tube([at((0, 43, -7)), at((8, 41, 0)), at((0, 43, 7))], [2.2], 'navy')
    _, F, h = f.head((3, 53, 0)); c.blob(h((0, 0, 0)), (9.4, 9.6, 9.6), 'skin', R=F)
    for s in (-1, 1): eye(c, h((8.4, .8, 4 * s)), p['eyes'], 3, 5); c.blob(h((0, -1, 9.4 * s)), (2, 2.6, 1.6), 'skin', R=F)
    c.blob(h((9.8, -1.6, 0)), 1.9, 'skin'); c.tube([h((8, -7, -5)), h((9, -9, 0)), h((8, -7, 5))], [2.4], 'bark'); c.dot(h((9.6, -5, 0)), 4, 1 + int(2 * p['mouth']), (28, 18, 48))
    c.blob(h((-1.6, 5, 0)), (9.8, 6.6, 10.2), 'stripe', R=F); k = h((-10, 3, 0))                    # a cloth on the head, knotted at the back
    for z in (-2, 2): c.tube([k, k + (-6 - 4 * p['sway'], 1 - 3 * abs(p['sway']), z), k + (-11 - 7 * p['sway'], -3 + 4 * p['sway'], 2 * z)], [2.2, 2.6, .8], 'stripe')
    for a, u in ((.3, 8), (-.5, 9), (.9, 6)): c.blob(h((9 * np.cos(a) - 1.4, u, 9 * np.sin(a))), 1.2, 'white')
    hand, _, _ = f.arm(1, (1, 38, 11), 12, 12, [4.6, 3.6, 3.2], 'shirt'); c.blob(hand, 3.4, 'skin'); D = rot('z', p['aimN'] - 34 * max(np.sin(np.radians(p['aimN'])), 0) ** 2); g = lambda v: hand + D @ np.array(v, float)
    c.tube([g((-16, 0, 0)), g((24, 0, 0))], [1.6], 'wood')       # a mop
    for i in range(7): a = i * .9; v = g((24, 0, 0)); c.tube([v, g((29, 4 * np.cos(a), 4 * np.sin(a))), g((35 - 1.5 * (i % 2), 7 * np.cos(a) - 3 * p['sway'], 6 * np.sin(a)))], [2.4, 2.2, 1], 'cream', new=i % 2 == 0)
    tip = g((34, 0, 0))
    if p['glow'] > 0: c.blob(tip, 3.4 * p['glow'], 'spark')
    if p['sleep'] >= 0: sleepy(c, h((4, 14, 8)), p['sleep'])
    return f.finish(MATS, hand, tip, far)


def frames(): return moves(REST, reach=24, top=52, low=12, step=12, jump=9)
