"""Yes-Bird: a parrot who confirms everything, the opposite as well."""
from evenfield import *

W, H, OX, OY = SIZE = (128, 120, 62, 12)
MATS = EVEN | {'sun': (R('7c4410', 'c0801c', 'f4bc34', 'fce470', 'fffcc8'), .2, .06), 'sea': (R('0c2c50', '18588c', '2c94b8', '6cd0d4', 'c8f8ec'), .3, .05), 'beak': (R('28243c', '4c4860', '7c7890', 'b4b0c0', 'ecE8f0'), .7, .04)}
REST = BASE | dict(lean=0, big=0., wa=0., wb=0., crest=.4, reach=0., clap=0.)


def wing(c, g, T, s, w, clap):
    """w: 0 lies on the body, 1 is spread. clap: both meet in front."""
    a = g(13 * s, 40, 4)
    if clap: tips = [g((3.4 + 15 * (1 - clap)) * s, 42 + 3 * i, 20 - i) for i in range(4)]
    else: tips = [g((14 + (27 - 4 * i) * w) * s, 21 + 5 * i * w + (22 - 2 * i) * w, 6 - 2 * i + 6 * (1 - w)) for i in range(4)]
    for i, e in enumerate(tips): c.tube([a + T @ np.array([0, -2.4 * i, 1.4 - .4 * i]), lerp(a, e, .5) + T @ np.array([3 * s, -2 * i * (1 - clap), 2.]), e], [5, 4.6 - .3 * i, 2], ('sea', 'sea', 'sun', 'tea2')[i])
    c.blob(a, (5.6, 6.6, 5), 'sun', R=T)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.02 + .12 * b, tip=-30); t = p['phase'] * 6.283
    for i, (x, m) in enumerate(((3, 'sea'), (-1, 'sun'), (1, 'tea2'))): c.tube([g(5 + x, 20, -8), g(16 + x * 2, 10, -14), g(27 + 3 * x + 3 * np.sin(t), 5 + 2 * i, -16)], [4, 3.6, 1.4], m)                                       # a long tail
    for s in (-1, 1):
        ft = f.o + T @ np.array([6.4 * s - 1, 1.4, 3.]); c.tube([g(5.4 * s, 16, 1), ft + (0, 3, 0), ft], [3.4, 1.8, 1.6], 'honey'); [c.tube([ft, ft + T @ np.array([d, -.2, 5.])], [1.4, 1], 'beak') for d in (-3.4, 0, 3)]
    c.blob(g(0, 30), (14, 18, 13), 'sun', R=T); c.blob(g(-.6, 27, 3), (10.6, 14, 11), 'creamp', R=T, new=False); [c.mark(g(x, y, 13.6), -1.2, 3) for y in range(18, 40, 4) for x in range(-7 + (y // 4 % 2) * 2, 8, 4)]; [c.mark(g(x + 1, y + 1, 13.6), -1.2, 3) for y in range(18, 40, 4) for x in range(-7 + (y // 4 % 2) * 2, 8, 4)]
    N = T @ rot('x', p['nod']); hc = g(-1, 53, 2) + T @ np.array([-p['nod'] * .06, -abs(p['nod']) * .16, p['nod'] * .22]); h = lambda x, y, z=0.: hc + N @ np.array([x, y, z], float); c.tube([g(0, 42), hc], [11, 11], 'sun')
    c.blob(hc, (13, 12.4, 12), 'sun', R=N); [c.blob(h(6.4 * s, 1, 7.4), (5.4, 5.8, 4), 'bloom', R=N) for s in (-1, 1)]; eyes(c, lambda x, y: h(x, y + 1.6, 12), 6, p['eyes']); m = p['mouth']
    c.tube([h(0, 1, 11), h(0, -1, 17), h(0, -7, 17.4)], [4.4, 3.8, 1], 'beak'); c.tube([h(0, -5, 10), h(0, -7 - 3 * m, 14)], [3, 2], 'beak'); [c.blob(h(9.4 * s, -4, 7), (2.4, 1.6, 1), 'lilac', R=N) for s in (-1, 1)]
    for i, m_ in enumerate(('sea', 'tea2', 'sun', 'tea2')): a = np.radians(118 - 30 * i - 30 * p['crest'] * (i - 1.5) - 14); q = h(1 + i, 10, -2); c.tube([q, q + N @ np.array([7 * np.cos(a), 9 * np.sin(a), -1]), q + N @ np.array([13 * np.cos(a) + 3, 13 * np.sin(a), -2])], [2.4, 2.4, 1], m_)
    for s in (-1, 1): c.tube([g(0, 42.4, 13), g(6 * s, 45, 12.6), g(6 * s, 39.6, 12.6), g(0, 42.4, 13)], [1.8], 'mintp')                                       # somebody who is always asked wears a bow tie
    c.blob(g(0, 42.4, 14.4), 1.8, 'honey')
    for s, w in ((-1, p['wa']), (1, p['wb'])): wing(c, g, T, s, w, p['clap'])
    if b: q = h(1, 11, 0); c.hull(q, drum(1, 12, 22), 'berry', R=N); c.hull(q + N @ np.array([0, 7, 0]), drum(7, 7.6, 20, 8.4), 'berry', R=N); c.hull(q + N @ np.array([0, 2.6, 0]), drum(1.6, 8.2, 20), 'lilac', R=N); flower(c, q + N @ np.array([-5, 4, 8.]), 1.8)
    if p['sleep'] >= 0: sleepy(c, h(8, 14, 4), p['sleep'])
    return f.finish(MATS, h(0, -4, 18), h(0, -7, 18), g(20, 30, 6))


def frames(): return acts(REST, dict(pos=(-5, 0, 0), lean=-12, nod=-26., eyes='fierce', crest=1., wa=.3, wb=.3), dict(pos=(12, 0, 0), lean=26, nod=30., eyes='fierce', mouth=1., wa=.5, wb=.9), dict(pos=(-4, 10, 0), lean=-10, nod=-20., wa=1.1, wb=1.1, crest=1.4, eyes='fierce'), dict(pos=(12, 2, 0), lean=30, nod=24., wa=.2, wb=1., eyes='fierce', mouth=1.),
    dict(pos=(-8, 2, 0), lean=-18, nod=-22., eyes='shut', mouth=1., wa=.7, wb=.7, crest=1.3), (dict(clap=.3, eyes='glad', nod=-6., crest=1.), dict(clap=1., eyes='glad', nod=10., crest=1.)), dict(pos=(0, -11, 0), lean=5, nod=30., eyes='shut', crest=-.3, wa=.25, wb=.25), lambda t: dict(nod=12 * np.sin(6.283 * t) + 6, crest=.4 + .2 * np.sin(6.283 * t)))
