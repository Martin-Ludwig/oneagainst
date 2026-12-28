"""Three passengers behind the ring. They are asleep, awake, or all three of them hiss. Their scarves go up to the nose, for that is the custom on this train."""
from nighttrain import *
from raster import Canvas

W, H, OX, OY = SIZE = (76, 96, 38, 8)
MATS = TRAIN
REST = BASE | dict(tilt=0., lean=0, kind=0, shh=0., breath=0.)
KINDS = (dict(coat='plum', scarf='mustard', hat='bobble', skin='planks', w=13.5, h=0.), dict(coat='teal', scarf='creamw', hat='cap', skin='furm' if 'furm' in TRAIN else 'dogw', w=17, h=-4.), dict(coat='livery', scarf='liner', hat='hood', skin='creamw', w=12, h=5.))


def draw(p):
    n = p['kind'] % 3; K = KINDS[n]; f, c, T, g = stand(p, SIZE, .96, tip=-10); h = lambda x, y, z=0.: g(x, y, z); w = K['w']; u = K['h']; br = 1 + .05 * p['breath']
    c.blob(h(0, 15), (w * 1.12, 15, 12), K['coat'], R=T); c.new(); [c.blob(h(0, 24 + 3 * i + u * .5), ((w - 2 - i) * br, 7, 10 - i), K['coat'], new=False) for i in range(3)]
    for s in (-1, 1): c.tube([h(7 * s, 8, 10), h(8 * s, 3, 14)], [4, 3.4], 'plinth'); c.blob(h(8 * s, 2.6, 16), (4, 2.6, 4.8), 'plinth')
    P = T @ rot('z', p['tilt']); o = h(0, 47 + u); k = lambda x, y, z=0.: o + P @ np.array([x, y, z], float); c.blob(k(0, 0), (11.6, 11, 10.4), K['skin'], R=P)
    if K['hat'] == 'bobble': c.blob(k(0, 5), (12.4, 9.4, 11), 'teal', R=P); c.hull(k(0, 3.6), drum(2.2, 12.4, 24), 'creamw', R=P); c.blob(k(0, 16), 4, 'creamw')
    elif K['hat'] == 'cap': c.hull(k(0, 7), drum(3, 12, 24), 'leather', R=P); c.blob(k(0, 10), (11.4, 5, 10.4), 'leather', R=P, new=False); [(c.blob(k(12 * s, 0, 0), (3.6, 8, 5), 'dogw', R=P)) for s in (-1, 1)]; c.blob(k(0, 6, 10), (8, 3.4, 3), 'dogw', R=P)
    else: [c.tube([k(8 * s, 8, -1), k(12 * s, 20, -2), k(12.6 * s, 31, -2)], [4.4, 4, 2], 'creamw') for s in (-1, 1)]; [c.tube([k(8.8 * s, 11, 2), k(12 * s, 20, 1.6), k(12.4 * s, 28, 1)], [2, 1.8, .8], 'pinkw' if 'pinkw' in MATS else 'liner') for s in (-1, 1)]     # a hare with long ears hears everything
    c.new(); [c.tube([k(12.4 * np.cos(a), y + .8 * np.sin(3 * a + y), 11 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [2.7], K['scarf'], new=False) for y in (-10.4, -7, -3.8)]; c.tube([k(8, -10, 8), k(10, -18, 11), k(9, -26 - u, 12)], [3, 2.8, 2.4], K['scarf'])
    look(c, lambda x, y: k(-1 + x, 1.4 + y, 11), 4.8, p['eyes'], (1.9, 2.6), brow=.8 if p['eyes'] != 'wide' else 2.6, worry=1. if p['eyes'] == 'wide' else 0.)
    if p['shh']: a = k(-14, -16, 8); b = k(-2, -8, 17); c.tube(bezier([h(-w, 26, 6), h(-w - 6, 24, 12), a, b], 11), [3.4, 3], K['coat']); c.blob(b, 3.4, K['skin']); c.tube([b, b + P @ np.array([.6, 8, .6])], [1.6, 1.3], K['skin'])
    if p['sleep'] >= 0: sleepy(c, k(10, 14, 6), p['sleep'])
    return f.finish(MATS, k(0, 0), k(0, 0), k(0, 0))


def bank():
    """The bench on which they sit. It stands behind the two fighters."""
    c = Canvas(190, 56, 95, 8, yaw=0, pitch=9); c.hull((0, 11, 0), slab(84, 4, 10, 2.4), 'plushb'); c.hull((0, 28, -9), slab(84, 14, 3, 3), 'plushb'); [c.hull((x, 17, 0), slab(3, 9, 11, 2), 'planks2') for x in (-86, 86)]; c.tube([(-84, 42, -9), (84, 42, -9)], [1.6], 'gold'); [c.mark((x, y, -5.4), -1, 3) for x in (-28, 28) for y in np.arange(16, 40, .5)]; [c.tube([(x, 7, 6), (x, 0, 7)], [1.8], 'gold') for x in (-78, 0, 78)]; return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def frames():
    s = lambda t: np.sin(6.283 * t); F = dict(idle=[REST | dict(eyes='shut', tilt=11, lean=3, sleep=i / 6, breath=s(i / 6)) for i in range(6)], awake=[REST | dict(eyes='wide' if i < 3 else 'shut', tilt=0) for i in range(4)], hiss=[REST | dict(eyes='fierce', shh=1., lean=-5, tilt=-4 + 2 * (i % 2)) for i in range(2)]); return F
