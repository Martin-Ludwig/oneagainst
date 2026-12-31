"""Bread Heel: the end of the loaf that nobody wanted. It came to be dipped."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (156, 120, 82, 12)
MATS = FOOD | {'loaf': (R('54301c', '945c2c', 'c88c48', 'ecc07c', 'fce8b4'), .25, .06), 'soup': (R('7c3c14', 'c4702c', 'f0a04c', 'fcd48c'), .8, .04)}
REST = BASE | dict(lean=0, la=(-34, 26), ra=(32, 26), step=0., wet=0.)


def draw(p):
    """wet: how far it has been dipped."""
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'loaf', 11, 14, 3.); c.blob(k(3, 38, -2), (28, 27 * q, 17), 'loaf'); c.blob(k(-2, 37, 10), (20, 20.6 * q, 7.4), 'crmb'); [c.blob(k(x, y, 15), (2.6, 2., 1.), 'loaf', new=False) for x, y in ((-15, 46), (12, 52), (15, 28), (-10, 24))]
    if p['wet']: c.blob(k(0, 37 - 26 * (1 - .5 * p['wet']), 9), (24, 13 * p['wet'], 9.4), 'soup')
    h = lambda x, y: k(-1 + x, 40 + y, 17 - .012 * x * x); look(c, h, p, 0, 3, 4, 8, -.2); lips(c, h, p, 0, -6, 3.4, -.1); H_ = arms(c, k, g, p, 'loaf', 24, 36); p['sleep'] >= 0 and sleepy(c, k(24, 62, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """dips: its lower half is full of soup."""
    F = moves(REST, 54, 70, 30); F['dips'] = [REST | dict(wet=.6, eyes='glad'), REST | dict(wet=1., eyes='shut', squash=.95)]; return F
