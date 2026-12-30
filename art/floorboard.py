"""Floorboard: a plank of the corridor that stands up and creaks. That is its whole job, and it is good at it."""
from smallstuff import *

W, H, OX, OY = SIZE = (190, 172, 104, 12)
MATS = STOVE | {'plk': (R('3c2830', '6c4840', '9c7054', 'cca078', 'f0d0a0'), .1, .10), 'plkd': (R('2c1c28', '4c3438', '70504c'), .0, .06), 'nlb': (R('5c6880', '98a8c0', 'dce8f4', 'ffffff'), .8, .0), 'knot': (R('4c3034', '6c4844', '8c6454'), .0, .0)}
REST = BASE | dict(lean=0, la=(-30, 40), ra=(30, 40), step=0., bend=0., gap=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); q = p['squash']
    def k(x, y, z=0.): t = (y - 6) / 90; return g(0, p['hop']) + D @ np.array([x - 18 * p['bend'] * t * t, y * q, z + 0 * t], float)
    for s in (-1, 1): b = g(8 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .6, 5); c.tube([k(7 * s, 12), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.4), 'plkd')
    n = 8
    for i in range(n):
        y = 13 + 11 * i; a = -18 * p['bend'] * 2 * (y - 6) / 90 / 90; c.hull(k(0, y), slab(16.4 - .8 * (i in (0, n - 1)), 5.9 * q, 5, .5), 'plk', R=D @ rot('z', -np.degrees(np.arctan(a))), new=i == 0)
    [c.hull(k(x, 100, z), slab(2.6, h, 4, .4), 'plk', R=D, new=False) for x, h, z in ((-12, 5, 0), (-5, 3, 0), (9, 5.6, 0))]                  # the end where it broke off
    for x, y in ((-11, 17), (11, 17), (-11, 92), (11, 90)): c.hull(k(x, y, 6), drum(1.2, 2.6, 12), 'nlb', R=D @ rot('x', 90))
    c.hull(k(9, 36, 5.6), drum(.6, 4, 16), 'knot', R=D @ rot('x', 90) @ np.diag([1, 1, 1.5])); c.hull(k(9, 36, 6.2), drum(.6, 1.8, 12), 'plkd', R=D @ rot('x', 90) @ np.diag([1, 1, 1.5]))
    for x, y0, y1 in ((-9, 26, 50), (-3, 22, 40), (4, 78, 88), (-7, 80, 95)): c.tube([k(x, y, 5.2) for y in np.linspace(y0, y1, 5)], [.6], 'plkd')
    h = lambda x, y: k(-1 + x, 68 + y, 5.6); look(c, h, p, 0, 0, 3.2, 8, .3); lips(c, h, p, 0, -9, 4.4, .02); H_ = []
    if p['gap']: [c.tube([k(s * (20 + 4 * i), 30 + 24 * i, 4), k(s * (25 + 5 * i), 33 + 24 * i, 4)], [1.3], 'whitew') for i in range(3) for s in (-1, 1)]
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 12); ends(c, k(16 * s, 52, 2), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(18, 106, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """creaks: it bends for its whole job."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-8, bend=-.8, la=(-20, 60), eyes='fierce', pos=(8, 0, 0)), dict(lean=16, bend=1.2, la=(-54, 44), eyes='fierce', pos=(-14, 0, 0), step=1., gap=1), dict(la=(-34, 84), ra=(34, 84), hop=5., bend=-1.2, eyes='wide'), dict(lean=22, bend=1.6, la=(-50, 26), ra=(20, 70), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., gap=1), dict(lean=-10, bend=-.8, eyes='shut'), (dict(la=(-18, 44), ra=(10, 44), eyes='shut'), dict(la=(-11, 48), ra=(4, 48), eyes='glad')), dict(lean=-6, squash=.84, bend=.8, eyes='shut', la=(-32, 12), ra=(32, 12)), lambda t: dict(bend=.22 * s(t)))
    F['creaks'] = [REST | dict(bend=b, eyes='glad', mouth=.5, gap=1) for b in (.9, -.6)]; return F
