"""The insects of the Green Meadow: Hopper, Blue Hopper and the boss Locust."""
import copy
import numpy as np
from raster import Canvas, bezier, ik, rot, hexc, lerp

R = lambda *c: [hexc(x) for x in c]
KINDS = {
    'hopper': dict(scale=1.0, crest=0, boss=False, size=(128, 106, 62, 12), mats={
        'body':  (R('2c3424', '4c6026', '86982a', 'c4c63e', 'f6ee88'), .3, .04),
        'plate': (R('24301e', '3a5024', '5e7c26', '94a834', 'dcdc6c'), .5, .04),
        'belly': (R('6a4a34', 'a07a48', 'd8b468', 'f4dc98', 'fff6cc'), .1),
        'leg':   (R('4c2418', '80401e', 'bc6c26', 'e8a03c', 'ffd884'), .3),
        'claw':  (R('4a3a44', '887468', 'c8b898', 'f0e8c8', 'ffffff'), .5),
        'eye':   (R('4a0c20', '8c1428', 'd42c30', 'f46844', 'ffd0a0'), .8),
        'wing':  (R('3c3c1c', '606828', '909c38', 'c4c85c', 'f0ec9c'), .1)}),
    'blue': dict(scale=1.06, crest=1, boss=False, size=(128, 110, 62, 12), mats={
        'body':  (R('1a2050', '28408c', '3a74c0', '60b0e0', 'b8f0f8'), .3, .02),
        'plate': (R('141a44', '222e74', '3450a4', '4c80cc', '98d0f0'), .5, .02),
        'belly': (R('4c4468', '80789c', 'b8b4c8', 'e0e0e4', 'ffffff'), .1),
        'leg':   (R('28184c', '482a78', '7444a4', 'a870cc', 'e0b4f0'), .3),
        'claw':  (R('6a4410', 'a87418', 'e8b02c', 'fcdc64', 'fffbc8'), .5),
        'eye':   (R('5a1420', 'a83420', 'f06430', 'ffa858', 'ffe8c0'), .8),
        'wing':  (R('1c2858', '2c4c8c', '4880b8', '78b8dc', 'c4ecf4'), .1)}),
    'locust': dict(scale=1.22, crest=2, boss=True, size=(176, 130, 86, 12), mats={
        'body':  (R('28142c', '542038', '903638', 'd06a38', 'fcb860'), .3, .02),
        'plate': (R('1c1028', '381a3c', '5c2a4c', '8c4458', 'd88870'), .6, .04),
        'belly': (R('4a4420', '7c7c28', 'b4b838', 'e0e060', 'fcfcb0'), .1),
        'leg':   (R('241428', '48203c', '783448', 'b05848', 'f0a068'), .3),
        'claw':  (R('403848', '786c78', 'b8ac9c', 'ecdfc0', 'ffffff'), .5),
        'eye':   (R('1c4c18', '389020', '84d42c', 'ccf458', 'ffffd0'), .8),
        'wing':  (R('5c3018', '945420', 'cc8830', 'f0bc50', 'ffe898'), .1, -.14)}),
}

BASE = dict(pos=(0, 0, 0), pitch=0, head=(0, 0), nod=0, bob=0, armN=(18, 22, 9), armF=(24, 27, -8), clawN=28, clawF=34,
            footN=(-9, 0, 8), footF=(-4, 0, -8), midN=(9, 0, 7), midF=(14, 0, -6), wing=0.0, ant=0.0, jaw=0.0, eyes='open',
            body=0, body_y=0, curl=0.0)


def pose(**kw):
    p = copy.deepcopy(BASE); p.update(kw); return p


def mix(a, b, t):
    out = {}
    for k in a:
        if isinstance(a[k], str): out[k] = a[k] if t < .5 else b[k]
        elif isinstance(a[k], tuple): out[k] = tuple(lerp(np.array(a[k], float), np.array(b[k], float), t))
        else: out[k] = lerp(a[k], b[k], t)
    return out


