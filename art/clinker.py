"""Old Clinker: a lump of slag that was meant to be a bell. One single place on him is smooth, and he turns it away with every move.

patch: 1 when it is in front, 0 when only crust is there. ring: how loud he sounds."""
from yard import *

W, H, OX, OY = SIZE = (220, 160, 116, 14)
MATS = YARD
REST = BASE | dict(lean=0, patch=1., ring=0., la=(-34, 16), lb=(34, 16), glow=.4)
#        the lump, from the back to the front: place, size
LUMP = ((0, 38, -6, 33, 32, 24), (-22, 30, 0, 17, 20, 18), (24, 34, -2, 17, 23, 18), (10, 62, -4, 21, 16, 17), (-15, 58, -2, 15, 13, 15), (0, 22, 6, 28, 17, 19), (30, 18, 4, 12, 13, 13))
CRACK = (((-24, 40), (-17, 34), (-20, 26), (-12, 19)), ((26, 46), (20, 40), (25, 32), (18, 24)), ((4, 74), (10, 68), (6, 62)))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-12); q = p['squash']; o = g(0, 0); h = lambda x, y, z=0.: g(x, y + 3, z); D = T; r = np.random.default_rng(7); k = p['patch']
    for s in (-1, 1): boot(c, f.o + T @ np.array([14 * s, 4, 6]), T, 'slag2', 2.2)
    for i, (x, y, z, a, b, d) in enumerate(LUMP): c.blob(h(x, y, z), (a, b * q, d), 'slag', R=D @ rot('z', 9 * (i % 3 - 1)), new=i == 0)
    for i in range(26):                                                       # crust: small lumps, and holes where a bubble has burst
        a, y = r.uniform(-1.35, 1.35), r.uniform(12, 70); x = (31 - .010 * (y - 30) ** 2) * np.sin(a); z = 22 * np.cos(a)
        if abs(x + 2) < 21 and 16 < y < 62: continue
        c.blob(h(x, y, z), r.uniform(3, 6.4), ('slag', 'slag2')[i % 2])
    for x, z, l in ((14, -4, 9), (5, 2, 13), (22, -6, 6)): spike(c, h(x, 72 if x < 20 else 60, z), h(x + 3, 76 + l if x < 20 else 68 + l, z), 5.5, 'slag2')                    # what stood in the mouth of the mould
    F = lambda x, y, z=24.6: h(x - 2, y, z)
    if k > .5:                                                                # the smooth place: it is as round as a bell and shines like one
        c.blob(F(0, 28, 19), (19.5, 16.5, 9), 'slag2', R=D); c.blob(F(0, 28, 21.6), (17, 14.4, 8), 'bell', R=D); [c.mark(F(12.6 * np.cos(a) * 1.02, 28 + 10.6 * np.sin(a), 28), hexc('8c5018'), 4) for a in np.arange(0, 6.283, .03)]; [c.mark(F(-9 + u, 32 + u * .9, 30), hexc('ffffff'), 6) for u in np.arange(0, 6, .4)]
    else:                                                                     # and this is the other side of him
        c.blob(F(0, 28, 18), (20, 16, 9), 'slag2', R=D); [c.blob(F(x, y, 25), s, m, R=D) for x, y, s, m in ((-10, 33, 7, 'slag'), (5, 35, 8, 'slag2'), (12, 25, 6.6, 'slag'), (-4, 23, 8, 'slag'), (-15, 22, 5, 'slag2'), (6, 17, 5.6, 'slag'))]; c.blob(h(35, 50, 2), (5, 11, 9), 'bell', R=D)
        [c.tube([F(x, y, 32) for x, y in P], [1.1], 'hot') for P in (((-12, 26), (-5, 30), (0, 27)), ((3, 24), (8, 29), (13, 31)))]
    for P in CRACK: c.tube([h(x, y, 21) for x, y in P], [1.3 + .5 * p['glow']], 'hot')
    c.blob(F(0, 54, 14), (17, 10.4, 9), 'slag', R=D); face(c, lambda x, y: F(x, 55.6 + y, 24.4), 6, p['eyes'], p['mouth'], 1.2); [c.tube([F(s * 11, 61 + e, 22), F(s * 2.6, 61 - e * .4 - (2.4 if p['eyes'] == 'fierce' else 0), 24)], [2.4, 1.8], 'slag2') for s, e in ((-1, 1), (1, 1))]                  # brows of an old speaker
    if p['ring'] > 0:                                                         # one can see that he sounds
        for j in range(2 + int(p['ring'] > .6)):
            R0 = 47 + 9 * j
            for s in (-1, 1): c.tube([g(R0 * s * np.cos(a), 44 + R0 * np.sin(a) * .8, 10) for a in np.linspace(-.42, .42, 9)], [1.7 - .3 * j], 'bell')
    A = B = None
    for s, e, z in ((-1, p['la'], 22), (1, p['lb'], 14)):
        a, b_ = h(29 * s, 44, 4), g(*e, z); m = lerp(a, b_, .5) + D @ np.array([7 * s, 1, 4]); c.tube([a, m, b_], [7.4, 6.6, 6.2], 'slag'); c.blob(b_, (9, 8.4, 8.4), 'slag2'); [c.blob(b_ + D @ np.array([-3 + 4 * i, -5, 5]), 3.2, 'slag') for i in range(3)]; A, B = (b_, B) if s < 0 else (A, b_)
    if p['sleep'] >= 0: sleepy(c, h(26, 74, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-7, 0, 0), lean=-7, la=(-30, 52), lb=(34, 20), eyes='fierce'), dict(pos=(12, 0, 0), lean=9, la=(-58, 26), lb=(30, 18), eyes='fierce', mouth=1.), dict(pos=(-5, 0, 0), lean=-10, la=(-36, 72), lb=(38, 70), eyes='fierce', glow=1.4), dict(pos=(14, 0, 0), lean=16, la=(-52, 14), lb=(-30, 16), eyes='fierce', mouth=1., glow=1.4),
        dict(pos=(-6, 1, 0), lean=-10, la=(-42, 44), lb=(42, 44), eyes='shut', mouth=1.), (dict(la=(-12, 30), lb=(12, 30), eyes='glad'), dict(la=(-5, 30), lb=(5, 30), eyes='glad')), dict(squash=.74, lean=-5, la=(-40, 8), lb=(40, 8), eyes='shut', glow=0.), lambda t: dict(la=(-34, 16 + s(t))))
    F['away'] = [q | dict(patch=0.) for q in F['idle']]; F['turn'] = [REST | dict(patch=1., squash=.93, twist=0, turn=26.), REST | dict(patch=0., squash=.93, turn=-26.)]                         # half a turn on the heel, from one to the other
    F['ring'] = [REST | dict(ring=(.4, .8, 1., .8, .5, .3)[i], pos=((-1) ** i * (2.4 - .4 * i), 0, 0), la=(-40, 48), lb=(40, 48), eyes='wide', mouth=1., phase=i / 6) for i in range(6)]
    F['speech'] = [REST | dict(la=(-30, 40 + 3 * s(i / 6)), mouth=float(i % 2), phase=i / 6) for i in range(6)]; return F
