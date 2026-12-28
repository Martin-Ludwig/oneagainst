"""Hard Hat: a helmet hammered out of forks. It met a piano once, and now it looks up a lot."""
from nest import *

W, H, OX, OY = SIZE = (168, 136, 88, 12)
MATS = NEST
REST = BASE | dict(lean=0, tilt=-6., step=0., duck=0., look_=0.)


def fork_(c, a, b, n, r=2.2, m='silvern', L=13):
    """A fork from a to b, and its tines go on beyond b. n: the way it is wide."""
    d = (b - a) / np.linalg.norm(b - a); n = n / np.linalg.norm(n); c.tube([a, lerp(a, b, .6), b], [r, r * .8, r * 1.1], m); c.tube([b - n * 4.4, b, b + n * 4.4], [r * .9], m, new=False); [c.tube([b + n * x, b + n * x * 1.05 + d * L], [r * .62, r * .34], m, new=False) for x in (-4.4, -1.5, 1.5, 4.4)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); dk = p['duck']; D = T @ rot('z', p['tilt']); o = g(0, 32 - 16 * dk); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); st = p['step']
    if dk < .9: [leg(c, g(11 * s, 28 - 16 * dk, 2), g(13 * s + 7 * st * s, 4 + 5 * max(0, st * s), 5), 3.4, 'navyh', (8, 4, 5.4), 'planks') for s in (-1, 1)]
    c.blob(k(0, 6, 0), (35, 33, 31.6), 'inkn', R=D)
    # the bowl of the helmet, and over it the forks from rim to crown. Their tines stand up like hair
    c.blob(k(0, 9, 0), (31, 34, 28), 'golds', R=D)
    for i, a in enumerate(np.linspace(-1.25, 1.25, 7)):
        P = lambda e, r=1.: k(32.5 * r * np.sin(a) * np.cos(e), 9 + 35.5 * r * np.sin(e), 29.5 * r * np.cos(a) * np.cos(e)); b = P(1.02); d = D @ np.array([.50 * np.sin(a), 1, .25 * np.cos(a)]); d /= np.linalg.norm(d); u = np.cross(d, c.toward(1)); c.tube([P(.10), P(.45), P(.8), b], [2.2, 2.4, 2, 2.2], 'silvern'); fork_(c, b, b + d * 5, u, 2.1, 'silvern', 12 if i % 2 else 15)
    c.hull(k(0, 9, 0), drum(3.4, 38, 30), 'silvern', R=D); c.hull(k(0, 9.6, 0), drum(1.4, 39.4, 30), 'goldn', R=D); [c.blob(k(38.6 * np.sin(a), 10, 38.6 * np.cos(a)), 1.8, 'goldn') for a in np.linspace(-1.3, 1.3, 7)]
    c.hull(k(9, 46, 20), slab(9, 1.6, 5, .8), 'gunk', R=D @ rot('z', -18) @ rot('x', 40))                                                    # a mended dent, from the piano
    # the eyes sit below the brim, and they always look up
    h = lambda x, y: k(x, -5 + y, 28.6 - .012 * x * x); F = facing(c); e = p['eyes']
    for s in (-1, 1):
        q = h(8.4 * s, 2); m = lambda u, v, col, z=13: c.mark(q + F @ np.array([u, v, 1.]), col, z)
        if e in ('shut', 'glad'): [m(u, (2 - abs(u) * .55) * (1 if e == 'glad' else -1) + j, WHITE) for u in np.arange(-3.6, 3.7, .5) for j in (0, .5, 1)]
        else: r = 5 if e != 'wide' else 6; [m(u, v, WHITE) for u in np.arange(-r, r + .1, .5) for v in np.arange(-r, r + .1, .5) if np.hypot(u, v) <= r]; dy = 2.2 if e != 'fierce' else -.4; [m(u - 1.4, v + dy + p['look_'], INK, 15) for u in np.arange(-2, 2.1, .5) for v in np.arange(-2.2, 2.3, .5) if np.hypot(u, v) < 2.3]
    n = p['mouth']; [c.mark(h(x, -7 + .04 * x * x - y) + c.toward(1), WHITE, 12) for x in np.arange(-3 - n, 3.1 + n, .5) for y in np.arange(0, .8 + 3 * n, .5)]
    if p['sleep'] >= 0: sleepy(c, k(10, 66, 6), p['sleep'])
    return f.finish(MATS, k(-34, 12, 10), k(-20, 60, 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(tilt=-16, step=-.6, eyes='fierce'), dict(tilt=40, pos=(-16, 0, 0), step=1., eyes='fierce'), dict(duck=.8, eyes='wide', tilt=-4), dict(tilt=62, pos=(-22, 8, 0), eyes='fierce', mouth=1., step=1.2), dict(tilt=-18, duck=.4, eyes='shut'), (dict(tilt=4, eyes='glad', duck=.1), dict(tilt=-14, eyes='glad')), dict(duck=1., eyes='shut', tilt=6), lambda t: dict(tilt=-6 + 2.4 * s(t), look_=.4 * s(t)))
