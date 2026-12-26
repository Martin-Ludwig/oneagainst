"""Raised Hand: a glove that votes for everything."""
from evenfield import *

W, H, OX, OY = SIZE = (146, 136, 86, 12)
MATS = EVEN | {'glove': (R('30245c', '54449c', '8878cc', 'c0b4f0', 'f4f0ff'), .15, .06), 'palm': (R('443878', '6c5cb0', 'a094dc', 'd4ccf8', 'fcfaff'), .1, .08)}
REST = BASE | dict(lean=0, big=0., fold=0., thumb=0., fist=0., spread=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, .98 + .06 * b, tip=-20); t = p['phase'] * 6.283; up = 9 * b
    if b: c.hull(f.o + T @ np.array([0, 3.4, 0]), slab(19, 1.8, 13, .8), 'trunk', R=T); [c.tube([f.o + T @ np.array([x, 3, z]), f.o + T @ np.array([x * 1.15, 0, z * 1.1])], [2], 'trunk') for x in (-15, 15) for z in (-9, 9)]; g0 = g; g = lambda x, y, z=0.: g0(x, y, z) + (0, 5, 0)           # the highest one stands on a stool
    c.hull(g(0, 7, 0), drum(6.6, 14.6, 26, 12.6), 'glove', R=T); [ring(c, g(0, y, 0), T[:, 0], T[:, 2], r, 1.5, m, 33) for y, r, m in ((1.6, 14.6, 'palm'), (13, 13, 'mintp'))]
    for i in range(9): a = i * .7 - 2.8; q = g(13.8 * np.sin(a), 7.4, 13.8 * np.cos(a)); c.tube([q - T[:, 1] * 3.6, q + T[:, 1] * 3.6], [.7], 'palm')
    c.blob(g(0, 30, 0), (16.4, 18.4, 9.6), 'glove', R=T); c.blob(g(0, 29, 2.4), (13.6, 15, 9), 'palm', R=T)
    k = p['fold']; fi = p['fist']
    for i, (x, L) in enumerate(((-11.4, 17), (-4, 22), (3.6, 21), (10.8, 15))):                                                                 # four fingers with seams, and they can bow down to the thumb
        a = g(x, 43 - abs(x) * .22, 0); d = T @ np.array([x * .02 * (1 + 1.4 * p['spread']) + .03 * np.sin(t + i), 1, .12]); L += up; n = T[:, 2]; m1 = a + d * L * .5 * (1 - .3 * fi) + n * (5 * k + 6 * fi); e = lerp(a + d * L, a + n * 17 - T[:, 1] * 3, k); e = lerp(e, a + n * 11 - T[:, 1] * 5, fi); c.tube([a - d * 4, a + d * 2, m1, e], [5, 4.8, 4.6, 4], 'glove'); [c.mark(lerp(a, m1, q) + n * 5, 1.6, 3) for q in (.1, .4, .7, 1)]
    a = g(14, 27, 3); e = lerp(g(29, 37, 4 + np.sin(t)), g(9, 32, 17), p['thumb']); c.tube([a, lerp(a, e, .5) + T @ np.array([3, -3, 1.]), e], [5.6, 5.2, 4.2], 'glove')
    [c.mark(g(15.4 * np.sin(a), 29 + 17 * np.cos(a), 5), -2, 5) for a in np.arange(.5, 5.8, .16)]; eyes(c, lambda x, y: g(x, 31 + y, 11), 5.6, p['eyes']); m = p['mouth']; [c.mark(g(x, 25 - (abs(x) < 2) - m * (abs(x) < 2), 11), INK, 6) for x in range(-3, 4)]; [c.blob(g(10 * s, 26, 8.4), (2.2, 1.4, .8), 'lilac', R=T) for s in (-1, 1)]
    q = g(-11, 14, 13); c.hull(q, slab(5.4, 4, .5, .4), 'bloom', R=T @ rot('z', 12)); [c.mark(q + T @ rot('z', 12) @ np.array([x, y, 1.2]), INK, 4) for x, y in ((-3, 0), (-2, -1), (-1, 0), (0, 1), (1, 2), (-3, -3), (-1, -3), (1, -3), (3, -3))]                                    # its ballot has always been filled in
    if p['sleep'] >= 0: sleepy(c, g(8, 58, 8), p['sleep'])
    return f.finish(MATS, g(-8, 60, 6), g(-8, 66, 6), g(26, 36, 6))


def frames(): return acts(REST, dict(pos=(-7, 0, 0), lean=-20, eyes='fierce', fist=.8, thumb=.6), dict(pos=(12, 0, 0), lean=38, eyes='fierce', fist=1., thumb=.8, mouth=1.), dict(pos=(-6, 6, 0), lean=-24, eyes='fierce', spread=1.6, squash=1.08), dict(pos=(11, 0, 0), lean=58, eyes='fierce', mouth=1., spread=1., squash=.92),
    dict(pos=(-8, 0, 0), lean=-18, eyes='shut', mouth=1., spread=2.), (dict(eyes='glad', spread=.6, fold=.2), dict(eyes='glad', fold=.85, thumb=1., squash=.98)), dict(pos=(0, 0, 0), lean=0, squash=.76, eyes='shut', fold=.75, spread=.8), lambda t: dict(spread=.4 * np.sin(6.283 * t)))
