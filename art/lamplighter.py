"""Lamplighter: he puts out the lamps where somebody wants to sleep, as softly as candles on a cake."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, disc, drum, eye, nightcap, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab

MATS = SOFT | {
    'coat':   (R('2c1430', '542448', '843c5c', 'bc6470', 'f0a890'), .1, .02),
    'far':    (R('221028', '421c3c', '682f4e', '945060', 'd08c80'), .1),
    'scarf':  (R('14403c', '207058', '44a878', '8cd89c', 'd8f8c8'), .2),
    'skin':   (R('7c3c48', 'b8685c', 'ec9c80', 'ffc8a4', 'ffecd0'), .2, .08),
    'nose':   (R('8c2c40', 'cc4c50', 'f47c68', 'ffb490', 'ffe0c0'), .4, .06),
    'hair':   (R('6c6080', 'a89cb4', 'dcd4e0', 'fcf8fc', 'ffffff'), .1, .06),
    'pole':   (R('241828', '4c3040', '80544c', 'b88860', 'ecc890'), .3),
    'air':    (R('8cb8e8', 'c8e4fc', 'ffffff'), 'glow'),
}
W, H, OX, OY = 176, 140, 96, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=4, twist=0, handN=(24, 34, 10), handF=(16, 40, -11), pole=80.0, grip=30.0, nod=0, turn=0, eyes='open', cheek=0.0, blow=0.0, lamp=1.0, swing=0.0,
            footN=(-2, 0, 7), footF=(5, 0, -6), coat=0.0, cap=.7, sleep=-1.0, body=0, shift=(0, 0, 0))


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=9, mirror=True); c.world = rot('z', p['body']); c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 13, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist'])
    at = lambda v: o + T @ np.array(v, float)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); c.tube([at((0, 2, 5 * s)), foot + (0, 4, 0)], [4.6, 3.6], 'black'); c.tube([foot + (0, 2.6, 0), foot + (7, 2.2, 0), foot + (10, 4.4, 0)], [3.2, 3.2, 2], 'pole')
    def arm(hand, s):
        sh = at((1, 40, 10 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 15, 15, (-.7, -.6, .6 * s)); m = 'coat' if s > 0 else 'far'
        c.tube([sh, el, lerp(el, hand, .72)], [5.2, 4.8, 5.2], m); c.tube([lerp(el, hand, .7), lerp(el, hand, .78)], [5.4], 'fluff'); c.blob(hand, 4.2, 'skin'); return hand
    far = arm(p['handF'], -1)
    # the coat goes down to the ankles and is wide enough for two pillows
    w = p['coat']; c.hull(at((-1 - 2 * w, 13, 0)), drum(14, 16.5, 16, 10.5), 'coat', R=T); c.blob(at((-.5, 27, 0)), (11.6, 8, 11.8), 'coat', new=False); c.blob(at((0, 37, 0)), (10, 9.6, 12), 'coat', new=False)
    c.hull(at((-1 - 2 * w, 0, 0)), drum(1.6, 17, 16), 'far', R=T)
    for y in (12, 20, 28, 35): c.blob(at((13.6 - .16 * y, y, 1.4)), 1.7, 'gold')
    c.blob(at((-1, 47, 0)), (9, 4, 9.4), 'scarf'); c.blob(at((1, 44.6, 0)), (9.8, 3.4, 10), 'scarf', new=False)
    c.tube(bezier([at((-7, 45, 5)), at((-16, 43 + 3 * w, 6)), at((-22 - 4 * w, 32 + 12 * w, 7))], 8), [3.2, 3.4, 2.4], 'scarf')
    # a lantern hangs at his belt, the last one of the street
    l0 = at((4, 21, 14)); l1 = l0 + (2 * p['swing'], -9, 1); c.tube([l0, l1], [.8], 'gold'); c.hull(l1 - (0, 1, 0), drum(1.2, 3.6, 8, 1.4), 'black'); c.hull(l1 - (0, 5.4, 0), drum(3.2, 3.2, 8), 'lamp' if p['lamp'] > .5 else 'steel'); c.hull(l1 - (0, 9.2, 0), drum(.9, 3.8, 8), 'black')
    F = T @ rot('y', -20 + p['turn']) @ rot('z', -p['nod']); hd = at((3.4, 58, 0)); h = lambda v: hd + F @ np.array(v, float); k = p['cheek']
    c.blob(hd, (10, 11, 10), 'skin', R=F)
    for s in (-1, 1): c.blob(h((5.6, -4, 5.4 * s)), (4.4 + 2.4 * k, 4 + 2.2 * k, 4.2 + 2.4 * k), 'nose' if k > .3 else 'skin', R=F, new=k > .3); c.tube([h((3, 1, 9 * s)), h((-2, -4, 10 * s)), h((-4, -10, 8 * s))], [3.4, 4, 2.6], 'hair')
    c.blob(h((12.4, -.8, 0)), (4.8, 4, 4.4), 'nose', R=F)
    if p['blow'] > 0 or k > .3: c.blob(h((11.4, -7.4, 0)), (1.8, 1.9, 1.9), 'black', R=F)
    else:
        for s in (-1, 1): c.tube([h((12, -4.6, 0)), h((10.6, -6.4, 5 * s)), h((7.6, -5.4, 9 * s))], [2.6, 3, 1.4], 'hair')
    for s in (-1, 1): eye(c, h((10, 3.6, 4.4 * s)), p['eyes'], 2, 4); c.tube([h((10.6, 8 - (1.6 if p['eyes'] == 'fierce' else 0), 2 * s)), h((8.8, 9, 7 * s))], [1.6], 'hair')
    nightcap(c, h((-1, 8, 0)), F, 9.2, p['cap'])
    # the pole with a snuffer on top: a hat for flames
    near = arm(p['handN'], 1); D = rot('z', p['pole']); g = lambda v: near + D @ np.array(v, float); a, L = p['grip'], 88
    c.tube([g((-a, 0, 0)), g((L - a, 0, 0))], [1.7], 'pole'); c.hull(g((L - a + 1, 0, 0)), disc(1.2, 3.4, 10), 'gold', R=D)
    side = -1 if np.cos(np.radians(p['pole'])) > -.1 else 1
    c.tube(bezier([g((L - a - 5, 0, 0)), g((L - a + 1, 9 * side, 0)), g((L - a - 3, 11 * side, 0))], 6), [1.2], 'gold'); top = g((L - a - 5, 11 * side, 0)); c.hull(top, drum(4.4, 6, 12, 1.6), 'gold', R=D @ rot('z', -90)); c.blob(g((L - a + 4, 0, 0)), 2.4, 'gold')
    if p.get('big'):                                                # First Lamplighter: once he lit them
        for r, y, m in ((3.4, 1, 'lamp'), (2.2, 5, 'air')): c.blob(g((L - a + 4 + y, 0, 0)), (r, r * 1.3, r), m)
        for i in range(8): v = i * .785; o_ = g((L - a + 6, 0, 0)); c.tube([o_ + np.array([np.cos(v), np.sin(v), 0]) * 7, o_ + np.array([np.cos(v), np.sin(v), 0]) * 9.4], [.7], 'air')
    if p['blow'] > 0:
        m = h((15, -7, 0)); u = p['blow']; r = np.random.default_rng(2)
        for i in range(5): y, z = (i - 2) * 3.4, 5 * (r.random() - .5); q = 6 + 16 * u + 4 * r.random(); c.tube([m + F @ np.array([q * .35, y * .4, z]), m + F @ np.array([q, y * (.6 + u * .7), z])], [.5, 1.2, .4], 'air')
    if p['sleep'] >= 0: sleepy(c, h((2, 14, 6)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(top), off=ax(h((18, -6, 0))))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, .7 * s, 0), lean=4 + s, handN=(24, 34 + s, 10), handF=(16 + k, 40 + s, -11), pole=80 + 2 * k, swing=s, coat=.1 * k, cap=.7 + .12 * k))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-5, 0, 0), lean=-10, twist=-22, handN=(-10, 48, 16), pole=118, grip=40, handF=(9, 56, -6), footN=(-10, 0, 8), eyes='fierce', swing=-1, cap=.4)
    F['wind'] = go(a)
    b = pose(pos=(10, -2, 0), lean=20, twist=20, handN=(25, 32, 8), pole=6, grip=38, handF=(6, 38, -9), footN=(-9, 0, 8), footF=(16, 0, -6), eyes='fierce', coat=1, swing=1.4, cap=1)
    F['slash'] = [b, b | dict(pole=-6, handN=(25, 28, 8))] + back(b, eyes='fierce')
    d = pose(pos=(-5, -1, 0), lean=2, twist=-30, handN=(-8, 32, 16), pole=14, grip=52, handF=(16, 38, -4), footN=(-11, 0, 8), eyes='fierce', swing=-1)
    F['draw'] = go(d)
    e = pose(pos=(12, -2, 0), lean=18, twist=26, handN=(20, 34, 10), pole=0, grip=34, handF=(26, 36, -6), footN=(-11, 0, 8), footF=(17, 0, -6), eyes='fierce', coat=1.1, swing=1.5, cap=1)
    F['stab'] = [e, e | dict(grip=30)] + back(e, eyes='fierce')
    r = pose(pos=(-4, 3, 0), lean=-14, handN=(-8, 60, 14), pole=122, grip=44, handF=(6, 68, -8), footN=(-9, 0, 8), footF=(6, 3, -6), eyes='fierce', swing=-1.2, cap=.3)
    F['raise'] = go(r)
    x = pose(pos=(13, -4, 0), lean=30, handN=(27, 24, 9), pole=-16, grip=36, handF=(24, 30, -8), footN=(-10, 0, 8), footF=(18, 0, -6), eyes='fierce', coat=1.4, swing=1.6, cap=1.1)
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce'), x, x | dict(coat=1)] + back(x, eyes='fierce')
    # a deep breath, and out goes the light
    g = pose(pos=(-4, 1, 0), lean=-12, nod=-12, handN=(-4, 32, 16), pole=108, handF=(4, 40, -14), cheek=1, eyes='shut', cap=.5, swing=-.6)
    F['gather'] = [mix(idle, g, t) | dict(eyes='shut' if t > .5 else 'open') for t in (.4, .8, 1, 1)]
    v = pose(pos=(5, 0, 0), lean=18, nod=6, handN=(-6, 32, 16), pole=112, handF=(20, 44, -9), cheek=.5, blow=.5, eyes='shut', cap=.2, coat=.6, swing=.8)
    F['cast'] = [v, v | dict(blow=1.1), v | dict(blow=1.5, cheek=.2, lamp=0), mix(v, idle, .6) | dict(blow=0, cheek=0, eyes='open')]
    hurt = pose(pos=(-7, 0, 0), lean=-20, handN=(4, 44, 18), pole=124, handF=(8, 56, -14), footF=(10, 6, -6), eyes='shut', nod=-14, swing=-1.6, cap=.1)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # he sinks down on his own pole
    d1 = pose(pos=(-2, -6, 0), lean=12, handN=(27, 28, 8), pole=88, grip=26, handF=(18, 32, -7), nod=16, eyes='shut', cap=1, footN=(8, 0, 9), footF=(12, 0, -8), lamp=0)
    d2 = pose(pos=(-3, -10, 0), lean=20, handN=(30, 22, 7), pole=92, grip=22, handF=(28, 28, -5), nod=30, eyes='shut', cap=1.1, footN=(12, 0, 9), footF=(15, 0, -8), lamp=0, sleep=.1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, nod=27)]
    return F
