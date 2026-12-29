"""Display Light: a small spotlight that only wants everybody to look nice."""
from nest import *

W, H, OX, OY = SIZE = (152, 140, 84, 12)
MATS = NEST | {'shadel': (R('1c1c3c', '343864', '5c6498', '94a0cc', 'd4dcf4'), .8, .03), 'lens': (R('e8b440', 'fce488', 'fff8d0', 'ffffff'), .0, .02), 'beaml': (R('fcd870', 'fff0b0', 'ffffff'), 0, 0)}
REST = BASE | dict(lean=0, la=(-30, 42), ra=(30, 34), step=0., beam=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-22); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(6, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(6 + 9 * s + 7 * st * s, 3 + 5 * max(0, st * s), 5 * s); c.tube([k(7 * s, 16, 4 * s), b], [2.8], 'goldn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.4, 3.4, 5), 'inkn')
    c.hull(k(0, 18), drum(5, 17, 24, 12), 'shadel', R=D); c.hull(k(0, 13), drum(1.6, 18, 24), 'goldn', R=D); c.tube(bezier([k(0, 22), k(12, 38), k(16, 58), k(4, 68)], 12), [3.4], 'goldn'); c.blob(k(4, 68), 5, 'golds')
    n = D @ rot('z', p['nod']) @ rot('y', 0); h0 = k(0, 74, 4); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); L = n @ rot('x', 78)
    c.blob(v(4, 0, -9), (17, 17, 15), 'shadel', R=n); c.hull(v(0, 0, 4), drum(6, 24, 28, 18), 'shadel', R=L); c.hull(v(-1, 0, 10), drum(1.8, 25, 30), 'goldn', R=L); c.hull(v(-1, 0, 11.6), drum(1.4, 21.6, 30), 'lens', R=L)
    h = lambda x, y: v(-2 + x, y, 14); look(c, h, p, 0, 2, 3.2, 10.4, .2); lips(c, h, p, 0, -8, 3.4); [c.blob(h(11 * s, -5), (3, 1.8, 1), 'blush') for s in (-1, 1)]
    if p['beam'] > 0: [c.tube([v(-28 * np.cos(a), 28 * np.sin(a), 8), v(-(30 + 13 * p['beam']) * np.cos(a), (30 + 13 * p['beam']) * np.sin(a), 8)], [2, 1], 'beaml') for a in np.linspace(-1.1, 1.3, 6)]
    for s, e in ((-1, g(*p['la'], 14)), (1, g(*p['ra'], 8))): ends(c, k(12 * s, 21, 4), e, 'goldn', (2.8, 2.4, 2.2), 'papern', 4.6)
    if p['sleep'] >= 0: sleepy(c, v(26, 18, 0), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(*p['ra'], 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(la=(-18, 58), lean=-9, eyes='fierce', pos=(8, 0, 0)), dict(la=(-54, 40), lean=11, eyes='fierce', pos=(-16, 0, 0), step=1., beam=.4), dict(la=(-28, 66), ra=(40, 64), lean=-11, nod=-8, eyes='fierce', mouth=.7), dict(la=(-50, 28), ra=(24, 50), lean=16, eyes='shut', mouth=1., pos=(-20, 0, 0), step=1., beam=1.), dict(lean=-13, eyes='shut'), (dict(la=(-10, 40), ra=(18, 40), eyes='shut'), dict(la=(-2, 44), ra=(12, 44), eyes='glad', beam=.3)), dict(lean=-4, squash=.82, nod=24, eyes='shut', la=(-22, 14), ra=(34, 12)), lambda t: dict(nod=3 * s(t)))
