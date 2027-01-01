"""Ticket Man: a ticket booth that went after the people when they stopped coming. His head turns all the way round."""
import numpy as np
from fair import GLOW, INK, R, SHOW, axes, disc, drum, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab

MATS = SHOW | {
    'red':    (R('54142c', '9c2438', 'dc4048', 'f06c58', 'ffc8a0'), .1, -.12),
    'white':  (R('7c6c98', 'b8a8c4', 'e8dce4', 'fffaf4', 'ffffff'), .1),
    'booth':  (R('143850', '1c6070', '2c9490', '70ccb0', 'd0f8dc'), .3),
    'trim':   (R('5c3044', 'a05c48', 'e0a058', 'fcdc88', 'fffcd0'), .5),
    'skin':   (R('8c4c5c', 'cc8478', 'f4bc9c', 'ffe4c8', 'ffffff'), .1, .06),
    'paper':  (R('b08088', 'e4c0a0', 'fcecc0', 'fffcec', 'ffffff'), .1, .14),
    'dark':   (R('100c28', '1c1840', '30285c'), .1),
}
W, H, OX, OY = 170, 126, 82, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, handN=(21, 22, 18), handF=(22, 30, -18), punch=20.0, bite=.4, strip=60.0, curl=0.0, footN=(0, 0, 8), footF=(2, 0, -8), nod=0, turn=0, hat=0.0, up=0.0,
            eyes='open', back=0.0, sleep=-1.0, phase=0.0, squash=1.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    o = np.array(p['pos'], float) + (0, 8, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); c.tube([at((0, 3, 7 * s)), foot + (0, 3, 0)], [4.4, 3.6], 'boot'); c.blob(foot + (3, 2.8, 0), (7, 3.2, 4.6), 'boot')

    def arm(hand, s):
        sh = at((3, 31, 16 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 14, 14, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .7)], [5, 4.4, 4.2], 'white'); c.tube([lerp(sh, el, .5), lerp(sh, el, .68)], [5.4], 'red'); c.blob(hand, (4.4, 4.2, 4.4), 'skin'); return hand
    far = arm(p['handF'], -1)
    # tickets without an end, and nobody to take them
    D = rot('z', p['strip']); n = 9; pts = [far + D @ np.array([4 + 4.6 * i, 7 * np.sin(i * .62 + p['phase'] * 6.283) * i / n - p['curl'] * i * i * .55, 0]) for i in range(n)]
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]; u = c.toward(2.4) * 0 + (0, 2.2, 3.4); c.poly([a - u, a + u, b + u, b - u], 'paper' if i % 2 else 'cream', normal=(.3, .6, .7))
    # the booth
    y0, hh = 15 * q, 15 * q; c.hull(at((0, 16, 0)), slab(12.4, hh, 15, 2.6), 'booth', R=T)
    for z in (-10, -3.4, 3.4, 10): c.hull(at((12.5, 7, z)), slab(.7, 6 * q, 2.4), 'trim', R=T)
    for x in (-7, 0, 7): c.hull(at((x, 7, 15)), slab(2.5, 6 * q, .7), 'trim', R=T)
    c.hull(at((12.4, 23, 0)), slab(.8, 6 * q, 11), 'dark', R=T); c.hull(at((14.4, 16.6, 0)), slab(4, 1.3, 14.4), 'trim', R=T)
    for i, z in enumerate((-6.5, 0, 6.5)): c.poly([at((13.6, 18.4, z - 2.4)), at((13.6, 18.4, z + 2.4)), at((13.6, 25 + i % 2, z + 2.4)), at((13.6, 25 + i % 2, z - 2.4))], 'paper', normal=(.7, .5, .3))
    for i in range(8):                                         # a striped roof that he wears like a collar
        a, b = (i - .5) * np.pi / 4, (i + .5) * np.pi / 4; m = 'red' if i % 2 else 'white'
        P = lambda r, t, y: at((r * np.cos(t) * .94, y, r * np.sin(t) * 1.06)); c.poly([P(8, a, 41), P(8, b, 41), P(22, b, 31), P(22, a, 31)], m, normal=(np.cos(i * np.pi / 4), .9, np.sin(i * np.pi / 4)))
        c.blob(P(20.6, i * np.pi / 4, 30.4), (4.6, 3.6, 6.4), m, R=T @ rot('y', -i * 45))
    for z in (-14, 0, 14): c.blob(at((20 - abs(z) * .16, 26.8, z)), 1.7, 'lamp')
    F = T @ rot('y', -14 + p['turn']) @ rot('z', -p['nod']); hd = at((1, 53 + p['up'], 0)); h = lambda v: hd + F @ np.array(v, float)
    c.tube([at((0, 38, 0)), at((1, 46 + p['up'], 0))], [5, 4.6], 'steel')
    for k in range(int(3 + p['up'] / 3)): c.hull(at((.5, 41.5 + 3 * k, 0)), drum(.9, 6), 'gold', R=T)
    c.blob(hd, (12.6, 12.2, 13.6), 'skin', R=F)
    # in front he is polite, behind he is glad
    c.tube([h((12.4, -.8, 0)), h((17.6, -2, 0))], [2.6, 3.4], 'skin')
    for s in (-1, 1):
        e = h((11.6, 2.8, 5.6 * s)); c.blob(h((-.5, 0, 13.4 * s)), (3, 4, 2), 'skin', R=F)
        c.tube([h((13.4, -5.4, .6 * s)), h((12.4, -6.6, 4.6 * s)), h((9.2, -5.2, 8.6 * s))], [2, 1.9, .7], 'trim')
        if p['eyes'] == 'shut': c.dot(e, 4, 1, INK)
        else: c.dot(e, 2, 4 if p['eyes'] == 'open' else 3, INK)
        if p['eyes'] == 'fierce': c.tube([h((13.4, 5, 2.6 * s)), h((10.4, 7.6, 9 * s))], [1.2], 'trim')
        if np.cos(np.radians(p['turn'])) < 0:                  # the other face, seen only when he turns
            c.dot(h((-11.6, 3, 5 * s)), 3, 2, INK); c.dot(h((-10.6, -1.6, 8.4 * s)), 3, 2, hexc('f07c8c'))
    c.tube([h((-11, -3, -5)), h((-12.6, -6, 0)), h((-11, -3, 5))], [1.], 'red')
    K = F @ rot('z', 9 + 16 * p['hat']) @ rot('x', 9); k = lambda v: h((-1, 10 + 4 * p['hat'], 0)) + K @ np.array(v, float)
    c.hull(k((0, 3.4, 0)), drum(4, 9.4, 16), 'red', R=K); c.hull(k((0, 1, 0)), drum(1.4, 10, 16), 'gold', R=K); c.hull(k((0, 7.6, 0)), drum(.8, 9.8, 16), 'gold', R=K); c.blob(k((9.8, 4.4, 0)), 1.8, 'lamp')
    # the punch: it bites a small hole into everything
    near = arm(p['handN'], 1); L = 18
    for s in (-1, 1):
        D = rot('z', p['punch'] + s * 22 * p['bite']); g = lambda v: near + D @ np.array(v, float)
        c.tube([g((-8, s * 2.4, 0)), g((0, 0, 1.5 * s)), g((9, 1.6 * s, 0)), g((L, 1.4 * s, 0))], [1.7, 2.2, 2.8, 3.2], 'steel'); c.blob(g((L + 1.5, -.6 * s, 0)), (3.6, 2.4, 3), 'gold', R=D)
    c.blob(near + (0, 0, 3), 2, 'gold'); tip = near + rot('z', p['punch']) @ np.array([L, 0, 0]); c.blob(near + (-3, -1, 2.6), (3, 3.4, 2.6), 'skin')
    if p['sleep'] >= 0: sleepy(c, h((14, 12, 10)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # he bows a little to everyone who walks by
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(lean=1.5 - 1.5 * k, squash=1 + .012 * s, nod=5 - 5 * k, up=.6 * s, handN=(21, 22 + s, 18), bite=.4 + .3 * max(s, 0), handF=(22, 30 - s, -18), phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    a = pose(pos=(-6, 0, 0), lean=-10, twist=-30, handN=(-11, 42, 20), punch=120, bite=1.2, handF=(21, 32, -16), footN=(-7, 0, 9), turn=20, **mad); F['wind'] = go(a)
    b = pose(pos=(11, 0, 0), lean=18, twist=24, handN=(37, 26, 10), punch=-8, bite=0, handF=(-2, 28, -22), strip=150, footN=(-9, 0, 9), footF=(15, 0, -8), hat=.6, **mad); F['slash'] = [b, b | dict(punch=-26, handN=(36, 20, 10))] + back(b, **mad)
    d = pose(pos=(-5, 0, 0), lean=-4, twist=22, handF=(-8, 38, -18), strip=130, handN=(18, 24, 20), bite=.8, footN=(-7, 0, 9), turn=-24, **mad); F['draw'] = go(d)
    e = pose(pos=(11, 0, 0), lean=18, twist=-22, handF=(39, 31, -8), strip=6, handN=(-1, 24, 21), punch=80, footN=(-10, 0, 9), footF=(16, 0, -8), hat=.5, **mad); F['stab'] = [e, e | dict(strip=-8, phase=.4)] + back(e, **mad)
    r = pose(pos=(-5, 2, 0), lean=-12, handN=(4, 60, 18), punch=92, bite=1.5, handF=(6, 58, -17), strip=80, up=7, hat=1, nod=-6, **mad); F['raise'] = go(r)
    x = pose(pos=(14, -1, 0), lean=28, handN=(37, 17, 13), punch=-32, bite=0, handF=(37, 24, -12), strip=-20, footN=(-10, 0, 10), footF=(19, 0, -9), up=3, hat=1.2, **mad); F['final'] = [mix(r, x, .55) | mad, x, x | dict(punch=-38)] + back(x, **mad)
    # his big move: the head goes round, and the next blow meets the wrong side
    g = pose(pos=(-1, 0, 0), handN=(20, 34, 16), punch=70, handF=(21, 36, -15), strip=80, up=4); F['gather'] = [mix(idle, g, t) | dict(turn=u, phase=t) for t, u in ((.4, 60), (.8, 130), (1, 180), (1, 235))]
    v = pose(pos=(4, 0, 0), lean=10, handN=(31, 34, 15), punch=30, bite=1.2, handF=(33, 38, -14), strip=24, hat=.8, up=5); F['cast'] = [v | dict(turn=300), v | dict(turn=350, phase=.4)] + back(v)
    hurt = pose(pos=(-8, 0, 0), lean=-16, handN=(15, 42, 22), punch=100, bite=1.3, handF=(17, 46, -21), strip=110, footF=(11, 6, -8), up=9, hat=1.6, turn=40, nod=-10, eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    d1 = pose(pos=(-1, -5, 0), lean=2, squash=.96, handN=(20, 10, 18), punch=-20, handF=(20, 12, -17), strip=-30, footN=(11, 0, 9), footF=(13, 0, -9), nod=12, eyes='shut', up=-2)
    d2 = d1 | dict(lean=5, squash=.92, nod=24, up=-5, hat=.5, strip=-10., curl=.3, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, squash=.94)]
    return F
