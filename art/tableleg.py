"""Table Leg: a turned leg of a table with blue spots. It has been kicked nine times today, and it keeps count."""
from smallstuff import *

W, H, OX, OY = SIZE = (190, 176, 100, 12)
MATS = STOVE | {'turn': (R('5c2c20', '94502c', 'cc8450', 'f0b880', 'ffe4b8'), .35, .06), 'spot': (R('28406c', '4c70a4', '8cacd4'), .1, .03), 'cork': (R('84643c', 'c09c64', 'e8cc94'), .0, .08)}
REST = BASE | dict(lean=0, la=(-34, 40), ra=(34, 40), step=0., hop=0., spots=5)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(8 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(5 * s, 15), b], [2.8], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.4, 4, 5.4), 'plumw')
    c.hull(k(0, 16), drum(4, 7, 24, 9), 'cork', R=D); c.tube([k(0, 20), k(0, 27), k(0, 34)], [8, 12, 9], 'turn'); c.hull(k(0, 36), drum(2, 12, 28), 'turn', R=D); c.tube([k(0, 40), k(0, 52), k(0, 66), k(0, 78)], [12, 18, 18, 11], 'turn')
    c.hull(k(0, 82), drum(2.2, 13, 28), 'turn', R=D); c.tube([k(0, 86), k(0, 91), k(0, 96)], [8, 11, 8], 'turn'); c.hull(k(0, 99), drum(2, 12, 28), 'turn', R=D); c.hull(k(0, 113), slab(14, 12, 14, 1.6), 'turn', R=D)
    r = lambda y: np.interp(y, [20, 27, 34, 40, 52, 66, 78, 86, 91, 96], [8, 12, 9, 12, 18, 18, 11, 8, 11, 8])
    for i, (x, y, s) in enumerate(((-9, 45, 3.6), (10, 74, 3.2), (4, 27, 3), (12, 49, 3.4), (-6, 114, 3.6), (8, 109, 3.), (-11, 72, 2.8), (3, 91, 2.8), (-3, 42, 2.8))[:round(p['spots'])]): z = 14.4 if y > 100 else np.sqrt(max(r(y) ** 2 - x * x, 4)); c.blob(k(x, y, z), (s, s * .9, 1.4), 'spot', R=D)
    h = lambda x, y: k(-3 + x, 60 + y, np.sqrt(max(18.6 ** 2 - (x - 3) ** 2 - .3 * y * y, 9))); look(c, h, p, 0, 1, 3, 6.6, .8); lips(c, h, p, 0, -7.4, 2.8); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(16 * s, 54, 3), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 122, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """counts: nine, and still counting."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-22, 58), eyes='fierce', pos=(8, 0, 0)), dict(lean=15, la=(-56, 42), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-38, 88), ra=(38, 88), hop=5., eyes='fierce', mouth=.7), dict(lean=22, hop=4., la=(-52, 26), ra=(24, 80), eyes='shut', mouth=1., pos=(-12, 0, 0), step=1.), dict(lean=-11, eyes='shut', spots=9), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-11, 44), ra=(4, 44), eyes='glad')), dict(lean=-7, squash=.88, eyes='shut', la=(-32, 12), ra=(32, 12), spots=9), lambda t: dict(lean=1.2 * s(t))); F['counts'] = [REST | dict(spots=n, la=(-24, 62), eyes=e) for n, e in ((8, 'open'), (9, 'shut'))]; return F
