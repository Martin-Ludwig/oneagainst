"""Understudy: he knows every role and has never played one. The costume was made for somebody larger."""
import numpy as np
from opera import GLOW, INK, R, SHINE, STAGE, axes, disc, drum, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = STAGE | {
    'coat':   (R('10403c', '1c7058', '38a470', '84d888', 'e0fcb8'), .3, .02), 'slash': (R('8c3c24', 'd07030', 'f8a844', 'ffdc80', 'fffcd0'), .2, .04),
    'ruff':   (R('8c84b4', 'c4bcdc', 'f0ecf8', 'ffffff', 'ffffff'), .1, .1), 'hose': (R('6c5c84', 'a898b8', 'dcd0e0', 'fcf4fc', 'ffffff'), .1),
    'cape':   (R('401450', '6c2470', 'a03c90', 'd070b4', 'ffc4e0'), .2), 'hair': (R('4c2438', '844038', 'c46c40', 'ec9c58', 'ffd8a0'), .1), 'mask': (R('b89070', 'ecd0a0', 'fff4d4', 'ffffff', 'ffffff'), .3, .08)}
W, H, OX, OY = 178, 126, 94, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, squash=1.0, handN=(24, 30, 20), handF=(23, 38, -20), blade=40.0, stick=84.0, footN=(-3, 0, 7), footF=(5, 0, -7), knees=0.0, nod=0, crown=0.0, ruff=0.0, eyes='open', sway=0.0, sleep=-1.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    o = np.array(p['pos'], float) + (0, 24, 0); T = rot('z', -p['lean']) @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    for i, z in enumerate((-1, -.5, 0, .5, 1)):               # a cape that somebody else will grow into
        w = p['sway']; c.tube(bezier([at((-6, 26, 9 * z)), at((-15, 12, 14 * z)), at((-19 - 6 * w, -8, 17 * z)), at((-30 - 12 * w, -21 + 8 * max(w, 0), 20 * z))], 8), [5, 6.6, 6, 3.4], 'cape' if i % 2 else 'violet')
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); hip = at((0, 0, 6 * s)); kn = lerp(hip, foot + (0, 3, 0), .52) + np.array((3, 0, (-3.4 if p['knees'] else 1.4) * s)); c.tube([hip, kn, foot + (0, 4, 0)], [3.4, 2.9, 2.5], 'hose'); c.blob(foot + (4, 2.6, 0), (8, 2.8, 4), 'slash'); c.blob(foot + (4, 5.4, 0), (1.6, 2, 3), 'gold')

    def arm(hand, s):
        sh = at((2, 25, 13 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 15, 15, (-.5, -.8, .7 * s))
        c.blob(sh, (8, 7.6, 7.6), 'coat'); 
        for y in (-3, 0, 3): c.tube([sh + (4, y + 3, 5 * s), sh + (6.6, y - 3, 3 * s)], [1.1], 'slash', new=False) if s > 0 else None
        c.tube([sh, el, lerp(el, hand, .85)], [4.4, 4, 5.4], 'coat'); c.blob(hand, (3.8, 3.8, 3.8), 'skin'); return hand
    far = arm(p['handF'], -1); D = rot('z', p['stick']); g = lambda v: far + D @ np.array(v, float)     # the face of the one he stands in for
    c.tube([g((-7, 0, 0)), g((11, 0, 0))], [1.3], 'gold'); M = D @ rot('z', -90); m = g((20, 0, 0)); f = lambda v: m + M @ np.array(v, float); c.blob(m, (3.4, 10.6, 8.4), 'mask', R=M)
    for s in (-1, 1): c.dot(f((3.6, 2.4, 3.4 * s)), 3, 2, INK); c.blob(f((2.6, -2.4, 5 * s)), (1.4, 1.8, 2), 'boa', R=M)
    c.tube([f((3, -3.4, -3.6)), f((4, -6.2, 0)), f((3, -3.4, 3.6))], [1.1], 'plush'); c.tube([g((-4, -1, 2)), g((2, -1, 2))], [2], 'skin')
    for s in (-1, 1):                                          # breeches like two pumpkins
        c.blob(at((0, 3, 7.4 * s)), (10.4, 8.6, 8.4), 'coat', R=T)
        for a in (-.7, 0, .7): c.tube([at((9.4 * np.cos(a), 8, 7.4 * s + 7.4 * np.sin(a))), at((11 * np.cos(a), 3, 7.4 * s + 8.4 * np.sin(a))), at((9 * np.cos(a), -2, 7.4 * s + 7 * np.sin(a)))], [1.3], 'slash', new=a == -.7)
    c.blob(at((0, 18, 0)), (10.4, 12.4, 11.4), 'coat'); c.tube([at((9.6, 9, 0)), at((11, 18, 0)), at((9.4, 26, 0))], [1.4], 'slash')
    for y in (12, 18, 24): c.blob(at((11.4, y, 0)), 1.4, 'gold')
    # a ruff that is almost a plate
    N = T @ rot('z', 10 + p['ruff']); nk = at((3, 32, 0))
    for i in range(18): a = i * np.pi / 9; c.blob(nk + N @ np.array([17 * np.cos(a), 1.6 * (-1) ** i, 19 * np.sin(a)]), (4.8, 3, 4.2), 'ruff', R=N @ rot('y', -np.degrees(a)), new=i % 2 == 0)
    c.hull(nk, drum(2, 17, 18), 'ruff', R=N)
    F = T @ rot('y', -12) @ rot('z', -p['nod']); hd = at((5, 44, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.blob(hd, (10, 10.4, 10.6), 'skin', R=F); c.blob(h((-3, 3, 0)), (9.6, 9, 11), 'hair', R=F)
    for s in (-1, 1): c.blob(h((-1, -4, 9.4 * s)), (4, 6, 3.4), 'hair', R=F, new=False)
    c.blob(h((11, -1.4, 0)), (3, 2, 2), 'skin', new=False)
    for s in (-1, 1):
        e = h((9.4, 1, 4.6 * s))
        if p['eyes'] == 'shut': c.dot(e, 4, 1, INK)
        else: c.dot(e, 3, 5 if p['eyes'] == 'open' else 3, INK); c.dot(e, 1, 2, SHINE, dx=-1, dy=-1)
        c.blob(h((8.4, -3.6, 6.4 * s)), (1.6, 1.6, 2.2), 'boa', R=F)
    c.dot(h((10, -5.4, 0)), 2 if p['eyes'] != 'fierce' else 4, 2 if p['eyes'] == 'open' else 1, hexc('8c3450'))
    # the crown slips over one eye whenever it matters
    K = F @ rot('x', 14 + 8 * p['crown']) @ rot('z', 6); k = lambda v: h((-1, 8.4 + 7 * p['crown'] ** 2, 2)) + K @ np.array(v, float)
    c.hull(k((0, 2, 0)), drum(3, 11.6, 16), 'gold', R=K); c.hull(k((0, 5.6, 0)), drum(.8, 10.4, 16), 'plush', R=K)
    for i in range(7): a = i * 2 * np.pi / 7; c.tube([k((11 * np.cos(a), 3, 11 * np.sin(a))), k((14.4 * np.cos(a), 12.4, 14.4 * np.sin(a)))], [3.2, .9], 'gold', new=True); c.blob(k((14.6 * np.cos(a), 13.4, 14.6 * np.sin(a))), 1.8, 'ruff')
    c.blob(k((11.8, 2.2, 0)), 2, 'plush')
    near = arm(p['handN'], 1); D = rot('z', p['blade']); g = lambda v: near + D @ np.array(v, float)     # wood and silver paint
    c.tube([g((-6, 0, 0)), g((3, 0, 0))], [1.9], 'wood'); c.tube([g((4, -6, 0)), g((4, 6, 0))], [1.9], 'slash'); c.tube([g((5, 0, 0)), g((26, 0, 0)), g((31, 0, 0))], [3.2, 2.9, .8], 'wood'); c.tube([g((14, .6, 1.4)), g((28, .4, 1.2))], [1.9, .8], 'steel'); c.blob(near + (0, 0, 2), 3, 'skin')
    if p['sleep'] >= 0: sleepy(c, h((14, 14, 10)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(g((31, 0, 0))), off=ax(m))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # his knees know that this is a stage
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(squash=1 + .012 * s, knees=1. if i % 2 else 0., nod=4 - 4 * k, crown=.12 * s, handN=(24, 30 + s, 20), blade=40 + 4 * k, handF=(23, 38 - s, -20), stick=84 + 6 * s, phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    a = pose(pos=(-7, 0, 0), lean=-10, twist=-28, handN=(-12, 54, 20), blade=140, handF=(22, 40, -15), footN=(-10, 0, 8), crown=-.4, **mad); F['wind'] = go(a)
    b = pose(pos=(12, -2, 0), lean=18, twist=24, handN=(34, 32, 12), blade=-14, handF=(-4, 40, -22), stick=120, footN=(-13, 0, 8), footF=(18, 0, -7), sway=.8, crown=.5, ruff=8, **mad); F['slash'] = [b, b | dict(blade=-34)] + back(b, **mad)
    d = pose(pos=(-5, 0, 0), lean=-5, twist=22, handF=(-8, 46, -19), stick=110, handN=(17, 32, 22), footN=(-8, 0, 8), **mad); F['draw'] = go(d)
    e = pose(pos=(12, -1, 0), lean=18, twist=-24, handF=(36, 42, -8), stick=0, handN=(-3, 34, 23), blade=100, footN=(-12, 0, 8), footF=(18, 0, -7), sway=.8, crown=.6, **mad); F['stab'] = [e, e | dict(stick=-8)] + back(e, **mad)
    r = pose(pos=(-5, 3, 0), lean=-13, handN=(2, 66, 18), blade=96, handF=(5, 66, -17), stick=94, footN=(-8, 1, 8), footF=(4, 6, -7), crown=1, nod=-8, sway=-.2, **mad); F['raise'] = go(r)
    x = pose(pos=(15, -4, 0), lean=30, handN=(37, 24, 13), blade=-34, handF=(36, 34, -11), stick=-10, footN=(-14, 0, 9), footF=(21, 0, -8), sway=1.4, crown=1.2, ruff=14, **mad); F['final'] = [mix(r, x, .55) | mad, x, x | dict(blade=-42)] + back(x, **mad)
    g = pose(pos=(-2, 0, 0), lean=-4, handN=(16, 46, 17), blade=70, handF=(17, 50, -9), stick=88, nod=-6); F['gather'] = [mix(idle, g, t) | dict(knees=k, crown=-.2 * k) for t, k in ((.4, 1.), (.8, 0.), (1, 1.), (1, 0.))]
    v = pose(pos=(4, 0, 0), lean=12, handN=(28, 50, 19), blade=60, handF=(30, 48, -12), stick=40, sway=.6, crown=.8); F['cast'] = [v, v | dict(stick=26)] + back(v)
    hurt = pose(pos=(-9, 0, 0), lean=-17, handN=(13, 52, 25), blade=100, handF=(15, 56, -23), stick=110, footF=(12, 7, -7), nod=-12, crown=1.4, sway=-.6, ruff=-12, eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # a bow that does not end
    d1 = pose(pos=(-1, -13, 0), lean=18, squash=.96, handN=(25, 6, 18), blade=-6, handF=(24, 9, -18), stick=10, footN=(13, 0, 9), footF=(15, 0, -9), nod=16, eyes='shut', crown=.6)
    d2 = d1 | dict(lean=28, squash=.92, nod=26, crown=1., ruff=6, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, squash=.94)]
    return F
