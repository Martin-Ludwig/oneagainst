"""Footnote: a little star that always stands at the bottom. Two of its five points are its legs, and two are its fists."""
from threeships import *

W, H, OX, OY = SIZE = (150, 116, 78, 12)
MATS = SHIPS
# ua, ub: how far the left and the right point are raised, la, lb: how long they are, slip: how much of the small print it pulls behind
REST = BASE | dict(lean=0, big=0., ua=12., ub=12., la=1., lb=1., wide=1., spin=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.12, tip=-10); D = T @ rot('z', p['spin']); o = g(0, 28 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    P = lambda a, r, z=0.: h(r * np.cos(np.radians(a)), r * np.sin(np.radians(a)), z); X = [(90, 24, 1.), (18 + p['ub'] - 12, 23 * p['lb'], 1.), (162 - p['ua'] + 12, 23 * p['la'], 1.)]
    if b:                                                                    # the longest one pulls its whole text behind it
        L = bezier([h(2, 2, -9), h(20, -6, -12), g(28, 44, -8), g(38, -8, -4), g(50, 24, 0), g(64, 7, 4)], 21)
        c.new()
        for q, r in zip(L, L[1:]): u = T @ np.array([-1.5, 7.5, 0]); c.poly([q - u, q + u, r + u, r - u], 'page', new=False)
        for y in (4, 1, -2, -5): [c.mark(lerp(q, r, t) + T @ np.array([0, y, 0.]), -2, 4) for i, (q, r) in enumerate(zip(L[6:-2], L[7:])) if (i * 5 + int(y)) % 7 for t in np.linspace(0, 1, 6)]
    c.new()
    for a, r, k in X: c.tube([P(a, 5), P(a, r * .62), P(a, r)], [10.4, 7.2, 3.4], 'pencil', new=False)
    c.blob(h(0, 0, 0), (13, 13, 9.4), 'pencil', R=D, new=False)
    for s in (-1, 1):                                                        # the lower points stand on the ground, in shoes of ink
        a = h(5 * s, -8, 0); ft = f.o * (1, 0, 1) + T @ np.array([11.5 * s * p['wide'], 3 + max(p['hop'], 0) * .8, 3.]) + np.array([0, f.o[1] * .8, 0]); c.tube([a, lerp(a, ft, .5) + T @ np.array([1.5 * s, 0, 0]), ft], [7.4, 5.4, 3.8], 'pencil', new=False); c.blob(ft + T @ np.array([-1.4, -.6, 2]), (5.6, 3.2, 5), 'ink', R=T)
    for a, r, k in X + [(-122, 15, 1), (-58, 15, 1)]:                        # a star out of a printer's case: a ridge runs from the middle to every point
        [c.mark(P(a, q, 9), 1, 6) for q in np.arange(13, r - 1, .6)]; [c.mark(P(a + 36, q, 8), -1, 5) for q in np.arange(9, 13, .6)]
    e = lambda x, y: h(x - 1, y + 2, 10); eyes(c, e, 5, p['eyes']); smile(c, lambda x, y: e(x, y - 7), p['mouth'], 2.4)
    if b: specs(c, e(0, 0) + D[:, 2], D, 4.4, 5, .7)
    if p['sleep'] >= 0: sleepy(c, h(9, 18, 4), p['sleep'])
    tip = P(162 - p['ua'] + 12, 24 * p['la']); return f.finish(MATS, tip, tip, P(18 + p['ub'] - 12, 24 * p['lb']))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-7, 0, 0), spin=-14, ua=26, la=.85, eyes='fierce'), dict(pos=(13, 0, 0), spin=14, ua=2, la=1.55, wide=1.3, eyes='fierce', mouth=1.), dict(pos=(-8, 9, 0), hop=5, spin=-20, ua=26, ub=26, eyes='fierce', wide=.7), dict(pos=(15, 0, 0), spin=26, ua=8, la=1.6, wide=1.4, eyes='fierce', mouth=1.),
        dict(pos=(-9, 3, 0), spin=-16, ua=28, ub=28, eyes='shut', mouth=1.), (dict(ua=30, ub=30, eyes='glad'), dict(ua=40, ub=40, la=1.1, lb=1.1, eyes='glad')), dict(hop=-7, squash=.86, wide=1.5, ua=-22, ub=-22, spin=8, eyes='shut'), lambda t: dict(hop=1.4 * abs(s(t)), ua=12 + 6 * s(t), ub=12 - 6 * s(t)),
        dict(look=[dict(spin=6, ua=50, ub=0, eyes='wide')] * 2))
