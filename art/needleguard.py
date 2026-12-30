"""Needle Guard: a needle in uniform with a single eye, and very proud of it."""
from smallstuff import *

W, H, OX, OY = SIZE = (180, 160, 102, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-26, 44), ra=(24, 42), step=0., hop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    c.tube([k(0, y) for y in (0, 8, 24, 40, 58)], [.6, 2.6, 4.4, 5, 5], 'tinm')
    # a coat with two rows of buttons, a belt, and shoulders made of thread
    c.hull(k(0, 40), drum(15, 14, 26, 9), 'plumw', R=D); c.hull(k(0, 26), drum(2, 14.8, 26), 'mustw', R=D); c.hull(k(0, 39), drum(1.8, 12.2, 26), 'whitew', R=D); [c.blob(k(-4 + 7 * i, y, 12 - (y - 30) * .14), 1.4, 'goldn') for i in (0, 1) for y in (32, 46)]
    for s in (-1, 1): c.hull(k(11 * s, 55), drum(1.6, 6, 18), 'goldn', R=D @ rot('z', -12 * s)); [c.tube([k((8 + 2.4 * i) * s, 54, 4), k((9 + 2.8 * i) * s, 49, 5)], [1, .7], 'goldn') for i in range(4)]
    # the head: a needle's eye, and in it an eye
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 76) + n @ np.array([x, y, z], float); c.tube([v(11.4 * np.cos(a), 15 * np.sin(a)) for a in np.linspace(0, 6.283, 29)], [4.4], 'tinm'); c.blob(v(0, 0, 1), (10.6, 14, 2.4), 'inkn', R=n)
    e = p['eyes']; h = lambda x, y: v(x, y, 4)
    if e in ('shut', 'glad'): k_ = 2.4 if e == 'glad' else -2.4; c.tube([h(-7, -1), h(0, -1 + k_), h(7, -1)], [1, 1.4, 1], 'whitew')
    else: c.blob(v(0, 0, 3), (8, 9 if e != 'fierce' else 7, 3), 'whitew', R=n); c.blob(v(-2.4, 0, 5), (4.6, 5.4, 1.8), 'tealw', R=n); c.blob(v(-3, 0, 6.6), (2.6, 3.4, 1), 'inkn', R=n); c.blob(v(-1.6, 1.8, 7.6), 1.1, 'whitew'); e == 'fierce' and c.tube([h(-9, 4) + np.array([0, 0, 3]), h(8, 9) + np.array([0, 0, 3])], [2.2, 1.8], 'tinm')
    # a tall hat with a feather of thread
    c.hull(v(0, 27), drum(9, 11, 26, 12.6), 'plumw', R=n); c.hull(v(0, 19), drum(1.8, 13, 26), 'goldn', R=n); c.hull(v(-6, 18.4, 7), slab(8, 1, 6, .8), 'inkn', R=n); c.tube([v(0, 36), v(2, 46), v(9, 50), v(14, 45)], [2.4, 3.4, 3, 1], 'tealw'); c.blob(v(-3, 28, 11.4), (3, 3.6, 1.4), 'goldn', R=n)
    m = p['mouth']; m > .3 and c.blob(v(0, -15.4, 4), (2.2, 1.4 * m + .6, 1), 'inkn'); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0], a[1] + p['hop'], 13); ends(c, k(11 * s, 52, 3), b, 'plumw', (3.4, 3.2, 3), 'whitew', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 108, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-14, la=(-14, 58), hop=5., eyes='fierce', pos=(10, 0, 0)), dict(lean=24, la=(-52, 52), ra=(18, 58), hop=10., eyes='fierce', pos=(-10, 0, 0), mouth=.4), dict(hop=18., la=(-32, 82), ra=(32, 82), eyes='fierce', mouth=.7), dict(lean=30, hop=12., la=(-58, 34), ra=(14, 64), eyes='shut', mouth=1., pos=(-16, 0, 0)), dict(lean=-15, eyes='shut'), (dict(la=(-15, 48), ra=(10, 48), eyes='shut'), dict(la=(-9, 52), ra=(4, 52), eyes='glad')), dict(lean=-9, squash=.82, eyes='shut', la=(-30, 14), ra=(28, 14)), lambda t: dict(hop=1.4 + 1.4 * s(t)))
    F['salutes'] = [REST | dict(la=(-12, 84), eyes=e) for e in ('open', 'open', 'shut')]; return F
