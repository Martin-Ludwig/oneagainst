"""Applause: two hands that only need each other. Each of them has one eye, so together they have a face."""
from sugarloaf import *

W, H, OX, OY = SIZE = (192, 132, 106, 12)
MATS = SUGAR
#        gap: how far each one is from the middle; tilt: how they lean, up: how high they jump, curl: how far the fingers are bent
REST = BASE | dict(lean=0, big=0., gap=22., tl=-9., tr=9., ul=0., ur=0., curl=0., xl=0., xr=0., flat=0.)


def hand(c, o, D, s, p, eye_):
    """One glove. s: -1 is the left one in the picture, its thumb is on the inside."""
    h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); b = p['big']; k = p['curl']; y0 = 18 * b
    for i in range(1 + int(3 * b)): c.hull(h(0, 7 + 6 * i, 0), drum(3.4, 9.4, 18, 8.6), ('grape', 'lilac')[i % 2], R=D)
    c.hull(h(0, 11 + y0, 0), drum(1.8, 10.8, 18), 'gold', R=D); c.hull(h(0, 27 + y0, 0), slab(14, 14, 7.4, 5), 'glove', R=D); c.blob(h(0, 27 + y0, 1.6), (13, 13, 8), 'glove', R=D, new=False)
    for i, (x, l) in enumerate(((-10.6, 13), (-3.7, 17), (3.7, 18), (10.6, 15))): a = np.radians(x * 1.5); u = np.array([np.sin(a), np.cos(a) * (1 - .5 * k), .9 * k]); r = h(x, 38 + y0, 0); c.tube([r, r + D @ u * l * .6, r + D @ (u * l * (1 - .2 * k) + (0, -5 * k, 8 * k))], [4.4, 4.1, 3.7], 'glove')
    t = h(-s * 13, 22 + y0, 2); c.tube([t, t + D @ np.array([-s * 7., 5, 2]), t + D @ np.array([-s * 9., 12, 3])], [4.6, 4.2, 3.6], 'glove'); [c.tube([h(x, 30 + y0, 9), h(x * 1.1, 35 + y0, 8)], [.7], 'glove') for x in (-7, 0, 7)]
    F = facing(c); q = h(0, 25 + y0, 9.6); m = lambda x, y, col: c.mark(q + F @ np.array([x, y, 0.]), col, 10)
    if eye_ == 'shut': [m(x, y, INK) for x in range(-4, 5) for y in (-(abs(x) < 3) * 1,)]
    elif eye_ == 'glad': [m(x, 2 - abs(x) * .8, INK) for x in np.arange(-4, 4.1, .5)]
    else:
        [m(x, y, INK) for x in range(-3, 4) for y in range(-4, 5) if (x / 3.2) ** 2 + (y / 4.4) ** 2 <= 1.05]; [m(x, y, WHITE) for x, y in ((-1, 2), (0, 2), (-1, 1))]
        if eye_ == 'fierce': [m(x, 5.4 + x * s * .5, INK) for x in np.arange(-5, 5.1, .5)]; [m(x, 4.6 + x * s * .5, INK) for x in np.arange(-5, 5.1, .5)]
    return h(0, 50 + y0, 0)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-4); out = []
    for s, t, u, x in ((1, p['tr'], p['ur'], p['xr']), (-1, p['tl'], p['ul'], p['xl'])):
        D = T @ rot('z', -t) @ rot('y', -s * 24 * p['flat']) @ rot('x', -10); o = g(s * p['gap'] + x, u, 4 if s < 0 else 0); out.append(hand(c, o, D, s, p, p['eyes']))
    if p['sleep'] >= 0: sleepy(c, out[0], p['sleep'])
    return f.finish(MATS, out[1], out[1], out[0])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), tl=16, xl=8, ul=5, eyes='fierce'), dict(pos=(8, 0, 0), tl=-52, xl=-16, ul=3, eyes='fierce', flat=.6), dict(pos=(-5, 6, 0), gap=39, tl=-24, tr=24, ul=8, ur=8, eyes='fierce'), dict(pos=(12, 0, 0), gap=15, tl=12, tr=-12, flat=1.8, eyes='fierce'),
        dict(pos=(-7, 0, 0), gap=30, tl=-26, tr=22, ul=4, curl=.4, eyes='shut'), (dict(gap=26, tl=-14, tr=14, eyes='glad'), dict(gap=15, tl=6, tr=-6, flat=1.5, eyes='glad')), dict(gap=27, tl=-46, tr=46, curl=.6, eyes='shut'), lambda t: dict(ul=1.5 * s(t), ur=1.5 * s(t + .5), gap=22 + s(t)),
        dict(shy=[dict(gap=15.5, tl=9, tr=-9, curl=1., eyes='shut', xl=(i % 2)) for i in range(4)]))
