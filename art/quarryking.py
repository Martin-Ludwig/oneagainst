"""Quarry King: a giant of blocks who digs harbours. Everybody went home one evening and forgot to tell him to stop."""
import numpy as np
from raster import slab
from tide import BASE, SEA, Figure, drum, eye, frames as moves, ik, lerp, ring, rot, sleepy

MATS = SEA | {'keel': SEA['steel'], 'crown': SEA['gold']}
SIZE = W, H, OX, OY = 250, 168, 128, 14
REST = BASE | dict(handN=(26, 22, 30), handF=(38, 46, -26), footN=(6, 0, 14), footF=(2, 0, -14), aimF=0., lean=3)


def draw(p):
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at; o = f.o; loose = p['loose']

    def block(v, x, y, z, mat='stone', turn=0., R=None): c.hull(at(v) if R is None else v, slab(x, y, z, 2), mat, R=f.T @ rot('y', turn) if R is None else R)
    for s in (-1, 1):
        ft = np.array(p['footN' if s > 0 else 'footF'], float) + o * (1, 0, 1); c.hull(ft + (2, 5, 0), slab(11, 5, 8, 2), 'dark'); c.hull((ft + at((0, 24, 11 * s))) / 2 + (0, 5, 0), slab(7.4, 6.6, 7, 2), 'stone')
    block((0, 29, 0), 14, 7, 17, 'dark', 3); block((0, 43, 0), 17, 8, 21, 'stone', -3 + loose)
    block((-1, 58, 11), 15, 7.6, 12, 'sand', 2 - loose); block((-1, 58, -12), 15, 7.6, 11, 'stone', -2)
    for y, z in ((43, 9), (43, -10), (58, 20)): c.hull(at((14 if y == 43 else 11, y - 6, z)), slab(4, .8, 5, .3), 'leaf', R=f.T)   # moss in the joints
    # the far arm is the keel of the ship, and it is a crane now
    a = at((0, 62, -24)); hand = np.array(p['handF'], float) + o; el = lerp(a, hand, .42) + (0, 17, -3)
    block(a, 9, 8, 7, 'dark', R=f.T); c.tube([a, el], [6, 5], 'keel'); c.tube([el, hand + (0, 6, 0)], [5.4, 3.6], 'keel'); c.tube([lerp(a, el, .4), lerp(el, hand, .45)], [1.6], 'copper')
    c.blob(el, 6.4, 'copper'); c.blob(hand + (0, 6, 0), 4, 'copper'); hk = [hand + (0, 6, 0), hand + (0, -2, 0), hand + (5, -8, 0), hand + (1, -13, 0), hand + (-5, -10, 0)]; c.tube(hk, [2, 2.6, 2.6, 1], 'crown'); far = hand + (0, -8, 0)
    # head: one block with a jaw, and a crown of battlements
    _, F, h = f.head((4, 74, 0), -18); c.hull(h((0, 2, 0)), slab(11.5, 8.6, 12, 2), 'stone', R=F); c.hull(h((3, -8 - 3 * p['mouth'], 0)), slab(10, 3.4, 9.6, 1.4), 'dark', R=F)
    for s in (-1, 1):
        c.hull(h((11.4, 2.4, 5.4 * s)), slab(1, 3.4, 3.6, .8), 'cream', R=F); eye(c, h((12.8, 2.2, 5.4 * s)), p['eyes'], 3, 4)
        c.hull(h((12, 7.6 if p['eyes'] != 'fierce' else 6, 5.4 * s)), slab(2.4, 1.5, 5, .5), 'dark', R=F @ rot('x', (8 if p['eyes'] != 'fierce' else -12) * s))
    c.hull(h((-.5, 12.4, 0)), slab(10.4, 2, 11, .6), 'crown', R=F)
    for x, z in ((8, 8), (8, -8), (8, 0), (-8, 8), (-8, -8), (0, 9), (0, -9)): c.hull(h((x, 17 + .6 * abs(loose), z)), slab(2.4, 3.4, 2.4, .5), 'crown', R=F)
    # a lifebuoy, in case the sea comes back
    b = at((15, 49, 8)); u, v = f.T @ np.array([-.35, .94, 0]), f.T @ np.array([.05, 0, 1.]); n = 24
    for i in range(n): t = i * 2 * np.pi / n; c.blob(b + (u * np.cos(t) + v * np.sin(t)) * 9.4, 3.5, 'red' if (i // 3) % 2 else 'white', new=i == 0)
    a = at((0, 60, 25)); near = np.array(p['handN'], float) + o; el, near = ik(a, near, 25, 25, (-.6, -.7, .7))
    block(a, 9.6, 8.6, 7, 'stone', R=f.T); c.hull(lerp(a, el, .65), slab(6.6, 7, 6.4, 1.6), 'dark', R=f.T); c.hull(lerp(el, near, .45), slab(7, 7.6, 7, 1.6), 'sand', R=f.T); c.hull(near, slab(9.4, 9, 9, 2.4), 'stone', R=rot('z', p['aimN'] * .4))
    if p['glow'] > 0:
        for i in range(5): t = i * 1.257 + p['glow'] * 2; c.hull(at((34 * np.cos(t), 74 + 10 * np.sin(2 * t), 34 * np.sin(t))), slab(3, 3, 3, .8), 'sand', R=rot('y', 40 * t))
    if p['sleep'] >= 0: sleepy(c, h((10, 26, 14)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=44, top=78, low=12, step=11, jump=3, heavy=.7, sink=3, slam=dict(handN=(40, 9, 20), handF=(48, 18, -14)))
