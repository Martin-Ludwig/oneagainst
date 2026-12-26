"""Number 44: a narrow house with five floors, one of them for no reason. It has stood in front of the view for years and is ashamed of that, and proud of its lodgers.

lean, in degrees: every floor leans a little more than the one below, so the whole outline is a bow. Forward is towards the heroes.
tiptoe, 0 to 1: how far the heels are off the ground. door, 0 to 1: shut or wide open. lit: which light is in the windows. tea: how much runs out of it."""
import numpy as np
from guffaw import FAIR, facing, stamp
from clock import R, drum, pose, sheet
from raster import bezier, hexc, lerp, mix, rot, slab
from depot import line
from tide import BASE, Figure, sleepy

MATS = FAIR | {
    'plaster': (R('6c5470', 'a88c94', 'dcc0a8', 'fce8c4', 'fffaec'), .08, .04),
    'front':   (R('9c8088', 'd4b4a4', 'f8dcb8', 'fff2d4', 'fffdf2'), .05, .16),      # the side with the face catches the light of the room
    'frontb':  (R('8488a0', 'bcc4c8', 'e4ece4', 'fafdf4', 'ffffff'), .05, .12),
    'boards':  (R('5c5474', '8c88a0', 'c0c0c4', 'e8e8d8', 'fffff4'), .08, .04),
    'blank':   (R('5c4c74', '8c789c', 'b8a4bc', 'dcccd4', 'f8f0f0'), .08, .04),
    'tiles':   (R('30244c', '4c3870', '705494', '9c80bc', 'd0b8e4'), .25, .04),
    'trim':    (R('78688c', 'b4a4b4', 'ece0d4', 'fffcf0', 'ffffff'), .1, .08),
    'door':    (R('3c1c50', '6c3c84', 'a06cb4', 'd0a0dc', 'f4d8f4'), .2, .06),
    'shutter': (R('1c4450', '2c7078', '58a8a0', '98d8c4', 'e0fce8'), .15, .05),
    'blind':   (R('64587c', '9c8cac', 'd0c0d0', 'f4e8ec', 'ffffff'), .05, .08),
    'warm':    (R('d88428', 'f0a03c', 'f8b850', 'ffd070'), 'glow'),
    'white_':  (R('e8dce8', 'fff8f0', 'ffffff'), 'glow'),
    'pane':    (R('3c4c78', '6480a8', 'a0c0d8', 'e4f8ff'), .6, .08),
    'hall':    (R('34203c', '54304c', '7c4c58'), 0, .05),
    'stone':   (R('4c4868', '74708c', 'a8a4b0', 'd8d4d0', 'fffcf0'), .1, .04),
    'sock':    (R('84643c', 'bc985c', 'e8cc90', 'fff0c4', 'fffcec'), .05, .08),
    'slipper': (R('1c4450', '2c7078', '58a8a0', '98d8c4', 'e0fce8'), .05, .08),
    'flower':  (R('a0702c', 'dca83c', 'fcdc6c', 'fff8c0'), .1, .15),
    'green':   (R('284c3c', '488050', '84b864', 'c4e08c'), .1, .06),
    'tea':     (R('4c2814', '743f1c', 'a0602c', 'c88844', 'f4d49c'), .7, .02),
}
SIZE = W, H, OX, OY = 250, 168, 126, 14
REST = BASE | dict(lean=0., tiptoe=0., door=0., eyes='open', look=0., lit=1., tea=0., smoke=1., flap=0., cap=0., tile=-1., tongue=0., blush=0., calm=0.)
# half height, half depth (to the front) and half width of the floors, and how far they stand out of line
FLOORS = ((11., 13.5, 18.5, 0, 'plaster'), (12., 14.5, 20.5, .8, 'plaster'), (4.6, 12., 16., -.6, 'blank'), (7.4, 13.2, 18., .4, 'boards'), (6.8, 12.4, 16.5, 0, 'plaster'))
FEET = 9.


