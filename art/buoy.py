"""Buoy: it nods at everything and means none of it. A bell in its cage, and water round it wherever it goes."""
from nest import *

W, H, OX, OY = SIZE = (148, 150, 78, 16)
MATS = NEST | {'orab': (R('6c3010', 'b45c1c', 'ec9838', 'fcc870', 'ffecb8'), .5, .03), 'creamb': (R('a08c88', 'd4c8c0', 'f8f0e4', 'ffffff'), .3, .03), 'waterb': (R('1c4c6c', '3c84a4', '80c4d0', 'd8f4f0', 'ffffff'), .6, .04)}
REST = BASE | dict(lean=0, la=(-34, 40), ra=(34, 40), bell=0., wave=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * q, z], float)
    c.hull(g(0, 2), drum(1.6, 40 + 2 * p['wave'], 30), 'waterb'); c.hull(g(0, 4), drum(1.2, 31 - 2 * p['wave'], 30), 'waterb')
    c.hull(k(0, 12), drum(9, 24, 26, 27), 'orab', R=D); c.hull(k(0, 23), drum(3, 27, 28), 'creamb', R=D); c.blob(k(0, 36), (24, 20, 22), 'orab', R=D); c.hull(k(0, 41), drum(3.4, 23.6, 28, 22.4), 'creamb', R=D)
    for x, z in ((-15, 8), (15, 8), (-13, -10), (13, -10)): c.tube([k(x, 50, z), k(x * .62, 84, z * .62)], [2.2], 'silvern')
    c.hull(k(0, 85), drum(2.4, 12, 22), 'orab', R=D); c.blob(k(0, 91), (5, 5, 5), 'goldn'); B = D @ rot('z', 26 * p['bell'] - .7 * p['lean']); o = k(0, 82); b = lambda x, y, z=0.: o + B @ np.array([x, y, z], float); c.blob(b(0, -8), (6.4, 7, 6.4), 'goldn', R=B); c.hull(b(0, -14), drum(2, 8.6, 20, 6.6), 'goldn', R=B); c.blob(b(0, -18), 2.6, 'golds')
    h = lambda x, y: k(-3 + x, 34 + y, 19); look(c, h, p, 0, 1, 3., 9.4); lips(c, h, p, 0, -8.4, 3.4)
    for s, e in ((-1, g(*p['la'], 14)), (1, g(*p['ra'], 8))): ends(c, k(21 * s, 38, 7), e, 'orab', (3.4, 3, 2.8), 'papern', 5)
    if p['sleep'] >= 0: sleepy(c, k(26, 62, 4), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(*p['ra'], 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(la=(-22, 64), ra=(30, 48), lean=-13, eyes='fierce', pos=(8, 0, 0), bell=-.6), dict(la=(-54, 36), lean=17, eyes='fierce', pos=(-18, 0, 0), bell=1., wave=1.), dict(la=(-30, 82), ra=(32, 82), lean=-16, eyes='fierce', mouth=.7, bell=-1., wave=-.6), dict(la=(-52, 26), ra=(22, 60), lean=27, eyes='shut', mouth=1.2, pos=(-24, 0, 0), bell=1.6, wave=2.), dict(lean=-18, eyes='shut', bell=-1.4), (dict(la=(-14, 42), ra=(14, 42), eyes='shut'), dict(la=(-8, 48), ra=(8, 48), eyes='glad')), dict(lean=-20, squash=.9, eyes='shut', la=(-32, 18), ra=(32, 14), bell=.6), lambda t: dict(lean=7 * s(t), bell=.7 * s(t - .15), wave=s(t)))
