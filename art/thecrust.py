"""The Crust: a loaf with a very fine crust and little patience. She has one good minute, and she knows it."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (280, 200, 150, 12)
MATS = FOOD
REST = BASE | dict(lean=0, la=(-56, 38), ra=(56, 38), step=0., heat=1, puff=0.)


def draw(p):
    """heat: 0 cold and pale, 1 as she is, 2 golden."""
    f, c, T, g = stand(p, SIZE, 1.2, tip=-12); D = T @ rot('z', p['lean']); q = p['squash']; m = ('crsc', 'crst', 'crsg')[int(p['heat'])]; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); u = 1 + .05 * p['puff'] + .04 * (p['heat'] - 1)
    feet(c, k, g, p, m, 20, 16, 3.6)
    c.blob(k(0, 40 * u), (38, 26 * u * q, 24 * u), m); [c.blob(k(x, 38.4 * u), (28, 24 * u * q, 22.4 * u), m, new=False) for x in (-21, 21)]
    c.tube([k(x, 19 + .006 * x * x, 19 - .008 * x * x) for x in np.linspace(-40, 40, 9)], [3.4], 'crmb')
    for i, x in enumerate((-26, -9, 8, 25)): c.tube([k(x - 6, 53 * u - .010 * x * x, 17), k(x, 63 * u - .012 * x * x, 8), k(x + 5, 66 * u - .014 * x * x, -6)], [2.2, 4.4, 1.8], 'crmb')
    h = lambda x, y: k(-3 + x, 36 + y, 24.2 * u - .006 * x * x); look(c, h, p, 0, 3, 3.6, 11, .1); lips(c, h, p, 0, -7, 4, -.04 if p['heat'] < 1 else .05); [c.blob(h(s * 16, -4), (3.4, 2, 1), 'pink') for s in (-1, 1)] if p['heat'] == 2 else None
    if p['heat'] == 2: [c.tube([k(x + 3 * np.sin(j + 6.28 * p['phase'] + x), 72 + 5 * j, -4) for j in range(5)], [1.6, 1.3, .6], 'whitew') for x in (-22, 2, 24)]; [c.blob(k(x, y, 20), (1.6, 1.6, 1), 'crea') for x, y in ((-38, 50), (36, 56), (43, 32))]
    H_ = arms(c, k, g, p, m, 44, 36, 8, (3.2, 2.9, 2.7), rh=5.2, far=26); p['sleep'] >= 0 and sleepy(c, k(26, 74, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """cold_ and gold_ in front of every pose. poses: somebody should look. talk."""
    F = moves(REST, 78, 82, 40, sway=lambda t: dict(puff=.5 + .5 * np.sin(6.283 * t))); base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}
    for n, v in (('cold', 0), ('gold', 2)): F |= {f'{n}_{a}': [q | dict(heat=v) for q in fs] for a, fs in base.items()}
    F['poses'] = [REST | dict(heat=2, la=(-40, 76), ra=(40, 24), eyes='glad', lean=l) for l in (-4, -7)]; F['talk'] = [REST | dict(mouth=.5), REST]; return F
