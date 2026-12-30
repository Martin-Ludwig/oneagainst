"""Madam Pinking: pinking shears in the dress of a maid. She has never let anybody finish a

open: how far the blades above her cap stand apart, in degrees. hangs: a scrap of what she has cut off."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 206, 126, 12)
MATS = STOVE | {'maid': (R('1c1430', '342850', '544478', '7c6ca4'), .1, .05), 'blade': (R('3c4664', '6c7a9c', 'a8b4d0', 'e0e8f8', 'ffffff'), 1.3, .02), 'grip': (R('0c4450', '18747c', '34b0a8', '90ecd4', 'dcfcf0'), .5, .03)}
REST = BASE | dict(lean=0, la=(-50, 50), ra=(46, 46), step=0., open=16., snip=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .78, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g((13 + 8 * p['step']) * s, 3, 8); c.blob(b, (10, 4.4, 7), 'inkn')
    # the dress, an apron with lace, a bow behind
    c.hull(k(0, 32), drum(28, 38, 34, 15), 'maid', R=D); c.hull(k(0, 6), drum(2, 39.4, 34), 'whitew', R=D); [c.blob(k(39 * np.cos(a), 5, 39 * np.sin(a)), (4.4, 4, 4.4), 'whitew') for a in np.arange(.1, 3.2, .26)]
    A = lambda x, y: k(x, y, (36 - .37 * y) * np.sqrt(max(.05, 1 - (x / (39 - .37 * y)) ** 2)) + 2); c.new(); [c.tube([A(x * (1.3 - y0 / 60 * .7), y0) for y0 in (14, 26, 40, 56)], [3], 'whitew', new=False) for x in np.linspace(-15, 9, 9)]; [c.blob(A(x * 1.14 - 3, 12), (3.2, 3, 2), 'whitew') for x in np.linspace(-15, 16, 7)]
    for s in (-1, 1): c.blob(k(16 * s + 3, 56, -12), (12, 8, 4), 'whitew', R=D @ rot('z', 24 * s))
    c.blob(k(0, 72), (17, 16, 14), 'maid', R=D); c.hull(k(0, 59), drum(2.4, 15.6, 28), 'whitew', R=D); [c.blob(k(-4, y, 14 - abs(y - 72) * .1), 1.6, 'goldn') for y in (66, 74)]; [c.blob(k(15 * s, 79), (9, 8, 9), 'maid', R=D) for s in (-1, 1)]
    for i in range(9): a = 6.283 * i / 9; c.blob(k(10 * np.cos(a), 88, 10 * np.sin(a)), (5, 3.4, 5), 'whitew')
    # the head: the screw that holds her together sits on her forehead like a jewel. Two blades with teeth grow out of the cap
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 104) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (19, 17, 16), 'blade', R=n)
    for s in (-1, 1):
        B = n @ rot('z', -s * (p['open'] + 4) + p['snip']); o = v(0, 14, -3 * s); w = lambda x, y, z=0.: o + B @ np.array([x, y, z], float); c.new()
        for u in np.linspace(0, 1, 7): c.tube([w((-2 + 15 * u) * s, 0), w((-1 + 15 * u) * s, 30), w((1 + 6 * u) * s, 58), w(2.4 * s, 68)], [3.4, 3.4, 2.4, .8], 'blade', new=u == 0)
        [c.tube([w(0, 57 - 9 * j, 2), w(-5.4 * s, 52.6 - 9 * j, 2), w(0, 48 - 9 * j, 2)], [2.6, .7, 2.6], 'blade', new=False) for j in range(6)]; c.tube([w(8 * s, 6, 4), w(8 * s, 34, 4), w(4 * s, 54, 4)], [1.1, 1.1, .6], 'tinm')
    c.hull(v(0, 21, 9), drum(1.6, 4.6, 18), 'goldn', R=n @ rot('x', 90))
    for i in range(11): a = 6.283 * i / 11; c.blob(v(19 * np.cos(a), 13 + 1.4 * (i % 2), 16 * np.sin(a)), (6, 5.4, 5), 'whitew')
    c.tube([v(20 * np.cos(a), 9.6, 17 * np.sin(a)) for a in np.linspace(0, 6.283, 29)], [1.8], 'grip')
    h = lambda x, y: v(-5 + x, -2 + y, 16 - .03 * x * x - .02 * y * y); look(c, h, p, 0, 1, 2.8, 7.4, .2); m = p['mouth']; m > .2 and c.blob(h(0, -8.6), (3, 1 + 2 * m, 1), 'inkn'); m <= .2 and c.tube([h(-3.4, -8), h(3.4, -8)], [.8], 'inkn'); c.tube([h(-11.6, 6.4), h(-4, 7.6)], [1.3], 'maid'); c.tube([h(4, 7.6), h(11.6, 6.4)], [1.3], 'maid'); [c.blob(h(11 * s, -4), (2.6, 1.8, 1), 'blush', R=n) for s in (-1, 1)]
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 20); ends(c, k(19 * s, 78, 5), b, 'maid', (4.6, 4.2, 4), 'whitew', 6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, v(30, 16, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """cuts: the blades close on a bar. misses: she snaps at the air, looks surprised, and her own bar stands still. leaves: she is already gone, in the middle of a word."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-34, 78), lean=-7, eyes='fierce', open=26., pos=(8, 0, 0)), dict(la=(-78, 60), lean=15, eyes='fierce', open=2., pos=(-16, 0, 0), step=1., mouth=.4), dict(la=(-46, 98), ra=(46, 96), eyes='fierce', open=40., mouth=.7), dict(la=(-80, 34), ra=(24, 72), lean=24, eyes='shut', open=0., mouth=1., pos=(-18, 0, 0), step=1.), dict(lean=-9, eyes='shut', open=28.), (dict(la=(-26, 62), ra=(16, 62), eyes='shut', open=10.), dict(la=(-18, 66), ra=(8, 66), eyes='glad', open=20.)), dict(lean=-4, squash=.80, eyes='shut', open=4., la=(-48, 14), ra=(48, 14)), lambda t: dict(open=16 + 2 * s(t)))
    F['cuts'] = [P(open=36., lean=6, eyes='fierce', la=(-44, 66)), P(open=0., lean=12, eyes='fierce', la=(-56, 60)), P(open=0., lean=9)]; F['misses'] = [P(open=38., lean=8, eyes='wide'), P(open=0., lean=14, eyes='wide', mouth=.5), P(open=30., lean=10, eyes='shut'), P(open=2., lean=6, eyes='wide')]; F['talk'] = [P(mouth=.8), P()]; return F
