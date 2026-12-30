"""Bench: a wooden bench that comes between. It is friendly, but one does have to sit down."""
from smallstuff import *

W, H, OX, OY = SIZE = (220, 140, 114, 12)
MATS = STOVE | {'bwo': (R('5c3424', '9c6438', 'd0985c', 'f4cc94', 'fff0cc'), .1, .07), 'bwd': (R('3c2424', '6c4430', '986844'), .0, .05), 'bcu': (R('28606c', '449ca0', '8cd8cc', 'dcfcf0'), .05, .02)}
REST = BASE | dict(lean=0., la=(-46, 26), ra=(46, 26), step=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1):
        for z in (-1, 1): b = g((29 + 5 * p['step'] * z) * s, 1.4 + p['hop'] * .5, 6 * z); c.tube([k(27 * s, 24, 6 * z), b + np.array([0, 3, 0])], [3.4, 2.8], 'bwd'); c.blob(b + T @ np.array([-1, 1, 0]), (4.6, 2.8, 4), 'bwd')
    c.hull(k(0, 26), slab(39, 2.6, 12, .8), 'bwo', R=D); [c.tube([k(-38, 28.8, z), k(38, 28.8, z)], [.5], 'bwd', new=False) for z in (-4, 4)]
    for x in (-19, 19): c.hull(k(x, 31, 1), slab(14, 2.6, 9, 1.6), 'bcu', R=D)
    [c.hull(k(30 * s, 44, -10), slab(2.6, 18, 1.8, .5), 'bwd', R=D) for s in (-1, 1)]; [c.hull(k(0, y, -8), slab(39, 7, 1.8, 1.), 'bwo', R=D) for y in (43, 58.4)]
    h = lambda x, y: k(-2 + x, 55 + y, -5.4); look(c, h, p, 0, 4, 3.2, 10, .1); lips(c, h, p, 0, -9, 5, .06); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 12); ends(c, k(38 * s, 44, -6), b, 'bwd', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(30, 68, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """pats: here is a place."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-7, la=(-32, 50), eyes='fierce', pos=(9, 0, 0)), dict(lean=11, la=(-66, 34), eyes='fierce', pos=(-15, 0, 0), step=1.), dict(la=(-50, 64), ra=(50, 64), hop=7., eyes='wide'), dict(lean=15, hop=7., la=(-62, 24), ra=(42, 60), eyes='shut', mouth=1., pos=(-15, 0, 0), step=1.), dict(lean=-9, eyes='shut'), (dict(la=(-22, 32), ra=(14, 32), eyes='shut'), dict(la=(-13, 36), ra=(5, 36), eyes='glad')), dict(lean=-4, squash=.72, eyes='shut', la=(-44, 8), ra=(44, 8)), lambda t: dict(lean=1.4 * s(t))); F['pats'] = [REST | dict(la=(-26, y), eyes='glad') for y in (46, 37)]; return F
