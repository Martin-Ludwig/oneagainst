"""The Portrait: a gold frame on three legs. It takes a step back, puts its head to one side, and paints everybody nicer than they are."""
from sugarloaf import *

W, H, OX, OY = SIZE = (214, 172, 112, 12)
MATS = SUGAR
REST = BASE | dict(lean=0, la=(-44, 62), lb=(42, 50), tilt=0., back=0., brush=70., pale=0., step=0., lower=0., swash=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-14); dy = p['lower']; o = g(0, 50 - dy); D = T @ rot('z', p['tilt']) @ rot('x', -7 - p['back']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); dull = p['pale'] > .5; q = lambda m: 'p_' + m if dull else m
    # three legs, and one of them is always a little behind
    for x, u in ((-1, -p['step']), (1, p['step'])): c.tube([h(13 * x, 26, -4), T @ np.array([23. * x + u, 1.6, 6]) + f.o * (1, 0, 1)], [2.6, 2.2], 'wood'); c.blob(T @ np.array([23. * x + u, 1.4, 6]) + f.o * (1, 0, 1), 2.8, 'gold')
    c.tube([h(0, 40, -6), T @ np.array([8., 1.6, -30]) + f.o * (1, 0, 1)], [2.4, 2], 'wood'); c.tube([h(-20, -6, 1), h(20, -6, 1)], [2.4], 'wood')
    # the canvas, and on it the nicest face of the town
    c.hull(h(0, 32, 0), slab(23, 30, 1.6), q('mintp'), R=D); fl = lambda v, r, m, new=True: c.blob(h(v[0], v[1], v[2]), (r[0], r[1], r[2]), q(m), R=D, new=new)
    c.hull(h(0, 9, .8), slab(22.6, 7, 1.6, .3), q('water'), R=D); fl((0, 10, 2.6), (16, 11, 2.2), 'grape'); fl((0, 21, 3), (5, 6, 2), 'skin'); fl((0, 44, 1.6), (17.4, 16, 2.2), 'hairp'); fl((0, 36, 3.6), (13, 14.4, 2.6), 'skin')
    for x, y, r in ((-9, 50, 7), (1, 53, 8), (10, 49, 6.4), (15, 40, 5), (-15.4, 41, 4.6), (-16, 32, 4), (16, 31, 4)): fl((x, y, 4.2), (r, r * .8, 2), 'hairp', x == -9)
    face_ = lambda x, y: h(x, 36 + y, 7.4); eyes(c, face_, 5.6, 'open' if p['eyes'] == 'open' else p['eyes'], 1.2)
    if p['eyes'] in ('open', 'fierce'): [c.mark(face_(s * (8.4 + i), 1.6 + i), INK, 9) for s in (-1, 1) for i in (0, 1)]                                            # lashes, for it has painted itself too
    v = p['mouth']; [c.mark(face_(x, -8 + (abs(x) > 2) * (1 if p['eyes'] != 'shut' else -1) - 2 * k), INK if k or v < .3 else hexc('5c2440'), 9) for x in range(-3, 4) for k in ((0, 1) if v > .3 and abs(x) < 3 else (0,))]
    # the frame is heavy, and all of its corners are gold
    for x in (-1, 1): c.hull(h(25.6 * x, 32, 1.6), slab(3.6, 35, 3.8, 1.6), 'gold', R=D); c.hull(h(20.8 * x, 32, 3.2), slab(1.2, 30, 1.4, .4), 'wood', R=D)
    for y in (-1, 1): c.hull(h(0, 32 + 33 * y, 2.0), slab(28, 3.6, 3.8, 1.6), 'gold', R=D); c.hull(h(0, 32 + 28.4 * y, 3.2), slab(21, 1.2, 1.4, .4), 'wood', R=D)
    [(c.blob(h(25 * x, 32 + 33 * y, 4), (6, 6, 4), 'gold', R=D), c.blob(h(25 * x, 32 + 33 * y, 7), (2.6, 2.6, 2), 'lilac', R=D)) for x in (-1, 1) for y in (-1, 1)]
    c.blob(h(0, 69, 3), (9, 6, 3.4), 'gold', R=D); [c.blob(h(8.6 * s, 67.6, 3), (5, 3.6, 3), 'gold', R=D, new=False) for s in (-1, 1)]; c.blob(h(0, 70, 6.4), (3.4, 3, 2), 'lilac', R=D)
    # a brush on one side, and all the paint on the other
    L = mitten(c, g, (*p['la'], 16), tuple(np.linalg.solve(T, h(-26, 36, 2) - f.o)), (-2, -8, 3), (2.6, 2.2), 'wood', 'glove', T); N = mitten(c, g, (*p['lb'], 14), tuple(np.linalg.solve(T, h(26, 36, 2) - f.o)), (3, -8, 3), (2.6, 2.2), 'wood', 'glove', T)
    a = np.radians(p['brush']); d = T @ np.array([-np.cos(a), np.sin(a), .25]); r = L + T @ np.array([0, 0, 4.]); tip = r + d * 34; c.tube([r - d * 13, r + d * 20], [1.3, 1.9], 'wood'); c.tube([r + d * 19, r + d * 25], [3], 'gold'); c.tube([r + d * 25, r + d * 30, r + d * 37], [3.6, 4.6, .8], 'p_grape' if dull else 'grape')
    P = T @ rot('x', 22) @ rot('z', -14); m = N + T @ np.array([5., 3, 6]); c.hull(m, [((0, 0, 1), 1.2), ((0, 0, -1), 1.2)] + [((np.cos(t), np.sin(t), 0), 15 if np.cos(t) > -.8 else 12) for t in np.arange(16) * .3927], 'wood', R=P)
    for i, (x, y, w) in enumerate(((-7, 5, 'honey'), (0, 9, 'mintp'), (8, 5, 'lilac'), (9, -3, 'hairp'), (1, -8, 'water'))): c.blob(m + P @ np.array([x, y, 1.8]), (2.8, 2.4, 1.2 if not dull else .5), q(w), R=P)
    if p['swash'] > .2:                                                      # varnish: one broad stroke that hangs in the air and shines
        k = p['swash']; pts = [tip + T @ np.array([46 * np.sin(t) * k, 46 * (1 - np.cos(t)) * k, -2.]) for t in np.linspace(0, 1.9, 12)]; c.tube(pts, [5, 4, 1.2], 'soapy'); c.tube([v + T @ np.array([1.6, 1.8, 4.6]) for v in pts[1:8]], [1.2, .6], 'icing')
    if p['sleep'] >= 0: sleepy(c, h(12, 66, 6), p['sleep'])
    return f.finish(MATS, tip, tip, N)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-9, 0, 0), step=6, tilt=8, la=(-26, 88), brush=118, eyes='fierce'), dict(pos=(12, 0, 0), step=-5, tilt=-9, la=(-58, 48), brush=-6, eyes='fierce', mouth=1.), dict(pos=(-11, 0, 0), step=8, tilt=14, back=6, la=(-34, 104), lb=(46, 44), brush=74, eyes='fierce'), dict(pos=(14, -2, 0), step=-8, tilt=-15, la=(-46, 40), lb=(48, 58), brush=-20, eyes='fierce', mouth=1., swash=1.),
        dict(pos=(-10, 0, 0), tilt=17, la=(-42, 84), lb=(52, 66), brush=96, eyes='shut', mouth=1.), (dict(la=(-30, 58), lb=(34, 58), eyes='glad'), dict(la=(-34, 64), lb=(38, 52), eyes='glad')), dict(lower=22, tilt=11, la=(-40, 14), lb=(44, 12), brush=8, eyes='shut'), lambda t: dict(tilt=3 * s(t), la=(-44, 62 + 2 * s(t)), brush=70 + 5 * s(t + .2)),
        dict(look=[dict(pos=(-8, 0, 0), step=5, tilt=12 + s(i / 4), la=(-38, 78), brush=92, eyes='open') for i in range(4)],                   # a step back, the head to one side, one eye on the hero
             paint=[dict(pos=(3, 0, 0), tilt=-5, la=(-56 + 9 * s(i / 4), 72 + 13 * s(i / 4 + .25)), brush=22, eyes='glad') for i in range(4)], offer=[dict(tilt=6, la=(-52, 50), brush=40, eyes='glad')] * 2))
    return F


def pale(): return {k: [x | dict(pale=1.) for x in v] for k, v in frames().items()}                    # from half of its HP on the paint is gone
