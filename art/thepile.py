"""The Pile: a mountain of moments with many small doors. It interrupts itself, and then it is hurt."""
from smallstuff import *

W, H, OX, OY = SIZE = (276, 212, 146, 12)
MATS = STOVE | {'pia': (R('4c5c9c', '7c90cc', 'b8c8ec', 'f0f4ff'), .4, .02), 'pib': (R('8c5c74', 'c88ca0', 'f0c0c8', 'fff0ec'), .4, .02), 'pic': (R('3c7c7c', '68b4ac', 'ace0d0', 'ecfff4'), .4, .02), 'pid': (R('a07430', 'dcb058', 'fce09c', 'fffbe0'), .4, .02), 'dra': (R('54301c', '94582c', 'd08c48', 'f4c484'), .1, .06), 'drb': (R('1c4c44', '2c7c68', '64b494', 'b8e8cc'), .1, .04), 'drc': (R('3c2c64', '6c549c', 'a48ccc', 'dcccf0'), .1, .04), 'dri': (R('f8b050', 'fce090', 'fff8d0', 'ffffff'), .0, .0)}
REST = BASE | dict(lean=0, la=(-70, 48), ra=(68, 48), step=0., open_=0., wob=0., bow=0.)
HEAP = [(-48, 20, 6, 21, 0), (-18, 17, 16, 19, 1), (16, 18, 16, 20, 2), (47, 20, 6, 21, 3), (-34, 46, 4, 21, 3), (0, 48, 6, 24, 0), (34, 46, 4, 20, 1), (-19, 74, 0, 18, 2), (17, 73, 0, 18, 3), (-1, 95, -2, 15, 1), (-60, 34, -4, 12, 2), (61, 36, -4, 12, 0)]
DOORS = [(0, 'dra', 0), (1, 'drb', 1), (2, 'drc', 2), (3, 'drb', 3), (4, 'drc', 4), (6, 'dra', 5), (7, 'dra', 6), (8, 'drb', 7), (9, 'drc', 8)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-6); D = T @ rot('z', p['lean']); q = p['squash']; ph = 6.283 * p['phase']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x + p['wob'] * 5 * np.sin(y / 15), y * q, z], float)
    for i in range(6): x = -45 + 18 * i; b = g(x + 6 * p['step'] * (-1) ** i, 2.6 + p['hop'] * .5, 16 - 5 * (i % 2)); c.blob(b, (7, 3.4, 5), ('dra', 'drb', 'drc')[i % 3])
    for i, (x, y, z, r, m) in enumerate(HEAP): c.blob(k(x, y + 5 + .8 * np.sin(ph + i * 1.7), z), (r, r * .94 * q, r * .8), ('pia', 'pib', 'pic', 'pid')[m])
    # each door belongs to one moment, and some stand open
    for i, m, j in DOORS:
        x, y, z, r, _ = HEAP[i]; o = k(x, y + 4 + .8 * np.sin(ph + i * 1.7), z + r * .80 + .4); w, h_ = r * .34, r * .50; A = D @ rot('z', 8 * np.sin(i * 2.4)); on = (p['open_'] * 9 > j) or p['open_'] < 0 and j % 2; c.hull(o, slab(w + 1.6, h_ + 1.6, 1., .3), 'inkn', R=A)
        if on: c.hull(o + A @ np.array([0, 0, 1.2]), slab(w, h_, .5, .1), 'dri', R=A); c.hull(o + A @ np.array([w * 1.7, 0, 2.4]), slab(w * .7, h_, .8, .1), m, R=A @ rot('y', 40))
        else: c.hull(o + A @ np.array([0, 0, 1.2]), slab(w, h_, 1., .2), m, R=A); c.blob(o + A @ np.array([-w * .55, -.5, 2.8]), 1.1, 'goldn')
    h = lambda x, y: k(-2 + x, 55 + y, 26.4 - .012 * x * x); [c.blob(h(9 * s, 3), (7.4, 8, 2.4), 'whitew') for s in (-1, 1)]; e = p['eyes']
    for s in (-1, 1):
        u = h(9 * s, 3) + D @ np.array([-1.4 + (2.6 * np.sin(ph) if e == 'open' else 0), -.6, 3.])
        if e in ('shut', 'glad'): c.blob(h(9 * s, 3) + D @ np.array([0, 0, .8]), (7.8, 8.4, 2.4), 'pia'); c.tube([h(9 * s + v, 3 + (1.8 if e == 'glad' else -1.8) * (1 - (v / 5.4) ** 2)) + D @ np.array([0, 0, 3.6]) for v in np.linspace(-5.4, 5.4, 6)], [1.2], 'inkn')
        else: r = 2.6 if e == 'wide' else 3.6; c.blob(u, (r, r * 1.15, 1.2), 'inkn'); c.blob(u + D @ np.array([-1, 1.4, 1.1]), 1., 'whitew')
        if e == 'fierce': c.tube([h(9 * s - 6 * s, 8.6) + D @ np.array([0, 0, 4.]), h(9 * s + 7 * s, 13) + D @ np.array([0, 0, 3.])], [2.2, 1.6], 'inkn')
    lips(c, lambda x, y: h(x, y) + D @ np.array([0, 0, 1.4]), p, 0, -10, 5, .03); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0], a[1] + p['hop'], 24); ends(c, k(48 * s, 40, 8), b, 'pib' if s < 0 else 'pic', (3.8, 3.4, 3.2), 'whitew', 5.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(30, 100, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """opens: one door after the other. trips: two of its moves bump into each other. asks: who is talking? after: no, please, after you."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-7, la=(-48, 74), eyes='fierce', pos=(9, 0, 0)), dict(lean=11, la=(-86, 48), eyes='fierce', pos=(-15, 0, 0), step=1., open_=-1.), dict(la=(-64, 100), ra=(62, 100), hop=7., eyes='wide', mouth=1., open_=.6), dict(lean=15, hop=6., la=(-80, 32), ra=(46, 90), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., open_=1.), dict(lean=-8, eyes='shut', wob=1.), (dict(la=(-32, 46), ra=(24, 46), eyes='shut'), dict(la=(-20, 50), ra=(12, 50), eyes='glad')), dict(lean=-4, squash=.80, eyes='shut', la=(-62, 14), ra=(60, 14)), lambda t: dict(wob=.3 * s(t)))
    F['opens'] = [P(open_=o, eyes='wide') for o in (.25, .5, .75, 1.)]; F['trips'] = [P(wob=w, eyes='wide', la=(-60, 76), ra=(60, 34)) for w in (1.4, -1.4)]; F['asks'] = [P(eyes='wide', mouth=.4, la=(-66, 74), open_=-1.)]; F['after'] = [P(eyes='glad', la=(-78, 40), lean=l) for l in (3, 7)]; return F
