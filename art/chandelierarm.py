"""Chandelier Arm: it has left the chandelier and taken two candles along. It lights up nobody but itself."""
from nest import *

W, H, OX, OY = SIZE = (170, 146, 92, 12)
MATS = NEST | {'wax': (R('a89098', 'dccccc', 'fcf4e4', 'ffffff'), .2, .03), 'flame': (R('f09030', 'fcc850', 'fff0a0', 'ffffff'), 'glow'), 'drop_': (R('4c7ca8', '88bcdc', 'c8ecf8', 'ffffff'), 1.5, -.05)}
REST = BASE | dict(lean=0, reach=0., lift=0., lit=1., hop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); o = g(6, 10 * p['hop']); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); r, l = p['reach'], p['lift']
    c.hull(k(0, 4), drum(4, 17, 24, 13), 'goldn', R=D); c.hull(k(0, 9), drum(1.4, 13.4, 24), 'golds', R=D); c.tube([k(0, 9), k(2, 20), k(0, 30)], [5, 4, 5], 'goldn')
    c.blob(k(0, 40), (15, 14, 14), 'goldn'); c.hull(k(0, 54), drum(2, 6, 16, 4), 'golds', R=D); c.tube([k(0, 55), k(3, 66), k(12, 66), k(13, 57), k(7, 55)], [2.4, 2.4, 2], 'goldn')
    H_ = []
    for s, (x, y) in ((1, (33, 60 + 8 * l)), (-1, (-38 - 20 * r, 62 + 26 * l - 14 * abs(r)))):
        a, e = k(12 * s, 40, 4 if s < 0 else -4), k(x, y, 6 if s < 0 else -6); m = lerp(a, e, .55) + D @ np.array([4 * s, -20, 2]); c.tube(bezier([a, m, e], 12), [4.6, 3.6, 3.2], 'goldn'); w = lerp(a, m, .7); c.tube([w, w + D @ np.array([2 * s, 9, 0]), w + D @ np.array([-4 * s, 10, 0]), w + D @ np.array([-4 * s, 5, 0])], [2, 1.4], 'goldn')
        Q = D @ rot('z', 26 * r if s < 0 else -4 * l); u = lambda *v: e + Q @ np.array(v, float); c.hull(u(0, 2, 0), drum(1.8, 9.6, 20, 7), 'goldn', R=Q); c.hull(u(0, 6, 0), drum(3, 5.4, 16), 'golds', R=Q); c.tube([u(0, 8, 0), u(0, 25, 0)], [4.4], 'wax'); c.tube([u(3, 24, 3), u(4, 16, 4)], [1.6, 2.2], 'wax'); H_.append(u(0, 30, 0))
        if p['lit'] > .1: v = p['lit']; c.blob(u(0, 32, 0), (4.4 * v, 8 * v, 4.4 * v), 'flame'); c.tube([u(0, 34, 0), u(-1.6, 45 * (.6 + .4 * v), 0)], [3 * v, .6], 'flame')
        [(c.tube([u(d, 1, 6), u(d, -4, 6)], [.6], 'golds'), c.blob(u(d, -8, 6), (2.2, 4, 2.2), 'drop_')) for d in (-6, 6)]
    h = lambda x, y: k(-4 + x, 41 + y, 14.2 - .035 * x * x); look(c, h, p, 0, 1, 2.2, 6., 0); lips(c, h, p, 0, -6, 3., .06)
    if p['sleep'] >= 0: sleepy(c, k(14, 72, 4), p['sleep'])
    return f.finish(MATS, H_[1], H_[0], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(reach=-.4, lift=.4, eyes='fierce', lean=-7, pos=(6, 0, 0)), dict(reach=.7, lift=-.2, eyes='fierce', lean=11, pos=(-18, 0, 0), hop=.4), dict(reach=-.5, lift=1., eyes='fierce', lean=-10, lit=1.4), dict(reach=1.1, lift=-.5, eyes='fierce', lean=15, lit=1.5, mouth=1., pos=(-26, 0, 0)), dict(reach=-.5, lift=-.3, lean=-11, eyes='shut', lit=.5), (dict(lift=.5, eyes='shut'), dict(lift=.9, eyes='glad', mouth=.5, hop=.5)), dict(lift=-1., reach=.2, squash=.86, eyes='shut', lit=0.), lambda t: dict(lift=.12 * s(t), lit=1 + .1 * s(2 * t)))
