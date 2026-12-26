"""The body of the masked champion and the moves that both of them were trained in: art/another.py wears it, art/hero.py and art/partner.py move like it."""
import copy
import numpy as np
from raster import Canvas, bezier, ik, rot, hexc, lerp

R = lambda *c: [hexc(x) for x in c]
MATS = {
    'skin':  (R('7a3f3c', 'b56a50', 'e09a6c', 'f6c796', 'ffe9c4'), .2, .16),
    'hair':  (R('3a1c2c', '66303a', '9a4a38', 'cf7a3e', 'f7b75c'), .4),
    'scarf': (R('56102c', '8c1a34', 'c62c38', 'ec5240', 'ff9660'), .2),
    'coat':  (R('161c40', '243666', '34568f', '4f84ba', '94c8e2'), .2),
    'trim':  (R('6a3a24', 'a4682c', 'dca03c', 'f8d468', 'fff4b8'), .5),
    'pants': (R('4a3a48', '7c6460', 'b0967e', 'dcc8a0', 'fbf0cc'), .1),
    'boot':  (R('2a1828', '4c2a30', '774436', 'a86a44', 'dca266'), .3),
    'steel': (R('38405e', '64789a', '9cb4c8', 'd6e8ec', 'ffffff'), .6),
    'grip':  (R('241420', '40242c', '623a34', '8c5a44', 'b88058'), .1),
}
W, H, OX, OY = 136, 96, 58, 10

BASE = dict(
    pelvis=(0, 19.5, 0), lean=8, twist=0, head=(0, 0), nod=0, bob=0,
    handR=(6, 19.5, 9.5), blade=(0, -24, 0), handL=(7, 25, -8),      # blade: yaw towards viewer, elevation, roll
    footR=(-7, 0, 4.5), footL=(7, 0, -4), toeR=0, toeL=0,
    wind=0.0, flare=0.0, eyes='open', body=0, body_y=0, elbowR=(-1, -.6, .4), elbowL=(-1, -.6, -.4),
    kneel=0,
)


def pose(**kw):
    p = copy.deepcopy(BASE); p.update(kw); return p


def mix(a, b, t):
    out = {}
    for k in a:
        if isinstance(a[k], str): out[k] = a[k] if t < .5 else b[k]
        elif isinstance(a[k], tuple): out[k] = tuple(lerp(np.array(a[k], float), np.array(b[k], float), t))
        else: out[k] = lerp(a[k], b[k], t)
    return out


def scarf_tails(c, p, s0):
    """The ends of the scarf behind the hero, blown to the back."""
    w = p['wind']
    for i, (ln, dr, zz, ph) in enumerate(((27, -3.5, 1.5, 0), (19, -13, -3, 1.7))):
        pts = []
        for t in np.linspace(0, 1, 12):
            wave = np.sin(ph + w * 2 * np.pi - t * 5.2) * 2.7 * t
            pts.append(s0 + np.array([-ln * t, dr * t * t + wave + 1.5 * np.sin(t * 3.1), zz * t]))
        c.tube(pts, [2.0, 2.6, 3.0, 3.0, 2.4, 1.0], 'scarf')


def scarf_wrap(c, neck, T):
    c.blob(neck + T @ np.array([.3, .4, 0]), (6.2, 2.7, 6.4), 'scarf', R=T)
    c.blob(neck + T @ np.array([1.0, 2.4, 0]), (5.2, 2.1, 5.4), 'scarf', R=T)


