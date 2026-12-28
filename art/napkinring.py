"""Napkin Ring: silver, and very proud of holding everything together. The napkin that it holds is its collar and its skirt."""
from threeships import *

W, H, OX, OY = SIZE = (156, 140, 80, 12)
MATS = SHIPS
# fan: how far the napkin stands out above, skirt: below, fold: it is folded in front of the ring like a door
REST = BASE | dict(lean=0, big=0., fan=1., skirt=1., tilt=0., fold=0., tight=0., la=(-26, 26), lb=(26, 26))


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.12, tip=-16); D = T @ rot('z', p['tilt']); o = g(0, 30 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); r = 17 * (1 - .16 * b); V = lambda x, y, z=0.: D @ (np.array([x, y, z], float) / np.linalg.norm((x, y, z)))
    for s in (-1, 1): c.tube([h(7 * s, -10), g(8 * s, 3, 2)], [2], 'silver'); c.blob(g(8 * s - 1.4, 2.6, 4), (5, 2.8, 4.6), 'tails', R=T)
    def pleats(y0, y1, w, n, up):                                              # stiff folds, one light and one dark
        for i in range(n):
            u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; a = lambda u, y, q: h(np.sin(u * 1.4) * q, y, np.cos(u * 1.4) * 9 + (3 if up else 0)); top = y1 - abs(u0 + u1) * (7 if up else 1.6); c.new() if i % 2 == 0 else None
            c.poly([a(u0, y0, r * .72), a(u1, y0, r * .72), a(u1, top, w), a((u0 + u1) / 2, top + (3.4 if up else -2.4), w), a(u0, top, w)], 'linen', normal=V((u0 + u1) * .5 + (.6 if i % 2 else -.6), .3 if up else -.1, 1), new=False)
    pleats(-8, -23, r * (.8 + .34 * p['skirt']), 8, False); c.hull(h(0, 0), drum(11, r, 32), 'silver', R=D)
    for y in (-10, 10): c.hull(h(0, y), drum(1.7, r + 1.6, 32), 'silver', R=D)
    pleats(9, 26 + 8 * p['fan'], r * (.75 + .62 * p['fan']), 10, True)
    for a in np.arange(-70, 71, 20): q = np.radians(a); [c.mark(h((r + .6) * np.sin(q) + x, -7 + y, (r + .6) * np.cos(q)), -1.4, 3) for x, y in ((0, 0), (1, 1), (-1, 1), (0, 2))]      # a pattern of little leaves
    e = lambda x, y: h(x - 2, 1.4 + y, r + 1); eyes(c, e, 6, p['eyes']); smile(c, lambda x, y: e(x, y - 4.4), p['mouth'], 2.4)
    if b: c.hull(h(0, 13), drum(2, r + 3, 32), 'wine', R=D); [c.blob(h((r + 3) * np.sin(a), 13, (r + 3) * np.cos(a)), 2.4, 'crystal') for a in (-1, -.5, 0, .5, 1)]; ring(c, h(0, 32, 4), D[:, 0], D[:, 1], 7, 2, 'wine')       # the tightest one has got a second ring, and a third
    H_ = [mitten(c, g, q, a, (0, -4, 6), (2., 1.8), 'silver', 'china', T, .9) for q, a in (((*p['la'], 12), (-r + 2, 30 + p['hop'], 3)), ((*p['lb'], 10), (r - 2, 30 + p['hop'], 3)))]
    if p['fold'] > .5:                                                        # behind its shield: the napkin comes down in front of it, corner by corner
        c.poly([h(-24, 24, 22), h(24, 24, 22), h(21, -12, 24), h(0, -24, 25), h(-21, -12, 24)], 'linen', normal=V(-.2, .2, 1)); c.poly([h(-24, 24, 23), h(0, 2, 26), h(24, 24, 23)], 'linen', normal=V(0, .8, .7)); c.hull(h(0, 2, 27), coin(1, 4), 'silver', R=D)
        [c.tube([h(-20 * 1, -9 + 0 * q, 25), h(0, -20, 26), h(20, -9, 25)], [.6], 'wine') for q in (0,)]
    if p['sleep'] >= 0: sleepy(c, h(14, 34, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-6, 0, 0), tilt=-14, la=(-18, 46), fan=1.2, eyes='fierce'), dict(pos=(12, 0, 0), tilt=16, la=(-42, 26), fan=.8, eyes='fierce', mouth=1.), dict(pos=(-8, 0, 0), hop=8, tilt=-10, fan=.4, la=(-22, 54), lb=(22, 54), eyes='fierce'), dict(pos=(15, 0, 0), tilt=22, fan=1.7, skirt=1.8, la=(-44, 22), lb=(14, 50), eyes='fierce', mouth=1.),
        dict(pos=(-9, 2, 0), tilt=-18, fan=.7, la=(-32, 42), lb=(34, 44), eyes='shut', mouth=1.), (dict(la=(-15, 46), lb=(15, 46), eyes='glad'), dict(la=(-5, 48), lb=(5, 48), eyes='glad')), dict(tilt=80, hop=-10, fan=.5, la=(-24, 6), lb=(24, 6), eyes='shut'), lambda t: dict(fan=1 + .07 * s(t), la=(-26, 26 + 1.5 * s(t)), lb=(26, 26 - 1.5 * s(t))))
    return guarded(F, REST, dict(fold=1., la=(-27, 34), lb=(27, 34)), dict(tilt=5.))
