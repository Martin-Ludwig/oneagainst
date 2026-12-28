"""Tea Egg: a ball full of holes on a long chain. It always steeps three minutes too long, and everything that it does takes as long as that."""
from gangway import *

W, H, OX, OY = SIZE = (176, 156, 96, 12)
MATS = GANG
REST = BASE | dict(lean=0, big=0., la=(-19, 14), lb=(19, 14), hop=0., gape=0., cx=9., cy=33., cup=0., drip=1.)


def draw(p):
    b = p['big']; k = 1 + .22 * b; f, c, T, g = stand(p, SIZE, 1.06, tip=-14); y0 = 20 + 2.6 * p['big'] + p['hop']; o = g(0, y0); D = T; r = 15.4 * k; h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); q = p['squash']
    for s in (-1, 1): ft = f.o + T @ np.array([6 * s, 2 + p['hop'] * .7, 3]); c.tube([h(5 * s, -12, 0), ft], [2], 'steel'); c.blob(ft + T @ np.array([-1.2, 0, 1]), (4.6, 2.5, 4.2), 'brass', R=T)
    up = 2.4 * max(p['gape'], .9 * b); c.blob(h(0, -1 - up, 0), (r, r * .98 * q, r), 'steel', R=D)
    for z in np.arange(0, 1): c.blob(h(0, 1 + up, 0), (r, r * .98 * q, r), 'steel', R=D, new=False)
    if p['gape'] > .1 or b: [c.blob(h((r + .3) * np.sin(a), up * np.sin(a * 5) * .6, (r + .3) * np.cos(a)), (3, 1.9 + up * .4, 2.4), 'leaft') for a in np.linspace(-1.5, 1.5, 11)]
    if b: [c.tube([h((r - 1) * np.sin(a), -1, (r - 1) * np.cos(a)), h((r + 5) * np.sin(a), 2, (r + 5) * np.cos(a)), h((r + 6) * np.sin(a), -7 - 3 * (i % 2), (r + 5) * np.cos(a))], [2, 2.6, 1], 'leaft') for i, a in enumerate((-1.45, -1.1, -.75, .8, 1.15, 1.5))]; [c.tube([h(x, -r * .5, r * .9), h(x, -r * .5 - l, r * .8)], [2, 1.5], 'brew') for x, l in ((-7, 5), (3, 8), (8, 4))]
    [c.tube([h((r + .7) * np.sin(a), y * (1.6 + up), (r + .7) * np.cos(a)) for a in np.linspace(-1.62, 1.62, 25)], [1.3], 'brass') for y in (-1, 1)]; c.hull(h(0, 0, r + 1.2), slab(3, 3.4 + up, 1.4, .8), 'brass')
    for i, la in enumerate((-58, -40, -24, 26, 43, 60)):                       # the holes, in rows, and what drips out of them
        m = max(3, int(13 * np.cos(np.radians(la)))); 
        for a in (np.arange(m) + .5 * (i % 2)) / m * 3.0 - 1.5 + 1.5 / m:
            v = np.array([np.cos(np.radians(la)) * np.sin(a), np.sin(np.radians(la)) * q, np.cos(np.radians(la)) * np.cos(a)]); w = h(*(v * (r + .1) + (0, np.sign(la) * (1 + up), 0)))
            if la > 0 and abs(v[0] * r) < 9 and la < 50: continue             # here it has its face
            [c.mark(w + D @ np.array([x, y, 0.]), hexc('4c2418'), 3) for x in (-.5, .5) for y in (-.5, .5)]
    face(c, lambda x, y: h(x, 9.6 + up + y * .9, r * .86 + .6), 4.4, p['eyes'], p['mouth'])
    t = (p['phase'] * 1.) % 1
    if p['drip'] > 0: [c.blob(h(x, -r - 1 - 4 * ((t + d) % 1), 6), (1.3, 1.9, 1.3), 'brew') for x, d in ((-3, 0), (6, .5))]
    c.hull(h(0, r + 1.8 + up, 0), drum(1.8, 4.2, 14, 3), 'brass'); a = h(0, r + 4 + up, 0); e = g(p['cx'], y0 + p['cy'] + up, 5)                          # its chain, and the small plate at the end of it
    m1 = lerp(a, e, .35) + T @ np.array([-7 * np.sign(p['cx'] + .1), 5, 0]); P = bezier([a, m1, lerp(a, e, .75) + T @ np.array([6 * np.sign(p['cx'] + .1), 3, 0]), e], 40); L = np.cumsum([0] + [np.linalg.norm(v - u) for u, v in zip(P, P[1:])]); n = max(4, int(L[-1] / 4.4)); at = lambda s: np.array([np.interp(s, L, [v[i] for v in P]) for i in range(3)])
    for i in range(n):
        u, v = at((i + .1) / n * L[-1]), at((i + .95) / n * L[-1]); d = (v - u) / (np.linalg.norm(v - u) + 1e-6); w = T[:, 2] if i % 2 else np.cross(d, T[:, 2]); c.new(); [c.tube([u + w * s * .2, lerp(u, v, .5) + w * s * 1.5, v + w * s * .2], [.95], 'steel', new=False) for s in (-1, 1)]
    d = e - at(L[-1] * .85); d = d / (np.linalg.norm(d) + 1e-6); w = np.cross(d, T[:, 2]); w = w / (np.linalg.norm(w) + 1e-6); z = T[:, 2]; [c.poly([e + z * s + w * 1.6, e + z * s + d * 3 + w * 5, e + z * s + d * 13 + w * 5, e + z * s + d * 13 - w * 5, e + z * s + d * 3 - w * 5, e + z * s - w * 1.6], 'mintp' if s > 0 else 'creamp', normal=z) for s in (0, .9)]; c.dot(e + z * 2 + d * 8, 3, 3, hexc('f8ecc4'))
    A = mitten(c, g, (*p['la'], 15), (-14, y0 + 2, 5), (-4, -3, 4), (2, 1.8), 'steel', 'glove', T, .84); B = mitten(c, g, (*p['lb'], 14), (14, y0 + 2, 5), (4, -3, 4), (2, 1.8), 'steel', 'glove', T, .84)
    if p['cup'] > 0: C = g(0, 9 * p['cup'], 0); c.hull(C, drum(9, 17, 22, 23), 'icing'); c.hull(C + T @ np.array([0, 8.4, 0]), drum(1, 23.6, 22), 'mintp'); c.hull(C + T @ np.array([0, 9.2, 0]), drum(.6, 21.6, 22), 'brew')
    if p['sleep'] >= 0: sleepy(c, h(10, 18, 4), p['sleep'])
    return f.finish(MATS, A, e if p['cy'] < 25 else A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(pos=(-6, 0, 0), lean=-7, la=(-12, 24), lb=(18, 28), cx=16, cy=28, eyes='fierce'), dict(pos=(9, 0, 0), lean=10, la=(-37, 25), lb=(17, 18), cx=20, cy=26, eyes='fierce', mouth=1.), dict(pos=(-3, 0, 0), hop=5, cx=2, cy=40, la=(-25, 24), lb=(25, 24), cup=1., gape=.7, eyes='shut', drip=0.), dict(pos=(11, 4, 0), hop=6, lean=16, la=(-14, 42), lb=(24, 34), cx=-46, cy=2, gape=1., eyes='fierce', mouth=1.),
        dict(pos=(-6, 1, 0), lean=-14, la=(-24, 34), lb=(24, 34), gape=1., cx=20, cy=26, eyes='shut', mouth=1.), (dict(la=(-12, 20), lb=(12, 20), eyes='glad'), dict(la=(-4, 20), lb=(4, 20), eyes='glad')), dict(hop=-3, lean=-10, la=(-24, 5), lb=(24, 5), gape=1., cx=36, cy=-3, eyes='shut'), lambda t: dict(cx=9 + 2.4 * s(t), hop=0.))
