"""Hole Punch: it bites a hole into everything, for a hole is a souvenir. What it has bitten out trickles from its other end."""
from mountain import *

W, H, OX, OY = SIZE = (170, 130, 84, 12)
MATS = HUSH
REST = BASE | dict(lean=0, big=0., bite=.45, la=(-4, 14), sheet=0.)
DOTS = ('fcf4dc', 'f0c860', '60bcb0', 'dcb0dc', 'a8d0f0')


def draw(p):
    b = p['big']; k = 1 + .2 * b; f, c, T, g = stand(p, SIZE, 1.04 * k, tip=-22); o = g(0, 13); q = p['squash']; h = lambda x, y, z=0.: o + T @ np.array([x, y * q, z], float); hop = np.sin(p['phase'] * 6.283)
    for x, z in ((-15, -7), (15, -7)): boot(c, f.o + T @ np.array([x, 2, z]), T, 'enamel', .9)
    for x, z in ((-13, 9), (14, 9)): c.tube([h(x, -3, z * .8), f.o + T @ np.array([x, 4, z])], [2.6], 'metalp'); boot(c, f.o + T @ np.array([x, 2, z]), T, 'enamel', 1.05)
    c.hull(h(1, 0), slab(27, 4.4, 14, 2.4), 'enamel', R=T); c.hull(h(1, 4.6), slab(25, 1, 12.4, .6), 'metalp', R=T)                                  # the lower jaw is the box in which the confetti lies
    J = T @ rot('z', -52 * p['bite']); a = h(22, 9); j = lambda x, y, z=0.: a + J @ np.array([x, y, z], float)                                 # the upper jaw
    c.hull(h(20, 11), slab(7, 9, 10.5, 3), 'metalp', R=T); c.tube([h(20, 13, -12.6), h(20, 13, 12.6)], [2.8], 'gold')
    for z in (-6.5, 6.5): c.tube([j(-34, 4, z), j(-34, -5.5, z)], [2.6, 2.4], 'metalp'); c.tube([j(-34, -5.5, z), j(-34, -6.6, z)], [3], 'gold')            # its two teeth
    c.hull(j(-22, 7), slab(24, 5, 13.4, 3.6), 'enamel', R=J); c.hull(j(-20, 12.4), slab(18, 1.6, 9.6, 1), 'mustard', R=J)
    e = lambda x, y: j(-28 + x * .95, 8 + y * .8, 13.8); eyes(c, e, 6, p['eyes'])
    if p['mouth'] > .5 or p['sheet'] > 0 or b:                               # a ticket hangs between its teeth
        t = h(-24, 7, 2); G = T @ rot('z', -10 + 5 * hop); c.hull(t, slab(13, .7, 9, .3), 'creamw', R=G); [c.blob(t + G @ np.array([x, 1, z]), (2, .5, 2), 'nose', R=G) for x, z in ((-8, -3), (-8, 4), (-1, 4))]
        if b: G = T @ rot('z', 6 - 4 * hop); t = h(-20, 11, 0); c.hull(t, slab(12, .7, 9, .3), 'mustard', R=G); c.blob(t + G @ np.array([-7, 1, 3]), (2, .5, 2), 'nose', R=G)
    rng = np.random.default_rng(3)
    for i in range(7 + 6 * int(b)):                                               # what it has already eaten
        t = (i / 7 + p['phase']) % 1; x = 29 + 9 * t + rng.uniform(-1, 1); y = max(-9.5, 3 - 15 * t * t); c.hull(h(x, y, rng.uniform(2, 11)), disc(.5, 2.1, 12), ('creamw', 'mustard', 'teal', 'plum')[i % 4], R=facing(c) @ rot('y', 90 - 25 * (i % 3)))
    if p['sleep'] >= 0: sleepy(c, h(6, 30, 6), p['sleep'])
    A = j(-34, -4, 0); return f.finish(MATS, A, A, h(24, 6))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), lean=-12, bite=1.05, eyes='fierce'), dict(pos=(15, 0, 0), lean=9, bite=.02, eyes='fierce', sheet=1.), dict(pos=(-4, 6, 0), lean=-22, bite=1.4, eyes='fierce'), dict(pos=(19, 0, 0), lean=15, squash=.92, bite=0., eyes='fierce', sheet=1.),
                dict(pos=(-7, 2, 0), lean=-16, bite=.75, eyes='shut'), (dict(bite=.6, eyes='glad'), dict(bite=.08, eyes='glad')), dict(pos=(0, -7, 0), squash=.94, bite=0., eyes='shut'), lambda t: dict(bite=.42 + .1 * s(t)))
