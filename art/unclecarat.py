"""Uncle Carat: a small fat bird that shines like a gem, because he is one, and he sits in the setting of a ring. dull: he has been hit so often that nothing shines any more. polish: he rubs himself."""
from nest import *
from raster import crag

W, H, OX, OY = SIZE = (214, 186, 112, 12)
MATS = NEST | {'gemf': (R('3c74b0', '68acd8', '98d8f0', 'd0f4fc', 'ffffff'), 1.6, -.04)}
REST = BASE | dict(toe=0., big=1., slips=0., lean=0, tilt=0., dull=0., la=0., lb=0., rub=0., step=0., puff=1.)


def facets(rx, ry, rz):
    """Planes of a brilliant: a flat table in front and three rows of faces round it."""
    out = [((0, 0, 1), rz * .86), ((0, 0, -1), rz)]
    for n, z, k, o in ((8, .72, .93, 0), (8, .28, .97, .39), (8, -.3, .97, 0)):
        for a in np.arange(n) * 6.2832 / n + o: v = np.array([np.cos(a) * np.sqrt(1 - z * z), np.sin(a) * np.sqrt(1 - z * z), z]); out.append((v, np.linalg.norm(v * (rx, ry, rz)) * k))
    return out


def draw(p):
    f, c, T, g = stand(p, SIZE, p['big'], tip=-8); D = T @ rot('z', p['tilt']); u = p['dull']; k_ = p['puff']; o = g(0, 60 * p['squash'] + 9 * p['toe']); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); G, L = ('gemd', 'gemd') if u > .5 else ('gem', 'gemf'); st = p['step']
    for s in (-1, 1): a = g(13 * s + 6 * st * s, 5 + 7 * p['toe'] + 5 * max(0, st * s), 5); c.tube([g(12 * s, 24 + 9 * p['toe']), a], [3, 2.6], 'billn'); [c.tube([a, a + T @ np.array([(-10 + 2 * abs(z)) * (1 - .55 * p['toe']), -3 - 7 * p['toe'], z * 5.])], [2, 1.1], 'billn', new=z == -1) for z in (-1, 0, 1)]
    c.tube([k(28, -14, -12), k(46, -20, -14), k(60, -14, -14)], [10, 8, 3], G)                                                   # a short tail
    # the setting: a ring below him, and four claws of gold that hold on to him
    e_ = 26 * p['slips']; c.tube([k(40 * np.cos(a), -20 - e_ + 3 * np.sin(a) + 7 * p['slips'] * np.cos(a), 32 * np.sin(a)) for a in np.linspace(0, 6.283, 41)], [5], 'goldn')
    c.hull(k(0, 0), facets(46 * k_, 44, 40), G, R=D @ rot('x', -8))
    for s in (-1, 1):
        c.tube([k(37 * s, -20, 16), k(42 * s, -2, 22), k(35 * s, 10, 30)], [4, 3.4, 3.6], 'goldn'); c.blob(k(35 * s, 11, 31), 4.2, 'goldn')
    # head, a crest of three cut stones, a small bent beak
    q = k(-6, 53, 6); m = lambda x, y, z=0.: q + D @ np.array([x, y, z], float); c.hull(q, facets(25, 22, 23), L, R=D @ rot('x', -4)); [c.hull(m(x, y, -2), crag(3 + i, 5, 9, 5, 14, .1), G, R=D @ rot('z', a)) for i, (x, y, a) in enumerate(((-4, 26, 8), (7, 26, -16), (17, 20, -40)))]
    n = p['mouth']; c.tube([m(-9, -4, 21), m(-18, -5 - n, 27), m(-23, -12 - n, 27)], [6, 4.4, 1.2], 'billn'); c.tube([m(-9, -9 - 2 * n, 20), m(-16, -12 - 5 * n, 24)], [3.4, 1.4], 'billn')
    h = lambda x, y: m(-1 + x, 4 + y, 21.4); look(c, h, p, 0, 0, 2.6, 8.6, -.6); [c.mark(m(-1 + 8.6 + 6.4 * np.cos(a), 4 + 6.8 * np.sin(a), 21.6), hexc('b07c30'), 9) for a in np.arange(0, 6.3, .08)]; c.tube([m(14, 1, 21), m(20, -14, 18), k(28, 24, 30)], [.8], 'goldn')          # an eyeglass on a chain, to look at himself
    H_ = []
    for s, l in ((-1, p['la']), (1, p['lb'])):                    # wings like fans of thin splinters
        a = k(38 * s, 18, 8); t = np.radians(-70 + 120 * l); d = D @ np.array([s * np.cos(t), np.sin(t), .35]); e = a + d * 30
        if p['rub'] and s < 0: e = k(-12 + 14 * p['rub'], 2, 44); d = (e - a) / np.linalg.norm(e - a)
        v = np.cross(d, c.toward(1)); v = v / np.linalg.norm(v); [c.tube([a + v * i * 2, lerp(a, e, .6) + v * i * 4.4, e + v * i * 4 - d * abs(i) * 4], [5.4, 5, 2], G, new=True) for i in (-1, 1, 0)]; H_.append(e)
    if p['rub']: c.blob(H_[0] + T @ np.array([0, -2, 4]), (15, 11, 4), 'creamw'); [c.blob(H_[0] + T @ np.array([x, y, 5]), (4.4, 5, 3), 'creamw', new=False) for x, y in ((-13, -10), (-2, -13), (11, -11))]
    r = np.random.default_rng(6)
    if u > .5: [[c.mark(k(x + t, y + t * z, 34.8), hexc('4c5464'), 8) for t in np.arange(-5, 5, .4)] for x, y, z in ((-16, 12, .6), (8, -8, -.8), (18, 14, .4), (-4, -14, 1.))]
    else:
        for x, y, s_ in ((-24, 22, 7), (22, -12, 5), (12, 72, 6)): [c.mark(k(x + a * v, y + b * v, 46), WHITE, 16) for v in np.arange(0, s_, .4) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    if p['sleep'] >= 0: sleepy(c, m(6, 40, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(tilt=-8, la=.9, eyes='fierce'), dict(tilt=14, la=.55, pos=(-14, 0, 0), eyes='fierce', step=1.), dict(squash=1.05, la=1.1, lb=1.1, eyes='shut', puff=1.08, tilt=-6), dict(tilt=16, pos=(-20, 6, 0), la=1., lb=1., eyes='fierce', mouth=1., step=1.), dict(tilt=-12, eyes='wide', la=.6, lb=.6, mouth=.5), (dict(la=.2, lb=.2, eyes='shut', puff=1.05), dict(la=0, lb=0, eyes='glad')), dict(squash=.84, dull=1., eyes='shut', tilt=8), lambda t: dict(la=.08 * s(t), lb=.08 * s(t), puff=1 + .012 * s(t)))
    F['dull'] = [REST | dict(dull=1., eyes='wide', mouth=.3, la=.1 * (i % 2), lb=.1 * (i % 2)) for i in range(4)]; F['polish'] = [REST | dict(dull=1. if i < 2 else 0., rub=(.2, 1.)[i % 2], eyes='shut') for i in range(4)]; return F


def real():
    """The same bird seven acts later: on tiptoe, because he has heard that somebody told a story in which he was tiny. trips: he does fall over his ring."""
    F = {a: [q | dict(toe=0. if a in ('down', 'dull') else 1., big=.74) for q in v] for a, v in frames().items()}; P = lambda **k: REST | dict(big=.74) | k
    F['trips'] = [P(toe=.6, slips=.4, tilt=8, eyes='wide', la=.8, lb=.9), P(slips=1., tilt=24, pos=(-12, 0, 0), eyes='wide', la=1.2, lb=1.2, mouth=.8), P(slips=1., tilt=30, squash=.9, pos=(-16, -2, 0), eyes='shut', la=.4, lb=.9)]; F['proud'] = [P(toe=1., la=.1, lb=.1, eyes='shut', tilt=-5), P(toe=1., la=.1, lb=.1, eyes='shut', tilt=-5, mouth=.6)]; return F
