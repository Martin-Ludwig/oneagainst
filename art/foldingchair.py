"""Folding Chair: it offers itself to everybody, and folds as soon as somebody sits."""
from evenfield import *

W, H, OX, OY = SIZE = (156, 146, 82, 12)
MATS = EVEN
REST = BASE | dict(lean=0, big=0., la=(-27, 26), lb=(24, 30), fold=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-8); k = p['fold']; Y = T @ rot('y', -38); o = f.o + T @ np.array([3., p['hop'], 0]); w = 13.5
    P = lambda x, y, z=0.: o + Y @ np.array([x, y, z], float)                                   # x: to its side, z: where it looks
    a = np.radians(lerp(38, 7, k)); L = 50; top = np.array([L * np.cos(a), -np.sin(a) * L])      # two frames that cross, and close like scissors
    back = lambda x, t: P(x, L * t * np.cos(a) * 1.32, 14 * np.sin(a) * 2 - L * t * np.sin(a) * 1.05); front = lambda x, t: P(x, L * t * np.cos(a) * .72, -13 * np.sin(a) * 2 + L * t * np.sin(a) * 1.1)
    for s in (-1, 1): c.tube([back(w * s, 0), back(w * s, 1)], [2.4], 'trunk'); c.tube([front((w - 3.4) * s, 0), front((w - 3.4) * s, .86)], [2.2], 'trunk'); c.blob(back(w * s, 1), 2.8, 'honey')
    c.tube([front(-w + 3, .12), front(w - 3, .12)], [1.6], 'trunk'); u = back(0, .8) - back(0, .5); u /= np.linalg.norm(u); n = np.cross(Y[:, 0], u); R_ = np.stack([Y[:, 0], u, n], 1); m = back(0, .84) + n * 1.4; c.hull(m, slab(w, 10.6, 2, 1.4), 'mintp', R=R_)       # the back of it is its face
    q = lerp(o + Y @ np.array([0, 25., 3.]), back(0, .48) + n * 5, k); s_ = rot('x', -76 * k); S = Y @ s_; c.hull(q, slab(w - .6, 2, 12, 1.2), 'mintp', R=S); c.hull(q + S @ np.array([0, 2.2, 0]), slab(w - 3, .8, 10, .6), 'bloom', R=S)
    F = facing(c); eyes(c, lambda x, y: m + R_ @ np.array([x, 1.6 + y, 2.2]), 5.4, p['eyes']); v = p['mouth']; [c.mark(m + R_ @ np.array([x, -4.6 + (abs(x) > 1.6) - 2 * v * (abs(x) < 2), 2.4]), INK, 6) for x in np.arange(-3, 3.1, 1)]
    for s, e in ((-1, p['la']), (1, p['lb'])): mitten(c, g, (*e, 13), tuple(np.linalg.solve(T, back(w * s, .72) - f.o)), (1.6 * s, -4, 3), (1.9, 1.7), 'trunk', 'bloom', T)
    if b:                                                                                       # the kindest one has a cushion, and shade for two
        c.blob(q + S @ np.array([0, 4.6, 0]), (w - 1, 3.8, 10.6), 'lilac', R=S); j = back(w, .9); t = j + np.array([0, 44., 0]) + T @ np.array([-9., 0, 0]); c.tube([j, t], [1.4], 'trunk'); [c.poly([t, t + T @ np.array([31 * np.cos(x0), -11, 31 * np.sin(x0) * .8]), t + T @ np.array([31 * np.cos(x0 + .7854), -11, 31 * np.sin(x0 + .7854) * .8])], ('honey', 'bloom')[i % 2], normal=(np.cos(x0) * .4, .9, np.sin(x0) * .4)) for i, x0 in enumerate(np.arange(8) * .7854)]; c.blob(t, 2.4, 'honey')
    if p['sleep'] >= 0: sleepy(c, back(6, 1.1), p['sleep'])
    return f.finish(MATS, g(*p['la'], 13), g(*p['la'], 13), g(*p['lb'], 13))


def frames(): return acts(REST, dict(pos=(-6, 0, 0), fold=.45, la=(-8, 44), lb=(26, 40), eyes='fierce'), dict(pos=(11, 0, 0), fold=.05, la=(-40, 30), eyes='fierce', mouth=1.), dict(pos=(-5, 9, 0), hop=9, la=(-26, 50), lb=(28, 50), eyes='fierce', mouth=1., fold=-.15), dict(pos=(13, 0, 0), fold=1., la=(-24, 30), lb=(12, 28), eyes='fierce'),
    dict(pos=(-8, 2, 0), fold=.35, la=(-30, 46), lb=(28, 46), eyes='shut', mouth=1.), (dict(la=(-17, 30), lb=(4, 30), eyes='glad'), dict(la=(-9, 31), lb=(-2, 31), eyes='glad')), dict(fold=1., la=(-19, 14), lb=(16, 12), eyes='shut'),
    lambda t: dict(la=(-27, 26 + 2 * np.sin(6.283 * t)), fold=.03 * np.sin(6.283 * t)), dict(offer=[dict(la=(-20, 30 - 4 * (i % 2)), lb=(26, 32), eyes='glad') for i in range(4)]))
