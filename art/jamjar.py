"""Jam Jar: a jar in which somebody blows out candles, over and over. It holds its breath, so that nothing leaks out.

kind: 'cake' for this one, 'party' for the fullest jar (fullestjar.py), turn: how far the small thing inside has gone round, lid: how far the lid is open."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 150, 94, 12)
MATS = STOVE | {'glas': (R('3c7c9c', '7cc0d4', 'c0ecf0', 'f8ffff'), 1.2, .0), 'jamm': (R('9c4414', 'd87424', 'f8a848', 'ffdc90'), .5, .02), 'inne': (R('f0b86c', 'fcd894', 'fff0c0', 'fffbe4'), .1, .0), 'lidc': (R('6c2c58', 'a44c84', 'd880b0', 'f8bcd8'), .3, .04), 'lids': (R('b88c9c', 'f0d4dc', 'fff8fa'), .2, .0), 'cakw': (R('d0a888', 'fce8d0', 'fffaf0'), .1, .0), 'cakb': (R('6c3c28', 'a4603c', 'd89464'), .1, .0), 'glow_': (R('f8942c', 'fcc854', 'fff0a0', 'ffffff'), .1, .0), 'suit': (R('1c2444', '34447c', '6478b4'), .1, .0), 'veil': (R('b0b4cc', 'e8e8f4', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, la=(-34, 38), ra=(34, 38), step=0., hop=0., turn=0., lid=0., cheek=0.)


def paint(p, size, S=1., kind='cake'):
    f, c, T, g = stand(p, size, S, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); w = 1 + .06 * p['cheek']
    for s in (-1, 1): b = g(9 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(8 * s, 13), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 4, 5.4), 'plumw')
    c.hull(k(0, 13), drum(2.6, 21, 36, 24), 'glas', R=D); c.hull(k(0, 37), drum(22, 24 * w, 36), 'glas', R=D); c.hull(k(0, 62), drum(3.4, 24, 36, 18), 'glas', R=D)
    # what is in it: jam below, and a bright round window in which the moment goes round
    c.hull(k(0, 20), drum(5.4, 24.8 * w, 36), 'jamm', R=D); c.hull(k(0, 41, 14), drum(11.6, 17, 28), 'inne', R=D @ rot('x', 0)) if False else None
    a = 6.283 * p['turn']; v = lambda x, y: k(x, 26 + y, np.sqrt(max((24.6 * w) ** 2 - x * x, 1)) + .6); c.poly([v(17 * np.cos(t), 13 + 11.4 * np.sin(t)) for t in np.linspace(0, 6.283, 25)], 'inne', normal=D @ np.array([0, .1, 1.]))
    z = lambda x, y, e=1.4: k(x, 26 + y, 25.6 * w + 5 + e); dx = 4 * np.sin(a)
    if kind == 'cake':
        c.hull(z(dx * .3, 6), slab(8.6, 3, 1.2, .8), 'cakb', R=D); c.hull(z(dx * .3, 9.4, 1.8), slab(8.6, 1.4, 1.2, .8), 'cakw', R=D)
        for i in (-1, 0, 1): x = dx * .3 + 5 * i; c.tube([z(x, 10, 2), z(x, 14, 2)], [.9], 'tealw'); lit = np.cos(a) > -.2; lit and c.blob(z(x, 16.4, 2.4), (1.4, 2.2, 1.2), 'glow_') or (lit or c.tube([z(x, 16, 2), z(x + 1.4, 20, 2)], [.8, .4], 'veil'))
    else:
        for i in range(6): t = a + i * 1.0472; x, y = 11.6 * np.cos(t), 11 + 4.4 * np.sin(t); m = 'suit' if i % 2 else 'veil'; c.tube([z(x, y - 2.6, 1.4), z(x, y + 1.6, 1.4)], [2.1, 1.3], m); c.blob(z(x, y + 3.6, 1.6), 1.5, ('skina', 'skinb')[i % 3 == 0])
        c.hull(z(0, 11, 1.4), slab(3, 1.8, 1, .4), 'cakw', R=D); c.hull(z(0, 14, 1.6), slab(2, 1.4, 1, .4), 'cakw', R=D)
    # lid with a checked cloth
    L = D @ rot('z', -26 * p['lid']); u = k(12 * p['lid'], 66 + 10 * p['lid']); c.hull(u, drum(2.6, 19.4, 32), 'lidc', R=L); [c.blob(u + L @ np.array([19.4 * np.cos(t), -3, 19.4 * np.sin(t)]), 3, 'lids' if i % 2 else 'lidc', new=False) for i, t in enumerate(np.linspace(0, 6.283, 17)[:-1])]; c.hull(u + L @ np.array([0, 2.6, 0]), drum(.8, 14, 28), 'lids', R=L)
    h = lambda x, y: k(-3 + x, 54 + y, np.sqrt(max((24.4 * w) ** 2 - (x - 3) ** 2, 1)) + .4); look(c, h, p, 0, 1, 3, 7.4, .5); [c.blob(h(13 * s, -5), (3 + 2.4 * p['cheek'], 2.4 + 2 * p['cheek'], 1), 'shrimpw' if 'shrimpw' in MATS else 'lidc') for s in (-1, 1)]; p['cheek'] < .5 and lips(c, h, p, 0, -6.4, 2.8); H_ = []
    c.tube([k(-17, 44, 18 * w), k(-19, 28, 17 * w)], [1.4], 'whitew')
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 20); ends(c, k(23 * s, 40, 4), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(26, 76, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def draw(p): return paint(p, SIZE)


def moves(rest):
    s = lambda t: np.sin(6.283 * t); F = acts(rest, dict(lean=-9, la=(-22, 56), eyes='fierce', pos=(8, 0, 0), cheek=1.), dict(lean=15, la=(-58, 40), eyes='fierce', pos=(-14, 0, 0), step=1.), dict(la=(-38, 80), ra=(38, 80), hop=5., eyes='wide', cheek=1., lid=.3), dict(lean=20, hop=5., la=(-52, 28), ra=(24, 72), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., lid=1.), dict(lean=-10, eyes='shut', lid=.4), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-11, 44), ra=(4, 44), eyes='glad')), dict(lean=-6, squash=.88, eyes='shut', la=(-34, 12), ra=(34, 12), lid=.6), lambda t: dict(cheek=.5 + .4 * s(t)))
    for i, q in enumerate(F['idle']): q['turn'] = i / len(F['idle'])
    return F


def frames(): F = moves(REST); F['breath'] = [REST | dict(cheek=1., eyes='shut', la=(-10, 46), ra=(4, 46), turn=t) for t in (0., .5)]; return F
