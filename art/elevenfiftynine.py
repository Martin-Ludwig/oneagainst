"""Eleven Fifty-Nine: the last minute of Thursday, a thin lady on tiptoe. Her arms are two clock hands that almost touch over her head."""
from smallstuff import *

W, H, OX, OY = SIZE = (220, 214, 118, 12)
MATS = STOVE | {'efg': (R('1c2050', '343c84', '6470b8', 'a8b4e4', 'e8ecfc'), .4, .03), 'eft': (R('5c5c94', '9ca0d0', 'd8dcf4', 'ffffff'), .2, .0), 'eff': (R('c4b490', 'f4e8c4', 'fffaea', 'ffffff'), .2, .0), 'efr': (R('8c5c14', 'd8a034', 'fce080', 'fffce0'), .7, .0), 'efh': (R('141430', '28284c', '4c4c80'), .5, .0), 'efs': (R('c8d0f0', 'ffffff'), .2, .0)}
REST = BASE | dict(lean=0, al=-6., ar=9., step=0., sway_=0., held=0.)


def draw(p):
    """al, ar: how far the long hand and the short one stand from straight up, to the left."""
    f, c, T, g = stand(p, SIZE, 1.02, tip=-14); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x + 2.4 * p['sway_'] * max(0, 1 - y / 70), y * q, z], float)
    # tiptoe: two points under a bell of night
    for s in (-1, 1): b = g(4.6 * s + 7 * p['step'] * s, p['hop'] * .6, 3 * s); c.tube([k(3.6 * s, 30, 2 * s), b + np.array([0, 9, 0]), b + np.array([-.6, 1, 0])], [2.6, 2.2, 1.], 'eft'); c.tube([b + np.array([0, 9, 0]), b + np.array([-.6, 1, 0])], [2.8, 1.2], 'efr')
    for i, y in enumerate(np.linspace(24, 58, 9)): t = (y - 24) / 34; r = 6 + 17 * (1 - t) ** 1.5; c.hull(k(0, y), drum(2.6, r + 1.2, 26, r), 'efg', R=D, new=i == 0)
    for i in range(12): a = i * .5236; c.blob(k(23 * np.sin(a), 23 + 2 * (i % 2), 23 * np.cos(a)), (4.4, 4.8, 4.4), 'eft', new=i == 0)                                       # lace at the hem
    for i, (x, y) in enumerate(((-9, 32), (6, 29), (-2, 40), (9, 37), (-6, 48), (3, 52))): r = 6 + 17 * (1 - (y - 24) / 34) ** 1.5; c.blob(k(x, y, np.sqrt(max(r * r - x * x, 1)) + 1), 1.3 - .3 * (i % 2), 'efs')
    c.hull(k(0, 60), drum(3, 6.6, 22, 6), 'efr', R=D); c.blob(k(0, 69), (8, 8.4, 6.6), 'efg'); c.tube([k(0, 74), k(0, 82)], [2.4], 'eff')
    # her face is a small dial
    o = k(-.6, 93, 1); c.hull(o, drum(3.4, 14, 32), 'efr', R=D @ rot('x', 90)); c.hull(k(-.6, 93, 4.4), drum(.8, 12, 32), 'eff', R=D @ rot('x', 90)); [c.blob(k(-.6 + 10.2 * np.sin(i * np.pi / 6), 93 + 10.2 * np.cos(i * np.pi / 6), 5.4), .8 if i % 3 else 1.1, 'efh') for i in range(12)]
    c.blob(k(6, 104, -3), (8, 6, 6), 'efh'); c.blob(k(11, 108, -4), (5, 4.6, 4.6), 'efh', new=False); c.tube([k(9, 112, -2), k(15, 104, -2)], [1], 'efr')
    h = lambda x, y: k(-.8 + x, 93 + y, 5.6); look(c, h, p, 0, 1.4, 2.4, 5, .5); lips(c, h, p, 0, -4.6, 2, .05); H_ = []
    # arms: the long hand and the short one, each with a small ring where the elbow would be
    for s, a, L, w in ((-1, p['al'], 82, 2.3), (1, p['ar'], 64, 3.)):
        t = np.radians(a); u = np.array([-np.sin(t), np.cos(t), 0]); B = 15 * max(0., 1 - max(0., a * -s - 14) / 40) if a * -s >= -20 else 0.; b = k(7.6 * s, 71, -5 if B > 2 else 7); e = b + D @ (u * L * .42 + np.array([s * B, 0, 0])); tip = b + D @ (u * L); v = (tip - e) / np.linalg.norm(tip - e); n = np.cross(D @ np.array([0, 0, 1.]), v); z = lambda d, w_=0.: e + v * np.linalg.norm(tip - e) * d + n * w_
        c.tube([b, e], [w, w * .9], 'efh'); c.tube([e, z(.7)], [w * .9, w * .8], 'efh'); c.hull(e, drum(1.2, 5.4, 18), 'efr', R=D @ rot('x', 90)); c.hull(e + D @ np.array([0, 0, .8]), drum(.8, 2.8, 14), 'eff', R=D @ rot('x', 90)); W_ = 6.6 if s < 0 else 7.6; c.poly([z(.5, -W_), z(.5, W_), z(1)], 'efr', normal=D @ np.array([0, 0, 1.])); [c.tube([z(.5, d * W_), z(1)], [1.1, .6], 'efh') for d in (-1, 1)]; H_.append(tip)
    if p['held']: [c.tube([k(29 * np.cos(a), 66 + 13 * i + 5 * np.sin(a), 29 * np.sin(a)) for a in np.linspace(0, 6.283, 26)], [1.1], 'efr') for i in range(2)]
    if p['sleep'] >= 0: sleepy(c, k(16, 108, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """held: somebody looks at her, two rings of light. behind: is there somebody? touch: both hands meet, and she is gone (4 steps). talk."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-7, al=14., ar=-40., eyes='fierce', pos=(8, 0, 0)), dict(lean=11, al=86., ar=20., eyes='fierce', pos=(-14, 0, 0), step=1.), dict(al=34., ar=-34., hop=7., eyes='wide'), dict(lean=15, al=104., ar=72., hop=5., eyes='shut', mouth=.8, pos=(-15, 0, 0), step=1.), dict(lean=-10, al=40., ar=-46., eyes='shut'), (dict(al=22., ar=-20., eyes='shut'), dict(al=-7., ar=10., eyes='glad')), dict(lean=-5, squash=.80, al=60., ar=-64., eyes='shut'), lambda t: dict(sway_=s(t), al=-6 + 1.5 * s(t)))
    F['held'] = [P(held=1, eyes='wide', al=0., ar=2.), P(held=1, eyes='glad', al=-3., ar=5.)]; F['behind'] = [P(lean=-6, eyes='wide', al=20., ar=-30.)]; F['talk'] = [P(mouth=.5), P()]; F['bow'] = [P(lean=l, eyes='shut', al=a, ar=8.) for l, a in ((6, -6.), (16, -6.))]; F['touch'] = [P(al=a, ar=r, eyes=e) for a, r, e in ((-6., 9., 'open'), (-6., 10.5, 'glad'), (-6., 12., 'glad'), (-6., 13., 'shut'))]; return F
