"""The Timekeeper: the oldest clock of the tower. It has never been late, and nobody leaves before it strikes twelve."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, slab, hexc, lerp
from clock import GLOW, METAL, R, axes, disc, drum, gear, pose as make, sheet

MATS = METAL | {
    'wood':  (R('140e24', '2c1a38', '54304c', '8a5058', 'd49470'), .5),
    'panel': (R('100a1c', '201430', '3c2440', '643c4c', 'a46c5c'), .4),
    'cape':  (R('10122c', '1c2450', '2c3c80', '4c68b4', '98bcec'), .2),
    'lining': (R('341038', '5c1c50', '943068', 'd05c80', 'f8a8a8'), .2),
    'night': (R('0c1030', '141c48', '203068', '30488c', '5078b8'), 'glow'),
    'face':  (R('a0c0e0', 'd4ecf8', 'fbfaec', 'ffffff'), 'glow'),
    'red':   (R('b02848', 'f05060', 'ffa890'), 'glow'),
}
W, H, OX, OY = 206, 146, 108, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, handN=(24, 34, 30), handF=(26, 52, -26), blade=(18, 0), hook=64.0, swing=0.0, minute=0.0, hour=300.0, turn=0.0,
            glass=0.0, alarm=0.0, eyes='open', cape=0.0, footN=(3, 0, 12), footF=(8, 0, -11), dim=0.0, phase=0.0, rise=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    B = rot('z', -p['lean']) @ rot('y', p['twist'])
    o = np.array([0, 9, 0]) + np.array(p['pos'], float)
    at = lambda v: o + B @ np.array(v, float)
    dark = p['dim'] > .5

    # lion's feet
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); hip = at((0, 3, 11 * s))
        c.tube([hip, lerp(hip, foot, .5) + (2, 2, 1.5 * s), foot + (0, 3, 0)], [5.4, 4.4, 3.6], 'brass')
        for z in (-3.4, 0, 3.4): c.tube([foot + (1, 2.6, z), foot + (6.6, 1.4, z * 1.2)], [2.6, 1.9], 'brass')

    # a cape, blown back
    w = p['cape']
    for i, z in enumerate(np.linspace(-19, 19, 9)):
        f = np.sin(i * 1.9 + p['phase'] * 6.28)
        top = at((-11, 66, z * .75)); low = at((-24 - 12 * w - 2 * f, 4 + 10 * w + 2 * f, z * (1.05 + .1 * w)))
        c.tube(bezier([top, at((-17 - 3 * w, 42, z)), low], 9), [2.6, 3.4, 3.8], 'cape' if i % 2 == 0 else 'lining')

    def arm(hand, s):
        sh = at((0, 62, 19 * s)); hand = o + rot('z', -p['lean']) @ (np.array(hand, float) - (0, 9, 0))
        el, hand = ik(sh, hand, 19, 20, (-.5, -.7, .6 * s))
        gear(c, sh + B @ np.array([0, 0, 1.5 * s]), B @ rot('y', 90), 6.6, 9, p['turn'] * s, half=1.8)
        c.tube([lerp(sh, el, .12), el], [3.6, 3.2], 'steel'); c.tube([el, lerp(el, hand, .9)], [3.6, 4.4], 'wood')
        c.blob(el, 4.6, 'brass'); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6)
        c.tube([hand - d * 4.4, hand - d * 2.6], [5.4], 'brass')
        c.blob(hand + d, (5.0, 4.6, 4.6), 'enamel')
        for z in (-2.6, .4, 3.2): c.tube([hand + d * 2 + (1, 2.8, z), hand + d * 4 + (1, -1.6, z)], [1.8], 'enamel')
        return hand + d

    def hand_of_clock(at0, a, tilt, L, wide):               # the arms carry what other clocks wear on their face
        if p.get('bare'): return at0                          # without his tools
        D = rot('z', a) @ rot('x', tilt); g = lambda v: at0 + D @ np.array(v, float)
        c.tube([g((-15, 0, 0)), g((L * .5, 0, 0))], [1.8, 2.0], 'steel')
        c.blob(g((-16, 0, 0)), 3.2, 'brass')
        ring = [g((L * .5 + 5 + 5.2 * np.cos(t), 5.2 * np.sin(t), 0)) for t in np.linspace(0, 6.283, 17)]
        c.tube(ring, [1.7], 'brass')
        c.poly([g((L * .5 + 10, 0, 1.2)), g((L * .72, wide, 0)), g((L, 0, 0))], 'steel', normal=D @ np.array([.3, .8, .5]))
        c.poly([g((L * .5 + 10, 0, 1.2)), g((L * .72, -wide, 0)), g((L, 0, 0))], 'black', normal=D @ np.array([.3, -.2, .6]), new=False)
        return g((L, 0, 0))
    far = arm(p['handF'], -1); hand_of_clock(far, p['hook'], 0, 34, 4.6)

    # the case
    c.hull(at((0, 6, 0)), slab(15, 6, 19, 2), 'wood', R=B)
    c.hull(at((0, 12.6, 0)), slab(16, 1.4, 20, .8), 'brass', R=B)
    c.hull(at((0, 36, 0)), slab(11.6, 23, 14.6, 1.5), 'wood', R=B)
    c.hull(at((0, 59.6, 0)), slab(15.4, 1.8, 19, .8), 'brass', R=B)
    for s in (-1, 1): c.tube([at((11.5, 15, 14 * s)), at((11.5, 57, 14 * s))], [2.0], 'brass')
    c.hull(at((0, 36, 14.4)), slab(7.4, 17, .8, .4), 'panel', R=B)
    # behind the glass the pendulum swings through the night
    c.hull(at((11.4, 36, 0)), slab(.8, 19, 10.4, 1.6), 'panel', R=B)
    c.hull(at((11.9, 36, 0)), slab(.8, 17.4, 8.8, 1.2), 'black' if dark else 'night', R=B)
    a = np.radians(24 * p['swing']); piv = np.array([14.4 + 3 * p['glass'], 53, 0]); bob = piv + np.array([9 * p['glass'], -27 * np.cos(a), 27 * np.sin(a) * .72])
    c.tube([at(piv), at(bob)], [1.0], 'brass')
    c.hull(at(bob), disc(1.6, 5.4 + 1.5 * p['glass'], 16), 'brass', R=B); c.hull(at(bob + (1, 0, 0)), disc(1.4, 3.2, 12), 'red' if p['alarm'] > .3 else 'copper', R=B)

    # the hood with the face, turned a little to the viewer
    F = B @ rot('y', -20); m = at((0, 78 + 3 * p['rise'], 0)); f = lambda v: m + F @ np.array(v, float)
    c.hull(f((-2, 0, 0)), slab(11.5, 17.5, 20, 2), 'wood', R=F)
    c.hull(f((-2, 17.4, 0)), slab(13, 1.7, 21.6, .8), 'brass', R=F)
    c.hull(f((-2, 19.5, 0)), disc(11, 15.6, 22), 'wood', R=F)
    c.tube([f((9.6, 19.5 + 14.8 * np.cos(t), 15.2 * np.sin(t))) for t in np.linspace(-1.45, 1.45, 15)], [1.8], 'brass')
    for s in (-1, 1): c.tube([f((6, 18, 19 * s)), f((6, 24, 19 * s)), f((6, 28, 19 * s))], [2.8, 2.2, .7], 'brass')
    c.tube([f((-1, 34, 0)), f((-1, 38, 0)), f((-1, 42.5, 0))], [3.4, 2.4, .7], 'brass')
    # the moon looks out of the arch and turns red when it gets serious
    c.hull(f((9.4, 22.5, 0)), disc(.8, 7.8, 18), 'black', R=F)
    if not dark: c.blob(f((10.2, 22.2 + 1.5 * p['alarm'], 0)), (1.6, 5.6, 5.6), 'red' if p['alarm'] > .3 else 'lamp', R=F)
    c.hull(f((9.8, -.5, 0)), disc(1.6, 16.6, 26), 'brass', R=F)
    c.hull(f((10.8, -.5, 0)), disc(1.6, 14.4, 26), 'enamel' if dark else 'face', R=F)
    ink = hexc('20143c')
    for i in range(12):
        t = np.radians(30 * i); c.dot(f((12.6, -.5 + 12.2 * np.cos(t), 12.2 * np.sin(t))), 1 + (i % 3 == 0), 1 + (i % 3 == 0), ink)
    # eyes, and the hands for a mustache
    for z in (6.2, -6.2):
        e = f((13.0, 4.2, z))
        if p['eyes'] == 'shut': c.dot(e, 5, 1, ink, dy=1)
        else:
            c.dot(e, 4, 6, ink); c.dot(e, 1, 2, hexc('ffffff'), dx=-1, dy=-1)
            if p['eyes'] == 'fierce':
                c.dot(e, 4, 6, hexc('b02848') if p['alarm'] > .3 else ink); c.dot(e, 2, 2, hexc('fff0c0'), dy=1)
                s = 1 if z > 0 else -1; c.tube([f((13.4, 11.4, z + 4 * s)), f((13.6, 7.6, z - 4.4 * s))], [1.5], 'black')
    for q, L, r in ((p['hour'], 7.6, 1.3), (p['minute'], 11.4, 1.0)):
        t = np.radians(q); d = np.array([0, np.cos(t), np.sin(t)]); c.tube([f(np.array([13.4, -1.4, 0]) - d * 2), f(np.array([13.4, -1.4, 0]) + d * L)], [r, r * 1.2, .5], 'black')
    c.blob(f((13.8, -1.4, 0)), 2.0, 'brass')

    near = arm(p['handN'], 1); a, tilt = p['blade']
    tip = hand_of_clock(near, a, tilt, 48, 5.8)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=GLOW)
    ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(swing=s, lean=1.2 * s, cape=.12 + .08 * k, phase=t, minute=60 * i, turn=6.7 * i, handN=(24, 34 + 1.4 * k, 30), handF=(26, 52 - 1.4 * k, -26), blade=(18 + 2 * k, 0), hook=64 + 2 * s))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-7, 0, 0), lean=-9, handN=(-16, 58, 32), blade=(128, 0), handF=(28, 46, -24), hook=40, footN=(-6, 0, 12), eyes='fierce', swing=-1, cape=.2, minute=-60, turn=-30)
    F['wind'] = go(a)
    cut = pose(pos=(9, -1, 0), lean=12, handN=(35, 36, 22), blade=(-8, 0), handF=(6, 56, -30), hook=100, footN=(-5, 0, 12), footF=(18, 0, -11), eyes='fierce', swing=1.2, cape=.8, minute=90, turn=60)
    F['slash'] = [cut, cut | dict(blade=(-20, 0), cape=1)] + back(cut, eyes='fierce')
    b = pose(pos=(-5, 0, 0), lean=-7, handN=(16, 32, 32), blade=(50, 0), handF=(0, 76, -26), hook=120, footN=(-3, 0, 12), eyes='fierce', swing=1, cape=.2, minute=-90, turn=20)
    F['draw'] = go(b)
    stab = pose(pos=(10, 0, 0), lean=13, handN=(0, 42, 34), blade=(60, 0), handF=(36, 48, -14), hook=-12, footN=(-5, 0, 12), footF=(19, 0, -11), eyes='fierce', swing=-1.2, cape=.9, minute=180, turn=-50)
    F['stab'] = [stab, stab | dict(hook=-20, cape=1)] + back(stab, eyes='fierce')
    # it turns the hands of its own face
    g = pose(pos=(-3, 0, 0), lean=-4, handN=(20, 74, 26), blade=(94, 0), handF=(22, 78, -22), hook=88, eyes='shut', swing=0, cape=.3, rise=.5)
    F['gather'] = [mix(idle, g, t) | dict(minute=-110 * i, hour=300 - 20 * i, turn=-30 * i, eyes='shut') for i, t in enumerate((.4, .8, 1, 1))]
    v = pose(pos=(2, 2, 0), lean=3, handN=(28, 60, 34), blade=(40, 0), handF=(32, 66, -28), hook=34, eyes='fierce', swing=.6, cape=.9, rise=1.5, minute=0, hour=360, alarm=.2)
    F['cast'] = [v, v | dict(rise=.8, cape=1.1)] + back(v, eyes='open')
    # twelve o'clock: the case opens and the pendulum comes out
    r = pose(pos=(-9, 1, 0), lean=-14, handN=(-6, 84, 28), blade=(118, 0), handF=(8, 88, -24), hook=108, eyes='fierce', alarm=1, glass=.6, swing=-1.5, cape=.6, rise=1, footN=(-9, 0, 12), footF=(6, 0, -11))
    F['raise'] = [mix(idle, r, t) | dict(eyes='fierce', minute=m, hour=h, turn=-40 * i) for i, (t, m, h) in enumerate(((.35, 200, 330), (.65, 290, 345), (.9, 345, 356), (1, 360, 360)))]
    x = pose(pos=(14, -2, 0), lean=20, handN=(36, 22, 20), blade=(-26, 0), handF=(38, 32, -14), hook=-24, eyes='fierce', alarm=1, glass=1.6, swing=1.6, cape=1.3, rise=1, minute=360, hour=360, footN=(-6, 0, 12), footF=(24, 0, -11))
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce'), x, x | dict(cape=1.6, swing=1.2)] + back(x, eyes='fierce', alarm=0, glass=0)
    hurt = pose(pos=(-8, 0, 0), lean=-14, handN=(20, 56, 36), blade=(76, 0), handF=(24, 70, -32), hook=100, eyes='shut', swing=-1.7, cape=-.1, minute=130, hour=200, rise=2, footF=(10, 5, -11))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    k1 = pose(pos=(-2, -3, 0), lean=9, handN=(26, 20, 34), blade=(-14, 0), handF=(30, 30, -28), hook=10, eyes='shut', swing=.8, cape=.2, minute=170, hour=190, footN=(6, 0, 16), footF=(10, 0, -15))
    k2 = pose(pos=(0, -7, 0), lean=20, handN=(32, 9, 34), blade=(-5, 0), handF=(38, 14, -28), hook=-10, eyes='shut', swing=0, cape=.1, minute=178, hour=182, dim=1, rise=-1, footN=(8, 0, 18), footF=(12, 0, -17))
    F['down'] = [mix(hurt, k1, .6) | dict(eyes='shut'), k1, k2 | dict(dim=0, lean=16), k2]
    return F
