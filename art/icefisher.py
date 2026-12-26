"""Ice Fisher: has caught one boot since the first frost, and throws it back every time so that it can grow."""
import numpy as np
from tide import BASE, R, SEA, Figure, bezier, drum, eye, frames as moves, ring, rot, sleepy

MATS = SEA | {'coat': (R('4c2c1c', '8c5820', 'd09830', 'f4cc58', 'fff4b0'), .2, .04), 'boot': SEA['wood']}
SIZE = W, H, OX, OY = 196, 142, 112, 12
REST = BASE | dict(handN=(16, 23, 14), handF=(17, 26, -12), footN=(4, 0, 9), footF=(2, 0, -8), aimN=38.)


def draw(p):
    f = Figure(p, SIZE, 1.12); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 13, 7 * s), 7, 7, [6, 5], 'navy', 'boot', (7.4, 4, 4.8))
    far, _, _ = f.arm(-1, (0, 34, -14), 13, 13, [6.4, 5.2], 'coat', cuff='fluff'); c.blob(far, (4.4, 4.2, 4.4), 'sand')
    c.blob(at((0, 25, 0)), (16.4 * f.w, 17 * f.q, 16.6 * f.w), 'coat'); c.blob(at((0, 34, 0)), (13, 9, 15), 'coat', new=False)
    ring(c, at((0, 13, 0)), f.T @ np.array([1., 0, 0]), (0, 0, 1), 14.6, 2.8, 'fluff', 21)
    for y in (20, 27): c.blob(at((16.6 - abs(y - 24) * .1, y, 0)), 1.6, 'gold')
    _, F, h = f.head((3, 48, 0)); c.blob(h((-1, 0, 0)), (12.4, 12, 12.8), 'coat', R=F)                               # a hood with a face in it
    c.blob(h((6, -.6, 0)), (7, 8.6, 8.8), 'skin', R=F)
    n = 18
    for i in range(n): a = i * 2 * np.pi / n; c.blob(h((7, 10.4 * np.cos(a), 10.6 * np.sin(a))), 2.8, 'fluff', new=i == 0)
    for s in (-1, 1): eye(c, h((12.4, 1.6, 4 * s)), p['eyes'], 3, 4)
    c.blob(h((13.4, -1.6, 0)), 2.1, 'coral')
    for s in (-1, 1): c.tube([h((12, -4.4, 0)), h((11, -5.6, 4 * s)), h((9, -4, 7 * s))], [2.4, 2.2, 1], 'fluff')       # moustache with frost in it
    for z in (-3, 0, 3): c.tube([h((11.4, -6, z)), h((11, -9.6 - (z == 0) * 2, z))], [1.4, .4], 'ice')
    hand, _, _ = f.arm(1, (1, 34, 14), 13, 13, [6.4, 5.2], 'coat', cuff='fluff'); c.blob(hand, (4.4, 4.2, 4.4), 'sand')
    D = rot('z', p['aimN']); g = lambda v: hand + D @ np.array(v, float); s = p['sway']
    rod = bezier([g((-10, 0, 0)), g((14, 0, 0)), g((30, 2, 0)), g((44, -5 - 4 * s, 0))], 13); c.tube(rod, [1.9, 1.6, .8], 'wood'); c.hull(g((2, -3, 2)), drum(1.6, 3.2, 10), 'steel')
    t = rod[-1]; low = 13 if p['aimN'] > 0 else 7; b = t + (-3 * s, -low, 0); c.tube([t, b], [.5], 'white')
    c.tube([b, b + (0, -7, 0)], [3, 3.2], 'boot'); c.tube([b + (0, -7, 0), b + (7, -8, 0)], [3.2, 2.6], 'boot', new=False); c.hull(b + (0, .6, 0), drum(1, 3.6, 10), 'gold')
    if p['glow'] > 0: c.blob(b + (2, -5, 0), 5 + 3 * p['glow'], 'frost') if p['glow'] > .9 else c.blob(b + (0, 4, 0), 3 * p['glow'], 'frost')
    if p['sleep'] >= 0: sleepy(c, h((6, 14, 8)), p['sleep'])
    return f.finish(MATS, hand, b + (2, -5, 0), far)


def frames(): return moves(REST, reach=24, top=50, low=14, step=8, jump=2, heavy=.8, down=dict(aimN=-8.))
