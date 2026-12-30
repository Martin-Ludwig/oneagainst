"""Loose Spring: a coil on two feet. It trembles, because it has waited so long for somebody to look at it.

long: how far it is pulled out, 1 at rest. bend: to the left (heroes) with positive numbers."""
from smallstuff import *

W, H, OX, OY = SIZE = (232, 176, 130, 12)
MATS = STOVE | {'coil': (R('2c3454', '5c6c94', '9cb0d0', 'dce8f8', 'ffffff'), 1.3, .02)}
REST = BASE | dict(lean=0, la=(-34, 44), ra=(30, 44), step=0., hop=0., long=1., bend=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); h_ = 58 * p['long'] * p['squash']; B = np.radians(p['bend'] + p['lean']); y0 = 12 + p['hop']
    def axis(t): a = B * t; return np.array([-np.sin(a * .7) * h_ * t, y0 + np.cos(a * .7) * h_ * t]), a
    def k(x, t, z=0.): (o, a) = axis(t); return g(o[0] + x * np.cos(a), o[1] + x * np.sin(a), z)
    for s in (-1, 1): b = g(12 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .8, 6); c.tube([k(9 * s, 0), b], [2.8], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'plumw')
    P = [k((17 - 2 * t) * np.cos(t * 6.283 * 6), t, (15 - 2 * t) * np.sin(t * 6.283 * 6)) for t in np.linspace(0, 1, 97)]; c.tube(P, [2.7], 'coil')
    (o, a) = axis(1.); D = T @ rot('z', np.degrees(a) * .6 + p['nod']); v = lambda x, y, z=0.: g(o[0], o[1] + 13) + D @ np.array([x, y, z], float); c.blob(v(0, 0), (17, 14, 15), 'mustw', R=D); c.tube([v(12 * np.cos(t), -9 + t, 11 * np.sin(t)) for t in np.linspace(0, 6.283, 17)], [2], 'coil'); c.tube([v(2, 12), v(5, 20), v(12, 22), v(13, 16), v(8, 15)], [2, 1.8, 1.7, 1.5, 1.2], 'coil')
    h = lambda x, y: v(-4 + x, y, 15 * np.sqrt(max(.1, 1 - ((x - 4) / 17) ** 2 - (y / 14) ** 2))); look(c, h, p, 0, 1, 3, 6.4, .8); lips(c, h, p, 0, -6, 2.6); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 16); ends(c, k(14 * s, .55, 5), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, v(16, 18, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(long=.62, la=(-28, 40), eyes='fierce', pos=(8, 0, 0)), dict(long=1.22, bend=44, la=(-58, 48), eyes='fierce', pos=(-10, 0, 0), step=1., mouth=.4), dict(long=1.4, la=(-36, 92), ra=(34, 92), eyes='wide', mouth=.8), dict(long=1.24, bend=66, hop=4., la=(-60, 30), ra=(20, 60), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1.), dict(bend=-34, eyes='shut'), (dict(la=(-17, 48), ra=(10, 48), eyes='shut'), dict(la=(-10, 52), ra=(4, 52), eyes='glad')), dict(long=.46, eyes='shut', la=(-32, 12), ra=(30, 12)), lambda t: dict(long=1 + .07 * s(2 * t), bend=4 * s(t)))
