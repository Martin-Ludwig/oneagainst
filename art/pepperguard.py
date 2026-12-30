"""Pepper Guard: a pepper pot with a helmet. It sneezes before every salute."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 148, 100, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-38, 34), ra=(40, 34), step=0., puff=0., spear=78.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(11 * s + 7 * st * s, 3 + 4 * max(0, st * s), 4); c.tube([k(10 * s, 18), b], [3.6], 'navyw'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 3.6, 5), 'inkn')
    c.hull(k(0, 40), drum(26, 25, 30, 20), 'tinm', R=D); c.hull(k(0, 18), drum(3, 26.4, 30), 'goldn', R=D); c.hull(k(0, 64), drum(2.4, 21.6, 30), 'goldn', R=D)
    c.hull(k(0, 36), drum(4, 25, 30, 24.2), 'navyw', R=D); c.blob(k(-7, 36, 23), (4, 4, 2.4), 'goldn', R=D)
    c.blob(k(0, 70), (19.4, 13, 19.4), 'tinm', R=D)
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 72) + n @ np.array([x, y, z], float); c.hull(v(0, 8), drum(1.8, 23.4, 30), 'navyw', R=n); c.blob(v(0, 10), (18.6, 17, 18.6), 'navyw', R=n); c.hull(v(0, 11), drum(1.4, 19.4, 30), 'goldn', R=n); c.blob(v(0, 27), 3.4, 'goldn'); c.blob(v(-6, 17, 16), (4.4, 4.4, 2), 'goldn', R=n)
    h = lambda x, y: k(-5 + x, 53 + y, 22.6 - .03 * x * x); look(c, h, p, 0, 2, 2.6, 7, .3); lips(c, h, p, 0, -5.4, 3.)
    if p['puff'] > 0:
        r = np.random.default_rng(3)
        for i in range(int(14 * p['puff'])): a, d = r.uniform(2.6, 3.7), r.uniform(18, 52); q = h(-6 + d * np.cos(a), -6 + d * np.sin(a) * .8); c.blob(q, r.uniform(1.6, 5) * (.6 + .6 * p['puff']), 'sootw')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 14); ends(c, k(23 * s, 46, 4), b, 'navyw', (3.8, 3.4, 3), 'papern', 5); H_.append(b)
    B = T @ rot('z', p['spear'] - 90); c.tube([H_[0] + B @ np.array([0, y, 3]) for y in (-30, 44)], [1.9], 'matchw'); c.blob(H_[0] + B @ np.array([0, 48, 3]), (3.8, 5.4, 3.8), 'headm', R=B)
    if p['sleep'] >= 0: sleepy(c, k(20, 100, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """hello: it salutes, and before that it sneezes."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-26, 46), spear=100, lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-60, 36), spear=172, lean=10, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(la=(-40, 60), spear=80, ra=(20, 44), lean=-13, eyes='shut', mouth=.8, nod=-8), dict(la=(-44, 26), spear=110, lean=18, eyes='shut', mouth=1.2, pos=(-14, 0, 0), step=1., puff=1.), dict(lean=-11, eyes='shut'), (dict(la=(-28, 40), ra=(14, 36), eyes='shut'), dict(la=(-22, 42), ra=(8, 38), eyes='glad')), dict(lean=-4, squash=.82, eyes='shut', la=(-46, 16), ra=(42, 14), spear=150), lambda t: dict(nod=2 * s(t)))
    F['hello'] = [REST | k for k in (dict(eyes='shut', lean=-8, mouth=.6), dict(eyes='shut', lean=12, mouth=1., puff=.8), dict(ra=(14, 78), eyes='open'), dict(ra=(14, 78), eyes='glad'))]; return F
