"""Bo: a very young duck. He is usually the one who is left over, and he hugs whatever stands still.

His coat is one size too large, because it is meant to last. peeks: only his head looks out of something."""
from nest import *

W, H, OX, OY = SIZE = (120, 104, 60, 12)
MATS = NEST | {'ducky': (R('9c6420', 'dca034', 'f8d468', 'fff0a4', 'fffce0'), .15, .08), 'duckb': (R('a4501c', 'e08430', 'fcb858', 'fce0a0'), .5, .03), 'boco': (R('1c4058', '2c6c84', '54a0b0', '98d0d0', 'd8f4ec'), .08, .05)}
REST = BASE | dict(lean=0, wings=0., step=0., only=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); L = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + L @ np.array([x, y * p['squash'], z], float); st = p['step']
    if not p['only']:
        for s in (-1, 1): b = g(6 * s + 6 * st * s, 2 + 4 * max(0, st * s), 3 * s); c.tube([k(5 * s, 14), b], [1.8, 1.6], 'duckb'); c.blob(b + T @ np.array([-3, 0, 1]), (6, 1.8, 4.6), 'duckb')
        c.tube([k(0, 12), k(0, 24), k(0, 36)], [16.6, 14, 9.4], 'boco'); c.hull(k(0, 10), drum(1.6, 17.2, 26), 'papern', R=L); [c.blob(k(-3, y, 14.8 - .2 * (y - 18)), 1.7, 'goldn') for y in (18, 26)]; c.tube([k(15, 14, -4), k(23, 19, -6)], [5, 2.4], 'ducky')
        for s in (-1, 1): u = p['wings']; ends(c, k(9 * s, 32, 4), k(s * (15 + 9 * u) - 3, 17 + 20 * u, 9), 'boco', (4.6, 5, 5.4), 'ducky', 4.2, L @ np.array([5 * s, 0, 2]))
    n = L @ rot('z', .6 * p['nod']); h0 = k(0, 48); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (16.6, 15.4, 15.4), 'ducky', R=n); [c.tube([v(2, 13, 0), v(3 + d, 21 - abs(d) * .3, 0)], [1.8, .7], 'ducky') for d in (-4, 1, 6)]
    m = p['mouth']; c.blob(v(-13, -3.4 + .6 * m, 6), (8.4, 2.8, 6.4), 'duckb', R=n @ rot('z', -4)); c.blob(v(-12, -6.4 - 2 * m, 6), (6, 2, 5), 'duckb', R=n); h = lambda x, y: v(-4 + x, 4 + y, 14.4 - .03 * x * x); look(c, h, p, 1, 0, 2.3, 6., .3); c.blob(h(10, -5), (2.6, 1.8, 1.6), 'blush')
    if p['sleep'] >= 0: sleepy(c, v(6, 20, 4), p['sleep'])
    return f.finish(MATS, v(0, 0), v(0, 0), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return dict(idle=[REST | dict(squash=1 + .015 * s(i / 6), nod=3 * s(i / 6)) for i in range(6)], glad=[REST | dict(eyes='glad', wings=1., mouth=.6), REST | dict(eyes='glad', wings=.7)], hugs=[REST | dict(eyes='shut', wings=.6, lean=8)], talk=[REST | dict(mouth=.8), REST], peeks=[REST | dict(only=True), REST | dict(only=True, mouth=.8), REST | dict(only=True, eyes='glad')], walk=[REST | dict(step=q, lean=3) for q in (1., 0., -1., 0.)], waits=[REST | dict(nod=8, eyes='open', wings=-.2)])
