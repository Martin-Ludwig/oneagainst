"""Lunch Pail: a stack of tins with a handle, who holds on to his lid. Inside lies a whole sandwich."""
from smallstuff import *

W, H, OX, OY = SIZE = (190, 150, 100, 12)
MATS = STOVE | {'pail': (R('24405c', '40688c', '78a4c4', 'c0e0f0', 'ffffff'), .8, .03), 'paib': (R('8c4c18', 'cc8430', 'f4bc5c', 'fff0b8'), .6, .03), 'brea': (R('8c5828', 'cc9044', 'f4cc84', 'fff0c8'), .0, .06), 'chee': (R('c88820', 'f8c840', 'fff098'), .1, .03)}
REST = BASE | dict(lean=0, la=(-34, 42), ra=(18, 88), step=0., hop=0., lid=0., fly=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); L = p['lid']
    for s in (-1, 1): b = g(11 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(10 * s, 14), b], [3], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'mustw')
    for i, y in enumerate((22, 42, 62)): c.hull(k(0, y), drum(9.4, 23.4, 36, 22), 'pail', R=D); c.hull(k(0, y + 9.4), drum(1.8, 24.6, 36), 'paib', R=D)
    [c.tube([k(25 * s, 16, 3), k(26 * s, 74, 3)], [2], 'paib') for s in (-1, 1)]; c.hull(k(0, 74), drum(1.4, 21, 34), 'chee' if L > .3 else 'pail', R=D)
    if L > .3: c.hull(k(-4, 78, 4), slab(13, 4, 9, 1.6), 'brea', R=D @ rot('z', 10)); c.hull(k(-4, 79, 6), slab(13.6, 1.2, 9, .4), 'chee', R=D @ rot('z', 10))
    A = D @ rot('z', -26 * L); o = k(8 * L, 76 + 16 * L); c.hull(o + A @ np.array([0, 3, 0]), drum(3.4, 24, 36, 20), 'pail', R=A); c.hull(o + A @ np.array([0, 0, 0]), drum(1.4, 25, 36), 'paib', R=A); c.tube([o + A @ np.array([-8, 5, 0]), o + A @ np.array([-7, 13, 0]), o + A @ np.array([7, 13, 0]), o + A @ np.array([8, 5, 0])], [1.8], 'paib')
    h = lambda x, y: k(-5 + x, 50 + y, 23.6 - .024 * (x - 5) ** 2); look(c, h, p, 0, 1, 3.2, 7, .6); lips(c, h, p, 0, -8, 3.4); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 16 if s < 0 else 10); m = k(33 * s, 58, 8); c.tube([k(23 * s, 46, 4), m, b] if e[1] > 78 else [k(23 * s, 46, 4), b], [3, 2.8, 2.6], 'inkn'); c.blob(b, 5, 'whitew'); H_.append(b)
    if p['fly']: [c.blob(k(-34 - 12 * i, 78 - 4 * i * i, 10), (5 - i, 3.4, 4), 'brea') for i in range(3)]
    if p['sleep'] >= 0: sleepy(c, k(26, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """hugs: he holds his lid with both hands. opens: somebody may look."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-24, 66), eyes='fierce', pos=(8, 0, 0)), dict(lean=14, la=(-64, 40), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-20, 90), ra=(20, 90), hop=5., eyes='fierce', mouth=.7, lid=.6), dict(lean=15, hop=4., la=(-58, 30), ra=(24, 92), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., lid=1., fly=1.), dict(lean=-10, eyes='shut', la=(-18, 88)), (dict(la=(-16, 46), ra=(10, 46), eyes='shut'), dict(la=(-9, 50), ra=(4, 50), eyes='glad')), dict(lean=-7, squash=.84, eyes='shut', la=(-34, 12), ra=(30, 14)), lambda t: dict(nod=2 * s(t))); F['hugs'] = [REST | dict(la=(-18, 88), eyes=e) for e in ('wide', 'open')]; F['opens'] = [REST | dict(lid=t, la=(-34, 40), eyes='glad') for t in (.5, 1.)]; return F
