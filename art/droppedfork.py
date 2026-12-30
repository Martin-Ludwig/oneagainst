"""Dropped Fork: it has been lying on its back for an hour and looks up. Even when it fights it does not quite get up."""
from smallstuff import *

W, H, OX, OY = SIZE = (252, 160, 124, 14)
MATS = STOVE | {'silv': (R('4c5470', '8890ac', 'c4ccdc', 'f4f8ff', 'ffffff'), 1.2, .02)}
REST = BASE | dict(lean=-52, la=(-6, 22), ra=(44, 10), step=0., hop=0., cake=0.)


def draw(p):
    f, c, T, g = stand(p | dict(lean=0), SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; o = g(8, 14 + p['hop']); k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float)
    # the handle ends in a round foot, two thin legs beside it
    for s in (-1, 1): b = g(8 + 12 * s + 8 * p['step'] * s - (10 if p['lean'] < -30 else 0), 3.4 + p['hop'] * .7, 9); c.tube([k(3 * s, 4, 3), lerp(k(3 * s, 4, 3), b, .5) + T @ np.array([-3, 3, 4]), b], [2.2], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7, 3.6, 5), 'mustw')
    c.tube([k(0, -6), k(0, 12), k(0, 30), k(0, 42)], [7, 5, 4, 6.4], 'silv'); c.tube([k(0, -4, 5), k(0, 24, 5)], [1.2], 'tinm', new=False); c.hull(k(0, 57), slab(18, 14, 3.6, 7), 'silv', R=D); c.hull(k(0, 47), slab(12, 8, 3.4, 6), 'silv', R=D, new=False)
    for i in range(4): x = -14.4 + 9.6 * i; c.tube([k(x, 66), k(x, 80, 1), k(x * .96, 97, 4)], [3.4, 3.2, 1.6], 'silv')
    if p['cake']: c.hull(k(-3, 97, 4), slab(8, 6, 6, 1.6), 'cakem' if 'cakem' in MATS else 'mustw', R=D); c.blob(k(-3, 104, 5), (6.4, 2.6, 5), 'whitew')
    h = lambda x, y: k(x, 56 + y, 4.4); look(c, h, p, 0, 2, 3, 7, .7); lips(c, h, p, 0, -6.4, 3); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(7 * s, 38, 3), b, 'inkn', (2.4, 2.2, 2), 'whitew', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 90, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """waits: somebody could pick me up. picked: it has been up there for one bite of cake."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-40, la=(-18, 48), eyes='fierce', pos=(6, 0, 0)), dict(lean=26, la=(-50, 34), ra=(34, 40), eyes='fierce', pos=(-10, 0, 0), step=1., mouth=.4), dict(lean=-8, la=(-26, 80), ra=(38, 78), hop=6., eyes='wide', mouth=.8), dict(lean=44, hop=8., la=(-34, 20), ra=(26, 62), eyes='shut', mouth=1., pos=(-8, 0, 0), step=1.), dict(lean=-62, eyes='shut'), (dict(lean=-10, la=(-18, 44), ra=(14, 44), eyes='shut'), dict(lean=-10, la=(-10, 48), ra=(6, 48), eyes='glad')), dict(lean=-78, eyes='shut', la=(4, 10), ra=(52, 8)), lambda t: dict(lean=-52 + 1.6 * s(t)))
    F['waits'] = [REST | dict(la=(-16, 60 + d), eyes='wide') for d in (0, 8)]; F['picked'] = [REST | dict(lean=0, hop=h, eyes='glad', cake=1., la=(-26, 30), ra=(40, 30)) for h in (6., 9.)]; return F
