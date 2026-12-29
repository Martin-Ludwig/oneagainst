"""Casserole: a steaming pot with oven gloves for hands. It wants to be eaten, out of sympathy. Its lid is also its mouth."""
from whiteside import *

W, H, OX, OY = SIZE = (150, 128, 78, 12)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, lid=.16, la=(-34, 26), lb=(34, 26), steam=0.)


def glove(c, q, G, s, mat='mustard'):
    c.blob(q, (7.6, 8.4, 5), mat, R=G); c.blob(q + G @ np.array([-5.4 * s, 4, 2]), (3.4, 5.2, 3.2), mat, R=G @ rot('z', 34 * s), new=False); c.hull(q + G @ np.array([1.4 * s, -8, 0]), slab(5.6, 2.6, 4, 1), 'cream', R=G)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-14); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 6); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): c.blob(g(11 * s, 3, 6), (7, 3.4, 8), 'mustard', R=T)
    # an oval pot, blue enamel with a white rim, wider than it is high
    c.new(); [c.hull(k(0, y, 0), drum(2, np.interp(y, (0, 5, 22, 36), (23, 28, 31, 32)), 28), 'dishc', R=D @ np.diag([1, 1, .8]), new=False) for y in range(2, 37, 3)]; c.tube([k(33 * np.sin(a), 38, 26 * np.cos(a)) for a in np.linspace(0, 6.2832, 49)], [2.4], 'icing_')
    [c.tube([k(31 * s, 30, -3), k(40 * s, 31, -2), k(40 * s, 31, 6), k(31 * s, 30, 7)], [2.6], 'icing_') for s in (-1, 1)]
    # what is in it: a sauce, and peas
    L = p['lid']; c.hull(k(0, 37.4, 0), drum(1, 30, 28), 'spongec', R=D @ np.diag([1, 1, .8])); r = np.random.default_rng(3); [c.blob(k(26 * q * np.cos(a), 39.4 + (3 * L if i % 3 == 0 else 0), 21 * q * np.sin(a)), 3, 'leaf') for i, (q, a) in enumerate(zip(np.sqrt(r.uniform(.1, 1, 22)), r.uniform(0, 6.28, 22)))]
    # the lid tips backwards when it speaks
    B = D @ rot('z', -30 * L) @ rot('x', -14 * L); l0 = k(6 * L, 40 + 15 * L, -8 * L); m = lambda x, y, z=0.: l0 + B @ np.array([x, y, z], float); [c.hull(m(0, y, 0), drum(1.2, q, 28), 'dishc', R=B @ np.diag([1, 1, .8]), new=y == 1) for y, q in ((1, 32), (3, 30), (5, 26), (7, 19), (8.6, 11))]; c.hull(m(0, 12, 0), drum(1.6, 3.4, 12), 'icing_'); c.blob(m(0, 15.6, 0), (5.4, 3.6, 5), 'icing_', R=B)
    zf = lambda x, y: .8 * np.interp(y, (0, 5, 22, 36), (23, 28, 31, 32)) * np.sqrt(max(.02, 1 - (x / 34) ** 2)) + 1.4; e = p['eyes']; h = lambda x, y: k(x - 2, 22 + y, zf(x, 22)); mini(c, h, 0, 3, e if e != 'wide' else 'open', 1.2 if e not in ('fierce', 'glad') else 0, 2.1 if e != 'wide' else 2.7, 8)
    [c.mark(h(x, -7 + .07 * x * x - y), INK, 12) for x in np.arange(-4, 4.1, .5) for y in np.arange(0, .8 + 3.4 * p['mouth'], .5)]; [c.blob(k(s * 16 - 2, 17, zf(16, 17) - .4), (3.4, 2, 1), 'mauve', R=D) for s in (-1, 1)]
    for i in range(3): u = p['steam'] + i * .33; u -= np.floor(u); q = m(-10 + 10 * i, 14 + 26 * u, 6); c.blob(q + G @ np.array([3 * np.sin(6 * u + i), 0, 0]), (4.6 * (1 - .6 * u), 5.4 * (1 - .6 * u), 3), 'icing_', new=False)
    hands = []
    for a, s in ((p['la'], -1), (p['lb'], 1)): b = g(a[0], a[1], 18); limb(c, G, k(30 * s, 24, 4), b, [3.4, 3], 'cream', None, 0, (4 * s, -6, 4)); glove(c, b, G, s); hands.append(b)
    if p['sleep'] >= 0: sleepy(c, m(12, 18, 8), p['sleep'])
    return f.finish(MATS, hands[0], hands[0], hands[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(lean=-8, la=(-24, 58), lb=(38, 40), pos=(6, 0, 0), lid=.3), dict(lean=12, la=(-52, 32), lb=(20, 34), pos=(-14, 0, 0), lid=.7, mouth=1.), dict(lid=1., la=(-34, 62), lb=(36, 62), eyes='wide', squash=1.05, mouth=1.), dict(lean=17, la=(-54, 22), lb=(-30, 26), pos=(-18, 0, 0), lid=.9, mouth=1.), dict(lean=-12, lid=.8, eyes='shut', la=(-22, 40), lb=(38, 46)),
                (dict(la=(-24, 40), lb=(24, 40), eyes='glad'), dict(la=(-9, 40), lb=(9, 40), eyes='glad')), dict(eyes='shut', lid=.0, squash=.84, la=(-36, 12), lb=(36, 12)), lambda t: dict(tilt=1.4 * s(t), lid=.16 + .06 * s(2 * t), steam=t))
