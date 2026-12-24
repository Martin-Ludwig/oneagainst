"""Zombie: went to his own funeral in his best coat and walked home. Toadstools like him."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from graveyard import BONE, MIST, R, axis, pose as make, rags, sheet

MATS = BONE | {
    'skin':  (R('1c3434', '2c6044', '549a4c', '94cc60', 'e0f4a0'), .3, .03),
    'dark':  (R('142830', '204a3c', '3a7444', '66a050', 'a4cc70'), .2),
    'coat':  (R('1e1230', '3c2250', '603468', '8c5080', 'c88ca4'), .3),
    'liner': (R('140e20', '221630', '382240', '543250', '785068'), .1),
    'shirt': (R('4c4660', '8c8490', 'c8bea8', 'f0e6c8', 'fffcec'), .2),
    'cloth': (R('221c30', '3c3444', '5e5458', '887c70', 'bcb094'), .2),
    'boot':  (R('22141c', '46282c', '74463c', 'a46c4c', 'd8a878'), .4),
    'hair':  (R('181424', '2c2438', '483c50', '6c5c68', '9c8c8c'), .3),
    'cap':   (R('5c1440', '981e48', 'cc3048', 'ec5450', 'ff9474'), .3),
    'eye':   (R('8c8468', 'd8cc88', 'fcf4b8', 'fffff0'), 0, .25),
    'spore0': (R('3c8c3c'), 'glow'), 'spore1': (R('84d44c'), 'glow'), 'spore2': (R('d4fc84'), 'glow'),
}
W, H, OX, OY = 132, 98, 70, 12
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), lean=16, twist=0, head=(0, 0), tilt=20, nod=0, jaw=.25, eyes='open', handN=(5, 11, 14), handF=(25, 29, -9), limp=1.0,
            footN=(-6, 0, 7), footF=(6, 0, -6), body=0, rise=0.0, puff=0.0, phase=0.0, swell=0.0, tail=0.0)


def pose(**kw): return make(BASE, **kw)


def toadstool(c, foot, up, size, spots=((.55, .55), (-.35, .75), (.0, .05), (-.8, .2))):
    """Cap with white spots on a pale stem."""
    foot, up = np.array(foot, float), np.array(up, float); up /= np.linalg.norm(up)
    head = foot + up * size * 1.5
    c.tube([foot, head], [size * .42, size * .34], 'shirt')
    a = np.degrees(np.arctan2(-up[0], up[1])); D = rot('z', a)
    c.blob(head, (size * 1.25, size * .85, size * 1.25), 'cap', R=D)
    for x, z in spots: c.dot(head + D @ np.array([size * 1.1 * x, size * .5, size * z * 1.1]) + c.toward(size * .5), 1 + (size > 3.4), 1 + (size > 3.4), hexc('fffbe8'))


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True)
    c.world = rot('z', p['body']); c.shift = np.array([0, p['rise'], 0.])
    hip = np.array([-2, 19, 0]) + np.array(p['pos'], float)
    T = rot('z', -p['lean']); U = T @ rot('y', p['twist'])
    at = lambda v: hip + U @ np.array(v, float)

    def leg(foot, s, bare):
        h = hip + rot('y', p['twist'] * .4) @ np.array([0, 0, 4.2 * s]); foot = np.array(foot, float)
        knee, ankle = ik(h, foot + np.array([-1, 3.4, 0]), 9.4, 9.6, (1, .1, .35 * s))
        c.tube([h, knee, lerp(knee, ankle, .92)], [4.8, 3.9, 3.0], 'cloth' if not bare else 'cloth') if not bare else c.tube([h, knee, lerp(knee, ankle, .45)], [4.8, 4.0, 4.1], 'cloth')
        if bare:                       # the trouser leg ends in rags, the shoe is lost
            c.tube([lerp(knee, ankle, .3), ankle], [2.1, 1.9], 'skin')
            for k, (x, z) in enumerate(((2.6, 1.5), (.4, 3.2), (-2.2, 1.6))):
                e = lerp(knee, ankle, .45); c.tube([e + np.array([x, .5, z]), e + np.array([x * 1.3, -3.6 - k % 2, z * 1.2])], [1.5, .4], 'cloth')
            c.tube([foot + np.array([-2.4, 2, 0]), foot + np.array([3.2, 1.5, .3])], [2.2, 2.2], 'skin')
            for z in (-1.8, .1, 2.0): c.blob(foot + np.array([5.6, 1.2, z]), 1.25, 'skin')
        else:
            c.tube([ankle, foot + np.array([-1.2, 2.6, 0])], [3.0, 2.9], 'boot')
            c.tube([foot + np.array([-1.8, 1.9, 0]), foot + np.array([4.4, 1.9, 0])], [2.4, 2.9], 'boot')
            c.blob(foot + np.array([7.4, 2.4, 0]), (1.6, 1.0, 2.2), 'skin')      # and this one has a hole
    leg(p['footF'], -1, False)

    # arms: a sleeve that ends at the elbow, a thin forearm, a large hand
    def arm(hand, s, k):
        sh = at((-1, 15.5, 8.0 * s)); hand = np.array(hand, float) + np.array(p['pos'], float) * (1, .6, 1)
        el, hand = ik(sh, hand, 11.5, 11.5, (-.6, -.8 + .8 * (1 - k), .5 * s))
        c.blob(sh, (4.8, 4.6, 4.4), 'coat')
        c.tube([sh, el], [4.2, 3.9], 'coat'); d = el - sh; d = d / np.linalg.norm(d); e = hand - el; e = e / (np.linalg.norm(e) + 1e-6)
        c.tube([el, hand], [2.3, 2.0], 'skin')
        side = np.cross(e, (0, 0, 1)); side /= np.linalg.norm(side) + 1e-6
        for a in (-1, 1, 0): c.tube([el + side * 2.4 * a + np.array([0, 0, 2 * (a == 0) * s]), el + side * 3.4 * a + e * 4.6 + np.array([0, 0, 2.6 * (a == 0) * s])], [2.0, .5], 'coat')
        c.blob(hand + e * 1.2, (3.5, 3.5, 3.0), 'skin')
        droop = np.array([0, -2.6 * k, 0])
        for a in (-1, 0, 1): c.tube([hand + e * 3 + side * 2.0 * a, hand + e * 6 + side * 2.6 * a + droop * .4, hand + e * 7.6 + side * 2.4 * a + droop], [1.45, 1.35, 1.0], 'skin')
        c.tube([hand + e * 1 + side * 2.6, hand + e * 4 + side * 4.4], [1.3, 1.0], 'skin')
        return hand + e * 5
    far = arm(p['handF'], -1, .5 * p['limp'])

    # a hollow chest in a good shirt, and the coat they buried him in
    q = p['swell']
    c.tube([at((-.5, 0, 0)), at((0, 7, 0)), at((-.5, 14, 0)), at((0, 17.5, 0))], [5.6, 6.2 + 2.2 * q, 6.4 + 2.6 * q, 5.4], 'shirt')
    reach = rags(7, 5, .34); wave = p['tail']
    def coat(u, v):
        a = np.radians(lerp(52, 318, u)); r = (6.9 + 2.0 * q + 3.4 * max(v - .45, 0) * 1.7 + .5 * np.cos(a * 5) * v)
        y = 18.6 - 27 * v - 3.0 * v * np.exp(-((u - .5) / .25) ** 2)
        back = max(v - .5, 0) * wave
        return at((r * np.cos(a) * 1.0 - back * 12 + 1.5 * np.exp(-(v / .12) ** 2) * -np.cos(a), y + back * 5, r * np.sin(a) * 1.22))
    sheet(c, coat, 34, 12, 'coat', 'liner', lambda u, v: v < reach(u) * (1 if abs(u - .5) < .43 else .84))
    for s in (-1, 1):      # lapels and a tie that came loose
        c.tube([at((4.6, 17, 4.2 * s)), at((7.2, 11, 4.0 * s)), at((7.4, 5.5, 4.8 * s))], [1.7, 1.9, .8], 'coat')
    c.tube([at((6.8, 15.6, .4)), at((8.0, 11, 1.4)), at((8.2, 7.4, 1.0 - 1.2 * wave))], [1.5, 1.1, 1.7], 'cap')
    leg(p['footN'], 1, True)

    # head
    F = T @ rot('y', p['twist'] * .3 - 26) @ rot('x', p['tilt']) @ rot('z', -p['nod'] + p['lean'] * .7)
    hc = at((4.2 + p['head'][0], 25.5 + p['head'][1], 0)); g = 1.1
    h = lambda v: hc + F @ (np.array(v, float) * g)
    c.tube([at((0, 16, 0)), lerp(at((1, 18, 0)), hc, .6)], [3.0, 2.8], 'dark')
    j = p['jaw']
    c.blob(h((3.6, -3.6, 0)), (6.6, 4.4 + 2 * j, 6.6), 'hole', R=F)
    J = F @ rot('z', -30 * j)
    m = lambda v: h((-2, -2.4, 0)) + J @ (np.array(v, float) * g)
    c.blob(m((5.6, -4.8, 0)), (7.4, 3.2, 7.2), 'skin', R=J)
    c.blob(h((-1, 3.4, 0)), np.array((10.6, 9.4, 10.0)) * g, 'skin', R=F)
    c.blob(h((3.8, -.6, 0)), np.array((7.2, 4.4, 7.9)) * g, 'skin', R=F)                 # cheeks
    c.tube([h((8.8, 7.2, 7.0)), h((10.6, 8.4, 2.4)), h((10.8, 7.2, -2.0)), h((8.8, 7.2, -6.0))], [1.5, 1.9, 1.9, 1.4], 'dark')
    c.blob(h((-3, 2.0, 9.8)), np.array((2.6, 3.4, 1.7)) * g, 'dark', R=F)                 # ear
    c.blob(h((11.0, 1.0, .2)), (1.5, 1.4, 1.5), 'skin', R=F)
    for z, y in ((3.6, 3.4), (-2.2, 2.6)): c.tube([m((11.6, -3.4, z)), m((12.0, -3.4 + y, z))], [1.3, 1.0], 'bone')
    # one eye wants out, the other wants to sleep
    ink = hexc('241028')
    if p['eyes'] == 'shut':
        c.blob(h((8.0, 3.6, 4.2)), (3.2, 4.4, 4.3), 'dark', R=F); c.dot(h((11.4, 2.4, 4.4)), 5, 1, ink)
        c.dot(h((10.8, 3.0, -3.8)), 3, 1, ink)
    else:
        c.blob(h((8.0, 3.7, 4.3)), (3.9, 4.9, 4.8), 'eye', R=F)
        c.dot(h((12.2, 3.4, 4.0)), 2, 3, ink, dx=-(p['eyes'] == 'fierce'))
        c.blob(h((8.8, 3.2, -4.0)), (2.4, 3.2 if p['eyes'] == 'fierce' else 2.0, 3.2), 'eye', R=F)
        c.dot(h((11.2, 3.0, -4.0)), 2, 2, ink)
        if p['eyes'] == 'fierce': c.tube([h((9.6, 9.2, 8.0)), h((12.2, 7.0, 1.0)), h((10.8, 7.6, -6.4))], [1.3, 1.9, 1.3], 'dark')
    for v in ((1.4, -2.6, 9.4), (3.4, -2.2, 9.2), (5.4, -2.0, 8.6)): c.dot(h(v), 1, 2, hexc('1c3434'))     # stitches
    # what is left of the hair, and who moved in
    for x, z, a, l in ((-2, -3, 40, 6), (-6, 0, 80, 7), (-7, 5, 105, 6.5), (-8, -5, 95, 6), (1, 3, 15, 4.5), (-9, 2, 120, 7)):
        f = h((x, 11.6 - .06 * x * x, z)); d = F @ np.array([-np.sin(np.radians(a)), np.cos(np.radians(a)) + .25, z * .06])
        c.tube([f, f + d * l * .6, f + d * l + np.array([-.5, -1.0, 0])], [1.8, 1.3, .4], 'hair')
    toadstool(c, h((-1.5, 11.6, 4.8)), F @ np.array([.10, 1, .35]), 4.0)
    toadstool(c, h((3.0, 11.2, 7.0)), F @ np.array([.45, .8, .5]), 2.5, ((.3, .5),))
    toadstool(c, at((-4.5, 18, 8.5)), T @ np.array([-.5, 1, .4]), 2.9, ((.2, .6), (-.4, .3)))

    near = arm(p['handN'], 1, p['limp'])

    k = p['puff']
    if k > 0:                          # what he breathes out
        r = np.random.default_rng(4); o, a = h((9, -7.5, 1)), 2 * np.pi * p['phase']
        for i in range(17):
            t = (i + .5) / 17; d = np.array([1, .06 + .7 * (r.random() - .5), (r.random() - .5) * .5]); q = o + d * (4 + 30 * t ** .8 * k) + np.array([0, 2.4 * np.sin(a + i * 2.1), 0])
            s = (1.8 + 4.6 * np.sin(np.pi * min(t * .8 + .15, 1))) * min(k, 1) * (.8 + .3 * np.sin(a + i))
            for l, (m_, z) in enumerate((('spore0', 0), ('spore1', 3), ('spore2', 6))):
                if l < 2 or t < .5: c.blob(q + c.toward(5 + z) + np.array([-.10, .16, 0]) * l * s, s * (1, .66, .36)[l], m_)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=MIST)
    ax = axis(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(near + (3, 0, 0)), off=ax(h((13, -7, 0))))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):          # it sways as if somebody held it by the collar
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(1.2 * k, .5 * s, 0), lean=16 + 2.5 * k, tilt=20 + 3 * s, handN=(5 + 2.4 * s, 11 + .5 * k, 14), handF=(25 + k, 29 + 1.6 * s, -9), jaw=.25 + .1 * s, tail=.1 + .12 * s))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    # the arm that hangs is thrown like a rope with a stone at its end
    back = pose(pos=(-6, -1, 0), lean=-6, twist=-46, tilt=30, handN=(-24, 22, 13), handF=(20, 27, -12), footN=(-11, 0, 7), footF=(5, 0, -6), jaw=.5, eyes='fierce', tail=-.3, limp=.6)
    F['wind'] = go(back)
    hit = pose(pos=(9, -1, 0), lean=30, twist=44, tilt=4, handN=(33, 25, 4), handF=(-6, 18, -14), footN=(-8, 0, 7), footF=(17, 0, -6), jaw=.8, eyes='fierce', tail=.9, limp=.2, nod=-14)
    F['slash'] = [hit, hit | dict(jaw=.6), mix(hit, idle, .4) | dict(eyes='fierce'), mix(hit, idle, .75)]
    # a bite: head back, then all of him follows his teeth
    rear = pose(pos=(-5, 0, 0), lean=-14, twist=-8, head=(-3, 0), tilt=8, nod=-22, handN=(12, 30, 14), handF=(16, 34, -10), footN=(-10, 0, 7), footF=(4, 0, -6), jaw=1.0, eyes='fierce', tail=-.4, limp=1)
    F['draw'] = go(rear)
    bite = pose(pos=(12, -3, 0), lean=46, twist=6, head=(5, 1), tilt=0, nod=-26, handN=(28, 22, 14), handF=(31, 26, -12), footN=(-10, 0, 7), footF=(19, 0, -6), jaw=.1, eyes='fierce', tail=1.1, limp=.3)
    F['stab'] = [bite | dict(jaw=.9), bite, mix(bite, idle, .4) | dict(eyes='fierce'), mix(bite, idle, .75)]
    up = pose(pos=(-5, 1.5, 0), lean=-14, twist=-6, tilt=10, nod=-8, handN=(-13, 55, 19), handF=(8, 60, -10), footN=(-11, 0, 8), footF=(6, 3, -6), jaw=.9, eyes='fierce', tail=-.4, limp=.7, swell=.5)
    F['raise'] = [mix(idle, up, t) | dict(eyes='fierce') for t in (.3, .65, .88, 1)]
    slam = pose(pos=(13, -5, 0), lean=54, twist=4, tilt=2, nod=-20, handN=(33, 5, 12), handF=(36, 6, -9), footN=(-9, 0, 8), footF=(18, 0, -7), jaw=1, eyes='fierce', tail=1.4, limp=.1)
    F['final'] = [mix(up, slam, .5) | dict(eyes='fierce'), slam, slam | dict(jaw=.5), mix(slam, idle, .4) | dict(eyes='fierce'), mix(slam, idle, .75)]
    # breathes in until the shirt is tight, breathes out
    full = pose(pos=(-3, 1, 0), lean=-8, tilt=14, nod=-10, handN=(6, 14, 16), handF=(14, 18, -14), jaw=.05, eyes='shut', swell=1, tail=-.1)
    F['gather'] = go(full)
    blow = pose(pos=(5, -1, 0), lean=30, tilt=8, nod=-20, handN=(-4, 13, 15), handF=(10, 13, -15), footF=(12, 0, -6), jaw=1.1, eyes='fierce', swell=-.2, puff=.8, tail=.6)
    F['cast'] = [blow, blow | dict(puff=1.15, phase=.3), blow | dict(puff=1.3, phase=.6, jaw=.8), mix(blow, idle, .6) | dict(puff=0)]
    hurt = pose(pos=(-7, 1, 0), lean=-22, twist=-14, tilt=36, nod=-6, handN=(8, 30, 17), handF=(16, 40, -13), footN=(-6, 0, 7), footF=(8, 5, -6), jaw=.9, eyes='shut', tail=.5, limp=1)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # stiff as a board, onto his back
    f1 = pose(pos=(-4, 0, 0), lean=-10, tilt=24, handN=(4, 22, 14), handF=(12, 34, -10), footN=(-2, 0, 7), footF=(6, 0, -6), jaw=.6, eyes='shut', body=30, rise=1)
    f2 = f1 | dict(lean=0, body=66, rise=5, pos=(-4, -1, 0), handN=(2, 13, 16), handF=(20, 30, -10))
    f3 = f1 | dict(lean=0, body=86, rise=7.5, pos=(-2, -1.5, 0), handN=(-4, 9, 17), handF=(15, 22, -14), footF=(0, 0, -6), jaw=.9)
    F['down'] = [mix(hurt, f1, .6) | dict(eyes='shut'), f1, f2, f3]
    return F
