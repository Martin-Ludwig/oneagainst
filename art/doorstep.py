"""Doorstep: a step of stone that would like to be noticed, but not by feet. When somebody comes too close, it holds up its mat."""
from giant import *

W, H, OX, OY = SIZE = (160, 118, 80, 12)
MATS = GIANT
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-38, 16), lb=(37, 16), mat=0., step=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04 + .12 * b, tip=-20); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); G = facing(c); u = p['mat']
    for s in (-1, 1): k = f.o + T @ np.array([17 * s, 3.4, 9]); c.blob(k, (8, 4.4, 9), 'planks2', R=T)
    c.hull(h(0, 24), slab(33, 17, 18, 4), 'stonem', R=T); c.hull(h(0, 43, 1), slab(36, 4.4, 21, 3), 'stonem', R=T); r = np.random.default_rng(3)
    for x, y in ((-26, 30), (22, 13), (-20, 11), (27, 33)): [c.mark(h(x + d, y + .5 * np.sin(d), 18.6), -2, 4) for d in np.arange(-3, 3.1, .5)]
    c.blob(h(3, 45.6, 6), (18, 2.4, 11), 'stonem', R=T)                       # so many feet that there is a hollow
    face = lambda x, y: h(x, 27 + y, 19); look(c, lambda x, y: face(x, 3 + y), 9.4, p['eyes'], (3., 3.8), brow=.4, worry=.8 if p['eyes'] == 'open' else 0); snout(c, lambda x, y: face(x, -5 + y), p['mouth'], 5, .8 if p['eyes'] != 'fierce' else -.8); [c.blob(h(17 * s, 21, 17.6), (3.4, 2, 1), 'pinkw' if 'pinkw' in MATS else 'crust', R=T) for s in (-1, 1)]
    # the mat: at rest it hangs over the shoulder like a towel, in need it is a shield
    if u < .5: c.hull(h(0, 50, -3), slab(29, 2.2, 14, 1.4), 'mat_', R=T); [c.tube([h(x, 50, 11), h(x, 46, 14)], [1.5, .8], 'mat_', new=False) for x in np.arange(-27, 28, 4.5)]
    E = []
    for s, e, z in ((1, p['lb'], 12), (-1, p['la'], 18)): a = h(32 * s, 30, 6); t = g(e[0], e[1], z); m = lerp(a, t, .5) + G @ np.array([7 * s, -3, 4]); c.tube(bezier([a, m, m, t], 9), [4.4, 4], 'stonem'); c.blob(t, (6, 5.4, 5.4), 'stonem', new=False); E.append(t)
    if u >= .5: M = h(-5, 36, 31); D = T @ rot('z', 4); c.hull(M, slab(29, 21, 2, 2), 'mat_', R=D); [c.tube([M + D @ np.array([x, 21 * s, 0]), M + D @ np.array([x, 25 * s, 0])], [1.5, .8], 'mat_', new=False) for x in np.arange(-27, 28, 4.5) for s in (-1, 1)]; [c.tube([M + D @ np.array([x0, y0, 2.6]), M + D @ np.array([x1, y1, 2.6])], [1.5], 'leather') for x0, y0, x1, y1 in ((-14, 8, -14, -8), (-14, 0, -4, 0), (-4, 8, -4, -8), (8, 8, 8, -8))]; c.blob(M + D @ np.array([8, 12, 2.6]), .1, 'leather')
    if b: c.tube([h(24, 50, -10), h(24, 74, -10)], [2], 'gold'); c.hull(h(24, 77, -10), slab(9, 6, 1.4, 1), 'enamel', R=T); [c.mark(h(24 + x, 77 + y, -8), hexc('fcf4e0'), 6) for x, y in [(0, v) for v in np.arange(-3, 3.1, .5)] + [(-1, 2)]]                                                    # house number one
    if p['sleep'] >= 0: sleepy(c, h(24, 56, 4), p['sleep'])
    return f.finish(MATS, E[1], E[1], E[0])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(8, 0, 0), lean=-8, la=(-34, 52), eyes='fierce'), dict(pos=(-14, 2, 0), lean=9, la=(-56, 28), eyes='fierce'), dict(pos=(0, 13, 0), squash=1.1, la=(-40, 48), lb=(40, 48), eyes='wide', mouth=.7), dict(pos=(-22, 0, 0), squash=.8, la=(-52, 14), lb=(40, 26), eyes='fierce', mouth=.8),
             dict(pos=(7, 0, 0), lean=-9, eyes='shut', la=(-42, 32), lb=(42, 32)), (dict(la=(-15, 36), lb=(13, 36), eyes='glad'), dict(la=(-32, 38), lb=(30, 38), eyes='glad')), dict(squash=.78, la=(-44, 5), lb=(42, 5), eyes='shut'), lambda t: dict(la=(-38, 16 + 1.4 * s(t)), lb=(37, 16 - 1.4 * s(t))))
    F['guard'] = [REST | dict(mat=1., la=(-31, 40), lb=(22, 44), eyes='open') for _ in range(2)]; F['shield'] = F['guard']; return F
