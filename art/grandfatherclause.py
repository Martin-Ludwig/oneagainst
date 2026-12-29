"""Grandfather Clause: a tall clock with a beard of cobwebs, who guards a ladder. He has an exception for every occasion."""
from nest import *

W, H, OX, OY = SIZE = (186, 190, 90, 12)
MATS = NEST | {'clockw': (R('341c1c', '603428', '945c3c', 'c89058', 'f0c48c'), .3, .07), 'clockd': (R('1c1420', '34202c', '543440'), .2, .04), 'webn': (R('9ca0b8', 'd0d4e0', 'f4f4f8', 'ffffff'), .1, .08), 'dialn': (R('c4a87c', 'ecdcb0', 'fcf8e4', 'ffffff'), .1, .03)}
REST = BASE | dict(lean=0, la=(-42, 62), ra=(42, 70), step=0., swing=0., gold=0., ladder=True, hand=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 6) + D @ np.array([x, y * p['squash'], z], float)
    if p['ladder']:
        l = lambda x, y, z=0.: g(46, 0) + T @ rot('z', -9) @ np.array([x, y, z - 18], float); [c.tube([l(x, 0), l(x, 160)], [2.4], 'clockw') for x in (-10, 10)]; [c.tube([l(-10, y), l(10, y)], [2], 'golds') for y in range(14, 158, 17)]
    for s in (-1, 1): b = g(15 * s + 7 * st * s, 3 + 5 * max(0, st * s), 5); c.blob(b + T @ np.array([-3, 0, 2]), (11, 4.6, 8), 'inkn')
    c.hull(k(0, 12), slab(27, 11, 17, 2), 'clockw', R=D); c.hull(k(0, 24), slab(29, 2, 18.6, 1), 'goldn', R=D); c.hull(k(0, 56), slab(19, 32, 13, 1.4), 'clockw', R=D); c.hull(k(0, 50, 13), slab(12, 23, 1.2, 1), 'clockd', R=D); c.hull(k(0, 88), slab(28, 2, 18, 1), 'goldn', R=D)
    a = np.radians(24 * p['swing']); o = k(0, 70, 15.4); e = o + D @ np.array([30 * np.sin(a), -32 * np.cos(a), 0]); c.tube([o, e], [1.1], 'goldn'); c.blob(e, (6, 6, 2), 'goldn', R=D); [c.tube([k(x, 72, 14.8), k(x, 74 - 26 - 4 * s, 14.8)], [.8], 'silvern') or c.hull(k(x, 44 - 4 * s, 15), drum(5, 2.6, 14), 'goldn', R=D) for s, x in ((-1, -8), (1, 8))]
    c.hull(k(0, 112), slab(26, 23, 17, 2), 'clockw', R=D); c.blob(k(0, 135), (24, 11, 15), 'clockw', R=D); c.blob(k(0, 148), 5, 'goldn'); [c.blob(k(24 * s, 138), 4, 'goldn') for s in (-1, 1)]
    F = facing(c); q = k(-1, 112, 18); c.blob(q, (21.6, 21.6, 2), 'goldn', R=D); c.blob(q + D @ np.array([0, 0, 1.4]), (19, 19, 2), 'dialn', R=D); h = lambda x, y: q + D @ np.array([x, y, 4.]); [[c.mark(h((15.6 + u) * np.sin(t), (15.6 + u) * np.cos(t)), hexc('5c3438'), 10) for u in np.arange(-1.2, 1.3, .4)] for t in np.arange(12) * np.pi / 6]
    look(c, h, p, 0, 3, 3.1, 11, .3); [c.tube([h(6 * s - 5, 9.6 - s), h(6 * s + 5, 9.6 + s)], [2.2, 1.6], 'webn') for s in (-1, 1)]; [c.mark(h(u * np.cos(t), -1 + u * np.sin(t)), hexc('8c4c3c'), 9) for t, r in ((2.6 + p['hand'], 9), (.9, 12)) for u in np.arange(1, r, .3)]
    # the beard: threads that hang from the dial, and between them arches
    sw = 2 * p['swing']; X = np.linspace(-13, 13, 6); Lh = [k(-1 + x, 99 - .03 * x * x, 22) for x in X]; Ll = [k(-1 + .55 * x + sw, 66 + .16 * x * x, 25) for x in X]; [c.tube([u, lerp(u, w, .5) + D @ np.array([.4 * sw, 0, 3]), w], [2.6, 2.8, .8], 'webn') for u, w in zip(Lh, Ll)]; [c.tube([lerp(Lh[i], Ll[i], t) + D @ np.array([0, 0, 3]), lerp(lerp(Lh[i], Ll[i], t), lerp(Lh[i + 1], Ll[i + 1], t), .5) + D @ np.array([0, -4, 4]), lerp(Lh[i + 1], Ll[i + 1], t) + D @ np.array([0, 0, 3])], [1.2], 'webn') for t in (.3, .62) for i in range(5)]
    for s in (-1, 1): c.tube([h(0, -7), h(8 * s, -10), h(15 * s, -6)], [3.4, 3.2, 1.2], 'webn')
    if p['mouth'] > 0: c.blob(h(0, -12), (3.4, 2 + 2.4 * p['mouth'], 2.4), 'inkn', R=D)
    A, B = g(*p['la'], 20), g(*p['ra'], 6); [ends(c, k(25 * s, 100, 4), e_, 'clockw', (5, 4.2, 3.8), 'papern', 6) for s, e_ in ((-1, A), (1, B))]
    if p['sleep'] >= 0: sleepy(c, k(34, 146, 4), p['sleep'])
    return f.finish(MATS, A, B, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-34, 96), lean=-6, eyes='fierce', pos=(8, 0, 0), swing=1.), dict(la=(-72, 72), lean=8, eyes='fierce', pos=(-14, 0, 0), step=1., swing=-1.), dict(la=(-46, 132), ra=(50, 128), lean=-7, eyes='fierce', mouth=.6, swing=1.), dict(la=(-76, 54), ra=(30, 100), lean=13, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., swing=-1.6), dict(lean=-9, eyes='shut', swing=1.4), (dict(la=(-18, 76), ra=(20, 76), eyes='shut'), dict(la=(-10, 82), ra=(12, 82), eyes='glad')), dict(lean=-5, squash=.9, eyes='shut', la=(-40, 34), ra=(42, 36), swing=.3), lambda t: dict(swing=s(t)))
    F['points'] = [REST | dict(la=(-32, 112), mouth=.6 * (i % 2), swing=s(i / 4)) for i in range(4)]; F['aside'] = [REST | dict(ladder=False, eyes='glad', swing=s(i / 4)) for i in range(4)]; return F
