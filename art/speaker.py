"""Madam Speaker: a goose with a little bell who has been looking for a no for a year."""
from evenfield import *

W, H, OX, OY = SIZE = (204, 172, 118, 12)
MATS = EVEN | {'goose': (R('7884a8', 'acb8cc', 'dce0e4', 'fcf8f0', 'ffffff'), .1, -.02), 'beaky': (R('7c4410', 'b87420', 'e8a838', 'fcd878', 'fff4c4'), .5, .02), 'oak': (R('2c1824', '583430', '8c5c40', 'c09060', 'ecd098'), .35, .02), 'robe': (R('241c4c', '40347c', '6c5cb0', 'a498dc', 'e4dcfc'), .1, .02), 'brassy': (R('5c3410', '9c6420', 'd8a438', 'fcdc78', 'fffce0'), .95, -.06)}
# neck: how far it is stretched, bow: how far it comes over the desk, wa, wb: the wings (0 on the desk, 1 up), bell: 0 it stands, 1 in her wing, 2 it has fallen, papers: how high they fly
REST = BASE | dict(lean=0, neck=.5, bow=0., wa=(-30, 53), wb=(30, 53), bell=0., papers=0., tears=0., hug=0., ring=0.)


def bell(c, q, T, k=1.):
    c.hull(q, drum(3.4 * k, 5.6 * k, 20, 3.4 * k), 'brassy', R=T); c.hull(q + T[:, 1] * -3.6 * k, drum(1. * k, 6.6 * k, 20), 'brassy', R=T); c.blob(q + T[:, 1] * 3.4 * k, (3.4 * k, 2 * k, 3.4 * k), 'brassy', R=T, new=False); c.tube([q + T[:, 1] * 5 * k, q + T[:, 1] * 10 * k], [1.5 * k], 'oak'); c.blob(q + T[:, 1] * 11 * k, 2.1 * k, 'oak'); c.blob(q - T[:, 1] * 5 * k, 1.5 * k, 'steel')


