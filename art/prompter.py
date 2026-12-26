"""Prompter: she lives in the box at the edge of the stage. She picks up words that nobody said and keeps them in her apron."""
import numpy as np
from opera import GLOW, INK, R, SHINE, STAGE, axes, bubble, disc, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = STAGE | {
    'shell':  (R('183c5c', '246884', '3c9ca4', '84d4c0', 'e0fce0'), .4, .04), 'rib': (R('4c3044', '9c6440', 'e0a850', 'fce090', 'fffcd8'), .5), 'dress': (R('3c2058', '643484', '9454b0', 'c48cd8', 'f0d0f8'), .1),
    'hair': (R('8c84a8', 'c0bcd4', 'e8e8f4', 'ffffff', 'ffffff'), .1, .08), 'lens': (R('70a8d0', 'b8e4f4', 'f0ffff', 'ffffff'), 1.), 'quill': (R('b04c90', 'e080b8', 'ffb8dc', 'ffe8f4', 'ffffff'), .1, .1)}
W, H, OX, OY = 160, 106, 82, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, squash=1.0, hood=0.0, out=0.0, handN=(24, 20, 17), handF=(20, 24, -15), pen=50.0, nod=0, eyes='open', words=1.0, say=0.0, sway=0.0, finger=0.0, sleep=-1.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    o = np.array(p['pos'], float); T = rot('z', -p['lean']) @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    # the hood of the box, which she carries like a snail
    K = T @ rot('z', p['hood']); base = at((-13, 5, 0)); k = lambda v: base + K @ (np.array(v, float) * (1, q, 1))
    n = 9; arch = lambda a, s: k((-4 + s * 34 * np.cos(np.radians(a)) * .5 - 6, 4 + s * 47 * np.sin(np.radians(a)), 0))
    for i in range(n):
        z = (i - 4) / 4; w = np.sqrt(max(1 - (z * .93) ** 2, 0)); top = 50 * w + 5
        pts = [k((-15 * w - 2, 0, 27 * z)), k((-19 * w - 2, top * .6, 27 * z)), k((-9 * w, top * .98, 26 * z)), k((8 * w + 2, top * 1.02, 25 * z)), k((17 * w + 3, top * .88, 25.4 * z))]
        c.tube(bezier(pts[:2] + pts[2:4], 9) + [pts[4]], [4.2, 4.8, 4.6, 4], 'shell' if i % 2 else 'violet', new=True); c.blob(pts[4], (3.4, 4.4, 4.2), 'rib')
    c.blob(at((-12, 17, 0)), (12, 18, 20), 'dark')
    fw = 5 * p['out']; b = lambda v: at(np.array(v, float) + (fw, 0, 0))
    for s in (-1, 1): c.blob(b((9, 2.6, 7 * s)), (6, 3, 4.6), 'boot')
    c.blob(b((0, 13, 0)), (15, 14, 16), 'dress'); c.blob(b((1, 24, 0)), (10.6, 9, 12), 'dress', new=False)

    def arm(hand, s):
        sh = b((3, 24, 11 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 11.5, 11.5, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .75)], [4.6, 4, 4.4], 'dress'); c.tube([lerp(el, hand, .7), lerp(el, hand, .8)], [4.8], 'cream'); c.blob(hand, (3.8, 3.6, 3.8), 'skin'); return hand
    far = arm(p['handF'], -1)
    if p['finger']: c.tube([far, far + (1.4, 7 * p['finger'], 1)], [1.7], 'skin', new=False)
    # an apron full of words that were left lying around
    for i, (y, z, r) in enumerate(((21, -9, 4.4), (23, 1, 5.2), (20, 10, 4.2), (26, -4, 3.6), (25.4, 7, 3.4))): bubble(c, b((13 - (i > 2) * 2, y - 5 + 5 * p['words'] + .8 * np.sin(6.283 * p['phase'] + i * 2), z)), r * min(p['words'], 1.), (-1 if i % 2 else 1, -1))
    c.blob(b((10.4, 12, 0)), (8.6, 8.4, 14.4), 'cream'); c.tube([b((12, 19, -14)), b((18.6, 17.4, 0)), b((12, 19, 14))], [1.7], 'white'); c.tube([b((17.4, 9, -7)), b((19.4, 7.6, 0)), b((17.4, 9, 7))], [.9], 'boa')
    F = T @ rot('y', -12) @ rot('z', -p['nod']); hd = b((5, 40, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.blob(hd, (11.6, 11, 12.4), 'skin', R=F); c.blob(h((-3.4, 4, 0)), (11, 10, 13), 'hair', R=F); c.blob(h((-3, 15.6, 0)), 6, 'hair'); c.tube([h((-9, 17, -5)), h((3, 14.6, 5))], [1.1], 'quill')
    for s in (-1, 1):
        c.blob(h((3, 7, 7 * s)), (6, 4, 6), 'hair', R=F, new=False); e = h((10.6, .8, 5.4 * s)); c.hull(e, disc(.9, 6, 14), 'rib', R=F); c.hull(e + F @ np.array((.8, 0, 0)), disc(.7, 4.6, 14), 'lens', R=F)
        if p['eyes'] == 'shut': c.dot(h((12.6, .2, 5.4 * s)), 5, 1, INK)
        else: c.dot(h((12.6, .4, 5 * s)), 3, 4 if p['eyes'] == 'open' else 3, INK); c.dot(h((12.8, 1.6, 4.6 * s)), 1, 1, SHINE)
        if p['eyes'] == 'fierce': c.tube([h((12.4, 5, 1.8 * s)), h((10.6, 7.6, 9 * s))], [1.1], 'hair')
        c.blob(h((9.4, -4.4, 8 * s)), (1.8, 1.8, 2.4), 'boa', R=F)
    c.blob(h((12.6, -2.4, 0)), 2, 'skin', new=False)
    if p['say'] > 0: c.blob(h((11, -6, 0)), (1.4, 2, 2), 'dark', R=F)
    else: c.dot(h((11.4, -6.2, 0)), 3, 1, hexc('8c3450'))
    bubble(c, h((34, 12, 3)), 9 * p['say'], (1, -1))
    near = arm(p['handN'], 1); D = rot('z', p['pen']); g = lambda v: near + D @ np.array(v, float)      # a quill as long as she is
    c.tube([g((-7, 0, 0)), g((20, 0, 0))], [1.2, .7], 'gold')
    for t in np.linspace(0, 1, 8): c.tube([g((-8 - 16 * t, 1 + 5 * t * t, 0)), g((-13 - 16 * t, 5.4 * np.sin(2.7 * t + .3) + 5 * t * t, 0))], [2.2, 1.2], 'quill', new=t == 0); c.tube([g((-8 - 16 * t, 1 + 5 * t * t, 0)), g((-13 - 16 * t, -4.4 * np.sin(2.7 * t + .3) + 5 * t * t, 0))], [2.2, 1.2], 'quill', new=False)
    c.blob(near + (0, 0, 2), 3, 'skin'); tip = g((20, 0, 0))
    if p['sleep'] >= 0: sleepy(c, h((14, 12, 10)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(squash=1 + .014 * s, hood=1.5 * k, nod=3 * k, handN=(24, 20 + s, 17), pen=50 + 5 * k, handF=(20, 24 - s, -15), words=1 + .1 * s, phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    a = pose(pos=(-6, 0, 0), lean=-9, twist=-24, handN=(-8, 38, 18), pen=150, handF=(21, 26, -13), hood=-6, out=-.4, **mad); F['wind'] = go(a)
    b = pose(pos=(11, 0, 0), lean=16, twist=20, handN=(31, 24, 11), pen=-14, handF=(-2, 24, -17), hood=14, out=1, **mad); F['slash'] = [b, b | dict(pen=-30)] + back(b, **mad)
    d = pose(pos=(-5, 0, 0), lean=-5, twist=16, handF=(-6, 30, -16), handN=(15, 20, 20), pen=30, hood=-4, **mad); F['draw'] = go(d)
    e = pose(pos=(11, 0, 0), lean=15, twist=-16, handN=(33, 30, 8), pen=0, handF=(8, 20, -18), hood=12, out=1.2, **mad); F['stab'] = [e, e | dict(pen=-5)] + back(e, **mad)
    r = pose(pos=(-4, 3, 0), lean=-10, handN=(4, 50, 16), pen=90, handF=(6, 48, -14), hood=-14, words=1.5, **mad); F['raise'] = go(r)
    x = pose(pos=(13, 0, 0), lean=24, handN=(33, 18, 11), pen=-34, handF=(31, 22, -10), hood=22, out=1.4, words=.4, **mad); F['final'] = [mix(r, x, .55) | mad, x, x | dict(pen=-40)] + back(x, **mad)
    # one finger, and everything that wanted to be said ends up in the apron
    g = pose(pos=(-1, 0, 0), handN=(20, 26, 17), pen=70, handF=(17, 34, -4), finger=1., nod=6, hood=4); F['gather'] = [mix(idle, g, t) | dict(words=w, phase=t) for t, w in ((.4, 1.), (.8, 1.2), (1, 1.4), (1, 1.5))]
    v = pose(pos=(4, 0, 0), lean=8, handN=(26, 34, 15), pen=60, handF=(25, 38, -7), finger=1., say=1., out=.8, hood=6, words=.6); F['cast'] = [v, v | dict(say=1.15)] + back(v, say=.4)
    hurt = pose(pos=(-8, 0, 0), lean=-14, handN=(14, 42, 20), pen=100, handF=(14, 44, -18), hood=-16, nod=-10, words=1.8, eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # she closes the box over herself
    d1 = pose(pos=(-1, 0, 0), lean=2, squash=.92, handN=(19, 7, 16), pen=10, handF=(18, 8, -14), hood=16, nod=16, eyes='shut')
    d2 = d1 | dict(lean=5, squash=.84, hood=26, nod=26, words=.8, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, squash=.86)]
    return F
