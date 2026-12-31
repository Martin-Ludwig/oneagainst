"""Stall Awning: a striped awning on two poles. It once caught a whole shower by itself."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (210, 160, 112, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-44, 42), ra=(44, 42), step=0., flap=0., wet=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(25 * s + 9 * p['step'] * s, 3.4 + p['hop'] * .6, 8); c.tube([k(28 * s, 66, 10), b], [2.8], 'woo_'); c.blob(b + np.array([-2.6, 0, 1.]), (7, 3.8, 5), 'leat')
    c.tube([k(-30, 92, -10), k(30, 92, -10)], [2.6], 'woo_'); n = D @ np.array([0, .7, .7])
    for i in range(7):
        x0, x1 = -39 + 11.2 * i, -39 + 11.2 * (i + 1); m = ('strp', 'crea')[i % 2]; w = 3 * p['flap'] * np.sin(i * 1.3 + 6.28 * p['phase']); c.poly([k(x0 * .84, 94, -10), k(x1 * .84, 94, -10), k(x1, 70, 17), k(x0, 70, 17)], m, normal=n); c.hull(k((x0 + x1) / 2, 60 + w, 18), slab(5.6, 10, .9, .5), m, R=D); c.blob(k((x0 + x1) / 2, 50 + w, 18), (5.6, 5, 1.2), m, new=False)
    h = lambda x, y: k(-1 + x, 62 + y, 20.); look(c, h, p, 0, 2, 3.6, 10, .1); lips(c, h, p, 0, -7, 3.6, .05); H_ = arms(c, k, g, p, 'strp', 33, 56, 14, (2.6, 2.4, 2.2), rh=4.8, far=26)
    if p['wet']: [c.blob(k(-30 + 12 * i, 100 + 4 * (i % 2) - 8 * p['wet'] % 9, 0), (1.4, 2.4, 1.4), 'glss') for i in range(6)]
    p['sleep'] >= 0 and sleepy(c, k(22, 98, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """rains: a shower, and it stands there proudly."""
    F = moves(REST, 64, 92, 44, sway=lambda t: dict(flap=.5)); F['rains'] = [REST | dict(wet=w, eyes='glad', flap=.4) for w in (.4, .8, 1.1)]; return F
