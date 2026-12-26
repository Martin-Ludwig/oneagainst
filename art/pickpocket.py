"""Pickpocket: a round raccoon on the way home, with a sack of night that is not its own."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, eye, nightcap, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = SOFT | {
    'fur':    (R('2c2440', '504468', '80749c', 'b0a8c4', 'e4dcec'), .1, .04),
    'dark':   (R('140e24', '241a3c', '3c2e58', '5c4c7c', '9484b4'), .1),
    'cream':  (R('7c6484', 'b89cb0', 'e8d4d4', 'fff4ec', 'ffffff'), .1, .06),
    'shirt':  (R('0c3044', '145c70', '209498', '5cd0c0', 'c0f8e4'), .2),
}
W, H, OX, OY = 160, 104, 78, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=6, twist=0, handN=(15, 19, 12), handF=(17, 23, -11), knifeN=20.0, knifeF=38.0, sack=0.0, tail=0.0, nod=0, turn=0, eyes='open', puff=1.0,
            footN=(-3, 0, 7), footF=(4, 0, -6), body=0, shift=(0, 0, 0), cap=.75, sleep=-1.0, out=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=9, mirror=True)
    c.world = rot('z', p['body']) * 1.12; c.stretched = True; c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 9, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist'])
    at = lambda v: o + T @ np.array(v, float)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); c.tube([at((0, 1, 6 * s)), foot + (0, 3, 0)], [5.2, 3.8], 'dark'); c.blob(foot + (2.6, 2.4, 0), (5.4, 2.8, 3.8), 'dark')
    # the tail with its rings, always a little behind
    w = p['tail']; pts = bezier([at((-8, 5, 0)), at((-20, 0 + 4 * w, -3)), at((-27, 12 + 5 * w, -5)), at((-23, 25 + 6 * w, -5))], 11)
    for i in range(10): c.tube([pts[i], pts[i + 1]], [4.2 + 1.8 * np.sin(np.pi * i / 10)], 'dark' if i % 3 == 2 else 'fur', new=i % 3 != 1)
    # the sack: the night looks out of it, and sometimes falls out
    k, q = p['sack'], p['puff']; s0 = at((-13 - 2 * k, 21 + 5 * k, 5)); c.blob(s0, (12.5 * q, 13 * q, 12.5 * q), 'night'); c.blob(s0 + (-3, -4, 1), (12 * q, 10.5 * q, 12 * q), 'night', new=False)
    neck = at((-3, 35 + 4 * k, 7)); c.tube([s0 + (4, 9, 0), neck], [6, 3], 'night', new=False); c.tube([lerp(s0, neck, .72) + (1, 0, 0), lerp(s0, neck, .8) + (1, 0, 0)], [4.6], 'gold')
    for x, y, z in ((-6, 3, 11), (1, -6, 11.4), (-11, -5, 7), (-2, 8, 9.6)): c.blob(s0 + np.array([x, y, z]) * q, 1.1, 'star')
    c.blob(neck + (1, 2, 0), (4, 3, 4), 'night')

    def arm(hand, s, knife):
        sh = at((2, 19, 9 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 9, 9, (-.6, -.7, .5 * s))
        c.tube([sh, el, lerp(el, hand, .4)], [4.2, 3.8], 'shirt'); c.tube([lerp(el, hand, .4), hand], [3.2, 3.4], 'dark'); c.blob(hand, 3.8, 'dark')
        D = rot('z', knife); g = lambda v: hand + D @ np.array(v, float); L = 17
        c.tube([g((-1, 0, 0)), g((4, 0, 0))], [1.5], 'gold'); c.tube([g((4.4, -2.6, 0)), g((4.4, 2.6, 0))], [1.2], 'gold')
        c.poly([g((5, 0, .8)), g((L * .7, 2.6, 0)), g((L + 2, 1.4, 0))], 'steel', normal=(.4, .7, .5)); c.poly([g((5, 0, .8)), g((L + 2, 1.4, 0)), g((L * .6, -1.6, 0))], 'steel', normal=(.2, .1, .8), new=False)
        return hand, g((L + 2, 1.4, 0))
    far, _ = arm(p['handF'], -1, p['knifeF'])
    # a shirt that is a little too small
    c.blob(at((0, 11, 0)), (11, 12.5, 11), 'shirt'); c.blob(at((1.4, 5, 0)), (10.6, 7.4, 10.6), 'fur'); c.blob(at((3.4, 5.2, .6)), (9, 6, 8.6), 'cream')
    F = T @ rot('y', -18 + p['turn']) @ rot('z', -p['nod']); hd = at((3, 30, 0)); h = lambda v: hd + F @ np.array(v, float)
    for s in (-1, 1): c.blob(h((-2, 9.6, 9.4 * s)), (3.2, 5, 4.4), 'fur', R=F @ rot('x', 22 * s)); c.blob(h((.2, 9.4, 9.2 * s)), (1.6, 3, 2.6), 'cream', R=F @ rot('x', 22 * s))
    c.blob(h((0, 0, 0)), (11.6, 11, 13.2), 'fur', R=F); c.blob(h((3.6, -4.6, 0)), (9.4, 6, 10.4), 'cream', R=F, new=False)
    for s in (-1, 1): c.blob(h((6.6, .6, 6 * s)), (5.6, 4.2, 5.4), 'dark', R=F @ rot('x', 16 * s), new=s < 0); c.blob(h((6, 6, 5.4 * s)), (4.6, 1.8, 4.4), 'cream', R=F @ rot('x', 12 * s))
    c.blob(h((11, -3.6, 0)), (4.6, 3.4, 4.4), 'cream', R=F); c.blob(h((15, -2.4, 0)), (1.8, 1.6, 2), 'black', R=F)
    for s in (-1, 1):
        e = h((11.4, .8, 5.4 * s))
        if p['eyes'] == 'shut': c.dot(e, 4, 1, hexc('e4dcec'))
        else: c.dot(e, 3, 4 if p['eyes'] == 'open' else 3, hexc('ffe890')); c.dot(e, 1, 2, INK)
    if p['cap'] >= 0: nightcap(c, h((-1.6, 8.6, 0)), F, 9.2, p['cap'])
    near, tip = arm(p['handN'], 1, p['knifeN'])
    if p['out'] > 0:                                          # a little night that gets away
        for x, y, r in ((-16, 34, 4), (-8, 41, 3), (-21, 44, 2.6)): c.blob(at((x, y + 6 * p['out'], 8)), r * p['out'], 'night'); c.blob(at((x + 1, y + 6 * p['out'] + 1, 8)) + c.toward(r * p['out'] + 1), .9, 'star')
    if p['sleep'] >= 0: sleepy(c, h((4, 12, 6)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # on tiptoe, one eye on the sack
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, 1 + s, 0), lean=6 + s, sack=.12 * k, tail=.5 * k, handN=(15 + k, 19 + s, 12), handF=(17 - k, 23 - s, -11), cap=.75 + .12 * k, puff=1 + .02 * s))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-5, -2, 0), lean=-6, twist=-34, handN=(-6, 33, 15), knifeN=130, handF=(15, 27, -8), knifeF=60, footN=(-10, 0, 8), eyes='fierce', sack=.3, tail=1, cap=.5)
    F['wind'] = go(a)
    b = pose(pos=(10, -1, 0), lean=22, twist=26, handN=(29, 19, 7), knifeN=-16, handF=(-2, 24, -14), knifeF=140, footN=(-10, 0, 7), footF=(15, 0, -6), eyes='fierce', sack=.8, tail=-.6, cap=1)
    F['slash'] = [b, b | dict(knifeN=-30, handN=(28, 14, 7))] + back(b, eyes='fierce')
    d = pose(pos=(-4, -3, 0), lean=14, twist=24, handN=(12, 14, 14), knifeN=0, handF=(-8, 26, -12), knifeF=10, footN=(-9, 0, 7), eyes='fierce', sack=.2, tail=.8)
    F['draw'] = go(d)
    e = pose(pos=(12, -2, 0), lean=26, twist=-30, handN=(-4, 24, 15), knifeN=150, handF=(32, 21, -3), knifeF=2, footN=(-12, 0, 7), footF=(17, 0, -6), eyes='fierce', sack=.9, tail=-.8, cap=1)
    F['stab'] = [e, e | dict(handF=(34, 20, -3))] + back(e, eyes='fierce')
    r = pose(pos=(-3, 6, 0), lean=-14, handN=(4, 46, 13), knifeN=96, handF=(8, 48, -10), knifeF=84, footN=(-9, 3, 7), footF=(3, 6, -6), eyes='fierce', sack=.5, tail=1.2, out=.6, cap=.3)
    F['raise'] = go(r)
    x = pose(pos=(14, -3, 0), lean=34, handN=(30, 12, 9), knifeN=-34, handF=(31, 15, -8), knifeF=-26, footN=(-10, 0, 8), footF=(18, 0, -7), eyes='fierce', sack=1.3, tail=-1, cap=1)
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce', out=0), x, x | dict(sack=1)] + back(x, eyes='fierce')
    g = pose(pos=(-2, -1, 0), lean=-4, twist=-20, handN=(-6, 34, 15), knifeN=200, handF=(6, 24, -12), sack=-.1, turn=30, tail=.6, out=.3)
    F['gather'] = [mix(idle, g, t) | dict(out=u) for t, u in ((.4, 0), (.8, .2), (1, .5), (1, .8))]
    v = pose(pos=(4, 0, 0), lean=12, twist=20, handN=(27, 30, 10), knifeN=30, handF=(12, 26, -14), eyes='fierce', tail=-.4, sack=.4)
    F['cast'] = [v, v | dict(handN=(28, 28, 10))] + back(v)
    hurt = pose(pos=(-7, 1, 0), lean=-20, handN=(10, 36, 16), knifeN=80, handF=(9, 40, -13), knifeF=100, footF=(9, 6, -6), eyes='shut', sack=.9, tail=1.4, nod=-10, out=.5, cap=.1)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', out=0)]
    # it sits down, leans on the night and sleeps
    d1 = pose(pos=(-2, -5, 0), lean=-4, handN=(11, 9, 12), knifeN=-20, handF=(12, 10, -10), knifeF=-16, footN=(9, 0, 9), footF=(12, 0, -8), eyes='shut', nod=14, cap=1)
    d2 = pose(pos=(-3, -7, 0), lean=-16, handN=(9, 7, 10), knifeN=-10, handF=(9, 8, -8), knifeF=-10, footN=(13, 0, 9), footF=(14, 0, -8), eyes='shut', nod=20, cap=1.1, puff=.94, tail=-1, sleep=.1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut', out=0), d1, d2, d2 | dict(sleep=.45, puff=.97)]
    return F
