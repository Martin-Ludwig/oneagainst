"""Metronome: it practises all day, and it has never hit anybody. Its hand goes to the left and to the right, and there is nothing in between."""
from whiteside import *

W, H, OX, OY = SIZE = (150, 146, 76, 12)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, swing=0., wave=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-14); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 5); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); wd = lambda y: np.interp(y, (0, 80), (27, 11)); dp = lambda y: np.interp(y, (0, 80), (19, 8))
    [c.blob(g(s * 18, 3, z), (5, 3.6, 5), 'gold', R=T) for s in (-1, 1) for z in (10,)]; c.hull(k(0, 6, 0), slab(30, 3, 21, 1.6), 'planks2', R=D)
    c.new(); [c.hull(k(0, y, 0), slab(wd(y), 2.2, dp(y), 1), 'dachs', R=D, new=False) for y in np.arange(10, 81, 3.4)]; c.hull(k(0, 84, 0), slab(12.6, 2.4, 9.4, 1.4), 'planks2', R=D); c.blob(k(0, 89, 0), (4, 3.4, 4), 'gold', R=D)
    # a tall window in the front with a scale, and before it the hand
    z = lambda y: dp(y) + 1.4; c.new(); [c.hull(k(0, y, z(y) - .4), slab(wd(y) * .50, 2, .6), 'hollow', R=D, new=False) for y in np.arange(38, 77, 3)]; [c.mark(k(s * (wd(y) * .5 - u), y, z(y) + .8), hexc('f8dc84'), 6) for y in np.arange(42, 76, 5) for s in (-1, 1) for u in np.arange(0, 2.6, .5)]
    a = np.radians(28 * p['swing']); b = k(0, 38, z(38) + 2); m = lambda r: b + D @ np.array([r * np.sin(a), r * np.cos(a), -r * .10]); c.tube([m(0), m(60)], [1.3, 1], 'silver'); q = m(40); c.hull(q, slab(5, 5, 1.8, 1.4), 'gold', R=D @ rot('z', -np.degrees(a))); c.blob(b, 2.6, 'gold')
    e = p['eyes']; h = lambda x, y: k(x - 1, 25 + y, z(25)); mini(c, h, 0, 3, e if e != 'wide' else 'open', .5 if e not in ('fierce', 'glad') else 0, 1.9 if e != 'wide' else 2.5, 7); [c.mark(h(x, -5 + .08 * x * x - y), INK, 12) for x in np.arange(-3, 3.1, .5) for y in np.arange(0, .7 + 3 * p['mouth'], .5)]
    # the key for winding it up is at its side, and with that it waves
    v = p['wave']; w0 = k(-25, 22, 0); w1 = w0 + G @ np.array([-8 - 10 * v, 30 * v, 4]); c.tube([w0, w1], [1.8], 'gold'); [c.blob(w1 + G @ rot('z', 24 * np.sin(v * 9)) @ np.array([(-3 - 0 * j), 5 * j, 0]), (3.4, 4.6, 2), 'gold', R=G) for j in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, k(14, 88, 6), p['sleep'])
    return f.finish(MATS, w1, w1, k(24, 22))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-7, swing=1., pos=(4, 0, 0)), dict(lean=7, swing=-1., pos=(-6, 0, 0), mouth=.6), dict(squash=1.05, swing=1., eyes='wide'), dict(lean=8, swing=-1., pos=(-7, 0, 0), mouth=.8), dict(lean=-13, swing=1.2, eyes='shut'), (dict(swing=1., eyes='glad'), dict(swing=-1., eyes='glad')), dict(eyes='shut', swing=1.25, tilt=-5, squash=.94), lambda t: dict(swing=1. if t < .5 else -1., tilt=1.2 * (1 if t < .5 else -1)))
    F['wave'] = [REST | dict(wave=1. + .16 * (i % 2), swing=(-1) ** i * .8, eyes='glad', tilt=3 * (-1) ** i) for i in range(4)]; return F
