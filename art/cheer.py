"""Cheer: a hooray on two legs, and it is much too early. It is a horn that never closes, and paper streamers fly out of it."""
from smallstuff import *

W, H, OX, OY = SIZE = (190, 156, 104, 12)
MATS = STOVE | {'chh': (R('a05c14', 'e8a02c', 'fcd468', 'fff4b8', 'ffffff'), .5, .0), 'chi': (R('4c2440', '7c3c60', 'b0607c'), .1, .0), 'cha': (R('246c70', '3cb0a4', '8ce4c8'), .1, .0), 'chb': (R('a84c78', 'e888a8', 'fcc8d4'), .1, .0), 'chs': (R('ecd070', 'fff0a8', 'ffffff'), .4, .0)}
REST = BASE | dict(lean=0, la=(-24, 30), ra=(30, 34), step=0., blow=.35)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-34); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(8 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 5); c.tube([k(5 * s, 26), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.8, 4.2, 5.6), 'cha')
    # a horn that opens to the left, and its mouth is the opening
    A = D @ rot('z', 74); m = 1 + .16 * p['blow']; o = k(4, 44)
    c.hull(o, drum(21, 9, 34, 26 * m) if False else drum(21, 25 * m, 34, 9), 'chh', R=D @ rot('z', 100)) if False else None
    n = 9
    for i in range(n): t = i / (n - 1); c.hull(k(20 - 40 * t, 38 + 10 * t), drum(3.2, (7 + 19 * t ** 1.5) * (m if i == n - 1 else 1), 30, 7 + 19 * min(1, t + .1) ** 1.5), 'chh', R=D @ rot('z', 76), new=i == 0)
    e = lambda r, d=0.: k(-23.4 - d, 48.6 + d * .25); c.hull(e(0), drum(1.8, 27.4 * m, 34), 'cha', R=D @ rot('z', 76)); c.hull(e(0, 2), drum(.7, 23 * m, 34), 'chi', R=D @ rot('z', 76))
    c.blob(k(27, 36), (6.6, 6.6, 6.6), 'chb'); [c.tube(bezier([k(30, 36, z), k(39, 40, z), k(42, 30 + 4 * z / 3, z), k(49, 34, z)], 7), [1.4], m_) for z, m_ in ((-3, 'cha'), (3, 'chb'))]
    # what flies out of it
    r = np.random.default_rng(6); b_ = p['blow']
    for i in range(9): x, y, z = -32 - r.uniform(2, 30) * b_, 48 + r.uniform(-22, 26) * (.5 + b_), r.uniform(-8, 12); c.hull(k(x, y, z), slab(2, 2, .6, .1), ('cha', 'chb', 'chs')[i % 3], R=D @ rot('z', r.uniform(0, 90))) if b_ > .2 else None
    h = lambda x, y: k(9 + x, 45 + y, 15.4 - .52 * x); look(c, h, p, -3, 4, 3, 7, 0); [c.blob(h(x, -2), (2.6, 2, .8), 'chb') for x in (-11, 5)]; H_ = []
    for s, e_ in ((-1, p['la']), (1, p['ra'])): b = g(e_[0], e_[1] + p['hop'], 20); ends(c, k(8 * s + 6, 34, 10), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(14, 72, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-12, la=(-14, 56), eyes='fierce', pos=(8, 0, 0), blow=0.), dict(lean=12, la=(-46, 40), eyes='fierce', pos=(-12, 0, 0), step=1., blow=1.), dict(lean=-18, la=(-20, 74), ra=(34, 72), hop=7., eyes='wide', blow=.1), dict(lean=16, hop=5., la=(-44, 26), ra=(28, 66), eyes='shut', pos=(-14, 0, 0), step=1., blow=1.5), dict(lean=-12, eyes='shut', blow=.2), (dict(la=(-14, 36), ra=(12, 36), eyes='shut'), dict(la=(-6, 40), ra=(6, 40), eyes='glad')), dict(lean=-8, squash=.84, eyes='shut', la=(-28, 12), ra=(34, 12), blow=0.), lambda t: dict(blow=.4 + .25 * s(t)))
