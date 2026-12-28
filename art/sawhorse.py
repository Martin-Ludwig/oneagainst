"""Sawhorse: four legs, a mane of shavings, and one large dream."""
from yard import *

W, H, OX, OY = SIZE = (176, 134, 90, 12)
MATS = YARD
REST = BASE | dict(lean=0, big=0., way=1., rear=0., kick=0., nodd=0., step=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04 + .08 * b, tip=-30); w = 1. if p['way'] >= 0 else -1.; R_ = T @ rot('z', -w * p['rear']); o = g(0, 27); piv = np.array([w * 12, -6, 0.]) if p['rear'] > 0 else np.array([-w * 12, -6, 0.])
    h = lambda x, y, z=0.: o + T @ piv + R_ @ (np.array([x * w, y * p['squash'], z], float) - piv); plank = lambda a, b_, r, m='pine': (c.tube([a, b_], [r], m))
    for x, st in ((13, 0), (-13, 1)):                                         # behind and in front, two legs each, spread like an A
        for z in (-1, 1):
            hip = h(x, 1, 2 * z)
            if x > 0 and p['kick'] > 0: ft = h(13 + 24 * p['kick'], 2 + 6 * p['kick'] + 5 * z, 7 * z)                               # both hind legs at once
            elif (x < 0) == (p['rear'] > 0) and p['rear']: ft = h(x - 9, -15 - 4 * z, 8 * z)
            else: ft = f.o + T @ np.array([w * (x * 1.35 + 2.4 * z * p['step']), 2, 10 * z])
            plank(hip, ft, 2.9); c.blob(ft, (3.4, 2.4, 3.2), 'trunk', R=T)
        c.tube([h(x * 1.12, -11, -5), h(x * 1.12, -11, 5)], [1.5], 'trunk') if not (p['kick'] or p['rear']) else None
    c.hull(h(0, 2, 0), slab(21, 4.4, 4.8, .8), 'pine', R=R_); [c.mark(h(x, y, 5), hexc('9c6834'), 2) for x in np.arange(-19, 19, .5) for y in (0, 3)]; [c.tube([h(x, 7, -4.8), h(x + 1.4, 7, 4.8)], [.8], 'trunk') for x in (-4, 4, 11)]                      # where it has been sawn
    n = p['nodd']; N = R_ @ rot('z', w * n); q = lambda x, y, z=0.: h(-17, 4) + N @ np.array([x * w, y, z], float); c.tube([q(0, 0), q(-5, 15)], [5, 4.6], 'pine'); H0 = N @ rot('z', w * 16); m = lambda x, y, z=0.: q(-8, 19) + H0 @ np.array([x * w, y, z], float)
    c.hull(m(-4, 0), slab(11.6, 7, 6.4, 1.6), 'pine', R=H0); c.hull(m(-14.4, -1, 0), slab(2.4, 5.6, 5.4, 1.4), 'shave', R=H0); [c.tube([m(5, 6, 3.6 * z), m(7, 13, 4.4 * z)], [2.8, .9], 'pine') for z in (-1, 1)]
    r = 5.4 + 1.6 * b
    for i, (x, y) in enumerate(((6, 13), (4, 5), (3, -4), (3, -12)) if not b else ((8, 17), (7, 8), (5, -1), (4, -10), (3, -17))): curl(c, m(x, y, 1.6 + i * .3), H0, r - .3 * i, side=w, a0=.6 * i)
    curl(c, m(-3, 9, 3), H0, 4., side=-w); [curl(c, h(20 + 2 * i, 3 - 6 * i, 0), R_, 5 - i * .6 + b, side=w, a0=.5 * i) for i in range(2 + int(b))]
    F = lambda x, y: m(-4 + x * w, 1.6 + y, 7); eyes(c, F, 3.6, p['eyes']); [c.mark(m(-15 + u, -3.4, 5.8), INK, 8) for u in np.arange(0, 4.6, .4)]; p['mouth'] > .3 and [c.mark(m(-15 + u, -4.6 - v, 5.8), INK, 8) for u in np.arange(0, 3.6, .4) for v in (0, 1)]
    if b: c.tube([h(0 + 5.6 * np.cos(a) * .2, 2 + 6.4 * np.sin(a), 6.4 * np.cos(a)) for a in np.linspace(0, 6.283, 21)], [1.8], 'plan'); c.hull(h(0, 2, 7), slab(4.4, 4.4, .8, 1.6), 'bloom', R=R_)                                              # a number, as if this were a race
    if p['sleep'] >= 0: sleepy(c, m(4, 13, 4), p['sleep'])
    a = h(-24, 14); k = h(13 + 24 * p['kick'], 8) if p['kick'] else a; return f.finish(MATS, k, k, a)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-6, 0, 0), nodd=-16, eyes='fierce', step=1.), dict(pos=(14, 0, 0), nodd=26, eyes='fierce', mouth=1., step=-1.), dict(pos=(-4, 0, 0), rear=26., nodd=-10, eyes='fierce'), dict(pos=(6, 0, 0), eyes='fierce'),
        dict(pos=(-7, 1, 0), rear=12., nodd=-20, eyes='shut', mouth=1.), (dict(nodd=-8, eyes='glad'), dict(nodd=8, eyes='glad')), dict(squash=.8, pos=(0, -10, 0), nodd=34, eyes='shut'), lambda t: dict(nodd=3 * s(t)))
    K = REST | dict(way=-1., kick=1., rear=-20., nodd=14, eyes='fierce', pos=(10, 0, 0), mouth=1.); F['final'] = [K, K, K | dict(kick=.5, rear=-10.), REST | dict(way=-1.)]; F['raise'] = F['raise'][:2] + [REST | dict(way=-1., eyes='fierce', nodd=-8), REST | dict(way=-1., eyes='fierce', nodd=12, rear=-8., kick=.15)]                       # it turns round and kicks with both
    return F
