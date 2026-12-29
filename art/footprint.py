"""Footprint: the print of a boot that got up from the snow and is looking for its foot."""
from whiteside import *

W, H, OX, OY = SIZE = (170, 142, 96, 12)
MATS = QUIET | {'fresh': (R('8ca0d0', 'c0d0ec', 'e8f0fc', 'ffffff'), .1, .03), 'deepb': (R('2c3c78', '44609c', '6c8cc4', '94b4e0'), .05, .03)}
REST = BASE | dict(tilt=0., lean=0, step=0., bend=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['tilt']); o = g(0, 9); b = p['bend']; k = lambda x, y, z=0.: o + D @ np.array([x + .0016 * y * y * b * 6, y * p['squash'], z - .003 * y * y * b * 4], float); st = p['step']
    [c.blob(g(s * 11 + 6 * st * s, 4 + 4 * max(0, st * s), 5), (8, 4.6, 9), 'fresh', R=T) for s in (-1, 1)]
    wide = lambda y: np.interp(y, (0, 5, 20, 34, 42, 58, 78, 92, 99), (12, 17, 18.6, 15, 15, 22, 24.4, 19, 9))
    # a slab of snow in the shape of the sole, and in it the sole itself, deep and blue
    c.new(); [c.hull(k(0, y, 0), slab(wide(y), 1.9, 8, 2), 'fresh', R=D, new=False) for y in np.arange(1, 99, 2.6)]
    c.new(); [c.hull(k(0, y, 8), slab(wide(y) - 5.4, 1.9, .9, .3), 'deepb', R=D, new=False) for y in list(np.arange(5, 33, 2.6)) + list(np.arange(43, 95, 2.6))]
    [c.mark(k(x, y + j, 9.4), hexc('34508c'), 5) for y in (13, 21, 86, 78) for x in np.arange(-wide(y) + 9, wide(y) - 8.6, .5) for j in (0, .6, 1.2, 1.8)]
    e = p['eyes']; h = lambda x, y: k(x, 62 + y, 9.6); L = {'open': WHITE}; F = facing(c)
    for s in (-1, 1):
        q = h(7 * s, 3); m = lambda u, v, col, z=12: c.mark(q + F @ np.array([u, v, 0.]), col, z)
        if e in ('shut', 'glad'): [m(u, (2 - abs(u) * .6) * (1 if e == 'glad' else -1) + j, WHITE) for u in np.arange(-3.4, 3.5, .5) for j in (0, .5, 1)]
        else: r = 4.4 if e != 'wide' else 5.4; [m(u, v, WHITE) for u in np.arange(-r, r + .1, .5) for v in np.arange(-r, r * (1 if e != 'fierce' else .3 - .5 * u * s / r) + .1, .5) if np.hypot(u, v) <= r]; [m(u - 1, v - 1.4, INK, 14) for u in np.arange(-1.6, 1.7, .5) for v in np.arange(-2, 2.1, .5)]                         # it looks at the ground, where it would have to be
    n = p['mouth']; [c.mark(h(x, -8 + .05 * x * x - y), WHITE, 12) for x in np.arange(-3.4 - n, 3.5 + n, .5) for y in np.arange(0, .9 + 3.6 * n * (1 - (x / 5) ** 2), .5)]
    r = np.random.default_rng(3); [c.blob(k(s * (wide(y) - 1), y, 4), (3, 2.4, 3), 'fresh', R=D, new=False) for s, y in zip((-1, 1, 1, -1, 1), (22, 60, 14, 74, 86))]
    if p['sleep'] >= 0: sleepy(c, k(6, 104, 6), p['sleep'])
    return f.finish(MATS, k(-22, 50, 8), k(-22, 50, 8), k(0, 62, 8))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(tilt=-10, step=-.5, eyes='fierce'), dict(tilt=20, step=.8, pos=(-12, 0, 0), eyes='fierce', bend=-.3), dict(squash=1.07, step=1., tilt=-6, eyes='wide'), dict(tilt=30, pos=(-16, 0, 0), eyes='fierce', mouth=1., step=1.), dict(tilt=-12, eyes='shut', squash=.94), (dict(tilt=5, eyes='glad', step=.6), dict(tilt=-5, eyes='glad', step=-.6)), dict(tilt=-14, eyes='shut', squash=.8), lambda t: dict(step=.4 * s(t), tilt=2 * s(t)))
