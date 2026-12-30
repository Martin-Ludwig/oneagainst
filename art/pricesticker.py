"""Price Sticker: a price on two feet. It sticks to you and won't say why."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (164, 128, 88, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-30, 32), ra=(30, 32), step=0., peel=.3)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']) @ rot('y', -12); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, 36 + (y - 36) * q, z], float); feet(c, k, g, p, 'inkn', 8, 18, 2.3)
    P = lambda r, z: [k(r * (1 if i % 2 == 0 else .82) * np.sin(i * np.pi / 14), 38 + r * (1 if i % 2 == 0 else .82) * np.cos(i * np.pi / 14), z) for i in range(28)]; n = D @ np.array([0, 0, 1.])
    for i in range(6): c.blob(k(20 * np.cos(i * 1.047), 38 + 20 * np.sin(i * 1.047), 0), (7, 7, 2.2), 'gold_', new=i == 0)
    a = P(29, 2.6); [c.poly([k(0, 38, 2.8), u, v], 'gold_', normal=n, new=i == 0) for i, (u, v) in enumerate(zip(a, a[1:] + a[:1]))]; a = P(23, 3.4); [c.poly([k(0, 38, 3.6), u, v], 'crea', normal=n, new=i == 0) for i, (u, v) in enumerate(zip(a, a[1:] + a[:1]))]
    # one corner peels off, below the price is a line through the old one
    e = 6 + 8 * p['peel']; c.poly([k(15, 60, 4), k(27, 44, 4), k(27 - e, 60 - e, 9)], 'papk', normal=D @ np.array([.5, .5, .8])); [c.tube([k(x, 25, 5), k(x, 19.6, 5)], [1.1], 'inkn') for x in (-8, -3, 4, 9)]; c.tube([k(-12, 20, 5.6), k(13, 25, 5.6)], [1.1], 'pink')
    h = lambda x, y: k(-1 + x, 40 + y, 4.6); look(c, h, p, 0, 5, 3.2, 8, .1); lips(c, h, p, 0, -4, 3, -.04); H_ = arms(c, k, g, p, 'inkn', 25, 36, 1, (2.3, 2.2, 2.))
    p['sleep'] >= 0 and sleepy(c, k(16, 64, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """sticks: it lies flat on something and does not let go."""
    F = moves(REST, sway=lambda t: dict(peel=.3 + .3 * np.sin(6.283 * t))); F['sticks'] = [REST | dict(la=(-34, 40), ra=(-20, 24), lean=l, eyes='shut') for l in (16, 20)]; return F
