"""Captain Flint: a piece of flint with a captain's helmet and tired eyes. Four children sleep in the guardroom.

helmet: True on his head, False under his arm, bare_ in the names of the moves. sparks: 0 to 1."""
from smallstuff import *

W, H, OX, OY = SIZE = (224, 190, 120, 12)
MATS = STOVE | {'flin': (R('1c2438', '38445c', '5c6c88', '94a4bc', 'd0dcec'), .7, .05), 'flil': (R('6c6c78', 'a4a4ac', 'd8d4d4', 'f8f4f0'), .4, .06), 'spark': (R('ffc040', 'fff0a0', 'ffffff'), .1, .0), 'helm': (R('5c3814', 'a4701c', 'e0b044', 'fce89c', 'fffce0'), 1.2, .03)}
REST = BASE | dict(lean=0, la=(-48, 46), ra=(42, 44), step=0., hop=0., helmet=True, sparks=0.)


def helm(c, o, n, k=1.):
    """A brass helmet with a comb and a plume of wood shavings, a cheek guard on each side."""
    v = lambda x, y, z=0.: o + n @ (np.array([x, y, z], float) * k); c.blob(v(0, 6), (23 * k, 19 * k, 20 * k), 'helm', R=n); c.hull(v(0, 2), drum(2.6 * k, 25 * k, 30), 'helm', R=n); c.hull(v(-12, 1, 6), slab(17 * k, 1.6 * k, 15 * k, 1), 'helm', R=n @ rot('z', 8)); c.blob(v(-6, 13, 17), (5 * k, 5.6 * k, 2.4 * k), 'whitew', R=n); c.blob(v(-6.4, 13, 19.4), (2.4 * k, 3 * k, 1.4 * k), 'headm', R=n)
    [c.tube([v(-13 + 5.4 * i, 23 - .5 * (i - 2.4) ** 2, 0), v(-9 + 6.4 * i, 34 - .9 * (i - 2.2) ** 2, 0), v(1 + 6.6 * i, 32 - 1.4 * (i - 1.6) ** 2, 0)], [3.6 * k, 3.4 * k, 1 * k], 'headm') for i in range(6)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .92, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(17 * s + 9 * p['step'] * s, 5 + p['hop'] * .7, 6); c.tube([k(15 * s, 24), b], [7, 6], 'navyw'); c.blob(b + T @ np.array([-4, 0, 2]), (12, 6, 8), 'inkn')
    # a stone that was broken, not carved: a few large faces, each tilted another way
    B = lambda x, y, z, a, b, d, m, tz, ty=0., r=5.: c.hull(k(x, y, z), slab(a, b * q, d, r), m, R=D @ rot('z', tz) @ rot('y', ty)); B(0, 48, 0, 27, 33, 19, 'flin', 0, 8); B(-9, 58, 4, 23, 24, 18, 'flin', 16, -16); B(9, 60, 1, 21, 26, 18, 'flin', -14, 22); B(1, 82, 1, 19, 17, 17, 'flin', 9, -6)
    B(19, 92, 1, 7, 9, 13, 'flil', -26, 18, 3); c.tube([k(26, 74, 14), k(15, 62, 20), k(20, 50, 19)], [1.1, 1.4, .8], 'flil')
    # belt, medal, shoulders
    c.hull(k(0, 30), drum(3, 30.4, 34), 'mustw', R=D); c.hull(k(-6, 30, 28), slab(6, 4.8, 1.6, 1), 'helm', R=D); c.tube([k(-22, 70, 17), k(-4, 48, 27), k(24, 34, 22)], [2.6], 'whitew'); [c.blob(k(-10 + 7 * i, 50 - 4 * i, 28), (2.8, 3, 1.4), 'headm' if i % 2 else 'helm', R=D) for i in range(2)]
    for s in (-1, 1): c.hull(k(28 * s, 68), drum(2.4, 9.4, 22), 'helm', R=D @ rot('z', -16 * s)); [c.tube([k((23 + 3.4 * i) * s, 66, 6), k((24 + 4 * i) * s, 59, 7)], [1.5, 1], 'helm') for i in range(4)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-3, 88) + n @ np.array([x, y, z], float); h = lambda x, y: v(-3 + x, y, 20 - .02 * x * x); e = p['eyes']; look(c, h, p, 0, -1, 3.4, 7.6, 1.2)
    # tired: heavy lids of stone, and a shadow under each eye
    for s in (-1, 1):
        if e in ('open', 'wide'): c.tube([h(7.6 * s - 5.4, 3 - (1 if s > 0 else 2)), h(7.6 * s + 5.4, 3 - (2 if s > 0 else 1))], [2.2], 'flin')
        if e == 'fierce': c.tube([h(2 * s, 3), h(13 * s, 7)], [2.4, 1.8], 'flil')
        [c.mark(h(7.6 * s + u, -7.4 - .8 * (1 - (u / 4.6) ** 2)), hexc('28304c'), 12) for u in np.arange(-4.6, 4.7, .5)]
    lips(c, h, p, -1, -13.4, 4., -.05 if e == 'open' else .04)
    if p['helmet']: helm(c, v(0, 14, 0), n @ rot('z', 5))
    H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0], a[1] + p['hop'], 24); ends(c, k(25 * s, 62, 4), b, 'navyw', (6.4, 6, 5.6), 'flin', 8.4); H_.append(b)
    if not p['helmet']: helm(c, H_[1] + T @ np.array([-3, -4, 9]), T @ rot('z', -16), .74)
    if p['sparks'] > 0:
        o = H_[0] + T @ np.array([-6, 4, 6])
        for a in np.linspace(20, 340, 9): u = T @ np.array([-np.cos(np.radians(a)), np.sin(np.radians(a)), 0]); w = T @ np.array([np.sin(np.radians(a)), np.cos(np.radians(a)), 0]); L = p['sparks'] * (1. if a % 80 < 41 else .7); c.tube([o + u * 6, o + u * 13 * L + w * 3, o + u * 15 * L - w * 2, o + u * 26 * L], [1.8, 1.6, 1.3, .5], 'spark')
    if p['sleep'] >= 0: sleepy(c, k(26, 116, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """helmet_off: he takes it off. talk, ladder: he holds the other end."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-7, la=(-30, 72), eyes='fierce', pos=(9, 0, 0)), dict(lean=12, la=(-74, 52), eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4, sparks=.8), dict(la=(-26, 116), ra=(26, 116), eyes='fierce', mouth=.7, sparks=.7), dict(lean=16, la=(-72, 34), ra=(-40, 40), eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., sparks=1.3), dict(lean=-9, eyes='shut', mouth=.3), (dict(la=(-20, 54), ra=(14, 54), eyes='shut'), dict(la=(-12, 58), ra=(8, 58), eyes='glad')), dict(lean=-4, squash=.86, eyes='shut', la=(-46, 16), ra=(42, 16)), lambda t: dict(nod=1.6 * s(t)))
    F |= {f'bare_{a}': [q | dict(helmet=False, ra=(44, 40)) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}
    F['talk'] = [P(mouth=.6, la=(-46, 56)), P()]; F['bare_talk'] = [P(mouth=.6, helmet=False, la=(-46, 56), ra=(44, 40)), P(helmet=False, ra=(44, 40))]; F['helmet_off'] = [P(la=(-26, 100), ra=(24, 100), eyes='shut'), P(helmet=False, la=(-20, 60), ra=(24, 60), eyes='shut'), P(helmet=False, ra=(44, 40))]; F['ladder'] = [P(helmet=False, la=(-34, 88), ra=(44, 40), eyes='glad')]; return F
