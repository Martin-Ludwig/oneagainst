"""Centerpiece: so tall that nobody sees who sits opposite. Somewhere at the bottom of all these flowers there is a small vase with a face."""
from threeships import *

W, H, OX, OY = SIZE = (268, 196, 140, 12)
MATS = SHIPS | {'stalk': (R('14403c', '2c6c54', '589c6c', '9ccc88'), .1), 'rosy': (R('7c3c64', 'b46c90', 'e4a4b4', 'fcd4d0', 'fff4ec'), .1, .06), 'apri': (R('9c5430', 'd48c48', 'f4bc70', 'fce0a4', 'fff8d8'), .1, .06), 'vio': (R('44347c', '705cac', 'a48cd4', 'd4c0f0', 'f4ecff'), .1, .06)}
REST = BASE | dict(lean=0, big=0., sway=0., nod=0., la=(-24, 22), lb=(24, 22), tilt=0., shed=0.)
STEMS = [(0, 92, 'rosy', 13), (-17, 78, 'apri', 11), (17, 80, 'vio', 12), (-9, 62, 'vio', 10), (11, 60, 'rosy', 11), (-25, 58, 'rosy', 9), (26, 60, 'apri', 9), (0, 46, 'apri', 10), (-17, 44, 'vio', 8), (18, 43, 'rosy', 8)]


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, .98, tip=-16); D = T @ rot('z', p['tilt']); o = g(0, p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); q = lambda x, y, z=0.: h(x + (p['sway'] + p['nod'] * .4) * (y / 90) ** 1.6, y - abs(p['nod']) * .35 * (y / 90) ** 2 * (1 if y > 40 else 0), z)
    for s in (-1, 1): c.tube([h(6 * s, 10), g(8 * s, 3, 2)], [2], 'silver'); c.blob(g(8 * s - 1.4, 2.6, 4), (5, 2.8, 4.6), 'grape', R=T)
    for i, (x, y, m, r) in enumerate(STEMS): z = (4 if i > 6 else -2 + 2 * (i % 3)); c.tube(bezier([q(x * .1, 30, 0), q(x * .3, 44, z), q(x, y, z)], 7), [1.4], 'stalk')
    for x, y, a in ((-30, 44, 30), (31, 45, -30), (-24, 70, 20), (27, 73, -24), (-10, 84, 10), (13, 95, -12)): c.tube([q(x * .5, y - 14), q(x * .9, y), q(x * 1.12, y + 6)], [1, 4, .6], 'stalk')
    for i, (x, y, m, r) in enumerate(STEMS):                                  # large round heads, each out of a few petals
        z = 8 if i > 6 else 1 + 3 * (i % 3); r *= 1 - .2 * p['shed']; C = q(x, y, z); c.new()
        for a in np.arange(0, 6.283, 1.0472) + i: c.blob(C + D @ np.array([r * .58 * np.cos(a), r * .58 * np.sin(a), 0]), (r * .56, r * .56, r * .4), m, new=False)
        c.blob(C + D @ np.array([0, 0, r * .3]), r * .36, 'gold'); [c.mark(C + D @ np.array([t * np.cos(a + .52), t * np.sin(a + .52), r * .5]), -1.3, 5) for a in np.arange(0, 6.283, 1.0472) + i for t in np.arange(r * .45, r * .95, .6)]
    if b:                                                                     # the tallest one has got a second storey
        c.tube([q(0, 98), q(0, 116)], [2.4], 'silver'); c.hull(q(0, 116), drum(1.4, 11, 22), 'silver'); c.blob(q(0, 124), (8, 9, 8), 'apri'); [c.mark(q(x, 124 + y, 9), -1.4, 4) for x in range(-6, 7, 3) for y in range(-6, 7, 3)]; [c.tube([q(0, 131), q(4 * k, 140), q(8 * k, 141)], [2, 1.6, .5], 'stalk') for k in (-1, -.4, .4, 1)]
    c.hull(h(0, 9), drum(2, 8, 24, 6), 'silver', R=D); c.blob(h(0, 20), (15, 12, 14), 'silver', R=D); c.hull(h(0, 32), drum(2.4, 8.4, 24, 11), 'silver', R=D); c.hull(h(0, 31), drum(.8, 9.4, 24), 'wine', R=D)
    e = lambda x, y: h(x - 2, 21 + y, 15); eyes(c, e, 5.6, p['eyes']); smile(c, lambda x, y: e(x, y - 5), p['mouth'], 2.2)
    H_ = [mitten(c, g, u, a, (0, -4, 6), (2., 1.8), 'silver', 'china', T, .9) for u, a in (((*p['la'], 13), (-13, 22 + p['hop'], 3)), ((*p['lb'], 11), (13, 22 + p['hop'], 3)))]
    for i in range(int(6 * p['shed'])): c.blob(g(-34 + 13 * i, 16 + (i * 37) % 60, 14), (3, 1.6, 2), ('rosy', 'apri', 'vio')[i % 3], R=rot('z', 40 * i))
    if p['sleep'] >= 0: sleepy(c, h(24, 60, 4), p['sleep'])
    return f.finish(MATS, H_[0], q(-20, 80, 6), H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), sway=20, tilt=6, la=(-20, 34), eyes='fierce'), dict(pos=(8, 0, 0), sway=-46, nod=-24, la=(-32, 20), eyes='fierce', mouth=1.), dict(pos=(-8, 0, 0), hop=5, sway=26, tilt=8, la=(-22, 38), lb=(22, 38), eyes='fierce'), dict(pos=(12, 0, 0), sway=-64, nod=-50, la=(-34, 16), lb=(28, 34), eyes='fierce', mouth=1., shed=1.),
        dict(pos=(-8, 2, 0), sway=22, tilt=8, la=(-30, 34), lb=(30, 34), eyes='shut', mouth=1., shed=.7), (dict(la=(-16, 14), lb=(16, 14), eyes='glad'), dict(la=(-6, 12), lb=(6, 12), eyes='glad')), dict(sway=50, nod=70, tilt=-8, la=(-26, 6), lb=(26, 6), eyes='shut', shed=1.), lambda t: dict(sway=5 * s(t), la=(-24, 22 + s(t)), lb=(24, 22 - s(t))))
