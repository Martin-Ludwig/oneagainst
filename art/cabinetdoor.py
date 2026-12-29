"""The Cabinet Door: a large glass door in a golden frame, with hinges for arms. She has a cousin who is a window, and she never stops talking about him."""
from nest import *

W, H, OX, OY = SIZE = (196, 178, 102, 12)
MATS = NEST | {'glassc': (R('3c5c94', '5c8cbc', '94c4dc', 'd0f0f4', 'ffffff'), .5, .02), 'shinec': (R('f0fcff', 'ffffff'), 0, 0)}
REST = BASE | dict(lean=0, la=(-48, 60), ra=(48, 58), step=0., open=0., turn_=0.)


def hinge_(c, a, b, T):
    """An arm: two plates and a pin between them, a hand at the end."""
    m = lerp(a, b, .5) + T @ np.array([0, -8, 5]); d = facing(c)
    for u, w in ((a, m), (m, b)):
        v = w - u; L = np.linalg.norm(v) + 1e-6; e = v / L; n = np.cross(d[:, 2], e); n /= np.linalg.norm(n) + 1e-6; c.hull(lerp(u, w, .5), slab(L / 2, 5, 1.8, .8), 'goldn', R=np.stack([e, n, np.cross(e, n)], 1)); c.blob(lerp(u, w, .5) + d[:, 2] * 2.4, 1.5, 'inkn')
    c.blob(m, 5.4, 'golds'); c.blob(b, (6.4, 6, 6), 'papern')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); st = p['step']; D = T @ rot('z', p['lean']); k0 = lambda x, y, z=0.: g(0, 8) + D @ np.array([x, y * p['squash'], z], float); B = D @ rot('y', 66 * p['open']); k = lambda x, y, z=0.: k0(32, 0) + B @ np.array([x - 32, y * p['squash'], z], float)
    for s in (-1, 1): b = g(18 * s + 7 * st * s, 3 + 5 * max(0, st * s), 4); c.blob(b + T @ np.array([-3, 0, 2]), (10, 4.4, 7), 'inkn')
    c.hull(k(0, 66), slab(29, 56, 1.8, .4), 'glassc', R=B)
    for s in (-1, 1): c.hull(k(31 * s, 66), slab(5, 64, 5, 1.4), 'goldn', R=B)
    for y in (5, 127): c.hull(k(0, y), slab(36, 5, 5.4, 1.4), 'goldn', R=B)
    [c.blob(k(33 * s, y, 3), (6.4, 6.4, 5), 'golds', R=B) for s in (-1, 1) for y in (5, 127)]; c.blob(k(0, 137), (15, 9, 5), 'goldn', R=B); [c.tube([k(12 * s, 134, 2), k(22 * s, 141, 2), k(28 * s, 134, 2)], [3.4, 2.6, 1.6], 'goldn') for s in (-1, 1)]; c.blob(k(0, 138, 5), 4, 'gem')
    for x, y, w in ((-15, 96, 3.4), (-4, 100, 1.4), (14, 24, 2.4)): c.tube([k(x - 8, y - 14, 2.8), k(x + 8, y + 12, 2.8)], [w], 'shinec')
    c.hull(k(-30, 62, 5), slab(3, 7.4, 1.6, 1), 'silvern', R=B); c.blob(k(-30, 64, 7), 1.6, 'inkn')
    h = lambda x, y: k(-1 + x, 70 + y, 3.4); look(c, h, p, 0, 3, 3.6, 13.4, .2); lips(c, h, p, 0, -9, 3.4); [c.tube([h(6.7 * s - 4, 11), h(6.7 * s + 4, 11.6)], [1.4], 'goldn') for s in (-1, 1)]
    A, B_ = g(*p['la'], 18), g(*p['ra'], 10); hinge_(c, k(-34, 84, 3), A, T); hinge_(c, k(34, 84, 3), B_, T)
    if p['sleep'] >= 0: sleepy(c, k0(44, 130, 4), p['sleep'])
    return f.finish(MATS, A, B_, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-38, 98), lean=-6, eyes='fierce', pos=(8, 0, 0)), dict(la=(-80, 68), lean=9, eyes='fierce', pos=(-14, 0, 0), step=1.), dict(la=(-58, 124), ra=(60, 122), lean=-6, eyes='fierce', mouth=.7), dict(la=(-80, 52), ra=(34, 100), lean=13, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1.), dict(lean=-9, eyes='shut', open=.15), (dict(la=(-20, 72), ra=(22, 72), eyes='shut'), dict(la=(-10, 78), ra=(12, 78), eyes='glad')), dict(lean=-6, squash=.92, eyes='shut', la=(-46, 26), ra=(46, 24), open=.2), lambda t: dict(lean=.9 * s(t)))
    F['opens'] = [REST | dict(open=q, eyes='wide') for q in (.25, .5, .7)]; F['stands'] = [REST | dict(open=.7, eyes='glad')]; return F
