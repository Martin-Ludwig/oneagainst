"""Offcut: a jagged rest of iron. One side of it was cut off clean, and that is its face."""
from yard import *

W, H, OX, OY = SIZE = (150, 124, 80, 12)
MATS = YARD
REST = BASE | dict(lean=0, big=0., la=(-20, 12), lb=(20, 12), glow=.5, turnup=0.)
#        where a spike begins, where it ends, how thick it is
JAG = ((-4, 14, -14, 47, 6.5), (3, 14, 1, 55, 7.5), (9, 12, 17, 48, 6.5), (12, 6, 29, 33, 6), (12, -4, 31, 13, 5.5), (-9, 10, -22, 33, 5))


def draw(p):
    b = p['big']; k = 1 + .2 * b; f, c, T, g = stand(p, SIZE, 1.04, tip=-20); D = T; o = g(0, 21 * k); h = lambda x, y, z=0.: o + D @ np.array([x * k, y * k * p['squash'], z * k], float)
    for s in (-1, 1): ft = f.o + T @ np.array([7 * s, 2, 3]); c.tube([h(6 * s, -8, 0), ft], [2.2], 'castm'); boot(c, ft, T, 'castm')
    for i, (x, y, X, Y, r) in enumerate(JAG): spike(c, h(x, y * .6, -5), h(X, Y - 21, -7 + 2 * (i % 2)), r * k, 'slag'); i in (0, 1, 3, 4) and c.tube([lerp(h(x, y * .6, -5), h(X, Y - 21, -7), t) + D @ np.array([0, 0, 2.2 * (1 - t)]) for t in (.55, .8, .99)], [r * .5 * k, r * .36 * k, 1.], 'hot')
    if b: [spike(c, h(x, 0, -8), h(X, Y, -12), 7 * k, 'slag2') for x, X, Y in ((-10, -31, 6), (6, 9, 41), (12, 30, 24))]
    c.hull(h(0, 0, -2), slab(15 * k, 13 * k, 7 * k, 2.4), 'slag', R=D); c.hull(h(0, 0, 5.4), slab(13.6 * k, 11.6 * k, 1.6, 1), 'blade', R=D)                                # the cut, as smooth as a mirror
    [c.mark(h(x, y, 7.2), hexc('ffffff'), 3) for u in np.arange(0, 9, .4) for x, y in ((-11.6 + u * .6, 2 + u), (-9.4 + u * .6, .4 + u))]; [c.mark(h(x, -10.4, 7.2), hexc('6c7c98'), 3) for x in np.arange(-11, 11.1, .4)]
    face(c, lambda x, y: h(1 + x / k, 1.6 + y / k, 7.6), 5, p['eyes'], p['mouth'])
    A = mitten(c, g, (*p['la'], 14), (-14 * k, 21, 5), (-4, -2, 4), (2.2, 2.), 'castm', 'glove', T, .84); B = mitten(c, g, (*p['lb'], 12), (14 * k, 21, 4), (4, -2, 4), (2.2, 2.), 'castm', 'glove', T, .84)
    if p['sleep'] >= 0: sleepy(c, h(10, 18, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(pos=(-6, 0, 0), lean=-9, la=(-12, 26), lb=(20, 18), eyes='fierce'), dict(pos=(12, 0, 0), lean=15, la=(-38, 23), lb=(16, 14), eyes='fierce', mouth=1.), dict(pos=(-5, 0, 0), lean=-14, la=(-20, 38), lb=(24, 36), eyes='fierce'), dict(pos=(16, 2, 0), lean=34, la=(-34, 14), lb=(-14, 10), eyes='fierce', mouth=1.),
        dict(pos=(-7, 1, 0), lean=-16, la=(-24, 32), lb=(24, 32), eyes='shut', mouth=1.), (dict(la=(-12, 20), lb=(12, 20), eyes='glad'), dict(la=(-4, 20), lb=(4, 20), eyes='glad')), dict(squash=.8, lean=-10, la=(-24, 5), lb=(24, 5), eyes='shut'), lambda t: dict(la=(-20, 12 + s(t)), lb=(20, 12 - s(t))))
