"""Bell Ringer: an old mountain goat who greets with the eyebrows, because greeting aloud is not done here. The bell around the neck wears a sock like all the others."""
from mountain import *

W, H, OX, OY = SIZE = (110, 128, 54, 12)
MATS = HUSH
REST = BASE | dict(lean=0, la=(-10, 27), lb=(10, 27), brow=0., ears=0., duck=0., tilt=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); h = lambda x, y, z=0.: g(x, y - 5 * p['duck'], z)
    for s in (-1, 1): boot(c, f.o + T @ np.array([6.4 * s, 2, 3]), T, 'plinth', 1.05); c.tube([h(6 * s, 14), f.o + T @ np.array([6.4 * s, 5, 1])], [3.8], 'firm')
    c.new(); [c.blob(h(0, y), (15 - .12 * abs(y - 22), 8, 12), 'plum', R=T, new=False) for y in range(16, 42, 4)]; c.hull(h(0, 13), drum(2.6, 15.4, 22), 'creamw', R=T); [c.blob(h(0, y, 12.6), 1.5, 'gold') for y in (20, 27)]
    c.hull(h(0, 44, 1), drum(4, 11.6, 20, 10.4), 'mustard', R=T); c.tube([h(7, 43, 9), h(9.4, 35, 12), h(9, 25, 13)], [3.4], 'mustard'); [c.tube([h(9 + d, 24, 13), h(9 + d, 20, 13)], [.8], 'creamw') for d in (-2, 0, 2)]
    c.tube([h(-6, 41, 10), h(-2, 37, 13)], [1], 'planks2'); c.hull(h(-2, 32.6, 14), drum(3.8, 4.4, 16, 2.6), 'teal', R=T); c.hull(h(-2, 29, 14), drum(1.2, 4.9, 16), 'creamw', R=T)                             # her bell is dressed, too
    D = T @ rot('z', p['tilt']); o = h(-1, 60, 2); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for s in (-1, 1):                                                         # two horns that bend back, and ears that lie flat when it gets loud
        c.tube(bezier([k(6 * s, 9, 0), k(10 * s, 20, -2), k(17 * s, 22, -7), k(20 * s, 12, -9)], 11), [3.8, 3.2, 1.8], 'plinth'); e = 5 - 9 * p['ears']; c.tube([k(10 * s, 3, -1), k(16 * s, e * .7, 0), k(20 * s, e, 0)], [2.8, 3, 1.4], 'dogw')
    c.blob(k(0, 1), (11.4, 11, 10), 'dogw', R=D); c.blob(k(-.6, -6, 6), (7.6, 6.6, 6.6), 'dogw', R=D, new=False); c.blob(k(-.8, -3.4, 12.2), (3, 2, 1.6), 'nose', R=D); snout(c, lambda x, y: k(-.8 + x, -5.4 + y, 12.4), p['mouth'], 2.6, 1.)
    c.tube([k(-1, -11, 7), k(-1.4, -17, 9), k(-.4, -22, 8)], [3.6, 3, .8], 'creamw'); look(c, lambda x, y: k(-.4 + x, 2.6 + y, 9.4), 5, p['eyes'], (1.7, 2.3))
    for s in (-1, 1): y = 7.4 + 4 * p['brow']; c.tube([k(2.2 * s - .4, y - .6, 9.6), k(5.4 * s - .4, y + 1.6, 9), k(9.4 * s - .4, y - .8, 6)], [1.9, 2.2, 1.2], 'creamw')                                  # brows as other people have hats
    A, B = (mitten(c, h, (*p[n], 11 if abs(p[n][0]) > 8 else 14), (13 * q, 38, 1), (q * 4, -4, 2), (4.4, 3.8), 'plum', 'mustard', T, .82) for n, q in (('la', -1), ('lb', 1)))
    if p['sleep'] >= 0: sleepy(c, k(16, 18, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return dict(idle=[REST | dict(brow=max(0, s(i / 4)), pos=(0, 0, 0)) for i in range(4)], hush=[REST | dict(la=(-7, 52), brow=.7, eyes='open'), REST | dict(la=(-7, 52), brow=1., eyes='shut')],
                ears=[REST | dict(la=(-15, 58), lb=(15, 58), ears=1., duck=1., eyes='shut')], ask=[REST | dict(brow=1., lb=(18, 34), tilt=-6)])
