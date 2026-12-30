"""Bucket: a tin bucket with water that sloshes in it, and a questioning face. It would like to know how full it is."""
from smallstuff import *

W, H, OX, OY = SIZE = (186, 140, 98, 12)
MATS = STOVE | {'buck': (R('3c4868', '6c7c9c', 'a8b8d0', 'e4ecf8', 'ffffff'), .8, .03), 'watr': (R('1c5c94', '3c94c8', '78cce8', 'd8f8fc'), .5, .0), 'shri': (R('c86c3c', 'f4a470', 'ffd8b0'), .2, .03)}
REST = BASE | dict(lean=0, la=(-36, 38), ra=(34, 38), step=0., hop=0., tilt=0., spill=0, shrimp=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(10 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(9 * s, 14), b], [2.8], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'mustw')
    c.tube([k(27 * np.cos(a), 66 + 15 * np.sin(a), -12) for a in np.linspace(0, 3.1416, 13)], [1.6], 'tinm'); c.blob(k(0, 81, -12), (5, 2.6, 2.6), 'walnut')
    c.hull(k(0, 37), drum(24, 19, 36, 27), 'buck', R=D); [c.hull(k(0, y), drum(1.7, r, 36), 'buck', R=D) for y, r in ((16, 20), (60, 28))]
    W_ = D @ rot('z', p['tilt']); c.hull(k(0, 61.4), drum(1.2, 25, 34), 'watr', R=W_); c.tube([k(25 * np.cos(a), 62 + 1.4 * np.sin(3 * a + 6 * p['phase']) + np.sin(np.radians(p['tilt'])) * 20 * np.cos(a), 25 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [1.1], 'whitew')
    if p['shrimp']: c.tube([k(8 + 8 * np.cos(a), 64 + 8 * np.sin(a), 6) for a in np.linspace(.2, 3.4, 9)], [3.6, 3.2, 1.6], 'shri'); c.blob(k(15, 68, 9), 1.2, 'inkn')
    for i in range(round(p['spill'])): c.blob(k(-30 - 9 * i, 66 - 3 * i * i + 6 * (i % 2), 8), (4.4, 5, 4), 'watr')
    h = lambda x, y: k(-3 + x, 42 + y, 24 + .1 * y - .02 * (x - 3) ** 2); look(c, h, p, 0, 1, 3.2, 7, .9); lips(c, h, p, 0, -8, 3); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(23 * s, 38, 4), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(28, 78, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """looks: half full, or half empty? shrimp: there is one in it."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-10, tilt=10., la=(-24, 56), eyes='fierce', pos=(8, 0, 0)), dict(lean=16, tilt=-14., la=(-58, 40), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, spill=2), dict(la=(-40, 82), ra=(40, 82), hop=5., eyes='wide', mouth=.8, tilt=6.), dict(lean=24, tilt=-24., hop=4., la=(-52, 26), ra=(22, 74), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., spill=4), dict(lean=-11, tilt=12., eyes='shut'), (dict(la=(-18, 40), ra=(10, 40), eyes='shut'), dict(la=(-11, 44), ra=(4, 44), eyes='glad')), dict(lean=-7, squash=.84, eyes='shut', la=(-36, 12), ra=(34, 12)), lambda t: dict(tilt=4 * s(t))); F['looks'] = [REST | dict(eyes=e, la=(-18, 66), nod=1) for e in ('wide', 'open')]; F['shrimp'] = [REST | dict(shrimp=1., eyes='glad', tilt=d) for d in (-3., 3.)]; return F
