"""Bunting: a string of pennants that has tied itself into a knot. It is looking forward to the party so much."""
from smallstuff import *

W, H, OX, OY = SIZE = (190, 160, 100, 12)
MATS = STOVE | {'bcrd': (R('8c5c34', 'd0a060', 'f4d898', 'fffae0'), .1, .06), 'bfa': (R('246c70', '3ca49c', '84dcc4', 'd8fcec'), .1, .02), 'bfb': (R('a87418', 'ecb83c', 'fce488', 'fffcd8'), .1, .02), 'bfc': (R('a44c70', 'e088a0', 'fcc4cc', 'fff0f0'), .1, .02), 'bfd': (R('3c5ca0', '6c98d8', 'b4d4f8', 'f0f8ff'), .1, .02)}
REST = BASE | dict(lean=0, la=(-32, 36), ra=(32, 36), step=0., tie=1., fly=0.)
F_ = ('bfa', 'bfb', 'bfc', 'bfd')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(9 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 6); c.tube([k(8 * s, 20), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.4), 'bfd')
    # the knot: loops of cord around a middle, and a pennant hangs from every loop
    c.blob(k(0, 40), (17, 17, 14), 'bcrd')
    for i, a in enumerate(np.linspace(0, np.pi, 6)[:-1]): c.tube([k(20 * np.cos(t) * np.cos(a) , 40 + 20 * np.sin(t), 17 * np.cos(t) * np.sin(a) + 2) for t in np.linspace(0, 6.283, 22)], [2.4], 'bcrd', new=True)
    def flag(at, a, m, z=0.): c.poly([at + D @ (rot('z', a) @ np.array(v, float)) for v in ((-6.4, 0, z), (6.4, 0, z), (0, -15, z))], m, normal=D @ np.array([0, 0, 1.])); c.tube([at + D @ (rot('z', a) @ np.array([x, 0, z + .4])) for x in (-6.6, 6.6)], [1.2], 'bcrd')
    for i, (x, y, z, a) in enumerate(((-21, 50, 8, -46), (20, 52, 8, 50), (-22, 32, 10, -14), (22, 32, 10, 16), (-10, 60, 6, -160), (9, 61, 6, 164))): flag(k(x * (1 + .1 * p['fly']), y, z), a * (1 + .3 * p['fly']), F_[i % 4])
    # the two loose ends trail behind
    for s in (-1, 1):
        P = bezier([k(12 * s, 24, -4), g(28 * s, 12 + 10 * p['fly'], -6), g(40 * s, 10 + 20 * p['fly'], -4), g(46 * s, 20 + 24 * p['fly'], -2)], 8); c.tube(P, [1.3], 'bcrd'); flag(P[4], 12 * s, F_[(1 + s) % 4]); flag(P[-1] - D @ np.array([4 * s, 0, 0]), 30 * s, F_[(3 + s) % 4])
    h = lambda x, y: k(-1 + x, 40 + y, 20.6); c.blob(k(0, 40, 9), (13.4, 12, 9.6), 'bcrd', new=True); look(c, h, p, 0, 2, 3, 7.4, .3); lips(c, h, p, 0, -5, 3.2); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 22); ends(c, k(15 * s, 38, 14), b, 'bcrd', (2.2, 2., 1.8), 'whitew', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 66, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-9, la=(-20, 56), eyes='fierce', pos=(8, 0, 0)), dict(lean=15, la=(-56, 42), eyes='fierce', pos=(-14, 0, 0), step=1., fly=.8), dict(la=(-36, 76), ra=(36, 76), hop=6., eyes='wide', fly=.6), dict(lean=20, hop=5., la=(-52, 28), ra=(24, 68), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., fly=1.), dict(lean=-10, eyes='shut', fly=.5), (dict(la=(-18, 38), ra=(10, 38), eyes='shut'), dict(la=(-11, 42), ra=(4, 42), eyes='glad')), dict(lean=-6, squash=.84, eyes='shut', la=(-34, 12), ra=(34, 12)), lambda t: dict(fly=.16 + .16 * s(t)))
