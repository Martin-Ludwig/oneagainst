"""Hook and Eye: married for forty years, and they have not let go of each other's hand since. Hook is on the left, Eye on the right.

apart: how far they pull, swing: the hands between them, up or down."""
from smallstuff import *

W, H, OX, OY = SIZE = (196, 140, 104, 12)
MATS = STOVE | {'brassw': (R('5c3410', '9c6c24', 'd8a844', 'f8dc88', 'fffce0'), 1.1, .03)}
REST = BASE | dict(lean=0, la=(-44, 34), ra=(46, 32), step=0., apart=0., swing=0., hop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); q = p['squash']; H_ = []; hands = []; a = p['apart']
    for i, (x, m, w) in enumerate(((-21 - a, 'tinm', 'navyw'), (22 + a, 'brassw', 'plumw'))):
        D = T @ rot('z', p['lean'] + (4 if i else -4) - (a * .8 if i else -a * .8)); k = lambda u, v, z=0.: g(x, p['hop'] * (1 + .4 * i)) + D @ np.array([u, v * q, z], float)
        for s in (-1, 1): b = g(x + 6 * s + 5 * p['step'] * s, 3, 4); c.tube([k(4 * s, 15), b], [2.4], m); c.blob(b + T @ np.array([-2, 0, 1]), (6, 3, 4.4), 'inkn')
        # two rings to sew them on with are his trousers and her skirt
        [c.tube([k(6.4 * s + 5.6 * np.cos(t), 20 + 5.6 * np.sin(t), 2) for t in np.linspace(0, 6.283, 17)], [2.1], m) for s in (-1, 1)]; c.hull(k(0, 31), drum(5, 9.4, 22, 7) if i else drum(5, 8, 22, 8.6), w, R=D)
        if i == 0:                                                  # his head bends over to a hook
            c.tube([k(5, 36, -2), k(5, 58, -2), k(4, 74, -2), k(-4, 81, -2), k(-13, 77, -2), k(-14, 68, 0)], [3.4, 3.4, 3.4, 3.2, 3, 2.4], m); c.blob(k(-14, 66, 0), 3.2, m); c.blob(k(-1, 51), (13.4, 13, 12), m, R=D); [c.blob(k(-2 + 6 * s, 45, 12.4), (4.4, 1.8, 1.4), 'whitew', R=D @ rot('z', -12 * s)) for s in (-1, 1)]
        else: c.blob(k(0, 51), (13.4, 13, 12), m, R=D); c.tube([k(12 * np.cos(t), 72 + 11 * np.sin(t), -2) for t in np.linspace(-1.9, 5., 25)], [3.2], m); [c.blob(k(-1 + 5 * s, 64, 8), (5, 3.4, 2.4), 'tealw', R=D @ rot('z', 16 * s)) for s in (-1, 1)]; c.blob(k(-1, 64, 10), 2.2, 'tealw')
        h = lambda u, v: k(-4 + u, 52 + v, 12.2 - .05 * u * u - .03 * v * v); look(c, h, p, 0, 1, 2.3, 5.4, .3 if i else .8); lips(c, h, p, 0, -5.6 - (2 if not i else 0), 2.6); hands.append(k(10 if i == 0 else -10, 33, 4)); s = -1 if i == 0 else 1; e = p['la'] if i == 0 else p['ra']; b = g(e[0] + s * a, e[1] + p['hop'], 13); ends(c, k(9 * s, 33, 4), b, w, (2.8, 2.6, 2.4), 'whitew', 4.4); H_.append(b)
    m = g(0, 27 + p['swing'] + p['hop'], 14); [c.tube([h_, m + T @ np.array([s * 2, 0, 0])], [2.7, 2.4], w) for h_, s, w in zip(hands, (-1, 1), ('navyw', 'plumw'))]; [c.blob(m + T @ np.array([2.2 * s, 0, 1]), 3.8, 'whitew') for s in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, g(40, 84, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], g(-26, 52, 12))


def frames():
    """dances: what they have wished for."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-8, la=(-30, 52), ra=(40, 48), swing=8., eyes='fierce', pos=(8, 0, 0)), dict(lean=13, la=(-62, 40), ra=(36, 50), apart=5., hop=5., eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-42, 72), ra=(44, 72), swing=24., hop=10., eyes='fierce', mouth=.7), dict(lean=17, la=(-64, 28), ra=(34, 60), apart=9., hop=8., swing=6., eyes='shut', mouth=1., pos=(-16, 0, 0), step=1.), dict(lean=-9, eyes='shut', swing=10.), (dict(la=(-32, 40), ra=(32, 40), swing=22., eyes='shut'), dict(la=(-34, 44), ra=(34, 44), swing=26., eyes='glad')), dict(lean=-4, squash=.80, eyes='shut', la=(-46, 12), ra=(46, 12), swing=-14.), lambda t: dict(swing=3 * s(t)))
    F['dances'] = [REST | dict(lean=8 * s(i / 4), hop=5. * (i % 2), swing=18. + 6 * (i % 2), la=(-40, 50), ra=(42, 50), eyes='glad') for i in range(4)]; return F
