"""Old Blue: the color itself, a whale of a wave with one eye. It wants to go home and does not understand why everybody shouts.

size, 1 to .6: it tries to be a smaller sky. calm: the crest lies down and it sleeps like a bay."""
from bay import BAY
from snow import *
from tide import bezier, mix, sheet

MATS = WINTER | BAY | {'deepb': (R('0c1c5c', '143488', '1c50b8', '2c74dc'), .3), 'mid': (R('143c98', '1c5ccc', '3088f0', '64b4fc', 'a8dcff'), .5, .02), 'belly': (R('3078c8', '64ace8', 'a4d8fa', 'dcf4ff'), .2, .1), 'foam': (R('90c4ec', 'd0ecfc', 'ffffff'), 0, .3), 'iris': (R('0c1430', '1c2850'), .5), 'white2': (R('b8d0ec', 'f0f8ff', 'ffffff'), .1, .3)}
SIZE = W, H, OX, OY = 336, 214, 176, 14
REST = BASE | dict(handN=(0, 0, 0), handF=(0, 0, 0), lean=0, size=1., rise=0., calm=0., spout=0., side=0.)


def draw(p):
    z = p['size']; f = Figure(p | dict(lean=0), SIZE, 1.42 * z, yaw=22, pitch=8); c, o = f.c, f.o / z; t = p['phase'] * 6.283; ln = p['lean']; q = p['squash']; calm = p['calm']; rise = p['rise']
    def spine(u): x = -74 + 134 * u; y = (13 + 31 * np.sin(np.clip(u * 1.12, 0, 1) * np.pi * .62) ** 1.5 * (1 + .25 * rise)) * q * (1 - .42 * calm); return V(x + ln * u * .9 + o[0], y + max(o[1], 0) + 1.2 * np.sin(t - u * 5), 0)
    def girth(u): return 5 + 27 * np.sin(np.clip(u * .93 + .04, 0, 1) * np.pi) ** .8 * (1 - .1 * calm)
    U = np.linspace(0, 1, 26); c.tube([spine(u) for u in U], [girth(u) for u in U], 'mid')
    for i, a in enumerate(np.linspace(-.8, .8, 7)): c.tube([spine(u) + V(3, -girth(u) * (.80 - .1 * abs(a)), girth(u) * a) for u in np.linspace(.44, .99, 12)], [2, 5.4, 5, 3], 'belly', new=True)                                     # folds along the throat, like a beach after the tide
    for s in (-1, 1):
        tl = spine(0); c.tube([tl, tl + V(-14, 13 - 9 * calm + 3 * np.sin(t), 7 * s), tl + V(-26, 25 - 17 * calm + 5 * np.sin(t), 23 * s)], [7, 7, 2.6], 'mid'); c.tube([tl + V(-20, 23 - 15 * calm + 4 * np.sin(t), 16 * s), tl + V(-29, 27 - 17 * calm + 5 * np.sin(t), 26 * s)], [2.4, 1.6], 'foam')
    # the crest: it curls over the head and breaks into foam
    c.hull(V(-8 + o[0], 1.6, 0), [((0, 1, 0), 1.6), ((0, -1, 0), 2)] + [((np.cos(a), 0, np.sin(a) * 2.6) / np.hypot(np.cos(a), np.sin(a) * 2.6), 80 * np.hypot(np.cos(a), np.sin(a)) / np.hypot(np.cos(a), np.sin(a) * 2.6)) for a in np.arange(24) * .2618], 'mid')
    H0 = 34 * (1 - .8 * calm) * (1 + .5 * rise)
    for i, zz in enumerate(np.linspace(-24, 24, 9)):
        w = np.sqrt(1 - (zz / 30) ** 2); b = spine(.62) + V(0, girth(.62) * .8 * w, zz); m1 = b + V(16, H0 * w, 0); m2 = b + V(40, H0 * 1.06 * w, 0); e = b + V(47 + 3 * np.sin(t + i), H0 * .42 * w + 3 * np.sin(i * 1.7 + t), 0)
        c.tube(bezier([b - V(24, 6, 0), m1, m2, e], 11), [5, 5.4, 4.6, 3.2], 'mid' if i % 2 else 'deepb', new=True); c.blob(e, (5, 4.4, 4), 'foam'); c.blob(e + V(2, -5, 1.4), 2.8, 'foam', new=False)
        r = np.random.default_rng(i + int(p['phase'] * 6)); [c.blob(e + V(r.uniform(0, 13), r.uniform(-13, 7), r.uniform(-4, 4)), r.uniform(1, 2), 'foam') for _ in range(2 + 2 * (rise > .3))]
    F = rot('y', -26 + p['turn']); ey = spine(.90) + V(0, 4, 0); g = girth(.90); h = lambda *v: ey + F @ V(*v)
    eo = {'shut': 0, 'wide': 1.15, 'fierce': .8, 'tired': .55}.get(p['eyes'], .9); k = h(g * .86, 4, 11)
    if eo: c.blob(k, (4.4, 9 * eo, 9.4), 'white2', R=F); c.blob(k + F @ V(2.6, -1.4, .2), (3, 6.8 * min(eo, 1), 6), 'iris', R=F); c.blob(k + F @ V(5, 2.8 * eo, -1.4), (1.2, 1.9, 1.9), 'white2', R=F)
    else: c.tube([k + F @ V(3, -1 - 2.4 * np.sin(a), 8.6 * np.cos(a)) for a in np.linspace(0, np.pi, 11)], [1.4], 'iris')
    if eo and not calm: c.tube([k + F @ V(-1, 15.5 + 3.4 * np.sin(a) + 2.2 * np.cos(a), -7.5 * np.cos(a) + 3) for a in np.linspace(.35, 2.8, 9)], [.7, 1.5, 1.9, 1.5, .7], 'deepb')                          # a round brow high over the eye, never a straight line on it: that would make him angry
    if not calm: d = k + F @ V(-3, 4 - 3 * np.sin(t), 17); c.tube([d + V(0, 5, 0), d], [.5, 2.2], 'foam')                                                  # it would like to apologise
    m = p['mouth']; c.blob(h(g * .93, -10.6, 9), (1.4, 1.3 + 2.6 * m, 2.6 + 1.2 * m), 'iris', R=F)                                   # a small round "oh"
    for s in (-1, 1): b = spine(.62) + V(0, -10, 25 * s); c.tube([b, b + V(-8, -13 + 6 * rise, 10 * s), b + V(-20, -17 + 12 * rise, 13 * s)], [7, 5.6, 2], 'deepb')
    for i in range(34):                                                                                    # it stands in its own spray
        r = np.random.default_rng(i); a = r.uniform(0, 6.283); x = 80 * np.cos(a) - 8; c.blob(V(x + o[0], 2 + abs(1.6 * np.sin(t + i)), 30 * np.sin(a)), (r.uniform(5, 9), r.uniform(1.6, 3), r.uniform(4, 7)), 'foam' if i % 3 else 'belly', new=i % 2 == 0)
    if p['spout'] > 0: b = spine(.5) + V(0, girth(.5), 0); [c.tube(bezier([b, b + V(0, 26 * p['spout'], 0), b + V(9 * s, 34 * p['spout'], 4), b + V(17 * s, 16 * p['spout'], 6)], 9), [2.6, 2, 1.2], 'belly') for s in (-1, 0, 1)]
    if p['glow'] > 0: [c.blob(spine(.5) + V(74 * np.cos(i * .7 + p['glow']), 20 + 34 * np.sin(i * 1.9), 30 * np.sin(i * .7)), 1.4 + p['glow'], 'foam') for i in range(12)]
    if p['sleep'] >= 0: sleepy(c, h(6, 46, 8), p['sleep'])
    return f.finish(MATS, h(g, 0, 0), h(g, -10, 0), h(g, 0, 0), ember=hexc('a8dcff'))


