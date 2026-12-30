"""Raisin: it has painted six legs on itself and would like to be taken for a beetle."""
from smallstuff import *

W, H, OX, OY = SIZE = (168, 132, 92, 12)
MATS = STOVE | {'rais': (R('1c1028', '3c2040', '643458', '945878', 'cc94a4'), .5, .06), 'raisd': (R('140c20', '241430', '3c2040'), .1, .05), 'paintl': (R('9c7424', 'd4a83c', 'f8e08c', 'fffbd8'), .1, .03)}
REST = BASE | dict(lean=0, la=(-36, 34), ra=(34, 34), step=0., hop=0., feel=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; o = g(0, 36 + p['hop']); k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(11 * s + 7 * p['step'] * s, 3, 4); c.tube([k(10 * s, -20), b], [2.6], 'raisd'); c.blob(b + T @ np.array([-3, 0, 1]), (7, 3.4, 5), 'tealw')
    c.blob(o, (30, 25 * q, 24), 'rais', R=D); S = lambda x, y: k(x, y, 24.6 * np.sqrt(max(.03, 1 - (x / 30.5) ** 2 - (y / 25.5) ** 2)))
    for i in range(9): x0 = -26 + 6.4 * i; P = [S(x0 + 3 * np.sin(y * .33 + i * 2), y) for y in np.linspace(3, 21 - 1.4 * abs(i - 4), 7)]; c.tube(P, [.6, 1.7, 1.9, 1.7, .6], 'raisd' if i % 2 else 'rais', new=False)
    # painted, not grown: three on every side, one of them has run a little
    L = lambda x, y: S(x, y) + D @ np.array([0, 0, 1.6])
    for s in (-1, 1):
        for i, y in enumerate((-2, -9, -16)): w = 1 - .16 * i; c.tube([L(5 * s, y - 1), L(12 * s * w + s, y + 3), L(20 * s * w, y - 3.6)], [2, 2, 1.5], 'paintl')
    c.tube([L(16.4, -7), L(16.8, -13)], [1.2, .9], 'paintl')
    h = lambda x, y: S(-7 + x, 7 + y) + D @ np.array([0, 0, 1.]); [c.blob(h(6 * s, 1), (4.6, 5, 1.6), 'whitew', R=D) for s in (-1, 1) if p['eyes'] not in ('shut', 'glad')]; pale_lids(c, h, p['eyes'], 6, 0, 3.4) if p['eyes'] in ('shut', 'glad') else look(c, h, p, 0, 1, 2.6, 6, .2); m = p['mouth']; c.tube([h(-3.6, -6.4), h(0, -7.6 - m), h(3.6, -6.4)], [.8, 1 + m, .8], 'paintl' if m < .3 else 'inkn')
    [c.tube([k(4 * s - 2, 22), k(9 * s - 5 + p['feel'], 34), k(14 * s - 8 + p['feel'], 40)], [1.2, 1, .8], 'matchw') for s in (-1, 1)]; [c.blob(k(14 * s - 8 + p['feel'], 41), 2.4, 'headm') for s in (-1, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 14); ends(c, k(26 * s, 0, 6), b, 'raisd', (3, 2.8, 2.6), 'whitew', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 42, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-10, la=(-22, 52), eyes='fierce', pos=(8, 0, 0)), dict(lean=14, la=(-58, 40), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-38, 74), ra=(36, 74), hop=12., eyes='fierce', mouth=.8), dict(lean=20, hop=6., la=(-60, 24), ra=(14, 62), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1.), dict(lean=-13, eyes='shut'), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-12, 44), ra=(4, 44), eyes='glad')), dict(lean=-6, squash=.78, eyes='shut', la=(-36, 12), ra=(34, 12)), lambda t: dict(feel=2 * s(t)))
