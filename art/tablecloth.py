"""The Tablecloth: it holds on to the evening, so that nothing gets spilled. A round table stands below it, but nobody has seen that table for years."""
from guffaw import *
from raster import mix

BLUE, PALE = R('142448', '1c3c68', '2c5c8c', '4c88b0', '90c4d8'), R('7c7498', 'b4acc0', 'e0d8d4', 'f8f0e0', 'fffaf0')
MATS = FAIR | {'blue': (BLUE, .05, .06), 'pale': (PALE, .05, .04), 'half': (R('3c4c7c', '5c7ca4', '80a8c4', 'acd0dc', 'dcf0f0'), .05, .05), 'lace': (R('a49cb8', 'd4d0dc', 'fcf8f4', 'ffffff', 'ffffff'), 0, .15), 'leg': (R('3c2430', '6c4038', '9c6440', 'cc9458', 'f0c888'), .4, .05),
    'wine': (R('4c2868', '7c48a0', 'b078cc', 'e4b8f0'), .5, .1), 'wick': (R('ffb040', 'ffe080', 'fff8d0'), 'glow'), 'wax': (R('b8a088', 'ecdcc0', 'fffaec', 'ffffff'), .2, .15)}
SIZE = W, H, OX, OY = 216, 150, 110, 12
REST = BASE | dict(handN=(4, 27, 38), handF=(30, 40, -27), lean=0, rise=0., fold=0., flat=0., slip=0., spill=0., glasses=3)


def check(i, j): return 'half' if (i + j) % 2 else 'blue' if i % 2 else 'pale'


