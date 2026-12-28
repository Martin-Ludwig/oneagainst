"""Finnick: a crab, one circle with two tweezers of different size. He builds a ship from the inside of a bottle, and he has been almost done for eleven years."""
from bottle import *

W, H, OX, OY = SIZE = (210, 156, 104, 14)
MATS = BOTTLE
REST = BASE | dict(tilt=0., lean=0, la=(-50, 48), lb=(38, 56), pa=.35, pb=.3, rope=0., pin=0., step=0., tools=1., glasses=1., wink=1.)


def claw(c, P, D, k, gap):
    """His claw is a holder of horn with a pair of tweezers screwed on."""
    n = lambda x, y, z=0.: P + D @ np.array([x, y, z], float) * k; c.blob(n(0, 2), (7.4 * k, 8.4 * k, 6.4 * k), 'crab', R=D); c.hull(n(0, 10), drum(2.2 * k, 5.4 * k, 14, 4.6 * k), 'gold', R=D)
    for s in (-1, 1): tip(c, n(2.2 * s, 11), n(s * (.8 + 7 * gap), 35), 2.7 * k, 1.1 * k, bend=3.4 * s * k * (.6 + gap), D=D)
    return n(0, 34)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.1, tip=-10); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); G = facing(c); ph = p['phase'] * 6.283
    for s in (-1, 1):                                                         # six thin legs: he stands on them like on a stool
        for i, (x, z) in enumerate(((22, 14), (30, 2), (27, -11))): u = p['step'] * np.sin(ph + i * 2 + (s > 0)); a, m, b = h(s * (x - 6), 21, z), h(s * (x + 12), 28 + 3 * u, z + 2), f.o + T @ np.array([s * (x + 13) + 4 * u, 0, z + 5]); c.tube([a, m], [4.4, 3.6], 'crab'); c.tube([m, b], [3.4, 1.2], 'crab')
    c.blob(h(0, 33), (35, 27 * q, 24), 'crab', R=T); c.blob(h(-1, 25, 8), (27, 17 * q, 19), 'crabb', R=T)
    for x, y, r in ((-21, 48, 3), (-12, 54, 2.2), (22, 47, 3.2), (14, 54, 2), (28, 39, 2)): z = 24 * np.sqrt(max(0, 1 - (x / 35) ** 2 - ((y - 33) / 27) ** 2)); c.blob(h(x, y, z - .6), (r, r * .8, 1), 'crabb', R=T)
    # the eyes stand on two short stalks. Before one of them there is a lens, the other one he squeezes shut
    D = T @ rot('z', p['tilt']); o = h(-2, 58, 12); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); E = p['eyes']
    for s in (-1, 1): c.tube([h(9 * s, 50, 10), k(9.6 * s, 6)], [3.6, 3.4], 'crab'); c.blob(k(9.6 * s, 12), (7.6, 7.6, 6.4), 'crabb', R=D)
    def eye(s, kind, r): look(c, lambda x, y: k(9.6 * s, 12 + y, 7) + D @ np.array([x, 0, 0]), 0., kind, r, brow=1., worry=.0 if kind == 'fierce' else .4)
    eye(-1, E, (3., 3.8) if p['glasses'] else (2., 2.8)); eye(1, 'shut' if p['wink'] and E == 'open' else E, (2., 2.8))
    if p['glasses']:
        a = np.linspace(0, 6.283, 25); c.tube([k(-9.6 + 8.6 * np.cos(t), 12 + 8.6 * np.sin(t), 8) for t in a], [1.5], 'gold'); c.tube([k(-1.4, 13, 8), k(2, 14, 8), k(4, 13, 7)], [1.1], 'gold'); c.tube([k(9.6 + 7.4 * np.cos(t), 12 + 7.4 * np.sin(t), 7.6) for t in a], [.9], 'gold'); c.tube([k(-18, 13, 7), k(-20, 11, -4)], [1], 'gold')
    snout(c, lambda x, y: h(-2 + x, 38 + y, 27), p['mouth'], 4.4, .9 if E != 'fierce' else -.7)
    c.tube([k(17, 20, -2), k(26, 25, 0)], [1.8], 'mustard'); c.tube([k(26, 25, 0), k(29, 26.6, 0)], [1.6, .4], 'corkm')                                                            # a pencil behind the eye
    # a belt with everything that he has been needing for eleven years
    P = lambda t: h(33 * np.sin(t), 20 - 3 * np.cos(t), 24 * np.cos(t)); c.tube([P(t) for t in np.linspace(-1.35, 1.35, 21)], [2.2], 'leather')
    for t, m in ((-.75, 'teal'), (-.1, 'mustard'), (.55, 'plum')): b = P(t) + G @ np.array([0, -4, 2]); c.hull(b, slab(5, 5.4, 2, 1), 'leather', R=G); c.tube([b + G @ np.array([-2, 4, 1]), b + G @ np.array([-2.6, 10, 1])], [1.3], m); c.tube([b + G @ np.array([2, 4, 1]), b + G @ np.array([2.4, 8, 1])], [1.1], 'nickel')
    def arm(e, s, z, size, gap, sa):
        a = h(27 * s, 40, 11); b = g(e[0], e[1], z); m = lerp(a, b, .5) + G @ np.array([6 * s, -8, 4]); c.tube(bezier([a, m, m, b], 11), [6, 5, 5], 'crab'); d = b - a; ang = np.degrees(np.arctan2((G.T @ d)[1], (G.T @ d)[0])) - 90 + sa; return b, G @ rot('z', ang), size, gap
    if p['tools'] > 0:
        for e, s, z, size, gap, sa in ((p['lb'], 1, 14, .74, p['pb'], p['ab']), (p['la'], -1, 18, 1.12, p['pa'], p['aa'])): P_, D_, s_, g_ = arm(e, s, z, size, gap, sa); X = claw(c, P_, D_, s_, g_); A = X if s < 0 else None; B = X if s > 0 else B
    else:                                                                     # he has put them down, and now one sees that he has quite ordinary claws
        pts = []
        for e, s, z in ((p['lb'], 1, 14), (p['la'], -1, 18)):
            P_, D_, *_ = arm(e, s, z, 1, 0, 0); n = lambda x, y, w=0.: P_ + D_ @ np.array([x, y, w], float); c.blob(n(0, 4), (8.4, 9, 6.6), 'crab', R=D_); [c.tube(bezier([n(4 * q_, 8), n(8 * q_, 15), n(5 * q_, 21), n(1.4 * q_, 22)], 9), [4.4, 3.8, 1.6], 'crab') for q_ in (-1, 1)]; pts.append(n(0, 20))
        B, A = pts
    if p['rope'] > 0: M = lerp(A, B, .5) + G @ np.array([0, -10 + 7 * p['rope'], 6]); c.tube(bezier([A, M, M, B], 13), [1.2], 'twine'); c.blob(lerp(A, B, .5) + G @ np.array([0, -5 + 4 * p['rope'], 6]), 2.6, 'twine')
    if p['sleep'] >= 0: sleepy(c, k(24, 26, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


REST |= dict(aa=0., ab=0.)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(7, 0, 0), lean=-7, la=(-36, 76), pa=1.2, eyes='fierce', wink=0.), dict(pos=(-13, 0, 0), lean=9, la=(-68, 34), pa=.0, eyes='fierce', wink=0.), dict(pos=(0, 5, 0), lean=-5, la=(-46, 80), lb=(44, 82), pa=1.3, pb=1.3, eyes='fierce', wink=0., mouth=.8), dict(pos=(-20, 0, 0), lean=13, la=(-70, 38), lb=(-46, 60), pa=.0, pb=.0, eyes='fierce', wink=0., mouth=.6),
             dict(pos=(8, 1, 0), lean=-8, la=(-48, 66), lb=(46, 66), pa=1., pb=1., eyes='shut', tilt=-10), (dict(la=(-44, 58), lb=(40, 62), pa=1.2, pb=1.2, eyes='glad', wink=0.), dict(la=(-44, 58), lb=(40, 62), pa=0., pb=0., eyes='glad', wink=0.)), dict(pos=(0, -9, 0), squash=.86, tilt=12, la=(-54, 14), lb=(50, 16), aa=20, ab=-20, eyes='shut'), lambda t: dict(la=(-50, 48 + 1.6 * s(t)), lb=(38, 56 - 1.6 * s(t))))
    F['reach'] = [REST | dict(lean=5 + 2 * i, tilt=6, la=(-30, 78 + 3 * i), lb=(48, 74), pa=.9 - .3 * i, pb=.9 - .3 * i, wink=1.) for i in range(3)]                                                   # a second before he builds he takes hold of the rope
    F['build'] = [REST | dict(tilt=8, la=(-27, 66 + 5 * s(i / 4)), lb=(29, 72 - 5 * s(i / 4)), aa=-46, ab=46, pa=.1, pb=.1, rope=.5 + .5 * s(i / 4), phase=i / 4) for i in range(4)]
    F['cross'] = [REST | dict(la=(-46, 70 + 4 * (i % 2)), lb=(44, 70 - 4 * (i % 2)), pa=.2 + (i % 2), pb=1.2 - (i % 2), eyes='fierce', wink=0., mouth=.9, lean=-4) for i in range(4)]
    F['done'] = [REST | dict(tools=0., glasses=0., wink=0., la=(-44, 36 + 2 * s(i / 4)), lb=(44, 36 + 2 * s(i / 4)), eyes='glad' if i < 2 else 'open', mouth=.3 * (i % 2)) for i in range(4)]; return F
