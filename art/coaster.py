"""Coaster: it lies down for anybody. It has got a ring from every glass that it has ever carried, and it is proud of each of them."""
from threeships import *

W, H, OX, OY = SIZE = (152, 112, 78, 12)
MATS = SHIPS
REST = BASE | dict(lean=0, big=0., tilt=0., lie=0., la=(-29, 24), lb=(29, 24), glass=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.12, tip=-18); l = p['lie']; D = T @ rot('z', p['tilt']) @ rot('x', -74 * l); r = 21; o = g(0, (r + 6) * (1 - l) + 5 * l + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    if l < .6: [(c.tube([h(8 * s, -r + 3), g(9 * s, 3, 1)], [2], 'cork'), c.blob(g(9 * s - 1.4, 2.6, 3), (5, 2.8, 4.6), 'grape', R=T)) for s in (-1, 1)]
    if b:                                                                     # the cleanest one lies on a doily of its own
        for a in np.arange(0, 6.283, .3927): c.hull(h((r + 4) * np.cos(a), (r + 4) * np.sin(a), -2), coin(1, 6, 14), 'china', R=D)
    c.hull(h(0, 0), coin(3.4, r, 36), 'maple', R=D); c.hull(h(0, 0, 3), coin(1.2, r - 3, 36), 'cork', R=D); n = np.random.default_rng(4)
    for _ in range(70): a, q = n.uniform(0, 6.283), (r - 4) * np.sqrt(n.random()); [c.mark(h(q * np.cos(a) + x, q * np.sin(a), 5), (-1.3, 1.1)[_ % 2], 2) for x in (0, .7)]
    if not b:                                                                 # rings of glasses, none of them quite closed
        for x, y, q, a0 in ((3, 3, 12, .4), (-5, -4, 10, 2.6)): [c.mark(h(x + q * np.cos(a), y + q * np.sin(a), 5), -2.2, 2) for a in np.arange(a0, a0 + 5.2, .05) if np.hypot(x + q * np.cos(a), y + q * np.sin(a)) < r - 3.4]
    else: [c.mark(h(-9 + x + t, 9 + y - t, 5), WHITE, 5) for t in np.arange(0, 5, .5) for x in (0, 3) for y in (0,)]
    e = lambda x, y: h(x - 2, 2 + y, 5.4); eyes(c, e, 6, p['eyes']); smile(c, lambda x, y: e(x, y - 6), p['mouth'], 2.8)
    H_ = [mitten(c, g, q, a, (0, -5, 6), (2., 1.8), 'cork', 'creamp', T, .9) for q, a in (((*p['la'], 11), (-r * .9, (r + 5) * (1 - l) + 5 * l + p['hop'], 2)), ((*p['lb'], 9), (r * .9, (r + 5) * (1 - l) + 5 * l + p['hop'], 2)))]
    if p['glass'] > .5:                                                       # with a glass on it nobody can be angry with it
        q = o + T @ np.array([0, 4., 0]); c.hull(q + (0, 1, 0), drum(1, 7, 20), 'crystal'); c.tube([q + (0, 1, 0), q + (0, 14, 0)], [1.3], 'crystal'); c.hull(q + (0, 22, 0), drum(8, 9, 24, 5), 'crystal'); c.hull(q + (0, 29, 0), drum(1, 8.6, 24), 'wine')
    if p['sleep'] >= 0: sleepy(c, o + T @ np.array([14, 20, 4.]), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-6, 0, 0), tilt=-24, la=(-24, 42), eyes='fierce'), dict(pos=(13, 0, 0), tilt=40, la=(-42, 22), lb=(22, 40), eyes='fierce', mouth=1.), dict(pos=(-9, 0, 0), hop=12, tilt=-50, la=(-24, 52), lb=(24, 52), eyes='fierce'), dict(pos=(18, 0, 0), tilt=120, hop=2, la=(-40, 14), lb=(30, 44), eyes='fierce', mouth=1.),
        dict(pos=(-9, 2, 0), tilt=-18, la=(-34, 42), lb=(34, 42), eyes='shut', mouth=1.), (dict(la=(-14, 38), lb=(14, 38), eyes='glad'), dict(la=(-5, 40), lb=(5, 40), eyes='glad')), dict(lie=1., la=(-34, 5), lb=(34, 5), eyes='shut'), lambda t: dict(tilt=5 * s(t), la=(-29, 24 + 1.5 * s(t)), lb=(29, 24 - 1.5 * s(t))))
    return guarded(F, REST, dict(lie=.8, glass=1., la=(-34, 8), lb=(34, 8), eyes='glad'), dict(tilt=4.))
