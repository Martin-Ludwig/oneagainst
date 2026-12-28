"""The Squeaky Door: the last but one door of the night train. She has stayed shut for six years so that nobody wakes up, and she says sorry before she moves."""
from nighttrain import *

W, H, OX, OY = SIZE = (188, 186, 98, 12)
MATS = TRAIN
REST = BASE | dict(tilt=0., lean=0, open=0., shake=0., bump=0., handle=0., lunge=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.14, tip=-14); q = p['squash']; h = lambda x, y, z=0.: g(x + p['shake'] * (1.4 if y > 60 else -.6), y * q, z)
    # the frame: two posts, a round top, and behind it the next car with one light
    for s in (-1, 1): c.hull(h(34 * s, 56, -4), slab(6, 56 * q, 9, 1.6), 'livery', R=T); c.tube([h(34 * s, 6, 6), h(34 * s, 106, 6)], [1.4], 'gold'); c.hull(h(34 * s, 3, 0), slab(8, 3.4, 12, 1), 'silver', R=T)
    c.hull(h(0, 116, -4), slab(41, 8, 10, 3), 'livery', R=T); c.tube([h(-38, 110, 7), h(38, 110, 7)], [1.6], 'gold'); c.hull(h(0, 117, 7), slab(14, 4.6, 1, 1), 'creamw', R=T); [c.hull(h(x, 117, 8.4), slab(.9, 2.6, .4, .2), 'night', R=T) for x in (-6, -2, 2, 6)]
    c.hull(h(0, 2, -2), slab(30, 2, 9, .6), 'silver', R=T)
    a = p['open']
    if a > .06: c.hull(h(0, 57, -9), slab(28, 53 * q, 1, .6), 'night', R=T); c.hull(h(3, 84, -7), disc(1, 7, 20), 'glowy', R=T @ rot('y', 90)); c.tube([h(-24, 26, -7), h(24, 26, -7)], [1.4], 'gold')
    # she herself hangs in her two hinges on the right
    D = T @ rot('y', 74 * a) @ rot('z', p['tilt']); O = h(27, 4, 4); k = lambda x, y, z=0.: O + D @ np.array([x - 27, (y - 4) * q, z], float); hw = 26.4
    c.hull(k(0, 57), slab(hw, 52.6 * q, 3.2, 1.4), 'doorw', R=D); [c.tube([k(*u, 3.6), k(*v, 3.6)], [1.2], 'gold') for u, v in (((-21, 10), (21, 10)), ((21, 10), (21, 42)), ((21, 42), (-21, 42)), ((-21, 42), (-21, 10)))]; [c.mark(k(x, y, 3.6), -1, 3) for x in (-7, 7) for y in np.arange(12, 41, .5)]
    for y in (22, 92):                                                         # the hinges: large, of brass, and one of them is to blame
        c.hull(k(27, y, 2), drum(6, 3.4, 14), 'gold', R=D); c.hull(k(18, y, 4), slab(8, 2.6, .8, .6), 'gold', R=D); c.blob(k(27, y + 7.4, 2), 2.6, 'gold')
    # two round windows are her eyes, behind them the light of the corridor
    for s in (-1, 1): c.hull(k(11.4 * s - 1, 80, 3.6), disc(1.4, 11, 28), 'gold', R=D @ rot('y', 90)); c.hull(k(11.4 * s - 1, 80, 5), disc(.7, 8.8, 26), 'glowy', R=D @ rot('y', 90))
    e = p['eyes']; face = lambda x, y: k(x - 1, 80 + y, 7.4)
    if abs(a) < .9:
        if e in ('shut', 'glad'):
            for s in (-1, 1): c.hull(k(11.4 * s - 1, 80, 5.6), disc(.7, 8.8, 26), 'doorw', R=D @ rot('y', 90))
        look(c, face, 11.4, e, (3., 4.), brow=4.4, worry=1. if e != 'fierce' else .5); m = p['mouth']; H_ = lambda x, y, z=0.: k(-2 + x, 58 + y, 4 + z)
        c.tube(bezier([H_(-9, 1), H_(-5, -3.4 - 3 * m, 3), H_(5, -3.4 - 3 * m, 3), H_(9, 1)], 9), [1.9], 'gold'); [c.blob(H_(9 * s, 1), 2.6, 'gold') for s in (-1, 1)]                                   # her handle is a small worried mouth
        if m > .5: c.blob(H_(0, 1, 0), (4, 3, 1), 'nose')
    c.hull(k(0, 26, 4), slab(12, 6, .8, 1), 'creamw', R=D); [c.tube([k(x0, y, 5), k(x1, y, 5)], [.7], 'livery') for x0, x1, y in ((-8, 8, 28), (-8, 3, 24.4))]                                                          # a sign that begs one's pardon
    if p['bump'] > 0: [c.tube([h(47 + 5 * i, 90 + 6 * u, 6), h(53 + 7 * i, 90 + 11 * u, 6)], [1.2], 'creamw') for i in range(2) for u in (-1, 0, 1)]
    if p['sleep'] >= 0: sleepy(c, k(6, 102, 6), p['sleep'])
    return f.finish(MATS, k(-22, 50, 6), k(-22, 50, 6), k(20, 50, 6))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(open=.34, eyes='shut', mouth=.4), dict(open=-.42, lunge=1.4, tilt=3, pos=(-4, 0, 0), eyes='shut', mouth=1.), dict(open=.62, eyes='fierce', mouth=.6), dict(open=-.80, lunge=2.2, tilt=5, pos=(-8, 0, 0), eyes='shut', mouth=1.),
             dict(pos=(6, 0, 0), lean=-5, tilt=-3, eyes='shut', mouth=.5), (dict(open=.10, eyes='glad'), dict(open=0., eyes='glad')), dict(open=.10, tilt=-5, lean=-2, squash=.98, eyes='shut'), lambda t: dict(tilt=.5 * s(t)))
    F['tremble'] = [REST | dict(shake=(1, -1)[i % 2], bump=1., eyes='wide', mouth=.6, open=.04 * (i % 2)) for i in range(4)]; F['open'] = [REST | dict(open=v, eyes='shut') for v in (.3, .7, 1., 1.)]; F['ajar'] = [REST | dict(open=1., tilt=.4 * s(i / 4)) for i in range(4)]; F['soft'] = [REST | dict(open=.18 * (i % 2), eyes='glad') for i in range(4)]; return F
