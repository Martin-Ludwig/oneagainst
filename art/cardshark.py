"""Card Shark: a shark in tails who plays with an open hand, because he cannot hold on to his cards."""
import numpy as np
from fair import GLOW, INK, R, SHOW, axes, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = SHOW | {
    'skin':   (R('1c3468', '34589c', '5c8ccc', '98c4ec', 'e4f8ff'), .5, .02),
    'pale':   (R('7c84ac', 'b4c0d8', 'e4ecf4', 'ffffff', 'ffffff'), .2, .08),
    'coat':   (R('2c1040', '4c1c60', '783490', 'ac60bc', 'e8b0ec'), .3),
    'lining': (R('78205c', 'c04080', 'f080a8', 'ffc0cc'), .2),
    'mouth':  (R('401028', '701c38', 'a83450'), 0),
    'card':   (R('9c8cac', 'd8d0dc', 'fcf8ec', 'ffffff', 'ffffff'), .1, .14),
}
W, H, OX, OY = 176, 128, 86, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=4, twist=0, handN=(19, 25, 17), handF=(24, 33, -16), fan=1.0, fanA=70.0, one=45.0, footN=(-3, 0, 9), footF=(4, 0, -8), nod=0, turn=0, jaw=.25, tail=0.0, eyes='open',
            lost=-1.0, thrown=0.0, sleep=-1.0, phase=0.0, squash=1.0)
SUITS = (hexc('d84060'), INK)


def pose(**kw): return make(BASE, **kw)


