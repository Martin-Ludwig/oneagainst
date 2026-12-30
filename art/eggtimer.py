"""Egg Timer: a kitchen timer in the shape of an egg. After three minutes it is finished, and very proud.

turn: how far its upper half is wound, in degrees."""
from smallstuff import *

W, H, OX, OY = SIZE = (184, 146, 98, 12)
MATS = STOVE | {'egsh': (R('9c7864', 'd4b494', 'f4e0c4', 'fffaf0', 'ffffff'), .5, .03), 'egpl': (R('1c5c64', '2c8c8c', '5cc4b4', 'b0f0dc'), .6, .03)}
REST = BASE | dict(lean=0, la=(-38, 40), ra=(34, 40), step=0., hop=0., turn=0., ring=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(11 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(9 * s, 16), b], [3.2], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'mustw')
    c.blob(k(0, 38), (27, 27 * q, 25), 'egsh', R=D); n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 46) + n @ np.array([x, y, z], float)
    c.blob(v(0, 2), (26.6, 40, 24.6), 'egpl', R=n); c.hull(v(0, 0), drum(3.4, 28.4, 40), 'goldn', R=n)
    # the scale on its belt, and an arrow that says when
    for i in range(12): a = np.radians(30 * i + p['turn']); np.sin(a) > -.1 and c.tube([v(28.6 * np.cos(a), -2, 28.6 * np.sin(a)), v(28.6 * np.cos(a), 2.4, 28.6 * np.sin(a))], [1.1 if i % 3 else 1.8], 'inkn')
    c.poly([v(-4, -7, 28.6), v(4, -7, 28.6), v(0, -1, 29.4)], 'headm', normal=(0, 0, 1)); c.blob(v(0, 42), (6, 4, 6), 'goldn', R=n)
    h = lambda x, y: v(-6 + x, 18 + y, 24.4 * np.sqrt(max(.1, 1 - ((x - 6) / 27) ** 2 - ((16 + y) / 41) ** 2))); look(c, h, p, 0, 1, 3, 7, 0.); lips(c, h, p, 0, -7, 3.4)
    if p['eyes'] in ('open', 'shut'): [c.tube([h(4 * s, 7), h(11 * s, 8.6)], [1.2, .8], 'inkn') for s in (-1, 1)]
    for r in range(3 if p['ring'] else 0): [c.tube([v(s * (32 + 5 * r) * np.cos(a), 34 + (22 + 4 * r) * np.sin(a)) for a in (-.3, 0, .3)], [1.3], 'goldn') for s in (-1, 1)] if r < 2 else 0
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(24 * s, 38, 4), b, 'inkn', (3, 2.8, 2.6), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(22, 88, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """rings: it is done, and everybody may hear it."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-8, la=(-24, 62), eyes='fierce', pos=(8, 0, 0), turn=-40.), dict(lean=16, la=(-62, 46), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, turn=20.), dict(la=(-54, 84), ra=(54, 84), hop=5., eyes='wide', mouth=.8, turn=90., ring=1.), dict(lean=19, hop=5., la=(-60, 30), ra=(16, 72), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., ring=1.), dict(lean=-12, eyes='shut'), (dict(la=(-18, 46), ra=(12, 46), eyes='shut'), dict(la=(-11, 50), ra=(5, 50), eyes='glad')), dict(lean=-7, squash=.86, eyes='shut', la=(-38, 14), ra=(34, 14)), lambda t: dict(turn=30 * t, nod=1.5 * s(t))); F['rings'] = [REST | dict(ring=1., eyes='glad', mouth=.7, nod=n, la=(-30, 34), ra=(28, 34)) for n in (-4, 4)]; return F
