"""The Plug: heavy, black, and about to leave. He has sat on the drain for eleven years, and his suitcase is packed.

up: 0 he sits on the drain, 1 he stands beside it with the suitcase in his hand."""
from smallstuff import *

W, H, OX, OY = SIZE = (244, 200, 126, 12)
MATS = STOVE | {'rub': (R('0c0c18', '1c1e30', '343850', '5c6484', '9ca8c8'), .5, .03), 'casel': (R('4c2814', '8c5428', 'c08444', 'e8b878', 'fce4b8'), .15, .06), 'wat': (R('3c64a4', '6ca0d4', 'b0dcf4', 'f0fcff'), 1., .02)}
REST = BASE | dict(lean=0, la=(-54, 32), ra=(56, 26), step=0., up=0., chain=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .92, tip=-8); D = T @ rot('z', p['lean']); u = p['up']; Q = p['squash']; y0 = 8 + 34 * u; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, (y0 + y) * Q, z], float); st = p['step']
    if u < .5: c.hull(g(0, 0) + np.array([0, 1.4, 0]), drum(1.6, 56, 36), 'tinm'); c.hull(g(0, 0) + np.array([0, 3, 0]), drum(.8, 48, 36), 'wat')
    for s in (-1, 1):
        b = g((18 + 6 * st) * s if u > .3 else 26 * s, 4 if u > .3 else 6, 6 if u > .3 else 40)
        c.tube([k(16 * s, 6, 0 if u > .3 else 26), b], [6.4], 'rub'); c.blob(b + T @ np.array([-3, 0, 2]), (10.4, 5.4, 8), 'navyw' if u > .3 else 'navyw')
    c.hull(k(0, 26), drum(26, 34, 32, 44), 'rub', R=D); c.hull(k(0, 55), drum(5, 48, 34, 47), 'rub', R=D); c.hull(k(0, 61), drum(1.6, 44, 34, 42), 'rub', R=D); c.hull(k(0, 7), drum(1.4, 36, 32), 'inkn', R=D)
    c.hull(k(0, 65), drum(3, 9, 22, 7), 'tinm', R=D); R_ = lambda a: k(11 * np.cos(a), 77 + 11 * np.sin(a)); c.tube([R_(a) for a in np.linspace(0, 6.283, 21)], [2.8], 'tinm')
    n = 13; P_ = [np.array([10 + 5.6 * i, 82 - 1.2 * i - .30 * i * i * (1.2 + .3 * p['chain']), -6 + 2 * i], float) for i in range(n)]
    for i, q in enumerate(P_):
        v = k(q[0] + 2 * p['chain'], max(q[1], 3 - y0), q[2]); c.tube([v + T @ rot('z', -38) @ np.array([3.6 * np.cos(a), 2.4 * np.sin(a) * (i % 2), 2.4 * np.sin(a) * (1 - i % 2)]) for a in np.linspace(0, 6.283, 11)], [1.3], 'tinm')
    h = lambda x, y: k(-6 + x, 34 + y, np.sqrt(max(0, (41 + (y + 6) * .19) ** 2 - (x - 6) ** 2)) + .6); p['eyes'] in ('shut', 'glad') or [c.blob(h(5.8 * s, 3) - D @ np.array([0, 0, 1.4]), (5.2, 6, 1.8), 'whitew', R=D) for s in (-1, 1)]; look(c, h, p, 0, 3, 3.2, 11.6, .9)
    [c.tube([h(17 * s, 10.6 - (s > 0)), h(11.6 * s, 12.4), h(6 * s, 9.8)], [1.6, 2.2, 1.6], 'tinm') for s in (-1, 1)]; m = p['mouth']; [c.mark(h(x, -9.4 - .02 * x * x - v), 3 if m < .2 else INK, 12) for x in np.arange(-8, 8.1, .5) for v in np.arange(0, 1.2 + 6 * m * max(0, 1 - (x / 8) ** 2), .5)]; [c.tube([h(1.2 * s, -4), h(7 * s, -6.6), h(12.6 * s, -4 + s)], [2.6, 2.4, .7], 'tinm') for s in (-1, 1)]
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + 22 * u, 24); ends(c, k(39 * s, 32, 8), b, 'rub', (5.6, 5, 4.8), 'tinm', 7); H_.append(b)
    b = H_[1] if u > .3 else g(74, 32, -6); q = lambda x, y, z=0.: b + T @ np.array([x, y, z], float); c.hull(q(2, -20), slab(18, 13, 7, 2.4), 'casel', R=T); [c.hull(q(2 + 10 * s, -20), slab(1.6, 13.4, 7.6, .5), 'goldn', R=T) for s in (-1, 1)]; c.tube([q(-5, -7), q(-4, -1), q(8, -1), q(9, -7)], [1.7], 'casel')
    if p['sleep'] >= 0: sleepy(c, k(40, 88, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """sits is the idle one. rises: he gets up. stands: with the suitcase, and the sea runs out. drops: two costly blows make him sit down."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-32, 62), lean=-6, eyes='fierce', pos=(6, 0, 0)), dict(la=(-88, 40), lean=8, eyes='fierce', pos=(-10, 0, 0), mouth=.4), dict(la=(-60, 104), ra=(62, 100), eyes='fierce', mouth=.8, chain=1.), dict(la=(-88, 20), ra=(44, 60), lean=11, eyes='shut', mouth=1.1, pos=(-12, 0, 0)), dict(lean=-7, eyes='shut'), (dict(la=(-24, 44), ra=(20, 44), eyes='shut'), dict(la=(-16, 48), ra=(12, 48), eyes='glad')), dict(lean=-3, squash=.82, eyes='shut', la=(-62, 12), ra=(60, 12)), lambda t: dict(chain=.6 * s(t)))
    F['rises'] = [P(up=a, eyes='shut' if a < 1 else 'open', lean=l) for a, l in ((.2, 5), (.5, 4), (.8, 2), (1., 0))]; F['stands'] = [P(up=1., chain=c_, step=.2) for c_ in (0., .6, 0., -.6)]; F['stands_wind'] = [P(up=1., la=(-34, 72), lean=-6, eyes='fierce')] * 2; F['stands_slash'] = [P(up=1., la=(-88, 40), lean=9, eyes='fierce', step=1., mouth=.4, pos=(-10, 0, 0)), P(up=1., la=(-80, 34), lean=7, eyes='fierce', step=1.), P(up=1.)]; F['stands_hurt'] = [P(up=1., lean=-9, eyes='shut'), P(up=1., lean=-4, eyes='shut')]; F['drops'] = [P(up=.6, eyes='wide', mouth=.6), P(up=.1, eyes='shut', squash=.88), P(eyes='shut', mouth=.4)]; F['talk'] = [P(mouth=.7), P()]; return F
