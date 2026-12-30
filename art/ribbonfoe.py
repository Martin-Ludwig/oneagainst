"""Ribbon: it bows so low that everybody trips over it. bow: 0 stands, 1 touches the ground."""
from smallstuff import *

W, H, OX, OY = SIZE = (204, 140, 116, 12)
MATS = STOVE | {'silk': (R('4c1c5c', '84409c', 'bc74cc', 'e4b0ec', 'fce8ff'), .7, .02), 'silkb': (R('341448', '5c2c74', '8c509c', 'b484c4'), .4, .02)}
REST = BASE | dict(lean=0, la=(-34, 48), ra=(28, 44), step=0., bow=0., wave=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); q = p['squash']; b, w = p['bow'], p['wave']; k = lambda x, y, z=0.: g(0, 0) + T @ rot('z', p['lean']) @ np.array([x, y * q, z], float)
    # a long band, laid in folds below, that rises to a head
    P = [(48, 6), (10, 7 + 1.5 * np.sin(w)), (32, 17), (-4, 20), (20, 31), (2, 36 - 4 * b)]; Q = [(7 + 2 * np.sin(w), 46 - 10 * b), (4 - 18 * b, 62 - 14 * b), (-2 - 40 * b, 78 - 44 * b)]
    def strip(C_, w0, w1, m, dy=False):
        d = np.gradient(C_, axis=0); N = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-6); N = np.array([(0., 1.)] * len(C_)) if dy else N; c.new(); t = np.linspace(0, 1, len(C_))
        for u in np.linspace(-1, 1, 7): c.tube([k(*(q + n_ * u * lerp(w0, w1, i)), 2 * u * u) for q, n_, i in zip(C_, N, t)], [1.9], m, new=u == -1)
    L = [np.array(q, float) for q in P]; [strip(np.array([lerp(a, b_, t) for t in np.linspace(0, 1, 7)]), 5.4, 5.4, 'silkb' if i % 2 else 'silk', True) for i, (a, b_) in enumerate(zip(L, L[1:]))]
    A = np.array([P[-1], *Q], float); strip(np.array([bez(A, i) for i in np.linspace(0, 1, 18)]), 7, 8.4, 'silk')
    # the knot is its head, two loops are ears, two ends are hair
    hx_, hy = Q[-1]; n = T @ rot('z', p['lean'] + 34 * b + p['nod']); v = lambda x, y, z=0.: k(hx_, hy + 8) + n @ np.array([x, y, z], float)
    for s in (-1, 1): L = [v(4 * s, 4), v(17 * s, 21 + 2 * np.sin(w + s)), v(31 * s, 16), v(27 * s, 3), v(6 * s, 1)]; [c.tube([a + np.array([0, 0, zz]) for a in L], [2.6, 3, 2.8, 2.8, 2.4], 'silk', new=zz == -5) for zz in (-5, -1.6, 1.6, 5)]; c.poly([v(6 * s, 4, -3), v(17 * s, 17, -3), v(28 * s, 13, -3), v(25 * s, 5, -3)], 'silkb', normal=(0, 0, 1)); c.tube([v(5 * s, -6, -4), v(14 * s, -15, -4), v(17 * s, -25 + 2 * np.sin(w), -4)], [3, 4.6, 3.6], 'silkb')
    c.blob(v(0, 1), (13.4, 12.4, 12), 'silk', R=n); h = lambda x, y: v(-4 + x, 1 + y, 12 - .05 * x * x - .03 * y * y); look(c, h, p, 0, 1, 2.4, 5.6, .2); lips(c, h, p, 0, -5.6, 2.6); [c.blob(h(9 * s, -3), (2, 1.4, .8), 'blush', R=n) for s in (-1, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): a = lerp(np.array([*Q[1], 0.]), np.array([*Q[0], 0.]), .4); b_ = g(e[0], e[1], 14); ends(c, k(a[0] + 5 * s, a[1], 8), b_, 'silkb', (2.6, 2.4, 2.2), 'whitew', 4); H_.append(b_)
    if p['sleep'] >= 0: sleepy(c, v(24, 22, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def bez(A, t):
    while len(A) > 1: A = A[:-1] + (A[1:] - A[:-1]) * t
    return A[0]


def frames():
    """bows: its habit, and its best move."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-10, la=(-18, 66), eyes='fierce', pos=(8, 0, 0), bow=.0), dict(lean=6, bow=.45, la=(-62, 44), eyes='fierce', pos=(-14, 0, 0), mouth=.4), dict(la=(-36, 92), ra=(32, 90), eyes='fierce', mouth=.7), dict(bow=1., la=(-74, 22), ra=(26, 58), eyes='shut', mouth=.6, pos=(-14, 0, 0)), dict(lean=-11, eyes='shut'), (dict(la=(-20, 52), ra=(12, 52), eyes='shut'), dict(la=(-13, 56), ra=(5, 56), eyes='glad')), dict(bow=.8, squash=.74, eyes='shut', la=(-58, 12), ra=(34, 14)), lambda t: dict(wave=2 * s(t)))
    F['bows'] = [REST | dict(bow=b, la=(-30 - 30 * b, 46 - 20 * b), ra=(24 - 20 * b, 44 - 12 * b), eyes='open' if b < .3 else 'shut') for b in (.2, .7, 1., 1., .5)]; return F
