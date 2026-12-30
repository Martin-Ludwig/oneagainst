"""Match Guard: a match in uniform. It can only get angry once, so it waits for the right moment.

lit: how much its head burns, 0 to 1. burnt: afterwards it is black, and glad that it is over."""
from smallstuff import *

W, H, OX, OY = SIZE = (172, 180, 96, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-26, 42), ra=(24, 40), step=0., hop=0., lit=0., burnt=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(9 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 5); c.tube([k(6 * s, 20), b], [3.4], 'navyw'); c.blob(b + T @ np.array([-3, 0, 1]), (7.4, 4, 5), 'inkn')
    # a square stick in a coat with a belt and two rows of buttons
    c.hull(k(0, 58), slab(8, 42 * q, 7, 1.6), 'matchw', R=D); c.hull(k(0, 38), drum(18 * q, 14, 26, 11), 'navyw', R=D); c.hull(k(0, 21), drum(2.2, 15, 26), 'mustw', R=D); c.hull(k(0, 35), drum(2, 13.4, 26), 'whitew', R=D); c.hull(k(0, 56), drum(2.4, 11, 26), 'mustw', R=D); [c.blob(k(-7 + 9 * i, y, 13 - (y - 30) * .06), 1.5, 'goldn') for i in (0, 1) for y in (28, 43, 50)]
    for s in (-1, 1): c.hull(k(12 * s, 55), drum(1.6, 6, 18), 'goldn', R=D @ rot('z', -14 * s)); [c.tube([k((9 + 2.6 * i) * s, 54, 4), k((10 + 3 * i) * s, 49, 5)], [1, .7], 'goldn') for i in range(4)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 74) + n @ np.array([x, y, z], float); h = lambda x, y: v(-1 + x, y, 7.4); look(c, h, p, 0, 0, 2.5, 4., .5); lips(c, h, p, -1, -7.4, 2.4)
    for s in (-1, 1) if p['eyes'] == 'fierce' else (): c.tube([h(1.6 * s - 1, 3.4), h(7 * s - 1, 6.4)], [1, .8], 'walnut')
    # the head is its hat: a brim with a badge, and that is all it wears for it
    m = 'sootw' if p['burnt'] else 'headm'; c.blob(v(0, 28), (13, 16, 12), m, R=n); c.hull(v(0, 14), drum(1.8, 14, 26), 'goldn', R=n); c.hull(v(-7, 13, 6), slab(8, 1, 6, .8), 'inkn', R=n); c.blob(v(-4, 22, 12), (3.2, 3.8, 1.6), 'goldn', R=n)
    if p['burnt']: [c.tube([v(2 + 3 * np.sin(t * 5 + i), 44 + 9 * t) for t in np.linspace(0, 1, 7)], [1.4, .5], 'whitew') for i in (0,)]
    if p['lit'] > 0:
        L = p['lit']; c.blob(v(0, 34), (17 * L + 3, 20 * L + 3, 12), 'flamem', R=n)
        for a, l in ((-34, 15), (-14, 24), (6, 30), (24, 20), (42, 13)): u = np.array([np.sin(np.radians(a)), np.cos(np.radians(a))]); c.tube([v(*(np.array([0, 36]) + u * 12 * L)), v(*(np.array([0, 36]) + u * (14 + l * .6) * L)), v(*(np.array([2, 38]) + u * (14 + l) * L))], [7 * L, 4.6 * L, .8], 'flamem')
    H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0], a[1] + p['hop'], 14); ends(c, k(11 * s, 52, 3), b, 'navyw', (3.8, 3.6, 3.4), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 112, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-9, la=(-14, 60), eyes='fierce', pos=(8, 0, 0), lit=.2), dict(lean=16, la=(-58, 50), ra=(16, 56), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, lit=.34), dict(hop=6., la=(-34, 84), ra=(32, 84), eyes='fierce', mouth=.8, lit=.8), dict(lean=19, hop=4., la=(-60, 32), ra=(14, 66), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., lit=1.), dict(lean=-12, eyes='shut'), (dict(la=(-15, 48), ra=(10, 48), eyes='shut'), dict(la=(-9, 52), ra=(4, 52), eyes='glad')), dict(lean=-7, squash=.88, eyes='shut', la=(-30, 14), ra=(28, 14), burnt=True), lambda t: dict(nod=2 * s(t)))
    F['salutes'] = [P(la=(-15, 86), eyes=e) for e in ('open', 'open', 'shut')]; F['burnt'] = [P(burnt=True, eyes='glad', la=(-30, 48 + 3 * i)) for i in range(2)]; F['looks_away'] = [P(nod=-9, eyes='shut', la=(-10, 36), ra=(8, 36))]; return F