def draw(job):
    kind, p = job
    K = KINDS[kind]; boss = K['boss']; W, H, OX, OY = K['size']
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True)
    c.world = rot('z', p['body']) * K['scale']
    c.shift = np.array([0, p['body_y'], 0.])
    # blobs measure radii in local units, so the scale has to reach them too
    raw = c.blob
    def blob(ce, r, mat, R=None, new=True):
        r = np.array([r] * 3 if np.isscalar(r) else r, float)
        W0, c.world = c.world, c.world / K['scale']
        keep = c.shift; c.shift = keep + c.world @ (np.array(ce, float) * (K['scale'] - 1))
        raw(ce, r * K['scale'], mat, R, new)
        c.world, c.shift = W0, keep
    c.blob = blob
    b = p['bob']
    o = np.array([0, 28 + b, 0]) + np.array(p['pos'], float)
    B = rot('z', -p['pitch'])
    at = lambda v: o + B @ np.array(v, float)

    def hind(foot, s):
        hip = at((-3, -2, 5.5 * s)); foot = np.array(foot, float)
        knee, foot = ik(hip, foot + np.array([0, 1.6, 0]), 24, 43, (-1, 1.1, .35 * s))
        c.tube([hip, lerp(hip, knee, .35), knee], [4.6, 5.4, 2.3], 'body')
        c.tube([lerp(hip, knee, .15) + np.array([0, 1.5, 3.6 * s]), lerp(hip, knee, .8) + np.array([0, .5, 1.8 * s])], [2.1, 1.2], 'plate')
        c.blob(knee, 3.2, 'leg')
        c.tube([knee, foot], [2.3, 1.7], 'leg')
        for t in (.35, .5, .65):  # thorns on the shin
            q = lerp(knee, foot, t); c.tube([q, q + np.array([-3.4, 1.2, 0])], [1.1, .4], 'claw')
        c.tube([foot + np.array([-1, 0, 0]), foot + np.array([6, -.4, 0])], [1.8, 1.3], 'leg')

    def mid(foot, s):
        hip = at((5, -4, 4 * s))
        knee, foot = ik(hip, np.array(foot, float) + np.array([0, 1.2, 0]), 14, 17, (.9, .7, .5 * s))
        c.tube([hip, knee, foot], [2.4, 2.0, 1.4], 'leg')
        c.tube([foot, foot + np.array([4, -.2, 0])], [1.5, 1.1], 'leg')

    def arm(hand, ang, s, up=0):
        sh = at((8, 2 + up, 5 * s)); hand = at(np.array(hand, float) - np.array([0, 28, 0]))
        if not p['body']:  # claws stay above the ground
            hand[1] += max(0, 2.5 - (hand + B @ rot('z', ang) @ np.array([18, -3.4, 0]))[1])
            hand[1] = max(hand[1], 4)
        el, hand = ik(sh, hand, 11, 12, (.2, -1, .5 * s))
        c.tube([sh, el, hand], [3.2, 2.7, 2.2], 'body')
        c.blob(hand, 2.9, 'leg')
        C = B @ rot('z', ang)
        q = lambda v: hand + C @ np.array(v, float)
        c.tube([q((0, 0, 0)), q((7, 1.6, 0)), q((13, .6, 0)), q((18, -3.4, 0))], [2.5, 2.7, 1.9, .5], 'claw')
        return hand, q((18, -3.4, 0))

    # wings and wing cases
    w = p['wing']
    def wing(s):
        if boss:
            root = at((-1, 8, 3 * s))
            for i, (a, ln, wd) in enumerate(((150 - 62 * w, 40, 7.5), (172 - 44 * w, 36, 8.5))):
                D = B @ rot('y', -s * (18 + 26 * w)) @ rot('z', a)
                f = lambda x, y: root + D @ np.array([x, y, 0.])
                top = [f(0, 1.5), f(ln * .35, wd * .8), f(ln * .75, wd), f(ln, wd * .1)]
                bot = [f(ln * .82, -wd * .7), f(ln * .4, -wd * .75), f(0, -1.5)]
                c.poly(top + bot, 'wing', normal=(.3, .55 - .35 * i, .6))
                c.new()
                for u, v0, v1 in ((.35, .72, -.6), (.6, .8, -.6), (.8, .8, -.5)):  # veins
                    c.tube([f(2, 0) + np.array([0, 0, .6]), f(ln * u, wd * v0) + np.array([0, 0, .6])], [.55, .4], 'leg', new=False)
                    c.tube([f(2, 0) + np.array([0, 0, .6]), f(ln * u, wd * v1) + np.array([0, 0, .6])], [.55, .4], 'leg', new=False)
                c.tube([f(0, 1.5), f(ln * .35, wd * .8), f(ln * .75, wd)], [1.2, 1.0, .7], 'leg')
        else:
            D = B @ rot('y', -s * 8) @ rot('z', 196 - 40 * w)
            q = lambda x, y: at((1, 7, 2.6 * s)) + D @ np.array([x, y, 0.])
            c.blob(q(15, 0), (16, 4.4, 1.8), 'wing', R=D)
            c.tube([q(2, 1.2) + np.array([0, 0, 1.6 * s]), q(28, 1.0) + np.array([0, 0, 1.4 * s])], [.8, .5], 'plate')

    wing(-1)
    hind(p['footF'], -1); mid(p['midF'], -1)
    far = arm(p['armF'], p['clawF'], -1)
    if boss: arm((p['armF'][0] - 3, p['armF'][1] - 11, -9), p['clawF'] - 30, -1, up=-6)

    # abdomen in rings, the belly brighter
    cu = p['curl']
    P = bezier([(2, -1, 0), (-9, -3, 0), (-17, -9 + 4 * cu, 0), (-24 + 6 * cu, -15 + 18 * cu, 0)], 8)
    for i, q in enumerate(P):
        r = [7.4, 7.6, 7.3, 6.7, 5.9, 5.0, 3.8, 2.3][i]
        c.blob(at(q), (r * .72, r, r * .95), 'body' if i % 2 == 0 else 'plate', R=B @ rot('z', 18 + 5 * i))
        c.blob(at(q + np.array([.8, -r * .42, r * .18])), (r * .62, r * .68, r * .82), 'belly', R=B @ rot('z', 18 + 5 * i))
    # thorax with a saddle shield
    c.blob(at((6, 2, 0)), (8.6, 8.4, 7.4), 'body', R=B @ rot('z', 24))
    c.blob(at((8.2, -1.6, .8)), (6.2, 6.4, 6.2), 'belly', R=B @ rot('z', 24))
    c.blob(at((4.2, 5.4, 0)), (8.8, 5.6, 8.0), 'plate', R=B @ rot('z', 34))
    c.tube([at((-3.5, 5, 5.4)), at((-1.6, 10.4, 2.6)), at((-1.6, 10.6, -2.6))], [1.1, 1.1, 1.0], 'leg')
    wing(1)
    mid(p['midN'], 1)

    # head: long insect face, huge eyes
    Hd = B @ rot('z', -p['nod'])
    hc = at((16.5 + p['head'][0], 15 + p['head'][1], 0))
    g = 1.22
    h = lambda v: hc + Hd @ np.array(v, float) * g
    c.tube([at((9, 6, 0)), hc], [5.2, 5.0], 'body')
    c.blob(h((0, .8, 0)), (8.0, 8.2, 7.4), 'body', R=Hd)
    c.blob(h((2.2, -5.0, 0)), (5.6, 7.2, 5.6), 'body', R=Hd @ rot('z', 14), new=False)
    c.blob(h((4.9, -5.2, .4)), (3.2, 5.8, 4.2), 'belly', R=Hd @ rot('z', 14))
    j = p['jaw']
    for s in (-1, 1):
        c.tube([h((3.4, -9.6, 2.6 * s)), h((6.6 + j, -11.6 - j, 2.4 * s + j * s)), h((7.4, -14 - j, .5 * s))], [2.0, 1.7, .6], 'claw')
    for s in (-1, 1):
        c.blob(h((1.6, 3.0, 4.9 * s)), (4.9, 6.2, 3.4), 'eye', R=Hd @ rot('z', 12) @ rot('y', -20 * s))
    a = p['ant']
    for s in (-1, 1):
        pts = bezier([h((3.4, 6.4, 1.8 * s)), h((9, 15 + a, 3 * s)), h((3 - a, 24, 5 * s)), h((-13 - 2 * a, 25 + 2 * a, 8 * s))], 9)
        c.tube(pts, [1.25, 1.0, .85, .75], 'leg')
    if K['crest'] == 1:
        for x, y, ln in ((-1, 7, 7), (-4.6, 5.4, 8), (-7, 2.4, 7)):
            c.tube([h((x, y - 2, 0)), h((x - ln * .72, y + ln * .75, 0))], [2.3, .4], 'claw')
    if K['crest'] == 2:
        for s in (-1, 1):
            c.tube(bezier([h((0, 5, 3.4 * s)), h((-1, 12, 6 * s)), h((5, 17, 6.5 * s)), h((11, 17, 5 * s))], 7), [2.7, 2.2, .5], 'claw')
        c.tube([h((3, 6, 0)), h((5, 13.5, 0))], [2.3, .4], 'claw')
        for x in (0, -4):
            c.tube([at((x + 1, 9.5, 0)), at((x - 3.5, 16, 0))], [2.3, .4], 'claw')

    hind(p['footN'], 1)
    if boss: arm((p['armN'][0] - 3, p['armN'][1] - 11, 10), p['clawN'] - 34, 1, up=-6)
    near = arm(p['armN'], p['clawN'], 1)

    e = h((3.2, 4.2, 6.9))
    if p['eyes'] == 'open':
        c.dot(e, 2, 2, hexc('ffffff'))
        c.dot(h((3.0, 2.2, 7)), 3, 4, K['mats']['eye'][0][0], dx=-1, dy=1)
    elif p['eyes'] == 'shut': c.dot(h((2, 2.6, 7)), 6, 1, hexc('200818'), dy=0); 
    img, twin = c.finish(K['mats'], front=-1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(near[0]), tip=ax(near[1]), off=ax(far[1]))


