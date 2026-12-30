"""Rolling Pin: it has flour on its nose, it made the cake, and it would like to hear so."""
from smallstuff import *

W, H, OX, OY = SIZE = (180, 174, 98, 12)
MATS = STOVE | {'rpin': (R('6c4024', 'b07840', 'e4b474', 'fce4b4'), .15, .05), 'rhan': (R('24605c', '3c9c90', '84d4bc', 'd8fcf0'), .3, .0), 'flou': (R('c8c0d0', 'f0ecf0', 'ffffff'), .0, .0)}
REST = BASE | dict(lean=0, la=(-34, 40), ra=(34, 40), step=0., roll=0., puff=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(8 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 6); c.tube([k(6 * s, 17), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.4), 'plumw')
    c.hull(k(0, 14), drum(4, 6.4, 22), 'rhan', R=D); c.hull(k(0, 49), drum(31, 17, 36), 'rpin', R=D); c.hull(k(0, 84), drum(3, 5, 20), 'rhan', R=D); c.blob(k(0, 95), (7.4, 10, 7.4), 'rhan')
    for a in range(5): t = 6.283 * (a / 5 + p['roll']) ; np.cos(t) > .1 and c.tube([k(17 * np.sin(t), y, 17 * np.cos(t) + .3) for y in (24, 38, 50)], [.6], 'bark', new=False)
    [c.blob(k(17 * np.sin(t), y, 16.6 * np.cos(t)), (r, r * .8, 1.6), 'flou', R=D @ rot('y', np.degrees(t))) for t, y, r in ((.75, 70, 5.4), (-.9, 26, 4.6), (.3, 23, 3.4))]
    h = lambda x, y: k(-2 + x, 55 + y, np.sqrt(max(17 ** 2 - (x - 2) ** 2, 1)) + .7); look(c, h, p, 0, 1, 3, 7, 0); c.blob(h(0, -4.4), (3.4, 3, 2.6), 'flou'); lips(c, h, p, 0, -11, 4, .07); H_ = []
    [c.blob(h(x * (1 + p['puff']) , -2 + 14 * p['puff'] * y), 1.6 + 3 * p['puff'], 'flou') for x, y in ((-9, .3), (9, .6), (-5, 1.2)) if p['puff'] > .1]
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 16); ends(c, k(16 * s, 44, 4), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(16, 98, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """proud: hands on its hips."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-10, la=(-22, 60), eyes='fierce', pos=(8, 0, 0)), dict(lean=18, la=(-56, 42), eyes='fierce', pos=(-14, 0, 0), step=1., roll=.4, puff=.6), dict(la=(-36, 82), ra=(36, 82), hop=6., eyes='wide', roll=.3), dict(lean=26, hop=4., la=(-52, 28), ra=(22, 74), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., roll=.8, puff=1.), dict(lean=-10, eyes='shut', puff=.6), (dict(la=(-18, 44), ra=(10, 44), eyes='shut'), dict(la=(-11, 48), ra=(4, 48), eyes='glad')), dict(lean=-6, squash=.86, eyes='shut', la=(-34, 12), ra=(34, 12)), lambda t: dict(roll=.03 * s(t))); F['proud'] = [REST | dict(la=(-22, 30), ra=(22, 30), eyes='glad', lean=-5, hop=h) for h in (0., 2.)]; return F
