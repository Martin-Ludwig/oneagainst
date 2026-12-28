"""Bouquet: flowers that hand themselves over, with a little card."""
from sugarloaf import *

W, H, OX, OY = SIZE = (152, 144, 80, 12)
MATS = SUGAR
REST = BASE | dict(lean=0, big=0., la=(-26, 26), lb=(24, 24), droop=0., swing=0., card=1., spread=0.)
SORTS = ('lilac', 'honey', 'bloom', 'water', 'grape')


def bloom_(c, p, F, r, mat, kind):
    """One flower: round, with six petals, or a bell."""
    c.new()
    if kind == 0: [c.blob(p + F @ np.array([r * .78 * np.cos(a), r * .78 * np.sin(a), 0]), (r * .56, r * .56, r * .4), mat, R=F, new=False) for a in np.arange(6) * 1.047]; c.blob(p + F[:, 2] * r * .4, r * .42, 'honey' if mat != 'honey' else 'wood')
    elif kind == 1: c.blob(p, (r, r * .94, r * .8), mat, R=F); c.tube(bezier([p + F @ np.array([-r * .5, r * .1, r * .74]), p + F @ np.array([0, -r * .6, r * .8]), p + F @ np.array([r * .55, r * .2, r * .74])], 7), [.7], mat); c.tube([p + F @ np.array([-r * .1, r * .4, r * .78]), p + F @ np.array([r * .35, r * .1, r * .8])], [.7], mat)
    else: [c.tube([p + F @ np.array([0, -r * .5, 0]), p + F @ np.array([x * r * .75, r * .7, r * .1])], [r * .62, r * .3], mat, new=x == -1) for x in (-1, 0, 1)]


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04, tip=-12); D = T @ rot('z', p['swing']); o = g(0, 8 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); F = facing(c)
    for q in (-1, 1): ft = f.o + T @ np.array([7.5 * q, 2.2 + p['hop'] * .8, 4]); c.tube([h(4 * q, 5, 0), ft], [1.8], 'husked'); c.blob(ft, (4.8, 2.6, 4.4), 'husked', R=T)            # the stalks are its feet
    c.hull(h(0, 25, 0), drum(20, 6, 14, 21), 'mintp', R=D); c.hull(h(0, 24, 1.2), drum(18, 5.6, 14, 18), 'creamp', R=D)                                                            # paper in two colors
    for i, a in enumerate(np.arange(7) * .5 - 1.5): c.poly([h(20 * np.sin(a) * .9, 41, 20 * np.cos(a) * .9), h(22 * np.sin(a + .25), 52, 22 * np.cos(a + .25)), h(20 * np.sin(a + .5) * .9, 41, 20 * np.cos(a + .5) * .9)], 'mintp', normal=(np.sin(a), .4, np.cos(a)))
    r0 = np.random.default_rng(2); k = 1 + .42 * b; w = p['droop']; X = [(-14, 50, 9, 8.4), (13, 50, 9, 8), (-1, 55, 13, 9.4), (-21, 56, 0, 7), (21, 56, 0, 7.4), (-10, 65, 3, 8.6), (9, 66, 2, 9), (0, 74, -3, 7.6)] + ([(-24, 70, -3, 9), (24, 70, -3, 9), (-13, 82, -3, 9), (13, 83, -3, 9.4), (0, 92, -4, 9)] if b else [])
    for i, (x, y, z, r) in enumerate(X):
        y_ = y - w * (abs(x) * .75 + (y - 46) * .55); x_ = x * (1 + .3 * w + p['spread'] * .25); P = h(x_, y_, z + 9 * w * (y > 60)); c.tube([h(x * .4, 40, z * .4), P], [1.2], 'husked'); bloom_(c, P, F @ rot('z', 20 * r0.uniform(-1, 1)), r, SORTS[i % 5], (0, 1, 0, 2, 1, 1, 0, 2, 0, 1, 0, 1, 0)[i])
    for x, y in ((-26, 47), (26, 46), (-17, 72 - 20 * w), (18, 74 - 20 * w)): c.blob(h(x, y, 2), (3, 7, 1.6), 'husked', R=D @ rot('z', -x * 2.2))
    m = lambda x, y: h(x, 29 + y, 19.5 - (y < -3) * 2.6); eyes(c, m, 5.8, p['eyes']); v = p['mouth']; [c.mark(m(x, -6 + (abs(x) > 1)) - D @ np.array([0, u, 0]), INK, 8) for x in range(-2, 3) for u in ((0, 1) if v > .3 and abs(x) < 2 else (0,))]
    c.hull(h(0, 13, 0), drum(2, 11, 14, 11.6), 'lilac', R=D); bow(c, h(0, 13, 13), D, 1.05, 'lilac')
    A = mitten(c, g, (*p['la'], 17), tuple(np.linalg.solve(T, h(-15, 32, 9) - f.o)), (-1, -4, 3), (1.7, 1.5), 'husked', 'glove', T, .92); B = mitten(c, g, (*p['lb'], 14), tuple(np.linalg.solve(T, h(15, 32, 9) - f.o)), (1, -4, 3), (1.7, 1.5), 'husked', 'glove', T, .92)
    if p['card'] > .5: q = A + T @ np.array([-5., 7, 5]); c.tube([A, q], [.8], 'wood'); K = T @ rot('z', 10); c.hull(q + K @ np.array([0, 4, 0]), slab(7.6, 5.4, .8), 'wax', R=K); [c.mark(q + K @ np.array([x, 4 + y, 1.4]), hexc('7458ac'), 6) for y, l in ((2, 4.6), (-1.4, 3)) for x in np.arange(-l, l, .6)]
    if p['sleep'] >= 0: sleepy(c, h(14, 74 - 26 * w, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames(): return acts(REST, dict(pos=(-6, 0, 0), swing=-12, la=(-14, 46), eyes='fierce'), dict(pos=(10, 0, 0), swing=15, la=(-42, 32), eyes='fierce', mouth=1.), dict(pos=(-7, 3, 0), hop=3, swing=-20, spread=.6, la=(-24, 54), lb=(26, 52), eyes='fierce'), dict(pos=(12, 0, 0), swing=34, spread=1., la=(-44, 36), lb=(-20, 22), eyes='fierce', mouth=1.),
    dict(pos=(-8, 1, 0), swing=-18, droop=.3, la=(-30, 48), lb=(30, 46), eyes='shut', mouth=1.), (dict(la=(-16, 24), lb=(8, 24), eyes='glad', card=0.), dict(la=(-9, 25), lb=(1, 25), eyes='glad', card=0.)), dict(droop=1., swing=10, la=(-26, 8), lb=(26, 8), eyes='shut'), lambda t: dict(swing=3 * np.sin(6.283 * t)),
    dict(offer=[dict(swing=16, pos=(4, 0, 0), la=(-32, 34 + i % 2), lb=(24, 34), eyes='glad') for i in range(4)], shy=[dict(droop=.75, swing=-5, la=(-7, 33 + i % 2), lb=(7, 33 + i % 2), eyes='shut', card=0.) for i in range(4)]))
