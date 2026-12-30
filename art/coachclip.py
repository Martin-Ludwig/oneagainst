"""One of the four paper clips that pull the Sugar Coach: a horse made of wire. It runs, it is knocked off, and then it is happy about it."""
from smallstuff import *

W, H, OX, OY = SIZE = (112, 92, 58, 10)
REST = BASE | dict(lean=0, step=0., hop=0., m='tinm')


def draw(p):
    f, c, T, g = stand(p, SIZE, .9, tip=-8); D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * p['squash'], z], float); s = p['step']
    for i, (x, z) in enumerate(((-15, 6), (-12, -6), (17, 6), (20, -6))): d = 9 * s * (1 if i in (0, 3) else -1); c.tube([k(x, 24, z), k(x + d * .5, 12, z), g(x + d, 2 + max(0, d * .5), z)], [2.1], p['m'])
    w = lambda P, r=2.5: c.tube([k(*q) for q in P], [r], p['m'])
    # a clip lies along its back, the inner loop is the saddle, the outer one goes up into the neck
    w([(22, 24, 5), (-14, 24, 5), (-20, 28, 5), (-20, 33, 5), (-14, 37, 5), (22, 37, 5), (28, 34, 5), (29, 29, 5), (26, 25, 5), (22, 24, 5)]); w([(18, 29, 6), (-8, 29, 6), (-11, 31, 6), (-8, 33, 6), (12, 33, 6)], 1.8); w([(-16, 36, 4), (-26, 50, 3), (-30, 58, 3)], 3)
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-31, 60, 3) + n @ np.array([x, y, z], float); c.tube([v(4, 2), v(-6, 1), v(-15, -5)], [6.4, 6, 4.4], p['m']); [c.tube([v(4, 6, 3 * s_), v(6, 14, 4 * s_)], [2.4, .8], p['m']) for s_ in (-1, 1)]; [c.tube([v(8, 4 - 7 * i), v(14, 6 - 7 * i), v(17, 1 - 7 * i)], [2.2, 1.8, .6], 'plumw') for i in range(3)]; c.tube([k(29, 32, 5), k(38, 36, 5), k(42, 26, 5)], [2.6, 2.2, .7], 'plumw')
    h = lambda x, y: v(-4 + x, 2 + y, 6); look(c, h, p, 0, 0, 1.9, 3.4, 0.)
    if p['sleep'] >= 0: sleepy(c, v(8, 12, 4), p['sleep'])
    return f.finish(STOVE, k(-20, 30), k(26, 34), h(0, 0))


def frames():
    """runs, off (a blow has knocked it loose), free (it dances away)."""
    P = lambda **k: REST | k; return dict(idle=[P(squash=1 + .02 * np.sin(6.283 * i / 4), nod=2 * np.sin(6.283 * i / 4)) for i in range(4)], runs=[P(step=s, hop=h, lean=l) for s, h, l in ((1., 0., 2), (0., 5., 0), (-1., 0., 2), (0., 5., 0))], off=[P(lean=-26, hop=12., eyes='wide'), P(lean=-60, hop=22., eyes='wide'), P(lean=-20, hop=6., eyes='shut')], free=[P(hop=h, step=s, eyes='glad') for h, s in ((0., 0.), (9., 1.), (14., 0.), (7., -1.))])
