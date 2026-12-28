"""Philippa: a porcupine at the piano. She sits with her back to everybody, very straight, and she is exactly where she wants to be.

She belongs to her piano, so both are one figure: the piano stands on the right, and she looks into it. She never attacks. Only her head turns."""
from whiteside import *

W, H, OX, OY = SIZE = (216, 164, 122, 13)
MATS = QUIET | {'quill': (R('241c2c', '443848', '706070', 'a89ca0', 'e0d8d0'), .2, .04), 'quilt': (R('b0a498', 'dcd4c4', 'f8f4e8', 'ffffff'), .2, .03), 'pfur': (R('34242c', '5c4048', '8c6868', 'bc9890', 'e4c8bc'), .05, .08), 'pianow': (R('201420', '402830', '6c4440', 'a0705c', 'd4a888'), .9, .05), 'keysw': (R('b8b0a8', 'ece8dc', 'fffcf4', 'ffffff'), .3, .02), 'gownp': (R('1c3440', '305c60', '4c8c84', '80bca8', 'bce4d0'), .15, .06)}
REST = BASE | dict(tilt=0., lean=0, look=0., la=0., lb=0., puff=0., lid=1., slump=0., notes=-1., stand_=0., piano=1.)


def piano(c, g, T, G, p):
    """An old upright piano, seen from its side: so one sees the keys, and what she keeps on top of it."""
    m = lambda x, y, z=0.: g(x, y, z); c.hull(m(84, 46, -4), slab(13, 42, 30, 1.6), 'pianow', R=T); c.hull(m(83, 90, -4), slab(15.6, 2.2, 32, 1), 'pianow', R=T); c.hull(m(64, 41, -4), slab(12, 4, 29, 1), 'pianow', R=T); c.hull(m(60, 45.6, -4), slab(8.6, 1.4, 26, .4), 'keysw', R=T); [c.hull(m(63, 47.4, z), slab(5, .9, 1.1, .2), 'hollow', R=T) for z in (-24, -19, -11, -6, -1, 7, 12, 17)]; [c.hull(m(58, 20, z), slab(2.4, 19, 2.4, .8), 'pianow', R=T) for z in (20,)]; c.hull(m(74, 5, -4), slab(20, 3, 30, 1), 'pianow', R=T)
    c.hull(m(68, 62 if p['lid'] > .5 else 48.4, -4), slab(1.6, 11, 26, .6) if p['lid'] > .5 else slab(10.6, 1.4, 27, .6), 'pianow', R=T @ rot('z', -10 if p['lid'] > .5 else 0)); c.hull(m(66, 66, 0), slab(.8, 9, 14, .3), 'icing_', R=T @ rot('z', -12)); [c.mark(m(64.6, y, z), hexc('5c5470'), 5) for y in (62, 66, 70) for z in np.arange(-11, 12, .5)]
    c.hull(m(82, 93.6, 14), drum(1, 6.4, 16), 'china_', R=T); c.blob(m(82, 96, 14), (4, 2.2, 3), 'spongec', R=T); c.hull(m(84, 97, -12), drum(5, 4.6, 14, 5.6), 'terra', R=T); [c.blob(m(84 + 5 * np.sin(a), 106 + 3 * np.cos(2 * a), -12 + 5 * np.cos(a)), (4, 5.4, 3), 'leaf', new=a == 0) for a in np.arange(0, 6.2, 1.05)]


