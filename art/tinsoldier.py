"""Tin Soldier: he has guarded one small room for twenty years. His sabre is a pin, and his feet stand on one piece of tin."""
from nest import *

W, H, OX, OY = SIZE = (176, 142, 96, 12)
MATS = NEST | {'tincoat': (R('14283c', '24506c', '3c84a0', '7cc0d0', 'd0f0f4'), 1., .02), 'tinhat': (R('0c1424', '1c2c44', '34506c', '6c90ac', 'b0d0dc'), .9, .02)}
REST = BASE | dict(lean=0, la=(-26, 62), pin=62., hop=0., tag=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); L = T @ rot('z', p['lean']); o = g(0, p['hop'] * 7); k = lambda x, y, z=0.: o + L @ np.array([x, y * p['squash'], z], float)
    c.hull(k(0, 3), drum(3, 20, 28, 18), 'leaf', R=L); c.hull(k(0, 6.4), drum(.8, 18, 28), 'goldn', R=L)
    [c.tube([k(5.4 * s, 7, 0), k(5 * s, 28, 0)], [4.8, 5], 'creamw') for s in (-1, 1)]; [c.blob(k(5.4 * s - 2, 9, 3), (6.4, 3.4, 5), 'tinhat', R=L) for s in (-1, 1)]
    c.tube([k(0, 28), k(0, 44), k(0, 58)], [12, 12.4, 11], 'tincoat'); c.hull(k(0, 31), drum(2, 13.2, 26), 'goldn', R=L); c.poly([k(-9, 57, 10), k(-1, 35, 13), k(9, 57, 8), k(9, 53, 9), k(0, 31, 13), k(-9, 53, 11)], 'creamw', normal=(0, 0, 1)); c.blob(k(-.6, 43, 13.6), 3, 'goldn')
    # the key in his back belongs to nobody any more
    c.tube([k(10, 44, -6), k(20, 44, -8)], [2], 'goldn'); [c.hull(k(23, 44 + 5 * s, -8), disc(1.4, 5, 16), 'goldn', R=L @ rot('y', 90)) for s in (-1, 1)]
    ends(c, k(12, 55, 4), k(15, 36, 12), 'tincoat', (4.6, 4.2, 4), 'creamw', 4.2, L @ np.array([5, 0, 3])); [c.hull(k(12 * s, 57, 2), drum(1.6, 7, 16), 'goldn', R=L) for s in (-1, 1)]
    # head and the high hat with its strap
    q = lambda x, y, z=0.: k(0, 69) + L @ rot('z', .5 * p['nod']) @ np.array([x, y, z], float); c.blob(q(0, 0), (13, 12, 12), 'skinn', R=L); D = L @ rot('z', .5 * p['nod']); c.tube([q(0, 11), q(0, 22), q(1, 34)], [12.4, 13.4, 11.6], 'tinhat'); c.hull(q(-9, 10.6, 2), slab(8, 1.2, 9, .8), 'goldn', R=D @ rot('z', 12)); c.hull(q(-4, 20, 13), disc(1.6, 5.6, 18), 'goldn', R=facing(c) @ rot('y', 90)); c.tube([q(-4, 27, 12), q(-3, 40, 8), q(0, 47, 4)], [2, 3.4, 1.6], 'creamw')
    h = lambda x, y: q(-3 + x, y, 11.8 - .02 * x * x); look(c, h, p, 0, 0, 1.9, 4.6, .4); lips(c, h, p, 0, -5.4, 1.8, .03); [c.blob(h(x, -3.2), 1.6, 'blush') for x in (-7, 6.4)]
    e = k(*p['la'], 14); ends(c, k(-11, 55, 4), e, 'tincoat', (4.6, 4.2, 4), 'creamw', 4.4, L @ np.array([-3, -5, 4])); a = np.radians(p['pin'] + 90); d = L @ np.array([np.cos(a), np.sin(a), 0]); c.tube([e - d * 5, e + d * 40, e + d * 50], [1.2, 1.1, .3], 'silvern'); c.blob(e - d * 6, 3.6, 'mint')
    if p['tag']: c.tube([k(4, 26, 12), k(16, 17, 14)], [.5], 'goldn'); c.hull(k(18, 14, 15), slab(6.4, 4, .8, .6), 'papern', R=L @ rot('z', -14))
    if p['sleep'] >= 0: sleepy(c, k(6, 118, 4), p['sleep'])
    return f.finish(MATS, e, e + d * 44, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(la=(-16, 74), pin=10, lean=-8, eyes='fierce'), dict(la=(-30, 52), pin=96, lean=12, pos=(-18, 0, 0), eyes='fierce', hop=.6), dict(la=(-14, 92), pin=-10, lean=-8, eyes='fierce', nod=-8), dict(la=(-34, 48), pin=92, lean=22, pos=(-26, 0, 0), eyes='fierce', mouth=1., hop=1.), dict(lean=-14, eyes='shut', pin=40), (dict(la=(-11, 74), pin=0, eyes='shut'), dict(la=(-11, 74), pin=0, eyes='glad')), dict(lean=24, eyes='shut', pin=110, la=(-24, 44)), lambda t: dict(lean=1.4 * s(t), pin=62 + 3 * s(t)))
