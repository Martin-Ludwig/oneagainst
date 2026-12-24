"""Mantis: she rules the Jungle and has all the time in the world. She does not
move, she waits. Then two sickles do. When she means it, her wings open and look back."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from jungle import PLANT, R, pose as make

MATS = PLANT | {
    'jade':   (R('0c2a2a', '16584a', '35984e', '8cd45c', 'eafcae'), .35, -.03),
    'pale':   (R('2c4a34', '628c48', 'a8cc64', 'e0f098', 'ffffe0'), .2, -.03),
    'blood':  (R('340a24', '741434', 'c42c48', 'f4705c', 'ffd0a4'), .4),
    'blade':  (R('4a3440', '8c7468', 'd4bc94', 'f8ecc4', 'ffffff'), .7, .06),
    'eye':    (R('6a2408', 'b8580c', 'f4a01c', 'ffdc50', 'fffbd0'), .9, .05),
    'case':   (R('12302a', '245c34', '4a8c38', '94c04c', 'dcec90'), .2, -.05),
    'inner':  (R('2c0c34', '5c1450', '981c5c', 'd0385c', 'f8785c'), .1, .06),
    'flare':  (R('8c1c44', 'd03c3c', 'f87c34', 'fcbc48', 'fff0a0'), .1, .05),
    'hem':    (R('14202c', '1c4444', '30786a', '74bc88', 'd0f0b4'), .1, .02),
    'ink':    (R('0c0614', '140a1e', '1e1030', '301c44', '4c3060'), .3),
    'gaze':   (R('b86414', 'ec9c20', 'ffd048', 'fff098', 'ffffe0'), .1, .16),
}
W, H, OX, OY = 236, 160, 132, 12
SIZE = (W, H, OX, OY)

REST = (-42, 66, -84)
BASE = dict(pos=(0, 0, 0), lean=26, abd=0.0, breath=0.0, head=(0, 0), look=30, tilt=0, nod=0, jaw=0.0, eyes='open', ant=0.0,
            armN=REST, armF=(-34, 70, -78), outN=12, outF=12, wing=0.0, beat=0.0, high=1.0,
            footNF=(23, 0, 25), footFF=(28, 0, -20), footNB=(-33, 0, 25), footFB=(-27, 0, -21))


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=9, mirror=True)
    A = lambda v: np.array(v, float)
    o = A((-6, 43, 0)) + A(p['pos'])                       # where legs, wings, neck and abdomen meet
    B = rot('z', -p['lean']); N = lambda v: o + B @ A(v)
    top = N((0, 37, 0))

    def leg(foot, x, s):
        hip = o + A((x, -3, 4.5 * s)); foot = A(foot)
        knee, end = ik(hip, foot + A((0, 1.4, 0)), 29, 37, A((np.sign(foot[0]) * .7, 1.25 * p['high'], .45 * s)))
        c.tube([hip, lerp(hip, knee, .4), knee], [3.0, 2.7, 1.9], 'jade')
        c.blob(knee, 2.9, 'pale')
        c.tube([knee, lerp(knee, end, .5), end], [2.0, 1.6, 1.2], 'jade')
        for t in (.28, .46, .64):
            q = lerp(knee, end, t); c.tube([q, q + A((-np.sign(foot[0]) * -3.2, -1.6, .8 * s))], [1.1, .3], 'blade')
        c.tube([lerp(knee, end, .74), lerp(knee, end, .84)], [1.9, 1.8], 'blood')
        c.tube([end, end + A((6.5, -.6, .8 * s))], [1.4, 1.0], 'jade')

    def arm(ang, out, s):
        sh = N((2.5, 31, 6.0 * s)); q = np.radians(out)
        way = lambda a, k=1.: A((np.cos(np.radians(a)) * np.cos(q * k), np.sin(np.radians(a)), np.sin(q * k) * s))
        a1, a2, a3 = ang
        el = sh + way(a1, 1.6) * 21; wr = el + way(a2, .7) * 29
        c.tube([sh, lerp(sh, el, .5), el], [4.2, 3.7, 3.0], 'jade')
        c.blob(el, 3.6, 'pale')
        # the thigh of the sickle: thick, red inside and full of thorns
        turn = np.sign((a3 - a2 + 180) % 360 - 180) or -1            # the side the blade closes to
        inn = way(a2 + 90 * turn, .7)
        c.tube([el, lerp(el, wr, .3), lerp(el, wr, .62), wr], [3.4, 6.2, 5.2, 3.2], 'jade')
        c.tube([lerp(el, wr, .10) + inn * 1.8 + A((0, 0, 1.5 * s)), lerp(el, wr, .32) + inn * 4.0 + A((0, 0, 1.5 * s)), lerp(el, wr, .64) + inn * 3.2 + A((0, 0, 1.2 * s)), lerp(el, wr, .94) + inn * 1.4], [2.2, 3.9, 3.3, 1.6], 'blood')
        for t, ln in ((.24, 5.4), (.40, 4.2), (.55, 5.6), (.70, 4.0), (.83, 4.4)):
            b = lerp(el, wr, t) + inn * 5.6; c.tube([b, b + inn * ln + way(a2, .7) * 1.4], [1.3, .3], 'blade')
        # the blade itself
        c.blob(wr, 3.7, 'pale')
        d = way(a3, .5); e = way(a3 + 90 * turn, .5)
        P = bezier([wr, wr + d * 13 - e * 6.5, wr + d * 27 - e * 5.0, wr + d * 36 + e * 6], 10)
        c.tube(P, [3.0, 3.4, 3.0, 2.2, 1.3, .4], 'blade')
        c.tube([x - e * 1.7 for x in P[:7]], [2.1, 2.2, 1.7, .9], 'jade')
        for i in (2, 4, 6): c.tube([P[i] + e * 1.8, P[i] + e * 4.6 + d * 1.2], [1.1, .3], 'blade')
        return wr, P[-1]

    # wings: the lids are leaves, what lies below is a warning
    w = p['wing']
    ab = lambda t: o + A((-3 - 50 * t, -1 - 9 * t + (10 * p['abd'] + 3) * t * t * 1.4 + 26 * max(p['abd'], 0) * t ** 3, 0))
    along = ab(.95) - ab(.05); along /= np.linalg.norm(along)

    def fan(s):
        if w < .12: return
        root = o + A((-3, 5, 3.2 * s)); X = A((-.72, .06, .72 * s)); Y = A((-.10, 1, .10 * s))
        n = 9; rays = []
        for i in range(n):
            a = np.radians(lerp(-24, 97, i / (n - 1)) + 5 * p['beat'] * np.sin(i * 1.3)); d = lerp(along + A((0, .06 * i, .05 * s * i)), X * np.cos(a) + Y * np.sin(a), min(w, 1.1)); d /= np.linalg.norm(d)
            rays.append((d, (47 + 13 * np.sin(np.pi * (i + 1.2) / (n + .6))) * (1 - .05 * (i % 2)) * (.72 + .28 * min(w, 1))))
        nm = np.cross(X, Y) * -s; nm = nm if nm[2] > 0 else -nm; nm = nm / np.linalg.norm(nm) + A((.25, .25, 0))
        for m, r0, r1 in (('inner', 0, .40), ('flare', .40, .80), ('hem', .80, 1.0)):
            c.new()
            for i in range(n - 1):
                (d0, l0), (d1, l1) = rays[i], rays[i + 1]; md = (d0 + d1) / np.linalg.norm(d0 + d1); lm = (l0 + l1) / 2 * (1.0 if r1 == 1 else 1)
                c.poly([root + d0 * l0 * r0, root + d0 * l0 * r1, root + md * lm * r1 * 1.03, root + d1 * l1 * r1, root + d1 * l1 * r0], m, normal=nm + (d0 - d1) * .9 * (-1) ** i, new=False)
        for d, l in rays: c.tube([root + d * l * .12 + c.toward(.7), root + d * l * .99 + c.toward(.7)], [.65, .4], 'ink', new=False)
        if w > .45:           # the eye that never blinks
            d = sum(r[0] for r in rays[3:7]); d /= np.linalg.norm(d); q = root + d * 36; k = min(w, 1)
            F = np.column_stack([X, Y, np.cross(X, Y)])
            for r, m, z in ((12.0, 'ink', 1.2), (9.6, 'gaze', 1.9), (6.4, 'blood', 2.6), (4.4, 'ink', 3.3)): c.blob(q + c.toward(z), A((r * k, r * k, .8)), m, R=F)
            hot.append(q + X * 1.6 * -s * 0 + Y * 2.2)

    def case(s):
        root = o + A((-1, 6.0, 3.4 * s)); d = lerp(along + A((0, .10, .05 * s)), A((-.80, .42, .62 * s)), w * .95); d /= np.linalg.norm(d); d = d + A((0, .10 * p['beat'] * w, 0)); L = 56
        up = A((.12, 1, .35 * s)); up -= d * (up @ d); up /= np.linalg.norm(up); nm = np.cross(d, up); nm = nm if nm[2] > 0 else -nm
        prof = (.35, .80, 1.0, 1.0, .86, .60, .30, .02); P = [root + d * L * i / 7 + up * (-2.2 * np.sin(np.pi * i / 7)) for i in range(8)]
        c.new()
        for i in range(7):
            for k0, sh in ((8.2, .55), (-6.4, -.25)): c.poly([P[i], P[i + 1], P[i + 1] + up * k0 * prof[i + 1], P[i] + up * k0 * prof[i]], 'case', normal=nm * .8 + up * sh + A((.2, .25, 0)), new=False)
        c.tube([x + c.toward(.8) for x in P], [1.1, .8, .4], 'pale')
        for i in (1, 2, 3, 4, 5):
            for k0 in (6.4, -4.8): c.tube([P[i] + c.toward(.6), P[i] + d * 5.5 + up * k0 * prof[i] + c.toward(.6)], [.6, .4], 'pale', new=False)
    hot = []
    fan(-1); case(-1)
    leg(p['footFB'], -4, -1); leg(p['footFF'], 5, -1)
    far = arm(p['armF'], p['outF'], -1)

    # abdomen, ring by ring
    for i, r in enumerate((6.6, 8.0, 8.8, 9.0, 8.4, 7.2, 5.6, 3.6)):
        t = .05 + i * .125; q = ab(t); g = ab(t + .05) - ab(t - .05); D = rot('z', np.degrees(np.arctan2(-g[1], -g[0]))); r *= 1 + .02 * p['breath']
        c.blob(q, (5.2, r, r * .95), 'jade' if i % 2 else 'case', R=D); c.blob(q + D @ A((0, -r * .42, .5)), (4.5, r * .64, r * .86), 'pale', R=D)
    for s in (-1, 1): c.tube([ab(.97), ab(.97) + A((-6, 2 + 3 * p['abd'], 3 * s))], [1.4, .4], 'blood')

    # neck and shoulders: a long stem with a ridge
    c.blob(o + A((1, 0, 0)), (10.5, 8.6, 8.4), 'jade')
    c.tube([o + A((1, 2, 0)), N((-.5, 13, 0)), N((.5, 26, 0)), N((.5, 34, 0)), top], [7.0, 4.8, 5.6, 5.4, 3.2], 'jade')
    c.tube([N((3.6, 6, 0)), N((3.8, 18, 0)), N((4.6, 30, 0))], [3.6, 3.0, 3.8], 'pale')
    c.blob(N((-1.4, 27, 0)), (4.6, 10, 8.0), 'case', R=B)
    for y in (12, 18, 24, 30): c.tube([N((-3.6, y, 0)), N((-7.4 + .05 * y, y + 3, 0))], [1.8, .3], 'blood')

    case(1); fan(1)
    leg(p['footNB'], -4, 1); leg(p['footNF'], 5, 1)

    # the head: a triangle, two eyes and no pity
    hc = top + A((4.5 + p['head'][0], 4 + p['head'][1], 0)); D = rot('y', -p['look']) @ rot('x', p['tilt']) @ rot('z', -p['nod'])
    h = lambda v: hc + D @ A(v)
    e = p['jaw']
    a = p['ant']
    for s in (-1, 1):
        c.tube(bezier([h((3, 5, 2 * s)), h((10, 18 + a, 5 * s)), h((2 - a, 31 + a, 10 * s)), h((-16 - 2 * a, 33 + 2 * a, 15 * s))], 12), [1.1, .8, .55], 'blood')
    c.tube([top, h((-1, 0, 0))], [3.4, 3.8], 'pale')
    c.hull(h((0, 0, 0)), [((1, .12, 0), 4.6), ((-1, 0, 0), 4.2), ((0, 1, 0), 5.0), ((0, -1, 0), 12), ((0, -.52, .85), 6.4), ((0, -.52, -.85), 6.4), ((.72, .1, .62), 6.6), ((.72, .1, -.62), 6.6), ((.70, .70, 0), 5.8)], 'jade', R=D)
    c.hull(h((2.2, -1.4, 0)), [((1, .1, 0), 3.4), ((-1, 0, 0), 4), ((0, 1, 0), 4), ((0, -1, 0), 9), ((0, -.5, .86), 3.4), ((0, -.5, -.86), 3.4), ((.8, .1, .55), 3.4), ((.8, .1, -.55), 3.4)], 'pale', R=D)
    if e > .1: c.blob(h((2.6, -10.5, 0)), (2.6, 2.0 + 2 * e, 2.4 + e), 'blood', R=D)
    for s in (-1, 1): c.tube([h((2.6, -8.4, 2.2 * s)), h((4.4 + e, -11.6 - .8 * e, (2.8 + 2.2 * e) * s)), h((5.0, -14.4 - 1.4 * e, .7 * s))], [1.9, 1.6, .4], 'blade')
    for s in (-1, 1): c.blob(h((1.2, 3.4, 9.0 * s)), (5.4, 7.4, 4.8), 'eye', R=D @ rot('x', -30 * s))
    ink = hexc('1c0810')
    for s in (-1, 1):
        v = h((5.8, 3.4 if p['eyes'] != 'shut' else 2.6, 9.6 * s))
        if p['eyes'] == 'shut': c.dot(v, 6, 2, ink)
        else: c.dot(v, 2, 3, ink); c.dot(v, 1, 1, hexc('ffffff'), dx=1, dy=-2)
    for y, z in ((3.6, -1.6), (3.6, 1.6), (5.2, 0)): c.dot(h((5.2, y, z)), 1, 1, hexc('ffd048'))

    near = arm(p['armN'], p['outN'], 1)
    for q in hot: pass
    c.cut(H - OY + 5)
    img, twin = c.finish(MATS, front=-1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(near[0]), tip=ax(near[1]), off=ax(N((8, 22, 0))))


def frames():
    F = {}
    F['idle'] = []
    for i, (sway, tilt) in enumerate(((0, 0), (1, 0), (1.6, 0), (1, 14), (0, 14), (-.8, 0))):     # only the wind moves her; the head stays where it is
        F['idle'].append(pose(pos=(sway, .3 * sway, 0), lean=26 + .9 * sway, head=(-1.6 * sway, -.1 * sway), tilt=tilt, ant=sway, breath=sway, abd=.05 * sway))
    idle = F['idle'][0]
    go = lambda b, ts=(.4, .8, 1), **kw: [mix(idle, b, t) | kw for t in ts]
    fold = pose(pos=(-7, -4, 0), lean=12, armN=(-70, 88, -86), armF=(-60, 90, -84), nod=-4, head=(1, -2), ant=-3, abd=.25, wing=.0, look=24)
    F['wind'] = go(fold)
    cut = pose(pos=(9, -5, 0), lean=52, armN=(6, -8, -42), armF=(-60, 78, -90), outN=6, nod=-8, look=14, jaw=.7, ant=5, abd=-.1, footNF=(30, 0, 25), footFF=(38, 0, -18))
    F['slash'] = [cut, mix(cut, idle, .35) | dict(armN=(-10, 30, -70)), mix(cut, idle, .75)]
    scis = pose(pos=(-6, 1, 0), lean=14, armN=(30, 95, -40), armF=(40, 100, -30), outN=26, outF=24, nod=-2, ant=-4, abd=.3, look=30)
    F['draw'] = go(scis)
    both = pose(pos=(10, -6, 0), lean=50, armN=(-6, -28, -78), armF=(14, 2, -44), outN=4, outF=4, nod=-10, look=16, jaw=1, ant=5, abd=-.1, footNF=(30, 0, 25), footFF=(38, 0, -18))
    F['stab'] = [both, mix(both, idle, .35) | dict(armN=(-20, 30, -80), armF=(-10, 36, -70)), mix(both, idle, .75)]
    # she grows
    dread = pose(pos=(-9, 5, 0), lean=10, armN=(28, 84, -28), armF=(36, 78, -10), outN=40, outF=30, nod=-2, look=36, jaw=1.1, ant=6, abd=.85, wing=1.0, head=(2, 0))
    F['raise'] = [mix(idle, dread, .3) | dict(wing=.2), mix(idle, dread, .62) | dict(wing=.5), mix(idle, dread, .9) | dict(wing=.86), dread, dread | dict(beat=1.0, wing=1.05)]
    reap = pose(pos=(14, -8, 0), lean=58, armN=(-4, -26, -96), armF=(10, -6, -72), outN=2, outF=2, nod=-14, look=12, jaw=1.4, ant=6, abd=.1, wing=.55, footNF=(34, 0, 25), footFF=(42, 0, -18))
    F['final'] = [mix(dread, reap, .5) | dict(armN=(30, 30, -20), armF=(36, 34, -14), wing=.85), reap, reap, mix(reap, idle, .45) | dict(wing=.2, armN=(-20, 30, -90)), mix(reap, idle, .8) | dict(wing=.0)]
    # a prayer that nobody wants to hear
    pray = pose(pos=(-4, 1, 0), lean=12, armN=(-24, 82, -60), armF=(-16, 84, -56), outN=-8, outF=-8, nod=10, look=34, ant=-5, abd=.4, wing=.42)
    F['gather'] = [mix(idle, pray, .5), pray, pray | dict(beat=1.0, wing=.48, tilt=12)]
    scream = pose(pos=(6, 1, 0), lean=30, armN=(-12, 40, 0), armF=(10, 52, 16), outN=46, outF=34, nod=-16, look=24, jaw=1.6, ant=7, abd=.5, wing=.62)
    F['cast'] = [scream, scream | dict(beat=1.0, wing=.56), mix(scream, idle, .6) | dict(wing=.15)]
    hurt = pose(pos=(-9, 1, 0), lean=-4, armN=(-20, 40, -30), armF=(10, 60, 0), outN=30, outF=26, nod=-24, tilt=-16, look=26, jaw=1.2, eyes='shut', ant=-8, abd=-.2, wing=.18, footNF=(20, 5, 26), footFF=(25, 7, -20))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', wing=0)]
    k1 = pose(pos=(-4, -14, 0), lean=30, armN=(-50, 20, -60), armF=(-40, 30, -50), outN=20, outF=18, nod=20, tilt=14, eyes='shut', jaw=.5, ant=-10, abd=-.2, footNF=(30, 0, 30), footFF=(36, 0, -25), footNB=(-38, 0, 30), footFB=(-32, 0, -26))
    k2 = pose(pos=(0, -30, 0), lean=74, armN=(-34, 4, -24), armF=(-26, 8, -14), outN=18, outF=14, nod=8, tilt=24, look=34, head=(1, -2), eyes='shut', jaw=.3, ant=-16, abd=.12, high=1.3, footNF=(30, 0, 34), footFF=(38, 0, -28), footNB=(-36, 0, 34), footFB=(-30, 0, -28))
    F['down'] = [mix(hurt, k1, .6) | dict(eyes='shut'), k1, mix(k1, k2, .6) | dict(eyes='shut'), k2]
    return F
