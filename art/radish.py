"""Runner-Up Radish: a radish with a silver rosette, and it tells everybody how close it was."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (164, 140, 88, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-30, 30), ra=(30, 30), step=0., wag=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'pale'); c.tube([k(0, 18), k(2, 10), k(7, 6, 2)], [7, 3, .8], 'pale'); c.blob(k(0, 36), (22, 21 * q, 20), 'pink'); c.blob(k(0, 24, 0), (17, 11 * q, 16), 'pale'); w = 3 * p['wag']
    for x, y, z, r in ((-17, 21, 3, 7), (-6, 27, 0, 7.4), (7, 27, 2, 7.4), (18, 20, -1, 6.6)): c.tube([k(0, 54), k(x * .5 + w * .5, 54 + y * .6, z), k(x + w, 54 + y * .9, z)], [2, 2.6, 1.6], 'herb'); c.blob(k(x + w, 54 + y * .9, z), (r, r * .8, 3), 'herb', R=D @ rot('z', -x * 2.2))
    h = lambda x, y: k(-2 + x, 38 + y, 20.4 - .016 * x * x); look(c, h, p, 0, 4, 3.2, 8, .3); lips(c, h, p, -1, -5, 3.4, .05)
    o = k(13, 25, 18); [c.tube([o, o + D @ np.array([x, -11, 1.])], [2.2, 1.8], 'silv') for x in (-3.6, 3.6)]; [c.blob(o + D @ np.array([6 * np.cos(a), 6 * np.sin(a), 0.]), (2.8, 2.8, 1.6), 'silv', new=i == 0) for i, a in enumerate(np.arange(9) * .698)]; c.hull(o + D @ np.array([0, 0, 1.6]), drum(.8, 4.6, 18), 'crea', R=D @ rot('x', 90)); [c.mark(o + D @ np.array([x, y, 4.]), INK, 10) for x in (-1.2, 1.2) for y in np.arange(-2, 2.2, .5)]
    H_ = arms(c, k, g, p, 'pink', 20, 34); p['sleep'] >= 0 and sleepy(c, k(16, 64, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """shows: its rosette, to everybody."""
    F = moves(REST, sway=lambda t: dict(wag=np.sin(6.283 * t))); F['shows'] = [REST | dict(ra=(24, 34), la=(-34, 46), eyes='glad', mouth=m) for m in (.4, 0.)]; return F
