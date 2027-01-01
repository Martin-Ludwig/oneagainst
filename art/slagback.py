"""Slagback: a tortoise that grew its shell out of slag. The fire inside has not gone out."""
import numpy as np
from raster import Canvas, bezier, crag, ik, mix, rot, slab, hexc, lerp
from cinder import EMBER, FIRE, IRON, R, flame, pose as make

MATS = FIRE | IRON | {
    'slag':  (R('16121e', '2c2636', '484052', '706474', 'b8a498'), .4),
    'crust': (R('150f1a', '261c28', '3e2e38', '604a50', '9c7c74'), .3),
    'dead':  (R('1c0e14', '341618', '54201c', '782e20', '9c4028'), 0),
    'hide':  (R('2c1820', '502a2c', '7e4438', 'b06c4c', 'e0a478'), .2),
    'beak':  (R('3a2c34', '6c5650', 'a48c70', 'd8c498', 'fff2cc'), .5),
}
W, H, OX, OY = 136, 104, 68, 12
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), pitch=0, up=1.0, head=(0, 0), out=1.0, nod=0, jaw=0.0, open=0.0, heat=.5, pulse=0.0,
            legNF=(16, 0, 14), legFF=(18, 0, -11), legNB=(-15, 0, 14), legFB=(-13, 0, -11), eyes='open', body=0, tail=0.0, fume=0.0, phase=0.0)

SHELL = np.array([26, 17.5, 20.5])


def pose(**kw): return make(BASE, **kw)


