"""Hopper from the Green Meadow, yesterday: still an egg, and good at jumping all the same."""
from guffaw import *
from raster import mix

MATS = FAIR | {'shell': (R('8c7c5c', 'c4b080', 'ecdcac', 'fff4d4', 'ffffff'), .35, .06), 'spot': (R('5c7c2c', '88a83c', 'b4cc5c'), .3, .05), 'body': (R('2c3424', '4c6026', '86982a', 'c4c63e', 'f6ee88'), .3, .04), 'leg': (R('4c2418', '80401e', 'bc6c26', 'e8a03c', 'ffd884'), .3, .05), 'claw': (R('4a3a44', '887468', 'c8b898', 'f0e8c8', 'ffffff'), .5)}
SIZE = W, H, OX, OY = 150, 130, 78, 12
REST = BASE | dict(air=0., tuck=0., open_=.35, big=0., lean=-3, spin=0.)


def draw(p):
    f = Figure(p, SIZE, 1.2 + .16 * p['big'], yaw=36, pitch=10); c = f.c; K = facing(c); t = p['phase'] * 6.283; T = f.T @ rot('z', p['spin']); k = p['tuck']; o = f.o + (0, 21 + p['air'] - 6 * k, 0); q = lambda x, y, z=0.: o + T @ np.array([x, y * f.q, z], float)
    for s in (-1, 1):                                              # legs that are already much too long for this house
        hip = q(-3, -8, 9 * s); ft = np.array([4 - 9 * min(p['air'] / 20, 1), max(0, p['air'] * .86 - 2) , 10 * s]) + f.o * (1, 0 if f.o[1] < 0 else 1, 1); kn = lerp(hip, ft, .5) + (-11 + 4 * min(p['air'] / 20, 1), 7 + 5 * k, 3 * s); c.tube([hip, kn], [3.7, 2.1], 'leg'); c.tube([kn, ft + (-1, 2, 0)], [1.9, 1.5], 'leg'); c.tube([ft + (-2, 1.5, 0), ft + (6, 1.2, 0)], [1.8, 1.2], 'claw'); [c.tube([lerp(kn, ft, v), lerp(kn, ft, v) + (-2.4, .6, 0)], [.7, .3], 'claw') for v in (.4, .6)]
    c.blob(q(0, 0), (12.6, 13.4 * f.q, 12.8), 'shell', R=T); c.blob(q(0, 5), (10, 13 * f.q, 10.2), 'shell', R=T, new=False)
    g = np.random.default_rng(6)
    for _ in range(26):
        v = g.normal(size=3); v /= np.linalg.norm(v); e = q(12.6 * v[0], 13.4 * v[1] - (0 if v[1] < 0 else -.0), 12.8 * v[2]); v[1] < .45 and c.blob(e - T @ v * .6, .9 + 1.1 * g.random(), 'spot')
    # a hole with a jagged rim, and somebody who looks out of it
    F = T @ rot('y', -26); u = 7 + 2.4 * p['open_']; m = q(0, 2.6) + F @ np.array([10.4, 0, 0]); c.blob(m, (2.6, u, u + 1.4), 'void', R=F)
    c.new()
    for i in range(11): a = i * .5712; r = 1.02; c.hull(m + F @ np.array([1.1, u * np.sin(a) * r, (u + 1.4) * np.cos(a) * r]), slab(1., 1.9, 1.9, .3), 'shell', R=F @ rot('x', 45 - np.degrees(a)), new=False)
    c.blob(m + F @ np.array([.4, -.6, 0]), (2.6, u - 1.2, u), 'body', R=F)
    for s in (-1, 1):
        e = m + F @ np.array([3, 1, 3.7 * s])
        if p['eyes'] == 'shut': stamp(c, e + K[:, 2], ['#  #', ' ## '], 5)
        else: c.blob(e, (1.8, 3.9, 3.2), 'white', R=F); stamp(c, e + F @ np.array([1.6, 0, 0]) + K[:, 2] * .6, ['##', '##', '##'], 5); p['eyes'] == 'fierce' and c.tube([e + F @ np.array([1.6, 3.9, 2.6 * s]), e + F @ np.array([1.8, 1.8, -2.4 * s])], [.9], 'body')
    if p['mouth'] > .4: c.blob(m + F @ np.array([2.8, -4.2, 0]), (1, 1.5, 1.9), 'void', R=F)
    for s in (-1, 1): a = q(4, 15.6, 2.6 * s); c.tube(bezier([a, a + (2, 8, 1 * s), a + (9 + 2 * np.sin(t + s) - 8 * p['sway'], 13, 3 * s)], 8), [.9, .5], 'body'); c.blob(a + (9 + 2 * np.sin(t + s) - 8 * p['sway'], 13, 3 * s), 1.4, 'leg')                 # his feelers have found a way out by themselves
    for A in ([(2, 16, 5), (-1, 12, 9), (2, 9, 10), (-2, 5, 12)], [(-6, 15, 4), (-7, 11, 8), (-5, 8, 10)]): [c.mark(q(*(lerp(np.array(v), np.array(w), j / 5) * 1.03)), hexc('6c5438'), 2.5) for v, w in zip(A, A[1:]) for j in range(6)]
    hand = []
    for s in (-1, 1): a = q(7, -3, 9 * s); h = np.array(p['handN' if s > 0 else 'handF'], float) + f.o + (4, 2 + p['air'], 0); c.tube([a, lerp(a, h, .5) + (0, 2, 2 * s), h], [1.7, 1.4], 'leg'); c.blob(h, 1.8, 'claw'); hand.append(h)
    if p['big']:                                                   # Fastest Egg wears a number
        n = q(-1, -4) + K[:, 2] * 13; c.hull(n, slab(6.4, 5, .8), 'cream', R=K @ rot('z', -4)); stamp(c, n + K[:, 2] * 2, [' # ', '## ', ' # ', ' # ', '###'], 6); [c.tube([n + K @ np.array([6 * s, 4.6, 0]), q(4 * s, 9, 9)], [.6], 'cream') for s in (-1, 1)]; [c.tube([o + (-20 - 3 * i, y, 6), o + (-31 - 5 * i, y, 6)], [.9, .4], 'dust2') for i, y in enumerate((-6, 2, 9))]
    if p['glow'] > 0: [c.blob(o + (24 * np.cos(v), 9 * np.sin(2 * v), 24 * np.sin(v)), 1.3, 'spark') for v in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, q(2, 22, 6), p['sleep'])
    return f.finish(MATS, hand[1], hand[1] + (3, 0, 0), hand[0])


