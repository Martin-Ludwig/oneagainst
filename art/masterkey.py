"""Master Key: it fits every door in here, and so none of them is its own."""
from nest import *

W, H, OX, OY = SIZE = (150, 158, 82, 12)
MATS = NEST | {'keyb': (R('3c3018', '6c5828', 'a88c44', 'd8c47c', 'fcf4c4'), .9, .04)}
REST = BASE | dict(lean=0, step=0., la=(-22, 48), ra=(24, 62), spin=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 14) + D @ np.array([x, y * p['squash'], z], float); B = D @ rot('y', p['spin']); t = lambda x, y, z=0.: k(0, y) + B @ np.array([x, 0, z], float)
    for s in (-1, 1): leg(c, k(4 * s, 2), g(8 * s + 8 * st * s, 3 + 5 * max(0, st * s), 5 * s), 2.2, 'golds', (7, 3, 4.8), 'inkn')
    c.tube([k(0, 2), k(0, 74)], [5.4], 'keyb'); [c.hull(k(0, y), drum(1.8, 8, 18), 'goldn', R=D) for y in (62, 70)]; c.blob(k(0, 0), 6, 'keyb')
    # teeth, far more than a key needs
    for i, (w, h) in enumerate(((19, 3.2), (12, 2.4), (22, 3.2), (14, 2.4), (20, 2.8), (10, 2.4), (16, 2.4))): c.hull(t(5 + w / 2, 6 + 7.2 * i), slab(w / 2 + 1, h, 2.6, .4), 'keyb', R=B)
    o = k(0, 94); q = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.tube([q(21 * np.cos(a), 19 * np.sin(a)) for a in np.linspace(0, 6.283, 26)], [5.2], 'keyb'); c.hull(q(0, 0, -1), drum(2.6, 17, 24), 'papern', R=D @ rot('x', 90)); [c.blob(q(24 * np.cos(a), 22 * np.sin(a), 2), 4, 'goldn') for a in (.8, 2.35, 1.57)]
    e_ = lambda x, y: q(x, y, 2.8); look(c, e_, p, -1, 1, 2.4, 6.4, .6); lips(c, e_, p, -1, -7, 3.4, -.04)
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 14); ends(c, k(4 * s, 56, 4), b, 'golds', (2.8, 2.4, 2.2), 'papern', 4.4, (4 * s, -7, 3)); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, q(18, 24, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], e_(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-10, spin=-60, eyes='fierce', pos=(8, 0, 0), la=(-10, 62)), dict(lean=14, spin=200, eyes='fierce', pos=(-16, 0, 0), step=1., la=(-40, 50)), dict(lean=-12, spin=-120, eyes='fierce', la=(-20, 88), ra=(24, 86)), dict(lean=19, spin=200, eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., la=(-56, 40), ra=(-10, 30)), dict(lean=-12, eyes='shut', spin=30), (dict(la=(-9, 62), ra=(4, 62), eyes='shut'), dict(la=(-14, 66), ra=(10, 66), eyes='glad', mouth=.5)), dict(lean=16, squash=.88, eyes='shut', la=(-24, 22), ra=(22, 24)), lambda t: dict(lean=1.6 * s(t), spin=14 * s(t)))