def V(*v): return np.array(v, float)


def frames(size=1.):
    P = lambda **k: REST | dict(size=size) | k; I = [P(phase=i / 6, eyes='shut' if i == 5 else 'open', squash=1 + .015 * np.sin(i * 1.05)) for i in range(6)]; go, back = sheet(I[0], mix); a = P(lean=-16, pos=(-7, 0, 0), rise=.5, eyes='wide'); b = P(lean=22, pos=(12, 0, 0), rise=.1, mouth=.8, eyes='wide'); F = dict(idle=I, wind=go(a)); F['slash'] = [b, b | dict(rise=0)] + back(b)
    w = P(rise=1., squash=1.08, lean=-8, spout=1., eyes='wide'); F['raise'] = go(w); F['final'] = [P(lean=26, rise=.2, mouth=1., eyes='wide', pos=(14, 0, 0), squash=.92)] * 2 + back(b); g = P(spout=.6, eyes='shut', glow=.6); F['gather'] = [mix(I[0], g, k) | dict(eyes='shut') for k in (.4, .7, 1, 1)]; F['cast'] = [P(spout=1., mouth=.6)] * 2 + back(P(spout=.6))
    hurt = P(lean=-20, pos=(-10, 0, 0), eyes='shut', mouth=.8); F['hurt'] = [hurt, mix(hurt, I[0], .5) | dict(eyes='shut')]; d = P(calm=1., eyes='shut'); F['down'] = [mix(I[0], d, .5) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