def desk(c, f, T0, p):
    """A broad lectern with two columns, a slot for ballots and wheels, because the foes of this ring come forward."""
    d = lambda x, y, z=0.: f.o * (1, 0, 1) + T0 @ np.array([x, y, z], float); c.hull(d(0, 25, 12), slab(33, 20, 9, 1), 'oak', R=T0); c.hull(d(0, 5.4, 12), slab(37, 2.6, 12, .8), 'oak', R=T0); c.hull(d(0, 46.4, 11), slab(40, 2.4, 14, 1), 'oak', R=T0); c.tube([d(-39, 46.4, 24.6), d(39, 46.4, 24.6)], [1.1], 'honey')
    for x in (-28, 28): c.hull(d(x, 26, 21), drum(17, 3.4, 14), 'creamp', R=T0); [c.hull(d(x, y, 21), drum(1.4, 4.8, 14), 'honey', R=T0) for y in (9, 43)]; [c.tube([d(x + k, 12, 24.2), d(x + k, 40, 24.2)], [.5], 'oak', new=False) for k in (-1.4, 1.4)]
    c.hull(d(0, 27, 21.4), slab(19, 13, .8, .6), 'mintp', R=T0); [c.tube([d(-19 * s, 27 - 13, 22.6), d(-19 * s, 27 + 13, 22.6)], [.9], 'honey') for s in (-1, 1)]; [c.tube([d(-19, 27 + 13 * s, 22.6), d(19, 27 + 13 * s, 22.6)], [.9], 'honey') for s in (-1, 1)]
    for s in (-1, 1):                                                                                                                            # two hands that shake, carved in the middle
        c.tube([d(14 * s, 26, 23), d(5 * s, 27, 23.6)], [2.4, 2.6], 'creamp'); c.tube([d(16 * s, 26, 23), d(13 * s, 26, 23)], [3.2], ('robe', 'honey')[s > 0])
    c.blob(d(0, 27.4, 24), (4.4, 3.4, 1.8), 'creamp', R=T0); [c.mark(d(x, 28.6 - .5 * abs(x), 26), -2, 3) for x in (-2, 0, 2)]; [c.mark(d(x, y, 22.6), 1.4, 3) for x, y in ((-15, 36), (15, 36), (-15, 18), (15, 18))]; c.tube([d(-6, 35.6, 22.6), d(6, 35.6, 22.6)], [1.1], 'berry')
    [(c.hull(d(x, 2.6, z), disc(1.4, 3, 12), 'steel', R=T0 @ rot('y', 90))) for x in (-31, 31) for z in (22,)]
    for i in range(4): c.hull(d(-24 + i * .7, 49.6 + 1.3 * i, 9 - i * .4), slab(7.4, .6, 5.4, .2), 'bloom', R=T0 @ rot('y', 9 * i - 12))
    c.hull(d(25, 51, 6), slab(7, 2, 5.4, .5), 'robe', R=T0 @ rot('y', 14)); c.hull(d(25, 54.6, 6), slab(6, 1.6, 5, .5), 'honey', R=T0 @ rot('y', -8)); c.hull(d(14, 52, 15), drum(3.6, 2.6, 14, 3), 'glass'); return d


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-22, base=30); t = p['phase'] * 6.283; T0 = facing(c, 0, -22); d = desk(c, f, T0, p); n = p['neck']; b = p['bow']
    c.blob(g(2, 45, -10), (23, 25, 17), 'goose', R=T); c.blob(g(0, 47, -6), (21, 21, 16), 'robe', R=T); [c.tube([g(-3 * s, 62, 6), g(-9 * s, 46, 11)], [2], 'honey') for s in (-1, 1)]
    top = g(-1 - 30 * b, 88 + 16 * n - 36 * b, 10 + 16 * b); L = bezier([g(0, 58, -5), g(13 - 6 * b, 74 + 6 * n, -3), g(9 - 18 * b, 84 + 10 * n + 4 * b, 0), top], 16); c.tube(L, [10, 7.4, 6.4, 6.6], 'goose'); [c.mark(L[i] + T @ np.array([x, 0, 6.4]), -1.2, 3) for i in range(3, 14, 2) for x in (-3, 1, 4)]
    for i in range(15): a = i / 15 * 6.283; q = g(1 + 13 * np.cos(a), 63 + 1.6 * np.sin(3 * a), -4 + 13 * np.sin(a)); c.blob(q, (4.4, 3.2, 4.4), ('bloom', 'creamp')[i % 2]); c.blob(q - T[:, 1] * 3, (3.6, 2.4, 3.6), 'bloom')               # a ruff
    N = T @ rot('z', p['nod'] + 26 * b); h = lambda x, y, z=0.: top + N @ np.array([x, y, z], float); c.blob(h(0, 2), (11, 10, 10), 'goose', R=N); m = p['mouth']; c.tube([h(-3, 1, 7), h(-12, 0 + 1.4 * m, 10), h(-20, -2.4 + 2 * m, 12)], [5.4, 4, 2.2], 'beaky'); c.tube([h(-4, -3, 7), h(-12, -4 - 4 * m, 9), h(-17, -5 - 6 * m, 10)], [3.6, 2.8, 1.6], 'beaky'); m > .4 and c.blob(h(-9, -2, 9), (4, 2.4 + m, 3), 'berry', R=N); c.mark(h(-14, 2 + m, 14.6), INK, 5)
    F = N; e = lambda x, y: h(x - 1, y + 5, 10.4); eyes(c, e, 5, p['eyes'])
    for s in (-1, 1): ring(c, h(-1 + 5 * s, 5, 10), N[:, 0], N[:, 1], 4.4, .7, 'honey', 21)                                              # glasses on a chain
    c.tube([h(3.8, 5, 10), h(12, 2, 2), g(12, 66, 2)], [.6], 'honey')
    for i, (x, y) in enumerate(((3, 10), (6, 8), (0, 11))): c.tube([h(x, y, 0), h(x + 5 + 2 * i, y + 6 - i, -2 + 0 * s), h(x + 9 + i, y + 4 - 2 * i, -3)], [2.4, 2, .8], 'goose')
    if p['tears']: [c.blob(e(5.4 * s, -5 - 4 * k + s), (1.2, 1.7, 1), 'water') for s in (-1, 1) for k in (0, 1)]
    for s, w in ((-1, p['wa']), (1, p['wb'])):
        a = g(17 * s, 56, -2); q = g(*w, 14); mid = lerp(a, q, .5) + T @ np.array([9 * s, 2, 2.])
        for i in range(4): c.tube([a - T[:, 1] * 2.6 * i, mid + T @ np.array([1.6 * i * s, -3.4 * i, -1.2 * i]), q + T @ np.array([(3.4 * i - 2) * s, 2 - 3.2 * i, -1.4 * i])], [6, 5.4, 2.6], 'goose', new=True)
        c.tube([a, lerp(a, mid, .8)], [7.6, 7], 'robe'); ring(c, lerp(a, mid, .86), T[:, 1], T[:, 2], 6, 1.6, 'honey', 21)
    if p['bell'] < .5: bell(c, d(-7, 54.6, 15), T0)
    elif p['bell'] < 1.5: q = g(*p['wa'], 18) + T @ np.array([-3, -5, 0]); bell(c, q, T @ rot('z', 34 + 20 * np.sin(t * 3)), 1.1)
    else: bell(c, f.o * (1, 0, 1) + T0 @ np.array([-47, 5.4, 26.]), T0 @ rot('z', 98), 1.1)
    if p['ring']: q = g(*p['wa'], 18); [c.tube([q + T @ np.array([-(13 + 5 * i) * np.cos(a), (10 + 4 * i) * np.sin(a) - 6, 2]) for a in np.linspace(-.7, .7, 6)], [1], 'bloom') for i in range(2)]
    for i in range(int(9 * min(1, p['papers']))): a = i * 2.4; q = d(-14 + 34 * np.cos(a), 54 + (12 + 5 * i) * p['papers'], 18 + 6 * np.sin(a)); V = T0 @ rot('z', 40 * np.sin(a * 3)) @ rot('x', 50 * np.cos(a)); c.hull(q, slab(4.6, 5.8, .5, .2), 'bloom', R=V); [c.mark(q + V @ np.array([x, y, 1]), INK, 3) for x, y in ((-2, 0), (-1, -1), (0, 0), (1, 1), (2, 2))]
    if p['hug']: q = h(-13, -9, 13); c.hull(q, slab(8.4, 6.4, .7, .4), 'creamp', R=T0 @ rot('z', 8)); [c.tube([q + T0 @ np.array([-3 * s, -3, 1.6]), q + T0 @ np.array([3 * s, 3, 1.6])], [.9], 'berry') for s in (-1, 1)]                                        # the first cross at no that she has ever seen
    if p['sleep'] >= 0: sleepy(c, h(8, 14, 4), p['sleep'])
    return f.finish(MATS, g(*p['wa'], 16), g(p['wa'][0] - 4, p['wa'][1], 16), g(*p['wb'], 16))