def spine(p, f, K):
    """Where every floor starts, and how it is turned. It leans within the picture, so that nothing of it is lost to the depth."""
    out = []; y = FEET + 4.5 * p['tiptoe']; o = f.o + (0, y, 0); n = len(FLOORS)
    for i, fl in enumerate(FLOORS):
        a = p['lean'] * (.45 + 1.1 * i / (n - 1)); T = K @ rot('z', -a) @ K.T @ rot('y', p['twist'] + 2 * np.sin(i * 2.1)) @ rot('x', 1.1 * np.sin(i * 1.9 + 1) * (1 + p['flap'])); h = fl[0] * f.q
        out.append((o, T, h)); o = o + T @ np.array([0, 2 * h + 1.4, 0])
    return out, (o, T)


def draw(p):
    f = Figure(p, SIZE, .95, yaw=60, pitch=9); c = f.c; t = p['phase'] * 6.283; K = facing(c); S, (ro, RT) = spine(p, f, K); dark = hexc('54446c')
    def on(i):
        o, T, h = S[i]; return lambda x, y, z: o + T @ np.array([x + FLOORS[i][3], y * f.q, z], float)
    glow = 'warm' if p['lit'] else 'pane'

    def window(i, y, z, w, h, side=False, blind=0., sill=True, mat=None, shut=None, frame='trim'):
        """A window with a frame, a cross, a sill, a blind, and maybe shutters that can flap."""
        g, T = on(i), S[i][1]; hh, d, wd = FLOORS[i][0], FLOORS[i][1], FLOORS[i][2]; Q = T @ rot('y', -90) if side else T
        q = (lambda x, u, v: g(v, u, wd + x)) if side else (lambda x, u, v: g(d + x, u, v)); box = lambda a, b, e: slab(e, b, a, .0) if side is None else (slab(e, b, a))
        flat = (lambda e, b, a: slab(a, b, e)) if side else (lambda e, b, a: slab(e, b, a))
        c.hull(q(.5, y, z), flat(.8, h + 1.3, w + 1.3), frame, R=T); c.hull(q(1.1, y, z), flat(.5, h, w), mat or glow, R=T)
        if blind > 0: c.hull(q(1.8, y + h * (1 - blind), z), flat(.5, h * blind, w), 'blind', R=T); line(c, q(2.6, y + h * (1 - 2 * blind) + .3, z - w), q(2.6, y + h * (1 - 2 * blind) + .3, z + w), hexc('8c7ca0'))
        if sill: c.hull(q(1.8, y - h - 1.2, z), flat(1.9, .7, w + 2), 'trim', R=T)
        if shut is not None:
            for s in (-1, 1):
                a = (14 + 60 * abs(p['flap']) + shut) * s; D = T @ rot('y', a if not side else a); ctr = q(1.2, y, z + s * (w + 1.2)); out = (D @ np.array([0, 0, s * 2.6]) if not side else D @ np.array([s * 2.6, 0, 0])); c.hull(ctr + out, flat(.5, h + .6, 2.5), 'shutter', R=D)
                for k in np.arange(-h + 1, h, 2.): (line(c, ctr + out + D @ np.array([.7, k, -1.6]), ctr + out + D @ np.array([.7, k, 1.6]), hexc('2c7078')) if not side else None)
        return q

    # two feet in slippers. On tiptoe their heels are up.
    up = p['tiptoe']
    for s in (-1, 1):
        a = S[0][0] + S[0][1] @ np.array([1, 1, 8.5 * s]); g = np.array([3.5, 0, 8.8 * s]) + f.o * (.5, 1, 1); heel = g + (-3.4, 3 + 5.5 * up, 0)
        c.tube([a, heel], [4.1, 3.5], 'sock'); c.tube([heel + (0, -.6, 0), g + (4.2, 2.5, 0)], [3.7, 3.4], 'slipper'); c.blob(g + (5.2, 2.6, 0), (4., 2.7, 3.9), 'slipper'); c.blob(g + (7., 5., 0), 1.7, 'flower')
        [c.mark(lerp(a, heel, k) + K @ np.array([x, 0, 4.4]), hexc('bc985c'), 5) for k in (.35, .7) for x in (-2, -1, 0, 1, 2)]
    # the floors, one on the other, none quite over the one below
    for i, (h0, d, w, dx, mat) in enumerate(FLOORS):
        o, T, h = S[i]; g = on(i); c.hull(g(0, h0, 0), slab(d, h, w, .7), mat, R=T); c.hull(g(0, 2 * h0 + .5, 0), slab(d + 1.5, 1., w + 1.5, .5), 'trim', R=T)
        if i != 2: c.hull(g(d - .2, h0, 0), slab(.6, h - .2, w - .3), 'frontb' if i == 3 else 'front', R=T)
        if i == 0: c.hull(g(0, .9, 0), slab(d + .8, 1.6, w + .8, .4), 'stone', R=T); [c.mark(g(d + 1, y, z), -1) for y in (.4, 2) for z in np.arange(-w, w, 5) + y]
        if mat == 'boards':
            for y in np.arange(2, 2 * h0, 2.6): line(c, g(d + .6, y, -w), g(d + .6, y, w), -1); line(c, g(-d, y, w + .1), g(d, y, w + .1), -1)
        elif i != 2:                                                                             # corner stones, and plaster that came off once
            for y in np.arange(2.4, 2 * h0 - 1, 3.4): [c.mark(g(d + .6, y + e, -w + k if e < 1.6 else -w), 1 if k < 3 else -1) for k in range(4) for e in (0, 1)]
        rng = np.random.default_rng(i + 4)
        for _ in range(4):
            z, y = rng.uniform(-w + 2, w - 4), rng.uniform(3, 2 * h0 - 3); [c.mark(g(d + .6, y + (k == 1), z + k), -1) for k in range(3)]; x = rng.uniform(-d + 1, d - 4); [c.mark(g(x + k, y - (k == 2), w + .1), -1) for k in range(3)]
    # the floor for no reason has nothing but a small empty frame, hung up so that somebody looks at it
    g = on(2); T = S[2][1]; d, w = FLOORS[2][1:3]; [line(c, g(d + .6, y, -w), g(d + .6, y, w), 1) for y in (2.2, 9)]; [c.mark(g(d + .6, y, z), 1) for z in np.arange(-w + 1, w, 3) for y in (4 + (z % 2), 5 + (z % 2), 6 + (z % 2))]
    # its face: two windows with blinds for lids and hoods for brows
    lid = dict(open=.12, soft=.36, fierce=.30, shut=1., wide=0.)[p['eyes']]; ed = FLOORS[1][1]; g1, T1 = on(1), S[1][1]
    for s in (-1, 1):
        q = window(1, 12.8, 9. * s, 5.6, 6.8 if p['eyes'] != 'wide' else 7.4, blind=lid, mat='white_' if p['eyes'] != 'shut' else None, frame='tiles')
        if p['eyes'] != 'shut': big = 2.6 if p['eyes'] == 'wide' else 3.5; u, v = 11.4 + (1.6 if p['eyes'] == 'wide' else 0), 9. * s - 1 + p['look'] * 2; c.hull(q(1.9, u, v), [(T1 @ np.array([0, np.sin(k), np.cos(k)]), big) for k in np.arange(12) * .5236] + [(T1 @ np.array([z, 0, 0]), .4) for z in (-1, 1)], 'black'); c.blob(q(2.8, u + big * .42, v - big * .4), big * .30, 'white_')
        tilt = dict(open=-6, soft=-18, fierce=20, shut=-8, wide=-14)[p['eyes']]; up_ = 2.4 if p['eyes'] == 'wide' else 0
        B = T1 @ rot('x', -tilt * s) @ rot('z', -24); c.hull(g1(ed + 2.6, 21.6 + up_, 9. * s), slab(3.2, .9, 7.4, .4), 'tiles', R=B); [c.mark(g1(ed + 2.6, 21.6 + up_, 9. * s) + B @ np.array([x, 1, z]), 1) for z in (-4.6, -1.5, 1.5, 4.6) for x in (0, 1, 2, 3)]
        F = g1(ed + 2.6, 3.4, 10.6 * s); c.hull(F, slab(1.9, 1.3, 5., .4), 'shutter', R=T1)                    # flower boxes sit where cheeks would be
        for k in range(5): z = -3.6 + 1.8 * k; b = F + T1 @ np.array([.4, 2.2 + .8 * (k % 2) + .3 * np.sin(t + k), z]); c.blob(b, 1.5, 'green', new=k == 0); (k % 2 == 0) and c.blob(b + T1 @ np.array([1, 1.4, 0]), 1.25, 'flower')
    # a lamp for a nose
    n = g1(ed + 1, 9.4, 0); sw = np.sin(t) * (1 - p['calm']) * .5 + p['lean'] * .06; c.tube([n, n + T1 @ np.array([3.4, 1.4, 0])], [.8], 'gold'); b = n + T1 @ np.array([3.4, 1, 0]) + (0, -2.6, 0) + (sw, 0, 0); c.blob(b, (2, 2.4, 2), 'warm'); c.hull(b + (0, 2.2, 0), drum(.6, 2.3, 10, .8), 'gold')
    # the door is its mouth, and the steps are its lip
    g0, T0 = on(0), S[0][1]; dd = FLOORS[0][1]; op = p['door']; dh, dw = 8., 5.6
    c.hull(g0(dd + .7, 1.6 + dh, 0), slab(1., dh + 1.2, dw + 1.8, .8), 'trim', R=T0); c.hull(g0(dd + 1.5, 1.6 + dh, 0), slab(.5, dh, dw), 'hall' if op < .3 or not p['lit'] else 'warm', R=T0)
    if op > .3: c.hull(g0(dd + 2.1, 3.4, 0), slab(.3, 1.8, dw), 'hall', R=T0)
    hinge = g0(dd + 2., 1.6 + dh, -dw); D = T0 @ rot('y', 118 * op); m = lambda x, y, z: hinge + D @ np.array([x, y, z], float); c.hull(m(0, 0, dw), slab(.8, dh, dw, .3), 'door', R=D)
    for y, h in ((-3.6, 2.6), (3.4, 2.8)):
        for z in (dw - 2.6, dw + 2.6): [line(c, m(1., y + a, z - 1.6), m(1., y + a, z + 1.6), v) for a, v in ((h, -1), (-h, 1))]; [line(c, m(1., y - h, z + a), m(1., y + h, z + a), v) for a, v in ((-1.6, -1), (1.6, 1))]
    if p['tongue'] > 0:                                                                          # the runner of the hall shoots out of it like a tongue
        a = g0(dd + 11, 3, 0); go_ = K[:, 0]; n = 26; w = 4.2
        for k in range(n): u = k / (n - 1); v = a + go_ * (38 * p['tongue'] * u - 3) + (0, 9 * np.sin(u * 2.9) - 1.4 * u, 0); c.tube([v + (0, -w, 0) * np.array(.35) - K[:, 2] * w, v + (0, w, 0) * np.array(.35) + K[:, 2] * w], [1.5], 'mint' if k // 3 % 2 else 'mustard', new=k % 3 == 0)
        c.tube(bezier([v + (0, 0, 0), v + go_ * 5, v + go_ * 5 + (0, 5, 0), v + (0, 4.6, 0)], 11), [2.4, 1.6], 'mint')
    c.blob(m(1.6, -.4, 2 * dw - 1.6), 1.1, 'gold'); c.hull(m(1.2, 6.2, dw), slab(.3, .4, 2.6), 'gold', R=D)
    P = g0(dd + 1.4, 11, 12.6); c.hull(P, slab(.8, 4., 5.4, .5), 'suit', R=T0); stamp(c, P + T0 @ np.array([1.2, 0, 0]), ['o o o o', 'o o o o', 'ooo ooo', '  o   o', '  o   o'], 5)
    if not p['tiptoe'] > .3: [c.hull(np.array([dd + 4 + 3 * k, 5.4 - 2.6 * k, 0]) + f.o, slab(2.6, 1.2, 8 + k, .4), 'stone') for k in ()]
    c.hull(g0(dd + 3, .9, 0), slab(2.8, 1.2, 8.4, .8), 'stone', R=T0); c.hull(g0(dd + 5.2, -1.2, 0), slab(2.6, 1.1, 6.4, .8), 'stone', R=T0)
    # windows of the lodgers
    window(3, 7.4, -8.6, 3.3, 4.2, blind=.2, shut=0); window(3, 7.4, 8.2, 3.3, 4.2, shut=0); q = window(4, 7.2, 0, 5.6, 4.4, blind=.16)
    window(0, 13, 0, 4., 4.4, side=True, blind=.3); window(1, 11.4, 0, 3.4, 5., side=True, blind=.5); window(3, 7.4, -5, 2.6, 3.8, side=True); window(3, 7.4, 5, 2.6, 3.8, side=True, blind=.4); window(4, 7.2, 2, 3.2, 3.8, side=True)
    # tea on the top floor: a pot stands on the sill
    sp = max(p['tea'], 0); o = q(3.4, 4.2, 1.2); A = S[4][1] @ rot('z', -52 * min(sp * 1.4, 1) - p['lean'] * .5); c.blob(o + (0, 1.2, 0), (2.8, 2.6, 2.9), 'mint'); c.tube([o + A @ np.array([2, 1, 0]), o + A @ np.array([5, 3, 0])], [1., .7], 'mint'); c.blob(o + (0, 4, 0), 1, 'gold')
    if sp:                                                                                       # and there it goes, down over the face
        for k, (z, far) in enumerate(((-3.4, .75), (.6, 1.), (4.2, .5))):                         # three runs that go round the eyes, and drops
            way = [q(3.4, 3., z)] + [on(i)(FLOORS[i][1] + 2.2 + (i == 1), y, zz) for i, y, zz in ((3, 13, z * .4), (3, 1, z * .4), (2, 4, z * .7), (1, 22, z * .3), (1, 12, z * .3), (0, 20, z * 2.), (0, 8, z * 2.4))]; pts = [np.array([np.interp(v, np.arange(8), [w_[a] for w_ in way]) for a in range(3)]) for v in np.linspace(0, 7, 40)]; n = max(2, int(40 * min(1, sp) * far))
            c.tube(pts[:n], [1.9, 1.3, 1.5, 1.2], 'tea'); c.blob(pts[n - 1], 1.9, 'tea', new=False)
        if sp > .8: base = f.o + (dd + 10, .8, 0); [c.blob(base + v, (rr, 1.2, rr * 1.2), 'tea', new=n == 0) for n, (v, rr) in enumerate((((0, 0, 0), 9), ((5, 0, 9), 6), ((3, 0, -10), 7), ((9, 0, 2), 5)))]; [c.blob(base + (4 + 7 * np.cos(a), 4 + 4 * abs(np.sin(a * 2 + t)), 13 * np.sin(a)), 1.3, 'tea') for a in np.arange(5)]
    # the roof is steep and has bent on the way up. Its chimney is a hat that can jump
    D = RT; r = lambda x, y, z: ro + D @ np.array([x, y, z], float); hw, dp, rh = 20.4, 16., 19.
    planes = [((0, -1, 0), 0.)] + [((0, dp * .72, rh * s) / np.hypot(dp * .72, rh) if False else (rh * s / np.hypot(dp, rh), dp / np.hypot(dp, rh), 0), dp * rh / np.hypot(dp, rh)) for s in (-1, 1)] + [((0, 0, s), hw) for s in (-1, 1)]
    c.hull(r(0, -.4, 0), planes, 'tiles', R=D); n_ = np.array([rh, dp, 0]) / np.hypot(dp, rh); L = np.hypot(dp, rh)
    for j, u in enumerate(np.arange(.06, 1, .115)):                                              # rows of tiles, each with its round edge
        for z in np.arange(-hw + .5, hw, .7):
            k = (z + (j % 2) * 2.2) % 4.4; b = r(dp * (1 - u), rh * u + (.9 if k < .8 or k > 3.6 else 0), z) + D @ n_ * .3; c.mark(b, -1, 2)
            if k < .7: c.mark(r(dp * (1 - u - .05), rh * (u + .05), z) + D @ n_ * .3, -1, 2)
    gone = 0 <= p['tile']
    for z, u in ((8, .32), (-10, .55)):                                                          # two tiles hang loose
        if gone and z > 0: c.hull(r(dp * (1 - u), rh * u, z) + D @ n_ * .1, slab(.4, 1.8, 2.2), 'hall', R=D @ rot('z', 35)); continue
        c.hull(r(dp * (1 - u), rh * u, z) + D @ n_ * 1.2, slab(.6, 2., 2.4, .3), 'door', R=D @ rot('z', 28) @ rot('x', 16))
    c.tube([r(0, rh, -hw), r(0, rh, hw)], [1.3], 'tiles')
    for s in (-1, 1): line(c, r(dp, 0, s * (hw + .1)), r(0, rh, s * (hw + .1)), 1)
    c.hull(r(0, 8, hw), drum(1, 3.6, 14), 'trim', R=D @ rot('x', 90)); c.hull(r(0, 8, hw + .8), drum(.6, 2.6, 14), glow, R=D @ rot('x', 90)); [line(c, r(a * -2.4, 8 + b * -2.4, hw + 1.6), r(a * 2.4, 8 + b * 2.4, hw + 1.6), dark) for a, b in ((1, 0), (0, 1))]
    j = 9 * p['cap']; C = D @ rot('x', -7 + 12 * p['cap']); o = r(-6, 15 + j, -9); c.hull(o + C @ np.array([0, 6, 0]), slab(3.4, 7., 3.8, .4), 'stone', R=C); c.hull(o + C @ np.array([0, 13.4, 0]), slab(4.6, 1.3, 5., .4), 'trim', R=C); c.hull(o + C @ np.array([0, 16.2, 0]), drum(1.9, 2.3, 10, 1.8), 'blank', R=C)
    [c.mark(o + C @ np.array([3.5, y, z]), -1) for y in np.arange(0, 12, 3) for z in np.arange(-3, 4) if (z + y) % 4]
    if p['smoke']:
        for k in range(3): u = (p['phase'] + k / 3) % 1; s = p['smoke']; c.blob(o + C @ np.array([0, 19, 0]) + (-14 * u * s - p['lean'] * .2 * u, 9 * u, 2 * np.sin(u * 6)), 1.5 + 2.6 * u * s, 'steam')
    # its letterbox stands beside it and holds on to nothing
    m = f.o * (0, 0, 0) + (-3., 0, 30.); c.tube([m, m + (0, 14, 0)], [1.1], 'bake'); c.hull(m + (0, 17, 0), slab(4.4, 3., 3.2, 1.2), 'mustard'); c.hull(m + (4.6, 17.6, 0), slab(.3, .4, 2.), 'suit'); c.tube([m + (-1, 18, 3.6), m + (-1, 23, 3.6)], [.5], 'trim'); c.hull(m + (.6, 22, 3.6), slab(1.6, 1, .3), 'mint')
    if gone:                                                                                     # and one of them flies
        u = p['tile']; b = r(dp * .7, rh * .32, 8) + K[:, 0] * (14 + 40 * u) + (0, 12 * np.sin(2.8 * u) - 14 * u, 0) + K[:, 2] * 12; c.hull(b, slab(5.4, 5., 1.1, .8), 'door', R=K @ rot('z', 150 * u + 20)); [c.tube([b - K[:, 0] * (9 + 6 * k) + (0, 3 - 3 * k, 0), b - K[:, 0] * (14 + 6 * k) + (0, 4 - 3 * k, 0)], [.7], 'trim') for k in range(2)]
    if p['blush']: [stamp(c, g1(ed + 1.2, 8.4, 17.6 * s), ['b b b', ' b b '], 4) for s in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, r(4, 24, 8), p['sleep'])
    nose = g0(dd + 6, 10, 0); return f.finish(MATS, nose, r(6, 22, 0), nose)


def frames():
    P = lambda **kw: pose(REST, **kw); s = lambda i: np.sin(i * 1.047)
    # calm at the end: straight and cosy
    straight = [P(phase=i / 6, squash=1 + .008 * s(i), eyes='soft' if i != 5 else 'shut', calm=1.) for i in range(6)]
    forward = [P(phase=i / 6, lean=11 + 1.3 * s(i), tiptoe=.5, eyes='fierce', squash=1 + .008 * s(i)) for i in range(6)]
    back = [P(phase=i / 6, lean=-11 + 1.3 * s(i), eyes='wide', squash=1 + .008 * s(i), door=.12) for i in range(6)]
    edge = [P(phase=i / 6, pos=(3, 0, 0), lean=27 + 1.6 * (-1) ** i, tiptoe=1., eyes='wide', door=.55, flap=.8 + .2 * (-1) ** i, cap=.5 + .3 * (i % 2)) for i in range(6)]
    caught = [P(phase=i / 6, pos=(2, 0, 0), lean=17 + .8 * s(i), tiptoe=.6, eyes='soft', blush=1., door=.1, look=.6) for i in range(6)]
    spilled = [P(phase=i / 6, lean=5 + 2 * s(2 * i), eyes='shut' if i % 3 == 2 else 'wide', tea=1., door=.35, flap=.3, blush=1., squash=.97) for i in range(6)]
    F = dict(idle=[P(phase=i / 6, lean=3 + 1.6 * s(i), eyes='shut' if i == 5 else 'open', squash=1 + .01 * s(i)) for i in range(6)], straight=straight, forward=forward, backward=back, edge=edge, caught=caught, spilled=spilled)
    first = F['idle'][0]; go, home = sheet(first, mix)
    F['wind'] = go(P(lean=-7, eyes='fierce', pos=(-4, 0, 0))); hit = P(lean=12, door=1., tongue=1., eyes='fierce', pos=(8, 0, 0), tiptoe=.4); F['slash'] = [hit, hit | dict(lean=8., tongue=.9)] + home(hit, tongue=.3)                       # Front Door
    F['raise'] = go(P(lean=-12, eyes='fierce', cap=.4, flap=.5)); F['final'] = [P(lean=k, eyes='fierce', tile=u, flap=.4, cap=c_) for k, u, c_ in ((9, .15, .8), (11, .5, .4), (8, .95, 0))]                                 # Loose Tile
    F['call'] = [P(lean=2, door=.7, eyes='soft', phase=i / 6) for i in range(6)]
    hurt = P(lean=-14, pos=(-6, 1, 0), eyes='shut', flap=.8, cap=.7); F['hurt'] = [hurt, mix(hurt, first, .5) | dict(eyes='shut')]; F['down'] = [mix(hurt, straight[0], .6) | dict(eyes='shut'), straight[0], straight[1] | dict(blush=1.), straight[2] | dict(blush=1.)]
    return F


pose_ = pose
