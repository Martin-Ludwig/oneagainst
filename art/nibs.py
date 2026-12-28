"""Nibs: a raccoon who has been hiding under a bridge for twelve years. Her paws lie over her eyes, and through them she sees everything.

Her mask was there before the cake was. She has got an apron on, because she washes, and when she is frightened she becomes a ball."""
from whiteside import *

W, H, OX, OY = SIZE = (190, 158, 96, 14)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, la=(-19, 38), lb=(19, 38), hide=0., gap=0., tail=0., ears=0., ball=0., spoon=0., plate=0., worry=1., turn=0)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-16); G = facing(c); b_ = p['ball']; h = lambda x, y, z=0.: g(x * (1 + .06 * b_), y * (1 - .22 * b_), z)
    # a long striped tail, and it comes round to the front when she needs something to hold
    S = bezier([h(18, 12, -12), h(50, 6 + 4 * p['tail'], -10), h(62, 34 + 12 * p['tail'], -6), h(48, 62 + 8 * p['tail'], -4)], 26)
    for i, (a, b) in enumerate(zip(S, S[1:])): c.tube([a, b], [7 + 6.4 * np.sin(np.pi * (i + 3) / 30)], 'coond' if i % 7 in (4, 5, 6) else 'coon', new=i % 7 in (0, 4))
    for s in (-1, 1): c.blob(h(13 * s, 5, 8), (9, 5, 12), 'coond', R=T); [c.mark(h(13 * s - 3 + 3 * i, 3 + u, 19.6), 2, 5) for i in range(3) for u in (0, .6)]
    c.new(); [c.blob(h(0, y, 0), (np.interp(y, (10, 26, 44, 56), (25, 27, 22, 15)), 10, np.interp(y, (10, 26, 44, 56), (20, 21, 17, 13))), 'coon', R=T, new=False) for y in np.arange(12, 57, 3)]
    # the apron has been washed so often that it has forgotten its color
    zf = lambda x, y: np.interp(y, (10, 26, 44, 56), (20, 21, 17, 13)) * np.sqrt(max(.02, 1 - (x / 29) ** 2)) + 2; c.new(); [c.tube([h(x, y, zf(x, y)) for y in np.linspace(9 + .010 * x * x, 38, 8)], [2.4], 'dishc', new=False) for x in np.arange(-17, 17.1, 2.2)]
    [c.tube([h(9 * s, 38, zf(9, 38)), h(11 * s, 54, 12)], [1.6], 'dishc') for s in (-1, 1)]; [c.mark(h(x, 13 + .010 * x * x + u, zf(x, 13) + 2.8), hexc('34588c'), 3) for x in np.arange(-17, 17.1, .5) for u in (0, .6)]; c.hull(h(5, 25, zf(5, 25) + 2), slab(6, 4.6, .8, .8), 'dishc', R=T)
    # her head
    D = T @ rot('z', p['tilt']); o = h(0, 77 - 10 * b_, 5 + 6 * b_); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for s in (-1, 1): y = 19 - 8 * p['ears']; c.blob(k(18 * s, y, -3), (8, 8.6, 4.4), 'coond', R=D); c.blob(k(18 * s, y - .6, -.4), (5, 5.6, 2.6), 'coonl', R=D)
    c.blob(k(0, 2, 0), (25, 20, 18), 'coon', R=D); c.blob(k(0, -5, 4), (22, 12, 15), 'coonl', R=D, new=False); c.blob(k(0, 14, 9), (6, 8, 9), 'coond', R=D); shag(c, k(0, -3, 2), D, (22, 11, 12), 'coonl', 8, 7, 5, (-3.1, .0))
    for s in (-1, 1): c.blob(k(10.4 * s, 2.6, 11.4), (9, 6.4, 6), 'coond', R=D @ rot('z', -16 * s)); c.tube([k(4 * s, 12, 14.4), k(11 * s, 12.6, 12.4), k(19 * s, 8, 6)], [2.2, 2.4, 1.6], 'coonl')
    c.blob(k(0, -5, 15), (8, 6, 7), 'coonl', R=D); c.blob(k(0, -1.6, 21.4), (3.8, 2.8, 2.4), 'nose', R=D); snout(c, lambda x, y: k(x, -5 + y, 22), p['mouth'], 3.4, 1.2 if p['worry'] < .5 else -.4)
    e = p['eyes']; F_ = facing(c)
    for s in (-1, 1):
        q = k(9.6 * s, 3, 18.4)
        if e in ('shut', 'glad'): [c.mark(q + F_ @ np.array([x, (1.4 - abs(x) * .6) * (1 if e == 'glad' else -1) + j, 0]), hexc('fff8e0'), 12) for x in np.arange(-3.6, 3.7, .5) for j in (0, .7)]
        else:
            r = 4.6 if e == 'wide' else 3.7; [c.mark(q + F_ @ np.array([x, y, 0]), hexc('241c2c') if np.hypot(x + .4, y) < r * .52 else hexc('fffcf0'), 12) for x in np.arange(-r, r + .1, .5) for y in np.arange(-r, r + .1, .5) if np.hypot(x, y) <= r]; [c.mark(q + F_ @ np.array([-1.4 + i, 1.2 + j, 0]), WHITE, 14) for i in (0, .6) for j in (0, .6)]
    # her paws: small hands with long fingers, and they have been in the water all day
    hd = p['hide']
    def arm(a, s, top):
        A = h(19 * s, 50, 6); e_ = lerp(g(a[0], a[1], 24), k(10 * s, 1.6, 27), hd); m = lerp(A, e_, .5) + G @ np.array([9 * s, -7 - 5 * hd, 6]); c.tube(bezier([A, m, e_], 10), [7, 6, 5.4], 'coon'); d = e_ - m; d = d / (np.linalg.norm(d) + 1e-6); sp = 1 + 1.5 * p['gap']
        if hd < .5: c.blob(e_ + d * 4, (6, 5.6, 5), 'coond'); [c.tube([e_ + d * 5, e_ + d * 12 + G @ np.array([3 * i, -abs(i), 2])], [2.2, 1.4], 'coond', new=False) for i in (-1, 0, 1)]
        else:                                                         # the paw covers the eye, and with gap the fingers go apart
            c.blob(e_ + D @ np.array([1.5 * s, -6.4, 0]), (7, 5, 3.6), 'coond', R=D); [c.tube([e_ + D @ np.array([(1.5 + 2.6 * i) * s, -6, 1]), e_ + D @ np.array([4.1 * i * sp * s + 1.0 * s, 8 - abs(i) * 1.4, 1])], [2.5, 1.9], 'coond', new=j == 0) for j, i in enumerate((-1, 0, 1))]
        return e_ + d * 8
    B = arm(p['lb'], 1, 0); A = arm(p['la'], -1, 0)
    if p['spoon'] > .5: q = A; c.tube([q + G @ np.array([3, -6, 1]), q + G @ np.array([-9, 24, 2])], [1.7], 'planks2'); c.blob(q + G @ np.array([-12, 31, 2]), (6.4, 8, 3.4), 'planks2', R=G @ rot('z', 20))
    if p['plate'] > .5: q = lerp(A, B, .5) + G @ np.array([0, 2, 7]); c.hull(q, drum(1.2, 15, 26, 12), 'china_', R=G @ rot('x', 14)); c.hull(q + G @ np.array([0, 5, 0]), slab(8, 4.4, 5, .8), 'spongec', R=G); c.hull(q + G @ np.array([0, 10, 0]), slab(8.4, 1.4, 5.4, .8), 'icing_', R=G); c.hull(q + G @ np.array([0, 5.4, 0]), slab(8.2, .9, 5.2, .4), 'berryc', R=G); c.blob(q + G @ np.array([0, 13, 0]), 2, 'berryc')
    if p['sleep'] >= 0: sleepy(c, k(20, 20, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-9, la=(-30, 62), pos=(7, 0, 0), eyes='wide', spoon=1.), dict(lean=15, la=(-54, 40), lb=(26, 46), pos=(-14, 0, 0), spoon=1., mouth=.7, eyes='shut'), dict(la=(-30, 86), lb=(28, 84), eyes='wide', mouth=.8, tail=.6, spoon=1.), dict(lean=20, la=(-58, 28), lb=(-30, 34), pos=(-20, 0, 0), spoon=1., eyes='shut', mouth=1.), dict(lean=-13, eyes='wide', ears=1., la=(-26, 58), lb=(26, 58)), (dict(la=(-9, 48), lb=(9, 48), eyes='glad', worry=0.), dict(la=(-17, 46), lb=(17, 46), eyes='glad', worry=0.)),
             dict(ball=1., hide=1., ears=.6, tilt=5), lambda t: dict(tilt=1.8 * s(t), tail=.2 * s(t), ears=.15 + .15 * s(t + .4), la=(-19, 38 + s(t)), lb=(19, 38 + s(t))))
    F['hides'] = [REST | dict(hide=1., ears=.5), REST | dict(hide=1., ears=.7, ball=.3)]; F['peeps'] = [REST | dict(hide=1., gap=1., ears=.2, eyes='wide'), REST | dict(hide=1., gap=1., ears=.1, tilt=6)]
    F['startled'] = [REST | dict(squash=1.07, pos=(5, 5, 0), eyes='wide', mouth=1., ears=1., tail=1., la=(-34, 66), lb=(34, 66))] * 2; F['sorry'] = [REST | dict(la=(-34, 40), lb=(-4, 40), plate=1., lean=6, tilt=8), REST | dict(la=(-40, 42), lb=(-10, 42), plate=1., lean=8, tilt=8, eyes='shut')]
    F['onepaw'] = [REST | dict(la=(-13, 60), lb=(20, 36), tilt=5, worry=.6)]; F['glad'] = [REST | dict(eyes='glad', worry=0., la=(-12, 44), lb=(12, 44), tail=.4 * i) for i in range(2)]; return F
