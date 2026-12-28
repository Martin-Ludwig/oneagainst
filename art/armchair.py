"""The Armchair: an old wing chair that tells a story and never gets to its end. Its seat is its mouth, and whoever listens too long sits down.

`stool()` is the long footrest it pushes behind the two while they sit."""
from inside import *

W, H, OX, OY = SIZE = (240, 180, 122, 14)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=0., lb=0., rock=0., foot=0.)


def buttons(c, k, P, z): [c.blob(k(x, y, z), (1.9, 1.9, 1), 'pinc') for x, y in P]


def stool(two=True):
    """It is as long as two people are wide. Returns the picture, and where its middle and its foot are."""
    from raster import Canvas
    c = Canvas(130, 50, 65, 8, yaw=14, pitch=10); [c.tube([(x, 12, z), (x * 1.04, 0, z * 1.1)], [3, 2], 'planks') for x in (-44, 44) for z in (-12, 12)]; c.hull((0, 13, 0), slab(52, 3, 16, 2), 'planks'); c.hull((0, 22, 0), slab(52, 7.6, 17, 6), 'uphol'); [c.tube([(x, 16, 16.6), (x, 28, 15)], [.6], 'uphol2') for x in np.arange(-44, 45, 11)]; c.tube([(x, 15.6, 17.4) for x in np.linspace(-51, 51, 21)], [1.2], 'pinc')
    [c.tube([(x, 15, 17.6), (x, 10, 17.6)], [.9, .6], 'pinc') for x in np.arange(-48, 49, 4)]; return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def draw(p):
    f, c, T, g = stand(p, SIZE, .92, tip=-20); G = facing(c); D = T @ rot('z', p['tilt']); o = g(0, 0); q = p['squash']; k = lambda x, y, z=0.: o + D @ np.array([x, y * q, z], float); m = p['mouth']
    for x in (-34, 34):
        for z in (-14, 20): c.tube([k(x, 13, z), k(x * 1.03, 4, z + 2), k(x * 1.10, 0, z + 3)], [4.4, 2.8, 3.4], 'planks')
    # its back, with the two wings that are its ears
    c.new(); [c.blob(k(0, y, -12), (np.interp(y, (30, 100, 124, 134), (37, 38, 32, 18)), 5, 9), 'uphol', R=D, new=False) for y in np.arange(26, 134, 1.5)]
    for s in (-1, 1): c.new(); [c.blob(k((38 + 2.4 * np.sin((y - 60) / 60 * 3.1)) * s, y, -2 + 2 * np.sin((y - 60) / 60 * 3.1)), (6, 5, np.interp(y, (56, 70, 110, 126), (14, 14, 17, 8))), 'uphol2', R=D, new=False) for y in np.arange(56, 126, 1.6)]; c.tube([k((40 + 3 * np.sin((y - 60) / 60 * 3.1)) * s, y, 14) for y in np.arange(58, 122, 5)], [1.6], 'pinc')
    [c.mark(k(x + u, y + abs(u) * w_ - 6, -2.4), -2, 6) for x, y in ((-20, 112), (0, 118), (20, 112)) for u in np.arange(-9, 9.1, .5) for w_ in (.5,)]; buttons(c, k, ((-20, 107), (0, 113), (20, 107)), -2)
    c.new(); [c.blob(k(24 * np.sin(a), 134 + 5 * np.cos(a) - 3, 0 - 3 * abs(np.sin(a))), (5.4, 3.6, 5), 'creamw', R=D, new=False) for a in np.linspace(-1.3, 1.3, 9)]; [c.tube([k(24 * np.sin(a), 132 + 4 * np.cos(a), 4), k(24.6 * np.sin(a), 122 + 5 * np.cos(a), 1)], [2.8, 3.2], 'creamw', new=False) for a in np.linspace(-1.2, 1.2, 9)]                                  # somebody has laid a doily on its head
    # a seat that opens when it speaks: below it is dark, and in there is small change
    c.hull(k(0, 21, 4), slab(37, 8, 21, 3), 'uphol2', R=D); c.tube([k(x, 15, 26) for x in np.linspace(-36, 36, 17)], [1.4], 'pinc'); [c.tube([k(x, 14.6, 26.4), k(x, 8.6, 26.4)], [1.1, .7], 'pinc') for x in np.arange(-35, 36, 5)]
    if m > .05: c.hull(k(0, 31 + 5 * m, 8), slab(32, 4 + 5 * m, 18, 2), 'hollow', R=D); [c.hull(k(x, 30.6, 26), drum(.8, 3, 12), 'gold', R=D @ rot('x', 70)) for x in (-15, 4, 17)]; c.hull(k(2, 31.4, 24), slab(12, 2.4, 3, 2), 'velvet', R=D)
    lift = 15 * m; c.hull(k(0, 36 + lift, 6 - 1.4 * m), slab(33, 6.4, 20, 5), 'uphol', R=D @ rot('x', -10 * m)); c.tube([k(x, 33 + lift - 1.4 * m, 26.4) for x in np.linspace(-30, 30, 17)], [1.2], 'pinc')
    # it looks tired, and it is very happy that somebody is there
    look(c, lambda x, y: k(x, 86 + y, -1.4), 13, p['eyes'], (3.6, 4.8), brow=2, lid=.34 if p['eyes'] == 'open' else 0.)
    for s in (-1, 1): c.tube([k((6 + 14 * u) * s, 97 + 3 * np.sin(u * 3) - (4 * u if p['eyes'] == 'fierce' else -1) * -1, 0) for u in (0, .3, .6, 1)], [2.2, 3, 2.6, 1.2], 'linen_')
    c.hull(k(0, 73, 0), slab(8, 5, 5, 4), 'uphol2', R=D); c.new(); [c.tube([k(0, 66, 3), k(8 * s, 62.6, 4), k(17 * s, 66, 2)], [3.6, 3.8, 1], 'linen_', new=False) for s in (-1, 1)]                                                                          # a moustache of stuffing
    E = []
    for s, up in ((-1, p['la']), (1, p['lb'])):
        a, b = k(40 * s, 48, -9), k(41 * s, 48 + 15 * up, 26 + 6 * abs(up)); b = b + G @ np.array([-20 * max(0, up) * (s < 0), 0, 0]) - G @ np.array([14 * max(0, up) * (s > 0), 0, 0]); c.tube([a, b], [8.4], 'uphol2'); c.hull(lerp(a, b, .5) - (0, 15, 0), slab(6, 13 , 16, 2), 'uphol2', R=D) if abs(up) < .3 else None
        c.hull(b, disc(3, 9.6, 20), 'planks', R=G @ rot('y', 90)); [c.tube([b + G @ np.array([r * np.cos(t), r * np.sin(t), 3.6]) for t in np.linspace(0, 6.283, 17)], [.9], 'pinc') for r in (6, 2)]; E.append(b)
    if p['sleep'] >= 0: sleepy(c, k(36, 128, 6), p['sleep'])
    return f.finish(MATS, E[0], E[0], E[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=.9, lean=-7, eyes='wide'), dict(la=1.4, lean=11, pos=(-9, 0, 0)), dict(la=1.8, lb=1.8, squash=1.05, mouth=.5, lean=-6), dict(la=1.2, lb=1.2, lean=17, pos=(-14, 0, 0), mouth=1.), dict(lean=-11, tilt=-4, eyes='shut', mouth=.6), (dict(la=.8, lb=.8, eyes='glad'), dict(la=.4, lb=.4, eyes='glad')), dict(squash=.9, tilt=5, eyes='shut', lean=0), lambda t: dict(tilt=1.2 * s(t)))
    F['tells'] = [REST | dict(mouth=(.2, .8, .4, 1.)[i], tilt=2 * (-1) ** i, eyes='glad' if i == 3 else 'open') for i in range(4)]; F['hosts'] = [REST | dict(mouth=(.3, .7)[i], eyes='glad', la=.5, lb=.5) for i in range(2)]; return F
