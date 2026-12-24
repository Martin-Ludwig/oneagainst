"""Ape: a silverback that walks on its knuckles. The jungle belongs to it, and it
says so with both fists on its chest."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from jungle import PLANT, R, fur, pose as make, sphere, calm

MATS = PLANT | {
    'fur':    (R('191a2a', '323850', '566079', '8794a6', 'c6d4d4'), .1, -.09),
    'silver': (R('2c3248', '5a647c', '8e9cac', 'c4d2d2', 'f8fcf0'), .1, -.06),
    'chest':  (R('1e141e', '3a2934', '5a4048', '7c5a5a', 'b08a80'), .2),
    'skin':   (R('1e141e', '3e2c36', '66494e', '96706a', 'd0a890'), .35),
}
W, H, OX, OY = 146, 104, 74, 12
SIZE = (W, H, OX, OY)
G = 1.10

BASE = dict(hip=(-11, 19, 0), lean=40, twist=0, breath=0.0, head=(0, 0), nod=0, look=26, jaw=0.0, eyes='open',
            handN=(17, 4, 21), handF=(22, 4, -19), fistN=0, fistF=0, footN=(-9, 0, 12), footF=(-13, 0, -12), body=0, brow=0.0)
COAT = sphere(90, 3)
MANE = sphere(46, 5)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=10, mirror=True)
    c.world = rot('z', p['body'])
    A = lambda v: np.array(v, float) * G
    hip = A(p['hip']); T = rot('y', p['twist'])
    B = T @ rot('z', -p['lean'])
    at = lambda v: hip + B @ A(v)
    q = 1 + .03 * p['breath']
    back = lambda d: d[0] < .35

    def leg(foot, s):
        foot = A(foot); h = at((-1, -1, 8.5 * s))
        knee, end = ik(h, foot + A((0, 4, 0)), 10 * G, 10 * G, (1, .5, .9 * s))
        c.tube([h, lerp(h, knee, .6), knee], [8.2 * G, 7.4 * G, 6 * G], 'fur')
        c.tube([knee, end], [5.8 * G, 4.4 * G], 'fur')
        for i, (t, a) in enumerate(((.2, 0), (.35, 40), (.5, -35), (.6, 15), (.75, 60), (.8, -20), (.95, 30), (1, -5))):
            o = np.array([.35 * np.sin(np.radians(a * 2)), np.sin(np.radians(a)) * .6 - .1, s * np.cos(np.radians(a))]); b = lerp(h, knee, t)
            c.tube([b + o * 6.4 * G, b + o * 8.2 * G + A((-.8, -5, 0))], [2.3, .3], 'fur', new=False)
        for i in range(5): c.tube([lerp(knee, end, i / 5) + A((-3, 1, 2 * s)), lerp(knee, end, i / 5) + A((-6.6, -3, 3 * s))], [2.2, .3], 'fur', new=False)
        c.tube([foot + A((-3, 2.4, 0)), foot + A((4, 2.2, 1 * s))], [3.4 * G, 3.1 * G], 'skin')
        for z in (-2.4, 0, 2.4): c.tube([foot + A((4, 1.9, z)), foot + A((7.8, 1.3, z * 1.3))], [1.8 * G, 1.3 * G], 'skin')

    def arm(hand, s, up):
        sh = at((1, 19, 16.0 * s)); hand = A(hand)
        el, end = ik(sh, hand, 19 * G, 19 * G, (-.55, .0 - .7 * up, 1.0 * s))
        c.blob(sh, A((9.4, 9.6, 8.4)), 'fur', R=B); fur(c, sh, A((9.4, 9.6, 8.4)), 'fur', B, MANE, 5, 2.6, (-.3, -.6, 0), back)
        c.tube([sh, lerp(sh, el, .5), el], [8.2 * G, 7.6 * G, 6.4 * G], 'fur')
        c.tube([el, lerp(el, end, .35), end], [6.8 * G, 7.6 * G, 5.0 * G], 'fur')
        d = end - el; d = d / (np.linalg.norm(d) + 1e-6); side = np.cross(d, (0, 0, 1.)); side /= np.linalg.norm(side) + 1e-6
        if side[0] > 0: side = -side
        u = el - sh; u = u / (np.linalg.norm(u) + 1e-6)
        for a0, a1, v, r0, r1, n in ((sh, el, u, 8.0, 6.6, 7), (el, end, d, 7.0, 5.4, 9)):   # shaggy all around, longest at the elbow
            s1 = np.cross(v, (0, 0, 1.)); s1 /= np.linalg.norm(s1) + 1e-6; s1 = -s1 if s1[0] > 0 else s1; s2 = np.cross(v, s1)
            for i in range(n):
                for k, b in enumerate((0, 50, -50, 105, -105, 160)):
                    t = (i + .5 * (k % 2) + .2) / n; b = np.radians(b + 17 * (i % 3)); o = np.cos(b) * s1 + np.sin(b) * s2; w = lerp(r0, r1, t) * G; ln = 6.5 + 3 * np.cos(b) if t < .9 else 5
                    c.tube([lerp(a0, a1, t) + o * w * .74, lerp(a0, a1, t) + o * (w + 1.7 + .8 * np.cos(b)) + v * ln * .75 + (0, -1.4, 0)], [2.2, .3], 'fur', new=False)
        ring = lambda t, r: c.tube([lerp(el, end, t) + (np.cos(a) * side + np.sin(a) * np.cross(d, side)) * r * G + d * 1.2 * np.sin(a) for a in np.linspace(0, 2 * np.pi, 13)], [1.25 * G], 'liana')
        ring(.80, 5.4); ring(.93, 5.0)          # a liana for a wristband
        k = end + d * 3.6 * G                      # the fist
        F = np.column_stack([side, d, np.cross(side, d)])
        c.blob(k, A((5.6, 5.4, 5.6)), 'skin', R=F)
        for z in (-3.6, -1.2, 1.2, 3.6): c.blob(k + F @ A((-1.2 + .3 * abs(z), 3.6, z)), A((3.2, 2.4, 1.7)), 'skin', R=F)
        c.tube([k + F @ A((3.8, -1, 3 * s)), k + F @ A((4.6, 3, 2.2 * s))], [2.0 * G, 1.6 * G], 'skin')
        return el, k

    leg(p['footF'], -1)
    far = arm(p['handF'], -1, p['fistF'])[1]

    # pelvis, belly and the barrel of a chest
    c.blob(at((-1, 1, 0)), A((12, 11, 12.5)), 'fur', R=B); fur(c, at((-1, 1, 0)), A((12, 11, 12.5)), 'fur', B, COAT, 4.5, 2.4, (-.4, -.5, 0), back)
    c.blob(at((1.5, 8, 0)), A((13.4 * q, 12, 14.5 * q)), 'fur', R=B)
    c.blob(at((0, 17, 0)), A((13.6 * q, 13, 17.5)), 'fur', R=B)
    c.blob(at((-3.2, 11, 0)), A((12.4, 14, 14.6)), 'silver', R=B); fur(c, at((-3.2, 11, 0)), A((12.4, 14, 14.6)), 'silver', B, COAT, 5, 2.6, (-.4, -.5, 0), lambda d: d[0] < .1)
    c.blob(at((-1, 23, 0)), A((11.5, 8.5, 14)), 'fur', R=B); fur(c, at((-1, 23, 0)), A((11.5, 8.5, 14)), 'fur', B, MANE, 5, 2.6, (-.4, -.4, 0), back)
    c.new()      # bare skin where it beats
    for s in (-1, 1): c.blob(at((8.0, 16.8, 6.6 * s)), A((6.6 * q, 7.4, 8.6)), 'chest', R=B @ rot('y', -20 * s), new=False)
    for y in (9.4, 4.6): c.blob(at((11.2, y, 0)), A((3.8 * q, 3.0, 7.6)), 'chest', R=B)

    # the head sits low, in front of the shoulders
    hc = at((8.5, 26.5, 0)) + A((3.5 + p['head'][0], 2.5 + p['head'][1], 0))
    D = T @ rot('y', -p['look']) @ rot('z', -p['nod'])
    h = lambda v: hc + D @ A(v) * 1.14
    j = p['jaw']
    c.blob(h((-1.4, 2, 0)), A((8.6, 8.6, 7.8)), 'fur', R=D)
    c.blob(h((-3.2, 5.4, 0)), A((7.4, 6.4, 4.8)), 'fur', R=D @ rot('z', 24), new=False); fur(c, h((-3.2, 5.4, 0)), A((7.4, 6.4, 5.2)), 'fur', D @ rot('z', 24), sphere(34, 8), 4, 2.0, (-.8, -.1, 0), lambda d: d[1] > -.2 and d[0] < .75)
    for s in (-1, 1):
        fur(c, h((-1.4, 0, 0)), A((8.2, 8.4, 7.6)), 'fur', D, [np.array([.05, -.5, .86 * s]), np.array([-.2, -.2, .95 * s]), np.array([-.3, -.7, .7 * s])], 5, 2.6, (-.2, -.7, 0))
        c.blob(h((-1.0, 1.4, 7.8 * s)), A((2.0, 2.6, 1.4)), 'skin', R=D)
    if j > .15:
        c.blob(h((7.2, -4.6 - 1.4 * j, 0)), A((4.4, 2.8 + 2.0 * j, 4.6)), 'gum', R=D)
    c.blob(h((5.6 + 1.0 * j, -5.2 - 4.4 * j, 0)), A((6.0, 2.9, 5.4)), 'skin', R=D @ rot('z', -14 * j))
    c.blob(h((5.8, .8, 0)), A((3.8, 4.8, 6.0)), 'skin', R=D)
    c.blob(h((7.4, -2.6, 0)), A((5.8, 4.2, 6.2)), 'skin', R=D)
    for s in (-1, 1): c.blob(h((11.4, -.6, 1.7 * s)), A((1.7, 1.5, 1.7)), 'skin', R=D)
    c.new()
    for z in np.linspace(-5.6, 5.6, 9): c.blob(h((7.0 - abs(z) * .18, 4.4 + (.16 * abs(z) - .7) * (.4 + p['brow']), z)), A((2.5, 1.5, 1.6)), 'chest', new=False)
    if j > .3:
        for s in (-1, 1):
            c.tube([h((10.6, -4.6, 3.4 * s)), h((10.8, -7.2, 3.2 * s))], [1.5 * G, .4], 'tooth')
            c.tube([h((10.4, -4.6 - 4.4 * j, 3.6 * s)), h((10.8, -2.2 - 4.4 * j, 3.7 * s))], [1.2 * G, .4], 'tooth')
        c.tube([h((12.2, -5.2, -1.8)), h((12.2, -5.2, 1.8))], [.9], 'tooth')
    dark, amber = hexc('160c14'), hexc('ffb030')
    for v in ((9.4, 2.0, 3.0), (9.4, 2.0, -2.6)):
        if p['eyes'] == 'shut': c.dot(h(v), 3, 1, dark)
        else: c.dot(h(v), 4, 3, dark); c.dot(h(v), 2, 2, amber); c.dot(h(v), 1, 1, hexc('fff4c0'))
    for s in (-1, 1): c.dot(h((13.2, -.8, 1.7 * s)), 1, 1, dark)

    leg(p['footN'], 1)
    el, near = arm(p['handN'], 1, p['fistN'])
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, calm(twin), dict(hilt=ax(lerp(el, near, .5)), tip=ax(near), off=ax(at((14, 17, 0))))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):          # heavy breath, the weight goes from one fist to the other
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(hip=(-11 + .5 * k, 19 + .6 * s, 0), lean=40 - 1.4 * s, breath=s, head=(.4 * k, .7 * s), nod=2 * k, handN=(17, 4, 21), handF=(22, 4, -19)))
    idle = F['idle'][0]
    go = lambda b, ts=(.35, .7, .9, 1), **kw: [mix(idle, b, t) | kw for t in ts]
    back = pose(hip=(-15, 17, 0), lean=26, twist=-26, head=(0, -2), look=30, handN=(-15, 27, 24), handF=(20, 4, -20), fistN=1.6, brow=1, footN=(-14, 0, 13), footF=(-16, 0, -12))
    F['wind'] = go(back)
    punch = pose(hip=(2, 20, 0), lean=30, twist=34, head=(-1, 2), look=8, jaw=.55, handN=(56, 33, 9), handF=(14, 5, -23), brow=1, footN=(-13, 0, 13), footF=(4, 0, -11))
    F['slash'] = [punch, punch, mix(punch, idle, .4), mix(punch, idle, .75) | dict(jaw=0)]
    # it rises and drums
    tall = dict(hip=(-9, 21, 0), lean=-6, look=30, brow=1, fistN=1, fistF=1, footN=(-7, 0, 13), footF=(-8, 0, -13))
    one = pose(**tall, handN=(11, 33, 11), handF=(24, 42, -30), jaw=.35, head=(-1, 1), nod=-8, breath=1)
    two = pose(**tall, handN=(13, 36, 40), handF=(13, 34, -3), jaw=.35, head=(-1, 1), nod=-8, breath=2)
    F['gather'] = [mix(idle, one, .55), one, two, one, two]
    roar = pose(hip=(-8, 21, 0), lean=4, look=22, brow=1, fistN=1, fistF=1, footN=(-9, 0, 14), footF=(-8, 0, -14), handN=(4, 30, 42), handF=(16, 46, -40), jaw=1.25, head=(2, 2), nod=-16, breath=3)
    F['cast'] = [roar, roar | dict(jaw=1.4, head=(3, 1), nod=-12), roar, mix(roar, idle, .6) | dict(jaw=.4)]
    hurt = pose(hip=(-17, 19, 0), lean=8, twist=-12, head=(-3, 2), nod=-26, look=20, jaw=.7, eyes='shut', handN=(8, 24, 33), handF=(20, 34, -28), footN=(-8, 0, 13), footF=(-6, 4, -12))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', jaw=.2)]
    d1 = pose(hip=(-13, 15, 0), lean=46, head=(0, -4), nod=22, look=22, eyes='shut', handN=(18, 4, 28), handF=(24, 4, -26), footN=(-14, 0, 15), footF=(-16, 0, -14))
    d2 = pose(hip=(-13, 11, 0), lean=78, head=(3, -5.5), nod=8, look=26, eyes='shut', handN=(30, 4, 29), handF=(34, 4, -24), footN=(-20, 0, 18), footF=(-22, 0, -16), breath=-2)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, mix(d1, d2, .7) | dict(eyes='shut'), d2]
    return F
