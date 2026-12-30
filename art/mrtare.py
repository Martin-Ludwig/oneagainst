"""Mr. Tare: a heron with a hat and a scale. He weighs things, she decides. He reads a number out before he thinks about it.

pan: how far the scale tips to the left (-1 to 1). notes: he writes a number down. bare: he has taken his hat off."""
from nest import *

W, H, OX, OY = SIZE = (212, 220, 104, 12)
MATS = NEST
REST = BASE | dict(lean=0, tilt=0., pan=0., la=(-34, 116), lb=(24, 84), step=0., bare=0., notes=0., bow=0., hatoff=0., scale=1.)


def scale_(c, o, D, t, k=1., load=None):
    """A balance: a post, a beam and two pans on three threads each."""
    q = lambda x, y, z=0.: o + D @ (np.array([x, y, z], float) * k); a = np.radians(16 * t); L = [q(-27 * np.cos(a), -27 * np.sin(a)), q(27 * np.cos(a), 27 * np.sin(a))]
    c.tube([L[0], q(0, 1.6), L[1]], [1.5 * k, 2.3 * k, 1.5 * k], 'goldn'); c.tube([q(0, 0), q(0, 9)], [1.7 * k, 1.2 * k], 'goldn'); c.blob(q(0, 11), 2.6 * k, 'goldn')
    for e in L:
        P = [e + D @ (np.array([12.4 * np.cos(v), -27, 9 * np.sin(v)]) * k) for v in (.5, 2.6, 4.7)]; [c.tube([e, w], [.55], 'golds') for w in P]; w = e + D @ (np.array([0, -28.6, 0]) * k); c.hull(w, drum(1.2 * k, 14 * k, 24), 'goldn', R=D); c.blob(w + D @ (np.array([0, -2, 0]) * k), (9 * k, 2.8 * k, 9 * k), 'goldn', new=False)
    return L


