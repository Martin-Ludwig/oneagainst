"""Hot Water Bottle: it wears a knitted cover with two arms, and it hugs whoever stands still. It gurgles while it does."""
from inside import *

W, H, OX, OY = SIZE = (150, 116, 76, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=(-27, 26), lb=(28, 26), fat=0., gurgle=0., cap=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-20); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 6); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); fa = 1 + .16 * p['fat']
    for s in (-1, 1): c.blob(g(9 * s, 3, 4), (8, 4, 9), 'terra', R=T); c.blob(g(9 * s, 5, 1), (5, 3, 5), 'creamw')
    B = lambda y: np.interp(y, (0, 8, 34, 46, 52), (17, 21, 20, 16, 8)) * fa; Z = lambda y: np.interp(y, (0, 14, 40, 52), (8, 12, 10, 6)) * fa
    c.new(); [c.blob(k(0, y), (B(y), 4, Z(y)), 'terra', R=D, new=False) for y in np.arange(3, 50, 2)]
    zf = lambda x, y: Z(y) * np.sqrt(max(.02, 1 - (x / (B(y) + .1)) ** 2)) + .6
    for x in (-14, 14):                                              # a cable on each side, as grandmothers knit them
        for s in (-1, 1): c.tube([k(x + 2.2 * s * np.sin(y * .5), y, zf(x, y) + .2) for y in np.arange(6, 42, 2)], [1.4], 'linen_', new=True)
    c.tube([k(B(3) * np.sin(a), 3, Z(3) * np.cos(a) + 1) for a in np.linspace(-1.8, 1.8, 17)], [2.4], 'linen_')
    # the neck is of rubber, and its collar is turned down
    c.hull(k(0, 54), drum(4, 7.4, 18, 6), 'rubber', R=D); [c.tube([k(r * np.sin(a), y, r * .8 * np.cos(a)) for a in np.linspace(0, 6.283, 21)], [2.6], 'linen_') for y, r in ((50, 10), (53.4, 9))]; c.hull(k(0, 60), drum(2.2, 10, 20, 8.6), 'rubber', R=D)
    v = k(0, 64 + 9 * p['cap']); c.hull(v, drum(2.6, 5, 14, 4), 'tar', R=D); c.tube([v + D @ np.array([4 * np.cos(a), 5 + 3.4 * np.sin(a), 0]) for a in np.linspace(0, 6.283, 13)], [1.1], 'tar')
    look(c, lambda x, y: k(x, 32 + y, 12 * fa), 7, p['eyes'], (2.4, 3.2)); snout(c, lambda x, y: k(x, 25 + y, 13 * fa), p['mouth'], 3.6); [c.mark(k(11 * s + i, 26 + j, 11), hexc('f8d8b0'), 5) for s in (-1, 1) for i in (-1, -.5, 0, .5, 1) for j in (0, .6)]
    A, B_ = [limb(c, G, k(18 * s, 36, 3), g(*e, 13), (5.6, 5), 'terra', 'linen_', 5.4, sag=(6 * s, -4, 5)) for s, e in ((-1, p['la']), (1, p['lb']))]
    if p['cap'] or p['gurgle']: r = np.random.default_rng(3); [c.blob(k(r.uniform(-7, 7), 68 + 7 * i + 5 * p['gurgle'], 2), r.uniform(1.6, 3.4), 'water') for i in range(4)]
    if p['sleep'] >= 0: sleepy(c, k(18, 50, 6), p['sleep'])
    return f.finish(MATS, A, A, B_)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-40, 50), lb=(38, 50), lean=-7, fat=.7), dict(la=(-42, 32), lb=(-30, 24), lean=16, pos=(-11, 0, 0), eyes='glad', fat=-.3), dict(la=(-42, 58), lb=(42, 58), fat=1.3, lean=-9, eyes='wide'), dict(la=(-46, 36), lb=(-34, 26), lean=22, pos=(-16, 0, 0), eyes='shut', fat=-.8, cap=1., gurgle=1.),
             dict(lean=-13, tilt=-7, eyes='shut', mouth=.6, la=(-32, 40), lb=(34, 40)), (dict(la=(-14, 34), lb=(14, 34), eyes='glad'), dict(la=(-6, 34), lb=(6, 34), eyes='glad')), dict(squash=.62, fat=.7, la=(-34, 8), lb=(34, 8), eyes='shut', tilt=6), lambda t: dict(tilt=3 * s(t), fat=.12 * s(t)))
    return F
