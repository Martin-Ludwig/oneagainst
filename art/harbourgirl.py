"""The Harbour girl: a young seal in an oilskin that will fit her in two years. She lights the lamps, and she says good evening to every one of them."""
from harbour import *

W, H, OX, OY = SIZE = (120, 128, 58, 12)
MATS = HARBOUR
REST = BASE | dict(tilt=0., lean=0, la=(-22, 30), lb=(19, 24), lit=1., pole=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-18); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); G = facing(c)
    for s in (-1, 1): c.blob(h(8 * s, 3, 5), (8.4, 3.4, 10), 'tar', R=T @ rot('y', 12 * s))
    c.new(); [c.blob(h(0, y), (r, 8, r * .8), 'oilsk', R=T, new=False) for y in np.arange(14, 39, 2) for r in [np.interp(y, (14, 22, 30, 38), (20, 18, 15, 12))]]; c.tube([h(19.6 * np.sin(a), 9, 15.6 * np.cos(a)) for a in np.linspace(-1.6, 1.6, 17)], [2.6], 'oilsk'); c.tube([h(0, y, 16.6 - .24 * (y - 12)) for y in (10, 24, 38)], [1.2], 'mustard'); [c.blob(h(4, y, 17 - .2 * (y - 12)), 1.7, 'tar') for y in (16, 25, 34)]
    D = T @ rot('z', p['tilt']); o = h(0, 55, 2); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); c.tube([h(12 * np.sin(a), 42, 10 * np.cos(a)) for a in np.linspace(-1.8, 1.8, 13)], [3.8], 'teal')
    c.blob(k(0, 0), (17, 15.4, 15), 'sealf', R=D); c.blob(k(0, 13, -2), (15, 8, 14), 'oilsk', R=D); c.hull(k(0, 9.6, -2), drum(1.4, 21, 26, 18), 'oilsk', R=D @ rot('x', -6) @ rot('z', -4))                                   # a hat with a brim behind which one can hide
    for s in (-1, 1): c.blob(k(4 * s, -5, 13), (5.4, 4, 4), 'snowm', R=D); [c.tube([k(6 * s, -5, 16), k(15 * s, -4 + 3 * i, 15)], [.6, .3], 'tar') for i in (-1, 0)]
    c.blob(k(0, -2, 17), (3, 2, 1.8), 'nose', R=D); look(c, lambda x, y: k(x, 2.4 + y, 14), 7.4, p['eyes'], (2.7, 3.4)); snout(c, lambda x, y: k(x, -4.4 + y, 17.4), p['mouth'], 2.6)
    E = []
    for s, e, z in ((1, p['lb'], 12), (-1, p['la'], 14)): a = h(11 * s, 34, 5); t = g(e[0], e[1], z); m = lerp(a, t, .5) + G @ np.array([3 * s, -4, 3]); c.tube(bezier([a, m, t], 9), [5.4, 4.8], 'oilsk'); d = t - m; d = d / (np.linalg.norm(d) + 1e-6); c.blob(t + d * 4, (4.4, 5, 3.6), 'sealf'); E.append(t + d * 4)
    A = E[1]
    if p['pole']: tp = A + G @ np.array([-5, 44, 0]); c.tube([A + G @ np.array([3, -30, 0]), tp], [1.5], 'planks'); c.tube([tp, tp + G @ np.array([-9, 3, 0])], [1.3], 'gold'); D2 = G; v = tp + G @ np.array([-9, 2, 0]); lamp_(c, lambda x, y, z=0.: v + D2 @ np.array([x, y, z], float), D2, .95, p['lit'])
    return f.finish(MATS, A, A, E[0])


def frames():
    s = lambda t: np.sin(6.283 * t); F = {'idle': [REST | dict(tilt=2 * s(i / 6), squash=1 + .015 * s(i / 6), phase=i / 6) for i in range(6)]}
    F['talk'] = [REST | dict(mouth=.6 * (i % 2), tilt=-5, lb=(24, 34)) for i in range(4)]; F['glad'] = [REST | dict(eyes='glad', lb=(20, 40 + 4 * i)) for i in range(2)]; F['whisper'] = [REST | dict(lb=(-9, 46), lean=7, eyes='open', tilt=6)]; return F
