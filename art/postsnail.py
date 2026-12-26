"""Postmaster Snail: a house with a postman's cap on. One hardly sees who carries it. lick wets a stamp, 0 to 1."""
from snow import *

MATS = WINTER | {'slime': (R('4c4468', '74688c', 'a094b4', 'd0c4d8', 'fcf4ff'), .7, .02), 'tile': (R('2c3464', '445490', '6c80b8', 'a0b4dc', 'dce8f8'), .3, .05), 'plaster': (R('7c6064', 'b89c8c', 'e8d4b0', 'fff4d4'), .1, .08)}
SIZE = W, H, OX, OY = 216, 176, 124, 14


def draw(p):
    f = Figure(BASE | dict(lean=0) | p, SIZE, 1., yaw=30, pitch=9); c, T = f.c, f.T; t = f.p['phase'] * 6.283; at = lambda *v: T @ np.array(v, float); creep = .8 * np.sin(t)
    c.hull(at(-6, .6, 0), slab(66, .5, 13, 4), 'ice', R=T)                                                                # the silver trail
    c.tube([at(-50, 3, 0), at(-28, 5, 0), at(4, 6, 0), at(34 + creep, 6, 0)], [3, 9, 11, 9], 'slime'); c.tube([at(28, 6, 0), at(41 + creep, 13, 0), at(43 + creep, 24, 0)], [9, 8, 7.4], 'slime', new=False); [line(c, at(x, 1.4, 11), at(x + 3, 6, 11.4), -1) for x in range(-36, 34, 9)]
    hd = at(44 + creep, 28, 0); c.blob(hd, (9.4, 8.6, 9), 'slime')
    for s in (-1, 1): e = hd + at(5, 8.4, 6 * s); c.tube([hd + at(2, 5, 4 * s), e], [2, 1.6], 'slime'); c.blob(e, (2.6, 3.4, 3), 'white', R=T); eye(c, e + at(2.8, 0, 0), 'tired', 3, 4)
    for s in (-1, 1): c.tube([hd + at(8, -3, 1.4 * s), hd + at(11, -4.6, 5 * s)], [1.8, .8], 'snow')                                    # a moustache, combed
    # the house: a shell that somebody has lived in for a very long time
    q = lambda x, y, z=0: at(-10 + x, 14 + y, z); c.hull(q(0, 14), slab(24, 14, 17, 2), 'plaster', R=T); c.hull(q(0, 1.6), slab(26, 2, 19, .8), 'edge', R=T)
    for k in range(9):
        a = k / 8; c.hull(q(-2 - 2 * a, 29 + 25 * a), slab(27 * (1 - a) ** .8 + 3, 2.4, 20 * (1 - a) ** .8 + 3, .9), 'tile', R=T @ rot('z', 5 * np.sin(k)))         # the roof winds up like a shell
    for x, y in ((-12, 15), (9, 15)): c.hull(q(x, y, 17.4), slab(5.4, 6, .8, .4), 'edge', R=T); c.hull(q(x, y, 18.2), slab(4.2, 4.8, .6, .2), 'air', R=T); c.tube([q(x, y - 5, 19), q(x, y + 5, 19)], [.5], 'edge'); c.tube([q(x - 4, y, 19), q(x + 4, y, 19)], [.5], 'edge'); c.hull(q(x, y - 7.4, 19.4), slab(6, 1.2, 1.6, .3), 'cream', R=T)
    c.hull(q(24.6, 11), slab(.8, 10, 6, .8), 'post', R=T); c.hull(q(25.4, 13), slab(.5, 1, 3.4, .2), 'brass', R=T); c.blob(q(25.6, 8, 4), 1, 'brass'); c.hull(q(26, 24), slab(2, 4, 5, .6), 'post', R=T); c.hull(q(28, 25), slab(.4, .8, 3.4, .1), 'void', R=T)
    c.tube([q(-18, 38), q(-19, 56)], [3.4, 3], 'plaster'); c.hull(q(-19, 57), slab(4.4, 1.2, 4.4, .4), 'edge', R=T); [c.blob(q(-21 - 4 * i, 62 + 6 * i, 2 * i), 2.4 + i, 'snow') for i in range(3)]
    k = q(-4, 57); K = T @ rot('z', -7); g = lambda *v: k + K @ np.array(v, float); c.hull(g(0, 2, 0), drum(3, 13, 20, 14), 'navy', R=K); c.hull(g(0, 8, 0), drum(3.4, 14, 20, 18), 'navy', R=K); c.hull(g(0, 11.6, 0), drum(.8, 17.6, 20), 'post', R=K); c.hull(g(13, .4, 0), slab(7, 1, 10, .8), 'soot', R=K); c.blob(g(13.8, 6, 0), (1.4, 3.6, 3.6), 'brass', R=K); c.hull(g(15.2, 6, 0), slab(.4, 1.6, 2.4, .1), 'white', R=K)      # the cap sits on the ridge
    c.hull(g(-1, 13.6, 0), crag(4, 12, 3, 12, 20, .08), 'snow', R=K); c.tube([hd + at(-4, -8, 7), hd + at(-2, -12, 9)], [.8], 'aqua'); c.blob(hd + at(-2, -15, 9), (3, 3.4, 3), 'brass'); c.blob(hd + at(-2, -18, 9), 1.1, 'soot')     # a bell, for he is always announced
    if f.p.get('lick', 0): c.hull(hd + at(17, 0, 3), slab(1, 6, 5, .1), 'red', R=T @ rot('y', 40)); c.tube([hd + at(8, -5, 1), hd + at(15, -3, 2)], [1.8, 1.4], 'candy')
    return f.finish(MATS, hd, hd, hd, ember=GLOW)


def frames(): return dict(idle=[BASE | dict(phase=i / 6) for i in range(6)], lick=[BASE | dict(lick=1., phase=.2)])
