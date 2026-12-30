"""Lamp Reader: a man as tall as a match, with a clipboard, and a meter on his back that counts every minute of light."""
from smallstuff import *

W, H, OX, OY = SIZE = (184, 148, 100, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-30, 42), ra=(20, 40), step=0., tick=0., board=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(8 * s + 8 * st * s, 3 + 4 * max(0, st * s), 4); c.tube([k(6 * s, 24), b], [4], 'sootw'); c.blob(b + T @ np.array([-3.4, 0, 1]), (7.4, 3.6, 4.6), 'walnut')
    # the meter: a box with a round window, two wires over his shoulder and a wheel that turns
    c.hull(k(25, 46, -4), slab(12, 17, 11, 2), 'tinm', R=D); c.hull(k(25, 50, 7), drum(1.6, 8.6, 24), 'goldn', R=D @ rot('x', 90)); c.hull(k(25, 50, 8.4), drum(1, 6.8, 24), 'papern', R=D @ rot('x', 90)); a = np.radians(120 - 240 * p['tick']); c.tube([k(25, 50, 10.4), k(25 + 5.4 * np.cos(a), 50 + 5.4 * np.sin(a), 10.4)], [1], 'headm'); c.tube([k(20, 63, -4), k(18, 72, 0), k(8, 66, 8)], [1.2], 'inkn'); c.blob(k(29, 66, -4), 3.4, 'flamem')
    c.hull(k(0, 40), drum(19, 14, 26, 12), 'mustw', R=D); c.hull(k(0, 24), drum(1.6, 14.6, 26), 'walnut', R=D); c.tube([k(-8, 58, 9), k(-3, 40, 14), k(8, 28, 13)], [1.8], 'walnut'); [c.blob(k(-7, y, 13), 1.4, 'goldn') for y in (34, 42, 50)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-2, 73) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (14, 14.4, 13), 'skinb', R=n); c.blob(v(-13, -2, 4), (3.6, 3, 3), 'skinb'); [c.tube([v(-10, -5, 9), v(-10 + 6 * s, -8, 11)], [2.4, .8], 'sootw') for s in (-1, 1)]
    c.hull(v(0, 11), drum(5, 14.4, 26, 13), 'navyw', R=n); c.hull(v(-11, 7, 3), slab(8, 1.2, 9, 1), 'inkn', R=n @ rot('z', 10)); c.blob(v(-9, 12, 10.4), (2.6, 2.6, 1.4), 'goldn')
    h = lambda x, y: v(-5 + x, y, 12.4 - .05 * x * x); look(c, h, p, 0, 1, 2, 5, .5); H_ = []
    for s, e in ((1, p['ra']), (-1, p['la'])): b = g(*e, 16 if s < 0 else 19); ends(c, k(12 * s, 54, 5), b, 'mustw', (3.8, 3.4, 3), 'skinb', 4.6); H_.append(b)
    K = T @ rot('z', 12 + p['board']) @ rot('x', -16); o = H_[1] + K @ np.array([-3, 5, 3]); c.hull(o, slab(10, 13, 1.2, 1), 'walnut', R=K); c.hull(o + K @ np.array([0, -1, 1.6]), slab(8.4, 10.6, .5, .3), 'papern', R=K); c.hull(o + K @ np.array([0, 12, 2]), slab(4, 2, 1.4, .6), 'goldn', R=K); [c.mark(o + K @ np.array([x, y, 3]), hexc('5c6ca0'), 9) for y in (5, 1, -3, -7) for x in np.arange(-6, 5 - (y % 3), .5)]
    q = H_[0]; c.tube([q + T @ np.array([3, 6, 2]), q + T @ np.array([-6, -5, 3])], [1.3, .7], 'headm')
    if p['sleep'] >= 0: sleepy(c, k(14, 96, 4), p['sleep'])
    return f.finish(MATS, H_[1], H_[0], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(la=(-14, 60), board=-30, lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-56, 48), board=40, lean=14, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(la=(-34, 88), board=0, ra=(24, 76), eyes='fierce', nod=-8, tick=.7), dict(la=(-56, 22), board=70, ra=(-20, 40), lean=22, eyes='shut', pos=(-16, 0, 0), step=1., tick=1.), dict(lean=-12, eyes='shut', tick=1.), (dict(la=(-18, 40), ra=(4, 40), eyes='shut'), dict(la=(-13, 42), ra=(0, 42), eyes='glad')), dict(lean=-5, squash=.80, eyes='shut', la=(-34, 16), ra=(30, 14), board=60), lambda t: dict(tick=(t * .4), nod=3 * s(t)))