def head(c, p, neck):
    Hd = rot('z', -p['lean'] * .35 - p['nod'])
    hc = neck + np.array([p['head'][0] + 1.0, 9.6 + p['head'][1], 0])
    h = lambda v: hc + Hd @ np.array(v, float)
    c.blob(hc, (8.0, 7.6, 7.6), 'skin', R=Hd)
    c.blob(h((1.8, -3.2, 0)), (5.8, 4.4, 5.8), 'skin', R=Hd, new=False)
    c.blob(h((-1.6, -.6, 7.2)), (1.7, 2.3, 1.2), 'skin', R=Hd)        # ear
    c.blob(h((-2.4, 2.6, 0)), (8.4, 7.6, 8.6), 'hair', R=Hd)
    c.blob(h((-4.4, -1.6, 0)), (5.6, 6.0, 7.4), 'hair', R=Hd, new=False)
    spikes = [  # start, direction, length, thickness
        ((3.5, 7.8, 3.5), (1, -.45, .45), 6.8, 2.9), ((4.5, 7.6, -1), (1, -.45, -.1), 6.5, 2.8),
        ((1.0, 7.2, 6), (.35, -1, .45), 6.2, 2.7), ((2.5, 9, 1), (.75, .55, .2), 6.5, 3.0),
        ((-2, 9.5, 2), (.1, 1, .2), 6, 3.2), ((-5.5, 8, 1), (-.8, .75, .1), 7.5, 3.4),
        ((-8, 4, 2), (-1, .28, .1), 7.5, 3.4), ((-8, 0, 2.5), (-1, -.25, .1), 7, 3.3),
        ((-6.5, -4, 3), (-.8, -.7, .15), 6, 3.0), ((-1.8, 2.5, 8), (-.15, -1, .15), 7, 2.4),
    ]
    for s, d, ln, th in spikes:
        d = np.array(d, float); d /= np.linalg.norm(d)
        s = np.array(s, float)
        c.tube([h(s), h(s + d * ln * .55 + np.array([0, .5, 0])), h(s + d * ln)], [th, th * .75, .5], 'hair')

    ink, white = hexc('241430'), hexc('ffffff')
    e1, e2 = h((7.0, -.6, 3.4)), h((7.4, -.6, -2.6))
    if p['eyes'] == 'open':
        c.dot(e1, 2, 4, ink); c.dot(e1, 1, 1, white, dx=0, dy=-1)
        c.dot(e2, 2, 4, ink); c.dot(e2, 1, 1, white, dx=0, dy=-1)
    elif p['eyes'] == 'fierce':
        for e, s in ((e1, 1), (e2, -1)):
            c.dot(e, 2, 3, ink, dy=1); c.dot(e, 1, 1, white, dy=0)
            c.dot(e, 3, 1, hexc('66303a'), dy=-2)
    else:
        for e in (e1, e2): c.dot(e, 3, 1, ink, dy=1)


def draw(p, mats=MATS, tails=scarf_tails, wrap=scarf_wrap, head=head, left=False):
    """Another wears the same coat and knows the same moves, so art/another.py brings its own tails, wrap and head.
    left: looks to the left, with the sun still on the right."""
    ox = W - OX if left else OX
    c = Canvas(W, H, ox, OY, yaw=30, pitch=8, mirror=left)
    if p['body']:
        c.world = rot('z', p['body']); c.shift = np.array([0, p['body_y'], 0.])
    pel = np.array(p['pelvis'], float)
    T = rot('z', -p['lean'])                      # torso, leaning forward
    Tw = T @ rot('y', p['twist'])
    at = lambda v: pel + Tw @ np.array(v, float)  # torso coordinates
    b = p['bob']

    # legs
    for foot, side, toe in ((p['footL'], -1, p['toeL']), (p['footR'], 1, p['toeR'])):
        f = np.array(foot, float); F = rot('z', toe)
        hip = pel + np.array([0, -.5, 3.3 * side])
        ankle = f + F @ np.array([-.8, 3.6, 0])
        knee, ankle = ik(hip, ankle, 9, 9, (1, .15, .12 * side))
        c.tube([hip, knee, lerp(knee, ankle, .5)], [4.1, 3.3, 2.9], 'pants')
        c.tube([lerp(knee, ankle, .28), ankle], [3.7, 3.1], 'boot')
        base = ankle - F @ np.array([-.8, 3.6, 0])
        c.tube([base + F @ np.array([-1.4, 2.3, 0]), base + F @ np.array([3.8, 1.9, 0])], [2.5, 2.1], 'boot', new=False)
        c.tube([lerp(knee, ankle, .26), lerp(knee, ankle, .34)], [4.1, 4.1], 'grip')

    # coat skirt, open in front
    fl = p['flare']
    for k in np.linspace(0, 1, 9):
        r = lerp(4.9, 7.4 + 1.6 * fl, k)
        cc = pel + np.array([-1.0 * k - 2.6 * k * fl, 2.0 - 9.0 * k + 1.2 * k * fl, 0])
        c.blob(cc, (r, 1.7, r * .92), 'trim' if k == 1 else 'coat', new=k in (0, 1))
    c.poly([pel + np.array(v) for v in ((5.2, 1, 1.4), (8.6, -8.6, 4.2), (8.9, -8.6, -1.4), (5.4, 1, -.6))], 'pants', normal=(.2, -.2, .3))

    # torso
    c.tube([at((0, 1.5, 0)), at((.2, 7, 0)), at((.4, 11.5 + b, 0))], [4.9, 5.4, 5.3], 'coat')
    c.blob(at((.2, 12.5 + b, 0)), (4.6, 3.6, 6.7), 'coat', R=Tw, new=False)
    c.blob(at((0, 2.4, 0)), (5.5, 1.5, 5.6), 'grip', R=Tw)
    c.blob(at((5.2, 2.4, 1.2)), (1.1, 1.6, 1.5), 'trim', R=Tw)
    c.tube([at((5.0, 4.6, 1.5)), at((5.6, 8, 1.7)), at((5.0, 11 + b, 1.9))], [.75, .75, .75], 'trim')

    neck = at((.8, 16 + b, 0))
    tails(c, p, at((-3.4, 15 + b, 2.4)))

    # arms: far arm first
    def arm(sh, hand, bend, near):
        hand = np.array(hand, float) + np.array([0, b * .6, 0])
        el, hand = ik(sh, hand, 7.6, 7.6, bend)
        if near and p.get('armless'): return hand
        c.tube([sh, el, lerp(el, hand, .35)], [3.4, 2.8, 2.8], 'coat')
        c.tube([lerp(el, hand, .3), lerp(el, hand, .5)], [3.3, 3.3], 'trim')
        c.tube([lerp(el, hand, .45), lerp(el, hand, .92)], [2.7, 2.4], 'boot')
        c.blob(hand, 2.7, 'skin' if not near else 'boot', new=True)
        return hand
    arm(at((.2, 13.2 + b, -6.2)), p['handL'], p['elbowL'], False)
    hr = arm(at((0, 13.2 + b, 6.2)), p['handR'], p['elbowR'], True)
    c.blob(at((-.2, 14.4 + b, 7.0)), (3.9, 3.1, 3.4), 'steel', R=Tw)   # pauldron
    c.blob(at((-.2, 13.0 + b, 7.3)), (4.2, 1.5, 3.5), 'trim', R=Tw)

    # blade
    yaw, el, roll = p['blade']
    B = rot('z', el) @ rot('y', -yaw * .4) @ rot('x', roll)
    q = lambda v: hr + B @ np.array(v, float)
    if not p.get('unarmed'):
        c.tube([q((-4.5, 0, 0)), q((2.2, 0, 0))], [1.2, 1.2], 'grip')
        c.blob(q((-5.2, 0, 0)), 1.6, 'trim')
        c.tube([q((2.6, 4.4, 0)), q((3.4, 0, 0)), q((2.6, -4.4, 0))], [1.2, 1.7, 1.2], 'trim')
        prof = [(4, 2.0), (10, 2.7), (18, 3.6), (24, 3.1), (31, 0)]
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]):
            c.poly([q((x0, 0, .5)), q((x1, 0, .5)), q((x1, r1, 0)), q((x0, r0, 0))], 'steel', normal=np.array([.35, .75, .5]), new=False)
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]):
            c.poly([q((x0, 0, .5)), q((x1, 0, .5)), q((x1, -r1, 0)), q((x0, -r0, 0))], 'steel', normal=np.array([.1, .1, .9]), new=False)

    wrap(c, neck, T)
    head(c, p, neck)
    img, twin = c.finish(mats, front=-1 if left else 1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - ox, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(q((4, 0, 0))), tip=ax(q((31, 0, 0))), off=ax(hr if False else np.array(p['handL'])))


