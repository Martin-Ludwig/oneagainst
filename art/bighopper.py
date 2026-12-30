"""The little Hopper where he is as tall as everybody else: a grasshopper with two long feelers, his case beside him, and from now on only one shoe.

The other foot is never seen: it is behind his case (REST), or below what he sits on. Nobody says a word about it."""
from smallstuff import *

W, H, OX, OY = SIZE = (128, 132, 66, 10)
MATS = STOVE | {'soaph': (R('44806c', '78b89c', 'b4e4c8', 'e8fcf0'), .8, .02), 'hopg': (R('1c4028', '3c7034', '5c9c3c', '94cc58', 'd4f094'), .2, .04), 'hopy': (R('5c7c2c', '8cac3c', 'b4d860', 'e4f8a8'), .2, .04), 'hopb': (R('4c2c18', '7c5024', 'a86c2c', 'd8a058'), .1, .04), 'casep': (R('a89470', 'd8c494', 'f0e0bc', 'fffaec'), .1, .04), 'shoeh': (R('241c34', '4c3c5c', '7c6488', 'c4acc8'), .8, .03), 'ribb': (R('4c2c6c', '7c4c98', 'a878c4', 'dcbcf0'), .2, .04)}
REST = BASE | dict(lean=0, la=(-24, 40), ra=(16, 36), step=0., hop=0., case=True, ribbon=True, feel=0., soap=False, ear=False, hole=False, rod=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-24); D = T @ rot('z', p['lean']); y = p['hop'] + 12 * p['soap']; k = lambda x, y_, z=0.: g(0, y) + D @ np.array([x, y_ * p['squash'], z], float)
    if p['soap']:                                                   # he surfs, and the other foot is deep in the foam
        c.hull(g(6, 5 + p['hop'], 0), slab(34, 5, 13, 4), 'soaph', R=D); [c.blob(g(28 + dx, 10 + p['hop'] + dy, z), r, 'whitew') for dx, dy, z, r in ((0, 4, 3, 8), (9, 1, 6, 6.4), (-8, 1, 8, 6), (4, 10, 0, 6), (-2, -2, 12, 5))]
    if p['hole']: c.hull(g(0, 40, -16), drum(3, 40, 40), 'sootw', R=T @ rot('x', 90))
    if p['rod']: c.hull(g(4, -5, 0), slab(48, 5, 14, 2), 'walnut', R=T); c.tube([g(-26, -2, 6), g(-34, 122, 6)], [4.4], 'tealw')      # he stands on a broom and holds on to its handle
    # hind legs: one with a shoe in front, the other ends behind the case
    if not p['hole']: c.tube([k(12, 26, -8), k(30, 44, -9), k(30, 6 if p['case'] or p['soap'] else 16, -9)], [5, 3.4, 2], 'hopg'); c.tube([k(10, 26, 8), k(26, 46, 9), k(8, 5, 9)], [5.4, 3.6, 2.2], 'hopy'); c.blob(k(5, 3.4, 10), (8.4, 4, 4.8), 'shoeh'); c.blob(k(9, 7, 10), (4, 3.4, 4), 'shoeh', new=False); c.tube([k(2, 6.6, 13), k(7, 8.4, 13.6)], [.8], 'whitew')
    c.tube([k(-3, 46), k(4, 30), k(18, 20), k(28, 17)], [11, 12, 9, 3], 'hopg'); c.tube([k(4, 48, 4), k(16, 32, 8), k(30, 20, 5)], [4, 5, 1.4], 'hopy'); [c.tube([k(-6 + 3 * i, 38 - 6 * i, 11.4), k(-3 + 3.4 * i, 35 - 6 * i, 12)], [.8], 'hopy') for i in range(3)]
    if p['case'] and not p['hole']: c.hull(g(32, 13 + 0 * y, 6), slab(14, 12, 6, 2), 'casep', R=T); [c.hull(g(32 + x, 13, 6), slab(1.4, 12.4, 6.4, .4), 'walnut', R=T) for x in (-8, 8)]; c.tube([g(27, 25, 6), g(28, 30, 6), g(36, 30, 6), g(37, 25, 6)], [1.5], 'walnut')
    n = D @ rot('z', p['nod']); v = lambda x, y_, z=0.: k(-8, 64) + n @ np.array([x, y_, z], float); c.blob(v(0, 0), (13, 14.4, 11.4), 'hopg', R=n); c.blob(v(-8, -6, 0), (7, 6, 8), 'hopy', R=n)
    for s in (-1, 1): e = p['feel'] * s; c.tube([v(-3, 12, 4 * s), v(4 + e, 28, 6 * s), v(18 + e, 40, 8 * s), v(30 + 2 * e, 42, 9 * s)], [1.3, 1.1, .9, .6], 'hopb')
    h = lambda x, y_: v(-4 + x, y_, 10.8 - .05 * x * x); look(c, h, p, 0, 2, 2.4, 6, 0.); lips(c, h, p, -3, -7, 2.4, .1)
    if p['ear']: c.blob(h(-6, -8) + np.array([-3, -1, 4]), (6, 4.6, 2.6), 'casep', R=n @ rot('z', 24)); c.tube([h(-11, -5) + np.array([-1, 0, 5]), h(-8, -13) + np.array([-3, 0, 5])], [1], 'hopb')
    if p['ribbon']: b = k(-7, 50, 11); [c.blob(b + T @ np.array([5 * s, 0, 0]), (5, 4, 2.4), 'ribb', R=T @ rot('z', 16 * s)) for s in (-1, 1)]; c.blob(b + T @ np.array([0, 0, 2]), 2.3, 'ribb')
    H_ = []
    for s, e in ((1, p['ra']), (-1, p['la'])): b = g(e[0], e[1] + y, 13 if s < 0 else -6); c.tube(bezier([k(-4, 46, 6 if s < 0 else -5), lerp(k(-4, 46), b, .5) + np.array([-2, -9, 3]), b], 8), [2.6, 2.2, 1.8], 'hopb'); H_.insert(0, b)
    if p['hole']:                                                   # the buttonhole of a shoe: one sees him down to his belly
        c.tube([g(39 * np.cos(a), 40 + 39 * np.sin(a), 8 if np.sin(a) < 0 else -12) for a in np.linspace(0, 6.283, 49)], [5.4], 'tealw'); c.hull(g(0, 14, 18), slab(33, 15, 4, 3), 'tealw', R=T); [c.tube([g(x, 6, 23), g(x + 1, 12, 23)], [1.2], 'whitew') for x in range(-28, 32, 9)]
    if p['sleep'] >= 0: sleepy(c, v(10, 20, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; return dict(rides=[P(rod=True, lean=a, la=(-30, 66), ra=(-24, 50), nod=-4, eyes='glad', feel=e) for a, e in ((-4, 0.), (-7, 3.), (-9, 5.), (-6, 2.))], peeps=[P(hole=True, case=False, hop=6., la=(-22, 34), ra=(18, 34), nod=n, feel=e) for n, e in ((0, 0.), (-6, 2.), (-6, -1.), (0, 0.))], surfs=[P(soap=True, case=False, lean=a, hop=b, la=(-30, 62 + a), ra=(24, 58 - a)) for a, b in ((-3, 0.), (2, 2.), (6, 3.), (1, 1.))], idle=[P(squash=1 + .015 * s(i / 6), feel=2 * s(i / 6)) for i in range(6)], nods=[P(nod=n, eyes=e) for n, e in ((0, 'open'), (14, 'glad'), (0, 'open'), (12, 'glad'))], ear=[P(ear=True, nod=n, eyes='glad') for n in (0, 5)], chews=[P(la=(-20, 58), mouth=m) for m in (.5, 0.)], hops=[P(hop=h, case=False, lean=-8) for h in (8., 20., 24., 10.)], waves=[P(la=(-26, h), eyes='glad') for h in (66, 72)])
