"""Stagehand: somebody in dark clothes without a face below the cap, who carries a painted tree and asks everybody where it goes."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 184, 116, 12)
MATS = STOVE | {'stag': (R('181c34', '2c3454', '48547c', '7484ac', 'a8b8d8'), .05, .06), 'capg': (R('3c2c44', '64506c', '947c98', 'c8b4c8'), .05, .06), 'leafp': (R('1c5038', '3c8848', '74bc58', 'b4e47c', 'e4fcb0'), .05, .05), 'lathp': (R('744c2c', 'ac7c48', 'dcb078', 'fce0b0'), .05, .06)}
REST = BASE | dict(lean=0, la=(-28, 40), ra=(26, 52), step=0., hop=0., tree=(30, 6), tilt=-6., bare=0.)


def tree(c, o, F):
    """A flat tree made of boards: green in front, with a trunk, a slat behind it and a hook."""
    q = lambda x, y, z=0.: o + F @ np.array([x, y, z], float); c.hull(q(0, 18), slab(5, 20, 1.6, .6), 'lathp', R=F)
    for x, y, r in ((0, 82, 19), (-14, 64, 18), (15, 62, 19), (0, 54, 20)): c.hull(q(x, y, 0), drum(1.8, r, 26), 'leafp', R=F @ rot('x', 90), new=(x, y) == (0, 82))
    [c.tube([q(x - 5, y, 3), q(x, y - 4, 3), q(x + 5, y, 3)], [1.1], 'leafw') for x, y in ((-12, 70), (4, 86), (16, 64), (0, 58), (-4, 74))]; [c.blob(q(x, 34 - 9 * i, 2), 1.2, 'inkn') for i in range(3) for x in (0,)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    if p['bare'] < .5: tree(c, g(p['tree'][0], p['tree'][1] + p['hop'], -16), T @ rot('z', p['tilt']))
    for s in (-1, 1): b = g(9 * s + 9 * p['step'] * s, 3.6 + p['hop'] * .7, 5); c.tube([k(7 * s, 26), b], [5.4, 4.4], 'stag'); c.blob(b + T @ np.array([-3, 0, 1]), (8.6, 4.4, 5.6), 'walnut')
    c.blob(k(0, 38), (16, 20 * q, 13), 'stag', R=D); c.hull(k(0, 27), drum(2.2, 14.6, 26), 'lathp', R=D); c.hull(k(-8, 25, 12), slab(3.4, 5, 2, 1), 'lathp', R=D); c.tube([k(-10, 24, 14), k(-10, 32, 14)], [1.2], 'tinm')
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-2, 68) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (13, 13, 12), 'sootw', R=n); c.tube([k(12 * np.cos(a), 55, 11 * np.sin(a)) for a in np.linspace(0, 6.283, 19)], [3.6], 'capg')
    c.blob(v(2, 7), (15.6, 9.4, 14.4), 'capg', R=n); c.hull(v(-11, 3, 4), slab(9, 1.4, 9, 1), 'capg', R=n @ rot('z', 10)); c.blob(v(2, 16), 2, 'capg')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 13 if s < 0 else -4); ends(c, k(14 * s, 48, 3), b, 'stag', (4.6, 4.2, 4), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, v(14, 18, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], v(-10, 0, 8))


def frames():
    """asks: where does this go? greets. stands: no tree in hand, it has found its place."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-7, tilt=-26., ra=(34, 58), tree=(24, 14), pos=(6, 0, 0)), dict(lean=10, tilt=46., tree=(-8, 26), la=(-36, 34), ra=(-14, 56), pos=(-10, 0, 0), step=1.), dict(tree=(4, 40), tilt=0., la=(-14, 78), ra=(16, 78)), dict(lean=13, tilt=70., tree=(-10, 24), la=(-40, 30), ra=(-22, 46), pos=(-10, 0, 0), step=1.), dict(lean=-10, tilt=-20.), (dict(bare=1., la=(-14, 46), ra=(10, 46)), dict(bare=1., la=(-8, 50), ra=(4, 50))), dict(lean=-5, squash=.84, la=(-28, 14), ra=(26, 14), bare=1., nod=14), lambda t: dict(tilt=-6 + 2 * s(t), nod=2 * s(t)))
    F['asks'] = [P(la=(-34, 58), nod=-6), P(la=(-34, 54), nod=-3)]; F['greets'] = [P(la=(-13, 78)), P(la=(-13, 76), nod=5)]; F['stands'] = [P(bare=1., la=(-20, 34), ra=(18, 34))]; return F
