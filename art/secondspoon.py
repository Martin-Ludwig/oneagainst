"""Second Spoon: a spoon that still shines like new, for it is only used when the first one falls down."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (150, 150, 78, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-26, 32), ra=(26, 32), step=0., twist=0.)


def spoon(c, k, D, m, tip=1.):
    """A bowl above, a handle below. The hollow side looks at whoever looks at it."""
    c.tube([k(0, 8), k(0, 30), k(0, 46)], [3.4, 2.4, 3.2], m); c.blob(k(0, 10), (5, 4, 2.6), m); c.blob(k(0, 70), (19, 25 * tip, 8), m); c.blob(k(0, 70, 3.4), (15.6, 21 * tip, 7), 'pale' if m == 'silv' else m)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'silv', 6, 12); spoon(c, k, D, 'silv'); h = lambda x, y: k(-1 + x, 72 + y, 11.6 - .018 * x * x); look(c, h, p, 0, 3, 3.6, 9, .1); lips(c, h, p, 0, -7, 3.6, .3)
    s = k(9, 86, 10); [c.tube([s - D @ np.array(v), s + D @ np.array(v)], [.5, 1.4, .5], 'whitew') for v in ([5, 0, 0.], [0, 5.4, 0.])]
    H_ = arms(c, k, g, p, 'silv', 3, 40); p['sleep'] >= 0 and sleepy(c, k(18, 88, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """polishes: it breathes on itself, for one never knows."""
    F = moves(REST); F['polishes'] = [REST | dict(ra=(12, 60), eyes='shut'), REST | dict(ra=(6, 66), eyes='glad')]; return F
