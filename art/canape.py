"""Canapé: a small bite on a tray. It has been carried around all night, and its olive is higher than anybody needs."""
from nest import *

W, H, OX, OY = SIZE = (150, 150, 80, 12)
MATS = NEST | {'toast': (R('6c4018', 'a87030', 'dca854', 'f8d890'), .1, .10), 'creamc': (R('b0a0b0', 'e4d8d8', 'fcf8f0', 'ffffff'), .2, .04), 'salm': (R('b86c54', 'e89c74', 'fcc8a0', 'ffe8d0'), .4, .06), 'olive': (R('34441c', '5c7428', '94a840', 'ccd878', 'f4f8c0'), .8, .02), 'pimen': (R('a85c20', 'e4943c', 'fcc870'), .4, .02), 'dill': (R('24543c', '3c8454', '78b878'), .1, .05)}
REST = BASE | dict(lean=0, whip=0., step=0., tray=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); st = p['step']; D = T @ rot('z', p['lean']); o = g(0, 26); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); P = T @ rot('z', p['tray'])
    for s in (-1, 1): leg(c, g(8 * s, 24, 0), g(9 * s + 7 * st * s, 3 + 5 * max(0, st * s), 5 * s), 1.8, 'silvern', (6.4, 3, 4.6), 'inkn')
    c.hull(g(0, 25), drum(1.5, 34, 30, 31), 'silvern', R=P); c.hull(g(0, 26.8), drum(.8, 28, 30), 'flannell', R=P); [c.blob(g(0, 25) + P @ np.array([36 * s, 1, 0]), (4.6, 2, 7), 'silvern', R=P) for s in (-1, 1)]
    c.hull(k(0, 11), drum(9, 23, 26, 21), 'toast', R=D); c.hull(k(0, 21.6), drum(2.4, 22, 26, 20), 'creamc', R=D); [c.blob(k(20 * np.sin(a), 19.6, 20 * np.cos(a)), (4, 3.4, 4), 'creamc') for a in np.linspace(-1.3, 1.2, 6)]
    c.tube([k(-13, 27, 5), k(-3, 31, 7), k(8, 28, 6), k(14, 31, 2)], [5.4, 6.4, 6, 4.4], 'salm'); [c.tube([k(9, 28, -4), k(15 + 3 * i, 37 + 3 * i, -4 + 4 * i)], [1.4, .8], 'dill') for i in range(3)]
    w = p['whip']; t = np.linspace(0, 1, 9); s_ = [k(-1 - 30 * w * v * v, 28 + 48 * v - 14 * abs(w) * v * v, 0) for v in t]; c.tube(s_, [1.1], 'planks'); U = s_[-1] - s_[-2]; U = U / np.linalg.norm(U); c.blob(s_[-2] - U * 1, (9.4, 10.6, 9.4), 'olive'); c.blob(s_[-2] - U + (-7.4, 1.6, 5.6), (2.6, 3, 2.6), 'pimen'); c.blob(s_[-1] + U * 7, 1.6, 'planks')
    h = lambda x, y: k(-3 + x, 12 + y, 22.8 - .024 * x * x); look(c, h, p, 0, 1, 2.2, 7., .4); lips(c, h, p, 0, -5, 3.4); [c.blob(h(13 * s, -3), (2.6, 1.8, 1.6), 'blush') for s in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, k(16, 44, 4), p['sleep'])
    return f.finish(MATS, s_[-1], s_[-1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(whip=-.7, eyes='fierce', lean=-6, pos=(6, 0, 0)), dict(whip=1.15, eyes='fierce', lean=9, pos=(-16, 0, 0), step=1.), dict(whip=-1.05, eyes='fierce', lean=-10, tray=-5, step=-.6), dict(whip=1.5, eyes='shut', mouth=1., lean=14, tray=8, pos=(-24, 0, 0), step=1.), dict(whip=-.8, lean=-9, eyes='shut', tray=-7), (dict(whip=.2, eyes='glad'), dict(whip=-.2, eyes='glad', mouth=.7)), dict(whip=1.2, lean=7, squash=.86, eyes='shut'), lambda t: dict(whip=.12 * s(t), lean=1.4 * s(t)))
