"""Soap Bubble: very sure of itself. It carries the ring it was blown through like a walking stick.

pop: 0 to 1, how close it is to bursting."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 148, 96, 12)
MATS = STOVE | {'bub': (R('5c74b4', '8cb4e0', 'b8e0f4', 'e0f8fc', 'ffffff'), 1.3, .02), 'bubp': (R('8c6cc0', 'c09ce4', 'e4c8f8', 'fcecff'), .8, .02), 'bubg': (R('4c9c9c', '84d4c0', 'c0f4dc', 'f0fff4'), .8, .02), 'foamf': (R('8c9cc8', 'c0d0ec', 'e8f4fc', 'ffffff'), .1, .08)}
REST = BASE | dict(lean=0, la=(-44, 30), ra=(36, 40), step=0., hop=0., pop=0., wand=80.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; w = 1 + .10 * p['pop'] + .5 * (1 - q); k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x * w, y * q, z], float); r = 33
    for s in (-1, 1): b = g(12 * s + 6 * p['step'] * s, 4 + .5 * p['hop'], 4); c.blob(b, (8, 5, 6), 'foamf'); c.blob(b + np.array([4 * s, 1, 2]), (4, 3.4, 4), 'foamf')
    o = k(0, 44); c.blob(o, (r * w, r * q * (1 + .05 * p['pop']), r * .9), 'bub', R=D); S = lambda a, b: o + D @ np.array([r * w * 1.0 * np.cos(b) * np.sin(a), r * q * np.sin(b), r * .92 * np.cos(b) * np.cos(a)])
    for m, b0, a0, a1 in (('bubp', .92, -.7, .8), ('bubg', -.72, -.4, 1.), ('bubp', -.95, -.6, .7)): c.tube([S(a, b0 + .10 * np.sin(a * 2.2)) for a in np.linspace(a0, a1, 12)], [.6, 2.6, 2.8, 2., .5], m, new=False)
    h = lambda x, y: S((-5 + x) / r, (6 + y) / r); look(c, h, p, 0, 2, 3., 8.6, .8); lips(c, h, p, 0, -8.4, 4.)
    [c.tube([h(8.6 * s - 4.4, 9 + (s > 0) * 2.4), h(8.6 * s, 10.6 + (s > 0) * 2.4), h(8.6 * s + 4.4, 9.4 + (s > 0) * 2.4)], [.9, 1.5, .9], 'navyw') for s in (-1, 1)]
    [c.blob(S(-.55, .62) + D @ np.array([0, 0, 1.]), (5.4, 3.4, 2), 'whitew', R=D @ rot('z', 30)), c.blob(S(-.86, .30), (2.4, 2.6, 2), 'whitew')]
    c.blob(k(-3, 76), (9, 5, 8), 'foamf'); c.blob(k(4, 79), (6, 5, 6), 'foamf'); c.blob(k(0, 84), 4, 'foamf'); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 15); ends(c, k(29 * s, 42, 6), b, 'bubp', (3.4, 3, 3), 'foamf', 5.4); H_.append(b)
    B = T @ rot('z', p['wand'] - 90); a = H_[0]; c.tube([a + B @ np.array([0, y, 3]) for y in (-24, 26)], [1.8], 'plumw'); c.tube([a + B @ np.array([9 * np.cos(t), 35 + 9 * np.sin(t), 3]) for t in np.linspace(0, 6.283, 21)], [1.9], 'plumw')
    if p['sleep'] >= 0: sleepy(c, k(24, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(la=(-28, 48), wand=110, lean=-9, eyes='fierce', pos=(8, 0, 0), hop=4.), dict(la=(-66, 40), wand=172, lean=12, eyes='fierce', pos=(-14, 0, 0), step=1., hop=6.), dict(la=(-40, 78), wand=90, ra=(38, 66), pop=1., eyes='shut', mouth=.6, hop=8.), dict(la=(-68, 34), wand=186, lean=16, eyes='shut', mouth=1.1, pos=(-16, 0, 0), hop=8., pop=.4), dict(lean=-12, eyes='wide', mouth=.5, pop=.6), (dict(la=(-22, 38), ra=(12, 40), wand=70, eyes='shut'), dict(la=(-16, 42), ra=(6, 42), wand=70, eyes='glad')), dict(lean=-5, squash=.70, eyes='shut', la=(-50, 14), ra=(48, 14), wand=174), lambda t: dict(hop=2 + 2 * s(t)))
