"""Harbour Pin: a pin with an orange head and the collar of a sailor. It pokes first and asks afterwards."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 148, 100, 12)
MATS = STOVE | {'pinh': (R('6c2c10', 'b05420', 'ec8c38', 'fcbc70', 'fff0d0'), 1., .03)}
REST = BASE | dict(lean=0, la=(-26, 46), ra=(28, 44), step=0., hop=0., bend=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); e_ = p['bend']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x - e_ * np.sin(y / 88 * 3.1) , y * p['squash'], z], float)
    c.tube([k(0, y) for y in (0, 6, 20, 40, 60, 82)], [.6, 2.4, 3.6, 4, 4, 4], 'tinm')
    c.hull(k(0, 60), drum(3, 13, 26, 7), 'whitew', R=D); c.hull(k(0, 57.4), drum(1.2, 14, 26), 'navyw', R=D); c.poly([k(7, 62, 9), k(16, 44, 9), k(2, 46, 13)], 'whitew', normal=(0, 0, 1)); c.tube([k(16, 44, 10), k(2, 46, 14)], [1.2], 'navyw'); c.tube([k(-5, 58, 12), k(-10, 50, 14)], [2.4, 1.6], 'tealw'); c.tube([k(-5, 58, 12), k(-1, 48, 14)], [2.4, 1.6], 'tealw'); c.blob(k(-5, 58, 13), 2.8, 'tealw')
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 84) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (19, 18, 19), 'pinh', R=n); c.hull(v(2, 16), drum(3, 13, 26, 14.4), 'whitew', R=n @ rot('z', -8)); c.hull(v(2, 13), drum(1.6, 14, 26), 'navyw', R=n @ rot('z', -8)); c.tube([v(14, 13, 4), v(22, 8, 4), v(24, 0, 5)], [1.6, 1.4, 1.8], 'navyw')
    h = lambda x, y: v(-5 + x, y, 18.2 - .045 * x * x - .03 * y * y); look(c, h, p, 0, 1, 2.7, 6.6, .2); lips(c, h, p, 0, -7, 3.); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 10); ends(c, k(5 * s, 54, 3), b, 'navyw', (2.8, 2.6, 2.4), 'pinh', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 104, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-14, la=(-14, 56), hop=6., bend=7., eyes='fierce', pos=(10, 0, 0)), dict(lean=24, la=(-54, 58), ra=(20, 62), hop=14., eyes='fierce', pos=(-10, 0, 0), mouth=.4), dict(hop=24., la=(-32, 84), ra=(32, 84), eyes='fierce', mouth=.7), dict(lean=32, hop=12., la=(-60, 34), ra=(14, 66), eyes='shut', mouth=1., pos=(-16, 0, 0)), dict(lean=-16, bend=-9., eyes='shut'), (dict(la=(-16, 50), ra=(10, 50), eyes='shut'), dict(la=(-10, 54), ra=(4, 54), eyes='glad')), dict(lean=-9, squash=.80, bend=16., eyes='shut', la=(-34, 20), ra=(30, 18)), lambda t: dict(hop=1.5 + 1.5 * s(t), bend=1.4 * s(t)))
