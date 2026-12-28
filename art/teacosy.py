"""Tea Cosy: a knitted cap for a teapot. Somebody looks out from under its rim, and whoever that is likes it warm."""
from inside import *

W, H, OX, OY = SIZE = (150, 110, 76, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, up=1., steam=0., pour=0., hop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.06, tip=-18); D = T @ rot('z', p['tilt'] + 26 * p['pour']); u = p['up']; o = g(0, 4 + p['hop']); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float)
    if u > .1: [c.blob(g(10 * s, 3 + p['hop'] * .6, 5), (6.4, 3.4, 7), 'china_', R=T) for s in (-1, 1)]
    # the pot below: a spout towards the heroes, a handle at the back
    c.blob(k(0, 15, 0), (22, 15, 20), 'china_', R=D); c.tube(bezier([k(-19, 13, 5), k(-31, 14, 6), k(-29, 28, 6), k(-38, 33, 7)], 11), [5.4, 4, 3], 'china_'); c.tube(bezier([k(20, 27, 0), k(39, 32, 0), k(37, 6, 0), k(20, 10, 0)], 13), [3], 'china_')
    c.blob(k(0, 14, 8), (17.6, 9.6, 13), 'hollow', R=D)                                                                                              # it is dark under there
    eye = p['eyes']; F_ = facing(c)
    if u > .1:
        for s in (-1, 1):
            q = k(7 * s, 14.4, 21)
            if eye in ('shut', 'glad'): [c.mark(q + F_ @ np.array([x, (1 - abs(x) * .4) * (1 if eye == 'glad' else -1) + j, 0]), hexc('fff0a8'), 12) for x in np.arange(-3, 3.1, .5) for j in (0, .7)]
            else: [c.mark(q + F_ @ np.array([x, y, 0]), hexc('241838') if np.hypot(x + .9, y) < 1.5 else hexc('fff4b8'), 12) for x in np.arange(-3.4, 3.5, .5) for y in np.arange(-3.6, 3.7, .5) if np.hypot(x / 3.4, y / 3.6) <= 1]
    # the cosy: ring after ring, with stripes, and a bobble that one could lift it by
    y0 = 4 + 17 * u; n = 0
    for i, y in enumerate(np.arange(y0, 51, 2.)): t = (y - y0) / (51 - y0); r = 26 * np.sqrt(max(.02, 1 - t ** 2.6)) + .4; c.hull(k(0, y, 0), drum(1.3, r, 28), ('mauve', 'mauve', 'linen_', 'mauve', 'mauve', 'mustard')[(i // 2) % 6], R=D, new=i % 4 == 0)
    zf = lambda x, y: 26.6 * np.sqrt(max(.02, 1 - min(1, (y - y0) / (51 - y0)) ** 2.6 - (x / 27) ** 2)) + .6; ribs(c, k, -20, 20, y0 + 3, 46, zf, 5)
    c.tube([k(27 * np.sin(a), y0 + 1.4 * np.sin(a * 8), 26 * np.cos(a)) for a in np.linspace(0, 6.283, 41)], [3], 'linen_'); c.blob(k(0, 56, 0), 7.4, 'mustard'); r = np.random.default_rng(2); [c.tube([k(0, 56, 0), k(8.8 * np.cos(a) , 56 + 8.8 * np.sin(a), r.uniform(0, 6))], [2, .8], 'mustard', new=False) for a in np.arange(0, 6.2, .45)]
    tip = k(-38, 33, 7)
    if p['steam'] > 0: [c.blob(tip + F_ @ np.array([-3 - 3 * i, 6 + 7 * i + 3 * np.sin(i * 2), 0]), (3 + 1.3 * i) * min(1, p['steam']), 'steamy') for i in range(4)]
    if p['pour'] > .5: c.tube(bezier([tip, tip + F_ @ np.array([-12, 0, 0]), tip + F_ @ np.array([-19, -32, 0])], 9), [2.4, 3], 'marm')
    if p['sleep'] >= 0: sleepy(c, k(16, 56, 6), p['sleep'])
    return f.finish(MATS, tip, tip, k(20, 20))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-9, steam=.6, pos=(6, 0, 0)), dict(lean=15, hop=5, pos=(-14, 0, 0), up=1.2), dict(up=1.5, steam=1., eyes='wide', squash=1.08, lean=-6), dict(pour=1., hop=12, pos=(-8, 0, 0), steam=1., up=1.3), dict(lean=-11, up=.5, eyes='shut'), (dict(up=1.5, eyes='glad'), dict(up=.8, eyes='glad')), dict(up=.0, squash=.84, tilt=3), lambda t: dict(up=1 + .10 * s(t), tilt=1.6 * s(t + .2), steam=.3 + .3 * s(t)))
    F['guard'] = [REST | dict(up=.55, squash=.95), REST | dict(up=.0, squash=.9)]; F['shield'] = [REST | dict(up=0., squash=.9, tilt=1.4 * (-1) ** i) for i in range(2)]; return F
