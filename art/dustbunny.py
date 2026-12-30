"""Dust Bunny: a hare made of dust. It runs away, and it gets bigger on the way.

size: 1, up to 1.5 when it has rolled over the wool for a while."""
from smallstuff import *

W, H, OX, OY = SIZE = (184, 152, 98, 12)
DUST = {'dusty': (R('383454', '5c5678', '867ea2', 'b0a8c6', 'dcd4ec'), .05, .10), 'dustd': (R('282444', '403a5c', '5c5478', '847c9c'), .05, .10), 'dustl': (R('746c90', 'a49cbc', 'd0c8e0', 'f4f0fc'), .05, .08)}
MATS = STOVE | DUST
REST = BASE | dict(lean=0, la=(-32, 30), ra=(28, 30), step=0., hop=0., size=1., ear=0., feet=0.)


def fuzz(c, o, F, r, mat, n=26, l=6., seed=1, w=1.7):
    """Tufts that stick out all round: o the middle, r three half axes."""
    q = np.random.default_rng(seed); r = np.array(r, float)
    for i in range(n): a = 6.283 * (i + q.uniform(-.3, .3)) / n; z = q.uniform(-.2, .75); u = np.sqrt(1 - z * z); d = np.array([u * np.cos(a), u * np.sin(a), z]); b = np.array([-d[1], d[0], 0]) * q.uniform(-.8, .8); c.tube([o + F @ (d * r * .9), o + F @ (d * (r + l * .6) + b * l * .3), o + F @ (d * (r + l) + b * l * .8)], [w * 1.7, w, .5], mat, new=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q, z_ = p['squash'], p['size']; o = g(3, (27 * z_ + p['hop'])); k = lambda x, y, z=0.: o + D @ np.array([x * z_, y * q * z_, z * z_], float)
    c.blob(k(24, -8, -4), (9 * z_, 8 * z_, 8 * z_), 'dustl'); fuzz(c, k(24, -8, -4), D, (8 * z_, 7 * z_, 7 * z_), 'dustl', 10, 4, 5)
    c.blob(o, (24 * z_, 22 * z_ * q, 20 * z_), 'dusty', R=D); fuzz(c, o, D, (24 * z_, 22 * z_ * q, 20 * z_), 'dusty', 30, 6 * z_, 2); c.blob(k(-7, -5, 13), (12 * z_, 12 * z_ * q, 7 * z_), 'dustl', R=D)
    for s in (-1, 1): b = g((13 * s + 3) * z_ + 8 * p['step'] * s, 4 + p['hop'] * .7 + 3 * p['feet'] * s, 8); c.blob(b + T @ np.array([-5, 0, 0]), (12, 5, 7), 'dustl')
    n = D @ rot('z', p['nod']); m = k(-9, 25, 4); v = lambda x, y, z=0.: m + n @ np.array([x * z_, y * z_, z * z_], float); e = p['ear']
    for s in (-1, 1): L = [v(6 * s, 10, -2), v((9 + 2 * e) * s + 2 + 5 * e, 28 - 4 * e, -3), v((11 + 4 * e) * s + 5 + 16 * e, 44 - 14 * e, -4)]; c.tube(L, [5.4 * z_, 6.6 * z_, 3 * z_], 'dusty', new=s < 0); c.tube([a + n @ np.array([-1, 0, 4.6 * z_]) for a in L], [2 * z_, 3 * z_, 1 * z_], 'dustl')
    c.blob(m, (17 * z_, 15 * z_, 15 * z_), 'dusty', R=n); fuzz(c, m, n, (16 * z_, 14 * z_, 14 * z_), 'dusty', 16, 4 * z_, 3); h = lambda x, y: v(-4 + x / z_, y / z_, 14.6 - .03 * (x / z_) ** 2 - .02 * (y / z_) ** 2)
    look(c, h, p, 0, 2 * z_, 3 * z_, 6.6 * z_, .7); c.blob(h(0, -3 * z_), (2.4, 1.8, 1.6), 'headm'); lips(c, h, p, 0, -6.4 * z_, 2.6); [c.tube([h(7 * s, -4 * z_), h(17 * s, (-3 - 3 * j) * z_) + n @ np.array([0, 0, 3.])], [.7], 'dustd') for s in (-1, 1) for j in (0, 1)]; H_ = []
    # a crumb and a thread that came along
    c.blob(k(15, 13, 13), 2.8, 'mustw'); c.tube([k(4, -12, 19), k(12, -7, 19), k(16, -14, 16)], [1], 'tealw')
    for s, w in ((-1, p['la']), (1, p['ra'])): b = g(w[0] * (.5 + .5 * z_), w[1] * z_ + p['hop'], 16); ends(c, k(16 * s, 6, 10), b, 'dusty', (4.4, 4, 3.6), 'dustl', 5.4); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(26, 44, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """runs: away, and it gets bigger from step to step."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-22, 46), eyes='fierce', pos=(9, 0, 0), ear=.7), dict(lean=14, la=(-56, 34), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, hop=5., ear=1.), dict(la=(-34, 66), ra=(30, 64), eyes='fierce', mouth=.7, size=1.22), dict(lean=17, la=(-50, 22), ra=(16, 50), eyes='shut', mouth=.9, pos=(-16, 0, 0), step=1., size=1.34, hop=5., ear=1.), dict(lean=-12, eyes='shut', ear=.8), (dict(la=(-17, 38), ra=(12, 38), eyes='shut'), dict(la=(-12, 42), ra=(6, 42), eyes='glad')), dict(lean=-5, squash=.80, eyes='shut', la=(-34, 10), ra=(30, 10), ear=1.3), lambda t: dict(ear=.12 * s(t)))
    F['runs'] = [REST | dict(yaw=40, size=1 + .12 * i, hop=(0, 9, 4, 9)[i], feet=(-1, 0, 1, 0)[i], step=(1., .2, 1., .2)[i], ear=1., eyes='wide') for i in range(4)]; return F
