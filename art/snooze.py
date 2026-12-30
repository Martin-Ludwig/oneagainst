"""Snooze: an alarm clock with a nightcap, under a blanket. It is on its way, it really is."""
from smallstuff import *

W, H, OX, OY = SIZE = (184, 156, 98, 12)
MATS = STOVE | {'snb': (R('7c4c14', 'cc9030', 'f8cc68', 'fff4b8'), .7, .0), 'snf': (R('c8bca4', 'f4ecd8', 'fffcf0', 'ffffff'), .1, .0), 'snq': (R('2c3c74', '4c68a8', '84a4d8', 'c8dcf4'), .05, .05), 'snp': (R('a4a4c4', 'e4e4f0', 'ffffff'), .05, .02), 'snc': (R('4c3470', '7c5ca4', 'b094cc', 'e4d0f0'), .05, .03)}
REST = BASE | dict(lean=0, la=(-32, 34), ra=(32, 34), step=0., ring=0., nap=.5)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean'] + 3 * np.sin(20 * p['ring'])); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(9 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 6); c.tube([k(8 * s, 15), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.4), 'snb')
    c.hull(k(0, 38), drum(9, 25, 36), 'snb', R=D @ rot('x', 90)); c.hull(k(0, 38, 9.4), drum(1, 21.4, 36), 'snf', R=D @ rot('x', 90))
    for i in range(12): a = i * np.pi / 6; c.tube([k(18.6 * np.sin(a), 38 + 18.6 * np.cos(a), 11), k(20.4 * np.sin(a), 38 + 20.4 * np.cos(a), 11)], [.8 if i % 3 else 1.3], 'inkn', new=False)
    [c.blob(k(17 * s, 64, 0), (8.4, 6.4, 8), 'snb') for s in (-1, 1)]
    # the blanket hangs round it like a cloak, with a folded edge
    m = lambda t: (27 * np.sin(t), 27 * np.cos(t)); R_ = 1.8
    for i, t in enumerate(np.linspace(-2.6, 2.6, 15)): x, z = m(t + np.pi); c.blob(k(x * 1.02, 24, z * .62 + 1), (7, 15, 6), 'snq', new=i == 0)
    [c.blob(k(x, 38.4 - abs(x) * .06, -m_ * 0 + z), (5.4, 3.4, 4), 'snp', new=i == 0) for i, (x, z, m_) in enumerate([(26 * np.sin(t + np.pi), 27 * np.cos(t + np.pi) * .62 + 1, 0) for t in np.linspace(-2.6, 2.6, 15)])]
    # nightcap, its tip falls to the right
    P = bezier([k(0, 62, 0), k(3, 80, 0), k(22, 88, 2), k(30, 68 - 6 * p['nap'], 6)], 9); c.tube(P, [14, 12, 9.4, 7, 5, 3.6, 2.6, 2, 1.6], 'snc'); c.hull(k(0, 60.6, 0), drum(3, 16, 30), 'snp', R=D); c.blob(P[-1], 4.2, 'snp')
    h = lambda x, y: k(x, 38 + y, 11.4); look(c, h, p, 0, 4, 3.2, 8, .3); lips(c, h, p, 0, -8, 3.6, .04); H_ = []
    if p['ring']: [c.tube([k(s * (30 + 5 * i), 62 + 7 * i, 4), k(s * (36 + 5 * i), 66 + 8 * i, 4)], [1.3], 'whitew') for i in range(2) for s in (-1, 1)]
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 21); ends(c, k(24 * s, 30, 8), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(14, 88, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """naps: five more minutes."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-20, 54), eyes='fierce', pos=(8, 0, 0)), dict(lean=15, la=(-56, 40), eyes='fierce', pos=(-14, 0, 0), step=1., ring=.6), dict(la=(-36, 78), ra=(36, 78), hop=6., eyes='wide', ring=.4), dict(lean=20, hop=5., la=(-52, 28), ra=(24, 70), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., ring=1.), dict(lean=-10, eyes='shut'), (dict(la=(-18, 38), ra=(10, 38), eyes='shut'), dict(la=(-11, 42), ra=(4, 42), eyes='glad')), dict(lean=-6, squash=.86, eyes='shut', la=(-34, 12), ra=(34, 12)), lambda t: dict(nap=.5 + .5 * s(t))); F['naps'] = [REST | dict(eyes='shut', sleep=i / 6, lean=4) for i in range(6)]; return F