def draw(p):
    f, c, T, g_ = stand(p, SIZE, .96, tip=0); g = lambda x, y, z=0.: g_(x - 34, y, z); G = facing(c); sl = p['slump']; up = 16 * p['stand_']; h = lambda x, y, z=0.: g(x + .20 * sl * max(0, y - 30), y - 5 * sl * (y > 40) + up * (y > 20), z)
    p['piano'] > .5 and piano(c, g, T, G, p)
    if p['stand_'] < .5: c.hull(g(2, 27, 0), drum(3, 17, 22, 18), 'mauve', R=T); c.tube([g(2, 25, 0), g(2, 8, 0)], [3], 'pianow'); [c.tube([g(2, 9, 0), g(2 + 12 * np.cos(a), 1.6, 12 * np.sin(a))], [2.4, 2], 'pianow') for a in (.3, 2.4, 4.2)]
    [c.blob(g(25 - 14 * p['stand_'], 4, z), (8, 4, 5), 'pfur', R=T) for z in (-8, 10)]; [c.tube([h(8, 32, z), g(24 - 13 * p['stand_'], 24, z), g(22 - 12 * p['stand_'], 7, z)], [8, 6, 4.6], 'gownp') for z in (-8, 10)]
    # her back is straight, and a dress hangs from it that she has not chosen for anybody else
    c.new(); [c.blob(h(np.interp(y, (30, 50, 80), (2, 3, 5)), y, 0), (np.interp(y, (30, 50, 80), (17, 15, 12)), 6, np.interp(y, (30, 50, 80), (18, 15, 12))), 'gownp', R=T, new=False) for y in np.arange(33, 82, 3)]; c.tube([h(7 + 11 * np.cos(a), 80, 11 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [2.4], 'icing_')
    # quills, dark with a light point. They lie down as long as nobody claps
    pf = p['puff']; r = np.random.default_rng(5)
    for row, (y0, n, L) in enumerate(((36, 7, 34), (46, 7, 38), (56, 7, 40), (66, 7, 40), (76, 7, 38), (86, 6, 36))):
        for j in range(n):
            z = np.interp(j, (0, n - 1), (-13, 13)); a = np.radians(168 - 9 * row * .5 + 38 * (1 - pf) - 40 * pf * (row / 5) + r.uniform(-5, 5)); d = np.array([np.cos(a), np.sin(a) + .5 * pf * (row / 5), z / 34 * (1 + pf)]); d /= np.linalg.norm(d); s0 = h(-4 + row * .8, y0, z); d = T @ d; L_ = L * (1 + .16 * pf); c.tube([s0, s0 + d * L_ * .72], [2.6, 2.1], 'quill', new=j % 2 == 0); c.tube([s0 + d * L_ * .72, s0 + d * L_], [2.1, .7], 'quilt', new=False)
    # her head. look 0: at the notes, 1: over her shoulder at us
    lo = p['look']; D = T @ rot('z', p['tilt'] - 16 * sl) @ rot('y', np.interp(lo, (0, 1), (66, -52))); o = h(12 - 5 * lo, 96 - 5 * sl, 3); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.tube([h(6, 78, 0), o], [9, 10], 'pfur')
    c.blob(k(0, 2, 0), (14.6, 14.6, 14.6), 'pfur', R=D); [c.blob(k(12.4 * s, 9, -3), (3.4, 5, 3), 'pfur', R=D) for s in (-1, 1)]; c.blob(k(0, -3, 13), (8.4, 6.4, 9), 'pfur', R=D, new=False); c.blob(k(0, -2, 16), (8.2, 5.4, 7), 'coonl', R=D); c.blob(k(0, 1, 22.4), (4, 2.8, 2.4), 'nose', R=D)
    c.new()
    for i, (a, e_) in enumerate((x, y) for y in (0, 1, 2) for x in np.linspace(-1.3, 1.3, 7)): q = k(11 * np.sin(a), 12 - 2.6 * e_, 4 - 5 * e_); d = D @ np.array([.55 * np.sin(a), .62 - .1 * e_ + .4 * pf, -.9]); d /= np.linalg.norm(d); c.tube([q, q + d * 17], [2.4, 1.8], 'quill', new=i % 2 == 0); c.tube([q + d * 17, q + d * 25], [1.8, .7], 'quilt', new=False)
    if lo > .3 or True:
        look(c, lambda x, y: k(x, 4.6 + y, 13.4), 6.6, p['eyes'], (2, 3), lid=.36); snout(c, lambda x, y: k(x, -3 + y, 23.4), p['mouth'], 3, 1.)
        if p['eyes'] != 'shut': [c.tube([k(6.6 * s + 5 * np.cos(a), 4.6 + 5 * np.sin(a), 15.4) for a in np.linspace(0, 6.283, 21)], [.7], 'gold') for s in (-1, 1)]                   # small round glasses for the notes
    # her arms: long, calm, and always on the keys
    tips = []
    for s, v in ((-1, p['la']), (1, p['lb'])): a = h(10, 72, 10 * s); b = g(56 - 26 * p['stand_'], 52 + 9 * v - 5 * p['stand_'] + 0 * sl, 12 * s + 3); m = lerp(a, b, .5) + T @ np.array([-2, -10, 3 * s]); c.tube(bezier([a, m, b], 10), [6.4, 5.4, 4], 'gownp'); c.blob(b + T @ np.array([4, 0, 0]), (5.4, 3.2, 4), 'pfur', R=T); [c.tube([b + T @ np.array([6, 0, z]), b + T @ np.array([11, -3, z])], [1.5, 1.1], 'pfur', new=False) for z in (-2.6, 0, 2.6)]; tips.append(b)
    if p['notes'] >= 0:
        for i in range(3): u = p['notes'] + i / 3; u -= np.floor(u); q = g(66 - 30 * u, 96 + 40 * u, 24) + G @ np.array([5 * np.sin(7 * u + i), 0, 0]); c.blob(q, (3.8, 3, 2), 'gold'); c.tube([q + G @ np.array([3.2, 0, 0]), q + G @ np.array([3.2, 14, 0]), q + G @ np.array([8.4, 11, 0])], [1.2], 'gold')
    if p['sleep'] >= 0: sleepy(c, h(0, 122, 8), p['sleep'])
    return f.finish(MATS, tips[0], tips[0], o)


def frames():
    s = lambda t: np.sin(6.283 * t); play = lambda t: dict(la=max(0, s(2 * t)), lb=max(0, s(2 * t + .5)), tilt=3 * s(t), notes=t)
    F = acts(REST, dict(tilt=-4, la=.6), dict(tilt=5, lb=.6), dict(puff=.3, look=.8), dict(tilt=6, la=1.), dict(puff=1., look=1., eyes='shut', la=.9, lb=1.), (dict(look=1., eyes='glad'), dict(look=1., eyes='glad', tilt=5)), dict(slump=1., eyes='shut', puff=0.), play)
    F['plays'] = [REST | play(i / 6) for i in range(6)]; F['looks'] = [REST | dict(look=1.), REST | dict(look=1., eyes='half' if False else 'open', tilt=-4)]; F['nods'] = [REST | dict(look=1., eyes='shut', tilt=-10), REST | dict(look=1., tilt=0)]; F['puffs'] = [REST | dict(look=1., puff=1., eyes='open')]; F['closed'] = [REST | dict(look=1., lid=0., stand_=0., la=-.0)]
    F['stands'] = [REST | dict(stand_=1., piano=0., look=1., la=-.8, lb=-.8), REST | dict(stand_=1., piano=0., look=0., la=1.6, lb=-.8)]; return F
