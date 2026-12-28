"""Umbrella Stand: a tall pot of china that drips. Whatever goes in there never comes out dry again."""
from inside import *

W, H, OX, OY = SIZE = (170, 136, 86, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=(-30, 30, -30.), lb=(29, 28, 26.), open_=0., drip=0., wide=0.)
CANE = ('planks', 'pinc', 'planks2')


def closed(c, a, D, l, mat, k=1.):
    """A rolled up umbrella from its handle at a, l long, along the y axis of D."""
    q = lambda y, x=0.: a + D @ np.array([x, y, 0.]); c.tube([q(0), q(l)], [1.3 * k], 'planks'); c.tube([q(l * .22), q(l * .4), q(l * .86)], [2.4 * k, 4.6 * k, 1.5 * k], mat); c.tube([q(l * .5, 3 * k), q(l * .5, -3 * k)], [1.5 * k], 'linen_'); c.tube([q(l * .86), q(l)], [1 * k], 'silver'); return q(l)


def opened(c, o, D, r, mats):
    """An open umbrella seen from outside: eight panels, and from every rib hangs a drop."""
    n = 8; top = o + D @ np.array([0, 0, r * .5]); E = [o + D @ np.array([r * np.cos(a), r * np.sin(a), 0]) for a in np.linspace(.39, 6.283 + .39, n + 1)]
    for i in range(n):                                                # every panel hangs through a little between its ribs
        c.new(); [c.tube([top, lerp(top, e, .5) + D @ np.array([0, 0, r * .12]), e], [.6, 2.2, 2.6], mats[i % 2], new=False) for t in np.linspace(0, 1, 9) for e in [lerp(lerp(E[i], E[i + 1], t), o, .10 * np.sin(np.pi * t))]]
    [c.tube([top, lerp(top, e, .5) + D @ np.array([0, 0, r * .12]), e], [.9], 'silver') for e in E[:n]]; c.tube([top, top + D @ np.array([0, 0, 4])], [1.3], 'silver'); [c.blob(e + (0, -3, 0), (1.3, 1.9, 1.3), 'water') for e in E[:n]]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-18); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 3); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float)
    c.blob(g(0, .6, 5), (33 + 5 * p['wide'], 1.6, 14), 'water', R=T)                                                                                   # it stands in what has dripped
    for x, y, a, m in ((-8, 76, 11, 'petrol'), (1, 82, -3, 'mauve'), (9, 74, -14, 'pinc')): E = D @ rot('z', a + 5 * p['wide'] * np.sign(x)); b = k(x * .8, 50, -2); c.tube([b, b + E @ np.array([0, 9, 0])], [5, 3.4], m); q = b + E @ np.array([0, y - 58, 0]); c.tube([b, q] + [q + E @ np.array([4 - 4 * np.cos(t), 4.6 * np.sin(t), 0]) for t in np.linspace(.2, 3.5, 9)], [1.9], CANE[(int(x) + 8) % 3])
    r = lambda y: np.interp(y, (0, 4, 20, 40, 54, 58), (18, 17, 15.6, 17, 20, 21.6)); c.new(); [c.hull(k(0, y), drum(1.4, r(y), 30, r(y + 1.4)), 'china_', R=D, new=False) for y in np.arange(2, 58, 2)]; [c.tube([k((r(y) + .4) * np.sin(a), y, (r(y) + .4) * np.cos(a)) for a in np.linspace(-1.7, 1.7, 21)], [w], m) for y, w, m in ((5, 2.4, 'gold'), (57, 2.6, 'gold'))]
    zf = lambda x, y: r(y) * np.sqrt(max(.02, 1 - (x / r(y)) ** 2)) + .6; [c.mark(k(x, y, zf(x, y)), hexc('48587c'), 5) for y in (12, 12.6, 15, 24, 24.6) for x in np.arange(-15.4, 15.5, .4)]
    look(c, lambda x, y: k(x, 40 + y, 16.6), 7, p['eyes'], (2.4, 3.1), lid=.2); snout(c, lambda x, y: k(x, 33 + y, 16.4), p['mouth'], 3.6, -.6)
    for i, (x, l) in enumerate(((-13, 9), (6, 6), (15, 11))): d = (p['drip'] + i * .37) % 1; c.blob(k(x, 55 - l * .4, zf(x, 50) + 1), (1.7, l * .5, 1.4), 'water'); c.blob(k(x, 50 - l - 34 * d, zf(x, 50) + 2), (1.5, 2.1, 1.5), 'water')
    E_ = []
    for s, e, m in ((-1, p['la'], 'petrol'), (1, p['lb'], 'mauve')):
        a = k(18 * s, 46, 5); b = g(e[0], e[1], 14); c.tube(bezier([a, lerp(a, b, .5) + G @ np.array([4 * s, -5, 3]), b], 7), [3, 2.6], 'silver'); c.blob(b, 3.6, 'gold')
        if s < 0 and p['open_'] > 0: opened(c, b + G @ np.array([-7, 5, 9]), G @ rot('y', -24), 31 * p['open_'], ('petrol', 'rubber'))
        else: closed(c, b, G @ rot('z', e[2]), 34, m)
        E_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 60, 6), p['sleep'])
    return f.finish(MATS, E_[0], E_[0], E_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-26, 54, 40.), lean=-8), dict(la=(-40, 36, 96.), lean=13, pos=(-10, 0, 0)), dict(la=(-30, 62, 14.), lb=(30, 62, -14.), wide=1., squash=1.05), dict(la=(-42, 40, 100.), lb=(-24, 50, 84.), lean=17, pos=(-13, 0, 0), wide=1.), dict(lean=-13, tilt=-6, eyes='shut', mouth=.5, wide=.6), (dict(la=(-14, 38, 30.), lb=(14, 38, -30.), eyes='glad'), dict(la=(-6, 38, 10.), lb=(6, 38, -10.), eyes='glad')),
             dict(squash=.86, tilt=17, eyes='shut', la=(-34, 8, 80.), lb=(32, 8, -80.), wide=1.2), lambda t: dict(tilt=1.4 * s(t), drip=t))
    F['guard'] = [REST | dict(la=(-22, 34, 0.), open_=.55), REST | dict(la=(-24, 34, 0.), open_=1.)]; F['shield'] = [REST | dict(la=(-24, 34 + i, 0.), open_=1., drip=.5 * i) for i in range(2)]; return F
