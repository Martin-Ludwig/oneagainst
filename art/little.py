"""Little: a giant who has never been allowed to wrestle. One fights against his left hand, and he is very careful with it.

Before every move his fingers say what comes. When somebody is under his thumb it tickles."""
from giant import *

W, H, OX, OY = SIZE = (250, 205, 130, 14)
MATS = GIANT
# curl of the four fingers from the forefinger on: 0 stretched, 1 in the palm. th: the thumb, 0 lies against the hand, 1 is spread
REST = BASE | dict(lean=0, tilt=0., c0=.30, c1=.36, c2=.42, c3=.48, th=.5, sink=0., fan=0., thup=0.)
FINGERS = ((-21, 34, 8.2), (-7, 40, 8.6), (7.4, 37, 8.2), (21, 28, 7.2))


def draw(p):
    f, c, T, g = stand(p, SIZE, .93, tip=-8); G0, n0 = still(c, p, -8); sh = f.o
    # his sleeve comes out of the snow: knitted, as thick as a tower
    c.new(); [c.hull(n0(0, y), drum(1.6, 31 - .10 * y, 30), 'moss', R=G0, new=False) for y in np.arange(1, 28, 2.4)]
    for i, a in enumerate(np.linspace(-1.5, 1.5, 15)): r = 30.4; c.tube([n0(r * np.sin(a), y, r * np.cos(a)) for y in (3, 13, 24)], [2.2], 'moss', new=True)
    top = n0(0, 28) + sh * .5; Q = T; c.hull(top, drum(4.4, 33, 30, 32), 'creamw', R=G0); [c.blob(n0(33 * np.sin(a), 3, 33 * np.cos(a)), (9, 5, 7), 'snowm') for a in np.linspace(-1.7, 1.7, 9)]
    D = T @ rot('z', p['tilt']); o = g(0, 32 - 20 * p['sink'], 0); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    c.new(); [c.blob(k(0, y, 0), (w, 9, 14), 'gskin', R=D, new=False) for y, w in ((-4, 19), (4, 19.4), (12, 21.4))]
    c.hull(k(0, 36, 0), slab(29, 25, 13, 11), 'gskin', R=D, new=False); c.blob(k(-17, 24, 8), (14, 19, 9), 'gskin', R=D @ rot('z', 14), new=False); c.blob(k(18, 26, 7), (10, 19, 8), 'gskin', R=D @ rot('z', -8), new=False); [c.blob(k(x, 54, 5), (8, 6, 9), 'gskin', R=D, new=False) for x, *_ in FINGERS]
    # three lines in the palm, and where one could sit
    for A_, B_, C_ in (((-26, 45), (-4, 38), (23, 47)), ((-24, 41), (-3, 30), (10, 16)), ((-22, 39), (-8, 32), (-5, 8))): [c.mark(k(q_[0], q_[1], 19), -2, 9) for q_ in bezier([np.array(A_, float), np.array(B_, float), np.array(C_, float)], 60)]
    tips = []
    for i, (x, l, r) in enumerate(FINGERS):
        cu = p[f'c{i}']; sp = np.radians((x * .30) * (1 + 1.3 * p['fan'])); pt = k(x, 58, 2); a = 0.; P = [pt]
        for part, turn in ((.42, 88), (.33, 96), (.25, 60)): a += np.radians(turn) * cu; d = np.array([np.sin(sp) * np.cos(a), np.cos(sp) * np.cos(a), np.sin(a)]); pt = pt + D @ (d * l * part * 1.08); P.append(pt)
        c.tube(P, [r, r * .96, r * .9, r * .82], 'gskin', new=True)
        for j in (1, 2): [c.mark(P[j] + D @ np.array([t, .6, r * .94]), -2, 6) for t in np.arange(-r * .6, r * .61, .5) if cu < .6]
        if cu > .7: q = P[1] + D @ np.array([0, -1.5, r * .8]); [c.mark(q + D @ np.array([t, 0, 0]), -2, 6) for t in np.arange(-r * .55, r * .56, .5)]
        tips.append(P[-1])
    # the thumb is on the side of the two who push him
    th, up = p['th'], p['thup']; a = np.radians(100 + 38 * (1 - th) * -1 + 30 * th - 22 * up); b0 = k(-24, 26, 9); d1 = np.array([np.cos(a), np.sin(a), .35]); m = b0 + D @ (d1 * (21 + 9 * up)); a2 = a - np.radians(26 - 20 * up); d2 = np.array([np.cos(a2), np.sin(a2), .2]); e = m + D @ (d2 * (20 + 8 * up)); c.tube([b0, m, e], [11.4, 10, 8], 'gskin', new=True); [c.mark(m + D @ np.array([t * np.sin(a), -t * np.cos(a), 10]), -2, 6) for t in np.arange(-6, 6.1, .5)]
    return f.finish(MATS, tips[0], tips[0], e)


def fing(a, b, d, e): return dict(c0=a, c1=b, c2=d, c3=e)


ONE, TWO, FLAT, FIST = fing(0, 1, 1, 1), fing(0, 0, 1, 1), fing(0, 0, 0, 0), fing(1, 1, 1, 1)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, ONE | dict(th=0., lean=-5, pos=(5, 0, 0)), ONE | dict(th=0., lean=26, tilt=16, pos=(-10, 0, 0)), FLAT | dict(th=1., fan=.6, tilt=-14, sink=-.4), FLAT | dict(th=1., fan=.8, tilt=30, lean=9, pos=(-6, 0, 0)),
             fing(.7, .7, .7, .7) | dict(lean=-9, tilt=-8, sink=.3), (FLAT | dict(th=.2, tilt=5), fing(.4, .4, .4, .4) | dict(th=.6, tilt=-3)), FIST | dict(th=1., thup=1., tilt=-9), lambda t: dict(c0=.30 + .10 * s(t), c1=.36 + .10 * s(t - .12), c2=.42 + .10 * s(t - .24), c3=.48 + .10 * s(t - .36), tilt=2 * s(t)))
    F['down'] = [REST | FIST | dict(th=1., thup=1., tilt=-9 - i, sleep=-1.) for i in range(4)]                                                              # not beaten at all: thumbs up
    F['one'], F['two'], F['flat'] = [REST | ONE | dict(th=0., tilt=3 * i) for i in range(2)], [REST | TWO | dict(th=0., tilt=3 * i) for i in range(2)], [REST | FLAT | dict(th=.8, fan=.3, tilt=2 * i) for i in range(2)]
    F['wave'] = [REST | FLAT | dict(th=1., fan=.6, tilt=21 * s(i / 4), sink=-.3) for i in range(4)]
    F['tickle'] = [REST | (fing(.95, .85, .5, .4) if i % 2 else fing(.45, .55, .85, .95)) | dict(th=.2 + .5 * (i % 2), tilt=9 * (-1) ** i, sink=.25) for i in range(4)]
    F['forgot'] = [REST | fing(.42, .5, .56, .62) | dict(th=.2, tilt=-11, sink=.12)]; return F
