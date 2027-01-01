"""Spider: a hairy hunter with a painted back. Eight legs walk, two fangs decide."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from jungle import PLANT, R, fur, pose as make, sphere, calm

MATS = PLANT | {
    'coat':  (R('1a1020', '352036', '5a3448', '8c5656', 'cc9474'), .2),
    'back':  (R('201026', '40203e', '6c2e50', 'a04a5c', 'e08c74'), .2, -.07),
    'band':  (R('5c1c18', 'a8401c', 'ec7e24', 'fcb848', 'fff0a4'), .3),
    'sign':  (R('7c4a28', 'c08838', 'f4cc58', 'fcf0a0', 'ffffe4'), .2),
    'fang':  (R('2c0c1c', '6c1830', 'b83040', 'f07858', 'ffe0b0'), .8),
    'eye':   (R('3a7a10', '84d020', 'd0ff50', 'f8ffc8'), 'glow'),
    'venom': (R('2c8c1c', '64d028', 'b4f850', 'f4ffc8'), 'glow'),
}
W, H, OX, OY = 170, 108, 84, 12
SIZE = (W, H, OX, OY)
G = 1.12
# feet of a leg at rest: near and far side, from the front to the back
FEET = {1: ((42, 13), (17, 29), (-9, 31), (-33, 22)), -1: ((35, 15), (19, 27), (-9, 30), (-31, 21))}
ANGLE = (32, 74, 108, 146)
BASE = dict(pos=(0, 0, 0), pitch=0, turn=14, rear=0.0, head=(0, 0), fangs=.25, drip=0.0, eyes='open', body=0, curl=0.0, bob=0.0, breath=0.0, high=1.0,
            n0=(0, 0, 0), n1=(0, 0, 0), n2=(0, 0, 0), n3=(0, 0, 0), f0=(0, 0, 0), f1=(0, 0, 0), f2=(0, 0, 0), f3=(0, 0, 0))
COAT = sphere(110, 4)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=20, mirror=True)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    A = lambda v: np.array(v, float) * G
    o = A((2, 17 + p['bob'], 0)) + A(p['pos'])
    c.world = rot('x', -p['body']); c.shift = o - c.world @ o      # it rolls over where it stands
    B = rot('y', -p['turn']) @ rot('z', -p['pitch'])
    at = lambda v: o + B @ A(v)

    def leg(i, s):
        off = np.array(p['nf'[s < 0] + str(i)], float)
        a = np.radians(ANGLE[i]); d = np.array([np.cos(a), 0, np.sin(a) * s])
        hip = at(d * (6.4, 1, 6.0) + (0, -.5, 0))
        foot = A(np.array([FEET[s][i][0], 0, FEET[s][i][1] * s]) + off * (1, 1, s))
        out = foot - hip; flat = np.array([out[0], 0, out[2]]); flat /= np.linalg.norm(flat) + 1e-6
        k = 1 - .75 * p['curl']
        l1, l2 = 21 * G, 34 * G
        reach = np.linalg.norm(out)
        lift = np.clip((foot[1] - hip[1] + 6) / 18, 0, 1)      # a raised leg points up from the knee
        knee, end = ik(hip, foot, l1, l2, flat * (.5 + .9 * lift) + np.array([0, p['high'] - 1.6 * lift, 0]))
        # shin and foot bend once more
        an = lerp(knee, end, .55) + flat * 3.2 + np.array([0, 1.6, 0])
        c.tube([hip, lerp(hip, knee, .5) + (0, .8, 0), knee], [3.0 * G, 3.6 * G, 2.6 * G], 'coat')
        def hair(a0, a1, w, n, ln):
            v = a1 - a0; v /= np.linalg.norm(v) + 1e-6; s1 = np.cross(v, (0, 0, 1.)); s1 /= np.linalg.norm(s1) + 1e-6; s2 = np.cross(v, s1)
            for j in range(n):
                b = j * 2.4; q = np.cos(b) * s1 + np.sin(b) * s2; r0 = lerp(a0, a1, (j + .5) / n)
                c.tube([r0 + q * w * .6, r0 + q * (w + ln) + v * 1.2], [1.0, .3], 'coat', new=False)
        hair(hip, knee, 3.2 * G, 9, 2.4)
        c.blob(knee, 3.5 * G, 'band')
        c.tube([lerp(knee, an, .06), lerp(knee, an, .45)], [2.9 * G, 2.6 * G], 'coat'); hair(knee, an, 2.6 * G, 8, 2.2)
        c.tube([lerp(knee, an, .46), lerp(knee, an, .74)], [2.6 * G, 2.3 * G], 'band', new=False)
        c.tube([lerp(knee, an, .75), an, end], [2.2 * G, 1.9 * G, .9 * G], 'coat')
        c.tube([lerp(an, end, .42), lerp(an, end, .66)], [1.75 * G, 1.45 * G], 'band', new=False)
        return end

    ends = {}
    for i in (3, 2, 1, 0): ends[-1, i] = leg(i, -1)

    # abdomen: a hairy egg with a sign that says keep away
    r = 1 + .03 * p['breath']
    u = np.array([-20 + 2 * p['rear'], 7 + 9 * p['rear'], 0]); Q = B @ rot('z', -16 - 34 * p['rear'])
    ra = A((16 * r, 12.6 * r, 13.6 * r)) * (1 - .12 * p['curl'])
    c.blob(at((-7.5, 1.5, 0)), A((4, 3.6, 3.8)), 'coat')
    c.blob(at(u), ra, 'back', R=Q)
    fur(c, at(u), ra, 'back', Q, COAT, 4.6, 1.7, (-.75, -.15, 0))
    on = lambda a, b: at(u) + Q @ (np.array([np.cos(np.radians(a)) * np.sin(np.radians(b)), np.cos(np.radians(b)), np.sin(np.radians(a)) * np.sin(np.radians(b))]) * (ra + .9))
    c.new()
    for a, b, w in ((0, 34, 2.7), (0, 12, 3.0), (180, 12, 2.4), (180, 34, 1.9), (180, 54, 1.4)): c.blob(on(a, b), A((w, 1.1, w * .9)), 'sign', new=False)
    for s in (-1, 1):
        for a0, b0, a1, b1, w in ((30, 40, 74, 62, 1.5), (96, 16, 92, 52, 1.7), (140, 34, 112, 66, 1.4)):
            c.tube([on(a0 * s, b0), on((a0 + a1) / 2 * s, (b0 + b1) / 2 - 5), on(a1 * s, b1)], [w * .8, w, w * .4], 'sign')
    for z in (-1.6, 1.6): c.tube([at(u) + Q @ (ra * (-.94, -.1, 0) + A((0, 0, z))), at(u) + Q @ (ra * (-1.16, -.02, 0) + A((0, 0, z * 1.4)))], [1.5, .6], 'coat')

    # head and chest in one shield
    c.blob(at((0, 0, 0)), A((10.6, 7.4, 9.4)), 'coat', R=B); fur(c, at((0, 0, 0)), A((10.6, 7.4, 9.4)), 'coat', B, COAT[::2], 3.4, 1.4, (-.6, .1, 0), lambda d: d[1] > -.1 and d[0] < .75)
    c.blob(at((-1, 4.0, 0)), A((6.6, 4.2, 6)), 'back', R=B)
    hc = at((9.5, 1.2, 0)) + A((p['head'][0], p['head'][1], 0)); D = B
    h = lambda v: hc + D @ A(v)
    c.blob(h((0, 1, 0)), A((6.6, 6.4, 7.2)), 'coat', R=D)
    for y, z in ((6.6, -4), (7.4, -1.2), (7.4, 1.6), (6.6, 4.2)): c.tube([h((-1, y - 2, z)), h((-3.4, y + 1.8, z * 1.3))], [1.4, .3], 'coat', new=False)

    # palps in front, then the fangs
    f = p['fangs']
    for s in (-1, 1):
        c.tube(bezier([h((3, -2, 5.4 * s)), h((9, 1.5, 6.4 * s)), h((12.5 + f, -5 + 2 * f, 5.6 * s))], 6), [1.9, 2.0, 1.2], 'coat')
        c.blob(h((12.5 + f, -5 + 2 * f, 5.6 * s)), 1.9 * G, 'band')
        root = h((5.0, -1.5, 2.7 * s))
        J = D @ rot('y', -s * 10 * f) @ rot('z', 46 * f)
        g = lambda v: root + J @ A(v)
        c.blob(g((2.4, -2.2, 0)), A((3.9, 4.7, 3.1)), 'back', R=J)
        c.tube(bezier([g((4.0, -5.0, 0)), g((6.4, -9.5, -.3 * s)), g((3.0, -14.5, -.8 * s))], 7), [2.2 * G, 1.8 * G, .5], 'fang')
        if p['drip'] > 0:
            tip = g((3.0, -14.5, -.8 * s)); q = p['drip']
            c.blob(tip + A((0, -1.2, 0)), (1.2, 1.4, 1.2), 'venom')
            c.blob(tip + A((.4 * s, -2.0 - 7 * ((q + .5 * (s > 0)) % 1), 0)), (1.0, 1.4, 1.0), 'venom')
    ink = hexc('100812')
    for y, z, w in ((2.4, 2.7, 2), (2.4, -2.7, 2), (5.2, 5.2, 1), (5.2, -5.0, 1), (6.2, 1.6, 1), (6.2, -1.6, 1)):
        e = h((6.4 - .10 * z * z * .6 - .3 * max(y - 3, 0), y, z))
        if p['eyes'] == 'shut': c.dot(e, w, 1, hexc('5c8c20')); continue
        c.dot(e, w + 2 * (w > 1), w + 2 * (w > 1), ink)
        c.dot(e, w, w, hexc('b4f038')); c.dot(e, 1, 1, hexc('fcffd8'))

    for i in (3, 2, 1, 0): ends[1, i] = leg(i, 1)
    c.cut(H - OY + 9)
    img, twin = c.finish(MATS, front=-1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    m = h((9, -8, 0))
    return img, calm(twin), dict(hilt=ax(h((5, -3, 2))), tip=ax(m), off=ax(m))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):      # it never stands still: always one pair of legs feels its way
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        up = lambda a: max(np.sin(2 * np.pi * (t - a)), 0)
        F['idle'].append(pose(bob=1.0 * s, breath=k, fangs=.25 + .15 * max(k, 0), f0=(3 * up(.1), 7 * up(.1), 0), n1=(2 * up(.55), 5 * up(.55), 0), n3=(-1 * up(.2), 3 * up(.2), 0), f2=(0, 4 * up(.65), 0)))
    idle = F['idle'][0]
    go = lambda b, ts=(.4, .8, 1), **kw: [mix(idle, b, t) | dict(drip=i / 3 + .05) | kw for i, t in enumerate(ts)]
    # a bite: it crouches, the fangs open
    crouch = pose(pos=(-9, -5, 0), pitch=-10, fangs=1.1, rear=.35, high=1.3, n0=(-6, 0, 2), f0=(-6, 0, 2), n3=(-4, 0, 2), f3=(-4, 0, 2))
    F['wind'] = go(crouch)
    bite = pose(pos=(18, 1, 0), pitch=14, fangs=.05, rear=-.1, head=(3, -1), n0=(18, 9, 0), f0=(18, 12, 0), n1=(14, 0, 0), f1=(14, 0, 0), n2=(10, 0, 0), f2=(10, 0, 0))
    F['slash'] = [bite | dict(fangs=.9, drip=.3), bite, mix(bite, idle, .4), mix(bite, idle, .75)]
    # a stab with one long leg
    lift = pose(pos=(-5, 1, 0), pitch=-14, fangs=.5, n0=(2, 58, 6), f0=(2, 8, 0), rear=.1)
    F['draw'] = go(lift, drip=0)
    stab = pose(pos=(12, 1, 0), pitch=10, fangs=.6, n0=(30, 9, -8), f0=(8, 0, 0), n1=(10, 0, 0), f1=(10, 0, 0), n2=(6, 0, 0), f2=(6, 0, 0))
    F['stab'] = [stab, stab, mix(stab, idle, .4), mix(stab, idle, .75)]
    # it rears up: four legs in the air, everything it has to show
    rear = pose(pos=(-8, 14, 0), pitch=-52, turn=22, fangs=1.35, rear=-.7, n0=(22, 42, 4), f0=(4, 80, 6), n1=(34, 15, -4), f1=(-4, 84, 4), n2=(6, 0, 0), f2=(6, 0, 0), high=.8)
    F['raise'] = [mix(idle, rear, t) | dict(drip=i / 5 + .05) for i, t in enumerate((.3, .62, .86, 1, 1.03))]
    slam = pose(pos=(19, -4, 0), pitch=24, fangs=.1, rear=.5, head=(3, -2), n0=(26, 0, -4), f0=(26, 0, -2), n1=(20, 0, 4), f1=(20, 0, 2), n2=(12, 0, 0), f2=(12, 0, 0), n3=(4, 3, 0), f3=(4, 5, 0))
    F['final'] = [mix(rear, slam, .5) | dict(fangs=1.3, drip=.5, n0=(26, 34, 0), f0=(20, 46, 0), n1=(22, 6, 0)), slam, slam, mix(slam, idle, .4), mix(slam, idle, .75)]
    hurt = pose(pos=(-9, 2, 0), pitch=-26, fangs=1.0, eyes='shut', rear=-.2, n0=(-4, 22, 4), f0=(0, 26, 2), n1=(-2, 7, 2), f1=(0, 10, 0))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # over on its back, legs folded
    d1 = pose(pos=(-3, -4, 0), pitch=-8, eyes='shut', fangs=.5, n0=(-6, 8, -2), f0=(-6, 8, -2))
    fold = dict(n0=(-26, -13, -4), f0=(-21, -11, -6), n1=(-9, -15, -19), f1=(-9, -16, -18), n2=(9, -15, -21), f2=(8, -13, -20), n3=(24, -12, -12), f3=(24, -12, -12))
    d2 = pose(pos=(0, -4, 0), body=80, eyes='shut', fangs=.3, high=.2, **{k: (.5 * v[0], 0, .5 * v[2]) for k, v in fold.items()})
    d3 = pose(pos=(1, -7, 0), body=172, eyes='shut', fangs=.2, high=-1.3, rear=.2, **fold)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d3]
    return F
