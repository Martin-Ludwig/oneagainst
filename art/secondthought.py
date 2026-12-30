"""Second Thought: a small thought bubble on legs. It always arrives right after the first one."""
from smallstuff import *

W, H, OX, OY = SIZE = (186, 142, 98, 12)
MATS = STOVE | {'thou': (R('8c94c4', 'c0c8e8', 'ecf0fc', 'ffffff', 'ffffff'), .1, .03)}
REST = BASE | dict(lean=0, la=(-38, 38), ra=(36, 38), step=0., hop=0., dots=0., big=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; K = p['big']; o = g(0, 14 + p['hop'] + 27 * q * K); k = lambda x, y, z=0.: o + D @ (np.array([x, y * q, z], float) * K)
    for s in (-1, 1): b = g(11 * s + 9 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(10 * s, -20), b], [2.8], 'navyw'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.2), 'tealw')
    for i, (x, y, r) in enumerate(((0, 0, 24), (-19, -4, 15), (19, -4, 15), (-13, 13, 15), (11, 15, 16), (-9, -13, 14), (12, -13, 14))): c.blob(k(x, y, 0 if i else 2), (r * K, r * .94 * q * K, r * .78 * K), 'thou', R=D, new=i == 0)
    for x, y, r in ((31, -20, 5), (39, -27, 3.2)): c.blob(k(x, y + 2 * np.sin(p['dots'] * 6.283)), r, 'thou')
    h = lambda x, y: k(-5 + x, 2 + y, 20 - .02 * x * x); look(c, h, p, 0, 1, 3, 7, .6); lips(c, h, p, 0, -7, 2.6); [c.blob(k(-4 + 7 * i, 20 + 2 * np.sin(p['dots'] * 6.283 - i * 1.4), 13), 1.9, 'navyw') for i in (-1, 0, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(26 * s, -5, 5), b, 'navyw', (2.8, 2.6, 2.4), 'thou', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(28, 30, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-8, la=(-26, 56), eyes='fierce', pos=(10, 0, 0)), dict(lean=14, la=(-60, 44), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-40, 80), ra=(40, 80), hop=5., eyes='wide', mouth=.8, big=1.14), dict(lean=15, hop=4., la=(-58, 30), ra=(20, 62), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., big=1.1), dict(lean=-12, eyes='shut', big=.94), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-11, 44), ra=(4, 44), eyes='glad')), dict(squash=.80, eyes='shut', la=(-36, 12), ra=(34, 12)), lambda t: dict(dots=t, hop=1 + s(t)))
