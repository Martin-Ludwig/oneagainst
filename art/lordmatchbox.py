"""Lord Matchbox: a fine gentleman made of a matchbox. Six matches stand in his hat, and he counts them while he talks.

left: how many matches are left in the hat, burns: whether the next one is lit."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 200, 116, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-46, 54), ra=(44, 50), step=0., left=6, burns=0., cane=84., slide=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .80, tip=-20); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(12 * s + 8 * st * s, 3 + 4 * max(0, st * s), 5); c.tube([k(10 * s, 34), b], [3.4], 'sootw'); c.blob(b + T @ np.array([-4, 0, 1]), (8.6, 3.8, 5), 'inkn'); c.hull(b + T @ np.array([0, 5, 0]), drum(3, 4.8, 16), 'whitew')
    # the sleeve of the box is his coat, the drawer his shirt
    y = p['slide'] * 14; c.hull(k(0, 72 + y), slab(21, 36, 12, 1.4), 'boxp', R=D); c.hull(k(0, 62), slab(25, 33, 16, 2), 'boxb', R=D); [c.hull(k(25.4 * s, 62), slab(1, 30, 12, .4), 'stripb', R=D) for s in (-1, 1)]
    c.hull(k(0, 62, 16.4), slab(18, 24, .6, .3), 'mustw', R=D); c.hull(k(0, 62, 17.2), slab(16.4, 22.4, .5, .3), 'navyw', R=D); c.tube([k(6 * np.sin(a) * (1 if a > 0 else 1), 60 + 15 * np.cos(a) - 2, 18.4) for a in np.linspace(0, 6.283, 13)], [1.2], 'flamem'); c.blob(k(0, 56, 18.4), (6, 8, 1.4), 'flamem', R=D); c.tube([k(0, 40, 18.6), k(0, 54, 19)], [1.4], 'matchw')
    c.blob(k(0, 95, 13), (3.4, 3, 3), 'tealw'); [c.blob(k(6.6 * s, 95.6, 12), (5.6, 4, 2.6), 'tealw', R=D @ rot('z', 14 * s)) for s in (-1, 1)]
    n = D @ rot('z', p['nod']); v = lambda x, y_, z=0.: k(0, 116 + y) + n @ np.array([x, y_, z], float); c.blob(v(0, -2), (17.4, 16, 14), 'skina', R=n); c.blob(v(-13, -3, 7), (4.6, 3.4, 3.4), 'skina'); h = lambda x, y_: v(-4 + x, y_, 13.6 - .03 * x * x); look(c, h, p, 0, 1, 2.6, 6.8, .8); [c.tube([h(2 * s, -6), h(8 * s, -7.4), h(13 * s, -2)], [2, 1.7, .6], 'sootw') for s in (-1, 1)]; m = p['mouth']; m > 0 and [c.mark(h(u, -10 - q), INK, 13) for u in np.arange(-3, 3.1, .5) for q in np.arange(0, 5 * m * (1 - (u / 4) ** 2), .5)]
    c.tube([h(7.4 + 4 * np.cos(a), 1 + 4.6 * np.sin(a)) for a in np.linspace(0, 6.283, 15)], [.7], 'goldn'); c.tube([h(11, 0), h(14, -8), k(16, 92, 14)], [.5], 'goldn')
    # the hat with a band of striking paper
    c.hull(v(0, 11), drum(1.8, 23, 30), 'plumw', R=n); c.hull(v(0, 23), drum(11, 15.6, 30, 17), 'plumw', R=n); c.hull(v(0, 16), drum(3, 16.6, 30), 'stripb', R=n)
    left = int(round(p['left']))                                                  # acts() hands on floats
    for i in range(left):
        a = np.radians(200 - 44 * i); b = v(9 * np.cos(a), 32, 9 * np.sin(a) * .9 + 2); t = v(15 * np.cos(a), 52 + 3 * (i % 2), 12 * np.sin(a) + 3); c.tube([b, t], [1.7], 'matchw'); c.blob(t, (3, 4, 3), 'headm')
        if p['burns'] and i == left - 1: q = p['burns']; c.blob(t + T @ np.array([0, 5, 0]), (5 * q, 7 * q, 5 * q), 'flamem'); c.tube([t + T @ np.array([0, 6, 0]), t + T @ np.array([1.4, 14 + 4 * q, 0]), t + T @ np.array([-.8, 20 + 7 * q, 0])], [4 * q, 2.6 * q, .4], 'flamem', new=False)
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 20); ends(c, k(25 * s, 80, 5), b, 'boxb', (4.4, 4, 3.4), 'whitew', 6); H_.append(b)
    B = T @ rot('z', p['cane'] - 90); q = H_[0]; c.tube([q + B @ np.array([0, z, 4]) for z in (-46, 14)], [2.2], 'matchw'); c.blob(q + B @ np.array([0, 18, 4]), (4.6, 5.6, 4.6), 'headm', R=B)
    if p['sleep'] >= 0: sleepy(c, k(30, 150, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """lit: a match in his hat burns. bare_*: the hat is empty, he looks for a light."""
    s = lambda t: np.sin(6.283 * t); m = (dict(la=(-28, 72), cane=110, lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-74, 60), cane=186, lean=11, eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-52, 118), ra=(50, 116), cane=96, eyes='fierce', mouth=.8, slide=.6, burns=1.), dict(la=(-76, 34), cane=200, ra=(26, 72), lean=17, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., slide=1., burns=1.2), dict(lean=-10, eyes='shut', slide=.5), (dict(la=(-20, 60), ra=(16, 62), eyes='shut', cane=60), dict(la=(-14, 64), ra=(10, 66), eyes='glad', cane=60)), dict(lean=-4, squash=.84, eyes='shut', la=(-46, 18), ra=(48, 16), cane=170, slide=-.4), lambda t: dict(nod=1.6 * s(t)))
    F = acts(REST, *m); P = lambda **k: REST | k; F['lit'] = [P(burns=b, mouth=.8 * (i % 2)) for i, b in enumerate((.8, 1., .85, 1.05))]; F['talk'] = [P(mouth=.8), P()]
    for a, L in list(F.items()):
        for n in range(6):
            if a == 'idle': F[f'idle_{n}'] = [x | dict(left=n) for x in L]
        if a not in ('lit', 'ovation'): F[f'bare_{a}'] = [x | dict(left=0, burns=0.) for x in L]
    F['no_light'] = [P(left=0, la=(-12, 60), ra=(10, 58), cane=60, eyes='wide'), P(left=0, la=(-18, 54), ra=(18, 60), cane=60, eyes='open', mouth=.5)]; return F
