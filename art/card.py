"""Get-Well Card: closed it is polite. Open it sings, and it cannot close again."""
from whiteside import *

W, H, OX, OY = SIZE = (176, 134, 92, 12)
MATS = QUIET
REST = BASE | dict(tilt=0., lean=0, open_=0., sing=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-12); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 6); sq = p['squash']; op = p['open_']; w, hh = 25, 36
    for s in (-1, 1): c.tube([g(12 * s, 9, 0), g(12 * s, 3, 1)], [2.4], 'mintc'); c.blob(g(12 * s, 2.6, 5), (5.4, 2.8, 6), 'mintc', R=T)
    # two halves on one fold: the back one stands, the front one swings to the left like a door
    def half(ang, mat, back=False):
        Q = D @ rot('y', ang); a = o + D @ np.array([-w + 18 * op, 0, 3.0 * (not back)], float); return lambda x, y, z=0.: a + Q @ np.array([x, y * sq, z], float), Q
    k, Q = half(0 + 14 * op, 'paper', True); c.hull(k(w, 6 + hh, 0), slab(w, hh * sq, 1.2, .6), 'creamw', R=Q); n, N = half(-128 * op, 'cream'); c.hull(n(w, 6 + hh, 0), slab(w, hh * sq, 1.2, .6), 'dishc' if op < .55 else 'dishc', R=N)
    e = p['eyes']; F_ = 1.5
    if op < .55:                                                   # the cover: a flower with a plaster on its stalk
        fr = lambda x, y: n(w + x, 6 + hh + y, 2.4); c.tube([fr(-21, 32), fr(21, 32), fr(21, -32), fr(-21, -32), fr(-21, 32)], [.9], 'icing_'); [c.blob(fr(9.4 * np.sin(a), 14 + 9.4 * np.cos(a)), (5.4, 5.4, 1.4), 'icing_', R=N) for a in np.linspace(0, 6.283, 7)[:-1]]; c.blob(fr(0, 14), (7.6, 7.6, 2), 'mustard', R=N)
        c.tube([fr(0, 3), fr(1, -10), fr(0, -28)], [1.5], 'leaf'); c.hull(fr(0, -14) + N @ np.array([0, 0, 1.6]), slab(7, 2.8, .6, 1), 'terra', R=N @ rot('z', 24)); c.blob(fr(7, -22), (5, 2.4, 1), 'leaf', R=N @ rot('z', 30)); h = lambda x, y: fr(x, 14 + y) + N @ np.array([0, 0, 2.2]); mini(c, h, 0, 1.4, e if e != 'wide' else 'open', .6 if e not in ('fierce', 'glad') else 0, 1.3 if e != 'wide' else 1.8, 3)
        [c.mark(h(x, -3.4 + .12 * x * x - y), INK, 12) for x in np.arange(-2.2, 2.3, .5) for y in np.arange(0, .7 + 2 * p['mouth'], .5)]
    else:                                                          # inside: a paper sun jumps up, and it is the one that sings
        fr = lambda x, y, z=2.: k(w + x, 6 + hh + y, z); [c.mark(fr(x, y0, 1.4), hexc('8c84b4'), 5) for y0, x1 in ((-20, 17), (-26, 9)) for x in np.arange(-17, x1, .5) for _ in (0,)]
        S = fr(0, 12 + 3 * p['sing'], 9); m = lambda x, y, z=0.: S + Q @ np.array([x, y, z], float); [c.tube([m(17 * np.cos(a), 17 * np.sin(a)), m((25 + 3 * (i % 2)) * np.cos(a), (25 + 3 * (i % 2)) * np.sin(a))], [3.4, .8], 'mustard') for i, a in enumerate(np.arange(0, 6.28, 6.2832 / 12) + .1 * p['sing'])]; c.blob(m(0, 0, 0), (17, 17, 4), 'pinc', R=Q)
        c.tube([fr(-10, -12, 1), m(-7, -14, -1)], [1.4], 'icing_'); c.tube([fr(10, -12, 1), m(7, -14, -1)], [1.4], 'icing_'); h = lambda x, y: m(x, y, 4.4); mini(c, h, 0, 4, 'glad' if e == 'open' else e if e != 'wide' else 'open', 0, 1.9, 6); r = 2.4 + 3.4 * max(p['mouth'], p['sing']); [c.mark(h(x, -6 + y), hexc('5c2038') if y > -r * .4 else hexc('d88c9c'), 12) for x in np.arange(-r, r + .1, .5) for y in np.arange(-r, r + .1, .5) if np.hypot(x, y / 1.1) <= r]
        [c.blob(m(s * 11, -3, 3.6), (3, 1.9, 1), 'terra', R=Q) for s in (-1, 1)]
        for i in range(2): q = n(w - 6 + 14 * i, 40 + 20 * i + 4 * p['sing'], -3 - 0 * i); c.blob(q, (3.6, 2.8, 2), 'berryc'); c.tube([q + G @ np.array([3, 0, 0]), q + G @ np.array([3, 13, 0]), q + G @ np.array([8, 10, 0])], [1.1], 'berryc')
    tip = n(2 * w, 6 + hh, 0)
    if p['sleep'] >= 0: sleepy(c, k(2 * w - 4, 70, 6), p['sleep'])
    return f.finish(MATS, tip, tip, k(2 * w, 40, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-8, open_=.2, pos=(6, 0, 0)), dict(lean=12, open_=.45, pos=(-15, 0, 0), mouth=1.), dict(open_=1., sing=1., squash=1.05, pos=(4, 4, 0), mouth=1.), dict(open_=1., sing=1., lean=12, pos=(-16, 0, 0), mouth=1.), dict(lean=-13, eyes='shut', open_=.3), (dict(open_=1., sing=1., tilt=4), dict(open_=1., sing=0., tilt=-4)), dict(eyes='shut', tilt=0, lean=-24, squash=.92), lambda t: dict(tilt=2 * s(t), open_=.06 + .06 * s(t + .3)))
    F['sings'] = [REST | dict(open_=1., sing=.5 + .5 * s(i / 6), tilt=4 * s(i / 6 + .2), pos=(0, 9 + 3 * max(0, s(i / 6)), 0)) for i in range(6)]; return F
