"""Dumpling: a small bag of dough, twisted shut, and it wants to know at any price what it is filled with. It has a fork, but not the courage.

empty, 0 to 1: the unfilled one, who has looked and found nothing. Its bag hangs open.
old: the one from yesterday. It is dry and has a crack, and a price tag that has been written on twice."""
from oven import MATS as BAKERY
from snow import *

MATS = BAKERY | {'dough': (R('8c6450', 'c89c74', 'f0d0a0', 'fff0cc', 'fffcf0'), .15, .08), 'fold': (R('6c4838', 'a87c5c', 'd8b080', 'f4dcac'), .1, .05), 'fork': (R('60708c', 'a4b4c8', 'e0ecf4', 'ffffff'), .8, .2), 'flour': (R('dcd0cc', 'fcf4ec', 'ffffff'), 0, .3), 'rosy': (R('b86048', 'e8947c', 'fcbca4'), .1, .1)}
OLD = {'dough': (R('54504c', '8c8470', 'bcb494', 'dcd4b4', 'f0ecd4'), .05, .05), 'fold': (R('443c38', '6c6454', '9c9478', 'c4bc9c'), .05, .04), 'teal': MATS['fold'], 'tag': (R('9c8c6c', 'e4d8b0', 'fcf4dc', 'ffffff'), .1, .1)}
SIZE = W, H, OX, OY = 150, 124, 80, 12
REST = BASE | dict(handN=(3, 13, 21), handF=(17, 23, -14), aimN=82., lean=2, empty=0., old=0.)


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at; e = p['empty']; j = p['sway'] + .4 * np.sin(p['phase'] * 6.283)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    for s in (-1, 1): f.leg(s, (0, 9, 7 * s), 4.5, 4.5, [3, 2.6], 'fold', 'dough', (5, 2.6, 3.6))
    far, _, _ = f.arm(-1, (4, 22, -14), 9, 9, [3, 2.6], 'dough'); c.blob(far, 3.8, 'dough')
    fat = 1 - .22 * e; c.blob(at((0, 18 - 3 * e, 0)), (17 * (1 + .08 * e), 13.4 * fat, 17.6 * (1 + .08 * e)), 'dough', R=f.T); c.blob(at((-.4, 24 - 5 * e, 0)), (13.4, 12 * fat, 14), 'dough', R=f.T, new=False)
    n = 13                                                                                          # pleats that run together under the twist
    for i in range(n):
        a = i * 6.283 / n + .2; w = 1.6 * j; ca, sa = np.cos(a), np.sin(a); tw = lambda b: np.array([np.cos(a + b), 0, np.sin(a + b)])
        pts = [at(tw(0) * 16.4 + (0, 20 - 4 * e, 0)), at(tw(.15) * 14.2 + (0, 27 - 5 * e, 0)), at(tw(.4) * 9 + (w * .3, 33.6 - 6 * e, 0)), at(tw(.8) * (3.6 + 3 * e) + (w * .6, 37.6 - 6 * e, 0))]; c.tube(pts, [1, 2.6, 2.8, 2], 'dough', new=True)
    if e < .5:
        for i in range(9): a = i * .698; c.tube([at((3 * np.cos(a) + .6 * j, 37, 3 * np.sin(a))), at((2.6 * np.cos(a + .8) + j, 40, 2.6 * np.sin(a + .8))), at((5 * np.cos(a + 1.5) + 1.8 * j, 45.4 + .8 * (i % 2), 5 * np.sin(a + 1.5)))], [1.8, 1.5, 2], 'dough', new=True)
        c.tube([at((3.7 * np.cos(a) + .8 * j, 39.4, 3.7 * np.sin(a))) for a in np.linspace(0, 6.283, 17)], [1.1], 'teal'); [c.tube([at((3.6, 39.4, 1.6)), at((6 + j, 36.6, 3 + 2.6 * s)), at((7 + 2 * j, 32.4, 3 + 3.4 * s))], [.8], 'teal') for s in (-1, 1)]          # kitchen string
    else:
        for i in range(10): a = i * .628; c.tube([at((6.4 * np.cos(a), 31, 6.4 * np.sin(a))), at((9 * np.cos(a), 37, 9 * np.sin(a))), at((13 * np.cos(a), 38.4 - 2 * (i % 2), 13 * np.sin(a)))], [2, 2, 1.7], 'dough', new=i % 2 == 0)
        c.hull(at((0, 34.4, 0)), drum(.6, 7, 14), 'maw' if 'maw' in MATS else 'void', R=f.T)
    F = f.T @ rot('y', -30 + p['turn']); h = lambda v: at((0, 19 - 3.4 * e, 0)) + F @ np.array(v, float)
    for s in (-1, 1): eye(c, h((17.4, 3, 5.6 * s)), p['eyes'], 3, 5); c.blob(h((16.4, -1.8, 9.4 * s)), (1.4, 1.8, 2.6), 'rosy', R=F); c.tube([h((16.6, 8.6, 3.4 * s)), h((15, 7.4 + 2.4 * (p['eyes'] == 'fierce'), 8.4 * s))], [.8], 'fold')
    c.dot(h((18, -2.4, 0)), 3, 2 + int(3 * p['mouth']), (92, 44, 44))
    for i, (a, b) in enumerate(((2.2, 12), (.9, 9), (1.6, 26), (-.2, 28), (2.9, 20))): c.blob(at((15.6 * np.cos(a), b - 3 * e, 16.4 * np.sin(a))), (2.2, 1.6, 2.2), 'flour')
    near, _, _ = f.arm(1, (-1, 22, 15), 9, 9, [3, 2.6], 'dough'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float)
    c.tube([g(-5, 0, 0), g(14, 0, 0)], [1.4, 1.1], 'fork'); c.hull(g(16, 0, 0), slab(2.4, 1, 3.6, .8), 'fork', R=D); [c.tube([g(17, 0, z), g(25, .6, z)], [.9, .6], 'fork') for z in (-3, 0, 3)]; c.blob(near, 3.9, 'dough')
    if p['old']:                                                                                    # the crack goes from the twist down to the eye, and the tag hangs on the string
        crack = ((14.4, 13, -8), (16, 9, -9.4), (15.6, 6.4, -7.4), (17, 2.4, -9.6), (16.4, -1, -8.4)); c.tube([h(v) for v in crack], [1.1, .9], 'fold')
        c.tube([at((2, 40, 2)), at((4, 43, 14)), at((4, 40, 23))], [.7], 'fold'); c.hull(at((5, 33, 24)), slab(1, 7, 5, .8), 'tag', R=f.T @ rot('y', -30)); [c.hull(at((6, 35 - 5 * i, 24.4)), slab(.8, .8, 3.2, .3), 'fold', R=f.T @ rot('y', -30)) for i in (0, 1)]
    if p['glow'] > 0: [c.blob(at((22 * np.cos(i * 1.05 + 2 * p['glow']), 26 + 8 * np.sin(i * 2.1), 20 * np.sin(i * 1.05 + 2 * p['glow']))), 1 + .8 * p['glow'], 'flour') for i in range(8)]
    if p['sleep'] >= 0: sleepy(c, h((8, 22, 8)), p['sleep'])
    return f.finish(MATS | OLD if p['old'] else MATS, near, g(25, 0, 0), far, ember=hexc('ffc890'))


def frames(): return moves(REST, reach=24, top=44, low=12, step=11, jump=14, heavy=1.1)
