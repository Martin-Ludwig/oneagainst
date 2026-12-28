"""Hat Tipper: a hat that lifts itself, and there is nobody under it."""
from evenfield import *

W, H, OX, OY = SIZE = (150, 146, 80, 12)
MATS = EVEN | {'felt': (R('14203c', '24446c', '3c7098', '70a8c0', 'c4e8ec'), .15, .03)}
REST = BASE | dict(lean=0, big=0., la=(-22, 32), lb=(21, 26), lift=0., tilt=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-20); up = 21 + 15 * p['lift']; D = T @ rot('z', p['tilt']); o = g(0, up, 0); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); hi = 34 + 24 * b
    for s in (-1, 1): q = f.o + T @ np.array([8.5 * s, 2.6 + p['hop'] * .4, 3 + 2. * s]); c.blob(q, (4.6, 3.6, 7), 'berry', R=T @ rot('y', -20)); c.hull(q + T @ np.array([0, 3.2, -2.4]), drum(1.7, 3.6, 14, 3.2), 'bloom', R=T)          # two shoes, and that was all of him
    c.hull(h(0, 0), drum(1.4, 21, 28, 19.6), 'felt', R=D); c.hull(h(0, 1 + hi / 2), drum(hi / 2, 13.4, 26, 15.4), 'felt', R=D); c.hull(h(0, 1.4 + hi), drum(1, 16, 26), 'felt', R=D); c.hull(h(0, -1.6), drum(.5, 12.6, 22), 'berry', R=D)
    for j in range(1 + 2 * int(b > .5)): c.hull(h(0, (5, 34, 50)[j]), drum(3.4 if j == 0 else 2, 14 + 1.1 * j, 26, 14.2 + 1.1 * j), ('honey', 'lilac', 'honey')[j], R=D)
    p['eyes'] in ('shut', 'glad') or [c.blob(h(5.6 * s - 1, 21.4, 12.4), (4.4, 5, 3), 'bloom', R=D) for s in (-1, 1)]; eyes(c, lambda x, y: h(x - 1, 21 + y, 16), 5.4, p['eyes']); m = p['mouth']; [c.mark(h(x - 1, 13.6 - (abs(x) < 2) - m * 2 * (abs(x) < 2), 15), INK, 6) for x in range(-3, 4)]
    for s, e in ((-1, p['la']), (1, p['lb'])): b_ = g(*e, 11); c.blob(b_, (4.8, 4.8, 3.8), 'bloom', R=T); [c.tube([b_, b_ + T @ np.array([-3.4 * 1 + 2.8 * j, 6.4 - abs(j - 1), .6])], [2, 1.7], 'bloom', new=j == 0) for j in range(3)]; c.hull(b_ + T @ np.array([.4, -4.4, 0]), drum(1.1, 4, 14), 'honey', R=T)
    if p['sleep'] >= 0: sleepy(c, h(12, 38, 6), p['sleep'])
    return f.finish(MATS, g(*p['la'], 12), g(*p['la'], 12), g(*p['lb'], 12))


def frames():
    tip = dict(lift=1., tilt=-24, la=(-23, 36), eyes='glad')
    return acts(REST, dict(pos=(-6, 0, 0), lift=.5, tilt=-26, la=(13, 36), lb=(26, 28), eyes='fierce'), dict(pos=(10, 0, 0), lift=.1, tilt=16, la=(-37, 27), lb=(18, 24), eyes='fierce', mouth=1.), dict(pos=(-6, 8, 0), hop=8, lift=1.2, tilt=-14, la=(-20, 46), lb=(20, 46), eyes='fierce'), dict(pos=(11, 0, 0), lift=-.7, tilt=34, la=(-30, 20), lb=(8, 14), eyes='fierce', mouth=1.),
        dict(pos=(-8, 0, 0), lift=.5, tilt=-30, la=(-28, 46), lb=(27, 40), eyes='shut', mouth=1.), (dict(la=(-16, 31), lb=(14, 31), eyes='glad'), dict(la=(-5, 32), lb=(4, 32), eyes='glad')), dict(lift=-1.3, tilt=9, la=(-26, 6), lb=(25, 6), eyes='shut'),
        lambda t: dict(la=(-22, 32 + 9 * max(0, np.sin(6.283 * t)) ** 2), lift=.55 * max(0, np.sin(6.283 * t)) ** 2, tilt=-16 * max(0, np.sin(6.283 * t)) ** 2), dict(tip=[dict(la=(-22, 32)), dict(lift=.5, tilt=-12, la=(-22, 34)), tip, tip]))
