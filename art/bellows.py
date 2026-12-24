"""Bellows: a pair of them, up on three legs. Its beak is the nozzle and it pumps to strike."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, slab, hexc, lerp
from cinder import EMBER, FIRE, IRON, R, jet, pose as make

MATS = FIRE | IRON | {
    'wood':    (R('32161c', '5e2c24', '94502e', 'cc8644', 'f4c87c'), .3),
    'edge':    (R('4a2420', '844428', 'c07a3c', 'eab464', 'ffe6a4'), .3),
    'dark':    (R('1c121c', '3a2228', '5e3a34', '8c5c44', 'c49064'), .3),
    'leather': (R('300e22', '5c1a30', '902c3c', 'c4504a', 'f08c68'), .4),
    'lens':    (R('d8501c', 'ff9a2c', 'ffd45a', 'fff2b0', 'ffffff'), 'glow'),
}
W, H, OX, OY = 148, 116, 82, 12
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), pitch=2, roll=14, gape=34.0, handles=0.0, nod=0, beak=0.0, heat=.35, lids=.28, eyes='open',
            footN=(9, 0, 13), footF=(14, 0, -11), footB=(-16, 0, 1), body=0, gust=0.0, phase=0.0, kneel=0.0)


def pose(**kw): return make(BASE, **kw)


def leaf(thick, grow=1.0, wedge=0.0):
    """Planes of a board shaped like a drop, its point at the origin, its belly at -x.
    With wedge it is a fold of leather instead: it opens by twice that angle."""
    pts = [(2, -4.5), (-6, -8), (-14, -12.5), (-21, -14.5), (-28, -13), (-32.5, -8), (-34, 0)]
    pts = pts + [(x, -z) for x, z in pts[-2::-1]]
    mid = np.array([-18, 0.]); pts = [mid + (np.array(p) - mid) * grow for p in pts]
    out = [((0, 1, 0), thick), ((0, -1, 0), thick)]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        n = np.array([b[1] - a[1], -(b[0] - a[0])]); n = n / np.linalg.norm(n)
        if n @ (np.array(a) - mid) < 0: n = -n
        d = n @ (np.array(a) - mid)
        if wedge:       # the fold bulges to an edge
            for t in (-.8, .8): out.append((np.array([n[0], t, n[1]]) / 1.64 ** .5, d / 1.64 ** .5))
        else: out.append(((n[0], 0, n[1]), d))
    if wedge:
        w = np.radians(wedge)
        out[:2] = [((np.sin(w), s * np.cos(w), 0), -np.sin(w) * mid[0]) for s in (-1, 1)]
    return out, np.array([mid[0], 0, 0])


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=11, mirror=True)
    c.world = rot('z', p['body'])
    B = rot('x', p['roll']) @ rot('z', -p['pitch'])
    o = np.array([10, 33, 0]) + np.array(p['pos'], float)       # where the boards meet
    at = lambda v: o + B @ np.array(v, float)
    g = p['gape']
    low = rot('z', g * .15); high = rot('z', -g * .85)

    def leg(foot, hip, s, bend):
        hip = at(low @ np.array(hip, float)); foot = np.array(foot, float)
        knee, foot = ik(hip, foot + np.array([0, 2.6, 0]), 14, 15, bend)
        c.tube([hip, lerp(hip, knee, .5), knee], [2.3, 2.9, 1.9], 'dark')
        c.tube([knee, lerp(knee, foot, .45), foot], [1.8, 2.2, 1.5], 'dark')
        c.blob(knee, 3.1, 'brass')
        c.tube([foot + np.array([0, 1.6, 0]), foot + np.array([.2, 0, 0])], [2.0, 3.0], 'iron')
        c.blob(foot + np.array([1.0, -1.0, 0]), (4.0, 1.9, 3.6), 'iron')
    leg(p['footF'], (-7, -2.5, -7), -1, (1, .5, -.6))
    leg(p['footB'], (-26, -2.5, 0), 0, (-1, .5, .3))

    def board(T, s):
        planes, m = leaf(1.7)
        c.hull(at(T @ (m + np.array([0, 1.4 * s, 0]))), planes, 'wood', R=B @ T)
        planes, m = leaf(.9, .80)
        c.hull(at(T @ (m + np.array([0, 3.2 * s, 0]))), planes, 'edge', R=B @ T)
        for x, w in ((-9, 9.5), (-26, 13)):       # iron bands with studs
            c.hull(at(T @ np.array([x, 2.9 * s, 0])), slab(1.3, 2.2, w, .4), 'iron', R=B @ T)
        a = p['handles'] * s
        c.tube([at(T @ np.array(v, float)) for v in ((-31, 2 * s, 0), (-39, 2.4 * s, 0), (-46, (4 + a) * s, 0))], [3.0, 2.3, 2.9], 'wood')
        c.blob(at(T @ np.array([-34.5, 2 * s, 0])), (1.6, 3.4, 3.4), 'brass', R=B @ T)
        c.blob(at(T @ np.array([-47, (4.4 + a) * s, 0])), 3.3, 'brass')

    board(low, -1)
    # the leather between them, in folds that open like a fan
    n = 4
    for i in range(n):
        T = rot('z', g * (.15 - (i + .5) / n))
        planes, m = leaf(0, .97, g / n / 2)
        c.hull(at(T @ m), planes, 'leather', R=B @ T)
    board(high, 1)
    for x, z in ((-15, 0), (-20, -3.4), (-20, 3.4)):    # holes that let the air in
        c.dot(at(high @ np.array([x, 4.4, z])), 2, 2, hexc('4a2420'))

    # head: an iron block with two lamps, the nozzle for a beak
    N = B @ rot('z', -p['nod'])
    h = lambda v: at((0, 0, 0)) + N @ np.array(v, float)
    c.hull(h((3.5, .5, 0)), slab(6.5, 7.6, 7.6, 3), 'iron', R=N)
    c.hull(h((-2.6, .5, 0)), slab(1.5, 8.8, 8.8, 3), 'brass', R=N)
    b = p['beak']
    c.tube([h((8, -1, 0)), h((14, -2, 0)), h((23 + b, -4.6, 0))], [6.0, 4.3, 3.0], 'iron')
    c.tube([h((12.4, -1.8, 0)), h((13.6, -2.0, 0))], [5.2, 5.0], 'brass')
    c.blob(h((24 + b, -4.9, 0)), (2.0, 4.4, 4.4), 'brass', R=N @ rot('z', -14))
    hot = p['heat']
    c.blob(h((25.2 + b, -5.2, 0)), (1.7, 3.0, 3.0), 'lava' if hot > .6 else 'coal', R=N @ rot('z', -14))
    for s in (-1, 1):
        e = np.array([4.4, 7.2, 5.6 * s])
        c.blob(h(e), (5.0, 5.4, 4.0), 'iron', R=N)
        c.blob(h(e + (1.6, .4, .9 * s)), (4.6, 4.8, 3.6), 'brass', R=N)
        if p['eyes'] != 'shut': c.blob(h(e + (2.7, .3, 1.5 * s)), (3.9, 4.0, 3.2), 'lens', R=N)
        L = p['lids'] if p['eyes'] != 'shut' else 1
        tilt = 16 if p['eyes'] == 'fierce' else -6
        c.hull(h(e + (2.4, 5.4 - 5.0 * L, 1.2 * s)), slab(4.4, 1.3 + 2.4 * (L > .9), 3.9, 1.2), 'black', R=N @ rot('z', -tilt))
    if p['eyes'] != 'shut':
        for v in ((11, 6.6, 7.6), (11.2, 6.6, -4.2)): c.dot(h(v), 2, 3, hexc('3a0c14'))

    leg(p['footN'], (-7, -2.5, 7), 1, (1, .5, .6))

    if p['gust'] > 0:       # what it blows: fire
        k = p['gust']
        jet(c, h((27 + b, -5.6, 0)), N @ rot('z', -10) @ np.array([1, 0, 0.]), 22 * k, 5.2 * min(k, 1.3), p['phase'], 4)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=EMBER)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    tip = h((26 + b, -5.2, 0))
    return img, twin, dict(hilt=ax(h((10, -1, 0))), tip=ax(tip), off=ax(tip))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):          # it wheezes
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(gape=34 + 7 * s, pos=(0, -.8 * s, 0), nod=2.5 * k, handles=1.0 * k, lids=.28 + .10 * (s < -.8)))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    full = pose(pos=(-9, 1, 0), pitch=-8, gape=66, nod=8, handles=3, beak=-3, heat=.8, lids=.42, eyes='fierce', footN=(5, 0, 14), footF=(9, 0, -12), footB=(-21, 0, 1))
    F['wind'] = go(full)
    peck = pose(pos=(13, -2, 0), pitch=14, gape=8, nod=-4, handles=-2, beak=6, heat=1, lids=.3, eyes='fierce', footN=(23, 0, 13), footF=(27, 0, -11), footB=(-17, 0, 1), gust=.75, phase=.1)
    F['slash'] = [peck, peck | dict(gust=1.0, phase=.5, gape=5), mix(peck, idle, .4) | dict(eyes='fierce', gust=0), mix(peck, idle, .75) | dict(gust=0)]
    cock = pose(pos=(-6, -3, 0), pitch=12, gape=58, nod=-26, handles=2, beak=-2, heat=.8, lids=.42, eyes='fierce', footN=(4, 0, 14), footF=(8, 0, -12), footB=(-21, 0, 1))
    F['draw'] = go(cock)
    jab = pose(pos=(14, 4, 0), pitch=-12, gape=10, nod=-8, handles=-2, beak=6, heat=1, eyes='fierce', footN=(20, 4, 13), footF=(25, 6, -11), footB=(-16, 0, 1), gust=.8, phase=.3)
    F['stab'] = [jab, jab | dict(gust=1.0, phase=.7), mix(jab, idle, .4) | dict(eyes='fierce', gust=0), mix(jab, idle, .75) | dict(gust=0)]
    # up on its hind leg, filled to bursting
    rear = pose(pos=(-8, 9, 0), pitch=-36, gape=74, nod=36, handles=4, beak=-2, heat=1, lids=.45, eyes='fierce', footN=(9, 16, 14), footF=(15, 19, -12), footB=(-19, 0, 1))
    F['raise'] = go(rear, eyes='fierce')
    stomp = pose(pos=(12, -6, 0), pitch=16, gape=7, nod=2, handles=-3, beak=7, heat=1, eyes='fierce', footN=(26, 0, 16), footF=(30, 0, -13), footB=(-14, 0, 1), gust=1.35, phase=.2)
    F['final'] = [mix(rear, stomp, .5) | dict(eyes='fierce', gust=0), stomp, stomp | dict(gust=1.1, phase=.7), mix(stomp, idle, .4) | dict(eyes='fierce', gust=0), mix(stomp, idle, .75) | dict(gust=0)]
    swell = pose(pos=(-6, 2, 0), pitch=-14, gape=80, nod=18, handles=4, beak=0, heat=1, lids=.5, eyes='fierce', footN=(7, 0, 15), footF=(12, 0, -13), footB=(-20, 0, 1))
    F['gather'] = go(swell)
    blow = pose(pos=(7, 0, 0), pitch=2, gape=8, nod=4, handles=-2, beak=5, heat=1, lids=.2, eyes='fierce', footN=(15, 0, 14), footF=(20, 0, -12), footB=(-17, 0, 1), gust=1.3, phase=.2)
    F['cast'] = [blow, blow | dict(gust=1.45, phase=.6, gape=4), mix(blow, idle, .5) | dict(gust=0)]
    hurt = pose(pos=(-7, 1, 0), pitch=-20, gape=20, nod=-14, handles=-4, beak=2, heat=.2, eyes='shut', footN=(8, 5, 16), footF=(12, 2, -14), footB=(-18, 0, 1))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # the air goes out, the legs give way
    d1 = pose(pos=(-3, -10, 0), pitch=2, gape=44, nod=12, eyes='shut', heat=.2, footN=(16, 0, 19), footF=(20, 0, -17), footB=(-26, 0, 2))
    d2 = pose(pos=(0, -24.5, 0), pitch=0, roll=20, gape=22, nod=12, eyes='shut', heat=.2, footN=(17, 0, 20), footF=(24, 0, -18), footB=(-38, 0, 4))
    d3 = d2 | dict(gape=8, pos=(0, -25, 0), nod=16, handles=-1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d3]
    return F