def frames(kind):
    F = {}
    boss = KINDS[kind]['boss']
    idle = pose(wing=.35 if boss else 0)
    F['idle'] = []
    for i in range(6):
        s, k = np.sin(2 * np.pi * i / 6), np.cos(2 * np.pi * i / 6)
        F['idle'].append(idle | dict(bob=.9 * s, ant=2 * k, armN=(18, 22 + .8 * k, 9), armF=(24, 27 - .8 * k, -8), wing=idle['wing'] + .08 * k * boss))
    back = pose(pos=(-7, -5, 0), pitch=-20, armN=(9, 40, 11), armF=(14, 46, -6), clawN=122, clawF=104, nod=16, jaw=1.5, wing=.55, ant=-3)
    F['wind'] = [mix(idle, back, t) for t in (.35, .65, .85, 1)]
    s0 = pose(pos=(13, 5, 0), pitch=20, armN=(24, 34, 8), armF=(24, 41, -5), clawN=26, clawF=44, nod=-8, jaw=3, wing=.8, midN=(18, 7, 7), midF=(22, 9, -6), ant=6)
    s1 = pose(pos=(15, -1, 0), pitch=32, armN=(23, 25, 7), armF=(25, 32, -5), clawN=-24, clawF=-2, nod=-14, jaw=2.5, wing=.6, midN=(22, 0, 7), midF=(27, 0, -6), ant=5)
    F['slash'] = [s0, s1, mix(s1, idle, .35), mix(s1, idle, .7)]
    high = pose(pos=(-4, 6, 0), pitch=-34, armN=(12, 48, 12), armF=(18, 52, -8), clawN=112, clawF=84, nod=24, jaw=3, wing=1, midN=(10, 13, 9), midF=(18, 16, -8), ant=-4)
    F['raise'] = [mix(idle, high, t) for t in (.35, .65, .85, 1)]
    f0 = pose(pos=(15, 14, 0), pitch=22, armN=(23, 40, 8), armF=(24, 45, -5), clawN=52, clawF=60, nod=-6, jaw=4, wing=1.1, footN=(-11, 3, 8), footF=(-6, 4, -8), midN=(18, 14, 7), midF=(22, 16, -6), ant=6)
    f1 = pose(pos=(17, -7, 0), pitch=38, armN=(23, 21, 6), armF=(25, 28, -5), clawN=-36, clawF=-20, nod=-20, jaw=2, wing=.7, midN=(25, 0, 8), midF=(30, 0, -7), ant=4)
    F['final'] = [f0, f1, f1, mix(f1, idle, .4), mix(f1, idle, .75)]
    if boss:
        g = pose(pos=(-3, 2, 0), pitch=-16, armN=(17, 24, 14), armF=(22, 28, -13), clawN=80, clawF=72, nod=-6, jaw=4, wing=1.05, ant=3, curl=.5)
        F['gather'] = [mix(idle, g, t) for t in (.35, .65, .85, 1)]
        ca = pose(pos=(9, 1, 0), pitch=16, armN=(25, 34, 12), armF=(26, 38, -11), clawN=16, clawF=24, nod=-10, jaw=5, wing=.75, ant=5, curl=1)
        F['cast'] = [ca, ca, mix(ca, idle, .5)]
    hurt = pose(pos=(-8, -2, 0), pitch=-24, armN=(17, 22, 13), armF=(23, 24, -11), clawN=10, clawF=100, nod=-18, jaw=3, eyes='shut', midN=(4, 2, 8), midF=(14, 7, -7), wing=.4 + .4 * boss, ant=-7)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    fall = pose(pos=(-4, -9, 0), pitch=-10, armN=(14, 18, 12), armF=(18, 20, -10), clawN=-20, clawF=-10, nod=26, jaw=2, eyes='shut', ant=-6, wing=.5)
    low = pose(pos=(4, -20.5, 0), pitch=6, armN=(20, 26, 13), armF=(24, 27, -8), clawN=-8, clawF=-4, nod=30, head=(1, -8), eyes='shut', ant=-12,
               footN=(-20, 0, 11), footF=(-15, 0, -11), midN=(20, 0, 14), midF=(25, 0, -9), wing=.1, curl=.75, jaw=1)
    F['down'] = [mix(hurt, fall, .6) | dict(eyes='shut'), fall, low]
    if not boss: F['ovation'] = [pose(pos=(0, 3, 0), pitch=-20, armN=(25, 42, 3 + 11 * k), armF=(25, 42, -3 - 11 * k), clawN=70, clawF=70, nod=12, eyes='shut', ant=3 * k) for k in (1, 0, 1, 0)]                      # in Evenfield everybody claps
    return {a: [(kind, p) for p in ps] for a, ps in F.items()}
