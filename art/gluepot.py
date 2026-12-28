"""Glue Pot: a jar with its brush as a hat. It gets attached to anybody who stands still, and it means that kindly."""
from bottle import *

W, H, OX, OY = SIZE = (140, 134, 70, 12)
MATS = BOTTLE
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-24, 22), lb=(23, 20), brush=0., pull=.3)


def draw(p):
    b = p['big']; k = 1.02 + .16 * b; f, c, T, g = stand(p, SIZE, k, tip=-14); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z)
    for s in (-1, 1): boot(c, f.o + T @ np.array([9 * s, 2, 4]), T, 'plinth', 1.2); c.tube([h(9 * s, 9, 1), f.o + T @ np.array([9 * s, 3, 2])], [3.4], 'corkm')
    r = np.random.default_rng(5)
    for i, x in enumerate((-15, -4, 7, 17)[:2 + 2 * int(b)]): c.tube([h(x, 8, 8), f.o + T @ np.array([x * 1.35, 0, 12])], [1.5, .9], 'glue'); c.blob(f.o + T @ np.array([x * 1.35, .5, 12]), (5, 1.1, 3.6), 'glue')                          # threads down to the floor
    c.hull(h(0, 24), drum(15 * q, 22, 30, 21), 'glassg', R=T); c.hull(h(0, 8), drum(3, 21, 30, 22.4), 'glassg', R=T, new=False); c.hull(h(0, 40), drum(3, 21, 30, 18), 'glassg', R=T, new=False)
    G = facing(c); c.hull(h(-1, 23, 20.4), slab(15.4, 10.6 * q, 1.6, 2), 'creamw', R=T)                                                                                  # its label is its face
    e = lambda x, y: h(-2 + x, 26 + y, 22.6); look(c, e, 5.6, p['eyes'], (1.9, 2.6), worry=.4); snout(c, lambda x, y: h(-2 + x, 20.6 + y, 22.6), p['mouth'], 3, 1.2); [c.blob(h(-2 + 9.4 * s, 21, 22), (2.2, 1.3, .6), 'mustard') for s in (-1, 1)]
    c.hull(h(0, 45), drum(2.6, 20, 30), 'glue', R=T); drip = (-15, -7, 3, 12, 18)
    for i, x in enumerate(drip): z = np.sqrt(max(0, 20.4 ** 2 - x * x)); L = (9, 5, 12, 6, 9)[i] * (1 + .5 * b) + 1.5 * np.sin(p['phase'] * 6.283 + i); c.tube([h(x, 45, z), h(x, 45 - L * .6, z + 1.6), h(x, 45 - L, z + 1.4)], [2.4, 2, 2.6], 'glue', new=i == 0)
    # the brush: as a hat it stands in the glue, in a fight it is taken off
    u = p['brush']; S = T @ rot('z', p['tilt'] + 7 - 0 * u); o = h(1, 49)
    def brush(o, D):
        n = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.new(); [c.tube([n(x, 7, z), n(x * 1.35, -3 - .4 * abs(x), z * 1.3)], [2.2, 1.6], 'corkm', new=False) for x in (-8, -4, 0, 4, 8) for z in (-2, 2)]; c.hull(n(0, 9), slab(11, 4, 4.6, 1.6), 'gold', R=D); c.hull(n(0, 15), drum(3, 6.4, 18, 3), 'teal', R=D); c.tube([n(0, 16), n(0, 24), n(0, 33)], [3.4, 2.6, 3.4], 'teal'); c.hull(n(0, 30.4), disc(.9, 1.6, 12), 'gold', R=D)
    if u < .5: brush(o, S)
    A = mitten(c, h, (*p['la'], 13), (-21, 33, 4), (-6, -3, 2), (3.4, 3), 'glassg', 'glue', T, .9); B = mitten(c, h, (*p['lb'], 11), (21, 33, 4), (6, -3, 2), (3.4, 3), 'glassg', 'glue', T, .9)
    if u >= .5: brush(A + T @ np.array([0, 1, 2]), T @ rot('z', 180 - 90 * u + p['swing'] * 40))
    if p['pull'] > .6: c.tube(bezier([A + (0, -3, 2), lerp(A, B, .3) + (0, -13, 4), lerp(A, B, .7) + (0, -13, 4), B + (0, -3, 2)], 11), [2, 1.2, 2], 'glue')
    if p['sleep'] >= 0: sleepy(c, h(20, 60, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


REST |= dict(swing=0.)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(5, 0, 0), lean=-9, la=(-14, 54), brush=1., swing=-1.6, eyes='fierce'), dict(pos=(-11, 0, 0), lean=12, la=(-38, 26), brush=1., swing=.8, eyes='fierce'), dict(pos=(0, 8, 0), la=(-34, 50), lb=(34, 50), eyes='wide', mouth=.8), dict(pos=(-14, 0, 0), lean=14, la=(-42, 24), lb=(-6, 20), pull=1., eyes='shut', mouth=.6),
                dict(pos=(6, 1, 0), lean=-12, la=(-24, 44), lb=(28, 42), eyes='shut'), (dict(la=(-18, 30), lb=(17, 30), pull=1., eyes='glad'), dict(la=(-6, 30), lb=(6, 30), eyes='glad')), dict(pos=(0, -3, 0), squash=.74, tilt=26, la=(-30, 7), lb=(30, 7), eyes='shut'), lambda t: dict(la=(-24, 22 + 1.4 * s(t)), lb=(23, 20 - 1.4 * s(t))))
