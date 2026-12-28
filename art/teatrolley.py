"""Tea Trolley: a teapot on wheels. One of the wheels squeaks, and whenever it does the trolley would like to be in another car."""
from nighttrain import *

W, H, OX, OY = SIZE = (142, 128, 72, 12)
MATS = TRAIN
REST = BASE | dict(tilt=0., lean=0, big=0., roll=0., lid=0., cloth=0., pour=0., cups=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04 + .13 * b, tip=-22); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); F0 = []
    for x, z in ((-19, -9), (19, -9), (-19, 10), (19, 10)):                    # four small wheels. The one in front on the left is the one
        w = f.o + T @ np.array([x, 5, z]); D = T @ rot('y', 90); c.hull(w, disc(1.6, 5, 16), 'plinth', R=D); c.hull(w + T @ np.array([0, 0, 1.8]), disc(.5, 2.2, 12), 'gold', R=D); c.tube([w, h(x, 12, z)], [1.7], 'silver'); F0.append(w)
    for y in (12, 34): c.hull(h(0, y), slab(25, 1.8, 13, 1.4), 'livery', R=T); c.tube([h(-25, y + 1, 13), h(25, y + 1, 13)], [1.3], 'gold')
    for x in (-23, 23): [c.tube([h(x, 12, z), h(x, 38, z)], [1.5], 'gold') for z in (-11, 11)]
    c.tube([h(23, 36, -10), h(31, 44, -10), h(31, 44, 10), h(23, 36, 10)], [1.8], 'gold')
    u = p['cloth']                                                             # below hangs a cloth, and it hides behind it
    for i, x in enumerate(np.arange(-21, 22, 4.2)): c.tube([h(x, 33, 13), h(x, 26, 14.4), h(x + np.sin(p['phase'] * 6.283 + i) * .8, 17 - 2 * (i % 2), 14)], [2.5, 2.3, 2.1], 'creamw' if i % 2 else 'teal', new=True)
    # the pot is its head: the spout is a nose, and the cosy a hat that is always a little too low
    P = T @ rot('z', p['tilt'] - 16 * p['pour']); o = h(1, 49); k = lambda x, y, z=0.: o + P @ np.array([x, y, z], float)
    c.blob(k(0, 0), (16.6, 13.6 * q, 13.4), 'copper', R=P); c.tube(bezier([k(-14, -4), k(-22, -4), k(-22, 4), k(-28, 8)], 9), [4.4, 3.2, 2.4], 'copper'); c.tube(bezier([k(14, 6), k(25, 8), k(24, -8), k(13, -6)], 11), [2.1], 'gold'); c.hull(k(0, -12), drum(1.6, 9, 22), 'gold', R=P)
    lid = k(0, 11 + 9 * p['lid'], 0); L = P @ rot('z', 14 * p['lid']); c.hull(lid, drum(2.4, 14.4, 26, 13), 'mustard' if b else 'plum', R=L); [c.blob(lid + L @ np.array([0, 1.8 + 3 * i, 0]), (13.4 - 3 * i, 3.4, 11.6 - 2.6 * i), ('mustard', 'plum')[(i + (b < .5)) % 2], R=L) for i in range(4)]; c.blob(lid + L @ np.array([0, 14, 0]), 3.2, 'creamw')
    look(c, lambda x, y: k(-2 + x, 1.6 + y, 14), 5.4, p['eyes'], (2.1, 2.9), worry=.9); snout(c, lambda x, y: k(-2 + x, -5.4 + y, 14), p['mouth'], 3, -.6 if p['eyes'] == 'open' else 1.); [c.blob(k(-2 + 10 * s, -3.6, 11), (2.2, 1.3, 1.), 'pinkw' if 'pinkw' in MATS else 'mustard', R=P) for s in (-1, 1)]
    if p['lid'] > .3: [c.blob(k(-4 + 5 * i, 20 + 12 * p['lid'] + 3 * i, 0), (5 - i, 4 - .6 * i, 4), 'steamy') for i in range(3)]
    if p['pour'] > .5: S = k(-28, 8); c.tube(bezier([S, S + (-6, 1, 0), S + (-11, -10, 0), S + (-13, -40, 0)], 9), [1.8, 2.4], 'copper'); c.blob(S + (-13, -42, 0), (7, 1.8, 5), 'copper')
    for i, (x, m) in enumerate(((-17, 'creamw'), (18, 'creamw'))): j = p['cups'] * (6 + 5 * (i % 2)); c.hull(h(x, 39 + j, 9), drum(3, 3, 16, 4.6), m, R=T @ rot('z', 12 * p['cups'] * (1 - 2 * i))); c.hull(h(x, 36.6 + .7 * j, 9), drum(.6, 6, 18), 'teal', R=T)
    if b: [c.hull(h(-15 + 10 * i, 16.6, 13), drum(2.6, 3, 14, 4), 'mustard', R=T) for i in range(4)]
    if p['sleep'] >= 0: sleepy(c, k(10, 20, 4), p['sleep'])
    return f.finish(MATS, F0[2], F0[2], F0[3])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(10, 0, 0), lean=-7, roll=60., tilt=-8, eyes='fierce'), dict(pos=(-15, 0, 0), lean=9, roll=-60., tilt=8, cups=1., eyes='shut'), dict(pos=(0, 0, 0), lid=.9, tilt=-6, eyes='wide', mouth=.8), dict(pos=(-8, 0, 0), lean=6, pour=1., lid=.4, tilt=10, eyes='shut', mouth=.5),
                dict(pos=(8, 1, 0), lean=-12, lid=.7, cups=1., eyes='shut'), (dict(cups=.6, eyes='glad'), dict(cups=0., eyes='glad')), dict(squash=.86, tilt=15, lid=.12, eyes='shut'), lambda t: dict(tilt=1.6 * s(t)))
