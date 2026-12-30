"""Lifebuoy: a life ring with arms and far too much zeal. It has never saved anybody, so it is in a hurry."""
from smallstuff import *

W, H, OX, OY = SIZE = (192, 140, 100, 12)
MATS = STOVE | {'ring': (R('9ca0b8', 'd8dce8', 'fcfcff', 'ffffff'), .5, .02), 'band': (R('a84c10', 'e87c24', 'fcac50', 'ffe0a0'), .5, .02), 'rope_': (R('6c5030', 'b08c50', 'e8cc88', 'fff4c8'), .05, .06)}
REST = BASE | dict(lean=0, la=(-40, 40), ra=(38, 40), step=0., hop=0., roll=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); q = p['squash']; o = g(0, 12 + p['hop'] + 32 * q); k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float); a0 = np.radians(p['roll'])
    for s in (-1, 1): b = g(11 * s + 9 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(11 * s, -26), b], [3], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'tealw')
    for i in range(8): t = np.linspace(a0 + i * .7854 - .3927, a0 + i * .7854 + .3927, 7); c.tube([k(23 * np.cos(a), 23 * np.sin(a)) for a in t], [10], 'band' if i % 2 else 'ring', new=i == 0)
    for i in range(4): t = a0 + np.linspace(i * 1.5708 + .3927, i * 1.5708 + 1.178, 7); c.tube([k((33 + 5 * np.sin((a - t[0]) / (t[-1] - t[0]) * 3.1416)) * np.cos(a), (33 + 5 * np.sin((a - t[0]) / (t[-1] - t[0]) * 3.1416)) * np.sin(a), 2) for a in t], [1.3], 'rope_')
    h = lambda x, y: k(-3 + x, 22 + y, 9.8 - .02 * x * x); look(c, h, p, 0, 1, 3, 6.4, .4); m = lambda x, y: k(-3 + x, -20 + y, 9.8 - .02 * x * x); lips(c, h, p, 0, -5.4, 3); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(30 * s, 2, 3), b, 'inkn', (3, 2.8, 2.6), 'whitew', 5.4); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(28, 36, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """waves: come a bit closer to the edge."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-8, la=(-24, 60), eyes='fierce', pos=(8, 0, 0), roll=-50.), dict(lean=13, la=(-66, 46), eyes='wide', pos=(-14, 0, 0), step=1., mouth=.5, roll=40.), dict(la=(-42, 86), ra=(42, 86), hop=5., eyes='wide', mouth=.8, roll=22.), dict(lean=15, hop=4., la=(-60, 34), ra=(-46, 56), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., roll=90.), dict(lean=-11, eyes='shut'), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-11, 44), ra=(4, 44), eyes='glad')), dict(lean=-6, squash=.76, eyes='shut', la=(-38, 12), ra=(36, 12)), lambda t: dict(hop=1.4 + 1.4 * s(2 * t))); F['waves'] = [REST | dict(la=(-40, 66 + d), mouth=.6, eyes='wide') for d in (0, 10)]; return F
