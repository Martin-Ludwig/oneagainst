"""The Sugar Coach: a sugar tin on four buttons, with a lid like a crown. The Countess looks out of the window, and somebody coughs below the lid.

gap: how far the lid has jumped up. turn: the wheels. The four paper clips that pull it are a figure of their own (coachclip)."""
from smallstuff import *

W, H, OX, OY = SIZE = (256, 206, 128, 12)
MATS = STOVE | {'china': (R('6c7cac', 'a8b8dc', 'dce8f8', 'ffffff'), .8, .02), 'chinb': (R('142454', '24449c', '4c78cc', '9cc0f0'), .8, .02), 'sug': (R('a8a8c8', 'dcdcf0', 'ffffff', 'ffffff'), .3, .12), 'velv': (R('2c1444', '502c70', '7c4ca0', 'b484cc'), .1, .05), 'gloom': (R('140c1c', '241828', '3c2c3c'), .0, .04)}
REST = BASE | dict(lean=0, la=(-20, 60), ra=(20, 60), hop=0., gap=0., turn=0., pour=0., key=0.)


def button(c, o, R_, r, a, m='mustw'):
    """A wheel: a button with four holes."""
    c.hull(o, drum(2.6, r, 30), m, R=R_ @ rot('x', 90)); c.tube([o + R_ @ np.array([(r - 1.6) * np.cos(b), (r - 1.6) * np.sin(b), 2.4]) for b in np.linspace(0, 6.283, 29)], [1.7], m); [c.blob(o + R_ @ np.array([.34 * r * np.cos(a + b), .34 * r * np.sin(a + b), 3]), (r * .12, r * .12, 1), 'gloom', R=R_) for b in np.arange(.785, 6.5, 1.571)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .82, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(6, p['hop']) + D @ np.array([x, y * q, z], float)
    [button(c, g(6 + x, 14 + p['hop'] * .4, -24), T, 14, p['turn'], 'plumw') for x in (-34, 38)]
    c.hull(k(0, 24), slab(56, 4, 26, 3), 'goldn', R=D); c.hull(k(0, 62), drum(36 * q, 50, 40, 46), 'china', R=D @ np.diag([1, 1, .66])); fr = lambda x, y, z=0.: k(x, y, .66 * np.sqrt(max(4, (47 + .05 * (y - 62) + z) ** 2 - x * x)))
    for y, r in ((30, 47.4), (95, 50.6)): c.tube([k(r * np.cos(a), y, .66 * r * np.sin(a)) for a in np.linspace(-.3, 3.44, 33)], [2.6], 'chinb')
    for x in (-34, 26, 40): [c.blob(fr(x + 4.6 * np.cos(a), 44 + 4.6 * np.sin(a), 1), (2.8, 2.8, 1), 'chinb', R=D) for a in np.arange(0, 6.2, 1.257)]; c.blob(fr(x, 44, 1.6), 2.2, 'mustw')
    # her window, a curtain on each side
    c.hull(fr(-8, 68, 1) - D @ np.array([0, 0, 1.4]), slab(22, 21 * q, 2.4, 4), 'goldn', R=D); c.hull(fr(-8, 68, 1) + D @ np.array([0, 0, .4]), slab(18.6, 17.6 * q, 2.4, 3), 'gloom', R=D)
    e = lambda x, y, z=0.: fr(-8, 68, 1) + D @ np.array([x, y, 5 + z], float); m = D @ rot('z', p['nod']); w = lambda x, y, z=0.: e(-1, -5) + m @ np.array([x, y, z], float)
    c.blob(e(0, -17), (13, 5, 4), 'whitew'); c.blob(w(0, 0), (11, 10.4, 7), 'skina', R=m); c.blob(w(2, 8, -1), (11, 6, 6), 'whitew', R=m); c.hull(w(2, 11, 1), drum(1.2, 9.4, 22), 'goldn', R=m); c.blob(w(2.6, 17, -1), (7, 5, 5), 'whitew', R=m); [c.tube([w(2 + 8.4 * np.cos(a), 11, 1 + 6 * np.sin(a)), w(2 + 9.4 * np.cos(a), 16, 1 + 6.6 * np.sin(a))], [1.2, .5], 'goldn') for a in (.3, 1.1, 2., 2.8)]
    h = lambda x, y: w(-3 + x, y, 7.4); look(c, h, p, 0, 0, 1.9, 4, 0.); lips(c, h, p, 0, -5, 1.9); [c.tube([e(19 * s, 17, 1), e(16 * s, 2, 2), e(18.6 * s, -16, 1)], [4, 3, 2.4], 'velv') for s in (-1, 1)]
    if p['key']: c.blob(e(-3, -15, 5), 2.6, 'goldn')
    # wheels in front, a step, a lamp
    [button(c, g(6 + x, 14 + p['hop'] * .4, 28), T, 15, p['turn']) for x in (-34, 38)]; c.tube([k(-56, 24, 20), k(-66, 30, 20), k(-66, 44, 20)], [2], 'goldn'); c.blob(k(-66, 50, 20), (5, 6.4, 5), 'flamem'); c.hull(k(-66, 57, 20), drum(1.4, 5, 16), 'goldn', R=D)
    # the lid
    G = p['gap']; L = D @ rot('z', -9 * G); l = lambda x, y, z=0.: k(0, 100 + 10 * G) + L @ np.array([x, y, z], float)
    if G: c.hull(k(0, 100), drum(5 * G, 46, 36), 'gloom', R=D @ np.diag([1, 1, .66])); [c.blob(fr(x, 102 + 2 * (i % 2), -2), (5.4, 4.6, 3), 'skinb' if i % 2 else 'skina') for i, x in enumerate((-28, -12, 4, 20))]; [c.blob(fr(x + dx, 103 + 2 * (i % 2), 1.4), 1.4, 'inkn') for i, x in enumerate((-28, -12, 4, 20)) for dx in (-2.4, 1.6)]
    c.hull(l(0, 2), drum(3, 53, 40), 'chinb', R=L @ np.diag([1, 1, .66])); c.blob(l(0, 4), (48, 15, 31), 'china', R=L); c.blob(l(0, 22), (7, 7, 7), 'goldn'); [c.tube([l(38 * np.cos(a), 11, 24 * np.sin(a)), l(41 * np.cos(a), 23, 26 * np.sin(a))], [3, 1], 'goldn') for a in (.2, .9, 1.57, 2.24, 2.94)]
    r = np.random.default_rng(5)
    for i in range(int(26 * p['pour'])): x = r.uniform(-50, 50); y = r.uniform(4, 96); c.hull(fr(x * .9, y, 6 + r.uniform(0, 8)), slab(1.5, 1.5, 1.5, .2), 'sug', R=rot('z', r.uniform(0, 90)))
    if p['pour']: [c.blob(g(6 + x, 1.4, 36), (a, 2.4, 6), 'sug') for x, a in ((-40, 12), (4, 17), (44, 11))]
    if p['sleep'] >= 0: sleepy(c, l(40, 30), p['sleep'])
    return f.finish(MATS, k(-60, 60), k(50, 60), h(0, 0))


def frames():
    """gap_*: below two thirds, the lid stands open and sugar runs out. stands: nobody pulls it. talk."""
    P = lambda **k: REST | k; F = acts(REST, dict(lean=-6, eyes='fierce', pos=(12, 0, 0), turn=-.5), dict(lean=5, eyes='fierce', pos=(-24, 0, 0), mouth=.6, turn=.8), dict(lean=-13, hop=4., eyes='fierce', mouth=.7, pos=(8, 0, 0)), dict(lean=8, hop=3., eyes='shut', mouth=1., pos=(-30, 0, 0), turn=1.4), dict(lean=-7, eyes='shut', mouth=.4), (dict(eyes='shut'), dict(eyes='glad')), dict(lean=-5, squash=.94, eyes='shut', gap=1., pour=1.), lambda t: dict(turn=1.571 * t, hop=.8 * abs(np.sin(6.283 * t))))
    F |= {f'gap_{a}': [q | dict(gap=.8, pour=.6) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}; F['stands'] = [P(gap=.8, pour=.8, eyes='wide', mouth=m) for m in (0., .8)]; F['locked'] = [P(eyes='open'), P(mouth=.7)]; F['talk'] = [P(mouth=.8), P()]; return F
