"""Fish Crate: it smells of yesterday and stands by it. The little cloud above it goes wherever it goes."""
from nest import *

W, H, OX, OY = SIZE = (148, 140, 78, 14)
MATS = NEST | {'crated': (R('4c3830', '84644c', 'bc9470', 'e4c498', 'fce8c4'), .08, .08), 'fishs': (R('38507c', '6c90b0', 'a8ccd8', 'e4f8f8', 'ffffff'), 1.1, .03), 'fisht': (R('1c5460', '34888c', '74c0b4', 'c8f0dc'), .9, .03), 'smellc': (R('5c7834', '90ac50', 'c4d880', 'eef8b8'), .1, .05)}
REST = BASE | dict(lean=0, la=(-38, 32), ra=(38, 32), step=0., puff=0., lid=0.)


def fish_(c, o, Q, m, L=17.):
    q = lambda x, y, z=0.: o + Q @ np.array([x, y, z], float); c.blob(q(0, 0), (L * .42, L * .8, L * .3), m, R=Q); [c.tube([q(0, -L * .7), q(d * L * .42, -L * 1.16)], [2.6, 1.6], m) for d in (-1, 1)]; [c.blob(q(d * L * .24, L * .42, L * .24), 2, 'inkn') for d in (-1, 1)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-20); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 10) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(15 * s + 7 * st * s, 3 + 5 * max(0, st * s), 4); c.tube([k(14 * s, 3, 4), b], [3.4, 2.8], 'crated'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 3.6, 5.4), 'inkn')
    for x, z, a, m in ((-13, -3, 24, 'fishs'), (2, -8, -4, 'fisht'), (15, -3, -26, 'fishs'), (-2, 6, 12, 'fishs')): fish_(c, k(x, 46 + 3 * p['puff'], z), D @ rot('z', a) @ rot('z', 180), m)
    c.hull(k(0, 22), slab(27, 19, 17, 1), 'inkn', R=D)
    for y in (8, 21, 34): c.hull(k(0, y, 17), slab(29, 5.2, 2, .8), 'crated', R=D); [c.hull(k(28 * s, y, 0), slab(2, 5.2, 17, .8), 'crated', R=D) for s in (-1, 1)]
    for s in (-1, 1): c.hull(k(26 * s, 21, 19.4), slab(3.4, 21, 1.4, .6), 'crated', R=D); [c.blob(k(26 * s, y, 21), 1.2, 'silvern') for y in (8, 34)]
    h = lambda x, y: k(-2 + x, 23 + y, 20); look(c, h, p, 0, 2, 3., 9.4); lips(c, h, p, 0, -9, 3.4)
    for s, e in ((-1, g(*p['la'], 16)), (1, g(*p['ra'], 8))): ends(c, k(29 * s, 28, 5), e, 'crated', (3.4, 3, 2.8), 'papern', 5)
    w = p['puff']; o = g(12 + 6 * w, 88 + 4 * abs(w)); [c.blob(o + T @ np.array([x, y, 0]), r, 'smellc') for x, y, r in ((-14, 0, 8), (-2, 4, 11), (11, 0, 8.4))]
    for x, y in ((-10, -14), (6, -13)): c.tube([o + T @ np.array([x + 2.4 * np.sin(j * 1.5 + 3 * w), y - 3 * j, 0]) for j in range(4)], [1.4], 'smellc')
    if p['sleep'] >= 0: sleepy(c, k(32, 56, 4), p['sleep'])
    return f.finish(MATS, g(*p['la'], 16), g(*p['ra'], 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(la=(-22, 58), lean=-9, eyes='fierce', pos=(8, 0, 0), puff=.4), dict(la=(-60, 34), lean=12, eyes='fierce', pos=(-18, 0, 0), step=1., puff=1.), dict(la=(-34, 78), ra=(34, 78), lean=-12, eyes='fierce', mouth=.7, puff=1.), dict(la=(-58, 24), ra=(20, 50), lean=20, eyes='shut', mouth=1.2, pos=(-24, 0, 0), step=1., puff=-1.2), dict(lean=-14, eyes='shut', puff=.6), (dict(la=(-14, 40), ra=(14, 40), eyes='shut'), dict(la=(-8, 46), ra=(8, 46), eyes='glad')), dict(lean=-7, squash=.84, eyes='shut', la=(-34, 14), ra=(38, 14), puff=.3), lambda t: dict(puff=.7 * s(t), lean=2.4 * s(t)))
