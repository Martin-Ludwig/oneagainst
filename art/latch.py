"""Colonel Latch: a stoat, an upright line with a black dot beside it. He carries the keys, and he tries every door twice, also the open ones."""
from mountain import *

W, H, OX, OY = SIZE = (120, 110, 60, 12)
MATS = HUSH
REST = BASE | dict(lean=0, la=(-9, 20), lb=(7, 24), tail=0., step=0., deep=0., key=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .96, tip=-20); h = lambda x, y, z=0.: g(x, y - 22 * p['deep'], z); s = p['step']
    P = bezier([h(4, 7, -3), h(18, 3, -4), h(24, 12 + 5 * p['tail'], -4), h(22 + 3 * p['tail'], 30, -4)], 11); c.tube(P, [2.6, 3, 3.2], 'stoat'); c.tube([P[-2], P[-1], P[-1] + (0, 6, 0)], [3.6, 4.2, 1.4], 'nose')                     # the black tip is all that one sees of him in the snow
    for q in (-1, 1): c.tube([h(2.6 * q, 10, 0), h(3 * q + 9 * s * q, 2.4 + 2 * abs(s) * (q > 0), 2)], [2.6, 2.2], 'stoat'); c.blob(h(3 * q + 9 * s * q - 1.6, 2 + 2 * abs(s) * (q > 0), 3), (3.6, 1.8, 2.4), 'stoat', new=False)
    c.tube([h(0, 11), h(-.6, 24), h(0, 38), h(0, 46)], [6, 5.6, 5.2, 4.6], 'stoat'); c.tube([h(-5, 35, 4), h(0, 28, 6), h(5.4, 21, 4)], [1.5], 'navyh'); c.tube([h(-5.8, 18, 3), h(0, 16.6, 6), h(5.8, 18, 3)], [1.6], 'navyh')
    o = h(-1, 50, 1); k = lambda x, y, z=0.: o + T @ np.array([x, y, z], float)
    for q in (-1, 1): c.blob(k(5.4 * q, 6, -1.6), (2.6, 2.8, 1.6), 'stoat')
    c.blob(k(0, 0), (8, 7, 7), 'stoat', R=T); c.blob(k(-1, -2.4, 6), (4.4, 3.2, 4.4), 'stoat', R=T, new=False); c.blob(k(-1.4, -1.4, 10.4), 1.5, 'nose')
    c.hull(k(0, 8), drum(3.4, 7.2, 18, 8.6), 'navyh', R=T); c.hull(k(0, 11.6), drum(1, 9.2, 18), 'navyh', R=T); c.tube([k(-6.4, 4.8, 5), k(-1, 4, 9.4), k(6, 4.8, 5)], [1.3], 'nose'); c.blob(k(-.6, 8, 8), 1.7, 'gold')      # a cap that he gave himself
    eyes(c, lambda x, y: k(-.6 + x, .8 + y, 7.4), 3.6, p['eyes'])
    A, B = (mitten(c, h, (*p[n], 10), (5 * q, 35, 3), (q * 3, -3, 2), (2, 1.8), 'stoat', 'stoat', T, .55) for n, q in (('la', -1), ('lb', 1)))
    r = B + T @ np.array([1, -7, 3]); a = np.linspace(0, 6.283, 17); c.tube([r + T @ np.array([5 * np.cos(t), 5 * np.sin(t), 0]) for t in a], [1], 'keyb')          # the ring with all the keys
    for i, t in enumerate((-2.4, -1.75, -1.1)): d = np.array([np.cos(t), np.sin(t), .2 * i]); e = r + T @ (d * 5); c.tube([e, e + T @ (d * 9)], [1.2], 'keyb' if i != 1 else 'metalp'); c.tube([e + T @ (d * 8), e + T @ (d * 8 + (2.6, 0, 0))], [1.1], 'keyb' if i != 1 else 'metalp')
    if p['key'] > 0: D = T @ rot('x', 50 * p['key']); c.tube([A, A + T @ np.array([-11, 0, 2])], [1.4], 'metalp'); c.tube([A + T @ np.array([-10, 0, 2]), A + T @ np.array([-10, 0, 2]) + D @ np.array([0, -4, 0])], [1.4], 'metalp')
    if p['deep'] > 0: c.blob(g(0, 2, 6), (22, 9, 14), 'snowm'); c.blob(g(-14, 0, 10), (12, 6, 9), 'snowm', new=False); c.blob(g(15, 0, 9), (12, 7, 9), 'snowm', new=False)
    if p['sleep'] >= 0: sleepy(c, k(10, 14, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-3, 0, 0), lean=-8, la=(-8, 48), eyes='fierce'), dict(pos=(7, 0, 0), lean=12, la=(-20, 30), eyes='fierce', key=1.), dict(lean=-4, la=(-10, 52), lb=(12, 50), eyes='fierce'), dict(pos=(9, 0, 0), lean=16, la=(-22, 24), lb=(-12, 26), eyes='fierce'),
             dict(pos=(-4, 1, 0), lean=-14, la=(-16, 40), lb=(16, 40), eyes='shut'), (dict(la=(-6, 30), lb=(6, 32)), dict(la=(-2, 30), lb=(3, 32))), dict(pos=(0, -5, 0), squash=.8, lean=8, eyes='shut'), lambda t: dict(tail=.4 * s(t)))
    F['run'] = [REST | dict(lean=16, step=s(i / 4 + .125), tail=.5 * s(i / 4), pos=(0, 2 * (i % 2), 0), la=(-15 - 5 * s(i / 4), 30), lb=(12, 30)) for i in range(4)]
    F['lock'] = [REST | dict(lean=5, la=(-19, 30), key=u) for u in (.2, 1., .2, 1.)]                                     # twice, as always
    F['stuck'] = [REST | dict(deep=1., la=(-16, 46), lb=(15, 48 + 3 * s(i / 4)), eyes='fierce', tail=.4 * s(i / 4)) for i in range(4)]
    F['salute'] = [REST | dict(la=(-8, 49), eyes='shut'), REST | dict(la=(-8, 49))]; return F