def plates():
    """Where the stones of the shell sit: a flaring rim, the sides and the ridge."""
    out = [(a + 4, 2, (8.8, 4.6, 7.4), 0) for a in range(0, 360, 36)]
    out += [(a, 34, (9.2, 5.6, 7.6), 1) for a in range(22, 380, 51)]
    return out + [(10, 66, (8.6, 6, 7.4), 2), (90, 64, (8, 6, 7), 1), (182, 68, (9, 7.5, 7.6), 2), (270, 64, (8, 6, 7), 1)]


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=10, mirror=True)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    c.world = rot('z', p['body'])
    if p['body']: c.shift = np.array([0, p['pos'][1], 0.])
    B = rot('z', -p['pitch'])
    o = np.array([-3, 9 + 15 * p['up'], 0]) + np.array(p['pos'], float) * (1, 0 if p['body'] else 1, 1)
    at = lambda v: o + B @ np.array(v, float)
    e = p['out']

    def leg(foot, hip, s):
        hip = at(np.array(hip) - (0, 0, 2 * s))
        foot = lerp(hip + np.array([0, -4, 0]), np.array(foot, float) + (p['pos'][0] * .0, 0, 0), min(p['up'] * 1.2, 1))
        if p['up'] < .2: return
        knee, foot = ik(hip, foot + np.array([0, 3, 0]), 9, 10, (.4, .3, .9 * s))
        c.tube([hip, knee, foot], [7, 6.2, 5.4], 'hide')
        c.hull(lerp(knee, foot, .15) + np.array([1, 0, 2.4 * s]), crag(int(hip[0]) % 7 + 3, 4.6, 5, 3.6, 12), 'crust')
        c.blob(foot + np.array([.6, -1, 0]), (6.4, 3.4, 5.8), 'hide')
        for z in (-3.2, .2, 3.6):
            c.tube([foot + np.array([5.2, -1.6, z]), foot + np.array([7.6, -2.4, z * 1.1])], [1.5, .9], 'beak')
    leg(p['legFB'], (-15, -8, -11), -1); leg(p['legFF'], (14, -8, -11), -1)

    # tail
    if p['up'] > .2:
        t = p['tail']
        c.tube([at((-24, -7, 0)), at((-32, -9 + 3 * t, 1)), at((-38, -10 + 9 * t, 2))], [4.6, 3.2, .8], 'hide')

    # the fire inside, then the stones that keep it in
    k = p['open']; hot = p['heat']
    S = SHELL + 1.4 * k
    c.blob(at((0, -8, 0)), (25, 6.5, 19), 'crust', R=B)
    c.blob(at((0, -3.4, 0)), S * (1.0, .92, 1.0), 'lava' if hot > .8 else 'coal' if hot > .3 else 'dead', R=B)
    for i, (a, up, size, row) in enumerate(plates()):
        n = np.array([np.cos(np.radians(up)) * np.cos(np.radians(a)), np.sin(np.radians(up)), np.cos(np.radians(up)) * np.sin(np.radians(a))])
        far = (1.10 if row == 0 else 1.0) + .13 * k + (.012 * np.sin(2 * np.pi * p['pulse'] + i * 1.7) if hot > .4 else 0)
        q = np.array([0, -4 - (row == 0), 0]) + n * S * far
        D = B @ rot('y', np.degrees(np.arctan2(-n[2], n[0]))) @ rot('z', up - 90 + (30 if row == 0 else 10))
        c.hull(at(q), crag(40 + i * 3, *size, 15, .14), 'slag' if row else 'crust', R=D)
        if row == 2:    # broken peaks along the back
            c.hull(at(q + n * 5 + np.array([-2.5, 2, 0])), crag(90 + i, 4.8, 9 + 2 * (a > 90), 4.4, 12, .2), 'slag', R=D @ rot('z', 18))
        if row == 1 and i % 2: c.hull(at(q + n * 4), crag(70 + i, 4.2, 5.4, 4.2, 11, .2), 'slag', R=D @ rot('z', 10))

    # head and neck
    if e > .12:
        root = at((19, -5, 0)); hd = p['head']
        hc = at((18 + 19 * e + hd[0], -4 + 7 * e + hd[1], 0))
        Hd = B @ rot('z', -p['nod'])
        g = 1.32
        h = lambda v: hc + Hd @ np.array(v, float) * g
        c.tube(bezier([root, lerp(root, hc, .55) + np.array([0, -4 * e, 0]), hc], 7), [7.6, 7, 6.6], 'hide')
        c.blob(h((-.5, .6, 0)), (10, 8.6, 8.8), 'hide', R=Hd)
        c.hull(h((-2.6, 4.6, 0)), crag(5, 10.5, 5.6, 9.4, 14, .14), 'slag', R=Hd)        # helmet of stone
        c.hull(h((-7, 6.6, 0)), crag(8, 5, 5, 4.4, 12, .2), 'slag', R=Hd @ rot('z', 40))
        j = p['jaw']
        if j > .2: c.blob(h((5.0, -3.0, 0)), (6.5, 3 + 1.4 * j, 5), 'lava', R=Hd)
        J = Hd @ rot('z', -30 * j)
        q = lambda v: h((0, 0, 0)) + J @ np.array(v, float) * g
        c.tube([q((0, -4.0, 0)), q((6.0, -5.2, 0)), q((9.6, -4.2, 0))], [4.8, 3.9, 1.6], 'beak')
        c.tube([h((3.4, .4, 0)), h((8.8, -.4, 0)), h((11.6, -2.4, 0)), h((12.0, -4.8 + .8 * j, 0))], [6.0, 4.6, 2.8, .8], 'beak')
        low = -24 if p['eyes'] == 'fierce' else -8
        for s in (-1, 1): c.hull(h((4.2, 4.7, 4.2 * s)), slab(5.6, 1.8, 3.0, 1.6), 'slag', R=Hd @ rot('y', -12 * s) @ rot('z', low))
        dark = hexc('2a0c10')
        for v in ((4.6, 1.9, 6.4), (6.6, 1.9, -5.0)):
            if p['eyes'] == 'shut': c.dot(h(v), 4, 1, dark, dy=1)
            else:
                c.dot(h(v), 4, 4, dark); c.dot(h(v), 3, 2, hexc('ff9a2c')); c.dot(h(v), 1, 2, hexc('fff6c0'), dx=-1)
    else:                         # nothing but two eyes in the dark
        c.blob(at((21, -6, 0)), (5, 5.2, 7), 'black')
        if p['eyes'] != 'shut':
            for z in (3.6, -1.6): c.dot(at((26.5, -5.5, z)), 2, 2, hexc('ffd860'))

    leg(p['legNB'], (-15, -8, 11), 1); leg(p['legNF'], (14, -8, 11), 1)

    f = p['fume']
    if f > 0:
        for i, x in enumerate((-10, 1, 11)):
            flame(c, at((x, 17 - abs(x + 2) * .35, 3)) + c.toward(-9), (13 + 5 * (i == 1)) * f, 3.6 * f, (-3, 0), p['phase'] + i * .3, 2)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=EMBER)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    hd = at((18 + 19 * e + p['head'][0], -4 + 7 * e + p['head'][1], 0))
    return img, twin, dict(hilt=ax(hd + (2, 0, 4)), tip=ax(hd + (12, -2, 0)), off=ax(at((0, 4, 14))))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):          # it breathes, and so do the cracks
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, .8 * s, 0), head=(.8 * k, 1.0 * s), pulse=t, open=.18 + .18 * s, tail=.3 * k, nod=2 * k))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(pulse=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    # head and legs go in: this will come out fast
    duck = pose(pos=(-6, 1, 0), pitch=-5, up=.45, out=.22, head=(0, 0), open=.1, legNF=(12, 0, 15), legFF=(14, 0, -12), legNB=(-20, 0, 15), legFB=(-18, 0, -12), eyes='fierce', tail=-.4)
    F['wind'] = go(duck)
    snap = pose(pos=(13, 2, 0), pitch=9, up=.92, out=1.5, head=(3, 5), nod=12, jaw=1, open=.5, legNF=(29, 0, 14), legFF=(33, 0, -10), legNB=(-15, 0, 14), legFB=(-12, 0, -11), eyes='fierce', tail=.9)
    F['slash'] = [snap, snap | dict(jaw=.3), mix(snap, idle, .4) | dict(eyes='fierce', jaw=0), mix(snap, idle, .75) | dict(jaw=0)]
    turn = pose(pos=(-7, 0, 0), pitch=6, up=.7, out=.55, head=(-2, -5), nod=26, open=.2, legNF=(10, 0, 15), legFF=(13, 0, -12), legNB=(-21, 0, 14), legFB=(-18, 0, -12), eyes='fierce', tail=.6)
    F['draw'] = go(turn)
    butt = pose(pos=(15, 3, 0), pitch=-9, up=1.05, out=1.2, head=(4, 9), nod=-16, open=.6, legNF=(27, 3, 14), legFF=(31, 5, -10), legNB=(-14, 0, 14), legFB=(-10, 0, -11), eyes='fierce', tail=-.5)
    F['stab'] = [butt, butt, mix(butt, idle, .4) | dict(eyes='fierce'), mix(butt, idle, .75)]
    rear = pose(pos=(-9, 8, 0), pitch=-34, up=1.05, out=1.15, head=(0, 3), nod=20, jaw=.8, open=1.1, heat=1, legNF=(17, 25, 15), legFF=(21, 29, -12), legNB=(-19, 0, 14), legFB=(-16, 0, -12), eyes='fierce', tail=-.6, fume=.8)
    F['raise'] = [mix(idle, rear, t) | dict(pulse=i / 4, phase=i / 4, eyes='fierce') for i, t in enumerate((.3, .65, .88, 1))]
    stomp = pose(pos=(14, -2, 0), pitch=14, up=.8, out=1.2, head=(3, -2), nod=6, jaw=1, open=1.4, heat=1, legNF=(30, 0, 17), legFF=(35, 0, -13), legNB=(-13, 0, 14), legFB=(-10, 0, -11), eyes='fierce', tail=1, fume=1.1, phase=.2)
    F['final'] = [mix(rear, stomp, .5) | dict(eyes='fierce'), stomp, stomp | dict(phase=.6, fume=.9), mix(stomp, idle, .4) | dict(eyes='fierce', jaw=0, phase=.8), mix(stomp, idle, .75) | dict(jaw=0, fume=0)]
    # only the stones are left to see
    shut = pose(pos=(0, 0, 0), up=.05, out=.05, open=-.15, heat=.5, eyes='fierce')
    F['gather'] = [mix(idle, shut, t) | dict(pulse=i / 4, eyes='fierce') for i, t in enumerate((.4, .75, .95, 1))]
    F['cast'] = [shut | dict(open=1.5, heat=1, fume=1.2, phase=.1), shut | dict(open=1.1, heat=1, fume=1.0, phase=.5), shut | dict(open=.6, heat=1, fume=.5, phase=.8), mix(shut, idle, .6)]
    hurt = pose(pos=(-8, 1, 0), pitch=-13, up=.95, out=.7, head=(-2, 4), nod=-22, jaw=1, open=.7, legNF=(16, 7, 16), legFF=(19, 5, -13), legNB=(-20, 0, 14), legFB=(-17, 0, -12), eyes='shut', tail=.8)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', jaw=0)]
    d1 = pose(pos=(-3, 2, 0), pitch=9, up=.6, out=.9, head=(0, -3), nod=14, open=.4, legNF=(20, 0, 18), legFF=(23, 0, -15), legNB=(-20, 0, 18), legFB=(-18, 0, -15), eyes='shut')
    d2 = pose(pos=(0, -.5, 0), pitch=4, up=.24, out=1.0, head=(2, -5.5), nod=8, open=.1, heat=.2, legNF=(24, 0, 21), legFF=(26, 0, -17), legNB=(-24, 0, 21), legFB=(-22, 0, -17), eyes='shut', tail=-.3)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2 | dict(heat=.6), d2]
    return F
