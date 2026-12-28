"""Jack-in-the-Box: it has practised one joke for a very long time, and it is glad already before the lid is open."""
from nest import *

W, H, OX, OY = SIZE = (176, 156, 88, 12)
MATS = NEST | {'lidn': (R('1c3c44', '2c6c70', '54a49c', '94d4c0', 'dcf8e4'), .2, .03), 'capn': (R('3c2458', '64408c', '9870c0', 'c8a8e4', 'f0e0fc'), .1, .03)}
REST = BASE | dict(lean=0, out=.75, sway=0., la=(-1, 0), arms=.4, peek=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); u = p['out']; k = lambda x, y, z=0.: g(x, y, z); L = T
    c.hull(k(0, 17), slab(23, 17, 19, 1), 'lidn', R=L); [c.hull(k(x, 17, 0), slab(2, 17.6, 19.8, .5), 'goldn', R=L) for x in (-21.6, 21.6)]; [c.hull(k(0, y), slab(23.6, 1.8, 19.6, .5), 'goldn', R=L) for y in (2, 32.6)]
    F = L; q = k(-1, 17, 19.6); [c.mark(q + F @ np.array([x, y, .6]), hexc('fce89c'), 8) for x in np.arange(-10, 10.1, .5) for y in np.arange(-10, 10.1, .5) if abs(x) + abs(y) < 9.4]; [c.mark(q + F @ np.array([x, y, 1.]), hexc('6c4890'), 9) for x in np.arange(-6, 6.1, .5) for y in np.arange(-6, 6.1, .5) if abs(x) + abs(y) < 5]
    c.tube([k(23, 18, 4), k(29, 18, 4), k(29, 10, 4), k(35, 10, 4)], [1.7], 'goldn'); c.blob(k(37, 10, 4), 3.2, 'capn')
    # the lid: it hangs from the back edge
    a = 105 * min(1, u * 1.7); D = L @ rot('z', -a); hinge = k(23, 35, 0); c.hull(hinge + D @ np.array([-23, 1.6, 0]), slab(23.6, 1.8, 20, .6), 'lidn', R=D); c.hull(hinge + D @ np.array([-23, 3.6, 0]), slab(18, .6, 15, .4), 'goldn', R=D)
    top = 36 + 48 * u; sx = -3 + p['sway'] * 18 * u; H_ = [k(0, 90 - 0, 0)] * 2
    if u > .04:
        t = np.linspace(0, 1, 90); c.tube([k(sx * v * v + 10 * np.cos(v * 6.283 * 4.5), 30 + (top - 34) * v, 10 * np.sin(v * 6.283 * 4.5)) for v in t], [1.7], 'silvern')
        o = k(sx, top + 4); Q = L @ rot('z', -p['sway'] * 24 + p['lean']); b = lambda x, y, z=0.: o + Q @ np.array([x, y, z], float); c.hull(b(0, 0), drum(3, 13, 9, 9), 'papern', R=Q); c.hull(b(0, 3), drum(2.4, 11, 9, 8), 'capn', R=Q)
        for i, s in enumerate((-1, 1)): e = b(s * (17 + 6 * p['arms']) , 2 + 20 * p['arms'], 6); ends(c, b(8 * s, 2, 2), e, 'capn', (3.6, 3.2, 3), 'creamw', 4.4, Q @ np.array([3 * s, -6, 3])); H_[i] = e
        c.blob(b(0, 19), (14, 13.6, 13), 'skinn', R=Q); e_ = lambda x, y, z=0.: b(x, 19 + y, z); c.blob(e_(-3, -1, 13.4), 3.2, 'mustard'); h = lambda x, y: e_(-2 + x, 2 + y, 12.8 - .02 * x * x); look(c, h, p, 0, 1, 2.2, 6., 0); lips(c, h, p, 0, -8, 5., .12); [c.blob(h(s * 9, -3), 2.2, 'blush') for s in (-1, 1)]
        # a cap with three points, a bell on each
        for x, y, m in ((-20, 10, 'capn'), (0, 24, 'lidn'), (20, 10, 'capn')): c.tube([e_(x * .22, 9, 0), e_(x * .7, 13 + y * .5, 0), e_(x, 8 + y * .7, 0)], [8.6, 6, 2], m); c.blob(e_(x * 1.1, 6 + y * .72, 0), 3, 'goldn')
        c.hull(e_(0, 9), drum(1.8, 13.4, 24), 'papern', R=Q); face = h(0, 0)
    else:                                                                        # shut, and two eyes that cannot wait
        face = k(-2, 33, 20)
    if p['sleep'] >= 0: sleepy(c, k(sx + 6, top + 50, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], face)


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST | dict(eyes='glad'), dict(out=.25, eyes='glad', arms=0.), dict(out=1.05, sway=-1.5, eyes='open', mouth=1., arms=1., pos=(-12, 0, 0)), dict(out=0., arms=0.), dict(out=1.25, sway=-1.9, eyes='glad', mouth=1.4, arms=1.4, pos=(-20, 0, 0)), dict(sway=1.1, eyes='shut', out=.6), (dict(arms=-.2, eyes='glad'), dict(arms=.5, eyes='glad', mouth=.6)), dict(out=.3, sway=.6, eyes='shut', arms=-.3), lambda t: dict(sway=.18 * s(t), out=.75 + .05 * s(2 * t), eyes='glad'))
