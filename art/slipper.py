"""Slipper: plaid, warm, and all alone. It walks like somebody who does not want to wake anybody, and it slaps like a slipper."""
from threeships import *

W, H, OX, OY = SIZE = (150, 126, 78, 12)
MATS = SHIPS
# tilt: how far its toe is raised, foot: the point that it turns around, 1 the heel, -1 the toe. curl: how far the tip is rolled up
REST = BASE | dict(lean=0, big=0., tilt=0., foot=1., bend=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.2 + .14 * b, tip=-20); D = T @ rot('z', -p['tilt']); a = np.array([18. * p['foot'], 2, 0]); o = g(18 * p['foot'], 2 + p['hop']); h = lambda x, y, z=0.: o + D @ (np.array([x, y + (max(-x - 2, 0) / 20) ** 2 * p['bend'], z], float) - a)
    P = [(-25, .55), (-19, .86), (-10, 1), (0, .86), (9, .80), (18, .86), (23, .6)]                                                     # its sole
    for (x, k), (y, l) in zip(P, P[1:]): c.poly([h(x, 0, 12 * k), h(y, 0, 12 * l), h(y, 4, 12 * l), h(x, 4, 12 * k)], 'cork', normal=D @ np.array([0, 0, 1.]), new=False)
    c.blob(h(-24, 2.4, 0), (3, 2.6, 6), 'cork', R=D, new=False)
    c.new(); c.blob(h(-12, 9, 0), (14, 9.4, 12), 'plaid', R=D, new=False); c.blob(h(-2, 12, 0), (13, 11, 11.4), 'plaid', R=D, new=False); c.blob(h(12, 11, 0), (12, 10, 10.6), 'plaid', R=D, new=False); c.tube([h(14, 10, 0), h(17, 20, 0)], [10, 8.6], 'plaid', new=False)
    for x in (-20, -12, -4, 4, 12, 20):                                       # the pattern is not quite straight, for it has been washed often
        [c.mark(h(x + .12 * y, y, 13), 1.4 if q else -1.6, 14) for y in np.arange(5, 22, .5) for q in (0, 1) if q == 0 or int(y) % 2]
    for y in (8, 14): [c.mark(h(x, y, 13), -1.6, 14) for x in np.arange(-24, 24, .5)]
    for i, t in enumerate(np.linspace(0, 6.283, 15)[:-1]): c.blob(h(9 + 12.4 * np.cos(t), 22 + 2.4 * np.cos(t) + 1.2 * (i % 2), 9 * np.sin(t)), (4.4, 4, 4.2), 'fleece', new=i == 0)
    c.blob(h(9, 23, 0), (9, 1.6, 6), 'ink'); [c.blob(h(9 + 12.4 * np.cos(t), 22 + 2.4 * np.cos(t), 9 * np.sin(t)), (4.4, 4, 4.2), 'fleece', new=False) for t in (.5, 1.0, 1.6, 2.2, 2.7)]
    c.blob(h(-9, 20, 2), 5., 'fleece'); [c.mark(h(-9 + x, 20 + y, 8), -1, 5) for x, y in ((-2, 1), (1, 2), (0, -2), (3, -1))]                        # a ball of wool on the instep
    if b: c.tube(bezier([h(-22, 8), h(-34, 8), h(-38, 22), h(-28, 26)], 9), [7, 5.6, 4, 2.6], 'plaid', new=False); c.blob(h(-27, 25, 0), 4, 'gold'); c.mark(h(-27, 23, 5), INK, 8); c.hull(h(9, 28, 0), drum(3.4, 10.6, 20, 11.6), 'fleece', R=D)      # the left one: a step ahead, and one hears it
    e = lambda x, y: h(x - 15, y + 11, 13); eyes(c, e, 5, p['eyes']); smile(c, lambda x, y: e(x, y - 5.4), p['mouth'], 2.2, glum=p['eyes'] == 'open')
    if p['sleep'] >= 0: sleepy(c, h(4, 36, 4), p['sleep'])
    return f.finish(MATS, h(-24, 6), h(-26, 4), h(20, 14))


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), tilt=52, eyes='fierce'), dict(pos=(14, 0, 0), tilt=-10, foot=-1., eyes='fierce', mouth=1., bend=3), dict(pos=(-8, 0, 0), hop=14, tilt=64, eyes='fierce'), dict(pos=(18, 0, 0), tilt=-24, foot=-1., eyes='fierce', mouth=1.),
        dict(pos=(-9, 3, 0), tilt=24, eyes='shut', mouth=1.), (dict(tilt=18, eyes='glad'), dict(tilt=0, eyes='glad')), dict(tilt=88, foot=1., hop=9, eyes='shut'), lambda t: dict(tilt=5 + 5 * s(t), bend=1.5 + 1.5 * s(t + .2)), dict(look=[dict(tilt=14, eyes='wide')] * 2))
