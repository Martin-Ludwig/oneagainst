"""Ghoul: lives below the graves, thin and always hungry. The bell he stole up there is his treasure."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from graveyard import BONE, MIST, R, axis, pose as make, rags, sheet

MATS = BONE | {
    'skin':  (R('2e2048', '5c4670', '987ca0', 'ccacb8', 'f4e0d4'), .3),
    'far':   (R('221838', '42325a', '6c587c', '98809c', 'ccb4bc'), .2),
    'rose':  (R('4a1c40', '88385c', 'c86878', 'f0a098', 'ffd8c4'), .2),       # ears and gums
    'claw':  (R('2c2030', '5c4c50', 'a09080', 'dccca4', 'fff8dc'), .5),
    'rag':   (R('1c2434', '2c4450', '46686a', '709482', 'b4c49c'), .2),
    'eye':   (R('c87818', 'f8c02c', 'ffe868', 'fffcd0'), 0, .22),
    'bronze': (R('2a2434', '584438', '966c38', 'd8a044', 'fff0a0'), .7, .03),
    'verd':  (R('163c44', '24645c', '3c9480', '74c4a0', 'c4f0cc'), .4),
    'life0': (R('a81c50'), 'glow'), 'life1': (R('f8508c'), 'glow'), 'life2': (R('ffb0c8'), 'glow'),
}
W, H, OX, OY = 146, 104, 78, 12
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), lean=48, arch=1.0, twist=0, head=(0, 0), nod=0, jaw=.2, eyes='open', ear=0.0, handN=(17, 9, 15), handF=(24, 23, -11), claw=.5, bell=0, clap=0.0,
            footN=(-10, 0, 8), footF=(1, 0, -7), body=0, rise=0.0, drain=0.0, phase=0.0, hold=1.0)


def pose(**kw): return make(BASE, **kw)


def bell(c, top, angle, clap, size=1.0):
    """A grave bell on its leather strap. angle is how far it swings, clap where its tongue hangs."""
    D = rot('z', angle); g = lambda v: top + D @ (np.array(v, float) * size)
    c.tube(bezier([g((0, 1, 0)), g((-3.4, -3, 0)), g((0, -4.6, 0))], 5), [1.2], 'wood'); c.tube(bezier([g((0, 1, 0)), g((3.4, -3, 0)), g((0, -4.6, 0))], 5), [1.2], 'wood')
    c.blob(g((0, -5.4, 0)), 2.2 * size, 'bronze')
    c.new()
    for t in np.linspace(0, 1, 15):          # shoulder, waist and lip
        r = 5.0 + 1.9 * t + 3.6 * t ** 5 if t > .16 else 5.2 * np.sqrt(1 - ((.16 - t) / .20) ** 2)
        c.blob(g((0, -6.4 - 14.5 * t, 0)), np.array((r, .9, r)) * size, 'bronze', R=D, new=False)
    c.blob(g((0, -20.4, 0)), np.array((10.6, 1.5, 10.6)) * size, 'bronze', R=D)
    c.blob(g((0, -11.0, 0)), np.array((6.9, 1.0, 6.9)) * size, 'verd', R=D)
    c.blob(g((0, -21.2, 0)), np.array((8.8, 1.1, 8.8)) * size, 'hole', R=D)
    q = g((7.5 * clap, -22.6 + 1.6 * abs(clap), 0)); c.tube([g((0, -19, 0)), q], [1.2, 1.2], 'wood'); c.blob(q, 2.6 * size, 'bronze')
    return g((0, -14, 0))


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True)
    c.world = rot('z', p['body']); c.shift = np.array([0, p['rise'], 0.])
    hip = np.array([-9, 17, 0]) + np.array(p['pos'], float)
    T = rot('z', -p['lean']) @ rot('y', p['twist']); A = p['arch']
    # the back is a bow
    sp = [hip + T @ np.array(v, float) for v in ((0, 0, 0), (-5.5 * A, 8, 0), (-6.5 * A, 17, 0), (-.5 * A, 25, 0))]
    spine = bezier(sp, 13); chest = spine[8]; neck = spine[-1]

    def leg(foot, s, mat):
        foot = np.array(foot, float); h = hip + np.array([0, -1, 4.0 * s])
        knee, ankle = ik(h, foot + np.array([-2.2, 5.2, 0]), 11.5, 10.5, (1, .5, .6 * s))
        c.tube([h, lerp(h, knee, .5), knee], [4.2, 3.7, 2.5], mat); c.tube([h, lerp(h, knee, .62)], [4.9, 4.5], 'rag'); c.blob(knee, 2.9, mat)
        c.tube([knee, lerp(knee, ankle, .4), ankle], [2.3, 2.4, 1.6], mat)
        c.tube([ankle, foot + np.array([3.4, 1.8, 0])], [1.8, 2.4], mat)                       # on tiptoe
        for z in (-2.2, 0, 2.2): c.tube([foot + np.array([3.6, 1.6, z * .8]), foot + np.array([7.2, 1.0, z * 1.4])], [1.5, 1.0], mat); c.blob(foot + np.array([8.2, .7, z * 1.5]), .95, 'claw')
    leg(p['footF'], -1, 'far')

    def arm(hand, s, mat, spread):
        sh = chest + T @ np.array([2.6, 3.5, 7.2 * s]); hand = np.array(hand, float) + np.array(p['pos'], float) * (1, .5, 1)
        el, hand = ik(sh, hand, 17, 17, (-1, .35, .55 * s))
        c.blob(sh, (3.8, 3.8, 3.6), mat); c.tube([sh, lerp(sh, el, .4), el], [2.8, 2.6, 1.9], mat); c.blob(el, 2.5, mat)
        c.tube([el, lerp(el, hand, .35), hand], [2.0, 2.4, 1.6], mat)
        e = hand - el; e = e / (np.linalg.norm(e) + 1e-6); side = np.cross(e, (0, 0, 1)); side /= np.linalg.norm(side) + 1e-6; side = side * np.sign(side[1] + 1e-6)
        c.blob(hand + e * 1.6, (3.1, 3.1, 2.9), mat)
        if spread is None:                                          # closed around a strap
            for z in (-1.8, .4, 2.6): c.tube([hand + e * 3 + np.array([0, 1, z]), hand + e * 4.4 + np.array([0, -1.6, z])], [1.4], mat)
            return hand + e * 2.5
        for i, a in enumerate((-1.1, -.35, .4, 1.15)):              # fingers as long as knives
            k = hand + e * 5.0 + side * 2.6 * a * (.7 + spread) + np.array([0, 0, 1.0 * s])
            tip = k + e * (5.6 - abs(a)) + side * 2.6 * a * spread - side * 1.6
            c.tube([hand + e * 1.5 + side * 1.6 * a, k], [1.45, 1.25], mat); c.tube([k, lerp(k, tip, .5) + side * .6, tip], [1.3, 1.05, .4], 'claw')
        return hand + e * 7
    o = np.array(p['handF'], float); far = None
    if p['hold'] > .5:
        far = arm(p['handF'], -1, 'far', None)
        mid = bell(c, far + np.array([.5, -.5, 0]), p['bell'], p['clap'])
    else:
        far = mid = arm(p['handF'], -1, 'far', p['claw'])

    # nothing but skin and ribs
    c.tube(spine, [4.9, 3.9, 3.7, 5.2, 6.6, 6.9, 5.6, 3.6], 'skin')
    for i, k in enumerate((5, 6, 7, 8, 9)):
        d = spine[k + 1] - spine[k - 1]; d /= np.linalg.norm(d); f = np.array([d[1], -d[0], 0]); r = (4.6, 6.0, 7.0, 7.2, 6.2)[i]
        for s in (1,):
            c.tube([spine[k] + f * r * np.cos(a) - d * 1.8 * np.cos(a) + np.array([0, 0, r * .98 * np.sin(a)]) for a in np.linspace(.5, 2.5, 7)], [.95, 1.25, .8], 'skin')
    for k in (2, 4, 5, 6, 8, 9, 10):         # knobs along the back
        d = spine[k + 1] - spine[k - 1]; d /= np.linalg.norm(d); c.blob(spine[k] - np.array([d[1], -d[0], 0]) * (5.6 if 4 < k < 10 else 4.0), 1.75, 'skin')
    # a loin cloth from somebody's curtain
    drag = -p['pos'][0] * .012; reach = rags(9, 3, .42)
    c.tube([hip + np.array([5.4 * np.cos(a), 2.0 - 1.2 * np.cos(a), 5.8 * np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 13)], [1.4], 'wood')
    sheet(c, lambda u, v: hip + np.array([(5.6 + 5.4 * v + .7 * np.cos(u * 31)) * np.cos(2 * np.pi * u) + 1.5 * v + drag * 60 * v * v, 1.8 - 15 * v - 1.2 * np.cos(2 * np.pi * u), (6.2 + 5.6 * v + .7 * np.sin(u * 37)) * np.sin(2 * np.pi * u)]),
          36, 8, 'rag', 'hole', lambda u, v: v < reach(u))
    leg(p['footN'], 1, 'skin')

    # the head: flat, wide, all ears and teeth
    F = rot('z', -p['nod'] - 4) @ rot('y', -30 + p['twist'] * .3); g = 1.06
    hc = neck + np.array([6.4 + p['head'][0], 2.4 + p['head'][1], 0]); h = lambda v: hc + F @ (np.array(v, float) * g)
    c.tube([neck, lerp(neck, hc, .7)], [3.8, 3.4], 'skin')
    j = p['jaw']; J = F @ rot('z', -38 * j); m = lambda v: h((-2.5, -1.5, 0)) + J @ (np.array(v, float) * g)
    c.blob(h((3.0, -2.8, 0)), (6.4, 3.6 + 2.2 * j, 7.0), 'hole', R=F)
    c.blob(m((4.6, -4.4, 0)), np.array((7.6, 2.4, 6.9)) * g, 'skin', R=J)
    c.blob(m((4.8, -2.9, 0)), np.array((6.8, 1.5, 6.2)) * g, 'rose', R=J)
    def ear(s, mat):
        r, w = h((-3.0, 3.0, 8.2 * s)), p['ear']
        tip = h((-10.5 - 2 * w, 9.5 - 9 * w, 17.5 * s)); mid_ = lerp(r, tip, .45) + F @ np.array([0, -1.2, .6 * s])
        c.tube([r, mid_, tip], [3.4, 3.1, .5], mat); c.tube([lerp(r, mid_, .4) + c.toward(2.4), lerp(mid_, tip, .4) + c.toward(2.0)], [1.7, .7], 'rose')
    ear(-1, 'far')
    c.blob(h((-1.5, 3.4, 0)), np.array((9.8, 7.2, 9.0)) * g, 'skin', R=F)
    c.blob(h((5.2, .4, 0)), np.array((6.0, 3.2, 7.4)) * g, 'skin', R=F)
    for z in (-1.3, 1.3): c.dot(h((11.0, 1.6, z)), 1, 1, hexc('2a1c3c'))                       # hardly a nose
    fierce = p['eyes'] == 'fierce'
    c.tube([h((6.6, 7.6 - 1.2 * fierce, 7.8)), h((9.0, 7.0 - 2.2 * fierce, 2.0)), h((9.2, 7.0 - 2.2 * fierce, -1.6)), h((6.8, 7.4 - 1.2 * fierce, -7.0))], [1.5, 1.7, 1.7, 1.4], 'skin')
    ink = hexc('2a1430')
    for z, x in ((4.6, 7.2), (-4.4, 7.4)):
        c.blob(h((x - .6, 3.8, z)), np.array((2.8, 4.2, 4.3)) * g, 'far', R=F)
        if p['eyes'] == 'shut': c.dot(h((x + 1.6, 3.0, z)), 4, 1, ink); continue
        c.blob(h((x + .2, 3.7, z)), np.array((2.7, 3.5, 3.6)) * g, 'eye', R=F)
        c.dot(h((x + 2.6, 3.4, z)), 1, 2 if fierce else 3, ink)
    for z in (-5.0, -2.6, 0, 2.6, 5.0):                                                      # teeth do not quite meet
        x = 9.6 - .10 * z * z
        c.tube([h((x, -1.4, z)), h((x + .4, -4.0 + .5 * (abs(z) > 4), z))], [1.15, .5], 'bone')
        if abs(z) != 2.6: c.tube([m((x - .4, -3.0, z + 1.2)), m((x, -.4, z + 1.2))], [1.1, .5], 'bone')
    ear(1, 'skin')
    near = arm(p['handN'], 1, 'skin', p['claw'])

    k = p['drain']
    if k > 0:           # life, on its way into his mouth
        a = 2 * np.pi * p['phase']; to = h((9, -4.5, 0)); beg = to + np.array([44, 3, 0])
        for i in range(11):                                        # one light after the other
            t = (i + p['phase'] * 3 % 1) / 11; u = 1 - t; w = t * 11 + i * 2.6
            q = lerp(beg, to, t) + np.array([0, np.cos(w) * 9 * u ** .7 + 3 * np.sin(np.pi * t), np.sin(w) * 6 * u]) + c.toward(8 + i)
            s = (1.5 + 2.0 * np.sin(np.pi * min(t + .25, 1)) * (.6 + .4 * (i % 3 > 0))) * k
            c.blob(q, s, 'life0'); c.blob(q + c.toward(s), s * .70, 'life1'); c.blob(q + np.array([-.1, .3, 0]) * s + c.toward(s * 2), s * .36, 'life2')
            c.blob(q + np.array([4.2, -1.4 * np.cos(w), 0]) * (.6 + .3 * u), .8, 'life1')
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=MIST)
    ax = axis(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near - (6, 0, 0)), tip=ax(near), off=ax(mid))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):          # he sniffs, he listens, he never keeps still
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(.4 * k, .9 * s, 0), arch=1 + .05 * s, head=(1.0 * k, .8 * s), nod=3 * s, handN=(17 + k, 9 + .8 * s, 15), handF=(24, 23 + .8 * s, -11), claw=.5 + .25 * k, bell=5 * k, clap=.25 * s, ear=.12 * (i == 2) + .3 * (i == 3)))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = pose(pos=(-6, -3, 0), lean=44, twist=-20, arch=1.15, handN=(-14, 38, 16), handF=(20, 21, -13), claw=1.1, footN=(-17, 0, 8), footF=(2, 0, -7), jaw=.6, eyes='fierce', ear=.8, bell=-14, clap=-.5)
    F['wind'] = go(back)
    hit = pose(pos=(11, 2, 0), lean=62, twist=22, arch=.7, handN=(39, 14, 10), handF=(4, 24, -14), claw=.9, footN=(-14, 0, 8), footF=(17, 0, -7), jaw=.8, eyes='fierce', ear=1, bell=34, clap=.6, head=(2, 2))
    F['slash'] = [hit | dict(handN=(36, 28, 10)), hit, mix(hit, idle, .4) | dict(eyes='fierce'), mix(hit, idle, .75)]
    low = pose(pos=(-7, -6, 0), lean=58, twist=-10, arch=1.2, handN=(-16, 7, 17), handF=(17, 24, -13), claw=.7, footN=(-15, 0, 9), footF=(3, 0, -8), jaw=.5, eyes='fierce', ear=.9, head=(2, 0), bell=-10)
    F['draw'] = go(low)
    leap = pose(pos=(13, 9, 0), lean=52, twist=18, arch=.6, handN=(42, 24, 13), handF=(6, 27, -14), claw=1.2, footN=(-8, 3, 8), footF=(18, 0, -7), jaw=1, eyes='fierce', ear=.7, bell=30, clap=-.5, head=(1, 1), nod=-14)
    F['stab'] = [leap, leap | dict(jaw=.7), mix(leap, idle, .4) | dict(eyes='fierce'), mix(leap, idle, .75)]
    # the bell goes up, the ears go down
    lift = pose(pos=(-4, 2, 0), lean=20, arch=.9, handN=(-2, 14, 17), handF=(29, 57, -8), bell=26, clap=1, footN=(-14, 0, 8), footF=(4, 0, -7), jaw=.1, eyes='shut', ear=1.3, head=(0, 0), nod=6, claw=.3)
    F['gather'] = go(lift, eyes='fierce')
    toll = pose(pos=(6, 0, 0), lean=50, arch=1, handN=(4, 18, 17), handF=(30, 39, -8), bell=46, clap=1, footF=(9, 0, -7), jaw=.9, eyes='fierce', ear=1.2, head=(0, 1), nod=-6, claw=1)
    F['cast'] = [toll, toll | dict(bell=-20, clap=-1), toll | dict(bell=24, clap=.9), mix(toll, idle, .6) | dict(bell=-8)]
    # everything he has opens: arms, claws, mouth
    wide = pose(pos=(-5, 3, 0), lean=14, arch=.75, twist=-6, handN=(-13, 50, 20), handF=(27, 55, -14), claw=1.4, bell=18, clap=-.6, footN=(-16, 0, 9), footF=(5, 0, -8), jaw=1.25, eyes='fierce', ear=.5, nod=-20)
    F['summon'] = [mix(idle, wide, t) | dict(eyes='fierce', phase=t) for t in (.3, .65, .88, 1)]
    suck = pose(pos=(7, -2, 0), lean=50, arch=.9, handN=(28, 24, 17), handF=(24, 34, -14), claw=1.0, bell=14, footN=(-14, 0, 9), footF=(12, 0, -8), jaw=1.3, eyes='fierce', ear=1.0, nod=-12, drain=1.1)
    F['erupt'] = [suck, suck | dict(phase=.33, bell=4), suck | dict(phase=.66, drain=.8, bell=-6), mix(suck, idle, .4) | dict(drain=0, eyes='shut', jaw=0), mix(suck, idle, .75) | dict(drain=0, eyes='shut', jaw=0)]
    hurt = pose(pos=(-7, 3, 0), lean=12, twist=-12, arch=.8, handN=(3, 36, 18), handF=(17, 39, -14), claw=1.3, bell=30, clap=.8, footN=(-10, 0, 8), footF=(5, 5, -7), jaw=1.0, eyes='shut', ear=1.2, nod=-18)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    d1 = pose(pos=(-3, -5, 0), lean=62, arch=1.1, handN=(20, 4, 17), handF=(26, 22, -12), jaw=.6, eyes='shut', ear=1.1, bell=20, footN=(-16, 0, 10), footF=(-6, 0, -9))
    d2 = pose(pos=(0, -11, 0), lean=84, arch=.7, handN=(30, 1, 16), handF=(30, 21, -12), jaw=.5, eyes='shut', ear=1.2, bell=0, footN=(-22, 0, 10), footF=(-18, 0, -9), nod=6, claw=.8, head=(0, -3))
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2 | dict(bell=6), d2]
    return F
