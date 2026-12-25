"""Polisher: a boiler on short legs that keeps every wheel in the tower shining, and hates fingerprints."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, slab, hexc, lerp
from clock import GLOW, METAL, R, axes, disc, drum, gear, pose as make, sheet

MATS = METAL | {
    'shell':   (R('102c38', '1c5058', '2e8480', '66c0a4', 'd0f8d8'), .7),
    'bristle': (R('5c3440', 'a06050', 'dc9c68', 'f8d494', 'fff4d0'), .1),
    'wood':    (R('30181c', '603028', 'a05c34', 'd89a54', 'f8d08c'), .3),
    'oil':     (R('1c1030', '3a1c50', '7c3c88', 'c078b8', 'f8d0e8'), .9),
    'cloth':   (R('5c2038', '983048', 'd85458', 'f89078', 'ffd0b0'), .1),
}
W, H, OX, OY = 160, 120, 78, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, squash=1.0, handN=(20, 24, 20), handF=(20, 34, -19), brush=(-20, 0.0), can=0.0, turn=0.0, lid=0.0,
            footN=(0, 0, 11), footF=(3, 0, -10), eyes='open', steam=0.0, drop=0.0, body=0, shine=0.0, look=0.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=33, pitch=10, mirror=True)
    c.world = rot('z', p['body']) * 1.06; c.stretched = True
    if p['body']: c.shift = np.array([.12, .16, 0]) * abs(p['body'])
    q = p['squash']; B = rot('z', -p['lean'])
    o = np.array([0, 10, 0]) + np.array(p['pos'], float)
    at = lambda v: o + B @ (np.array(v, float) * (1, q, 1))

    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); hip = at((0, 5, 10 * s))
        c.tube([hip, foot + (0, 4, 0)], [4.4, 3.6], 'black')
        c.hull(foot + (2, 2.6, 0), slab(7.6, 2.7, 5.8, 1.8), 'brass')

    def arm(hand, s):
        sh = at((0, 31, 19 * s)); hand = o + B @ (np.array(hand, float) - (0, 10, 0))
        el, hand = ik(sh, hand, 13, 14, (-.4, -.9, .5 * s))
        c.blob(sh, (5.4, 5.4, 4.6), 'brass')
        pts = bezier([sh, el, hand], 9)             # a hose with rings
        c.tube(pts, [2.8], 'black')
        for a in pts[1:-1]: c.blob(a, 3.4, 'steel')
        c.blob(hand, 4.8, 'copper')
        return hand

    # the far hand holds the oil can
    far = arm(p['handF'], -1); D = rot('z', -p['can']); g = lambda v: far + D @ np.array(v, float)
    c.hull(g((3, 1, 0)), drum(5.4, 6.4, 14), 'cloth', R=D)
    c.hull(g((3, 8.4, 0)), drum(2.2, 6.4, 14, 2.4), 'brass', R=D)
    c.tube([g((3, 10, 0)), g((7, 14, 0)), g((17, 18, 0))], [1.9, 1.4, .8], 'brass')
    if p['drop'] > 0:
        for i in range(3):
            t = p['drop'] + i * .8; c.blob(g((17, 18, 0)) + np.array([2.6 * t, -3.0 * t * t * .6, 0]), 2.0 - .3 * i, 'oil')

    # the boiler
    c.blob(at((0, 20, 0)), (20.5, 20 * q, 20.5), 'shell', R=B)
    c.blob(at((0, 6, 0)), (15.6, 4.2, 15.6), 'black', R=B)
    c.hull(at((0, 21, 0)), drum(1.9, 21.6, 22), 'brass', R=B)
    for a in range(-90, 130, 22): c.dot(at(rot('y', -a) @ np.array([22.4, 21, 0])), 1, 1, hexc('7c4628'))
    # a window with a wheel behind it, where others have a belly
    F = B @ rot('y', -26)
    f = lambda y, d=0.: at((0, y, 0)) + F @ np.array([d, 0, 0])
    c.hull(f(10.8, 17.2), disc(2.2, 7.6, 16), 'brass', R=F); c.hull(f(10.8, 18.2), disc(2.2, 5.8, 16), 'black', R=F)
    gear(c, f(10.8, 20.8), F, 3.6, 7, p['turn'], half=.7)

    # the lid is his hat, a round brush on top his hair
    L = B @ rot('z', 26 * p['lid']); u = at((0, 36, 0)) + np.array([-3, 5, 0]) * p['lid']; l = lambda v: u + L @ np.array(v, float)
    if p['lid'] > .2: c.blob(at((0, 35, 0)), (11.4, 3.0, 11.4), 'moon', R=B)
    c.hull(l((0, 1.5, 0)), drum(1.8, 14.2, 20), 'brass', R=L)
    c.blob(l((0, 3, 0)), (11.8, 6.0, 11.8), 'shell', R=L)
    for i in range(9):                                           # a crest of bristles
        a = -60 + 15 * i; d = np.array([np.sin(np.radians(a)), np.cos(np.radians(a)), 0])
        c.tube([l((0, 2, 0) + d * 5), l((0, 2, 0) + d * (13.5 + (i % 2)))], [1.9, 1.5], 'cloth', new=i % 3 == 0)
    if p['steam'] > 0:
        for i, (x, y, r) in enumerate(((-6, 12, 4), (3, 16, 5), (-3, 23, 6), (8, 25, 4))):
            c.blob(u + np.array([x - 5 * p['steam'], y * p['steam'] + 2, 4]), r * min(p['steam'], 1.2), 'enamel')

    # one eye is a lens, the other squints; below them a mustache that is also a brush
    for z, r in ((8.6, 6.0), (-6.8, 4.6)):
        E = F @ rot('y', -1.9 * z); e = lambda d, y=28.5: at((0, y, 0)) + E @ np.array([d, 0, 0])
        c.hull(e(17.6), disc(3.0, r, 16), 'brass', R=E)
        if p['eyes'] == 'shut': c.hull(e(18.6), disc(3, r - 1.4, 14), 'copper', R=E); c.dot(e(21.6), 5, 1, hexc('341828'))
        else:
            c.hull(e(18.6), disc(3.0, r - 1.5, 14), 'lamp', R=E)
            c.dot(e(21.8, 28.5 + p['look']), 2, 3 if r > 5 else 2, hexc('3c2028'))
            if p['eyes'] == 'fierce': c.hull(e(20.4, 28.5 + r - .6), slab(2.4, 1.7, r + 1, .8), 'black', R=E @ rot('x', -16 if z > 0 else 16))
    m = lambda z, y, d=20.8: at((0, y, 0)) + F @ rot('y', -2.7 * z) @ np.array([d, 0, 0])
    for s in (-1, 1): c.tube([m(0, 21.8, 21.8), m(3.6 * s, 21.6), m(8.4 * s, 20.6), m(11 * s, 23.0)], [2.2, 2.9, 2.1, .8], 'bristle')

    # the near hand holds the polishing brush: a wheel of bristles on a stick
    near = arm(p['handN'], 1); a, spin = p['brush']; D = rot('z', a); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-6, 0, 0)), g((15, 0, 0))], [2.0, 2.0], 'wood')
    hub = g((21, 0, 1)); Z = D @ rot('y', -62)
    c.hull(hub, disc(2.8, 9.4, 18), 'bristle', R=Z)
    for i in range(9):
        X = Z @ rot('x', spin + 40 * i); c.hull(hub + X @ np.array([0, 9, 0]), slab(2.6, 2.6, 1.7, .6), 'bristle', R=X, new=False)
    c.hull(hub + Z @ np.array([2.2, 0, 0]), disc(1.6, 4.6, 12), 'copper', R=Z); c.blob(hub + Z @ np.array([4, 0, 0]), 1.8, 'brass')
    if p['shine'] > 0:
        for y, z, r in ((30, 14, 5), (14, 17, 4), (36, 2, 4)):
            m0 = at((8, y, z)) + c.toward(9); r = r * p['shine']
            for d in ((r, 0), (0, r)):
                X = np.linalg.inv(c.V @ c.world) @ np.array([*d, 0.]); c.tube([m0 - X * 1.3, m0, m0 + X * 1.3], [.3, 1.1, .3], 'moon')
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=GLOW)
    ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(hub), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(squash=1 + .025 * s, brush=(-12 + 3 * k, 20 * i), turn=8.6 * i, handN=(15 + k, 16 + s, 25), handF=(20, 33 + 1.5 * k, -19), can=4 * k))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-5, 0, 0), lean=-10, handN=(-12, 38, 26), brush=(110, 60), handF=(22, 34, -17), footN=(-6, 0, 11), eyes='fierce', turn=30)
    F['wind'] = go(a)
    hit = pose(pos=(8, 0, 0), lean=12, handN=(27, 26, 16), brush=(4, 200), handF=(8, 36, -22), footN=(-4, 0, 11), footF=(13, 0, -10), eyes='fierce', turn=80)
    F['slash'] = [hit, hit | dict(brush=(-8, 215))] + back(hit, eyes='fierce')
    b = pose(pos=(-3, 5, 0), lean=-12, handN=(4, 56, 20), brush=(84, 90), handF=(16, 26, -20), footN=(-2, 0, 11), footF=(6, 5, -10), eyes='fierce', turn=50)
    F['draw'] = go(b)
    slam = pose(pos=(9, -2, 0), lean=18, squash=.94, handN=(26, 26, 17), brush=(-34, 260), handF=(6, 44, -20), footN=(-3, 0, 12), footF=(14, 0, -11), eyes='fierce', turn=120)
    F['stab'] = [slam, slam | dict(brush=(-40, 280))] + back(slam, eyes='fierce')
    # a sip of oil under the hat, and he shines like new
    d = pose(pos=(-1, -1, 0), lean=-5, squash=.95, lid=1.0, handF=(10, 56, -14), can=66, handN=(12, 15, 26), brush=(-14, 40), eyes='open', look=1.5, turn=60)
    F['gather'] = [mix(idle, d, t) | dict(turn=25 * i, drop=v) for i, (t, v) in enumerate(((.4, 0), (.8, 0), (1, .5), (1, 1)))]
    g = pose(pos=(2, 3, 0), lean=-3, squash=1.07, handN=(-14, 42, 27), brush=(118, 90), handF=(20, 44, -20), eyes='fierce', shine=1, steam=.8, turn=130)
    F['cast'] = [g | dict(shine=.7, steam=.5), g | dict(steam=1.1), g | dict(shine=.6, steam=1.5, squash=1.0)] + back(g, shine=0, steam=0)
    hurt = pose(pos=(-8, 1, 0), lean=-18, lid=.9, handN=(18, 42, 26), brush=(96, 0), handF=(18, 48, -22), can=-40, footN=(2, 5, 12), footF=(7, 2, -11), eyes='shut', steam=.6)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', steam=0)]
    d1 = pose(pos=(-3, -4, 0), lean=-6, squash=.92, lid=.4, handN=(14, 12, 27), brush=(-10, 0), handF=(20, 14, -24), can=40, footN=(8, 0, 15), footF=(10, 0, -14), eyes='shut', steam=.5)
    d2 = pose(pos=(0, -9, 0), lean=14, squash=.86, lid=.5, handN=(18, 5, 28), brush=(-4, 0), handF=(26, 7, -24), can=88, footN=(15, 0, 17), footF=(17, 0, -16), eyes='shut', steam=1.0)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(steam=1.5, squash=.84)]
    return F