def patch(c, at, U, V, n, m, k=2):
    """A piece of checked cloth. at: where a point of it lies, k: how many small faces one check has across."""
    P = [[at(U[0] + (U[1] - U[0]) * i / (n * k), V[0] + (V[1] - V[0]) * j / m) for j in range(m + 1)] for i in range(n * k + 1)]; c.new()
    for i in range(n * k):
        for j in range(m):
            q = [P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]]
            for t in ((0, 1, 2), (0, 2, 3)): c.poly([q[x] for x in t], check(i // k, j), new=False)


def glass(c, o, T, spill=0.):
    """A stem, a cup and something violet in it. spill tips it over."""
    B = T @ rot('z', -84 * spill); g = lambda x, y, z=0: o + B @ np.array([x, y, z], float); c.hull(g(0, .5), drum(.6, 2.8, 12), 'glass', R=B); c.tube([g(0, 1), g(0, 5)], [.9], 'glass'); c.hull(g(0, 8.8), drum(3.8, 1.4, 14, 4.1), 'wine', R=B); c.hull(g(0, 13), drum(.7, 4.4, 14), 'glass', R=B)


def draw(p):
    f = Figure(p, SIZE, 1.14, yaw=34, pitch=15); c, at, T = f.c, f.at, f.T; K = facing(c); t = p['phase'] * 6.283; up = p['rise']; q = p['fold']; s0 = p['slip']; top = 41.; R0 = 19.
    for a in (.6, 2.2, 3.7, 5.3): c.tube([(R0 * .8 * np.cos(a) - s0 * 0, 0, R0 * .8 * np.sin(a)), (R0 * .62 * np.cos(a), top - 2, R0 * .62 * np.sin(a))], [1.7, 2.4], 'leg')
    c.hull((0, top - 1.6, 0), drum(1.2, R0 - .6, 24), 'leg')                                 # the table. It is only there to be covered
    A = T @ rot('y', -28); sh = np.array([-40 * s0, up, 0.])
    if q < .5:
        w = np.sin(t); hem = lambda a: 8 + 5 * np.cos(7 * a + .6 * w) + 3 * np.sin(3 * a)       # how the folds fall
        def drape(a, v):
            """a: around, v: from the edge of the table down to the hem."""
            k = v ** 1.2; r = R0 + 1 + (6 + 1.2 * hem(a) * .5 + 6 * p['sway'] * np.cos(a)) * k + 1.3 * np.cos(7 * a + .6 * w) * k; y = top + .4 - (top - 5 - up * .4 - 1.6 * np.cos(7 * a)) * v
            y += 3 * abs(s0) * v; return f.o + sh + A @ np.array([r * np.cos(a), y, r * np.sin(a)])
        patch(c, drape, (-np.pi, np.pi), (0, 1), 14, 5, 3)
        N = 90; c.tube([drape(a, 1.) + (0, -.6, 0) for a in np.linspace(-np.pi, np.pi, N)], [1.3], 'lace')
        c.new(); g = 7.6; n = int(R0 // g) + 1
        c.hull(f.o + sh + (0, top + .4, 0), drum(.7, R0 + 1.2, 30), 'pale', R=A)
        for i in range(-n, n + 1):                                # the checks go on across the top
            for j in range(-n, n + 1):
                x, z = i * g, j * g
                if np.hypot(x, z) + g * .62 < R0 + 2 and (i % 2 or j % 2): c.hull(f.o + sh + A @ np.array([x, top + 1., z]), slab(g / 2, .3, g / 2), 'blue' if i % 2 and j % 2 else 'half', R=A, new=False)
        # its face: two folds that look, one that frowns and one that speaks
        e = lambda a, v, k=1.: drape(a, v) + A @ np.array([np.cos(a), 0, np.sin(a)]) * k
        for s in (-1, 1):
            m = .30 + .30 * s
            if p['eyes'] == 'shut': c.tube([e(m - .15, .28), e(m, .335), e(m + .15, .28)], [1.1], 'suit')
            else: c.blob(e(m, .29, .2), (2.2, 3.7, 2.4), 'suit', R=A); c.blob(e(m, .26, 2.2) + K[:, 2] * 1.2, .9, 'white'); z = -.05 if p['eyes'] == 'fierce' else .02; c.tube([e(m - .17 * s, .15 - 1.0 * z, 1.4), e(m + .2 * s, .13 + 1.0 * z, 1.4)], [1.9, 1.4], 'pale')
        o_ = p['mouth']; c.tube([e(.10, .52 - .05 * o_), e(.30, .50 + .10 * o_), e(.50, .52 - .05 * o_)], [1.3 + 1.4 * o_], 'suit')
        # what stands on it. It stays when the cloth goes
        base = np.array([0, top - .2, 0]) if s0 > .3 else f.o + sh + (0, top + 1, 0)
        for i, (a, r) in enumerate(((.5, 11), (2.5, 11.5), (4.5, 11))[:int(p['glasses'])]): glass(c, base + A @ np.array([r * np.cos(a), 0, r * np.sin(a)]), A, p['spill'] if i != 1 else p['spill'] * .4)
        u = base; c.hull(u + (0, .8, 0), drum(.8, 3.6, 14), 'gold'); c.tube([u, u + (0, 10, 0)], [1.9, 1.7], 'wax'); c.blob(u + (.4 * w, 12.6, 0), (1.5, 2.8, 1.5), 'wick')
        # two corners are its hands
        hands = []
        for s in (-1, 1):
            h = np.array(p['handN' if s > 0 else 'handF'], float) + f.o + sh * (1, .6, 1); a = f.o + sh + A @ np.array([R0 * .1, top - 4, R0 * .92 * s]); m = lerp(a, h, .5) + (0, -5, 3 * s); L = bezier([a, m, h], 12)
            for i in range(11): r = 5.2 - .22 * i; c.tube([L[i], L[i + 1]], [r, r - .22], ('blue', 'half', 'pale', 'half')[(i // 2) % 4], new=i == 0)
            d = (h - m) / np.linalg.norm(h - m); c.blob(h, 3.4, 'pale'); [c.tube([h, h + d * 5 + (0, z, 2.6 * z)], [2., .7], 'lace') for z in (-1.4, 1.4)]; hands.append(h)
        near, far = hands[1], hands[0]
    else:                                                        # folded, as in a cupboard. Somebody has done that with care
        u = (0, top - .4, 0)
        for i in range(5): r = 14.6 - .5 * (i % 2); c.hull(np.array(u) + (0, 1.4 + 2.5 * i, 0), slab(r, 1.2, r * .92, .9), ('pale', 'half', 'blue', 'half', 'pale')[i], R=A); c.tube([np.array(u) + A @ np.array([r * .98, .4 + 2.5 * i, -r * .9]), np.array(u) + A @ np.array([r * .98, .4 + 2.5 * i, r * .9])], [.8], 'lace')
        v = np.array(u) + (0, 13, 0)
        for i in range(-2, 3):
            for j in range(-2, 3): (i % 2 or j % 2) and c.hull(v + A @ np.array([i * 5.4, 0, j * 5]), slab(2.7, .4, 2.5), 'blue' if i % 2 and j % 2 else 'half', R=A, new=False)
        for s in (-1, 1): stamp(c, np.array(u) + A @ np.array([15, 8.6, 5 * s]), ['#   #', ' ### '], 6)
        stamp(c, np.array(u) + A @ np.array([15, 4.6, 0]), [' ## '], 6); near = far = v
    if p['glow'] > 0: [c.blob(at((31 * np.cos(q_), 52 + 7 * np.sin(2 * q_), 31 * np.sin(q_))), 1.3, 'wick') for q_ in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, (6, 60, 8), p['sleep'])
    return f.finish(MATS, near, near + (3, 0, 0), far)


def frames():
    s = lambda t: np.sin(6.283 * t); F = dict(idle=[REST | dict(phase=i / 6, handN=(4, 27 + 1.6 * s(i / 6), 38), handF=(30, 40 - 1.6 * s(i / 6), -27)) for i in range(6)]); I = F['idle'][0]; go = lambda a: [mix(I, a, k) | dict(eyes='fierce') for k in (.4, .8, 1)]; back = lambda b: [mix(b, I, .5), mix(b, I, .85)]
    a = REST | dict(handN=(-12, 60, 32), sway=-.4, eyes='fierce', lean=-6); b = REST | dict(handN=(46, 22, 20), sway=1., eyes='fierce', mouth=1., lean=8, pos=(6, 0, 0)); F['wind'] = go(a); F['slash'] = [b, b | dict(handN=(44, 14, 20))] + back(b)
    d = REST | dict(handF=(0, 62, -30), sway=-.4, eyes='fierce', lean=-6); e = REST | dict(handF=(47, 30, -14), sway=1., eyes='fierce', mouth=.8, lean=8, pos=(6, 0, 0)); F['draw'] = go(d); F['stab'] = [e, e | dict(handF=(46, 22, -12))] + back(e)
    g = REST | dict(handN=(4, 62, 34), handF=(10, 66, -30), eyes='shut', glow=1.); F['gather'] = [mix(I, g, k) | dict(eyes='shut', glow=k) for k in (.3, .6, .9, 1)]; F['cast'] = F['slash']
    r = REST | dict(rise=22., handN=(0, 56, 40), handF=(8, 62, -38), eyes='fierce', glow=1.2, mouth=.4); F['raise'] = [mix(I, r, k) | dict(eyes='fierce') for k in (.35, .65, .9, 1)]; x = REST | dict(rise=-1., handN=(26, 10, 44), handF=(48, 18, -30), sway=2., eyes='fierce', mouth=1.); F['final'] = [mix(r, x, .55), x, x | dict(sway=2.4)] + back(x)
    y = REST | dict(slip=1., handN=(6, 34, 38), handF=(22, 50, -26), eyes='open', mouth=1., sway=.8, rise=-3.); F['pulled'] = [mix(I, y, .5), y | dict(slip=.8), y, mix(I, y, .4)]                                 # somebody has pulled it, and the glasses have not noticed
    h = REST | dict(handN=(-4, 54, 36), handF=(22, 58, -28), eyes='shut', mouth=.8, sway=-1., spill=1., slip=.2); F['hurt'] = [h, mix(h, I, .5) | dict(eyes='shut')]
    F['down'] = [mix(h, y, .6) | dict(eyes='shut', spill=0.), y | dict(eyes='shut', glasses=0), REST | dict(fold=1., sleep=.1), REST | dict(fold=1., sleep=.5)]; return F
