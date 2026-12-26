"""Water Cooler: knows everything about everybody. When it laughs, its bottle bubbles, and it always offers a cup."""
import numpy as np
from paper import *

MATS = DESK | {'water': (R('1c4c9c', '3484d0', '68b8f0', 'a8e0fc', 'f0fcff'), .8, .06), 'bottle': (R('3c74b0', '6cacdc', 'a8dcf4', 'dcf6ff', 'ffffff'), .9, .04)}
SIZE = W, H, OX, OY = 146, 138, 76, 12
REST = BASE | dict(handN=(21, 19, 21), handF=(17, 20, -18), lean=0)


def cup(c, o, F, s=1.):
    """A paper cup that stands on the point o."""
    g = lambda v: o + F @ (np.array(v, float) * s)
    c.tube([g((0, -3.4, 0)), g((0, 4.4, 0))], [2.8 * s, 4 * s], 'paper'); c.tube([g((0, .4, 0)), g((0, 1.4, 0))], [3.7 * s, 3.8 * s], 'stamp', new=False)


def draw(p):
    f = Figure(p, SIZE, 1.12, yaw=58); c, at, T = f.c, f.at, f.T
    for s in (-1, 1): f.leg(s, (0, 8, 7 * s), 4.6, 4.6, [3, 2.6], 'gray', 'black', (6, 2.6, 3.8))
    far, _, _ = f.arm(-1, (0, 27, -13), 10, 11, [2.3, 2.1], 'gray'); c.blob(far, 4, 'white')
    X, Y, Z, y0 = 11.5, 15, 12.5, 7; q = lambda x, y, z: at((x, y0 + y, z))
    c.hull(q(0, Y, 0), slab(X, Y, Z, 2.4), 'white', R=T); c.hull(q(0, 2 * Y, 0), slab(X + 1, 1.8, Z + 1, .8), 'gray', R=T); c.hull(q(0, 2.6, 0), slab(X + .5, 2.8, Z + .5, .6), 'green', R=T)
    k = p['sway'] * 2.4 + .7 * p['loose']; b = lambda x, y, z: at((x - k * (y / 30) ** 2, y0 + 2 * Y + 1 + y, z))                     # the bottle sways, and the water in it even more
    c.tube([b(0, 0, 0), b(0, 4, 0)], [5.4, 6.4], 'bottle'); c.blob(b(0, 8, 0), (11, 5, 11), 'water', R=T); L = T @ rot('z', 4 * p['sway'])
    c.hull(b(0, 14.5, 0), drum(7, 11.4), 'water', R=L); c.hull(b(0, 26, 0), drum(5, 11.2), 'bottle', R=L); c.hull(b(0, 31.6, 0), drum(1, 9.4), 'bottle', R=L)
    for y in (14, 21.4): c.tube([b(11.8 * np.cos(a), y, 11.8 * np.sin(a)) for a in np.linspace(-1.2, 2.4, 12)], [.9], 'bottle')
    r = np.random.default_rng(3)
    for i in range(8):                                                                                                              # what it knows wants out
        t = (p['phase'] + i / 8) % 1; a = r.uniform(-.7, 2.1); c.blob(b(11.6 * np.cos(a), 4 + 18 * t, 11.6 * np.sin(a)), 1. + 1.5 * t, 'white')
    ey, low = 21.5, p['eyes'] == 'fierce'
    for s in (-1, 1):
        e = q(X + .4, ey, 5.2 * s); c.blob(e, (2, 5, 4.2), 'white', R=T); eye(c, e + T @ np.array([2.2, -.2, 0]), p['eyes'], 3, 5)
        c.tube([q(X + 1.6, ey + (4.4 if low else 8), 5.2 * s - 3.6 * s), q(X + 1.6, ey + (8 if low else 6.6), 5.2 * s + 3.4 * s)], [1.3], 'ink')
    for z, m in ((-4.4, 'stamp'), (4.4, 'water')):                                                                                   # warm gossip and cold gossip
        c.tube([q(X, 13.4, z), q(X + 4.4, 13.4, z), q(X + 4.8, 10.4, z)], [1.5, 1.6, 1.3], 'gray'); c.blob(q(X + 3.6, 15.6, z), (2, 1.5, 2), m, R=T)
    c.blob(q(X + .4, 6.4 - .6 * p['mouth'], 0), (1.4, 1 + 2.8 * p['mouth'], 4.6), 'black', R=T); c.hull(q(X + 1.8, 2.8, 0), slab(3, .7, 7, .3), 'gray', R=T)
    near, _, _ = f.arm(1, (1, 27, 14), 10, 11, [2.3, 2.1], 'gray'); cup(c, near + np.array([1.6, 3, 0]), rot('z', -.25 * (p['aimN'] - 40)), 1.15); c.blob(near, 4, 'white')
    if p['glow'] > 0:
        for i in range(9): a = i * .7 + p['glow']; c.blob(b(24 * np.cos(a), 4 + 22 * np.sin(a), 12 * np.sin(2 * a)), (1.6, 2.6, 1.6), 'water')
    if p['sleep'] >= 0: sleepy(c, b(6, 38, 8), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=25, top=44, low=12, step=9, jump=6, heavy=.7)
