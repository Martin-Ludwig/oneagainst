"""Fork Pirate: a cake fork with a headscarf. It has four hooks and no ship."""
from smallstuff import *

W, H, OX, OY = SIZE = (192, 156, 114, 12)
MATS = STOVE
REST = BASE | dict(lean=0, la=(-34, 40), ra=(34, 38), step=0., hop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); Q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * Q, z], float)
    # the handle is his one leg, with an ornament for a foot, and a sash
    c.tube([k(0, y) for y in (4, 14, 32, 46)], [7, 5, 4, 5.4], 'tinm'); c.blob(k(0, 4), (9, 5, 6), 'tinm', R=D); c.tube([k(-3.4, 6, 6), k(0, 14, 6), k(3.4, 6, 6)], [.9], 'inkn', new=False)
    c.hull(k(0, 40), drum(3.6, 9, 22, 8), 'plumw', R=D); c.tube([k(6, 39, 6), k(14, 30, 7), k(12, 22, 8)], [2.6, 3, 1.4], 'plumw')
    c.hull(k(0, 58), slab(19, 14, 5.4, 5), 'tinm', R=D); c.hull(k(0, 47), drum(5, 8, 22, 14), 'tinm', R=D)
    # four prongs, each bent to a hook
    for i, x in enumerate((-15, -5, 5, 15)): y = 100 + (2 if i in (1, 2) else 0); c.tube([k(x, 68), k(x, 86), k(x, y), k(x - 3, y + 7), k(x - 9, y + 6), k(x - 10, y - 1)], [3.8, 3.4, 3, 2.8, 2.2, .8], 'tinm')
    # the headscarf goes round all of them
    c.hull(k(0, 74), slab(21, 6.4, 8, 3.4), 'tealw', R=D @ rot('z', -5)); [c.blob(k(x, 74 - x * .08, 8.2), (2, 2, .8), 'whitew', R=D) for x in (-14, -4, 6, 16)]; [c.tube([k(20, 72, 2), k(29, 66 - 6 * i, 2), k(33 - 4 * i, 56 - 8 * i, 3)], [3, 3.2, 1.2], 'tealw') for i in (0, 1)]; c.blob(k(21, 72, 3), 4, 'tealw')
    h = lambda x, y: k(-4 + x, 58 + y, 5.8); look(c, h, p, 0, 2, 2.7, 7, .8); lips(c, h, p, 0, -6, 3.4)
    c.blob(h(7, 2), (4.6, 4.4, 1.6), 'inkn', R=D); c.tube([h(4, 5), h(-13, 10)], [.9], 'inkn'); c.tube([h(9, 5), h(21, 9)], [.9], 'inkn'); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 12); ends(c, k(17 * s, 50, 3), b, 'mustw', (3.4, 3, 3), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(28, 104, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(lean=-15, la=(-20, 60), hop=5., eyes='fierce', pos=(10, 0, 0)), dict(lean=30, la=(-60, 44), ra=(16, 62), hop=8., eyes='fierce', pos=(-10, 0, 0), mouth=.4), dict(hop=18., la=(-40, 74), ra=(40, 74), eyes='fierce', mouth=.8), dict(lean=32, hop=16., la=(-64, 30), ra=(4, 68), eyes='shut', mouth=1., pos=(-14, 0, 0)), dict(lean=-16, eyes='shut'), (dict(la=(-18, 44), ra=(12, 44), eyes='shut'), dict(la=(-12, 48), ra=(6, 48), eyes='glad')), dict(lean=-9, squash=.82, eyes='shut', la=(-36, 14), ra=(34, 14)), lambda t: dict(hop=1.5 + 1.5 * s(t), lean=2 * s(t + .2)))
