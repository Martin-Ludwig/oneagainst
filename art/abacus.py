"""Abacus: a counting frame on two legs. He is always out by one, because he holds the last bead in his hand.

slide: how far the beads have moved."""
from nest import *

W, H, OX, OY = SIZE = (166, 146, 90, 12)
MATS = NEST | {'woodb': (R('3c2028', '6c4038', 'a87050', 'd8a478', 'fce0b4'), .25, .05), 'beada': (R('1c4c58', '2c8488', '64bcb4', 'b4ece0', 'f4fffc'), 1., .02), 'beadb': (R('44246c', '7848a4', 'ac80d0', 'dcbcf0', 'fcf4ff'), 1., .02), 'beadc': (R('8c5414', 'd89830', 'f8cc64', 'fff0b4', 'ffffff'), 1., .02)}
REST = BASE | dict(lean=0, la=(-46, 40), ra=(46, 34), step=0., slide=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(15 * s + 7 * st * s, 3 + 5 * max(0, st * s), 5); c.tube([k(16 * s, 22), b], [3], 'woodb'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 3.6, 5), 'inkn')
    for s in (-1, 1): c.hull(k(31 * s, 56), slab(4, 36, 5.4, 1.4), 'woodb', R=D)
    for y in (22, 90): c.hull(k(0, y), slab(37, 4, 6, 1.4), 'woodb', R=D)
    [c.blob(k(31 * s, y, 5.6), 1.9, 'goldn') for s in (-1, 1) for y in (22, 90)]
    c.tube([k(-28, 76), k(28, 76)], [1.2], 'silvern'); e = p['eyes']                                              # the uppermost wire: two white beads are his eyes
    for s in (-1, 1): c.blob(k(10.4 * s, 76, 2), (9.4, 9.4, 8.4), 'papern', R=D)
    h = lambda x, y: k(x, 76 + y, 10.6); look(c, h, p, 0, 0, 3.2, 10.4, .4); c.blob(k(0, 65, 3), (3.4, 2.4 + 3 * p['mouth'], 3), 'inkn', R=D)
    q = p['slide']
    for j, (y, m, n) in enumerate(((56, 'beada', 5), (44, 'beadb', 5), (32, 'beadc', 4))):                          # the last row lacks one
        c.tube([k(-28, y), k(28, y)], [1.2], 'silvern'); u = clamp01(.5 + .5 * q * (-1) ** j)
        for i in range(n): x0, x1 = -23 + 9.4 * i, 23 - 9.4 * (n - 1 - i); c.blob(k(x0 + (x1 - x0) * u, y, 1), (4.5, 6, 6), m, R=D)
    H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(*a, 14); ends(c, k(34 * s, 58, 5), b, 'woodb', (3, 2.6, 2.4), 'papern', 5); H_.append(b)
    c.blob(H_[0] + T @ np.array([-2, 8.4, 3]), (6, 5.6, 6), 'beadc')
    if p['sleep'] >= 0: sleepy(c, k(34, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def clamp01(v): return min(1., max(0., v))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(la=(-34, 64), lean=-8, eyes='fierce', pos=(8, 0, 0), slide=-1.), dict(la=(-64, 44), lean=11, eyes='fierce', pos=(-16, 0, 0), step=1., slide=1.), dict(la=(-42, 92), ra=(46, 88), lean=-8, eyes='fierce', mouth=.7, slide=-1.), dict(la=(-60, 26), ra=(38, 60), lean=16, eyes='shut', mouth=1., pos=(-20, 0, 0), step=1., slide=1.), dict(lean=-13, eyes='shut', slide=-.8), (dict(la=(-22, 42), ra=(14, 42), eyes='shut'), dict(la=(-14, 46), ra=(8, 46), eyes='glad', slide=.6)), dict(lean=-4, squash=.82, eyes='shut', la=(-40, 12), ra=(42, 10), slide=1.), lambda t: dict(slide=.25 * s(t)))
