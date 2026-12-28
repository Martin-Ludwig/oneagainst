"""Lantern Fish: it swims after every light. This one it carries itself, and it has still not caught up with it."""
from harbour import *

W, H, OX, OY = SIZE = (160, 132, 80, 12)
MATS = HARBOUR
REST = BASE | dict(tilt=0., lean=0, big=0., la=0., fin=0., up=0., rod=0., tail=0., lit=1.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.02 + .13 * b, tip=-26); q = p['squash']; ph = p['phase'] * 6.283; G0, n0 = still(c, p, -26)
    # it looks out of a hole in the ice, and there it has pushed up four pieces
    a = np.linspace(0, 6.283, 9)[:-1]; [c.hull(n0(27 * np.cos(t), 1.4 + (i % 2), 15 * np.sin(t)), slab(8.6, 2.8, 5, 1), 'icem' if i % 2 else 'snowm', R=G0 @ rot('y', -np.degrees(t) + 90) @ rot('z', 8 * np.cos(t))) for i, t in enumerate(a)]; c.hull(n0(0, .6), drum(.6, 23, 22), 'abyss', R=G0)
    P = T @ rot('z', p['tilt']); o = g(1, 34 + 9 * p['up']); k = lambda x, y, z=0.: o + P @ np.array([x, y, z], float)
    c.blob(k(0, 0), (23, 20 * q, 17), 'abyss', R=P); c.blob(k(-3, -7, 4), (18, 12 * q, 14), 'sealf', R=P)
    for s in (-1, 1): m = k(38, 13 * s + 5 * p['tail'], 0); c.tube(bezier([k(19, 0), k(28, 1), k(31, 5 * s), m], 9), [6.4, 5, 2.4], 'finm', new=s < 0)
    c.tube(bezier([k(-4, 18, 0), k(6, 28, 0), k(18, 24, 0), k(20, 11, 0)], 9), [3.4, 4, 2], 'finm'); [c.tube([k(-1 + 6 * i, 19 - i * 1.4, 1), k(4 + 6 * i, 25 - 2.4 * i, 1)], [1], 'abyss') for i in range(3)]
    for s in (-1, 1): e = k(-6 + 21 * s, -9 + 9 * p['fin'] * (1 if s < 0 else .6), 13); c.tube(bezier([k(-4 + 12 * s, -5, 13), k(-5 + 17 * s, -6, 16), e], 7), [4.4, 4.6, 1.8], 'finm')
    # a wide mouth, a few teeth that hurt nobody, and round eyes that see only the light
    F = lambda x, y: k(-5 + x, y, 16); look(c, lambda x, y: F(x, 4 + y), 8.4, p['eyes'], (3.4, 4.2), brow=.6, worry=.7 if p['eyes'] == 'open' else 0)
    w = 10; mo = p['mouth']; X = np.arange(-w, w + .1, .5)
    if mo > .3: [c.mark(F(x, -8 - y), INK, 10) for x in X for y in np.arange(0, 9 * mo * (1 - (x / w) ** 2) + 1, .5)]
    else: [c.mark(F(x, -6.6 - (1 - (x / w) ** 2) * 2.6 - u), INK, 10) for x in X for u in (0, .7)]
    [c.tube([F(x, -7.6 - 1.6 * (1 - (x / w) ** 2)), F(x, -4.4 - 1.6 * (1 - (x / w) ** 2)) + P @ np.array([0, 0, 1.])], [1.4, .5], 'ivoryt') for x in (-6, 6)]
    # the rod grows out of its forehead, and a real lantern hangs from it
    r = p['rod']; tip_ = k(-31 - 7 * r, 27 - 26 * r, 13); c.tube(bezier([k(-6, 17, 6), k(-9, 36, 9), k(-26, 40 - 12 * r, 12), tip_], 13), [2.6, 2, 1.4], 'abyss'); sw = 6 * np.sin(ph) + 20 * r; D = P @ rot('z', -p['tilt'] - sw); lamp_(c, lambda x, y, z=0.: tip_ + D @ np.array([x, y, z], float), D, 1.05 + .2 * b, p['lit'])
    if b: D2 = P @ rot('z', -p['tilt'] + sw); m = k(30, 34, 4); c.tube(bezier([k(6, 18, 3), k(12, 38, 4), k(24, 42, 4), m], 11), [2.2, 1.3], 'abyss'); lamp_(c, lambda x, y, z=0.: m + D2 @ np.array([x, y, z], float), D2, .9, 1.)
    if p['sleep'] >= 0: sleepy(c, k(16, 24, 4), p['sleep'])
    return f.finish(MATS, tip_, tip_, k(20, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(8, 0, 0), lean=-9, rod=-.5, fin=1., eyes='fierce'), dict(pos=(-14, 0, 0), lean=12, rod=1., mouth=.5, eyes='fierce'), dict(up=1., rod=-.6, fin=1.6, eyes='wide', mouth=.6), dict(pos=(-22, 3, 0), lean=16, up=.4, mouth=1., rod=.5, fin=-1., eyes='fierce'),
                dict(pos=(7, 0, 0), lean=-13, tilt=-8, rod=-.3, eyes='shut', mouth=.5), (dict(fin=1.6, eyes='glad'), dict(fin=-.6, eyes='glad')), dict(up=-1.1, tilt=6, squash=.9, eyes='shut', lit=1.), lambda t: dict(up=.22 * s(t), fin=.4 * s(t + .2), tail=s(t)))
