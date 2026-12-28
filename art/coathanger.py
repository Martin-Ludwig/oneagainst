"""Coat Hanger: a hanger of beech wood that looks as if it is shrugging. It wears the only trousers that nobody has asked for."""
from inside import *

W, H, OX, OY = SIZE = (160, 142, 80, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, shrug=0., twist=0., fly=0., step=0., gap=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-16); D = T @ rot('z', p['tilt']) @ rot('y', p['twist']); o = g(0, 48 * p['squash'] + p['fly']); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); F_ = facing(c); sh = 11 * p['shrug']
    # trousers over the bar: they are its legs
    for s in (-1, 1):
        hip, kn, ft = k(8 * s, 7, 1), g(9 * s + 3 * s * p['gap'], 24 * p['squash'] + p['fly'] * .8 + 4 * p['step'] * s, 3), g(10 * s + 7 * s * p['gap'], 5 + p['fly'] * .6 + 7 * max(0, s * p['step']), 2); c.new(); [c.blob(lerp(hip, kn, t), (8.4, 5, 5), 'velvet', R=T, new=False) for t in np.linspace(0, 1, 18)]; [c.blob(lerp(kn, ft, t), (7.6, 5, 5), 'velvet', R=T, new=False) for t in np.linspace(0, 1, 18)]
        c.tube([ft + T @ np.array([x, -2, 5.0 * np.sqrt(1 - (x / 8.6) ** 2)]) for x in np.linspace(-8, 8, 9)], [1.7], 'pinc'); c.tube([lerp(hip, kn, .1) + F_ @ np.array([0, 0, 5]), kn + F_ @ np.array([0, 0, 5]), ft + F_ @ np.array([0, 0, 5])], [.6], 'mauve')
    c.tube([k(-31, 5 + sh * .5), k(31, 5 + sh * .5)], [2.4], 'pine'); c.hull(k(0, 8, 0), slab(17, 3.4, 5, 2), 'velvet', R=D)
    # the wood: two shoulders that come down on both sides
    P = [k(x, 38 - 26 * (abs(x) / 40) ** 1.35 + sh * (abs(x) / 40) ** 1.2 * 2.2, 0) for x in np.linspace(-40, 40, 23)]; c.tube(P, [3.6] + [5.4 + 2.2 * np.exp(-((i - 11) / 4) ** 2) for i in range(1, 22)] + [3.6], 'pine')
    for i in (0, 22): c.tube([P[i], k(31 * (-1 if i == 0 else 1), 5 + sh * .5)], [2.4], 'pine'); c.blob(P[i], 4.6, 'pine')
    c.blob(k(0, 34, 2), (15, 11, 7), 'pine', R=D, new=False); [c.mark(k(x, 27 + .012 * x * x + 2 * j, 7), -1, 4) for j in (0,) for x in np.arange(-11, 11.1, .5)]
    hk = [k(0, 44), k(0, 53)] + [k(-1 + 9 * np.cos(a) , 62 + 9 * np.sin(a)) for a in np.linspace(-.9, 3.5, 13)]; c.tube(hk, [1.9], 'hornm'); c.hull(k(0, 45.4), drum(1.4, 4, 14), 'gold', R=D)
    look(c, lambda x, y: k(x, 37 + y, 8), 6.4, p['eyes'], (2.2, 2.9), worry=.5 if p['eyes'] == 'open' else 0); snout(c, lambda x, y: k(x, 31.6 + y, 9), p['mouth'], 3.4, -.3)
    if p['sleep'] >= 0: sleepy(c, k(18, 52, 6), p['sleep'])
    return f.finish(MATS, P[0], P[0], P[-1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(shrug=.8, lean=-8, tilt=-12, gap=.6), dict(tilt=34, lean=10, pos=(-13, 0, 0), step=1., gap=1.), dict(shrug=1.2, squash=.86, eyes='wide', gap=1.), dict(twist=60, tilt=22, pos=(-15, 0, 0), fly=9, gap=1.4), dict(shrug=1.3, lean=-14, eyes='shut'), (dict(shrug=1., eyes='glad'), dict(shrug=-.3, eyes='glad')), dict(squash=.42, tilt=11, eyes='shut', gap=2.2), lambda t: dict(shrug=max(0, s(t)) * .7, tilt=2 * s(t)))
    return F
