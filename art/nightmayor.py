"""Night Mayor: he cuts the dark into pieces and lends them out, eight hours to everyone. Nothing was left for him."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, disc, drum, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab

MATS = SOFT | {                                               # he is made of night, so his edge has to shine
    'body':   (R('121640', '1e2660', '303c88', '5060b8', 'c0ccff'), .1, .02),
    'hem':    (R('0c1030', '161c4c', '242e70', '3c4a9c', '98a8f0'), .1),
    'hat':    (R('1a1030', '30204c', '4c3470', '7458a0', 'd4bcf4'), .4),
    'band':   (R('5c1c50', '943068', 'd05c80', 'f8a8a8'), .2),
    'moon':   (R('c8d8f8', 'f0f4ff', 'ffffff'), 'glow'),
    'glove':  (R('7078a8', 'b0b8dc', 'e4e8f8', 'ffffff', 'ffffff'), .2, .08),
    'bag':    (R('343c80', '4c58a4', '6c7cc8'), .1),
}
W, H, OX, OY = 210, 150, 108, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=2, twist=0, squash=1.0, handN=(26, 34, 26), handF=(28, 40, -24), moonN=30.0, moonF=52.0, size=1.0, nod=0, turn=0, eyes='open', sway=0.0, open_=0.0,
            hat=0.0, chain=0.0, sleep=-1.0, glow=0.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def crescent(c, at, a, r, tilt=0.):
    """A dagger out of the edge of the moon. a: where it points."""
    D = rot('z', a) @ rot('x', tilt); g = lambda v: at + D @ np.array(v, float)
    c.tube([g((-5, 0, 0)), g((4, 0, 0))], [1.9], 'hat'); c.blob(g((-6, 0, 0)), 2.4, 'gold'); c.tube([g((5, -4, 0)), g((5, 4, 0))], [1.6], 'gold')
    pts = [g((6 + r * 1.5 * np.sin(t), r * .62 * (1 - np.cos(t)) - 2, 0)) for t in np.linspace(0, 1.9, 13)]
    c.tube(pts, [2.2, 3.6, 3.4, 2.2, .5], 'moon', step=.5); return pts[-1]


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']; w = q ** -.5
    o = np.array(p['pos'], float); B = rot('z', -p['lean']); T = B @ rot('y', p['twist'])
    at = lambda v: o + T @ (np.array(v, float) * (w, q, w))

    def arm(hand, s, a):
        sh = at((2, 54, 19 * s)); hand = np.array(hand, float) + o; el, hand = ik(sh, hand, 21, 21, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .82)], [8, 6.4, 7.4], 'body' if s > 0 else 'hem'); c.tube([lerp(el, hand, .78), lerp(el, hand, .86)], [7.6], 'gold')
        d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6); c.blob(hand + d, (5.6, 5.4, 5.6), 'glove')
        tip = crescent(c, hand + d * 2, a, 21); c.tube([hand + d * 3 + (0, 3, 3 * s), hand + d * 5 + (0, -2, 3 * s)], [2.4], 'glove'); return hand, tip
    far, _ = arm(p['handF'], -1, p['moonF'])
    # a cloak of night that has no feet, only folds
    for i, z in enumerate(np.linspace(-1, 1, 7)):
        f = np.sin(i * 1.7 + p['phase'] * 6.283); a = z * 1.45; r = 24 + 2 * f; low = np.array([r * np.cos(a) * .92, 3 + 1.4 * f, r * np.sin(a)]); back = np.array([-r * .72 * np.cos(a) - 9 * p['sway'], 3 + 5 * max(p['sway'], 0), r * .9 * np.sin(a)])
        c.tube([at((9 * np.cos(a), 34, 15 * np.sin(a))), at(low * (.86, 4.4, .86)), at(low)], [9, 8, 5], 'body' if i % 2 else 'hem', new=True)
        c.tube([at((-9 * np.cos(a), 34, 15 * np.sin(a))), at(back)], [9, 5.4], 'hem', new=False)
    c.blob(at((0, 30, 0)), (21 * w, 27 * q, 23 * w), 'body'); c.blob(at((0, 52, 0)), (17, 15 * q, 21), 'body', new=False)
    for y, z, r in ((12, 8, 1.3), (22, -9, 1.), (30, 14, 1.), (18, 17, 1.2), (38, -13, 1.2), (8, -4, 1.), (28, 2, 1.)):  # what he has cut off is still full of stars
        x = 21.8 * np.sqrt(max(1 - ((y - 30) / 27) ** 2 - (z / 23) ** 2, .1)); c.blob(at((x + 1.4, y, z)), r, 'star')
    # the chain of his office
    ring = [at((18.6 * np.cos(t) + 1, 55 - 15 * np.cos(t) ** 2 - 1.5, 20 * np.sin(t))) + (p['chain'] * 2 * np.cos(t), 0, 0) for t in np.linspace(-1.5, 1.5, 13)]
    for i, v in enumerate(ring): c.blob(v, 2.7 if i % 2 else 2.1, 'gold', new=True)
    m = ring[6] + (1.4, -5, 0); c.hull(m, disc(1.4, 6, 14), 'gold', R=T); c.hull(m + (1.4, 0, 0), disc(.8, 3.6, 12), 'moon', R=T)

    F = T @ rot('y', -20 + p['turn']) @ rot('z', -p['nod']); hd = at((5, 73, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.blob(hd, (14, 13.4, 15.4), 'body', R=F); c.tube([h((-4, -9, 0)), h((1, -9.5, 9)), h((8, -8, 0)), h((1, -9.5, -9)), h((-4, -9, 0))], [4], 'hat')
    c.blob(h((14.4, -2.4, 0)), (3.6, 3.2, 3.6), 'bag', R=F)
    for s in (-1, 1):
        e = (12.6, 1.6, 6.4 * s); c.blob(h((11.6, -2.2, 6.6 * s)), (2.6, 2.8, 4), 'bag', R=F)           # he has not slept since the ship fell down
        if p['eyes'] == 'shut': c.tube([h((13, 1.6, 2.6 * s)), h((13.4, .4, 6.4 * s)), h((11, 1.8, 10 * s))], [1.0], 'moon')
        else:
            u = 1.5 if p['eyes'] == 'open' else 3.2; c.blob(h(e), (2.4, u + .8, 3.8), 'moon', R=F); c.dot(h((15, 1.2, 6 * s)), 2, 2, INK)
            c.tube([h((14, 5.6 if p['eyes'] == 'open' else 3.8, 2.4 * s)), h((11.4, 4.2 if p['eyes'] == 'open' else 7, 10.4 * s))], [1.9], 'body')
    # a moustache as neat as his books, and a top hat
    for s in (-1, 1): c.tube([h((16, -5, 0)), h((14.6, -6.4, 4.6 * s)), h((11, -4.6, 9.4 * s)), h((9.6, -2.4, 11.4 * s))], [1.9, 2.2, 1.4, .5], 'glove')
    t = p['hat']; K = F @ rot('z', 10 * t + 4) @ rot('x', 5); k = lambda v: h((-2, 10.4 + 5 * max(t, 0), 0)) + K @ np.array(v, float)
    c.hull(k((0, 0, 0)), drum(1.5, 18, 20), 'hat', R=K); c.hull(k((0, 13, 0)), drum(12, 11.4, 18, 13), 'hat', R=K); c.hull(k((0, 4, 0)), drum(2.6, 12.2, 18), 'band', R=K); c.hull(k((0, 25, 0)), drum(1, 13.6, 18), 'hat', R=K)
    c.hull(k((11.6, 13, 2)), disc(.8, 3.8, 12), 'moon', R=K)
    near, tip = arm(p['handN'], 1, p['moonN'])
    if p['glow'] > 0: c.blob(tip, 4.5 * p['glow'], 'moon')
    if p['sleep'] >= 0: sleepy(c, h((8, 22, 14)), p['sleep'])
    c.cut(H - OY + 5); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # he sways, because he is that tired
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(squash=1 + .014 * s, lean=2 + 1.4 * k, sway=.15 * k, phase=t, nod=3 + 3 * s, handN=(26, 34 + 1.5 * s, 26), handF=(28, 40 - 1.5 * s, -24), moonN=30 + 3 * k, moonF=52 - 3 * k, chain=k))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-7, 0, 0), lean=-10, twist=-24, handN=(-14, 66, 26), moonN=112, handF=(26, 44, -18), moonF=30, eyes='fierce', sway=-.3, chain=-1)
    F['wind'] = go(a)
    b = pose(pos=(10, 0, 0), lean=14, twist=22, handN=(38, 34, 16), moonN=-14, handF=(4, 44, -28), moonF=110, eyes='fierce', sway=.9, chain=1.4)
    F['slash'] = [b, b | dict(moonN=-30, sway=1.1)] + back(b, eyes='fierce')
    d = pose(pos=(-6, 0, 0), lean=-6, twist=20, handF=(-6, 62, -24), moonF=100, handN=(20, 30, 26), moonN=10, eyes='fierce', sway=-.2)
    F['draw'] = go(d)
    e = pose(pos=(12, 0, 0), lean=16, twist=-24, handF=(41, 44, -10), moonF=0, handN=(2, 36, 28), moonN=80, eyes='fierce', sway=1)
    F['stab'] = [e, e | dict(handF=(43, 42, -10), sway=1.2)] + back(e, eyes='fierce')
    g = pose(pos=(-2, 0, 0), lean=-4, handN=(18, 58, 18), moonN=84, handF=(20, 60, -14), moonF=96, eyes='shut', nod=8, glow=.8)
    F['gather'] = [mix(idle, g, t) | dict(eyes='shut', glow=u) for t, u in ((.4, 0), (.8, .3), (1, .7), (1, 1))]
    v = pose(pos=(4, 0, 0), lean=8, handN=(34, 54, 26), moonN=20, handF=(36, 58, -22), moonF=30, eyes='fierce', sway=.6, hat=.4)
    F['cast'] = [v, v | dict(sway=.9)] + back(v)
    # the last light: both moons rise above his hat
    r = pose(pos=(-7, 2, 0), lean=-12, squash=1.05, handN=(4, 88, 24), moonN=70, handF=(8, 90, -20), moonF=62, eyes='fierce', nod=-8, sway=-.4, hat=-.3, glow=1.2)
    F['raise'] = [mix(idle, r, t) | dict(eyes='fierce', glow=u) for t, u in ((.35, 0), (.65, .3), (.9, .8), (1, 1.4))]
    x = pose(pos=(14, -1, 0), lean=24, squash=.96, handN=(40, 24, 18), moonN=-34, handF=(42, 30, -14), moonF=-26, eyes='fierce', sway=1.6, chain=2, hat=.6)
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce', glow=0), x, x | dict(sway=1.8)] + back(x, eyes='fierce')
    hurt = pose(pos=(-9, 0, 0), lean=-15, handN=(18, 58, 32), moonN=90, handF=(20, 66, -28), moonF=104, eyes='shut', nod=-12, sway=-.7, hat=1, chain=-2)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # he falls asleep on his feet
    z = pose(lean=7, nod=20, squash=.97, handN=(18, 30, 28), moonN=-58, handF=(21, 32, -24), moonF=-54, eyes='shut', hat=.7)
    F['nap'] = [z | dict(squash=.97 + .018 * np.sin(np.pi * i / 2), lean=7 + 1.5 * np.sin(np.pi * i / 2), sleep=i / 4, phase=i / 4) for i in range(4)]
    d1 = pose(pos=(-1, -2, 0), lean=5, nod=14, squash=.94, handN=(18, 29, 28), moonN=-50, handF=(20, 31, -24), moonF=-46, eyes='shut', hat=.6)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d1 | dict(squash=.9, nod=22, lean=8, hat=.9, sleep=.1), d1 | dict(squash=.92, nod=22, lean=8, hat=.9, sleep=.45)]
    return F
