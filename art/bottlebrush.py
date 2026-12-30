"""Bottle Brush: long and thin, and every bristle stands on end. It has never met a clean person."""
from smallstuff import *

W, H, OX, OY = SIZE = (196, 164, 116, 14)
MATS = STOVE | {'bri': (R('1c3c5c', '34749c', '64b4d0', 'b0e4f0', 'f0fcff'), .1, .05), 'brid': (R('142848', '1c4468', '2c6c90', '4898b8'), .1, .06)}
REST = BASE | dict(lean=0, la=(-40, 40), ra=(38, 40), step=0., fluff=1., spin=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); Q = p['squash']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * Q, z], float); F_ = p['fluff']
    for s in (-1, 1): b = g(7 * s + 7 * p['step'] * s, 2, 4); c.tube([k(4 * s, 14), b], [2.2], 'tinm'); c.blob(b + T @ np.array([-2, 0, 1]), (6.4, 3, 4.6), 'inkn')
    R_ = lambda y: 15 + 3 * np.sin((y - 14) / 72 * 3.1); c.hull(k(0, 50), drum(35, 13, 24, 12), 'brid', R=D)
    for j, y in enumerate(range(16, 90, 8)):
        for i in range(15): a = 6.283 * (i + .5 * (j % 2)) / 15 + p['spin']; r = R_(y) * F_; c.tube([k(10 * np.sin(a), y, 10 * np.cos(a)), k((r + 5) * np.sin(a), y + 3 + 1.5 * np.sin(i * 3), (r + 2) * np.cos(a))], [3.2, .9], 'bri', new=i == 0)
    c.blob(k(-4, 62, 13), (14.4, 11.6, 7), 'whitew', R=D)
    c.tube([k(1.8 * np.sin(y * .5), y) for y in range(88, 116, 3)], [2.4], 'tinm'); c.tube([k(7 * np.sin(a), 123 - 7.6 * np.cos(a)) for a in np.linspace(0, 6.283, 17)], [2.2], 'tinm'); [c.tube([k(0, 90), k(12 * np.sin(a), 100, 12 * np.cos(a))], [3.4, 1.4], 'bri') for a in np.linspace(0, 6.283, 9)[:-1]]
    h = lambda x, y: k(-5 + x, 62 + y, 20 - .05 * x * x - .03 * y * y); look(c, h, p, 0, 2, 2.7, 6.4, .8); lips(c, h, p, 0, -5.6, 3.); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 16); ends(c, k(14 * s, 48, 8), b, 'tinm', (2.4, 2.2, 2.2), 'mustw', 5.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 112, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """turns: it drifts round in the water."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-13, la=(-24, 62), fluff=.9, eyes='fierce', pos=(8, 0, 0)), dict(lean=22, la=(-64, 44), fluff=1.15, eyes='fierce', pos=(-14, 0, 0), step=1., spin=.6), dict(la=(-34, 92), ra=(36, 90), fluff=1.3, eyes='fierce', mouth=.7), dict(lean=25, la=(-68, 30), ra=(16, 66), fluff=1.3, eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., spin=1.2), dict(lean=-13, eyes='shut', fluff=.8), (dict(la=(-22, 46), ra=(12, 46), eyes='shut'), dict(la=(-16, 50), ra=(6, 50), eyes='glad')), dict(lean=-6, squash=.80, fluff=.8, eyes='shut', la=(-38, 14), ra=(38, 14)), lambda t: dict(fluff=1 + .04 * s(t)))
    F['turns'] = [REST | dict(spin=.42 / 4 * i, lean=8 * s(i / 4), eyes='shut') for i in range(4)]; return F