def frames():
    F = acts(REST, dict(lean=-6, neck=.8, wa=(-22, 82), bell=1., eyes='fierce'), dict(lean=6, neck=.5, wa=(-52, 62), bell=1., ring=1., eyes='fierce', mouth=.7, pos=(5, 0, 0)), dict(lean=-5, neck=1.35, wa=(-40, 100), wb=(44, 98), bell=0., papers=.5, eyes='fierce', mouth=.6), dict(lean=4, neck=.2, bow=1., wa=(-46, 52), wb=(34, 52), papers=1.4, eyes='fierce', mouth=1., pos=(7, 0, 0)),
        dict(lean=-9, neck=.9, wa=(-36, 72), wb=(38, 74), eyes='shut', mouth=1., papers=.4, pos=(-6, 0, 0)), (dict(wa=(-34, 80), wb=(36, 80), eyes='glad', neck=1.1), dict(wa=(-7, 84), wb=(5, 84), eyes='glad', neck=1.2)), dict(bow=.9, neck=-.2, eyes='shut'), lambda t: dict(neck=.5 + .08 * np.sin(6.283 * t), nod=3 * np.sin(6.283 * t)))
    for k in ('wind', 'slash'): F[k] = [q | dict(bell=1. if q['bell'] > .3 else 0.) for q in F[k]]
    F['joy'] = [REST | dict(neck=1.1 + .1 * (i % 2), wa=(-13, 88 + 2 * (i % 2)), wb=(17, 86), bell=2., eyes='wide', mouth=1., tears=1., phase=i / 4) for i in range(4)]; F['down'] = F['down'][:2] + [REST | dict(neck=.4, bow=.55, wa=(-24, 62), wb=(22, 62), bell=2., eyes='shut', hug=1.), REST | dict(neck=.4, bow=.5, wa=(-24, 62), wb=(22, 62), bell=2., eyes='glad', hug=1., tears=1.)]; return F
