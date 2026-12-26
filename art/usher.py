"""Usher: a seat of the opera that stood up to help. It shows everyone to their place, and it is never the right one."""
import numpy as np
from opera import GLOW, INK, R, SHINE, STAGE, axes, disc, lash, pose as make, sheet, sleepy
from raster import Canvas, hexc, ik, lerp, mix, rot, slab

MATS = STAGE | {'plush': (R('5c1038', '9c2048', 'd83c50', 'f87c68', 'ffc8a4'), .1, .1), 'beam': (R('ffe48c', 'fff8d0', 'ffffff'), 'glow')}
W, H, OX, OY = 178, 122, 92, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, squash=1.0, flap=8.0, handN=(24, 26, 24), handF=(25, 40, -23), whip=-30.0, crack=0.0, torch=14.0, footN=(1, 0, 10), footF=(3, 0, -9), look=0.0, eyes='open', brow=0.0, sleep=-1.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    o = np.array(p['pos'], float) + (0, 17, 0); T = rot('z', -p['lean']) @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):       # carved legs, like every good chair
        foot = np.array(foot, float); hip = at((-3, 2, 11 * s)); c.tube([hip, lerp(hip, foot, .45) + (4, 1, 1.5 * s), foot + (0, 4, 0)], [5, 4, 3], 'gold'); c.blob(foot + (3, 2.8, 0), (6.6, 3.2, 4.8), 'boot')

    def arm(hand, s):
        sh = at((0, 17, 19 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 15, 15, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .75)], [4.6, 4, 4.4], 'violet'); c.tube([lerp(el, hand, .7), lerp(el, hand, .82)], [5.2], 'gold')
        c.blob(hand, (6, 5.6, 6), 'white'); return hand
    far = arm(p['handF'], -1); D = rot('z', p['torch']); g = lambda v: far + D @ np.array(v, float)   # a torch, always pointing somewhere
    c.tube([g((-3, 0, 0)), g((9, 0, 0))], [2.4, 2.6], 'steel'); c.tube([g((9, 0, 0)), g((13, 0, 0))], [3.4, 4.6], 'gold'); c.blob(g((14, 0, 0)), (1.8, 4, 4), 'beam', R=D); c.tube([g((1, -3, 3)), g((6, -3, 2))], [2.2], 'white')
    # the back of the seat is the face
    c.hull(at((-9, 28, 0)), slab(4, 26 * q, 20, 7), 'gold', R=T); c.hull(at((-4.6, 28, 0)), slab(4.4, 23 * q, 17, 6), 'plush', R=T)
    c.blob(at((-8, 55, 0)), (5, 5, 8), 'gold', R=T); c.blob(at((-3.6, 55.6, 0)), 3, 'lamp'); 
    for s in (-1, 1): c.blob(at((-8, 52, 15 * s)), 4.4, 'gold')
    for y, z in ((44, 0), (44, 11), (44, -11), (21, 13), (21, -13)): c.blob(at((.2, y, z)), 1.3, 'gold')
    for s in (-1, 1):
        e = at((-.4, 32, 7 * s)); c.blob(e, (2.2, 6.4, 5.4), 'white', R=T)
        if p['eyes'] == 'shut': c.blob(e + T @ np.array((.8, 1, 0)), (2.4, 6, 5.6), 'plush', R=T); c.dot(e + T @ np.array((3.4, -2.6, 0)), 7, 1, INK)
        else: c.dot(e + T @ np.array((2.2, -.6, p['look'])), 4, 5, INK); c.dot(e + T @ np.array((2.2, 1, p['look'] - .6)), 1, 1, SHINE)
        k = p['brow']; c.tube([at((1.6, 40 - 4 * k, 2.6 * s)), at((1.6, 41 + 2 * k, 7 * s)), at((.8, 39 + 2 * k, 12 * s))], [1.7], 'boot')
    # the seat itself is the mouth
    c.hull(at((-1, 9, 0)), slab(3, 9 * q, 16, 3), 'dark', R=T); K = T @ rot('z', p['flap']); hi = at((-1, 4, 0)); f = lambda v: hi + K @ np.array(v, float)
    c.hull(f((11, -1.6, 0)), slab(11.4, 2.4, 17, 2), 'gold', R=K); c.hull(f((11, 2.4, 0)), slab(11, 3.2, 16, 2.6), 'plush', R=K)
    c.hull(f((22.8, .4, 0)), disc(.8, 3.6, 12), 'white', R=K); c.dot(f((24, .6, 0)), 1, 3, INK)
    for s in (-1, 1): c.tube([at((-4, 18, 19 * s)), at((8, 18.6, 19.4 * s))], [3, 3.4], 'gold'); c.blob(at((9, 18.6, 19.4 * s)), 3.6, 'gold')
    near = arm(p['handN'], 1); tip = lash(c, near, p['whip'], p['crack'], 'violet', 'gold', 1.15)    # the rope that keeps people out
    c.tube([near + (3, 2, 4), near + (4, -2, 4)], [2.4], 'white')
    if p['sleep'] >= 0: sleepy(c, at((6, 52, 14)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # it points here, and then there
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(lean=1.5 * s, squash=1 + .014 * s, flap=9 + 5 * k, handN=(24, 26 + s, 24), whip=-30 + 5 * k, handF=(25, 40 - s, -23), torch=14 + 12 * s, look=2 * s, phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce', brow=1.)
    a = pose(pos=(-7, 0, 0), lean=-12, twist=-26, handN=(-10, 56, 24), whip=130, handF=(23, 40, -18), footN=(-8, 0, 11), flap=26, **mad); F['wind'] = go(a)
    b = pose(pos=(9, 0, 0), lean=18, twist=20, handN=(35, 38, 16), whip=-10, crack=1, handF=(-4, 40, -26), torch=120, footN=(-10, 0, 10), footF=(16, 0, -9), flap=-8, **mad); F['slash'] = [b, b | dict(whip=-24)] + back(b, crack=0, **mad)
    d = pose(pos=(-5, 0, 0), lean=-6, twist=22, handF=(-10, 50, -22), torch=110, handN=(18, 32, 26), footN=(-7, 0, 10), flap=20, **mad); F['draw'] = go(d)
    e = pose(pos=(11, 0, 0), lean=18, twist=-22, handF=(38, 40, -10), torch=-6, handN=(-2, 34, 27), whip=100, footN=(-11, 0, 10), footF=(17, 0, -8), flap=-10, **mad); F['stab'] = [e, e | dict(torch=-14)] + back(e, **mad)
    r = pose(pos=(-5, 5, 0), lean=-14, handN=(2, 72, 22), whip=96, handF=(6, 72, -20), torch=80, footN=(-6, 3, 10), footF=(5, 6, -9), flap=58, **mad); F['raise'] = go(r)
    x = pose(pos=(14, -1, 0), lean=30, handN=(38, 26, 16), whip=-28, crack=1, handF=(38, 32, -14), torch=-24, footN=(-12, 0, 11), footF=(20, 0, -10), flap=-14, **mad); F['final'] = [mix(r, x, .55) | mad | dict(crack=.2), x, x | dict(whip=-34)] + back(x, crack=0, **mad)
    g = pose(pos=(-1, 0, 0), handN=(18, 46, 20), whip=60, handF=(20, 50, -18), torch=70, flap=50); F['gather'] = [mix(idle, g, t) | dict(look=u) for t, u in ((.4, 2), (.8, -2), (1, 2), (1, -2))]
    v = pose(pos=(4, 0, 0), lean=10, handN=(32, 44, 18), whip=30, crack=.6, handF=(33, 48, -16), torch=10, flap=-6, brow=1.); F['cast'] = [v, v | dict(torch=0)] + back(v, crack=0)
    hurt = pose(pos=(-8, 0, 0), lean=-18, handN=(14, 56, 28), whip=100, handF=(16, 60, -26), torch=100, footF=(12, 7, -9), flap=66, brow=-1., eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # it folds up, as seats do when everybody has gone home
    d1 = pose(pos=(-2, -12, 0), lean=2, squash=.97, handN=(20, 6, 26), whip=-10, handF=(20, 8, -24), torch=-14, footN=(14, 0, 12), footF=(16, 0, -11), flap=60, eyes='shut', brow=-.5)
    d2 = d1 | dict(lean=6, squash=.93, flap=86, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, squash=.95)]
    return F
