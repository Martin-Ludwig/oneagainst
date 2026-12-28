"""Window Seat: a bench below a window, with two cushions. It keeps the place warm, and it does not know for whom."""
from whiteside import *

W, H, OX, OY = SIZE = (168, 118, 84, 12)
MATS = QUIET | {'seatc': (R('5c2c1c', '9c5c2c', 'd49848', 'f4c878', 'fff0b8'), .05, .05), 'seatw': (R('4c342c', '80604c', 'b49470', 'e0c89c', 'fcf0cc'), .1, .05)}
REST = BASE | dict(lean=0, up=0., tilt=0., puff=0., fly=0.)


def pillow(c, o, D, w, h, m, k=1.):
    q = lambda x, y, z=0.: o + D @ (np.array([x, y, z], float) * k); c.new(); [c.blob(q(x * w * .52, y * h * .50, 0), (w * .56 * k, h * .56 * k, 6.4 * k), m, R=D, new=False) for x in (-1, 0, 1) for y in (-1, 0, 1)]; [c.tube([q(x * w * .92, y * h * .90), q(x * w * 1.10, y * h * 1.12)], [2 * k, 1 * k], 'gold') for x in (-1, 1) for y in (-1, 1)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); u = p['up']; D = T @ rot('z', p['tilt'])
    [c.hull(g(s * 36, 4.6, z), slab(4.4, 4.6, 4.4, 1.4), 'seatw', R=T) for s in (-1, 1) for z in (-10, 12)]; c.hull(g(0, 20, 0), slab(46, 12, 17, 2), 'seatw', R=T); [c.hull(g(s * 22, 20, 17.6), slab(18, 8, .8, .6), 'planks', R=T) for s in (-1, 1)]; [c.blob(g(s * 22, 20, 19.4), 2, 'gold') for s in (-1, 1)]; c.hull(g(0, 33.4, 0), slab(49, 2, 19, 1), 'seatw', R=T)
    c.new(); [c.blob(g(x, 40, 1), (13, 5.6 + p['puff'], 18), 'seatc', R=T, new=False) for x in np.arange(-34, 35, 11.4)]; c.tube([g(x, 40, 17.6) for x in np.linspace(-44, 44, 9)], [1.2], 'gold')
    e = p['eyes']; o = g(-6, 60 + 2 * u, 2 + 10 * u); pillow(c, o, D, 23, 17, 'dishc'); h = lambda x, y: o + D @ np.array([x, y, 7.6], float); mini(c, h, 0, 3, e if e != 'wide' else 'open', .7 if e not in ('fierce', 'glad') else 0, 2.7 if e != 'wide' else 3.4, 7); [c.mark(h(x, -7 + .05 * x * x - y), INK, 12) for x in np.arange(-3.6, 3.7, .5) for y in np.arange(0, .9 + 4 * p['mouth'], .5)]
    o2 = lerp(g(30, 56, -4), g(-28, 48, 30), u) if not p['fly'] else g(30 - 104 * p['fly'], 60 + 14 * np.sin(p['fly'] * 3), 10); pillow(c, o2, T @ rot('z', -16 * (1 - u) + 60 * p['fly']), 17, 15 + 7 * u, 'mintc')
    c.hull(g(40, 47, 10), slab(9, 3.4, 9, 1.4), 'icing_', R=T @ rot('y', 8)); c.hull(g(40, 50.6, 10), slab(9.4, 1, 9.4, .6), 'mauve', R=T @ rot('y', 8))                    # a folded blanket for whoever comes
    if p['sleep'] >= 0: sleepy(c, g(-2, 82, 8), p['sleep'])
    return f.finish(MATS, o2, o2, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(tilt=8, lean=-6, eyes='fierce'), dict(tilt=-10, fly=.62, eyes='fierce', pos=(-4, 0, 0)), dict(squash=1.06, puff=3, eyes='wide'), dict(lean=8, tilt=-14, pos=(-16, 0, 0), eyes='fierce', mouth=.8, fly=.3), dict(tilt=14, eyes='shut', squash=.94), (dict(eyes='glad', puff=2), dict(eyes='glad', puff=0, tilt=-5)), dict(eyes='shut', tilt=22, squash=.86), lambda t: dict(puff=.8 * s(t)))
    F['guard'] = [REST | dict(up=u) for u in (.4, .8, 1.)]; F['shield'] = [REST | dict(up=1., eyes='fierce', puff=.6 * (i % 2)) for i in range(4)]; return F
