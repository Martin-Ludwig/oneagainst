"""Life Ring: it has just been painted and nobody has ever fallen in. Its rope is its arms."""
from threeships import *

W, H, OX, OY = SIZE = (176, 136, 92, 12)
MATS = SHIPS
REST = BASE | dict(lean=0, big=0., la=(-34, 22), lb=(34, 22), tilt=0., flat=0., lift=0., wound=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-18); D = T @ rot('z', p['tilt']) @ rot('x', -70 * p['flat']); r, w = 21, 9.; o = g(0, 5 + (r + w) * (1 - .62 * p['flat']) + p['hop'] + p['lift']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); pol = lambda a, q, z=0.: h(q * np.cos(np.radians(a)), q * np.sin(np.radians(a)), z)
    if p['flat'] < .5: [(c.tube([pol(-90 + 20 * s, r + 5), g(9 * s, 2.4 + p['hop'] * .8, 5)], [3], 'line'), c.blob(g(9 * s - 1, 2.4 + p['hop'] * .8, 7), (5.6, 3., 5.4), 'cork', R=T)) for s in (-1, 1)]
    for i in range(48):                                                       # four white parts and four that are painted
        a = i * 7.5; m = 'pencil' if ((a + 22.5) % 90) < 45 else 'lacquer'; m = 'lacquer' if m == 'pencil' and 60 < a < 120 else m; c.blob(pol(a, r), (w, w, w * .84), m, R=D @ rot('z', a), new=i == 0)
    for a in (45, 135, 225, 315): [c.tube([pol(a + d, r - w * .6, w * .74), pol(a + d, r, w * .94), pol(a + d, r + w * .8, w * .5)], [1.], 'line') for d in (-19, 19)]
    if p['wound'] > .5:                                                       # behind its shield: the rope is wound around it, turn by turn
        for a in range(0, 360, 30): c.tube([pol(a, r - w * .9, 4), pol(a + 5, r, w * 1.06), pol(a + 10, r + w * 1.02, 4)], [2.], 'line')
    for x, y in ((14, -19), (-17, -14), (20, 6)): c.tube([h(x, y, w), h(x, y - 5, w * .9)], [1.6, 2.1], 'lacquer' if x > 0 else 'pencil')                                      # it is still wet
    e = lambda x, y: h(x - 2, r + 1 + y, w + .6); eyes(c, e, 6, p['eyes']); smile(c, lambda x, y: e(x, y - 6), p['mouth'], 2.6)
    if b: c.hull(h(0, r + w + 1, 0), drum(3, 7, 16, 5.4), 'ink', R=D); c.hull(h(0, r + w + 5, 0), drum(2.4, 9.4, 18, 8.4), 'lacquer', R=D); c.hull(h(-2, r + w + 1, 7), slab(6, 1, 4, .4), 'ink', R=D)
    hand = []
    for q, a, z in ((p['la'], 158, 16), (p['lb'], 22, 13)):
        A, B = pol(a, r + w * .9, 2), g(*q, z); m = lerp(A, B, .5) + T @ np.array([0, -11., 4]); L = bezier([A, m, B], 17); [c.blob(v, 2.7 if i % 2 else 2.2, 'line', new=i == 0) for i, v in enumerate(L)]; c.blob(B, 5, 'line'); ring(c, B, T[:, 0], T[:, 1], 4, 1.4, 'line', 15); d = np.sign(q[0]); [c.tube([B + T @ np.array([2.6 * d, -2, 2]), B + T @ np.array([6. * d, -6 + 3 * k, 2])], [1.3, .9], 'line', new=False) for k in (0, 1)]; hand.append(B)
    if p['sleep'] >= 0: sleepy(c, h(10, 36, 6), p['sleep'])
    return f.finish(MATS, hand[0], hand[0], hand[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-7, 0, 0), tilt=-20, la=(-20, 52), eyes='fierce'), dict(pos=(10, 0, 0), tilt=20, la=(-56, 26), eyes='fierce', mouth=1.), dict(pos=(-8, 0, 0), lift=9, tilt=-40, la=(-24, 66), lb=(30, 60), eyes='fierce'), dict(pos=(16, 0, 0), tilt=70, la=(-58, 20), lb=(-6, 60), eyes='fierce', mouth=1.),
        dict(pos=(-9, 0, 0), tilt=-24, la=(-36, 50), lb=(38, 48), eyes='shut', mouth=1.), (dict(la=(-18, 60), lb=(18, 60), eyes='glad'), dict(la=(-5, 64), lb=(5, 64), eyes='glad')), dict(flat=.95, la=(-40, 6), lb=(40, 6), eyes='shut'), lambda t: dict(tilt=5 * s(t), la=(-34, 22 + 2 * s(t)), lb=(34, 22 - 2 * s(t))))
    return guarded(F, REST, dict(wound=1., la=(-15, 34), lb=(15, 32), eyes='fierce', tilt=0.), dict(tilt=6.))
