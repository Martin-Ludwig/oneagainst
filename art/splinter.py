"""Splinter: a long splinter of wood that has been lying flat all its life. Today it stands up."""
from smallstuff import *

W, H, OX, OY = SIZE = (330, 172, 140, 12)
MATS = STOVE | {'spl': (R('5c3418', '9c6430', 'd49c58', 'f4d094', 'fff0cc'), .1, .08), 'spld': (R('4c2814', '7c4c24', 'ac7440'), .05, .06)}
REST = BASE | dict(lean=0, la=(-34, 52), ra=(32, 52), step=0., hop=0., bend=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .96, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; b = p['bend']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x + b * (y / 60) ** 2, y * q, z], float)
    for s in (-1, 1): e = g(9 * s + 7 * p['step'] * s, 3 + p['hop'] * .7, 5); c.tube([k(6 * s, 14), e], [2.6], 'spld'); c.blob(e + T @ np.array([-3, 0, 1]), (7.6, 3.6, 5), 'tealw')
    # a long wedge: broad below, a point above, with chips that stand off
    c.tube([k(0, y) for y in (12, 40, 72, 104, 128, 142)], [11, 12.4, 11.4, 7.6, 3.4, .7], 'spl'); c.tube([k(6, 14, -4), k(9, 50, -4), k(8, 84, -4), k(15, 108, -4)], [6, 6, 4, .6], 'spld'); c.tube([k(-8, 16, 2), k(-9, 30, 2), k(-17, 46, 2)], [4, 3, .5], 'spl'); c.tube([k(9, 88, 2), k(14, 98, 2), k(23, 102, 2)], [3, 2, .4], 'spl')
    [c.tube([k(x, y0, z), k(x + 1.4, (y0 + y1) / 2, z + 1), k(x * .7, y1, z - 2)], [.8], 'spld') for x, y0, y1, z in ((-4, 18, 48, 11.6), (3, 24, 60, 11.8), (6, 84, 112, 7), (-2, 92, 122, 6))]
    h = lambda x, y: k(-3 + x, 70 + y, 12.2 - .06 * x * x); look(c, h, p, 0, 1, 2.9, 5.2, .9); [c.tube([h(2 * s, 6.4 if p['eyes'] == 'fierce' else 8), h(8 * s, 7.4)], [1.3], 'spld') for s in (-1, 1)]; lips(c, h, p, 0, -6, 2.6); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): w = g(e[0], e[1] + p['hop'], 15); ends(c, k(11 * s, 52, 4), w, 'spld', (3, 2.8, 2.6), 'whitew', 5); H_.append(w)
    if p['sleep'] >= 0: sleepy(c, k(16, 96, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """rises: from lying flat to standing."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-22, 72), eyes='fierce', pos=(8, 0, 0), bend=4.), dict(lean=17, la=(-60, 58), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, bend=-5.), dict(la=(-38, 104), ra=(36, 102), hop=4., eyes='fierce', mouth=.7), dict(lean=24, hop=6., la=(-62, 34), ra=(16, 82), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., bend=-6.), dict(lean=-12, eyes='shut', bend=5.), (dict(la=(-17, 58), ra=(12, 58), eyes='shut'), dict(la=(-11, 62), ra=(5, 62), eyes='glad')), dict(lean=-9, squash=.80, eyes='shut', la=(-34, 14), ra=(32, 14)), lambda t: dict(bend=1.4 * s(t))); F['rises'] = [REST | dict(lean=l, eyes=e, la=(-30, 20), ra=(26, 20)) for l, e in ((44, 'shut'), (28, 'wide'), (12, 'wide'), (0, 'glad'))]; return F