def frames():
    F = moves(REST, reach=17, top=24, low=10, step=9, jump=0, heavy=.8); s = lambda t: np.sin(6.283 * t); F['idle'] = [REST | dict(phase=i / 6, squash=1 + .03 * s(i / 6), air=max(0, 3 * s(i / 6)), tuck=.2 * max(0, -s(i / 6))) for i in range(6)]; I = F['idle'][0]
    a = REST | dict(tuck=1., lean=-8, pos=(-5, 0, 0), eyes='fierce', squash=.93); b = REST | dict(air=9., pos=(14, 0, 0), lean=20, eyes='fierce', mouth=1.); F['wind'] = [mix(I, a, k) for k in (.4, .8, 1)]; F['slash'] = [b, b | dict(air=5.), mix(b, I, .5), mix(b, I, .85)]; F['draw'], F['stab'] = F['wind'], F['slash']
    F['raise'] = [a | dict(glow=u) for u in (0, .3, .7, 1.2)]; x = REST | dict(air=30., pos=(12, 0, 0), spin=-40, eyes='fierce', mouth=1.); F['final'] = [x | dict(pos=(4, 0, 0), spin=20), x, REST | dict(pos=(16, 0, 0), tuck=1., squash=.86, eyes='fierce'), mix(b, I, .7), I]
    d = REST | dict(tuck=1.3, squash=.94, lean=12, eyes='shut', open_=0.); F['down'] = [mix(F['hurt'][0], d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.5)]; return F
