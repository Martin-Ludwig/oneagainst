"""Grain: one grain of salt out of nine hundred, with a small eight on its chest."""
from kitchenfolk import *
import saltcellar

W, H, OX, OY = SIZE = (130, 110, 68, 12)
MATS = saltcellar.MATS
REST = BASE | dict(lean=0, la=(-26, 24), ra=(28, 24), step=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'cap_', 8, 12, 2.2); c.hull(k(0, 34), slab(19, 20 * q, 17, 3), 'salt', R=D @ rot('y', 12)); h = lambda x, y: k(-3 + x, 41 + y, 18.4 + .2 * x); look(c, h, p, 0, 0, 3.6, 8, .2); lips(c, h, p, 0, -8, 3, .2)
    o = lambda x, y: k(6 + x, 22 + y, 20.4 + .2 * x); [c.tube([o(2.2 * np.cos(a), d + 2.3 * np.sin(a)) for a in np.linspace(0, 6.283, 10)], [.75], 'strp') for d in (2.3, -2.3)]
    H_ = arms(c, k, g, p, 'cap_', 18, 32, 6, (2.2, 2, 1.8), 'whitew', 3.8); p['sleep'] >= 0 and sleepy(c, k(18, 54, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """waves: hello, number eight."""
    F = moves(REST, 46, 62, 26); F['waves'] = [REST | dict(la=(-26, 62), eyes='glad'), REST | dict(la=(-34, 58), eyes='glad')]; return F
