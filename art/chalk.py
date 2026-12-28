"""Chalk: a stick with a pointed mouth. It squeaks exactly when it matters, and every blow costs it a little of itself."""
from threeships import *

W, H, OX, OY = SIZE = (156, 140, 84, 12)
MATS = SHIPS
REST = BASE | dict(lean=0, big=0., tilt=6., la=(-24, 24), lb=(22, 22), dust=0., squeak=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-16); D = T @ rot('z', p['tilt']); o = g(0, 9 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); L = 62 + 16 * b
    for s in (-1, 1): ft = f.o * (1, 0, 1) + T @ np.array([6 * s, 2.4, 4.]) + np.array([0, max(f.o[1], 0), 0]); c.tube([h(4.5 * s, 4), ft], [2], 'board'); c.blob(ft, (4.8, 2.7, 4.6), 'board', R=T)
    n = 14; side = [((np.cos(a), 0, np.sin(a)), 11.4) for a in np.arange(n) * 6.283 / n]; k = np.radians(24); c.hull(h(0, 0), side + [((0, -1, 0), 0), ((-np.sin(k), np.cos(k), .16), L * np.cos(k) - 1)], 'chalky', R=D)                        # worn down to a slope
    c.hull(h(0, 11), [((v[0]), 12.4) for v in side] + [((0, 1, 0), 11), ((0, -1, 0), 11)], 'board', R=D); c.hull(h(0, 19.6), [((v[0]), 13) for v in side] + [((0, 1, 0), 1.6), ((0, -1, 0), 1.6)], 'honey', R=D)       # the paper it came in
    [c.mark(h(x, 11 + y, 13), WHITE, 5) for x, y in ((-5, 2), (-4, 3), (-3, 2), (-4, 1), (0, 3), (0, 2), (0, 1), (4, 3), (5, 3), (5, 2), (4, 1), (5, 0), (4, -1), (5, -1))]
    r = np.random.default_rng(3); [c.mark(h(r.uniform(-9, 9), r.uniform(24, L - 8), 12), -1, 4) for _ in range(26)]; [c.hull(h(x, y, z), slab(2.6, 3, 2), 'chalky', R=D @ rot('z', 30)) for x, y, z in ((10.4, L - 17, 4), (-10.6, 27, 5))]
    e = lambda x, y: h(x - 1, 42 + y, 12.4); eyes(c, e, 4.8, p['eyes'], 1.); m = p['mouth']
    c.new(); [c.blob(h(-1 - 11 * t, 33.6 - .5 * t, 10 + 8 * t), (4.6 * (1 - t) + .8, (2.6 + 2.2 * m) * (1 - t) + .8, 4 * (1 - t) + .8), 'honey', R=D, new=False) for t in np.linspace(0, 1, 9)]; [c.mark(h(-3 - 8 * t, 33.4 - .5 * t, 15 + 5 * t), INK, 5) for t in np.linspace(0, .8, 12)]                      # the pointed mouth
    if b: c.hull(h(-2, L + 1, 0), slab(17, 1.2, 14, .3), 'ink', R=D @ rot('z', 12)); c.hull(h(-1, L - 3, 0), drum(3, 10, 14), 'ink', R=D); c.tube([h(-2, L + 3, 0), h(-17, L - 2, 9), h(-18, L - 12, 9)], [.8], 'honey'); c.blob(h(-18, L - 14, 9), (2, 3.4, 2), 'honey')
    A = mitten(c, g, (*p['la'], 16), solve(T, f.o, h(-10, 27, 4)), (-2, -5, 3), (2, 1.8), 'board', 'chalky', T, .9); B = mitten(c, g, (*p['lb'], 13), solve(T, f.o, h(10, 27, 4)), (2, -5, 3), (2, 1.8), 'board', 'chalky', T, .9)
    if p['squeak'] > .3: q = h(-22, 40, 14); [c.tube([q + T @ np.array([-(3 + 6 * i), 9 - 5 * i + j * 0, 0.]), q + T @ np.array([-(9 + 6 * i), 13 - 6 * i, 0]), q + T @ np.array([-(10 + 6 * i), 6 - 7 * i, 0.]), q + T @ np.array([-(16 + 6 * i), 9 - 7 * i, 0.])], [1.], 'chalky') for i in (0, 2) for j in (0,)]
    if p['dust'] > .2:                                                       # what comes off when it hits something
        r = np.random.default_rng(5); q = A
        for i in range(9): a = r.uniform(0, 6.283); d = r.uniform(5, 17) * p['dust']; c.blob(q + T @ np.array([-4 + d * np.cos(a), 2 + d * .8 * np.sin(a), 3 * np.sin(a * 2)]), r.uniform(2, 4.6) * p['dust'] ** .5, 'chalky')
    if p['sleep'] >= 0: sleepy(c, h(7, L + 5, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), tilt=-12, la=(-12, 46), eyes='fierce'), dict(pos=(10, 0, 0), tilt=20, la=(-46, 26), eyes='fierce', mouth=1., dust=.6), dict(pos=(-8, 0, 0), tilt=-22, la=(-26, 66), lb=(24, 60), eyes='fierce', mouth=1., squeak=1.), dict(pos=(13, 0, 0), tilt=44, la=(-52, 16), lb=(4, 20), eyes='fierce', mouth=1., dust=1.),
        dict(pos=(-9, 0, 0), tilt=-20, la=(-28, 44), lb=(30, 42), eyes='shut', mouth=1.), (dict(la=(-18, 32), lb=(16, 32), eyes='glad'), dict(la=(-8, 34), lb=(6, 34), eyes='glad')), dict(tilt=-14, hop=-3, la=(-26, 5), lb=(24, 5), eyes='shut'), lambda t: dict(tilt=6 + 3 * s(t)))
