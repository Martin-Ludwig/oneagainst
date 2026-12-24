"""Wick: a candle that left its shelf, brass holder and all, and took up boxing."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from cinder import EMBER, FIRE, IRON, R, flame, pose as make

MATS = FIRE | IRON | {
    'wax':   (R('7c3a3c', 'b8705a', 'e4b088', 'f8e0b4', 'fffbe6'), .3, .03),
    'warm':  (R('a83c20', 'e0702c', 'f8a448', 'ffd484', 'fff4c8'), .3, .10),  # wax near the flame lets light through
    'glove': (R('3c0a20', '6c102c', 'a81c34', 'd83c3c', 'ff8c68'), .5, -.06),
    'wick':  (R('1a1018', '2c1c22', '483030', '6c4a40', '9c7458'), .1),
}
W, H, OX, OY = 124, 100, 62, 12
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), lean=0, twist=0, squash=1.0, bend=0.0, handN=(12, 14, 11), handF=(20, 21, -8),
            footN=(-3, 0, 6), footF=(4, 0, -5), nod=0, fire=1.0, blow=0.0, phase=0.0, fists=1.0, eyes='open', mouth=0.0,
            body=0, melt=0.0, tilt=0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    c.world = rot('z', p['body'])
    q, m = p['squash'], p['melt']
    fat = 1 / np.sqrt(q) if p['melt'] < .5 else 1
    o = np.array([0, 6.5, 0]) + np.array(p['pos'], float)
    T = rot('z', -p['lean'] - p['tilt'])
    saucer = lambda v: o + T @ np.array(v, float)

    # two small boots under the holder
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float)
        c.tube([saucer((-.5, .5, 4.2 * s)), foot + np.array([0, 3, 0])], [1.8, 1.8], 'black')
        c.tube([foot + np.array([-1.6, 1.9, 0]), foot + np.array([2.6, 1.6, 0])], [2.3, 2.1], 'black')

    # the holder: a dish, a collar and a ring to carry it by
    ring = [saucer((-16 - 4.4 * np.cos(a), 2.2 + 4.4 * np.sin(a), .4)) for a in np.linspace(-np.pi, np.pi, 15)]
    c.tube(ring, [1.3], 'brass')
    c.blob(saucer((0, .2, 0)), (12, 2.4, 12), 'brass', R=T)
    c.blob(saucer((0, 1.5, 0)), (13.4, 1.6, 13.4), 'brass', R=T)
    c.blob(saucer((0, 2.3, 0)), (11, 1.4, 11), 'rust', R=T)
    c.blob(saucer((0, 3.4, 0)), (10.4 * fat ** .5, 2.4, 10.4 * fat ** .5), 'brass', R=T)

    # the body bends like warm wax
    L = 27 * q * (1 - .52 * m)
    top = np.array([p['bend'], 3.5 + L, 0])
    spine = [saucer(v) for v in bezier([(0, 3.5, 0), (0, 3.5 + L * .5, 0), top], 9)]
    r = lambda t: (8.8 + 1.0 * t * t + .9 * np.exp(-(t / .14) ** 2)) * fat * (1 + .3 * m * (1 - t))
    tw = T @ rot('z', -p['bend'] * 1.4 - p['nod']) @ rot('y', p['twist'])
    if m < .5:
        ts = np.linspace(0, 1, 26); c.new()      # thin slices, so that the foot stays flat
        for t in ts:
            at = np.array([np.interp(t * 8, range(9), [v[k] for v in spine]) for k in range(3)])
            c.blob(at, (r(t), 1.6, r(t)), 'wax' if t < .74 else 'warm', R=rot('z', lerp(0, -p['bend'] * 1.4 - p['nod'], t)) @ T, new=False)
    else:                                        # what is left of it runs over the dish
        c.blob(saucer((0, 3.5, 0)), (15.5, 3.4, 15.5), 'wax')
        for a0, ln in ((10, 5), (55, 8), (95, 5), (150, 7), (-20, 4)):
            d = np.array([np.cos(np.radians(a0)), 0, np.sin(np.radians(a0))])
            c.tube([saucer(d * 13 + (0, 4, 0)), saucer(d * 15.5 + (0, 2.5, 0)), saucer(d * 15.8 + (0, 3 - ln, 0))], [2, 1.6, 2.0], 'wax')
        c.tube([saucer((0, 3, 0)), saucer((p['bend'] * .4, 3 + L * .5, 0)), saucer(top)], [r(0) * .8, r(0) * .62, r(1) * .62], 'wax')
        c.blob(spine[-1], (r(1) * .74, 3.2, r(1) * .74), 'warm')
    hd = spine[-1]
    h = lambda v: hd + tw @ np.array(v, float)      # from the top of the candle
    rt = r(1) * (1 if m < .5 else .74)
    c.blob(h((0, 4.4, 0)) if m < .5 else h((0, 1.4, 0)), (rt + .9, 3.0, rt + .9), 'warm', R=tw)
    if m < .5: c.blob(h((0, 6.3, 0)), (rt - 1.5, 1.6, rt - 1.5), 'lava', R=tw)
    for a, ln, w in ((18, 5, 1.7), (62, 11, 2.0), (100, 6, 1.6), (142, 14, 2.1), (-28, 9, 1.8), (-75, 5, 1.6), (185, 8, 1.8)) if m < .5 else ():  # drips
        d = np.array([np.cos(np.radians(a)), 0, np.sin(np.radians(a))]); ln = ln * (1 + .6 * m)
        c.tube([h(d * (rt + .3) + (0, 4.6, 0)), h(d * (rt + .9) + (0, 1.5, 0)), h(d * (rt + 1.0) + (0, 4 - ln * q, 0))], [w, w * .72, w * 1.02], 'warm' if ln < 7 else 'wax')

    # arms are soft, the gloves are not
    ph = p['phase']
    def arm(hand, s, back):
        sh = saucer((p['bend'] * .5, 3.5 + L * .62, 0)) + T @ rot('y', p['twist']) @ np.array([0, 0, 8.6 * s * fat])
        hand = saucer(np.array(hand, float) - (0, 6.5, 0))
        el, hand = ik(sh, hand, 11, 13, (-.25, -1, .5 * s))
        c.tube(bezier([sh, el, hand], 6), [2.3, 1.9, 2.1], 'wax')
        d = hand - el; d = d / (np.linalg.norm(d) + 1e-6)
        k = p['fists']
        if k > .3:
            flame(c, hand + np.array([-1.0, 2.5, 0]) - d * 2 + c.toward(-5.5), 14 * k - 3 * back, 5.6 * min(k, 1.2), (-d[0] * 9 * back - 1.5, 0), ph + .37 * s, 3, .55)
        c.tube([hand - d * 4.4, hand - d * 3.0], [3.0, 3.6], 'brass')
        c.blob(hand + d * .6, (5.4, 5.0, 5.0), 'glove')
        c.blob(hand + d * 1.0 + np.array([-.8, 3.4, 1.4]), (3.2, 2.0, 2.2), 'glove')   # thumb
        return hand
    far = arm(p['handF'], -1, p['blow'])

    # face
    ink = hexc('2c1020')
    front = lambda y, z, out=.2: h((np.sqrt(max((rt + .3 + out) ** 2 - z * z, 0)), y, z))
    if p['mouth'] > 0:
        c.blob(front(-13 * q, .4), (.9, .9 + 1.7 * p['mouth'], 2.0 + .4 * p['mouth']), 'coal', R=tw)
    e1, e2 = front((-5.6 if m < .5 else -1.8) * q, 4.4), front((-5.6 if m < .5 else -1.8) * q, -3.6)
    white, brow = hexc('ffffff'), hexc('a83c20')
    if p['eyes'] == 'open':
        for e in (e1, e2): c.dot(e, 3, 5, ink); c.dot(e, 1, 2, white, dx=-1, dy=-1)
    elif p['eyes'] == 'fierce':
        for e, s in ((e1, 1), (e2, -1)):
            c.dot(e, 3, 4, ink, dy=1); c.dot(e, 1, 1, white, dx=-1, dy=1)
            c.dot(e, 3, 1, brow, dy=-2, dx=-s); c.dot(e, 3, 1, brow, dy=-3, dx=s)
    else:
        for e, s in ((e1, 1), (e2, -1)): c.dot(e, 3, 1, ink, dy=1); c.dot(e, 1, 1, ink, dx=2 * s, dy=0)
    if p['mouth'] == 0: c.dot(front(-12 * q, .4), 3, 1, ink)

    # the hair: a curled wick with a flame that shows its temper
    f, b = p['fire'], p['blow']
    curl = bezier([h((0, 5, 0)), h((.5, 10, 0)), h((-1 - 2 * b, 13, 0)), h((2.5 - 3 * b, 14.5 if f > .2 else 16, 0))], 7)
    if f > .15: flame(c, h((-.3, 6.6, 0)), 24 * f, 7.6 * min(f, 1.15) ** .6, (-3 - 13 * b, 0), ph, 3)
    c.tube([x + c.toward(9 if f > .15 else 0) for x in curl[:5 if f > .15 else 7]], [1.2, 1.0, 1.0], 'wick')
    if f <= .15: c.blob(curl[-1], 1.5, 'coal')

    near = arm(p['handN'], 1, p['blow'])
    img, twin = c.finish(MATS, front=-1, ember=EMBER)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(near), tip=ax(near + (4, 1, 0)), off=ax(far))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):   # it bobs like a boxer
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(phase=t, squash=1 + .045 * s, bend=.8 + .5 * k, handN=(12 + .8 * k, 14.5 + 1.2 * s, 11), handF=(20 - .8 * k, 21.5 + 1.2 * k, -8)))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4 + .1) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = pose(pos=(-5, -1.5, 0), lean=-10, twist=-34, squash=.86, bend=-2.5, handN=(-11, 21, 13), handF=(18, 22, -9), footN=(-10, 0, 6), footF=(5, 0, -5), fire=1.15, fists=1.35, eyes='fierce')
    F['wind'] = go(back)
    hit = pose(pos=(8, 1, 0), lean=14, twist=30, squash=1.12, bend=3, handN=(33, 29, 5), handF=(6, 21, -9), footN=(-10, 0, 6), footF=(13, 0, -5), fire=1.0, blow=1, fists=1.25, eyes='fierce', mouth=1, phase=.2)
    F['slash'] = [hit, hit | dict(phase=.45), mix(hit, idle, .4) | dict(eyes='fierce', phase=.7, mouth=0), mix(hit, idle, .75) | dict(mouth=0, phase=.9)]
    cock = pose(pos=(-3, -2, 0), lean=-6, twist=8, squash=.84, bend=-1, handN=(14, 16, 11), handF=(-9, 27, -12), footN=(-8, 0, 6), footF=(6, 0, -5), fire=1.15, fists=1.35, eyes='fierce')
    F['draw'] = go(cock)
    cross = pose(pos=(9, 4, 0), lean=12, twist=-40, squash=1.2, bend=2, handN=(3, 20, 11), handF=(33, 38, -2), footN=(-9, 0, 6), footF=(12, 1, -5), fire=1.05, blow=.9, fists=1.3, eyes='fierce', mouth=1, phase=.3)
    F['stab'] = [cross, cross | dict(phase=.55), mix(cross, idle, .4) | dict(eyes='fierce', phase=.8, mouth=0), mix(cross, idle, .75) | dict(mouth=0)]
    high = pose(pos=(-2, 1, 0), lean=-12, squash=1.16, bend=-3, handN=(1, 47, 10), handF=(6, 49, -9), footN=(-6, 0, 6), footF=(5, 0, -5), fire=1.35, fists=1.7, eyes='fierce', mouth=.7, nod=-6)
    F['raise'] = go(high)
    slam = pose(pos=(10, -1.5, 0), lean=26, squash=.8, bend=6, handN=(26, 9, 8), handF=(28, 11, -4), footN=(-9, 0, 7), footF=(14, 0, -6), fire=1.1, blow=1, fists=1.6, eyes='fierce', mouth=1, phase=.4)
    leap = pose(pos=(7, 12, 0), lean=14, squash=1.2, bend=2, handN=(18, 46, 9), handF=(22, 48, -7), footN=(-6, 9, 6), footF=(8, 12, -5), fire=1.2, blow=.6, fists=1.6, eyes='fierce', mouth=1, phase=.1)
    F['final'] = [leap, slam, slam | dict(phase=.7), mix(slam, idle, .4) | dict(eyes='fierce', mouth=0), mix(slam, idle, .75) | dict(mouth=0)]
    hurt = pose(pos=(-7, 1, 0), lean=-20, twist=-14, squash=.92, bend=-5, handN=(9, 30, 13), handF=(15, 32, -11), footN=(-5, 0, 6), footF=(6, 4, -5), fire=.6, blow=-.7, fists=.6, eyes='shut', mouth=1, phase=.6)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', mouth=0)]
    m1 = pose(pos=(-4, -1, 0), lean=-8, squash=.86, bend=-3, handN=(9, 14, 13), handF=(14, 16, -11), fire=.42, fists=.35, eyes='shut', mouth=.6, melt=.3, phase=.2)
    m2 = pose(pos=(-2, -3, 0), lean=2, squash=.9, bend=5, handN=(6, 7, 17), handF=(24, 7, -12), footN=(-6, 0, 8), footF=(7, 0, -8), fire=.12, fists=0, eyes='shut', melt=.68)
    m3 = pose(pos=(-1, -3.8, 0), lean=5, squash=.74, bend=9, handN=(3, 6, 18), handF=(26, 6, -10), footN=(-7, 0, 9), footF=(8, 0, -9), fire=.1, fists=0, eyes='shut', melt=1.0, nod=14)
    F['down'] = [mix(hurt, m1, .7) | dict(eyes='shut'), m1, m2, m3]
    return F
