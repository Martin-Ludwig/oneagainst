"""Curtain: it is friendly as long as nobody looks for too long. Behind it there is light, and in the light its face."""
from whiteside import *

W, H, OX, OY = SIZE = (148, 152, 74, 12)
MATS = QUIET | {'cloth': (R('341c4c', '5c3474', '8c58a4', 'bc88cc', 'e4bcec'), .1, .04), 'pane_': (R('d08c34', 'f8c858', 'ffe894', 'fff8cc'), .1, .02)}
REST = BASE | dict(lean=0, shut_=0., flap=0., tilt=0., hop=0.)


def draw(p):
    f, c, T, g_ = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['tilt']); g = lambda x, y, z=0.: g_(0, 58 + p['hop'], 0) + D @ np.array([x, (y - 58) * p['squash'], z], float); q = p['shut_']; t = p['phase'] * 6.283
    c.tube([g(-46, 114), g(46, 114)], [3], 'planks'); [c.blob(g(s * 49, 114), 5, 'gold') for s in (-1, 1)]
    c.hull(g(0, 58, -5), slab(33, 52, 1.6, 1), 'planks2', R=D); c.hull(g(0, 58, -3.4), slab(29, 48, 1, .6), 'pane_', R=D); 
    e = p['eyes']; h = lambda x, y: g(x, 66 + y, -1.6); F = facing(c)
    if q < .9: mini(c, h, 0, 3, e if e != 'wide' else 'open', .5 if e not in ('fierce', 'glad') else 0, 2.7 if e != 'wide' else 3.4, 7 if q < .5 else 4); [c.mark(h(x, -9 + .05 * x * x - y), INK, 12) for x in np.arange(-4, 4.1, .5) for y in np.arange(0, .9 + 5 * p['mouth'], .5)]
    # two halves in deep folds, held together in the middle by a cord
    for s in (-1, 1):
        inner = lambda y: s * (np.interp(y, (0, 40, 56, 112), (24, 27, 24, 12)) * (1 - q) + .6); outer = lambda y: s * (np.interp(y, (0, 44, 52, 112), (50, 40, 40, 43)) + p['flap'] * 9 * np.clip(1 - y / 60, 0, 1)); n = 6; c.new()
        for i in range(n):
            u = (i + .5) / n; P = [g(lerp(inner(y), outer(y), u) + 1.4 * np.sin(t + y * .05 + i), y, 4 + 2.4 * np.sin(i * 3.14)) for y in np.linspace(3, 112, 15)]; c.tube(P, [abs(outer(y) - inner(y)) / n * .62 + .7 for y in np.linspace(3, 112, 15)], 'cloth', new=i % 2 == 0)
        c.tube([g(lerp(inner(3), outer(3), u), 3, 6) for u in np.linspace(0, 1, 7)], [2.4], 'gold'); q < .5 and c.tube([g(lerp(inner(47), outer(47), u) , 47 - 3 * np.sin(u * 3.1), 10) for u in np.linspace(-.1, 1.1, 9)], [2.2], 'gold')
        [c.tube([c_ := g(s * x, 114, 0), g(s * x, 110, 2)], [1.6], 'gold') for x in (14, 24, 34, 42)]
    if q >= .9: [c.mark(g(x, 66 + y, 11), 3, 5) for x in np.arange(-1, 1.1, .5) for y in np.arange(-50, 40, .5)]; [c.blob(g(s * 7, 60, 12), (4.4, 5, 3), 'cloth') for s in (-1, 1)]                       # two folds hold it shut from inside
    if p['sleep'] >= 0: sleepy(c, g(20, 124, 6), p['sleep'])
    return f.finish(MATS, g(-34, 50, 8), g(-34, 50, 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(flap=-.6, lean=-6, eyes='fierce'), dict(flap=1.3, lean=10, pos=(-10, 0, 0), eyes='fierce', shut_=.3), dict(shut_=1., squash=1.04), dict(shut_=0., flap=1.6, lean=12, pos=(-12, 0, 0), eyes='fierce', mouth=1.), dict(eyes='shut', lean=-10, tilt=5), (dict(eyes='glad', flap=.5), dict(eyes='glad', flap=-.1)), dict(shut_=1., tilt=8, squash=.92), lambda t: dict(flap=.18 * s(t)))
    F['closes'] = [REST | dict(shut_=u, eyes='open') for u in (.25, .6, 1.)]; return F