def draw(p):
    f, c, T, g = stand(p, SIZE, p.get('big', 1.), tip=-14); st = p['step']; B = T @ rot('z', 40 * p['bow'] + p['tilt']); w0 = g(4, 74); b = lambda x, y, z=0.: w0 + B @ np.array([x, y - 74, z], float)
    for s in (-1, 1): kn = g(5 * s + 13, 42, 4 * s); a = g(5 * s + 7 + 13 * st * s, 4 + 6 * max(0, st * s), 5 * s); c.tube([b(8 + 3 * s, 66, 4 * s), kn, a], [3, 2.6, 2.1], 'billn'); [c.tube([a, a + T @ np.array([-13 + 2 * abs(z), -2.6, z * 5.])], [1.9, 1], 'billn', new=z == -1) for z in (-1, 0, 1)]
    # a body like a drop, wings folded like the tails of a coat, a waistcoat with a chain
    c.tube([b(22, 60, -4), b(36, 48, -6), b(44, 40, -6)], [10, 7, 2], 'heronk'); c.tube([b(16, 66), b(5, 84), b(-1, 104), b(-3, 116)], [17, 18.6, 12, 7.4], 'heronb'); c.tube([b(5, 70, 7), b(-3, 86, 8.4), b(-5, 104, 5)], [13, 13, 8.6], 'flannel', new=True); c.tube([b(-4, 106, 8), b(-7, 88, 19), b(-3, 72, 18)], [2.4, 1.4, 1.2], 'flannell'); [c.blob(b(-7 + .04 * (y - 88) ** 2 * .3, y, 21.6 - .02 * (y - 86) ** 2), 1.5, 'goldn') for y in (98, 90, 82, 74)]
    c.tube([b(-5, 84, 21), b(2, 78, 22), b(9, 82, 19)], [.8], 'goldn')
    # a neck like the letter that a swan would write, white in front, with short dark strokes
    N = bezier([b(-2, 112), b(18, 128), b(16, 148), b(-5, 156 - 8 * p['nod'] * .1)], 14); c.tube(N, [8.4, 6.4, 6, 6.8], 'heronw'); [c.mark(N[i] + facing(c) @ np.array([-2 + .8 * v, .6 * v, 7]), hexc('303c64'), 8) for i in (2, 4, 6, 8) for v in np.arange(-2, 2, .4)]
    c.hull(b(-3, 113, 1), drum(3, 9.6, 20), 'creamw', R=B); [c.hull(b(-7 + 6 * s, 112, 9), slab(4.6, 3, 1.6, .8), 'heronk', R=B @ rot('z', 14 * s)) for s in (-1, 1)]
    o = b(-10, 160, 1); D = B @ rot('z', p['nod']); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); n = p['mouth']
    c.tube([k(8, 4, -2), k(24, 7, -4), k(38, 0, -5)], [3.4, 2.6, .6], 'heronk'); c.blob(k(0, 0), (14, 11, 10.4), 'heronw', R=D); c.tube([k(-7, 5.6, 5), k(4, 7.6, 7), k(14, 5, 2)], [3, 4, 2.4], 'heronk'); c.tube([k(-10, 0), k(-26, -3 + n), k(-46, -9 + n)], [5.4, 3.6, .8], 'billn'); c.tube([k(-10, -4), k(-25, -7 - 3 * n), k(-42, -11 - 7 * n)], [3.6, 2.4, .7], 'billn')
    h = lambda x, y: k(-3 + x, 1.6 + y, 10.4); F = facing(c); e = p['eyes']; q = h(-1, 0)
    if e in ('shut', 'glad'): [c.mark(q + F @ np.array([u, (1.4 - abs(u) * .6) * (1 if e == 'glad' else -1) + j, 0.]), INK, 12) for u in np.arange(-3, 3.1, .5) for j in (0, .5)]
    else: r = 3.6 if e != 'wide' else 4.6; [c.mark(q + F @ np.array([u, v, 0.]), hexc('fcf0c0'), 11) for u in np.arange(-r, r + .1, .4) for v in np.arange(-r, r + .1, .4) if np.hypot(u, v) <= r and (e != 'fierce' or v < 1 - .4 * u)]; [c.mark(q + F @ np.array([u - 1, v, 0.]), INK, 13) for u in np.arange(-1.6, 1.7, .4) for v in np.arange(-1.8, 1.9, .4)]
    def hat(at, A): c.hull(at(0, 0), drum(1.5, 17.4, 28), 'heronk', R=A); c.hull(at(0, 3.4), drum(2.4, 11.6, 24), 'goldn', R=A); c.hull(at(0, 11), drum(6.4, 11.4, 24, 9.6), 'heronk', R=A); c.blob(at(0, 17), (9.4, 3, 9.4), 'heronk', R=A, new=False)
    H_ = []
    for s, (x, y), z in ((-1, p['la'], 22), (1, p['lb'], 17)):
        a = b(8 * s, 104, 8 + 3 * s); e = b(x, y, z); m = lerp(a, e, .5) + T @ np.array([8 * s, -13, 3]); c.tube(bezier([a, m, m, e], 10), [7.4, 6.4, 4], 'heronb'); d = e - m; d /= np.linalg.norm(d); [c.tube([e, e + d * 9 + F @ np.array([v * 1.6, v, 0])], [2.6, .8], 'heronk') for v in (-2, 0, 2)]; H_.append(e)
    if p['scale']: scale_(c, H_[0] + T @ np.array([-3, 8, 5]), T, p['pan'], .86)
    if p['notes']: q = H_[1] + T @ np.array([-2, 8, 8]); L = T @ rot('z', -8); c.hull(q, slab(9, 12, .9, .5), 'papern', R=L); [c.mark(q + L @ np.array([x, y, 1.3]), hexc('34406c'), 5) for y in (7, 3, -1) for x in np.arange(-6, 5, .4)]; [c.mark(q + L @ np.array([x, -6 + .3 * x, 1.4]), hexc('b0587c'), 6) for x in np.arange(-6, 6, .4)]
    if p['bare']: hat(lambda x, y: H_[1] + T @ (np.array([x, y - 4, 9.])), T)
    else: A = D @ rot('z', 9); hat(lambda x, y: k(2, 10.4) + A @ np.array([x, y, 0.]), A)
    if p['sleep'] >= 0: sleepy(c, k(12, 32, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], k(0, 0, 12))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-16, 136), lean=-6, eyes='fierce', pan=-.6), dict(la=(-52, 102), lean=9, pos=(-10, 0, 0), step=1., eyes='fierce', pan=1.), dict(la=(-20, 146), lb=(30, 112), lean=-8, eyes='wide', pan=.4), dict(la=(-54, 88), lean=14, pos=(-16, 0, 0), step=1., eyes='fierce', mouth=1., pan=-1.), dict(lean=-11, eyes='shut', la=(-40, 124), pan=1.), (dict(la=(-30, 112), pan=.2), dict(la=(-34, 118), pan=-.2, eyes='glad')), dict(bow=.9, eyes='shut', squash=.95, la=(-22, 88)), lambda t: dict(pan=.3 * s(t), nod=2 * s(t)))
    F['weighs'] = [REST | dict(pan=v, eyes=e, nod=8) for v, e in ((-.9, 'open'), (.5, 'open'), (0., 'shut'))]; F['reads'] = [REST | dict(notes=1., mouth=.7 * (i % 2), lb=(12, 106), nod=6) for i in range(2)]; F['bows'] = [REST | dict(bow=.5, eyes='shut'), REST | dict(bow=1.1, eyes='shut')]; F['bare'] = [REST | dict(bare=1., lb=(10, 92), eyes='open'), REST | dict(bare=1., lb=(10, 92), eyes='shut', nod=10)]; return F
