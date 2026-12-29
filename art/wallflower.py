"""The Wallflower: a large flower that has stood at the wall for nine balls. Its roots wear dancing shoes, just in case."""
from nest import *

W, H, OX, OY = SIZE = (216, 194, 112, 12)
MATS = NEST | {'petal': (R('4c3480', '7c5cb8', 'ac90dc', 'd8c8f4', 'fcf8ff'), .12, .05), 'petalb': (R('3c2868', '64489c', '9070c4', 'bca4e4'), .1, .05), 'heart': (R('8c5c14', 'd09c28', 'f8d050', 'fff0a0'), .1, .10), 'stem': (R('1c4438', '2c6c4c', '549c60', '94cc7c', 'd4f0ac'), .2, .04), 'shoe_': (R('1c4c64', '2c7c94', '5cb4bc', 'b0e8e0', 'f4ffff'), .8, .02)}
REST = BASE | dict(lean=0, turn=0., la=(-26, 52), ra=(24, 48), step=0., droop=0., bloom=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); t = p['turn']
    # roots, each in a shoe
    for i, (x, z) in enumerate(((-22, 12), (0, 17), (21, 11), (13, -12), (-12, -12))): v = st * (-1) ** i; b = g(x + 9 * v, 4 + 6 * max(0, v), z); c.tube([k(x * .1, 34, z * .2), k(x * .7, 24, z * .7), b + (0, 6, 0)], [5, 3.6, 2.6], 'stem'); c.blob(b + T @ np.array([-4, 0, 1]), (8.6, 3.8, 5.2), 'shoe_'); c.hull(b + T @ np.array([3, -2, 0]), slab(1.4, 2.6, 1.6), 'shoe_', R=T); c.blob(b + T @ np.array([-6, 3.4, 3]), 1.8, 'goldn')
    top = k(4 - 12 * p['droop'], 95 - 14 * p['droop'], 0); S = bezier([k(0, 26), k(8, 48), k(1, 70), top], 14); c.tube(S, [8, 6.4, 5.4, 5], 'stem')
    # a sash of leaves, and two leaves for arms
    [c.blob(k(5 + 9 * np.sin(a), 44, 9 * np.cos(a)), (6, 11, 3.4), 'stem', R=D @ rot('y', np.degrees(a)) @ rot('x', 26)) for a in np.linspace(0, 6.283, 9)[:-1]]
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])):
        a, b = k(3 + 3 * s, 58, 2), g(*e, 14 if s < 0 else 8); m = lerp(a, b, .5) + np.array([7 * s, -9, 4]); q = bezier([a, m, b], 10); c.tube(q, [3, 5.6, 8.4, 6.4, 1.4], 'stem'); c.tube([q[2], q[5], q[9]], [1], 'heart', new=False); H_.append(b)
    # the head: two rings of petals, a heart, a face. turned to the wall it shows only its green back
    F = facing(c) @ rot('y', 0); n = F @ rot('z', p['nod'] + 5); w = lambda x, y, z=0.: top + T @ np.array([0, 14, 6]) + n @ np.array([x, y, z], float); B = p['bloom']
    for r, L, w_, m, off, z in ((29, 21, 12, 'petalb', .32, -5), (25, 19, 11.4, 'petal', 0, 0)):
        for i in range(9): a = 6.283 * i / 9 + off; Q = n @ rot('z', np.degrees(a)); c.blob(w(r * B * np.cos(a), r * B * np.sin(a), z), (L * (.5 + .5 * B), w_, 4.2), m, R=Q)
    if t < .5:
        c.blob(w(0, 0, 3), (20, 19, 8), 'heart', R=n); [c.blob(w(18 * np.cos(a), 17 * np.sin(a), 7), 2.4, 'goldn') for a in np.linspace(0, 6.283, 17)[:-1]]
        h = lambda x, y: w(-1 + x, 1 + y, 11.4 - .012 * (x * x + y * y)); look(c, h, p, 0, 2, 2.6, 7.4, .8); lips(c, h, p, 0, -8, 4., -.05); [c.blob(h(12 * s, -4), (3, 2, 1.4), 'blush', R=n) for s in (-1, 1)]; face = h(0, 0)
    else:
        c.blob(w(0, 0, 4), (13, 13, 7), 'stem', R=n); [c.blob(w(15 * np.cos(a), 15 * np.sin(a), 3.6), (9, 4.4, 2.6), 'stem', R=n @ rot('z', np.degrees(a))) for a in np.linspace(0, 6.283, 7)[:-1]]; face = w(0, 0, 9)
    if p['sleep'] >= 0: sleepy(c, w(26, 34, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], face)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(10, 74), ra=(26, 58), lean=-7, eyes='fierce', pos=(8, 0, 0)), dict(la=(-60, 44), ra=(26, 36), lean=11, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(la=(-30, 114), ra=(42, 110), lean=-7, eyes='fierce', bloom=1.12, mouth=.4), dict(la=(-68, 30), ra=(-44, 36), lean=17, eyes='shut', mouth=1.2, pos=(-26, 0, 0), step=1., nod=8), dict(lean=-10, eyes='shut', bloom=.86, la=(-20, 32)), (dict(la=(-16, 62), ra=(-6, 60), eyes='glad'), dict(la=(-30, 64), ra=(10, 62), eyes='glad', mouth=.5)), dict(droop=1., bloom=.72, la=(-18, 30), ra=(22, 30), eyes='shut', squash=.9), lambda t: dict(lean=1.6 * s(t), nod=2 * s(t + .2)))
    F['turned'] = [REST | dict(turn=1., la=(-8, 48), ra=(8, 46), nod=q) for q in (0, 3)]; F['dances'] = [REST | dict(step=q, lean=7 * q, eyes='glad', la=(-34, 76 + 12 * q), ra=(34, 76 - 12 * q), mouth=.5) for q in (-1., 0., 1., 0.)]; return F
