"""The Dockmaster: a large clothes-peg with the cap of a captain. It has never let go of anything.

gape: how far his jaws, which are his legs, stand apart. grip: what is stuck below in his mouth (a skill, drawn as a small round sign)."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 200, 124, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-58, 50), ra=(54, 46), step=0., gape=0., grip=False, shake=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .80, tip=-8); D = T @ rot('z', p['lean']); st, j = p['step'], p['shake']; k = lambda x, y, z=0.: g(j, 0) + D @ np.array([x, y * p['squash'], z], float); a = p['gape']
    # two halves of wood on a spring: the legs are the jaws
    for s in (-1, 1):
        K = D @ rot('z', s * (3 + .8 * a)); o = k(0, 84); q = lambda x, y, z=0.: o + K @ np.array([x, y * p['squash'], z], float)
        c.hull(q(15.5 * s, 28), slab(11.5, 38, 13, 3), 'matchw', R=K); c.hull(q(13.6 * s, -34), slab(12, 40, 13, 4), 'matchw', R=K)
        [c.tube([q((8 + 6 * i) * s, y0, 13.6), q((8.4 + 6 * i) * s, y1, 13.6)], [.6], 'sackn', new=False) for i, y0, y1 in ((0, 16, 60), (1, -66, -14), (2, 24, 50))]
        c.hull(q(14 * s, -76), slab(13, 4, 14, 2), 'walnut', R=K)
    c.tube([k(-28, 82, 4), k(-14, 90, 15), k(14, 90, 15), k(28, 82, 4)], [3.4], 'tinm'); c.tube([k(-28, 74, 4), k(-14, 78, 15), k(14, 78, 15), k(28, 74, 4)], [3.4], 'tinm'); [c.hull(k(28 * s, 80, 0), drum(12, 5, 18), 'tinm', R=D @ rot('x', 90)) for s in (-1, 1)]
    # the cap, straight as a horizon
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 146) + n @ np.array([x, y, z], float); c.hull(v(0, 4), drum(7, 28, 32, 26), 'navyw', R=n); c.hull(v(0, 15), drum(4.4, 27, 32, 34), 'whitew', R=n); c.blob(v(0, 18), (33, 6.4, 33), 'whitew', R=n); c.hull(v(0, 0), drum(1.8, 28.8, 32), 'goldn', R=n); c.hull(v(-5, -2, 20), slab(19, 1.6, 12, 1.4), 'inkn', R=n @ rot('x', 14)); c.blob(v(-6, 9, 26.6), (6, 5, 2), 'goldn', R=n); c.tube([v(-6, 5, 29), v(-6, 13, 29)], [1.1], 'navyw')
    h = lambda x, y: k(-4 + x, 118 + y, 14.4); look(c, h, p, 0, 2, 3.2, 11, .9); m = p['mouth']; [c.mark(h(u, -12 - .03 * u * u - v_), INK, 12) for u in np.arange(-11, 11.1, .5) for v_ in np.arange(0, 1 + 6 * m * max(0, 1 - (u / 11) ** 2), .5)]
    [c.tube([h(1.5 * s, -5), h(7 * s, -8), h(13 * s, -5.4 + s)], [2.8, 2.6, .7], 'whitew') for s in (-1, 1)]
    if p['grip']: b = k(0, 26, 17); c.hull(b, drum(2.4, 14, 28), 'tealw', R=D @ rot('x', 84)); c.hull(b + D @ np.array([0, 0, 2]), drum(1.4, 10, 26), 'navyw', R=D @ rot('x', 84)); c.tube([b + D @ np.array(v_) for v_ in ((-4, -5, 5), (4, 6, 5))], [1.7], 'goldn')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 18); ends(c, k(25 * s, 100, 6), b, 'navyw', (5, 4.4, 4), 'whitew', 7); c.hull(lerp(k(25 * s, 100, 6), b, .8), drum(1.4, 5, 16), 'goldn'); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(40, 172, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """clamp: he takes a skill and holds it between his legs. lets_go: it is over, and nothing has fallen down."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-40, 92), lean=-7, eyes='fierce', pos=(8, 0, 0), gape=4.), dict(la=(-84, 58), lean=11, eyes='fierce', pos=(-14, 0, 0), mouth=.4), dict(la=(-58, 142), ra=(58, 140), eyes='fierce', mouth=.7, gape=9.), dict(la=(-80, 24), ra=(30, 70), lean=16, eyes='shut', mouth=1., pos=(-16, 0, 0), gape=-2.), dict(lean=-9, eyes='shut', gape=7.), (dict(la=(-24, 64), ra=(20, 66), eyes='shut'), dict(la=(-17, 68), ra=(13, 70), eyes='glad')), dict(lean=-4, squash=.84, eyes='shut', la=(-56, 16), ra=(56, 14), gape=11.), lambda t: dict(gape=1.2 * s(t), nod=1.4 * s(t)))
    P = lambda **k: REST | k; F['clamp'] = [P(gape=10., la=(-44, 26), eyes='fierce'), P(grip=True, la=(-40, 30), eyes='fierce', gape=5.), P(grip=True, gape=0., shake=1.), P(grip=True, shake=-1.)]; F['holds'] = [P(grip=True, shake=j, nod=n) for j, n in ((0., 0), (.6, 1), (0., 0), (-.6, -1))]; F['talk'] = [P(mouth=.8), P()]; F['lets_go'] = [P(gape=12., la=(-60, 40), ra=(60, 38), eyes='wide'), P(gape=11., la=(-34, 66), ra=(34, 66), eyes='glad', mouth=.4)]; return F
