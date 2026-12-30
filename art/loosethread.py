"""Loose Thread: an endless thread with two eyes at its end. It has been looking for its own beginning for years."""
from smallstuff import *

W, H, OX, OY = SIZE = (200, 148, 100, 12)
MATS = STOVE | {'thr': (R('143c5c', '20688c', '3ca4bc', '84dcdc', 'd8fcf0'), .1, .05), 'thrd': (R('102c48', '184c6c', '2c7890'), .05, .05)}
REST = BASE | dict(lean=0, head=(-20, 78), wave=0., loop=1., gape=0., la=(-40, 60), ra=(30, 60))


def rope(c, P, r=4.2, mat='thr'):
    """A twisted thread: a tube, and a darker line that winds round it."""
    P = [np.array(q, float) for q in P]; c.tube(P, [r], mat); i = 0
    for a, b in zip(P[:-1], P[1:]):
        d = b - a; l = np.hypot(d[0], d[1])
        if l < .1: continue
        n = np.array([-d[1], d[0], 0]) / l
        for t in np.arange(0, 1, 5.4 / max(l, 5.4)): q = a + d * t; c.tube([q - n * r * .8 + np.array([0, 0, r * .7]), q + n * r * .8 + d / l * 3 + np.array([0, 0, r * .7])], [.7], mat + 'd')


def bend(A, n=9):
    """A smooth line through all points."""
    A = [np.array(a, float) for a in A]; A = [2 * A[0] - A[1], *A, 2 * A[-1] - A[-2]]; return [.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3) for a, b, d, e in zip(A, A[1:], A[2:], A[3:]) for t in np.linspace(0, 1, n, endpoint=False)] + [A[-2]]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; w = p['wave']; k = lambda x, y, z=0.: g(0, 0) + (D if y > 16 else T) @ np.array([x, y * q, z], float); hx_, hy = p['head']; l = p['loop']
    # it comes from somewhere on the right and never ends: three coils on the floor, a loop in the air, then the head
    S = [(78, 4, -14), (52, 4, -6), (24, 4, 12), (-14, 4, 16), (-32, 5, 2), (-14, 6, -14), (18, 7, -14), (34, 8, 0), (14, 9, 14), (-14, 10, 11), (-24, 12, -2), (-6, 15, -10), (14, 22, -4), (26 + 4 * w, 38, 0), (20 + 5 * w, 58, 2), (2, 66, 4), (-8, 54, 6), (4, 42 * l + 6, 8), (20, 52, 8), (16 + 3 * w, 76, 6), (hx_ + 10, hy + 7, 4), (hx_, hy, 4)]
    P = [k(*a) for a in S]; rope(c, bend(P, 6))
    m = k(hx_, hy, 4); n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: m + n @ np.array([x, y, z], float); c.blob(m, (13, 11.6, 11), 'thr', R=n); [c.tube([v(x, 10, 0), v(x * 1.6 - 1, 17 + 3 * (i % 2), 0), v(x * 2 - 3, 20 + 4 * (i % 2), 0)], [1.7, 1.3, .7], 'thr') for i, x in enumerate((-5, 0, 5))]
    h = lambda x, y: v(-3 + x, y, 11.4 - .04 * x * x - .03 * y * y); [c.blob(h(5.4 * s, 2) + n @ np.array([0, 0, -.6]), (4.4, 5, 1.8), 'whitew', R=n) for s in (-1, 1) if p['eyes'] not in ('shut', 'glad')]; pale_lids(c, h, p['eyes'], 5.4, 1.4, 3) if p['eyes'] in ('shut', 'glad') else look(c, h, p, 0, 2, 2.6, 5.4, .2); lips(c, h, p, 0, -5, 3)
    if p['gape']: [c.tube([v(-16, 8 - 6 * i, 6), v(-24 - 5 * p['gape'], 10 - 9 * i, 6)], [1], 'thr') for i in range(3)]
    if p['sleep'] >= 0: sleepy(c, v(22, 14, 4), p['sleep'])
    return f.finish(MATS, v(-10, -4), k(26, 38), h(0, 0))


def frames():
    """left and right: it goes both ways, it thinks."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(head=(10, 86), lean=-6, eyes='fierce', pos=(8, 0, 0)), dict(head=(-58, 62), eyes='fierce', pos=(-14, 0, 0), mouth=.5, gape=.6), dict(head=(-6, 112), eyes='fierce', mouth=.7, loop=1.3), dict(head=(-66, 34), eyes='shut', mouth=1., pos=(-16, 0, 0), gape=1.), dict(head=(8, 74), lean=-9, eyes='shut'), (dict(head=(-14, 82), eyes='shut'), dict(head=(-26, 82), eyes='glad')), dict(head=(-36, 22), squash=.62, eyes='shut'), lambda t: dict(wave=s(t), head=(-20 + 2 * s(t), 78 + 1.5 * s(t + .25)))); F['looks'] = [P(head=(-46, 80), nod=8), P(head=(-6, 88), nod=-4, eyes='wide')]; return F