def card(c, at, D, size, i):
    """A playing card. It knows only two suits, and he does not care which."""
    g = lambda v: at + D @ (np.array(v, float) * size)
    c.poly([g((-3.6, -5.4, 0)), g((3.6, -5.4, 0)), g((3.6, 5.4, 0)), g((-3.6, 5.4, 0))], 'card', normal=(.3, .5, .8)); c.dot(g((0, 0, .3)), 2, 2, SUITS[i % 2])


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    o = np.array(p['pos'], float) + (0, 9, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1)); Z = np.linalg.inv(c.V)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); c.tube([at((0, 2, 8 * s)), foot + (0, 3, 0)], [6, 4], 'coat'); c.blob(foot + (3.4, 2.8, 0), (7, 3.2, 4.4), 'boot')
    # his own tail hangs out between those of the coat
    w = p['tail']; pts = bezier([at((-8, 12, 0)), at((-20, 6, 2)), at((-29, 5 + 4 * w, 3)), at((-34, 13 + 6 * w, 4))], 7); c.tube(pts, [9, 5.6, 3], 'skin')
    e = pts[-1]
    for a, l in ((118 + 14 * w, 17), (208 + 14 * w, 11)):
        D = rot('z', a); c.tube([e, e + D @ np.array([l * .6, 1.4, 0]), e + D @ np.array([l, 0, 0])], [3.6, 2.6, .7], 'skin', new=False)
    for s in (-1, 1): c.tube([at((-5, 20, 8 * s)), at((-13, 8, 11 * s)), at((-19 - 3 * w, -4, 11 * s))], [7, 6, 2.2], 'coat')

    def arm(hand, s):
        sh = at((3, 32, 15 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 15, 15, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .7)], [6, 5.2, 5], 'coat'); c.tube([lerp(el, hand, .68), lerp(el, hand, .8)], [5.4], 'white'); c.blob(hand, (4.8, 4.6, 4.8), 'skin'); return hand
    far = arm(p['handF'], -1)
    for i in range(5):                                         # the open hand
        a = p['fanA'] + (i - 2) * 23 * p['fan']; D = Z @ rot('z', 180 - a - 90); card(c, far + D @ np.array([0, 9, 0]) + c.toward(2 + i * .5), D, 1.1, i)
    # one line from the belly to the nose: a fish that learned to stand
    c.blob(at((0, 17, 0)), (16, 18, 17), 'coat', R=T); c.blob(at((0, 34, 0)), (15, 16, 16), 'coat', R=T, new=False); c.blob(at((5, 22, 0)), (12.6, 18, 12), 'pale', R=T)
    for y in (12, 20, 28): c.blob(at((17.2 - abs(y - 22) * .14, y, 0)), 1.5, 'gold')
    for s in (-1, 1): c.poly([at((14, 36, 1.5 * s)), at((8, 42, 11 * s)), at((9, 24, 13.4 * s)), at((13.6, 21, 9 * s))], 'lining', normal=(.6, .3, .6 * s))
    F = T @ rot('y', -14 + p['turn']) @ rot('z', -p['nod']); hd = at((2, 53, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.tube([h((-14, 5, 0)), h((-15, 15, 0)), h((-22, 26, 0))], [6.6, 5, .8], 'skin')                  # the fin, always above every crowd
    c.blob(h((-3, 0, 0)), (16.4, 14.4, 16), 'skin', R=F); c.blob(h((9, 5, 0)), (15.4, 9, 12.6), 'skin', R=F @ rot('z', 8), new=False); c.blob(h((19, 7.6, 0)), (7.4, 5.4, 7), 'skin', R=F, new=False)
    J = F @ rot('z', -26 * p['jaw']); j = lambda v: h((-2, -4, 0)) + J @ np.array(v, float)
    c.blob(h((9, -2.4, 0)), (11, 5, 10.8), 'mouth', R=F); c.blob(j((7.6, -5.4, 0)), (12.6, 4.8, 11.6), 'pale', R=J)
    for s in (-1, 1):
        for i, x in enumerate((19.6, 16.4, 12, 7)): z = (3, 7.4, 9.8, 11)[i] * s; c.poly([h((x + 1, .2, z - 1.9)), h((x + 1, .2, z + 1.9)), h((x + .8, -4.6, z))], 'white', normal=(.5, .4, .7))
        for i, x in enumerate((17.4, 13, 8)): z = (4.4, 8, 10.2)[i] * s; c.poly([j((x, -3, z - 1.6)), j((x, -3, z + 1.6)), j((x, .6, z))], 'white', normal=(.5, .4, .7))
        v = h((10.6, 9.6, 10.6 * s)); c.blob(h((9.4, 9.6, 9.2 * s)), (4, 4, 3.4), 'pale', R=F)
        if p['eyes'] == 'shut': c.dot(v, 5, 1, INK)
        else: c.dot(v, 3, 4 if p['eyes'] == 'open' else 3, INK); c.dot(v, 1, 1, hexc('ffffff'), dx=-1, dy=-1)
        if p['eyes'] == 'fierce': c.tube([h((14, 12.6, 6 * s)), h((7, 15.4, 12 * s))], [1.7], 'skin')
        for k in range(3): c.tube([h((-3 - 3.2 * k, 0, (15.6 - .7 * k) * s)), h((-3.6 - 3.2 * k, -6, (14.6 - .7 * k) * s))], [.7], 'coat')
    for s in (-1, 1): c.hull(at((17, 40, 4.4 * s)), [((1, 0, 0), 1.6), ((-1, 0, 0), 1.6), ((0, .8, -.6 * s), 2.2), ((0, -.8, -.6 * s), 2.2), ((0, 0, s), 4.4)], 'red', R=T)
    c.blob(at((18.4, 40, 0)), 2, 'gold')
    near = arm(p['handN'], 1); D = Z @ rot('z', 180 - p['one'] - 90)
    if p['thrown'] <= 0: card(c, near + D @ np.array([0, 7.5, 0]) + c.toward(4), D, 1.15, 1)
    else:
        for i in range(5): v = near + np.array([13 * p['thrown'] + 5 * i, 8 * np.sin(i * 2.2) + 3, 4]); card(c, v, Z @ rot('z', 40 * i), .85, i)
    if p['lost'] >= 0: t = p['lost']; card(c, far + np.array([9 + 7 * np.sin(5 * t), 8 - 38 * t, 6]), Z @ rot('z', 70 + 260 * t), .95, 0)   # one always gets away
    if p['sleep'] >= 0: sleepy(c, h((20, 14, 12)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(near + D @ np.array([0, 13, 0])), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(lean=4 + 1.4 * s, squash=1 + .012 * s, tail=.6 * k, handN=(19, 25 + s, 17), one=45 + 6 * k, fan=1 + .06 * k, handF=(24, 33 - s, -16), jaw=.25 + .1 * s, lost=t * 1.1))
    idle = F['idle'][0] | dict(lost=-1.); go, back = sheet(idle, mix); mad = dict(eyes='fierce', lost=-1.)
    a = pose(pos=(-7, -1, 0), lean=-10, twist=-30, handN=(-13, 42, 19), one=130, handF=(23, 34, -14), footN=(-9, 0, 10), jaw=.1, tail=.9, eyes='fierce'); F['wind'] = go(a, **mad)
    b = pose(pos=(11, -1, 0), lean=22, twist=24, handN=(37, 27, 9), one=-6, handF=(0, 30, -20), fanA=110, footN=(-10, 0, 9), footF=(16, 0, -8), jaw=1, tail=-.8, eyes='fierce'); F['slash'] = [b, b | dict(one=-24, handN=(36, 21, 9))] + back(b, **mad)
    d = pose(pos=(-5, -1, 0), lean=-4, twist=22, handF=(-7, 44, -18), fanA=110, fan=.3, handN=(17, 24, 19), footN=(-8, 0, 9), jaw=.1, tail=.6, eyes='fierce'); F['draw'] = go(d, **mad)
    e = pose(pos=(12, -1, 0), lean=24, twist=-22, handF=(40, 34, -6), fanA=6, fan=.25, handN=(-2, 26, 21), one=100, footN=(-11, 0, 9), footF=(18, 0, -7), jaw=1, tail=-1, eyes='fierce'); F['stab'] = [e, e | dict(fan=.5)] + back(e, **mad)
    r = pose(pos=(-5, 1, 0), lean=-14, handN=(3, 62, 17), one=86, handF=(6, 64, -16), fanA=92, fan=1.5, nod=-10, jaw=.8, tail=1.3, eyes='fierce'); F['raise'] = go(r, **mad)
    x = pose(pos=(15, -2, 0), lean=36, handN=(35, 17, 14), one=-30, handF=(38, 24, -12), fanA=-10, fan=1.6, footN=(-11, 0, 10), footF=(20, 0, -8), jaw=1.3, tail=-1.4, eyes='fierce', thrown=.8); F['final'] = [mix(r, x, .55) | mad | dict(thrown=0), x, x | dict(thrown=1.4)] + back(x, thrown=0, **mad)
    g = pose(pos=(-1, 0, 0), lean=0, handN=(23, 34, 10), one=80, handF=(24, 36, -8), fanA=84, nod=10, jaw=.4); F['gather'] = [mix(idle, g, t) | dict(fan=u) for t, u in ((.4, .8), (.8, .1), (1, 1.4), (1, .2))]
    v = pose(pos=(5, 0, 0), lean=12, twist=14, handN=(33, 36, 14), handF=(16, 34, -18), jaw=.8, eyes='fierce', thrown=.3, tail=-.5); F['cast'] = [v, v | dict(thrown=1.2)] + back(v, thrown=0)
    hurt = pose(pos=(-8, 0, 0), lean=-18, handN=(14, 46, 22), one=110, handF=(18, 50, -20), fan=1.9, footF=(11, 6, -8), eyes='shut', nod=-14, jaw=1.1, tail=1.5, lost=.3); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # the cards make a pillow
    d1 = pose(pos=(-2, -6, 0), lean=6, squash=.95, handN=(20, 12, 17), one=-10, handF=(22, 12, -14), fanA=0, footN=(11, 0, 11), footF=(14, 0, -10), eyes='shut', nod=14, jaw=.1)
    d2 = pose(pos=(-3, -8, 0), lean=10, squash=.9, handN=(21, 8, 15), one=-20, handF=(23, 8, -12), fanA=-6, footN=(14, 0, 12), footF=(16, 0, -11), eyes='shut', nod=22, jaw=.35, tail=-1, sleep=.1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut', lost=.6), d1, d2, d2 | dict(sleep=.45, squash=.92)]
    return F
