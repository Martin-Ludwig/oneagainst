"""Favourite Toy: a teddy with one ear. It has been hugged until it was thin in places, and it waits for one certain hand."""
from nest import *

W, H, OX, OY = SIZE = (144, 128, 74, 12)
MATS = NEST | {'teddy': (R('5c3424', '94603c', 'c89860', 'ecc890', 'fce8c4'), .0, .12), 'teddl': (R('a07c5c', 'd8b890', 'f8e4c4', 'fff8ec'), .0, .1), 'patcht': (R('28545c', '40888c', '74bcb0', 'b4e4d0'), .05, .08), 'bowt': (R('4c2c68', '7c4c9c', 'b080c8', 'dcb8e8'), .3, .05)}
REST = BASE | dict(lean=0, la=(-30, 32), ra=(29, 30), step=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-20); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); F = facing(c)
    for s in (-1, 1): b = g(10 * s + 7 * st * s, 6 + 5 * max(0, st * s), 5 * s); c.tube([k(9 * s, 20, 3 * s), b], [8, 7.4], 'teddy'); c.blob(b + T @ np.array([-2, 0, 5]), (8, 7, 5), 'teddy'); c.blob(b + T @ np.array([-2, 0, 9.4]), (5, 4.6, 2), 'teddl')
    c.blob(k(0, 30), (19, 20, 16), 'teddy', R=D); c.blob(k(-3, 29, 8), (12, 14, 9), 'teddl', R=D); c.hull(k(10, 24, 13), slab(5, 5, 1.2, .8), 'patcht', R=D @ rot('y', 26) @ rot('z', 12)); [c.mark(k(-3, y, 18.4) + F @ np.array([x, .4 * abs(x), 0]), hexc('84543c'), 10) for y in (22, 27, 32) for x in np.arange(-1.8, 1.9, .4)]
    n = D @ rot('z', p['nod']); h0 = k(-1, 64); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (21, 18, 17), 'teddy', R=n); c.blob(v(-16, 15, -1), (7.4, 7.4, 4.6), 'teddy', R=n); c.blob(v(-16, 14.6, 2.6), (4.4, 4.4, 2), 'teddl', R=n)
    for i in range(3): o = v(12 + 2.8 * i, 14.6 - 2.2 * i, 5); c.tube([o + n @ np.array([-1.6, -2, 0]), o + n @ np.array([1.8, 2, 0])], [.8], 'inkn')                       # where the other ear was, there are three stitches
    c.blob(v(-4, -6, 12), (9.4, 7, 7), 'teddl', R=n); c.blob(v(-5, -2.6, 18.6), (3.4, 2.4, 2), 'inkn'); h = lambda x, y: v(-3 + x, y, 17.4 - .02 * x * x); look(c, h, p, 0, 3, 2.9, 13, .3); lips(c, lambda x, y: v(-5 + x, -8 + y, 19), p, 0, 0, 2.6)
    q = k(-2, 46, 13); [c.tube([q, q + D @ np.array([8 * s, 4, 1]), q + D @ np.array([8 * s, -4, 1]), q], [2.6, 3.6, 3, 2], 'bowt') for s in (-1, 1)]; c.blob(q + F @ np.array([0, 0, 2]), 2.6, 'bowt')
    for s, e in ((-1, g(*p['la'], 14)), (1, g(*p['ra'], 10))): ends(c, k(15 * s, 42, 4), e, 'teddy', (6.4, 6, 5.8), 'teddy', 7)
    if p['sleep'] >= 0: sleepy(c, v(24, 14, 4), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(*p['ra'], 10), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-16, 58), lean=-9, eyes='fierce', pos=(8, 0, 0)), dict(la=(-50, 40), lean=12, eyes='fierce', pos=(-18, 0, 0), step=1.), dict(la=(-32, 72), ra=(32, 72), lean=-9, eyes='fierce', mouth=.7), dict(la=(-50, 28), ra=(10, 52), lean=20, eyes='shut', mouth=1., pos=(-24, 0, 0), step=1.), dict(lean=-13, eyes='shut'), (dict(la=(-14, 42), ra=(14, 42), eyes='shut'), dict(la=(-7, 46), ra=(7, 46), eyes='glad')), dict(lean=-7, squash=.84, nod=14, eyes='shut', la=(-26, 14), ra=(28, 14)), lambda t: dict(lean=1.6 * s(t)))
    F['waits'] = [REST | dict(ra=(28, 48), nod=2 * s(i / 4)) for i in range(4)]; return F
