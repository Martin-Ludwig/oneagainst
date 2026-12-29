"""Doily: round, white, starched. It lies down under anybody, guilty or not."""
from whiteside import *

W, H, OX, OY = SIZE = (150, 122, 76, 12)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, flat=0., spin=0., curl=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-12); fl = p['flat']; G = facing(c); D = T @ rot('z', p['tilt']) @ rot('x', -74 * fl); R_ = 35; o = g(0, 9 + R_ * (1 - fl) + 3 * fl, 0); cu = p['curl']
    k = lambda r, a, z=0.: o + D @ np.array([r * np.cos(a), r * np.sin(a) * p['squash'], z + cu * 13 * (r / R_) ** 2 * np.cos(2 * a)], float); sp = np.radians(p['spin'])
    if fl < .8: [(c.tube([g(9 * s, 13, 0), g(10 * s, 4, 3)], [2.6], 'lace'), c.blob(g(10 * s, 3, 6), (5.4, 3, 6), 'icing_', R=T)) for s in (-1, 1)]
    c.new(); [c.tube([k(r, a, 0) for a in np.linspace(0, 6.2832, 49)], [2.5], 'lace', new=False) for r in np.arange(1, 23.5, 2.6)]
    A = [i / 12 * 6.2832 + sp for i in range(12)]
    c.new(); [c.tube([k(22, a, 0), k(29, a, 0)], [2.2], 'lace', new=False) for a in np.arange(0, 6.2832, 6.2832 / 24) + sp]; c.tube([k(29.4, a, 0) for a in np.linspace(0, 6.2832, 61)], [2.2], 'lace')
    for a in A: c.tube([k(31 + 6.4 * np.sin(t * np.pi), a + (t - .5) * .50, 0) for t in np.linspace(0, 1, 9)], [1.9], 'lace', new=False)                                                              # twelve scallops
    [c.blob(k(33.4, a, .6), 1.7, 'berryc') for a in A]; c.tube([k(20.4, a, 2.6) for a in np.linspace(0, 6.2832, 41)], [1], 'berryc')
    for a in A: [c.mark(k(24.8 + .6 * u, a + .13 * np.sin(v), 1), -2, 4) for u in np.arange(-3, 3.1, .5) for v in (0,)]
    q = lambda x, y: k(np.hypot(x, y + 2), np.arctan2(y + 2, x), 3.4); e = p['eyes']; mini(c, q, 0, 2, e if e != 'wide' else 'open', 1. if e not in ('fierce', 'glad') else 0., 1.9 if e != 'wide' else 2.5, 6)
    [c.blob(k(np.hypot(11.4, 3), np.arctan2(-3, 11.4 * s), 2.4), (3, 1.9, 1), 'berryc', R=D) for s in (-1, 1)]; m = p['mouth']; [c.mark(q(x, -7 + .10 * x * x * (1 if e != 'shut' else -1) - y), INK, 12) for x in np.arange(-3, 3.1, .5) for y in np.arange(0, .7 + 3 * m, .5)]
    tip = k(36, np.pi, 0)
    if p['sleep'] >= 0: sleepy(c, o + G @ np.array([14, 14, 8]), p['sleep'])
    return f.finish(MATS, tip, tip, o)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-8, spin=-40, pos=(6, 0, 0)), dict(lean=16, spin=70, pos=(-16, 4, 0), curl=.4, mouth=.4), dict(squash=1.08, curl=.6, eyes='wide', pos=(2, 5, 0)), dict(flat=.55, spin=120, pos=(-18, 18, 0), mouth=1.), dict(lean=-13, curl=-.7, eyes='shut'), (dict(curl=.5, eyes='glad'), dict(curl=-.3, eyes='glad')), dict(flat=1., eyes='shut'), lambda t: dict(tilt=2 * s(t), curl=.14 * s(t + .3)))
    F['guard'] = [REST | dict(curl=.5, lean=4, eyes='shut'), REST | dict(flat=.86, eyes='open')]; F['shield'] = [REST | dict(flat=.86, spin=8 * i, eyes='open') for i in range(2)]; return F
