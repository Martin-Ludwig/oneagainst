"""Doorbell: it never rings first, that would be pushy."""
from evenfield import *

W, H, OX, OY = SIZE = (140, 124, 76, 12)
MATS = EVEN | {'brassy': (R('5c3410', '9c6420', 'd8a438', 'fcdc78', 'fffce0'), .95, -.10)}
REST = BASE | dict(lean=0, big=0., la=(-23, 26), lb=(22, 25), ring=0., press=0., kick=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1. + .12 * b, tip=-26, base=4); t = p['phase'] * 6.283
    for s in (-1, 1): k = p['kick'] * (s < 0); ft = f.o + T @ np.array([7 * s - 26 * k, 2.4 + 22 * k, 3. + 4 * k]); c.tube([g(6.6 * s, 17, 0), lerp(g(6.6 * s, 17, 0), ft, .5) + T @ np.array([-1.4, 1, 2.]), ft], [2.4, 2.2, 2], 'steel'); c.blob(ft + T @ np.array([-2.4, -.4, 2.]), (5.6, 2.7, 4), 'lilac', R=T); c.blob(ft + T @ np.array([-5.4, 2.4, 3.]), 1.7, 'bloom')         # slippers, somebody is at home
    c.hull(g(0, 32, 0), slab(15.4, 17, 7, 3), 'trunk', R=T); c.hull(g(0, 32, 6), slab(13, 14.6, 3, 2.4), 'mintp', R=T); c.hull(g(0, 32, 9), slab(10.6, 12.4, 1.4, 1.6), 'brassy', R=T)
    for x in (-8.4, 8.4): [(c.blob(g(x, y, 10.6), 1, 'trunk'), c.mark(g(x, y, 12), WHITE, 5)) for y in (22, 42)]
    z = 13 - 3 * p['press']; ring(c, g(0, 28, 10.4), T[:, 0], T[:, 1], 5.4, 1.2, 'brassy', 21); c.blob(g(0, 28, z), (4.2, 4.2, 3), 'bloom', R=T); eyes(c, lambda x, y: g(x, 36 + y, 11), 5, p['eyes']); m = p['mouth']; [c.mark(g(x, 20.8 - (abs(x) < 2) - m * (abs(x) < 2), 11), INK, 6) for x in range(-3, 4)]                                 # the button is its nose
    j = np.sin(t * 6) * p['ring']
    for s in (-1, 1): q = g(9.6 * s + j, 55, 2); c.tube([g(8 * s, 47, 1), q], [2], 'steel'); D = T @ rot('z', -20 * s - 5 * j); c.blob(q, (9.6, 8.4, 9), 'brassy', R=D); c.hull(q + D @ np.array([0, -4.8, 0]), drum(1.4, 9.8, 22, 9.4), 'brassy', R=D); c.blob(q + D @ np.array([0, 8.6, 0]), 1.8, 'steel')
    hx_ = 6.6 * np.sin(t * 6 + 1.4) * p['ring']; c.tube([g(0, 47, 2), g(hx_ * .6, 57, 5), g(hx_, 64, 6)], [1.2], 'steel'); c.blob(g(hx_, 64.6, 6), 3, 'steel')
    if p['ring'] > .3:
        for s in (-1, 1): [c.tube([g(s * (22 + 5 * i) + s * 2.4 * np.cos(a), 57 + (9 + 3 * i) * np.sin(a), 4) for a in np.linspace(-.8, .8, 6)], [1], 'bloom') for i in range(2)]
    for s, e in ((-1, p['la']), (1, p['lb'])): mitten(c, g, (*e, 12), (14 * s, 34, 4), (2.6 * s, -4, 3), (1.8, 1.6), 'steel', 'creamp', T)
    if b: q = g(13, 48, 10); d = T @ np.array([-.72, .5, .5]); c.tube([q, q + d * 10], [2.4, 3], 'steel'); c.hull(q + d * 16, disc(6, 10.6, 24), 'brassy', R=np.stack([d, T[:, 1], np.cross(d, T[:, 1])], 1)); c.hull(q + d * 22.4, disc(.6, 8.6, 22), 'berry', R=np.stack([d, T[:, 1], np.cross(d, T[:, 1])], 1))           # the loudest one speaks through a horn
    if p['sleep'] >= 0: sleepy(c, g(10, 64, 6), p['sleep'])
    return f.finish(MATS, g(*p['la'], 12), g(*p['la'], 12), g(*p['lb'], 12))


def frames(): return acts(REST, dict(pos=(-6, 0, 0), lean=-12, la=(-4, 44), eyes='fierce'), dict(pos=(9, 0, 0), lean=14, la=(-36, 32), eyes='fierce', mouth=1., ring=.5), dict(pos=(-6, 2, 0), lean=-20, la=(-24, 48), lb=(26, 44), eyes='fierce', ring=.7), dict(pos=(7, 0, 0), lean=-12, kick=1., la=(-22, 44), lb=(26, 36), eyes='fierce', mouth=1.),
    dict(pos=(-8, 0, 0), lean=-18, la=(-28, 42), lb=(28, 42), eyes='shut', mouth=1., press=1., ring=1.), (dict(la=(-15, 31), lb=(13, 31), eyes='glad', ring=1.), dict(la=(-5, 32), lb=(2, 32), eyes='glad', ring=1., squash=1.04)), dict(pos=(0, -9, 0), lean=7, squash=.94, la=(-23, 14), lb=(23, 14), eyes='shut', press=1.), lambda t: dict(la=(-23, 26 + 1.5 * np.sin(6.283 * t))))
