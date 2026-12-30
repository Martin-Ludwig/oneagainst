"""The Sponge: large, yellow and hurt. He has soaked up every remark since spring.

fat: 0 to 4, how much he has swallowed. twist: he wrings himself out, 0 to 1. drip: how much runs out of him."""
from smallstuff import *

W, H, OX, OY = SIZE = (244, 200, 126, 12)
MATS = STOVE | {'spy': (R('8c5c1c', 'cc9430', 'f4c44c', 'fce488', 'fffac8'), .03, .07), 'spd': (R('5c3814', '8c5c1c', 'b07c28'), .0, .05), 'scour': (R('143c34', '246450', '409470', '7cc89c'), .02, .10), 'wat': (R('3c64a4', '6ca0d4', 'b0dcf4', 'f0fcff'), 1., .02)}
REST = BASE | dict(lean=0, la=(-62, 34), ra=(58, 32), step=0., fat=0, twist=0., drip=.3, sad=1.)
HOLES = [(np.random.default_rng(6 + i).uniform(-.92, .92), np.random.default_rng(60 + i).uniform(-.94, .94), np.random.default_rng(600 + i).uniform(1.6, 4.6)) for i in range(40)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .86, tip=-8); D = T @ rot('z', p['lean']); u = p['fat'] / 4; w, h_, d = 35 + 13 * u, 56 + 4 * u, 15 + 13 * u; w *= 1 + .4 * (1 - p['squash']); tw = p['twist']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); st = p['step']
    for s in (-1, 1): b = g(18 * s + 8 * st * s, 4, 6); c.tube([k(17 * s, 18), b], [5.4], 'spy'); c.blob(b + T @ np.array([-3, 0, 1]), (10, 5, 7.4), 'tealw')
    n = 9 if tw > 0 else 1; o = 14 + h_
    for i in range(n):  # wrung out he is a rope of slices
        t = (i + .5) / n * 2 - 1; K = D @ rot('y', 74 * tw * t); m = 1 - .42 * tw * (1 - t * t); e = k(0, o + t * h_ * (1 if n > 1 else 0)); y_ = h_ / n * (1.25 if n > 1 else 1) * p['squash']
        c.hull(e, slab(w * m, y_, d * m, 5 if n == 1 else 2), 'spy', R=K, new=i == 0)
        if n > 1: c.hull(e + K @ np.array([0, 0, -d * m]), slab(w * m, y_, 4, 1), 'scour', R=K, new=i == 0)
    if n == 1:
        c.hull(k(0, o, -d), slab(w + .6, h_ * p['squash'], 4.4, 2), 'scour', R=D)
        for x, y, r in HOLES:
            q = np.array([x * (w - 4), y * (h_ - 5)])
            if np.hypot((q[0] + 5) / 25, (q[1] - 14) / 24) > 1 or r < 2.2: c.blob(k(q[0], o + q[1], d - .4), (r * (1 + .4 * u), r * .86, 1.4), 'spd', R=D)
        for i in range(5): y = o + (i - 2) * h_ * .36; c.blob(k(w - .4, y, 5 * np.sin(i * 2.4)), (1.2, 3 + i % 2, 3), 'spd', R=D)
    h = lambda x, y: k(-5 + x, o + 13 + y, d * (1 - .30 * tw) + 1.2); look(c, h, p, 0, 3, 3.6, 11, .4)
    if p['eyes'] not in ('fierce',): [c.tube([h(16.6 * s, 11), h(5.4 * s, 15.6)], [1.7, 1.3], 'spd') for s in (-1, 1)]
    m = p['mouth']; [c.mark(h(x, -10 + (-.05 * x * x + 2.2) * p['sad'] - v), INK, 12) for x in np.arange(-8, 8.1, .5) for v in np.arange(0, 1.4 + 6.4 * m * max(0, 1 - (x / 8) ** 2), .5)]; [c.blob(h(15 * s, -4), (3.4, 2.4, 1), 'headm', R=D) for s in (-1, 1)]
    r = np.random.default_rng(int(p['twist'] * 9) + 2)
    for i in range(int(4 + 22 * p['drip'])): x = r.uniform(-1, 1) * (w + 20 * p['drip']); y = r.uniform(6, 18 + 80 * p['drip']); z = d + r.uniform(4, 14); q = k(x, y, z); a = 1.4 + r.uniform(0, 1.8) * (.6 + p['drip']); c.blob(q, (a, a * 1.5, a), 'wat')
    c.blob(g(-4, .8, d + 6), (w * (.5 + .7 * p['drip']), 1.2, 14), 'wat'); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 22); ends(c, k((w - 2) * s * (1 - .2 * tw), o + 2, 4), b, 'spy', (5.4, 4.8, 4.6), 'whitew', 7.4); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(w, 2 * h_ + 26, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """fat_0 to fat_4: how thick he is. swallows: a blow goes in. wrings: everything comes out. light: afterwards, ten pounds lighter."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-40, 74), lean=-7, eyes='fierce', pos=(8, 0, 0)), dict(la=(-84, 52), lean=12, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.5), dict(la=(-54, 142), ra=(54, 140), eyes='shut', mouth=.8, fat=2), dict(la=(-84, 26), ra=(30, 70), lean=18, eyes='shut', mouth=1.1, pos=(-18, 0, 0), step=1., drip=.8), dict(lean=-9, eyes='shut', mouth=.4), (dict(la=(-26, 50), ra=(20, 50), eyes='shut', sad=-.6), dict(la=(-18, 54), ra=(13, 54), eyes='glad', sad=-1.)), dict(lean=-4, squash=.76, eyes='shut', la=(-60, 16), ra=(60, 14), drip=.6), lambda t: dict(drip=.3 + .1 * s(t)))
    for n in range(5): F[f'fat_{n}'] = [P(fat=n, squash=1 + .012 * s(i / 4), drip=.2 + .06 * n, la=(-62 - 3 * n, 34 + 5 * n), ra=(58 + 3 * n, 32 + 5 * n)) for i in range(4)]
    F['swallows'] = [P(fat=2, squash=.94, eyes='shut'), P(fat=3, squash=1.03, eyes='wide')]; F['wrings'] = [P(twist=t, la=(-46, 126), ra=(44, 22), eyes='shut', mouth=.4, drip=.5 + .5 * t, lean=j) for t, j in ((.5, 0), (.9, 2), (1., -2), (1., 2))]; F['talk'] = [P(mouth=.7), P()]; F['light'] = [P(sad=-1., eyes='glad', drip=0.), P(sad=-1., eyes='open', drip=0.)]; return F
