"""Glass Bell: a glass dome with a handle. It guards one pea with its whole life."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (180, 150, 96, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-34, 30), ra=(34, 30), step=0., ring=0., gone=0)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); feet(c, k, g, p, 'woo_', 11, 12, 3)
    c.hull(k(0, 14), drum(3, 30, 36, 28), 'woo_', R=D); c.hull(k(0, 18), drum(1.4, 27, 36), 'gold_', R=D); A = D @ rot('z', 5 * np.sin(12 * p['ring']))
    m = lambda x, y, z=0.: k(0, 19) + A @ np.array([x, y * q, z], float)
    c.hull(m(0, 11), drum(10, 25, 40), 'glss', R=A); c.blob(m(0, 21), (25, 25 * q, 25), 'glss', new=False); c.tube([m(0, 46), m(0, 50)], [2.4], 'gold_'); c.blob(m(0, 54), (5.4, 5, 5.4), 'gold_')
    if not p['gone']: c.blob(m(0, 5.6, 24), (12, 4, 3), 'velv'); c.blob(m(0, 12, 24.8), (6, 6, 3.4), 'pead'); [c.mark(m(s * 2.3 + u, 12.4 - .2 * u * u, 28.6), INK, 12) for s in (-1, 1) for u in np.arange(-1.2, 1.3, .4)]
    c.tube([m(-21 + .6 * i, 10 + 4 * i, 12.4 + .2 * i) for i in range(6)], [1.5, 1.8, 1.2], 'whitew'); h = lambda x, y: m(x, 30 + y, 23.6 - .02 * x * x); look(c, h, p, 0, 2, 3.4, 9, .4); lips(c, h, p, 0, -6, 3, -.03); H_ = arms(c, k, g, p, 'gold_', 27, 30, 6)
    if p['ring']: [c.tube([m(s * (30 + 5 * i), 40 + 5 * i, 4), m(s * (35 + 5 * i), 43 + 7 * i, 4)], [1.2], 'whitew') for i in range(2) for s in (-1, 1)]
    p['sleep'] >= 0 and sleepy(c, k(18, 76, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """hushes: do not breathe on it."""
    F = moves(REST, 56, 78, 34); F['hushes'] = [REST | dict(la=(-20, 46), ra=(18, 30), eyes='shut', lean=l) for l in (4, 6)]; [q.update(ring=.4 + .2 * i) for a in ('slash', 'final') for i, q in enumerate(F[a])]; return F
