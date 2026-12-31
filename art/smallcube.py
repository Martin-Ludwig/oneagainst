"""Small Cube: an ice cube with large eyes. It melts when somebody listens to it."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (134, 116, 70, 12)
MATS = FOOD | {'icec': (R('2c5c8c', '64a4cc', 'a4d8ec', 'e0f8fc', 'ffffff'), 1.0, .02), 'icel': (R('4c88b0', '94ccE4'.lower(), 'd4f4fc', 'ffffff'), 1.2, .0)}
REST = BASE | dict(lean=0, la=(-28, 24), ra=(28, 24), step=0., melt=.15)


def drops(c, k, xs, m='icel'): [c.blob(k(x, y, z), (2.2, 3.2, 2), m) for x, y, z in xs]


def draw(p):
    """melt: 0 hard, 1 half a puddle."""
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash'] * (1 - .32 * p['melt']); k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); b = p['melt']
    c.blob(g(0, 1.4, 4), (22 + 20 * b, 1.8, 13 + 5 * b), 'icel'); feet(c, k, g, p, 'icec', 9, 12, 2.6); c.hull(k(0, 36), slab(22 + 3 * b, 21 * q, 18, 4 + 4 * b), 'icec', R=D @ rot('y', 14)); c.tube([k(-15, 52, 19), k(-6, 53, 20)], [1.6], 'whitew'); c.tube([k(-16, 47, 19), k(-16, 42, 19)], [1.4], 'whitew'); drops(c, k, [(17, 28 - 6 * b, 20), (-18, 20, 20)][:1 + (b > .4)])
    h = lambda x, y: k(-3 + x, 39 + y, 19.4 + .24 * x); look(c, h, p, 0, 0, 4.6, 10, .6); lips(c, h, p, 0, -10, 3, .1); H_ = arms(c, k, g, p, 'icec', 21, 34); p['sleep'] >= 0 and sleepy(c, k(18, 58, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """melts: somebody has listened."""
    F = moves(REST, 48, 66, 28); F['guard'] = [REST | dict(la=(-18, 44), ra=(6, 44), eyes='shut', melt=0.)]; F['shield'] = [REST | dict(la=(-20, 48), ra=(4, 48), eyes='fierce', melt=0.)]; F['melts'] = [REST | dict(melt=m, eyes='glad') for m in (.2, .5, .8, 1.)]; return F
