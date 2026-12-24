"""Troll: fat, slow and in no hurry, for he carries his house on his back."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, hexc, lerp
from jungle import PLANT, R, fur, leaf, pose as make, sphere, calm

MATS = PLANT | {
    'hide':   (R('2a1a34', '583a5c', '8c5f7e', 'c08c9c', 'f0c8c0'), .15, -.02),
    'belly':  (R('4c3048', '885e70', 'c09290', 'e8c4a8', 'fff0d0'), .1, -.02),
    'wart':   (R('4a2440', '7c3e5c', 'b0607c', 'd88c94', 'f8c4b4'), .2),
    'scute':  (R('2a2410', '55481a', '8f7a28', 'c8b048', 'f4e694'), .5, -.02),
    'groove': (R('140f10', '231a14', '38291a', '564024', '7c6034'), .1),
    'rim':    (R('3a2c1c', '745632', 'b48c4c', 'e4c47c', 'fff2c0'), .4),
    'leafy':  (R('16301e', '2a5c30', '4c8c38', '8cba44', 'dcea80'), .2),
    'nail':   (R('4c3c34', '887058', 'c4aa80', 'f0dcac', 'fffae0'), .4),
}
W, H, OX, OY = 178, 124, 92, 12
SIZE = (W, H, OX, OY)
G = 1.10

BASE = dict(pos=(0, 0, 0), lean=9, twist=0, fat=1.0, sag=0.0, head=(0, 0), nod=0, look=24, jaw=0.0, eyes='open', body=0, tuck=0.0,
            handN=(12, 26, 27), handF=(19, 17, -23), club=-37, side=0, footN=(5, 0, 14), footF=(3, 0, -13))
COAT = sphere(40, 7)


def pose(**kw): return make(BASE, **kw)


def scutes():
    out = [(0, 0, 8.6, 8.6)]
    out += [(37, b, 7.6, 7.4) for b in range(0, 360, 60)]
    out += [(68, b, 6.2, 5.8) for b in range(15, 375, 30)]
    return out


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=10, mirror=True)
    A = lambda v: np.array(v, float) * G
    mid = A((-8, 26, 0)) + A(p['pos'])
    c.world = rot('z', p['body']); c.shift = mid - c.world @ mid       # he tips over backwards, on his shell
    k = p['tuck']; T = rot('y', p['twist']); B = T @ rot('z', -p['lean'])
    o = A((0, 14 - 9 * k, 0)) + A(p['pos'])
    at = lambda v: o + B @ A(v)
    f = p['fat']

    def leg(foot, s):
        if k > .85: return
        foot = T @ A(foot) if abs(p['twist']) > 60 else A(foot); h = at((-1, 0, 11 * s))
        if k: foot = lerp(foot, h * (1, 0, 1), k * .6)
        knee, end = ik(h, foot + A((0, 4, 0)), 9 * G, 9 * G, (.9, .3, .8 * s))
        c.tube([h, knee, end], [9.4 * G, 8.4 * G, 6.8 * G], 'hide')
        c.tube([foot + A((-3, 2.6, 0)), foot + A((5.5, 2.6, 1.2 * s))], [5.2 * G, 4.8 * G], 'hide')
        for z in (-3.6, 0, 3.6): c.blob(foot + A((9.8 - abs(z) * .3, 2.0, z + 1.4 * s)), A((2.4, 2.0, 1.9)), 'nail')

    def arm(hand, s):
        sh = at((0, 27, 15.5 * s)); hand = A(hand)
        if k: hand = lerp(hand, at((8, 16, 8 * s)), min(k * 1.3, 1))
        el, end = ik(sh, hand, 15 * G, 15 * G, (-.6, -.6, .9 * s))
        if k > .85: return el, end
        c.tube([sh, lerp(sh, el, .5), el], [8.6 * G, 7.8 * G, 6.4 * G], 'hide')
        c.tube([el, lerp(el, end, .4), end], [6.6 * G, 7.4 * G, 5.6 * G], 'hide')
        d = (end - el) / (np.linalg.norm(end - el) + 1e-6)
        a1 = np.cross(d, (0, 0, 1.)); a1 /= np.linalg.norm(a1) + 1e-6; a2 = np.cross(d, a1)
        for t in (.62, .78): c.tube([lerp(el, end, t) + (np.cos(q) * a1 + np.sin(q) * a2) * 6.9 * G for q in np.linspace(0, 2 * np.pi, 13)], [1.3 * G], 'liana')
        for t, q in ((.2, 1.0), (.4, 2.2)): c.blob(lerp(el, end, t) + (np.cos(q) * a1 + np.sin(q) * a2) * 6.4 * G, 1.9 * G, 'wart')
        return el, end + d * 3 * G

    def fist(h, s, D=None):
        if k > .85: return
        c.blob(h, A((5.8, 5.6, 5.6)), 'hide')
        D = np.eye(3) if D is None else D
        for z in (-3.2, 0, 3.2): c.blob(h + D @ A((3.6, z, 2.6 * s)), A((2.8, 1.9, 3.4)), 'hide', R=D)
        c.tube([h + D @ A((-1, 4.6, 3 * s)), h + D @ A((3.4, 5, 2 * s))], [2.2 * G, 1.7 * G], 'hide')

    leg(p['footF'], -1)
    far = arm(p['handF'], -1)[1]; fist(far, -1)

    # the shell
    Q = B @ rot('z', 8); so = at((-9.5, 20.5, 0)); sr = A((15.5, 25.5, 22.5))
    s = lambda a, b: np.array([-np.cos(a), np.sin(a) * np.cos(b), np.sin(a) * np.sin(b)])
    c.blob(so, sr * (.92, .95, .95), 'groove', R=Q)
    hexa = [(np.array([np.cos(q), 0, np.sin(q)]), 1.0, 0) for q in np.radians(np.arange(0, 360, 60))]
    for a, b, w, h in scutes():
        d = s(np.radians(a), np.radians(b)); n = d / sr; n /= np.linalg.norm(n)
        u = np.array([0, 1., 0]) if a == 0 else np.cross(np.cross(n, (-1, 0, 0)), n); u -= n * (u @ n); u /= np.linalg.norm(u) + 1e-6
        P = Q @ np.column_stack([u, n, np.cross(u, n)])
        pl = [((0, 1, 0), 2.6 * G), ((0, -1, 0), 4 * G)]
        for q in np.radians(np.arange(0, 360, 60)):
            e = np.array([np.cos(q) * w / h, 0, np.sin(q)]); e /= np.linalg.norm(e); pl += [(e, h * .93 * G), (np.array([e[0] * .62, .78, e[2] * .62]), (h * .72) * G)]
        c.hull(so + Q @ (d * sr * .95), pl, 'scute', R=P)
        if a < 60: c.hull(so + Q @ (d * sr * .95) + P @ A((0, 2.0, 0)), [((0, 1, 0), 1.5 * G), ((0, -1, 0), 4 * G)] + [(np.array([np.cos(q) * .72, .69, np.sin(q) * .72]), h * .40 * G) for q in np.radians(np.arange(30, 390, 60))], 'scute', R=P)
    for i in range(18):
        b = np.radians(i * 20 + 10); d = s(np.radians(93), b); g = so + Q @ (d * sr * (1, 1.02, 1.04) + A((1.8, 0, 0)))
        V = Q @ rot('x', np.degrees(b))
        c.blob(g, A((4.6, 3.4, 4.5)), 'rim', R=V)
    for a, b, w in ((52, 8, 5.5), (60, 40, 4.6), (44, -28, 4.0), (72, 72, 3.6), (30, 60, 3.2)):   # moss
        d = s(np.radians(a), np.radians(b)); g = so + Q @ (d * sr * 1.04); c.blob(g, A((w * .55, w * .5, w)), 'moss', R=Q)
        for j in (-1, 0, 1): c.tube([g + A((0, 0, j * w * .5)), g + A((-1.4, -4.5, j * w * .55))], [1.6, .4], 'moss', new=False)
    g = so + Q @ (s(np.radians(58), np.radians(-4)) * sr * 1.07)       # a home for others, too
    for dx, hh, w in ((-1, 6.0, 3.6), (3.5, 3.6, 2.5)):
        q = g + Q @ A((dx, 0, dx * 1.2)); c.tube([q, q + A((-.4, hh, 0))], [1.2 * G, 1.0 * G], 'cream'); c.blob(q + A((-.4, hh, 0)), A((w, w * .72, w)), 'cap')

    # legs' owner: more belly than anything else
    c.blob(at((-1, 3, 0)), A((13, 9, 14)), 'hide', R=B)
    c.blob(at((1, 24, 0)), A((13.5, 13, 17.5)), 'hide', R=B)
    c.blob(at((4.5, 9.5 - p['sag'], 0)), A((16.5 * f, 14.5 / f ** .5, 18 * f ** .5)), 'belly', R=B)
    if k < .85: c.blob(at((5.5 + 16.0 * f, 7 - p['sag'], 0)), A((1.2, 1.9, 1.7)), 'wart', R=B)
    for z in (-6.5, 6.5): c.blob(at((8.6, 23.5, z)), A((6, 5.6, 7.4)), 'hide', R=B)
    c.tube([at((-3, -1.5, 13)), at((7, -3.5, 13)), at((14 * f, -3.0, 5)), at((14 * f, -3.0, -5)), at((7, -3.5, -13))], [2.2 * G], 'liana')
    for x, z, ln, w in ((15, 1, 11, 4.6), (12.5, 8, 10, 4.4), (12.5, -7, 10, 4.4), (5, 13.5, 9, 4.2), (-2, 14, 8, 4.0)):
        if k > .5: break
        r = at((x * (f if x > 9 else 1), -3.0, z)); n = np.array([x * .5, 0, z]); n /= np.linalg.norm(n)
        c.new(); sd = np.cross(n, (0, 1, 0))
        for i in range(5):
            t = i / 4; c.blob(r + n * (1.8 * G) + np.array([0, -ln * t * G, 0]), (sd * 0 + A((w * (.7 + .5 * t - 1.05 * t * t) + .3, 1.9, w * (.7 + .5 * t - 1.05 * t * t) + .3))) * (.8, 1, .8), 'leafy', new=False)

    # the head hangs in front, there is no neck
    if k < .85:
        hc = at((11.5 - 13 * k, 34 - 8 * k, 0)) + A((p['head'][0], p['head'][1], 0)); D = T @ rot('y', -p['look']) @ rot('z', -p['nod'])
        h = lambda v: hc + D @ A(v)
        j = p['jaw']
        for z in (-1, 1):     # ears like leaves
            E = h((-2.5, 2, 7.5 * z)); tip = h((-7, 7 - 3 * j, 19 * z)); c.new()
            c.tube([E, lerp(E, tip, .4) + A((0, -.6, 0)), tip], [3.0 * G, 3.8 * G, .5], 'hide', new=False)
            c.tube([lerp(E, tip, .15) + c.toward(2.4), lerp(E, tip, .7) + c.toward(2.0)], [1.7 * G, .6], 'wart')
        c.blob(h((-1, 2, 0)), A((9, 9, 9)), 'hide', R=D)
        if j > .15: c.blob(h((5.6, -4.8 - 1.2 * j, 0)), A((5.4, 3 + 2 * j, 6.4)), 'gum', R=D)
        c.blob(h((3.8, -6.2 - 4 * j, 0)), A((7.6, 4.6, 8.6)), 'hide', R=D @ rot('z', -12 * j))
        c.tube([h((10.4, -4.8 - 4 * j, -5.2)), h((11.4, -4.4 - 4 * j, 0)), h((10.4, -4.8 - 4 * j, 5.2))], [1.9 * G, 2.0 * G, 1.9 * G], 'wart')
        for z in (-1, 1): c.tube(bezier([h((10.0, -5.0 - 4 * j, 4.8 * z)), h((12.4, -2.0 - 4 * j, 5.6 * z)), h((11.6, 2.4 - 4 * j, 6.4 * z))], 5), [2.2 * G, 1.7 * G, .4], 'nail')
        c.blob(h((5.6, .4, 0)), A((4.8, 4.6, 7.4)), 'hide', R=D)
        c.new()
        for z in np.linspace(-6, 6, 7): c.blob(h((8.0 - .1 * z * z * .8, 5.0 + (.12 * abs(z) - .4) * (p['eyes'] == 'fierce'), z)), A((2.6, 2.0, 2.0)), 'hide', new=False)
        c.blob(h((11.4, -.6, 0)), A((4.8, 3.9, 4.2)), 'wart', R=D @ rot('z', -20))
        for z in (-1, 1): c.blob(h((11.6, -1.8, 3.4 * z)), A((2.5, 2.1, 2.0)), 'wart', R=D)
        for i, (x, z, ln) in enumerate(((1.5, -4, 6), (3, 0, 5), (1.5, 4, 6), (-3, -6, 8), (-3, 6, 8), (-5, 0, 8), (-1, 2, 7), (-1, -2, 7))):   # moss for hair
            r = h((x, 9.4 - .06 * (x * x + z * z), z)); c.tube([r, r + D @ A((x * .3 - .6, 2.4, z * .25)), r + D @ A((x * .45 - 3.0, 2.0 - ln * .7, z * .7))], [2.8, 2.4, .6], 'moss', new=i == 0)
        ink = hexc('1c0c18')
        for z in (3.9, -3.7):
            e = h((9.0, 2.4, z))
            if p['eyes'] == 'shut': c.dot(e, 3, 1, ink)
            else: c.dot(e, 3, 3, ink); c.dot(e, 2, 2, hexc('fff070')); c.dot(e, 1, 1, ink, dx=-1 + (p['eyes'] == 'fierce') * 0)

    if k >= .85 and p['pos'][1] < 1:      # his toes stick out
        for x, z in ((13, 10), (-2, 20)):
            c.blob(A((x, 3, z)), A((6, 3.6, 5)), 'hide')
            for j in (-3, 0, 3): c.blob(A((x + 5 - .3 * abs(j), 2.0, z + 1.5 + j)), A((1.9, 1.7, 1.6)), 'nail')
    leg(p['footN'], 1)
    near = arm(p['handN'], 1)[1]
    # the club: a root that was still growing
    a = p['club']; D = rot('y', -p['side']) @ rot('z', a); l = lambda v: near + D @ A(v)
    tip = l((36, 0, 0))
    if k < .6:
        c.tube([l((-7, 0, 0)), l((8, .6, 0)), l((20, -.4, 0)), l((30, 0, 0)), l((36, .5, 0))], [2.6 * G, 2.6 * G, 4.4 * G, 6.6 * G, 5.6 * G], 'wood')
        c.blob(l((-7.5, 0, 0)), 3.4 * G, 'wood')
        for x, q, ln in ((27, 60, 5), (32, -70, 5), (24, 200, 4.6), (33, 130, 4.6), (20, -20, 3.4)):
            n = np.array([.35, np.cos(np.radians(q)), np.sin(np.radians(q))]); c.tube([l((x, 0, 0) + n * 3), l((x, 0, 0) + n * (5.5 + ln))], [2.5 * G, 1.0 * G], 'wood')
        for x, q in ((36.5, 0), (23, 100)):
            n = np.array([.2, np.cos(np.radians(q)), np.sin(np.radians(q))]); c.blob(l((x, 0, 0) + n * 5.4), A((3.4, 2.0, 3.0)), 'moss', R=D)
        c.tube([l((12 + 1.1 * t, 3.6 * np.cos(t * 1.6), 3.6 * np.sin(t * 1.6))) for t in np.linspace(0, 6, 22)], [1.0 * G], 'liana')
        fist(near, 1, D)
    c.cut(H - OY + 5)
    img, twin = c.finish(MATS, front=-1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - OX, s[1] - (H - OY)))(c.project(v))]
    return img, calm(twin), dict(hilt=ax(near) if k < .6 else ax(so), tip=ax(tip) if k < .6 else ax(so), off=ax(so))


def frames():
    F = {}
    F['idle'] = []
    for i in range(6):       # all of it breathes, and scratches with the free hand
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(fat=1 + .028 * s, sag=-.5 * s, lean=9 - 1.2 * s, head=(0, .7 * k), nod=2 * k, handN=(12, 26 + .5 * s, 27), club=-37 + .6 * s, handF=(20 + 1.0 * k, 17 + 1.6 * s, -23)))
    idle = F['idle'][0]
    go = lambda b, ts=(.4, .8, 1), **kw: [mix(idle, b, t) | kw for t in ts]
    back = pose(pos=(-5, 0, 0), lean=-7, twist=-20, handN=(-14, 44, 29), handF=(25, 22, -21), club=128, side=-10, eyes='fierce', nod=8, footN=(1, 0, 15), footF=(4, 0, -13), sag=-1)
    F['wind'] = go(back)
    chop = pose(pos=(8, -1, 0), lean=24, twist=26, handN=(36, 24, 10), handF=(4, 22, -26), club=-20, side=12, eyes='fierce', jaw=.8, footN=(0, 0, 15), footF=(18, 0, -12), sag=1.5, nod=-6)
    F['slash'] = [chop, chop | dict(club=-24, sag=2), mix(chop, idle, .4) | dict(eyes='fierce'), mix(chop, idle, .75)]
    # his belly is a weapon, too
    suck = pose(pos=(-7, 0, 0), lean=20, fat=.84, sag=-4, head=(0, 1), handN=(-6, 25, 30), handF=(4, 20, -26), club=-150, eyes='fierce', nod=2)
    F['draw'] = go(suck)
    bump = pose(pos=(15, 4, 0), lean=-20, fat=1.2, sag=.5, handN=(-8, 34, 33), handF=(6, 40, -31), club=160, eyes='shut', jaw=.5, nod=-14, footN=(12, 3, 15), footF=(17, 6, -13))
    F['stab'] = [bump, bump | dict(fat=1.12, sag=1), mix(bump, idle, .4), mix(bump, idle, .75)]
    # both hands on the club
    high = pose(pos=(-4, 2, 0), lean=-14, handN=(-2, 62, 14), handF=(3, 60, -8), club=118, side=8, eyes='fierce', jaw=.9, fat=1.05, sag=-2, nod=-6, footN=(3, 0, 16), footF=(5, 0, -15))
    F['raise'] = go(high, (.3, .62, .86, 1))
    slam = pose(pos=(12, -3, 0), lean=34, handN=(35, 19, 10), handF=(38, 20, -4), club=-14, side=6, eyes='fierce', jaw=.4, fat=1.05, sag=3, nod=6, footN=(6, 0, 17), footF=(17, 0, -14))
    F['final'] = [mix(high, slam, .5) | dict(club=62, handN=(30, 52, 14), handF=(33, 50, -6), eyes='fierce'), slam, slam | dict(sag=1), mix(slam, idle, .4) | dict(eyes='fierce'), mix(slam, idle, .75)]
    # nobody at home
    turn = pose(pos=(0, 0, 0), twist=70, lean=16, tuck=.35, handN=(4, 24, 26), handF=(12, 14, -20), club=-150, eyes='shut', nod=14)
    shut = pose(pos=(0, 0, 0), twist=142, lean=10, tuck=1, handN=(4, 14, 18), handF=(8, 14, -14), club=-90, eyes='shut')
    F['gather'] = [mix(idle, turn, .5), turn, shut | dict(tuck=.9, twist=122, pos=(0, 2, 0)), shut]
    F['cast'] = [shut | dict(pos=(0, 2.5, 0), lean=4), shut, shut, shut, turn, mix(turn, idle, .6)]
    hurt = pose(pos=(-7, 1, 0), lean=-18, fat=.96, sag=-2, handN=(6, 34, 32), handF=(18, 36, -28), club=40, eyes='shut', jaw=.9, nod=-16, footN=(6, 3, 15), footF=(8, 6, -14))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    d1 = pose(pos=(-7, 1, 0), body=34, lean=-6, sag=-2, handN=(10, 42, 32), handF=(20, 42, -30), club=70, eyes='shut', jaw=1, footN=(14, 7, 15), footF=(16, 10, -14))
    d2 = pose(pos=(-4, -7, 0), body=74, lean=0, sag=-1.5, fat=1.05, handN=(6, 34, 36), handF=(10, 42, -32), club=104, eyes='shut', jaw=.7, nod=-10, footN=(17, 6, 17), footF=(18, 9, -15))
    F['down'] = [hurt, d1, d2, d2 | dict(body=68)]
    return F
