"""Leftover Minute: a small glowing moment on two legs. It is looking for whoever it belongs to."""
from smallstuff import *

W, H, OX, OY = SIZE = (164, 138, 88, 12)
MATS = STOVE | {'mrim': (R('c87c2c', 'f8bc50', 'fce494', 'fffcd8'), .4, .0), 'min_': (R('fcd890', 'fff0bc', 'fffbe4', 'ffffff'), .1, .0), 'mpot': (R('3c4c74', '6478a8', 'a4b8dc'), .3, .0), 'mstv': (R('7c4430', 'b86c44', 'e8a470'), .1, .0), 'mst': (R('d8b8a4', 'fce8dc', 'ffffff'), .0, .0)}
REST = BASE | dict(lean=0, la=(-30, 32), ra=(30, 32), step=0., glow_=0., turn_=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; r = 24 + 2 * p['glow_']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, 36 + (y - 36) * q, z], float)
    for s in (-1, 1): b = g(8 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 6); c.tube([k(7 * s, 15), b], [2.6], 'mrim'); c.blob(b + T @ np.array([-3, 0, 1]), (7.4, 4, 5.2), 'mstv')
    c.blob(k(0, 36), (r + 2.6, (r + 2.6) * q, 17), 'mrim'); c.blob(k(0, 36, 3), (r, r * q, 16.4), 'min_')
    # what it remembers: a pot on a stove in a kitchen, and somebody hums
    z = lambda x, y, e=0.: k(x, 36 + y, 19.6 - .013 * (x * x + y * y) + e); c.hull(z(7, -14, 1), slab(6.4, 3.4, 1.4, .5), 'mstv', R=D); c.hull(z(7, -8.4, 1.4), slab(4.8, 2.6, 1.2, .8), 'mpot', R=D); [c.blob(z(7 + 2.4 * np.sin(i * 1.7 + 6.28 * p['phase']), -3 + 3.6 * i, 1), 1.5 - .2 * i, 'mst') for i in range(3)]
    [c.tube([z(-13, -12 + 0, 1), z(-13, -5, 1), z(-9, -4, 1)], [.7], 'inkn'), c.blob(z(-14.4, -12, 1), (1.8, 1.4, 1), 'inkn')]
    for i in range(6): a = i * 1.047 + .5 + .3 * np.sin(6.28 * p['phase']); d = r + 7 + 3 * p['glow_']; c.tube([k(d * np.cos(a), 36 + d * np.sin(a), 2), k((d + 4 + 3 * p['glow_']) * np.cos(a), 36 + (d + 4 + 3 * p['glow_']) * np.sin(a), 2)], [1.2], 'mrim') if np.sin(a) > -.6 else None
    h = lambda x, y: k(-2 + x, 40 + y, 20.4 - .012 * x * x); look(c, h, p, 0, 4, 3.2, 8, .6); lips(c, h, p, -1, -4, 2.8, .04); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 20); ends(c, k(22 * s, 32, 5), b, 'mrim', (2.4, 2.2, 2.), 'min_', 4.4); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(16, 62, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """asks: do I belong to you?"""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-18, 52), eyes='fierce', pos=(8, 0, 0)), dict(lean=15, la=(-52, 38), eyes='fierce', pos=(-14, 0, 0), step=1., glow_=.8), dict(la=(-34, 70), ra=(34, 70), hop=7., eyes='wide', glow_=1.), dict(lean=18, hop=6., la=(-50, 26), ra=(24, 64), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., glow_=1.6), dict(lean=-10, eyes='shut', glow_=-.6), (dict(la=(-16, 34), ra=(10, 34), eyes='shut'), dict(la=(-9, 38), ra=(4, 38), eyes='glad')), dict(lean=-6, squash=.84, eyes='shut', la=(-32, 12), ra=(32, 12), glow_=-1.), lambda t: dict(glow_=.4 * s(t))); F['asks'] = [REST | dict(la=(-34, 48), eyes='wide', mouth=m) for m in (.4, 0.)]; return F
