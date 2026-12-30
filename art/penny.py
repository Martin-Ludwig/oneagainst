"""Penny: a very small chick in a thin dress. She writes her own bill, and it is still quite short.

button: from the end of the act on a wooden button closes the dress. It sits crooked, and it has been sewn on with golden thread."""
from nest import *

W, H, OX, OY = SIZE = (92, 84, 48, 10)
MATS = NEST | {'chick': (R('8c5c1c', 'd0983c', 'f4cc64', 'fcecA4'.lower(), 'fffce0'), .1, .05), 'dressp': (R('54648c', '8c9cbc', 'bccce0', 'e4f0f8'), .05, .05), 'buttonp': (R('3c2018', '6c4028', 'a06c40', 'd0a070'), .3, .03), 'inkp': (R('24406c', '3c6ca0', '74a8d0'), .3, .02)}
REST = BASE | dict(lean=0, la=(-15, 17), ra=(15, 16), step=0., shiver=0., button=False, hold='')


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); st = p['step']; D = T @ rot('z', p['lean']); j = p['shiver']; k = lambda x, y, z=0.: g(j, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(5 * s + 4 * st * s, 2 + 3 * max(0, st * s), 4); c.tube([k(4 * s, 9), b], [1.5], 'billn'); [c.tube([b, b + T @ np.array([-5.4, -1, z])], [1.2, .7], 'billn', new=z == -2) for z in (-2, 0, 2)]
    c.blob(k(0, 18), (11.4, 11.4, 10.4), 'chick', R=D); c.hull(k(0, 14), drum(8, 14, 24, 9), 'dressp', R=D); c.hull(k(0, 6.6), drum(1, 14.4, 24), 'papern', R=D)
    [c.tube([k(-6 * s - 1, 21, 8), k(-4 * s - 1, 28, 6)], [1.5], 'dressp') for s in (-1, 1)]
    if p['button']: b = k(-3, 18.6, 13.4); c.blob(b, (4.4, 4.4, 1.8), 'buttonp', R=D @ rot('z', 18)); [c.mark(b + T @ np.array([x, .3 * x, 2.4]), hexc('fcd048'), 14) for x in np.arange(-1.6, 1.7, .3)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-1, 38) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (13.6, 12.6, 12.4), 'chick', R=n); [c.tube([v(1 + 2 * i, 11), v(-1 + 4 * i, 18 - abs(i))], [1.8, .6], 'chick') for i in (-1, 0, 1)]
    q = p['mouth']; c.tube([v(-4, -2, 12), v(-7, -3 + q, 17)], [2.8, .8], 'billn'); q > .1 and c.tube([v(-4, -4.4, 11), v(-6, -5.4 - 2 * q, 14.6)], [2, .7], 'billn')
    h = lambda x, y: v(-3 + x, 2 + y, 12.2 - .05 * x * x); look(c, h, p, 0, 1, 2.3, 6., .5); [c.blob(h(8.6 * s, -4), (2.4, 1.6, 1), 'blush') for s in (-1, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0] + j, e[1], 9); c.tube([k(9 * s, 24, 4), lerp(k(9 * s, 24, 4), b, .6) + T @ np.array([2 * s, -2, 1]), b], [3.4, 3, 1.8], 'chick'); H_.append(b)
    if p['hold'] == 'brush': c.tube([H_[0] + T @ np.array([3, -6, 2]), H_[0] + T @ np.array([-7, 11, 2])], [1.2], 'billn'); c.tube([H_[0] + T @ np.array([-7, 11, 2]), H_[0] + T @ np.array([-10.6, 17, 2])], [2.2, 1.], 'inkp')
    if p['hold'] == 'bill': c.hull(H_[0] + T @ np.array([-5, 4, 3]), slab(6.4, 8.4, .8, .4), 'papern', R=T @ rot('z', 10)); [c.mark(H_[0] + T @ np.array([-5 + x, y, 4.4]), hexc('5c6ca0'), 9) for y in (8, 5) for x in np.arange(-3.6, 3, .4)]
    if p['hold'] == 'bun': c.blob(H_[0] + T @ np.array([-4, 4, 4]), (6.4, 4.4, 4.6), 'gunp')
    if p['sleep'] >= 0: sleepy(c, v(12, 14, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """idle: she is cold. warm: no longer. waves: from the mast."""
    P = lambda **k: REST | k; s = lambda t: np.sin(6.283 * t); hug = dict(la=(-3, 23), ra=(5, 21)); B = dict(button=True)
    return dict(idle=[P(**hug, shiver=v, eyes='open' if i != 4 else 'shut', squash=.98) for i, v in enumerate((0., .6, 0., -.6, 0., .6))], talk=[P(**hug, mouth=1.), P(**hug)], paints=[P(hold='brush', la=a, nod=-6) for a in ((-20, 38), (-17, 33), (-22, 32), (-19, 36))], bill=[P(hold='bill', la=(-17, 22), nod=6), P(hold='bill', la=(-17, 22), nod=6, mouth=1.)], warm=[P(**B, squash=1 + .02 * s(i / 6), nod=2 * s(i / 6)) for i in range(6)], warm_talk=[P(**B, mouth=1.), P(**B)], looks=[P(**B, nod=16, la=(-9, 18), ra=(6, 18))], eats=[P(**B, hold='bun', la=(-9, 29), mouth=1., eyes='glad'), P(**B, hold='bun', la=(-12, 24), eyes='shut')], waves=[P(**B, la=(-19, a), eyes='glad', mouth=.6) for a in (36, 42, 36, 30)])
