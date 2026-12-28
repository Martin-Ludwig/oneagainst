"""Sausage: a dachshund knitted against the draught, four metres long. He lies in front of the door, and there is so much of him that he goes once round the corner.

His front fights, his back wags. wave: where a bulge runs through the wool, 0 at his ears and 1 at his tail. part: 'all', 'front' for the kitchen, 'back' for the snow outside."""
from inside import *

W, H, OX, OY = SIZE = (330, 150, 166, 14)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, head=(0, 0), wag=0., wave=-1., strike=0., part=0, ears=0., sigh=0., roll=0., breath=0.)
LEN = 60


def spine(part):
    """The middle of his body as points from the neck to the tail."""
    if part == 1: return bezier([(-62, 17, 8), (-20, 15, 8), (60, 15, 6), (170, 15, 4)], LEN)
    if part == 2: return bezier([(170, 15, 4), (60, 15, 4), (-10, 15, 4), (-58, 19, 6)], LEN)
    return np.concatenate([bezier([(-66, 17, 16), (-20, 14, 16), (30, 14, 16), (66, 14, 14)], LEN // 2), bezier([(70, 14, 12), (132, 16, 4), (132, 44, -24), (62, 46, -30)], LEN // 2), bezier([(58, 46, -30), (20, 46, -30), (0, 46, -30), (-22, 48, -30)], LEN // 3)])


def draw(p):
    f, c, T, g = stand(p, SIZE, .80, tip=-10); G, n0 = still(c, p, -10); n = lambda x, y, z=0.: n0(x * .8, y * .8, z * .8); part = p['part']; S = np.array(spine(part)); N = len(S); F_ = facing(c); wv = p['wave']
    if part == 0:                                                       # his back half lies on the step
        c.hull(n(22, 14, -36), slab(66, 14, 15, 1), 'planks2', R=G); c.hull(n(22, 29, -35), slab(68, 1.8, 17, .6), 'planks', R=G)
    c.new(); last = None
    for i, q in enumerate(S):
        u = i / (N - 1); r = 13.6 + 1.0 * np.sin(u * 40) * 0 + 7.5 * np.exp(-((u - wv) / .05) ** 2) + .5 * p['breath']; band = int(u * (17 if part == 0 else 11)) % 6; m = ('dachs', 'dachs', 'pinc', 'dachs', 'dachs', 'uphol')[band]
        a = S[max(0, i - 1)]; b = S[min(N - 1, i + 1)]; c.new() if m != last else None; last = m; c.tube([n(*(q * .5 + a * .5)), n(*(q * .5 + b * .5))], [r], m, new=False)
    if part != 2:
        for x, z in ((-52, 26), (-38, 24)): c.tube([n(x, 11, z), n(x - 4, 3, z + 5)], [5.4, 5], 'dachs2'); c.blob(n(x - 9, 3.4, z + 7), (7.4, 4, 5.4), 'dachs2')
    if part != 1:
        e = S[-1]; b = 0 if part else 1
        for x in (4, 18): c.tube([n(e[0] + x, e[1] - 6, e[2] + 9), n(e[0] + x - 3, e[1] - 14, e[2] + 14)], [5.4, 4.6], 'dachs2'); c.blob(n(e[0] + x - 6, e[1] - 14.6, e[2] + 16), (6.6, 3.6, 5), 'dachs2')
        c.blob(n(*e), 14, 'dachs'); w = 26 * p['wag']; st = p['strike']; t0 = np.array(e) + (-9, 5, 0); d1 = np.array([-14 - 8 * st + w * .2, 20 - 6 * st, 0]); d2 = np.array([-14 - 40 * st + w, 42 - 22 * st, 4]); c.tube(bezier([n(*t0), n(*(t0 + d1)), n(*(t0 + d2))], 11), [6, 4.8, 3], 'dachs2'); c.tube([n(*(t0 + d2 * .82)), n(*(t0 + d2 * 1.02))], [3.6, 3], 'creamw', new=True)
    A = n(*S[0])
    if part != 2:
        hx_, hy = p['head']; D = T @ rot('z', p['tilt']); o = n(-78 + hx_, 32 + hy - 9 * p['sigh'], 24); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.tube([n(-60, 18, 14), lerp(n(-60, 20, 14), o, .6), o], [13, 13, 12], 'dachs', new=False)
        c.tube([n(-61 + 3 * np.cos(a) + hx_ * .4, 25 + 8 * np.cos(a) + hy * .4, 16 + 15 * np.sin(a)) for a in np.linspace(-.4, 3.5, 13)], [2.6], 'uphol')
        c.blob(k(0, 4), (16, 15, 14), 'dachs', R=D); c.tube([k(-3, 1, 7), k(-17, -4, 13), k(-31, -7, 16)], [12, 9.4, 7.4], 'dachs', new=False); c.tube([k(-8, -5, 13), k(-20, -9, 17), k(-31, -10, 18)], [6.6, 6, 5.4], 'linen_'); c.blob(k(-38, -3.4, 18), (4.8, 4, 4.4), 'nose', R=D)
        for s in (-1, 1):
            y = 7 + 14 * p['ears'] * (s > 0); c.tube([k(9 + 3 * s, 12, 7 * s + 3), k(14 + 4 * s, 3 + y * .3, 12 * s + 2), k(14 + 5 * s, -14 + y, 13 * s + 3)], [6, 8, 7.4], 'dachs2')
        e_ = p['eyes']; q = k(-8, 9, 13.6)
        for d, sc in ((np.array([0, 0, 0.]), 1.), ):
            if e_ in ('shut', 'glad'): [c.mark(q + F_ @ np.array([x, (1 - abs(x) * .45) * (1.3 if e_ == 'glad' else -1.3) + j, 0]), INK, 12) for x in np.arange(-3.4, 3.5, .5) for j in (0, .7)]
            else: [c.mark(q + F_ @ np.array([x, y, 0]), INK, 12) for x in np.arange(-3, 3.1, .5) for y in np.arange(-3.6, 3.7, .5) if np.hypot(x / 2.8, y / 3.5) <= 1]; [c.mark(q + F_ @ np.array([-1 + i, 1.3 + j, 1]), WHITE, 12) for i in (0, .6, 1) for j in (0, .7, 1.2)]
        [c.mark(q + F_ @ np.array([x, 5.6 + (1.5 if e_ != 'fierce' else -1.2) * (x / 4) + j, 0]), INK, 10) for x in np.arange(-3, 3.1, .5) for j in (0, .7)]; [c.mark(k(-30 + x, -13 - 2.4 * np.sin((x + 2) / 16 * 3.1) - 2 * p['mouth'] + j, 22), INK, 10) for x in np.arange(-2, 14, .5) for j in (0, .7)]
        A = k(-38, -3, 18)
        if p['sigh'] > .5: [c.blob(k(-46 - 5 * i, -9 + 2 * i, 18), 2.4 + i, 'steamy') for i in range(3)]
        if p['sleep'] >= 0: sleepy(c, k(8, 26, 6), p['sleep'])
    for i in range(0, N - 1, 2):                                          # the rows of the wool
        u = i / (N - 1); q = S[i]; r = 14.2 + 7.5 * np.exp(-((u - wv) / .05) ** 2)
        if part == 0 and .46 < u < .72: continue
        for a in np.arange(-.5, 1.3, .36): [c.mark(n(q[0] + v * 1.2, q[1] + r * np.sin(a + abs(v) * .07), q[2] + r * np.cos(a + abs(v) * .07)), -1, 4) for v in (-1, -.5, 0, .5, 1)]
    return f.finish(MATS, A, A, n(0, 20))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(head=(9, 7), tilt=-9), dict(head=(-17, -3), tilt=9, mouth=.7), dict(head=(4, 17), tilt=-19, ears=.5, eyes='wide'), dict(head=(-24, -6), tilt=14, mouth=1., ears=.8), dict(head=(9, 3), tilt=-8, eyes='shut', ears=.4), (dict(head=(0, 6), eyes='glad', wag=1.), dict(head=(0, 3), eyes='glad', wag=-.6)), dict(head=(-3, -13), tilt=7, eyes='shut'), lambda t: dict(head=(0, 1.2 * s(t)), breath=s(t), wag=.1 * s(t)))
    F['guard'] = [REST | dict(head=(5, -10), tilt=8, eyes='shut')]; F['strike'] = [REST | dict(wag=-1., eyes='open'), REST | dict(strike=1., sigh=1., eyes='shut')]
    F['wave'] = [REST | dict(wave=i / 7, eyes='wide' if i < 3 else 'open', head=(0, 2)) for i in range(8)]; F['wag'] = [REST | dict(wag=(-1.) ** i, eyes='glad', ears=.3) for i in range(2)]
    F['front'] = [REST | dict(part=1, breath=s(i / 4), head=(0, -9), eyes='open', tilt=5) for i in range(4)]; F['frontglad'] = [REST | dict(part=1, head=(0, -7 + 2 * i), eyes='glad', tilt=5, ears=.4 * i) for i in range(2)]; F['frontasleep'] = [REST | dict(part=1, head=(0, -13), eyes='shut', tilt=7, breath=i - .5) for i in range(2)]; F['back'] = [REST | dict(part=2, wag=(-1.) ** i) for i in range(2)]; return F
