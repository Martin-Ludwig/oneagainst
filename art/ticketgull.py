"""Ticket Gull: a gull with a peaked cap and a pair of ticket pliers. She tears up everything, and sometimes it is a ticket.

big: the loudest one of them, loudestgull.py. beak: how far it is open, 0 to 1."""
from smallstuff import *

W, H, OX, OY = SIZE = (210, 158, 112, 12)
MATS = STOVE | {'gull': (R('8c98b8', 'c8d0e4', 'f4f8ff', 'ffffff'), .1, .05), 'wing': (R('3c4868', '64749c', '94a8c8', 'c8d8f0'), .1, .05), 'tipw': (R('10142c', '242c4c', '485478'), .1, .03), 'bill': (R('a8581c', 'e8982c', 'fccc50', 'fff0a0'), .4, .02), 'capn': (R('142c54', '24487c', '4470ac', '88b0dc'), .1, .05), 'tick': (R('b89864', 'ecd090', 'fff4c8'), .0, .02)}
REST = BASE | dict(lean=0, la=(-38, 36), ra=(36, 36), step=0., hop=0., beak=0., puff=0., pliers=1., ticket=0., bits=0)


def paint(p, size, S=1., big=False):
    f, c, T, g = stand(p, size, S, tip=-14); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(4, p['hop']) + D @ np.array([x, y * q, z], float); u = 1 + .12 * p['puff']
    for s in (-1, 1): b = g(4 + 8 * s + 8 * p['step'] * s, 2.6 + p['hop'] * .7, 5); c.tube([k(6 * s, 18), b], [2.2], 'bill'); [c.tube([b, b + T @ np.array([-8 + 1.5 * i, -1, 6 - 6 * i])], [1.8, 1.2], 'bill') for i in range(3)]
    c.tube([k(8, 24), k(22, 28), k(32, 33)], [11, 7, 2], 'gull'); c.blob(k(0, 32), (19 * u, 21 * u, 17 * u), 'gull', R=D @ rot('z', -14)); c.tube([k(-3, 42), k(-5, 60)], [12 * u, 10], 'gull', new=False)
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-6, 68) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (14, 13, 13), 'gull', R=n, new=False)
    h = lambda x, y: v(-3 + x, y, 12.6 - .04 * x * x); look(c, h, p, 0, 2, 3, 6.4, 0.); p['eyes'] in ('open', 'fierce') and [c.tube([h(2.6 * s, 6), h(10 * s, 7.4)], [1.3, .8], 'wing') for s in (-1, 1)]; m = p['beak']
    c.tube([v(-9, -2, 9), v(-20, -3 + 3 * m, 12), v(-25, -7 + 4 * m, 12)], [4.4, 3.4, 1], 'bill'); m > .1 and c.tube([v(-9, -5, 9), v(-18, -8 - 9 * m, 12)], [3.4, 1.2], 'bill')
    K = .72 if big else 1.; A = n @ rot('z', 10); w = lambda x, y, z=0.: v(1, 11) + A @ (np.array([x, y, z], float) * K); c.hull(w(0, 1), drum(3, 13.4 * K, 26), 'capn', R=A); c.hull(w(0, 6), drum(3.4 * K, 15.4 * K, 26, 13.6 * K), 'capn', R=A); c.hull(w(-13, -1, 5), slab(7 * K, 1.2, 9 * K, .6), 'inkn', R=A); c.blob(w(-13, 5, 7), 2.6 * K, 'goldn')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])):
        b = g(e[0], e[1] + p['hop'], 16 if s < 0 else 4); r0 = k(15 * s, 42, 6); mid = lerp(r0, b, .5) + T @ np.array([0, 4 if e[1] > 56 else -3, 3]); c.tube([r0, mid, b], [5, 7, 4], 'wing'); [c.tube([lerp(mid, b, .5 + .25 * i), b + T @ np.array([s * (9 - 2 * i), -4 - 4 * i, 0])], [3.4, 1.2], 'tipw' if i == 0 else 'wing') for i in range(3)]; H_.append(b)
    if p['pliers']: b = H_[0]; [c.tube([b + T @ np.array([3, 2 - 4 * s, 7]), b + T @ np.array([-6, 0, 8]), b + T @ np.array([-15, 3.4 * s, 8])], [1.7, 2, 1.6], 'tinm') for s in (-1, 1)]; c.blob(b + T @ np.array([-6, 0, 9.4]), 1.8, 'goldn')
    if p['ticket']: b = H_[1]; c.hull(b + T @ np.array([4, 8, 6]), slab(7.4, 4.6, .8, .2), 'tick', R=T @ rot('z', 16))
    [c.hull(g(-38 - 12 * i, 48 + 13 * (i % 3) - 4 * i, 16), slab(4, 3, .7, .2), 'tick', R=T @ rot('z', 40 * i)) for i in range(round(p['bits']))]
    if p['sleep'] >= 0: sleepy(c, v(18, 20, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def draw(p): return paint(p, SIZE)


def moves(rest, k=1.):
    s = lambda t: np.sin(6.283 * t); return acts(rest, dict(lean=-8, la=(-24, 58), ra=(40, 60), eyes='fierce', pos=(8, 0, 0), puff=1.), dict(lean=14, la=(-60, 40), eyes='fierce', pos=(-14, 0, 0), step=1., beak=.6), dict(la=(-46, 82), ra=(46, 82), hop=6., eyes='fierce', beak=1., puff=1.), dict(lean=15, hop=5., la=(-58, 30), ra=(44, 72), eyes='shut', beak=1., pos=(-16, 0, 0), step=1., bits=4), dict(lean=-11, eyes='shut', beak=.5), (dict(la=(-18, 40), ra=(12, 40), eyes='shut', pliers=0.), dict(la=(-10, 44), ra=(6, 44), eyes='glad', pliers=0.)), dict(lean=-6, squash=.78, eyes='shut', la=(-34, 12), ra=(38, 12), nod=8), lambda t: dict(nod=2 * s(t)))


def frames():
    """asks: tickets, please. bread: she has got one."""
    F = moves(REST); F['asks'] = [REST | dict(beak=b, la=(-44, 44), pliers=1.) for b in (.5, .1)]; F['bread'] = [REST | dict(ticket=1., eyes='glad', ra=(34, 52))]; return F
