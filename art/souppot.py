"""Soup Pot: a soup pot that is still quite new. The price tag hangs on it, and it would like you to notice."""
from smallstuff import *

W, H, OX, OY = SIZE = (180, 150, 96, 12)
MATS = STOVE | {'pote': (R('1c3c5c', '34709c', '64a8cc', 'a8dcec', 'f4ffff'), 1.1, .0), 'potw': (R('b4b8cc', 'e4ecf4', 'ffffff'), .5, .0), 'pott': (R('b48c4c', 'f0d08c', 'fff4cc'), .1, .0), 'soup': (R('b05c1c', 'ec9838', 'fcd078'), .4, .0)}
REST = BASE | dict(lean=0, la=(-38, 34), ra=(38, 34), step=0., lid=0., tag=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(10 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 6); c.tube([k(9 * s, 14), b], [2.8], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4.2, 5.6), 'navyw')
    c.hull(k(0, 14), drum(3, 23, 36, 25), 'pote', R=D); c.hull(k(0, 34), drum(18, 27, 40), 'pote', R=D); c.hull(k(0, 53), drum(2, 28.6, 40), 'potw', R=D); c.hull(k(0, 18.4), drum(1.6, 26, 36), 'potw', R=D)
    [c.tube(bezier([k(26 * s, 46), k(38 * s, 49), k(38 * s, 37), k(26 * s, 38)], 8), [2.6], 'potw') for s in (-1, 1)]
    if p['lid'] > .1: c.hull(k(0, 54.4), drum(.8, 24, 32), 'soup', R=D)
    L = D @ rot('z', -30 * p['lid']); u = k(16 * p['lid'], 56 + 16 * p['lid']); c.hull(u, drum(1.8, 28, 40), 'pote', R=L); c.blob(u + L @ np.array([0, 1, 0]), (24, 7.4, 24), 'pote', R=L, new=False); c.hull(u + L @ np.array([0, 9.4, 0]), drum(2, 2.4, 14), 'potw', R=L); c.blob(u + L @ np.array([0, 13, 0]), 4.2, 'potw')
    # the tag swings from the handle
    a = p['tag']; o = k(35, 38, 5); w = o + D @ np.array([3 * a, -6, 3]); c.tube([o, w], [.7], 'pott'); c.hull(w + D @ np.array([2 * a, -9, 0]), slab(7, 9, .8, .5), 'pott', R=D @ rot('z', 14 * a - 6)); [c.tube([w + D @ np.array([2 * a - 4, y, 1.2]), w + D @ np.array([2 * a + r, y + .4, 1.2])], [.7], 'inkn') for y, r in ((-6, 4), (-10, 2), (-13, 3.6))]
    h = lambda x, y: k(-3 + x, 40 + y, np.sqrt(max(27.4 ** 2 - (x - 3) ** 2, 1)) + .5); look(c, h, p, 0, 1, 3.2, 9, 0); [c.blob(h(14 * s, -5), (3.4, 2.6, 1), 'shrimpw' if 'shrimpw' in MATS else 'coral') for s in (-1, 1)]; lips(c, h, p, 0, -7, 3.6); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 20); ends(c, k(25 * s, 30, 6), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(24, 72, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """shows: look, the tag is still on."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-24, 56), eyes='fierce', pos=(8, 0, 0)), dict(lean=15, la=(-60, 38), eyes='fierce', pos=(-14, 0, 0), step=1., tag=1.4), dict(la=(-40, 78), ra=(40, 78), hop=5., eyes='wide', lid=.4), dict(lean=20, hop=5., la=(-54, 28), ra=(26, 70), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., lid=1., tag=1.4), dict(lean=-10, eyes='shut', lid=.4, tag=-1.4), (dict(la=(-18, 36), ra=(10, 36), eyes='shut'), dict(la=(-11, 40), ra=(4, 40), eyes='glad')), dict(lean=-6, squash=.88, eyes='shut', la=(-36, 12), ra=(36, 12), lid=.5), lambda t: dict(tag=.6 * s(t)))
    F['shows'] = [REST | dict(ra=(46, 22), la=(-14, 30), eyes='glad', tag=t) for t in (.8, -.4)]; return F