def frames():
    F = {}
    idle = pose()
    F['idle'] = []
    for i in range(6):
        t = i / 6; s = np.sin(2 * np.pi * t)
        F['idle'].append(mix(idle, idle, 0) | dict(wind=t, bob=.7 * s, handR=(6, 19.5 + .7 * s, 9.5), handL=(7, 25 + .6 * s, -8), eyes='open'))

    def swing(a, b, t, out=0, lift=0):
        """In-between with the hand on a curve, so that the blade keeps clear of face and ground."""
        p = mix(a, b, t); k = np.sin(np.pi * t); p['handR'] = p['handR'] + np.array([out * k, lift * k, 0]); return p

    back = pose(pelvis=(-3, 17, 0), lean=-4, twist=-38, handR=(-9, 31, 9), blade=(0, -202, 0), handL=(10, 30, -6),
                footR=(-11, 0, 5), footL=(8, 0, -4), eyes='fierce', wind=.2, elbowR=(-.3, .6, 1), elbowL=(0, -1, -.4))
    F['wind'] = [swing(idle, back, t, -3, 9) | dict(wind=.1 + t * .8) for t in (.35, .65, .85, 1)]
    cut0 = pose(pelvis=(5, 17, 0), lean=20, twist=10, handR=(14, 42, 8), blade=(0, 78, 0), handL=(-5, 25, -9),
                footR=(-13, 0, 4), footL=(13, 0, -4), toeR=-20, eyes='fierce', flare=.6, wind=.3)
    cut1 = pose(pelvis=(7, 15.5, 0), lean=28, twist=34, handR=(19, 22, 5), blade=(0, -22, 0), handL=(-7, 26, -9),
                footR=(-15, 0, 4), footL=(15, 0, -4), toeR=-32, eyes='fierce', flare=1, wind=.5, elbowR=(-.2, .5, 1))
    F['slash'] = [cut0, cut1, mix(cut1, idle, .3) | dict(eyes='fierce'), mix(cut1, idle, .7)]

    draw_ = pose(pelvis=(-3, 16.5, 0), lean=6, twist=-34, handR=(-9, 24, 9), blade=(0, 6, 0), handL=(12, 27, -5),
                 footR=(-11, 0, 5), footL=(8, 0, -4), eyes='fierce', elbowR=(-1, .2, .6))
    F['draw'] = [mix(idle, draw_, t) | dict(wind=.1 + t * .8) for t in (.35, .65, .85, 1)]
    st = pose(pelvis=(8, 15, 0), lean=26, twist=38, handR=(22, 27.5, 5), blade=(0, 2, 0), handL=(-8, 28, -9),
              footR=(-16, 0, 4), footL=(16, 0, -4), toeR=-35, eyes='fierce', flare=1.1, wind=.6, elbowR=(0, -1, .5))
    F['stab'] = [st, st | dict(wind=.75), mix(st, idle, .35) | dict(eyes='fierce'), mix(st, idle, .7)]

    high = pose(pelvis=(-2, 20.5, 0), lean=-10, twist=-14, handR=(-2, 49, 7), blade=(0, 122, 0), handL=(-1, 47, 2),
                footR=(-9, 0, 5), footL=(8, 0, -4), toeR=-15, eyes='fierce', elbowR=(.8, .3, 1), elbowL=(1, 0, -1), head=(1, -.5))
    F['raise'] = [swing(idle, high, t, 11, -2) | dict(wind=.1 + t * .9) for t in (.35, .65, .85, 1)]
    fin0 = pose(pelvis=(7, 24, 0), lean=24, twist=8, handR=(16, 40, 7), blade=(0, 62, 0), handL=(12, 38, -2),
                footR=(-9, 6, 4), footL=(12, 9, -4), toeR=-40, toeL=-10, eyes='fierce', flare=1.3, wind=.2)
    fin1 = pose(pelvis=(8, 13, 0), lean=36, twist=20, handR=(20, 14, 6), blade=(0, -20, 0), handL=(17, 16, -3),
                footR=(-16, 0, 5), footL=(15, 0, -4), toeR=-35, eyes='fierce', flare=1.6, wind=.45, nod=-8)
    F['final'] = [fin0, fin1, fin1 | dict(wind=.7, flare=1), mix(fin1, idle, .4) | dict(eyes='fierce'), mix(fin1, idle, .75)]

    gather = pose(pelvis=(-2, 17.5, 0), lean=2, twist=30, handR=(-8, 18, 8), blade=(0, -152, 0), handL=(8, 37, -4),
                  footR=(-10, 0, 5), footL=(8, 0, -4), eyes='fierce', elbowL=(.3, -1, -.5))
    F['gather'] = [swing(idle, gather, t, -3, 12) | dict(wind=.1 + t * .8) for t in (.35, .65, .85, 1)]
    cast = pose(pelvis=(5, 17, 0), lean=16, twist=-42, handR=(-9, 20, 8), blade=(0, -160, 0), handL=(27, 35, 0),
                footR=(-12, 0, 4), footL=(11, 0, -4), toeR=-20, eyes='fierce', flare=.9, wind=.4, elbowL=(0, -1, 0))
    F['cast'] = [cast, cast | dict(wind=.6), swing(cast, idle, .5, -2, 10)]

    k1 = pose(pelvis=(8, 20.5, 0), lean=-26, twist=-10, handR=(-8, 26, 9), blade=(0, -160, 0), handL=(3, 34, -9),
              footL=(3, 0, -3), footR=(29, 27, 3), toeR=58, eyes='fierce', flare=1.2, wind=.35, nod=-14)
    F['kick'] = [k1, k1 | dict(wind=.5), swing(k1, idle, .6, -2, 8)]

    hurt = pose(pelvis=(-5, 17.5, 0), lean=-22, twist=-12, handR=(6, 19, 11), blade=(0, 14, 0), handL=(6, 31, -8),
                footR=(-9, 0, 5), footL=(7, 0, -4), toeL=16, eyes='shut', nod=-16, head=(1.5, -1), flare=.5, wind=.55)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]

    kneel = pose(pelvis=(-3, 10, 0), lean=24, twist=6, handR=(14, 28, 5), blade=(0, -82, 0), handL=(13, 29, 1),
                 footR=(-13, 1, 4.5), footL=(8, 0, -4), toeR=-50, eyes='shut', nod=26, head=(2.5, -2.5), wind=.3)
    F['down'] = [mix(hurt, kneel, .5) | dict(eyes='shut'), kneel, kneel | dict(wind=.65, bob=-.5)]
    return F
