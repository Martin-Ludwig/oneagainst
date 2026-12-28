"""Cake Fork: three prongs, and each of them has an opinion of its own. The rest of it is the handle and has nothing to say."""
from whiteside import *

W, H, OX, OY = SIZE = (150, 136, 78, 12)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, a=0., b=0., d=0., bend=0.)
MOOD = ('fierce', 'open', 'glad')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-16); D = T @ rot('z', p['tilt']); o = g(0, 4); n = lambda x, y, z=0.: g(x, y, z)
    def k(x, y, z=0.):                                                    # the handle bends, and the prongs come after it
        t = max(0, y - 14) / 90; a = p['bend'] * t; return o + D @ np.array([x * np.cos(a) - 46 * np.sin(a) * t * 1.0 * (1 if a else 0), (y - 0) * p['squash'] - 14 * abs(np.sin(a)) * t, z], float)
    # it stands on the broad end of its handle, and that has a bow of icing
    c.tube([k(0, y, 0) for y in (3, 10, 18, 28, 40, 52)], [8.6, 8, 5.4, 4.4, 4.6, 6], 'forkm'); c.blob(k(0, 4, 0), (12, 5, 8), 'forkm', R=D, new=False); c.blob(k(0, 9, 6), (3.4, 4, 3), 'gold', R=D)
    for s in (-1, 1): c.blob(n(8 * s, 2.6, 7), (6.4, 2.8, 6), 'berryc', R=T)
    # the neck becomes a hand with three fingers
    c.new(); [c.tube([k(x0, 52 + 0 * i, 1), k(x0 * 1.02, 62, 2)], [7.4, 7], 'forkm', new=False) for i, x0 in enumerate((-12, -6, 0, 6, 12))]; c.tube([k(-15, 60, 1), k(0, 55, 1), k(15, 60, 1)], [6, 7, 6], 'forkm', new=False)
    h_ = (p['a'], p['b'], p['d'])
    for i, x in enumerate((-15.4, 0, 15.4)):
        y1 = 96 + 7 * h_[i] + (4 if i == 1 else 0); c.tube([k(x, 58, 2), k(x * 1.03, 74, 3), k(x * 1.05, y1 - 6, 3), k(x * 1.05, y1 + 4, 2)], [6.2, 6.6, 6.2, 2.2], 'forkm'); q = lambda u, v, x=x, y1=y1: k(x * 1.05 + u, y1 - 15 + v, 10.4); e = p['eyes'] if p['eyes'] in ('shut', 'wide') else MOOD[i]
        mini(c, q, 0, 0, e if e != 'wide' else 'open', .8 if i == 1 else 0, 1.6 if e != 'wide' else 2.1, 2.9); m = -7.4; o_ = p['mouth'] * (1 if i != 1 else .4)
        [c.mark(q(u, m + (abs(u) - 1.2) * (.5, -.1, .7)[i] - w), INK, 12) for u in np.arange(-2.2, 2.3, .5) for w in np.arange(0, .7 + 2.4 * o_, .5)]
    c.blob(k(15, 60, 8), (6, 4.4, 4), 'icing_', R=D); c.blob(k(18, 64, 8), (3.4, 3, 3), 'spongec', R=D)                                                                            # a crumb of the last case still sticks to it
    tip = k(0, 104, 3)
    if p['sleep'] >= 0: sleepy(c, k(14, 104, 6), p['sleep'])
    return f.finish(MATS, tip, tip, k(16, 60, 8))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-6, tilt=-10, pos=(6, 0, 0), a=1., mouth=.3), dict(tilt=30, bend=.5, pos=(-14, 0, 0), mouth=1.), dict(tilt=-16, squash=1.06, a=1., b=1., d=1., eyes='wide'), dict(tilt=38, bend=.8, pos=(-18, 0, 0), mouth=1.), dict(tilt=-12, a=-.6, b=-1., d=-.4, eyes='shut'), (dict(a=1., d=-.6, tilt=5, mouth=.6), dict(a=-.6, d=1., tilt=-5, mouth=.6)), dict(tilt=-6, bend=-1.1, eyes='shut', squash=.86), lambda t: dict(a=.5 * s(t), b=.5 * s(t + .33), d=.5 * s(t + .66), tilt=1.5 * s(t))); return F
