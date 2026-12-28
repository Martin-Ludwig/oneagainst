"""The Tailor's Doll: a bust on a turned leg, and for a head it has a cushion full of pins. Its arms are two ends of one tape measure."""
from inside import *

W, H, OX, OY = SIZE = (250, 200, 128, 14)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=(-44, 64), lb=(42, 60), needle=20., turnb=0., hold=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .80, tip=-20); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 0); q = p['squash']; k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float)
    [c.tube([g(0, 13, 0), g(13 * np.cos(a), 10, 13 * np.sin(a)), g(24 * np.cos(a), 2, 22 * np.sin(a))], [3.4, 3, 2.6], 'planks') for a in (.5, 2.64, 4.5)]; c.tube([g(0, 9), k(0, 48)], [2.8], 'planks'); [c.hull(k(0, y), drum(w, r, 18), m, R=D) for y, w, r, m in ((17, 3, 5.4, 'planks'), (26, 1.4, 5, 'gold'), (38, 4, 4.6, 'planks'), (47, 1.8, 13, 'planks'))]
    # the bust: linen, with the seams of a pattern
    R_ = lambda y: np.interp(y, (48, 56, 66, 76, 92, 104, 112, 118, 124), (21, 23, 20, 16, 22.6, 24, 19, 9, 7)); Z = lambda y: np.interp(y, (48, 60, 76, 94, 110, 124), (15, 16, 12, 17, 13, 6.6)); c.new(); [c.blob(k(0, y), (R_(y), 3.4, Z(y)), 'linen_', R=D, new=False) for y in np.arange(50, 124, 1.4)]
    zf = lambda x, y: Z(y) * np.sqrt(max(.02, 1 - (x / (R_(y) + .3)) ** 2)) + 1
    for x0 in (-.5, 0, .5): [c.mark(k(x0 * R_(y), y, zf(x0 * R_(y), y)), hexc('5c94b0') if x0 else -2, 6) for y in np.arange(52, 112, .45) if not x0 or y % 5 < 3]
    [c.mark(k(R_(y) * np.sin(a) * .98, y + 1.4 * np.cos(a), Z(y) * np.cos(a) + 1), hexc('5c94b0'), 6) for y in (76, 97) for a in np.arange(-1.4, 1.41, .02)]; [c.hull(k(24 * s, 103, 0), disc(1.4, 7.6, 18), 'planks', R=D @ rot('z', -10 * s)) for s in (-1, 1)]
    c.hull(k(13, 88, zf(13, 88) + .6), slab(6, 6.4, .6, .4), 'mauve', R=D @ rot('y', 18)); [c.tube([k(13 + 6.4 * u, 88 + 6.8 * v, zf(13, 88) + 1.4), k(13 + 8.4 * u, 88 + 8.8 * v, zf(13, 88) + .6)], [.7], 'pinc') for u, v in ((-1, 0), (1, 0), (0, 1), (0, -1), (-.8, .8), (.8, -.8))]                                  # a patch that is only pinned on
    # the head: a pincushion with two buttons
    h_ = k(0, 140, 0); K = D @ rot('z', p['tilt'] * .6); n = lambda x, y, z=0.: h_ + K @ np.array([x, y, z], float); c.hull(k(0, 125), drum(2, 9, 20), 'planks', R=D)
    c.blob(n(0, 0), (21, 15.6, 18), 'velvet', R=K); [c.tube([n(21 * np.sin(a) * np.cos(b), 15.6 * np.cos(a), 18 * np.sin(a) * np.sin(b)) for a in np.linspace(.1, 3.0, 13)], [1.1], 'mauve') for b in np.arange(0, 6.2, .785)]; c.blob(n(0, 15.4), (4, 2, 4), 'pinc')
    r = np.random.default_rng(6)
    for a, b, m in ((-.9, .3, 'pinc'), (-.45, .7, 'uphol'), (-.1, .2, 'creamw'), (.35, .8, 'pinc'), (.62, .1, 'uphol'), (.95, .4, 'creamw')): d = np.array([np.sin(a), np.cos(a), .3 * b]); d /= np.linalg.norm(d); e = np.array([21 * d[0], 15.6 * d[1], 18 * d[2]]); c.tube([n(*e), n(*(e + 9 * d))], [.7], 'silver'); c.blob(n(*(e + 10 * d)), 2.3, m)
    F_ = facing(c)
    for s in (-1, 1):
        e = n(8.4 * s, 1.6, 17)
        if p['eyes'] in ('shut', 'glad'): [c.mark(e + F_ @ np.array([x, (1 - abs(x) * .4) * (1.4 if p['eyes'] == 'glad' else -1.4) + j, 0]), hexc('f8dc84'), 12) for x in np.arange(-4, 4.1, .5) for j in (0, .7)]
        else: c.hull(e, disc(1.2, 5.2, 18), 'pinc', R=F_ @ rot('y', 90)); [c.mark(e + F_ @ np.array([x + i, y + j, 1.6]), INK, 8) for x in (-1.3, 1.3) for y in (-1.3, 1.3) for i in (-.4, .4) for j in (-.4, .4)]
        if p['eyes'] == 'fierce': c.tube([e + F_ @ np.array([-5 * s, 5, 1]), e + F_ @ np.array([5 * s, 8, 1])], [1.2], 'pinc')
    [c.mark(n(x, -7 + .05 * x * x * (1 if p['mouth'] < .3 else -1) + j, 17.4), hexc('f8dc84'), 8) for x in np.arange(-5, 5.1, .5) for j in (0, .7)]; [c.mark(n(x, -7 + .05 * x * x + j, 17.4), hexc('f8dc84'), 8) for x in (-4, 0, 4) for j in np.arange(-2, 2.1, .5)]                    # the mouth has been sewn, with neat stitches
    # one tape measure lies round the neck, and both ends are arms
    def ribbon(P, w=2.5):
        P = [np.asarray(x, float) for x in P]; c.new()
        for a, b in zip(P[:-1], P[1:]): d = b - a; l = np.linalg.norm(d) + 1e-6; d = d / l; z = F_[:, 2]; u = np.cross(z, d); u /= np.linalg.norm(u) + 1e-6; c.hull(lerp(a, b, .5), slab(l / 2 + .5, w, .7), 'tape', R=np.stack([d, u, np.cross(d, u)], 1), new=False)
        t = 0.
        for a, b in zip(P[:-1], P[1:]):
            d = b - a; l = np.linalg.norm(d) + 1e-6; u = np.cross(F_[:, 2], d / l); u /= np.linalg.norm(u) + 1e-6
            while t < l: big = int(round(getattr(ribbon, 'n', 0))) % 4 == 0; [c.mark(a + d * t / l + u * (w - v) + F_[:, 2] * .9, INK, 5) for v in np.arange(0, 3.4 if big else 1.8, .5)]; ribbon.n = getattr(ribbon, 'n', 0) + 1; t += 4.2
            t -= l
    ribbon.n = 0; E = []
    for s, e in ((-1, p['la']), (1, p['lb'])): a = k(6 * s, 120, 12); b = k(18 * s, 104, 19); t = g(*e, 22); ribbon(bezier([a, b, lerp(b, t, .4) + G @ np.array([8 * s, -16, 3]), t], 15)); c.blob(t, 3.8, 'gold'); E.append(t)
    N = G @ rot('z', p['needle']); c.tube([E[0] + N @ np.array([0, -7, 2]), E[0] + N @ np.array([0, 31, 2])], [1.7, .5], 'silver'); th = E[0] + N @ np.array([0, -6, 3]); c.tube(bezier([th, th + G @ np.array([-9, -14, 0]), th + G @ np.array([10, -26, 0]), th + G @ np.array([2, -38, 0])], 13), [.8], 'mauve')
    if p['sleep'] >= 0: sleepy(c, n(20, 14, 0), p['sleep'])
    return f.finish(MATS, E[0], E[0], E[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-28, 104), needle=-20., lean=-7), dict(la=(-76, 66), needle=86., lean=11, pos=(-8, 0, 0)), dict(la=(-50, 118), lb=(50, 118), needle=0., lean=-4, eyes='fierce'), dict(la=(-84, 58), lb=(-66, 84), needle=98., lean=17, pos=(-13, 0, 0), eyes='fierce'), dict(lean=-13, tilt=-7, eyes='shut', la=(-40, 88), lb=(48, 86), needle=50.), (dict(la=(-22, 88), lb=(20, 88), eyes='glad', needle=40.), dict(la=(-9, 88), lb=(9, 88), eyes='glad', needle=40.)),
             dict(lean=0, tilt=11, eyes='shut', la=(-36, 22), lb=(36, 22), needle=80., squash=.93), lambda t: dict(tilt=2.4 * s(t), la=(-44, 64 + 2 * s(t)), lb=(42, 60 - 2 * s(t))))
    F['dresses'] = [REST | dict(la=(-62, 84 + 10 * i), lb=(-34, 108 - 10 * i), needle=70., eyes='glad', lean=7) for i in range(2)]; F['measures'] = [REST | dict(la=(-56, 100), lb=(-56, 44), needle=0., tilt=9)]; return F
