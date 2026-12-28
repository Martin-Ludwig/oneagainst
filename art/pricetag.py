"""Price Tag: it has come off something and still knows what that was worth."""
from evenfield import *

W, H, OX, OY = SIZE = (150, 136, 80, 12)
MATS = EVEN
REST = BASE | dict(lean=0, big=0., la=(-23, 24), lb=(22, 22), swing=0., rise=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-20); t = p['phase'] * 6.283; pin = g(2 - .2 * p['swing'], 84 + p['rise'], 0); D = T @ rot('z', p['swing']); h = lambda x, y, z=0.: pin + D @ np.array([x, y - 84, z], float)
    hole = h(0, 57, 1); s = np.sin(t)
    c.tube(bezier([hole + D @ np.array([0, 0, 2.]), h(-9, 70, 4), h(-7 + s, 88, 2), h(4, 90, 0), h(11 - s, 84, -2), h(4, 68, -4), hole + D @ np.array([0, 0, -2.])], 25), [1.5], 'honey')                              # the loop it hung by
    pts = lambda z: [h(x, y, z) for x, y in ((-17, 10), (17, 10), (17, 50), (8, 63), (-8, 63), (-17, 50))]
    c.hull(h(0, 36, 0), [((0, 0, 1), 2), ((0, 0, -1), 2), ((1, 0, 0), 17), ((-1, 0, 0), 17), ((0, 1, 0), 27), ((0, -1, 0), 26), ((.82, .57, 0), 22.2), ((-.82, .57, 0), 22.2)], 'honey', R=D)
    c.hull(h(0, 35, 1.4), [((0, 0, 1), 1.6), ((0, 0, -1), 1), ((1, 0, 0), 14.6), ((-1, 0, 0), 14.6), ((0, 1, 0), 25), ((0, -1, 0), 22.6), ((.82, .57, 0), 20), ((-.82, .57, 0), 20)], 'bloom', R=D)
    ring(c, h(0, 56, 3.4), D[:, 0], D[:, 1], 3.6, 1.4, 'honey', 21); eyes(c, lambda x, y: h(x, 42 + y, 4), 6, p['eyes']); m = p['mouth']; [c.mark(h(x, 34.4 - (abs(x) < 2) - m * 2 * (abs(x) < 2), 4), INK, 6) for x in range(-3, 4)]
    for y, w in ((24, 9), (17, 5)): c.hull(h(0, y, 3.2), slab(w, 1.7, .5), 'mintp', R=D)                                                                                                   # what it costs has been crossed out twice
    c.hull(h(0, 24, 3.9), slab(11, .8, .4), 'plum', R=D @ rot('z', 12))
    for q in (-1, 1): ft = f.o + T @ np.array([8 * q - .5 * p['swing'], 2.4 + p['hop'] + max(0, p['rise']) * .6, 4]); c.tube([h(7 * q, 11, 0), lerp(h(7 * q, 11, 0), ft, .5) + T @ np.array([0, 0, 2.]), ft], [1.6], 'honey'); c.blob(ft, (4.6, 2.8, 4.4), 'honey', R=T)
    for q, e in ((-1, p['la']), (1, p['lb'])): mitten(c, g, (*e, 10), tuple(np.linalg.solve(T, h(16 * q, 33, 1) - f.o)), (2 * q, -4, 3), (1.5, 1.4), 'honey', 'mintp', T)
    if p['sleep'] >= 0: sleepy(c, h(10, 60, 6), p['sleep'])
    return f.finish(MATS, g(*p['la'], 11), g(*p['la'], 11), g(*p['lb'], 11))


def frames(): return acts(REST, dict(pos=(-6, 0, 0), swing=14, la=(-2, 44), lb=(26, 26), eyes='fierce'), dict(pos=(9, 0, 0), swing=-14, la=(-38, 30), eyes='fierce', mouth=1.), dict(pos=(-6, 4, 0), swing=30, rise=6, la=(2, 50), lb=(36, 34), eyes='fierce'), dict(pos=(4, 2, 0), swing=-40, rise=5, la=(-14, 48), lb=(10, 26), eyes='fierce', mouth=1.),
    dict(pos=(-7, 0, 0), swing=22, la=(-14, 48), lb=(34, 40), eyes='shut', mouth=1.), (dict(la=(-13, 28), lb=(12, 28), eyes='glad'), dict(la=(-4, 29), lb=(3, 29), eyes='glad')), dict(rise=-9, swing=8, la=(-22, 10), lb=(26, 10), eyes='shut'), lambda t: dict(swing=4 * np.sin(6.283 * t)))
