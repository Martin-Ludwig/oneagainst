"""Frozen Sailor: nobody ever relieved him. He stands in his block of ice and waits for land."""
import numpy as np
from raster import hexc, slab
from tide import BASE, SEA, Figure, disc, drum, eye, frames as moves, rot, sleepy

MATS = SEA | {'block': ([hexc(c) for c in ('38649c', '5c90c4', '88b8e0', 'acd8f0', 'd8f4ff')], .1)}
SIZE = W, H, OX, OY = 160, 136, 84, 12
REST = BASE | dict(handN=(21, 24, 18), handF=(22, 28, -17), aimN=70., lean=1, footN=(4, 0, 7), footF=(2, 0, -7))


def draw(p):
    f = Figure(p, SIZE, 1.1); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 9, 7 * s), 5, 5, [4.4, 4], 'navy', 'black', (6.4, 2.8, 3.8))
    far, _, _ = f.arm(-1, (4, 32, -15), 11, 11, [4.4, 3.8], 'navy', cuff='white'); c.blob(far, 3.8, 'skin')
    c.hull(at((-4, 25, 0)), slab(18, 17.4 * f.q, 17.4, 1.6), 'block', R=f.T); c.hull(at((-13, 45, -3)), slab(8, 4.4, 11, 1), 'block', R=f.T @ rot('x', 6), new=False)     # a block with corners, higher behind him
    side = lambda x, y: at((x, y, 17.9)); c.poly([side(-20, 40), side(-11, 40), side(-20, 28)], 'snow', normal=(0, .2, 1)); c.blob(side(-10, 22), (5.6, 3.6, .8), 'coral', R=f.T); c.poly([side(-15, 22), side(-20, 26), side(-20, 18)], 'coral', normal=(0, .2, 1), new=False); c.dot(side(-6.6, 23), 1, 1, (28, 18, 48))   # and somebody keeps him company
    x = 14.6                                                # what one sees of him through the ice
    for z in (-7, 7): c.hull(at((x, 23, z)), slab(.6, 11, 3, .4), 'deep', R=f.T)
    c.hull(at((x, 27, 0)), slab(.7, 8, 8.4, .4), 'deep', R=f.T)
    for y in (22, 27, 32): c.hull(at((x + .6, y, 0)), slab(.6, 1, 7.6, .2), 'snow', R=f.T)
    c.tube([at((x + .6, 36, -6)), at((x + .8, 31, 0)), at((x + .6, 36, 6))], [1.1], 'red')
    for z, y in ((-11, 9), (-5, 8), (3, 8), (10, 9)): c.tube([at((9, y + 2, z)), at((9.6, y - 4 - (z == 3) * 2, z))], [2, .4], 'ice')
    _, F, h = f.head((1, 51, 0)); c.blob(h((0, 0, 0)), (10, 9.6, 10), 'skin', R=F)
    for s in (-1, 1): eye(c, h((9, .8, 4 * s)), p['eyes'], 3, 5); c.blob(h((8, -3, 6 * s)), (1.4, 1.4, 1.8), 'coral', R=F)
    c.blob(h((10, -1.6, 0)), 1.9, 'coral'); c.dot(h((9.6, -5.4, 0)), 3 if p['mouth'] < .3 else 5, 1 + int(3 * p['mouth']), (28, 18, 48))
    k = lambda v: h((-1, 7.6 + 2 * max(p['loose'], 0) * (p['eyes'] != 'open'), 0)) + F @ rot('z', 9) @ np.array(v, float); K = F @ rot('z', 9)
    c.hull(k((0, 0, 0)), drum(1.6, 10, 16), 'navy', R=K); c.hull(k((0, 4.4, 0)), drum(2.6, 12, 16), 'white', R=K); c.blob(k((0, 7.6, 0)), 2.6, 'red'); c.tube([k((-9, 0, 4)), k((-15 - 3 * p['sway'], -4, 5))], [1.4, .8], 'navy')
    for s in (-1, 0, 1): c.tube([k((-8, -2, 5 * s)), k((-9, -7, 5 * s))], [1.4, .3], 'ice')
    hand, _, _ = f.arm(1, (4, 32, 15), 11, 11, [4.4, 3.8], 'navy', cuff='white'); c.blob(hand, 3.8, 'skin'); D = rot('z', p['aimN']); g = lambda v: hand + D @ np.array(v, float)
    c.tube([g((-9, 0, 0)), g((20, 0, 0))], [1.7], 'wood'); c.hull(g((22, 0, 0)), slab(1.4, 7, 5, .6), 'ice', R=D); tip = g((23, 0, 0))   # an oar with an icy blade
    if p['glow'] > 0: c.blob(tip, 3 + 3.4 * p['glow'], 'frost')
    if p['sleep'] >= 0: sleepy(c, h((6, 18, 8)), p['sleep'])
    return f.finish(MATS, hand, tip, far)


def frames(): return moves(REST, reach=26, top=48, low=12, step=9, jump=7, heavy=.9)
