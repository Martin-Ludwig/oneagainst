"""Doorman: the club behind him closed years ago. Your name is still not on the list."""
import numpy as np
from raster import Canvas, bezier, ik, lerp, mix, rot, slab, hexc
from neon import PINK, R, STREET, axes, disc, drone, drum, orb, pose as make, sheet

MATS = STREET | {
    'coat':  (R('10102c', '20204a', '343870', '5a62a4', 'a0acdc'), .4),
    'far':   (R('0c0c22', '18183a', '28285a', '444a84', '7c86bc'), .3),
    'fur':   (R('401448', '7c2468', 'b83c84', 'ec78ac', 'ffc8dc'), .2),
    'skin':  (R('3c2038', '74404c', 'b4705c', 'e4a47c', 'ffdcb0'), .3),
    'brass': (R('3c2028', '7c4628', 'c08430', 'f0c454', 'fff4b8'), .6),
    'rope':  (R('48103c', '8c1c50', 'cc3464', 'f87c90'), .3),
}
W, H, OX, OY = 172, 128, 92, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=4, twist=0, handN=(27, 34, 25), handF=(25, 38, -22), pole=82.0, grip=20.0, rope=0.0, nod=0, turn=0, eyes='open',
            footN=(-3, 0, 11), footF=(5, 0, -10), body=0, shift=(0, 0, 0), fly=0.0, spin=0.0, bright=0.0, phase=0.0, free=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    c.world = rot('z', p['body']); c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 19, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist'])
    at = lambda v: o + B @ np.array(v, float)
    tw = lambda v: o + T @ np.array(v, float)

    for foot, s in ((p['footF'], -1), (p['footN'], 1)):       # short legs, good shoes
        foot = np.array(foot, float); hip = at((0, 0, 7 * s))
        c.tube([hip, lerp(hip, foot, .5) + (2, 1, 0), foot + (0, 5, 0)], [7.2, 6.2, 5.4], 'far' if s < 0 else 'coat')
        c.hull(foot + (3, 3, 0), slab(8.4, 3.2, 5.0, 2.0), 'black'); c.hull(foot + (3, .9, 0), slab(8.8, 1.0, 5.4, .4), 'mg1' if s > 0 else 'mg0')

    def arm(hand, s):
        sh = tw((0, 36, 21 * s)); hand = o + B @ (np.array(hand, float) - (0, 19, 0))
        el, hand = ik(sh, hand, 17, 18, (-.7, -.5, .8 * s)); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6)
        mat = 'coat' if s > 0 else 'far'
        c.blob(sh, (9.4, 9.0, 8.6), mat); c.tube([sh, el], [7.6, 6.6], mat)
        if s > 0:                                             # this arm was not cheap
            c.blob(el, 6.0, 'chrome'); c.tube([lerp(el, hand, .1), lerp(el, hand, .85)], [5.4, 6.6], 'steel')
            x = np.cross(d, (0, 0, 1)); x /= np.linalg.norm(x) + 1e-6; Q = np.stack([d, x, np.cross(d, x)], 1)
            for u, r in ((.38, 6.9), (.66, 7.4)): c.hull(lerp(el, hand, u), disc(.9, r, 14), 'mg1', R=Q)
        else: c.tube([el, lerp(el, hand, .9)], [6.4, 5.8], mat); c.tube([lerp(el, hand, .84), lerp(el, hand, .9)], [6.4], 'fur')
        c.blob(hand + d * 2, (7.0, 6.4, 6.6), 'chrome' if s > 0 else 'skin')
        for z in (-3.6, 0, 3.6): c.tube([hand + d * 5 + (1, 3.4, z), hand + d * 7 + (1.6, -1, z)], [2.4], 'chrome' if s > 0 else 'skin')
        return hand + d * 3
    far = arm(p['handF'], -1)

    # a coat as wide as the door
    c.hull(tw((-1, 5, 0)), drum(9, 17.5, 12), 'coat', R=T)
    c.hull(tw((-1, 22, 0)), slab(14.6, 13, 20.5, 7), 'coat', R=T)
    c.blob(tw((-3, 34, 0)), (13.5, 10, 20.5), 'coat', R=T)
    c.hull(tw((-1, 10, 0)), drum(1.6, 18.4, 14), 'black', R=T); c.hull(tw((16.6, 10, 0)), slab(1.6, 3.0, 4.0, .8), 'brass', R=T)
    c.hull(tw((13.2, 25, 0)), slab(1.6, 11, 6.4, .8), 'black', R=T)
    for y in (17, 23, 29): c.blob(tw((15.2, y, -3.4)), 1.3, 'brass')
    c.tube([tw((14.8, 35, 6.0)), tw((15.8, 14, 6.6))], [1.3], 'mg1'); c.tube([tw((14.8, 35, -6.0)), tw((15.8, 14, -6.6))], [1.3], 'mg0')
    c.tube([tw((6.5 + 6.5 * np.cos(a), 39 - 1.6 * np.cos(a), 15 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 21)], [4.4], 'fur')    # a collar of fake fur

    # hardly a neck, hardly a face, but a visor
    F = T @ rot('y', -24 + p['turn']) @ rot('z', -p['nod']); hd = tw((5.5, 48, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.hull(h((0, -3, 0)), slab(8.2, 6.4, 8.2, 3.6), 'skin', R=F); c.blob(h((-.5, 3, 0)), (8.8, 8.2, 8.8), 'skin', R=F)
    c.hull(h((3.2, -7.0, 0)), slab(6.4, 3.4, 7.0, 2.4), 'skin', R=F)
    c.tube([h((-7, 6.5, 0)), h((-2, 11.0, 0)), h((4, 10.4, 0))], [1.8, 2.8, 1.6], 'fur')         # what is left of his hair
    c.hull(h((3.0, 2.0, 0)), slab(7.8, 4.0, 9.8, 1.8), 'black', R=F)
    if p['eyes'] == 'shut': c.hull(h((10.6, 1.4, 0)), slab(.6, .6, 8.2, .1), 'mg0', R=F)
    else:
        f = p['eyes'] == 'fierce'
        c.hull(h((10.6, 2.0, 0)), slab(.7, 2.4, 8.4, .4), 'mg1', R=F); c.hull(h((3.6, 2.0, 9.6)), slab(6.4, 1.6, .7, .3), 'mg0', R=F)
        q = 0 if f else 5.5 * np.sin(2 * np.pi * p['phase']); c.hull(h((11.4, 2.0, q)), slab(.6, 2.4 if f else 1.6, 6.6 if f else 2.4, .3), 'mg2', R=F)
    c.dot(h((10, -7.4, .5)), 5, 1, hexc('3c1430'))
    c.blob(h((-1, -.5, 9.4)), (2.4, 2.6, 1.4), 'chrome'); c.tube(bezier([h((-1, -2, 10)), h((-4, -9, 11)), tw((-2, 34, 13))], 6), [.8], 'chrome')

    # the pole of the rope that nobody gets past
    a = p['pole']; near = arm(p['handN'], 1); D = rot('z', a); g = lambda v: near + D @ np.array(v, float); k = p['grip']; L = 45
    c.tube([g((-k, 0, 0)), g((L - k, 0, 0))], [1.9], 'brass'); c.blob(g((L - k + 2, 0, 0)), 4.2, 'brass'); c.hull(g((L - k - 4, 0, 0)), disc(1.6, 3.6, 10), 'chrome', R=D)
    c.hull(g((-k - 1, 0, 0)), disc(2.0, 9.2, 16), 'steel', R=D); c.hull(g((-k + 2, 0, 0)), disc(1.4, 6.4, 14), 'brass', R=D)
    ring = g((L - k - 4, 0, 3)); w = p['rope']; low = ring + np.array([-7 - 20 * w, -17 + 14 * w, 4]); end = ring + np.array([-13 - 26 * w, -9 + 16 * w, 5])
    c.tube(bezier([ring, ring + (-2 - 6 * w, -12 + 8 * w, 3), low, end], 10), [2.3], 'rope'); c.blob(end, 2.9, 'brass')
    if p['bright'] > 0: orb(c, g((-k - 4, 0, 0)), 5 * p['bright'], 'mg')

    if p['fly'] > 0:                                          # the drones live under his coat
        u = p['fly']
        for s in (-1, 1): drone(c, tw((lerp(-6., 10., u), lerp(38., 66., u) + 3 * s, lerp(15., 24., u) * s)), p['spin'] + s, 'mg', .75 + .35 * u)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=PINK); ax = axes(c, H, OX, OY)
    # he strikes with the heavy end
    return img, twin, dict(hilt=ax(near), tip=ax(g((-k - 1, 0, 0)) if a > 95 or a < 40 else g((L - k, 0, 0))), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # he breathes, and that is all he does
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, .8 * s, 0), lean=4 + s, handN=(27, 34 + s, 25), handF=(25 + k, 38 + s, -22), pole=82 + 1.5 * s, rope=.05 + .06 * k, phase=t, nod=2 * k))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-6, 0, 0), lean=-10, twist=-26, handN=(-20, 58, 24), pole=-38, grip=24, handF=(30, 44, -16), footN=(-12, 0, 11), eyes='fierce', rope=.3)
    F['wind'] = go(a)
    b = pose(pos=(11, -2, 0), lean=17, twist=24, handN=(36, 38, 14), pole=176, grip=24, handF=(-6, 40, -24), footN=(-8, 0, 11), footF=(20, 0, -10), eyes='fierce', rope=1)
    F['slash'] = [b, b | dict(pole=190, handN=(34, 33, 16))] + back(b, eyes='fierce', rope=.4)
    # the backswing of a man who has time
    e = pose(pos=(-5, -2, 0), lean=-4, twist=-34, handN=(-22, 32, 26), pole=6, grip=22, handF=(28, 48, -14), footN=(-11, 0, 11), eyes='fierce', rope=.2)
    F['draw'] = go(e)
    f = pose(pos=(13, -3, 0), lean=20, twist=22, handN=(34, 42, 16), pole=182, grip=30, handF=(0, 34, -24), footN=(-8, 0, 11), footF=(23, 0, -10), eyes='fierce', rope=1)
    F['stab'] = [f, f | dict(handN=(37, 42, 14))] + back(f, eyes='fierce', rope=.4)
    r = pose(pos=(-7, 2, 0), lean=-16, twist=-14, handN=(-6, 74, 20), pole=-64, grip=30, handF=(4, 74, -10), footN=(-13, 0, 11), footF=(6, 3, -10), eyes='fierce', rope=.5, bright=.9, nod=-8)
    F['raise'] = [mix(idle, r, t) | dict(eyes='fierce', bright=u) for t, u in ((.4, 0.), (.75, .3), (1, .6), (1, 1.))]
    x = pose(pos=(14, -5, 0), lean=30, twist=10, handN=(37, 33, 14), pole=200, grip=26, handF=(34, 24, -10), footN=(-9, 0, 12), footF=(25, 0, -10), eyes='fierce', rope=1.1, bright=1.3, nod=-10)
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce', pole=140), x, x | dict(bright=.6)] + back(x, eyes='fierce', bright=0, rope=.3)
    # a word into his sleeve
    w = pose(pos=(-2, 1, 0), lean=-3, handF=(19, 56, -9), nod=16, turn=12, eyes='fierce', rope=.1, fly=.12)
    F['call'] = [mix(idle, w, t) | dict(eyes='fierce', fly=u, spin=i) for i, (t, u) in enumerate(((.5, .02), (1, .12), (1, .3), (1, .5)))]
    v = pose(pos=(2, 1, 0), lean=6, handF=(36, 58, -20), nod=-6, eyes='fierce', rope=.3, fly=1)
    F['come'] = [v, v | dict(spin=1, fly=1.15), mix(v, idle, .5) | dict(spin=2, fly=1.3), mix(v, idle, .8) | dict(fly=0)]
    F['gather'], F['cast'] = F['call'], F['come']
    hurt = pose(pos=(-7, 0, 0), lean=-15, twist=-10, handN=(14, 44, 30), pole=104, handF=(20, 56, -24), nod=-18, footF=(9, 5, -10), eyes='shut', rope=.5)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    d1 = pose(pos=(-1, -10, 0), lean=14, handN=(24, 14, 30), pole=40, handF=(28, 16, -22), nod=22, footN=(-16, 0, 13), footF=(-8, 0, -12), eyes='shut')
    d2 = pose(pos=(4, -9, 0), body=-76, shift=(-20, 5, 0), lean=2, handN=(8, 62, 30), pole=100, grip=26, handF=(14, 66, -18), nod=-6, footN=(-4, -2, 11), footF=(-1, 0, -10), eyes='shut', rope=.2)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, mix(d1, d2, .6) | dict(eyes='shut'), d2]
    return F
