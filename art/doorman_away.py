"""The Doorman on holiday: two shoulders and very little above them. He holds the door open for so long that nobody gets through."""
import numpy as np
import doorman
from evenfield import EVEN, INK
from clock import drum
from neon import axes, disc, sheet
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab

MATS = doorman.MATS | {
    'shirt':  (EVEN['mintp'][0], .1, .02),
    'shirt2': (EVEN['mintp'][0], .05, -.12),       # the sleeve that is farther away
    'print':  (EVEN['bloom'][0], .1, .08),
    'shorts': (tuple(map(hexc, ('5c4858', '947c74', 'c8b08c', 'ecdcb0', 'fffce0'))), .05, -.04),
    'straw':  (tuple(map(hexc, ('6c4420', 'a87834', 'dcb050', 'f8dc84', 'fffcd0'))), .1, .02),
    'velvet': (tuple(map(hexc, ('2c1c50', '54388c', '8860c4', 'b894ec', 'e8d8ff'))), .2, .04),
    'sole':   (tuple(map(hexc, ('38241c', '684430', '9c6c44', 'cc9c64'))), .1),
    'inside': (tuple(map(hexc, ('200c1c', '401428', '6c2038'))), .1),
}
W, H, OX, OY = 196, 138, 100, 12
SIZE = (W, H, OX, OY)
BASE = doorman.BASE | dict(hat=0.0, pop=0.0, free=0.0, mouth=0.0, away=0.0, chest=0.0, handF=(27, 36, -24))
HOME = np.array([-17, 23.5, 45.])                           # where the pole stands when he lets go of it


def pose(**kw): return doorman.make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True); c.world = rot('z', p['body']); c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 19, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); at = lambda v: o + B @ np.array(v, float); tw = lambda v: o + T @ np.array(v, float)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):       # shorts, good calves and sandals
        foot = np.array(foot, float); hip = at((0, 0, 7 * s)); knee = lerp(hip, foot, .5) + (2, 1, 0)
        c.tube([hip, knee], [8, 7.2], 'shorts'); c.tube([knee, foot + (0, 4, 0)], [5.4, 4.6], 'skin'); c.blob(foot + (3, 3.4, 0), (7.4, 3.2, 4.6), 'skin'); c.hull(foot + (3, 1, 0), slab(9, 1.3, 5.4, .5), 'sole'); c.tube([foot + (5, 3, -5), foot + (4, 7, 0), foot + (5, 3, 5)], [1.3], 'sole')

    def arm(hand, s):
        sh = tw((0, 36, 21 * s)); hand = o + B @ (np.array(hand, float) - (0, 19, 0)); el, hand = ik(sh, hand, 17, 18, (-.7, -.5, .8 * s)); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6); m = 'shirt' if s > 0 else 'shirt2'
        c.blob(sh, (9.6, 9.2, 8.8), m); c.tube([sh, lerp(sh, el, .72)], [8, 8.4], m)
        if s > 0: c.blob(el, 6, 'chrome'); c.tube([lerp(sh, el, .8), el], [5.4], 'steel'); c.tube([lerp(el, hand, .1), lerp(el, hand, .85)], [5.4, 6.6], 'steel')
        else: c.tube([lerp(sh, el, .6), el, lerp(el, hand, .9)], [6, 5.8, 5.2], 'skin')
        k = 'chrome' if s > 0 else 'skin'; c.blob(hand + d * 2, (7, 6.4, 6.6), k); open_ = s < 0 and p['away'] > .4
        if open_: [c.tube([hand + d * 5 + (0, 1, z), hand + d * 13 + (0, 3.4, z * 1.3)], [2.5, 2], k) for z in (-3.8, 0, 3.8)]; c.tube([hand + d * 1 + (0, 4, 0), hand + d * 4 + (0, 9.4, 1)], [2.4, 2], k)      # palm up: please
        else: [c.tube([hand + d * 5 + (1, 3.4, z), hand + d * 7 + (1.6, -1, z)], [2.4], k) for z in (-3.6, 0, 3.6)]
        return hand + d * 3
    far = arm(p['handF'], -1)
    # a holiday shirt as wide as the door
    c.hull(tw((-1, 4, 0)), drum(8, 17.5, 14), 'shirt', R=T); c.hull(tw((-1, 21, 0)), slab(14.6, 14, 20.5, 7), 'shirt', R=T); c.blob(tw((-3, 34, 0)), (13.5, 10, 20.5), 'shirt', R=T); c.tube([tw((13.6, 33, 0)), tw((14.6, 10, 0))], [.9], 'print')
    for y, z in ((25, -10), (14, 9), (7, -8)):                                                  # three large flowers are enough
        q = tw((14 - abs(z) * .05, y, z)); c.new(); [c.blob(q + T @ np.array([0, 3.7 * np.sin(a), 3.7 * np.cos(a)]), (1.6, 2.7, 2.7), 'print', R=T, new=False) for a in np.arange(5) * 1.257]; c.blob(q + T @ np.array([1.4, 0, 0]), 1.9, 'brass')
    for a in np.linspace(0, 2 * np.pi, 15)[:-1]: c.blob(tw((4.5 + 9.5 * np.cos(a), 37 - 2.4 * np.cos(a), 16.5 * np.sin(a))), 4.7, 'velvet' if int(round(a * 7 / np.pi)) % 2 else 'print')                             # flowers where the fur was
    F = T @ rot('y', -24 + p['turn']) @ rot('z', -p['nod']); hd = tw((6.5, 51, 0)); h = lambda v: hd + F @ np.array(v, float); f = p['eyes'] == 'fierce'
    c.hull(h((0, -3, 0)), slab(8.2, 6.4, 8.2, 3.6), 'skin', R=F); c.blob(h((-.5, 3, 0)), (8.8, 8.2, 8.8), 'skin', R=F); c.hull(h((3.2, -7 - 2.4 * p['mouth'], 0)), slab(6.4, 3.4, 7, 2.4), 'skin', R=F)
    if p['mouth'] > .3: c.blob(h((8.2, -6.4, 0)), (2.6, 1.6 + 2.6 * p['mouth'], 4.4), 'inside', R=F)
    else: c.dot(h((10, -7.4, .5)), 5, 1, hexc('3c1430'))
    c.hull(h((3, 2, 0)), slab(7.8, 4, 9.8, 1.8), 'black', R=F)
    if p['eyes'] == 'shut': c.hull(h((10.6, 1.4, 0)), slab(.6, .6, 8.2, .1), 'mg0', R=F)
    else: c.hull(h((10.6, 2, 0)), slab(.7, 2.4, 8.4, .4), 'mg1', R=F); c.hull(h((3.6, 2, 9.6)), slab(6.4, 1.6, .7, .3), 'mg0', R=F); q = 0 if f else 5.5 * np.sin(2 * np.pi * p['phase']); c.hull(h((11.4, 2, q)), slab(.6, 2.4 if f else 1.6, 6.6 if f else 2.4, .3), 'mg2', R=F)
    # the sun hat: on his head, in the air, or in his hand for a bow
    k = p['hat']; K = F @ rot('z', -4 + 30 * p['pop']) if k < .5 else rot('z', -52) @ rot('x', 34) if p['lean'] > 10 else B @ rot('z', 62) @ rot('x', 20); u = lerp(h((-1, 8.6 + 13 * p['pop'], 0)), far + K @ np.array([12, 1, 4.]) * (-1 if p['lean'] > 10 else 1), k)
    if p['chest'] > .5: K = T @ rot('y', -34) @ rot('z', -76); u = tw((18, 23, 7))                # or against his chest, while he lets somebody go first
    c.hull(u, disc(1, 1, 3), 'straw'); c.hull(u, drum(1.1, 18.5, 26, 17), 'straw', R=K); c.hull(u + K @ np.array([0, 1.6, 0]), drum(2.2, 10.2, 22), 'velvet', R=K); c.blob(u + K @ np.array([0, 3.4, 0]), (9.8, 6.6, 9.8), 'straw', R=K)
    # the pole came along
    a = p['pole']; near = arm(p['handN'], 1); hold = near if p['free'] < .5 else HOME + (0, 0, 0); a = a if p['free'] < .5 else 90.; k = p['grip'] if p['free'] < .5 else 22.; D = rot('z', a); g = lambda v: hold + D @ np.array(v, float); L = 45
    c.tube([g((-k, 0, 0)), g((L - k, 0, 0))], [1.9], 'brass'); c.blob(g((L - k + 2, 0, 0)), 4.2, 'brass'); c.hull(g((-k - 1, 0, 0)), disc(2, 9.2, 16), 'steel', R=D); c.hull(g((-k + 2, 0, 0)), disc(1.4, 6.4, 14), 'brass', R=D)
    r = g((L - k - 4, 0, 3)); w = p['rope']; e = r + np.array([-13 - 26 * w, -9 + 16 * w, 5]); c.tube(bezier([r, r + (-2 - 6 * w, -12 + 8 * w, 3), r + np.array([-7 - 20 * w, -17 + 14 * w, 4]), e], 10), [2.6], 'velvet'); c.blob(e, 2.9, 'brass')
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1); ax = axes(c, H, OX, OY); bow = p['hat'] > .5
    return img, twin, dict(hilt=ax(far if bow else near), tip=ax(u if bow else g((-k - 1, 0, 0)) if a > 95 or a < 40 else g((L - k, 0, 0))), off=ax(near if bow else far))


def frames():
    F = {'idle': []}; wave = lambda **k: [pose(**k) | dict(pos=(k.get('pos', (0, 0, 0))[0], .8 * np.sin(t), 0), phase=i / 6, rope=.05 + .06 * np.cos(t)) for i, t in enumerate(np.arange(6) * np.pi / 3)]
    F['idle'] = wave(); idle = F['idle'][0]; go, back = sheet(idle, mix)
    # he waits with an empty ring: a small bow, the hat at his chest, the open hand far out to whoever may go first
    F['wait'] = wave(pos=(3, -2, 0), lean=19, twist=8, handF=(40, 53, -26), away=1., nod=-6, turn=4, handN=(27, 41, 13), hat=1., chest=1., free=1., footN=(-8, 0, 11), footF=(12, 0, -10))
    F['sulk'] = wave(twist=-22, lean=-6, handF=(14, 33, 16), nod=-12, turn=30, eyes='fierce', handN=(-12, 36, 40))                                                     # below half: arm across the chest, chin up, he looks away
    a = pose(pos=(-7, 0, 0), lean=-9, twist=-28, handN=(-21, 40, 30), pole=30, grip=22, handF=(28, 44, -16), footN=(-12, 0, 11), eyes='fierce', rope=.3); F['wind'] = go(a)
    b = pose(pos=(10, -2, 0), lean=15, twist=24, handN=(36, 30, 14), pole=176, grip=24, handF=(-6, 40, -24), footN=(-8, 0, 11), footF=(20, 0, -10), eyes='fierce', rope=1); F['slash'] = [b, b | dict(pole=188, handN=(34, 27, 16))] + back(b, eyes='fierce', rope=.4)
    F['draw'], F['stab'] = F['wind'], F['slash']
    # I Insist: the hat comes off, and then he bows with all of himself
    r = pose(pos=(-7, 1, 0), lean=-15, handF=(16, 78, -20), hat=1., nod=-10, eyes='fierce', footN=(-10, 0, 11), rope=.4); F['raise'] = [mix(idle, r, t) | dict(hat=u, eyes='fierce') for t, u in ((.35, 0.), (.7, .8), (1, 1.), (1, 1.))]
    x = pose(pos=(13, -4, 0), lean=42, handF=(28, 58, -14), hat=1., nod=8, eyes='fierce', footN=(-10, 0, 11), footF=(23, 0, -10), handN=(-14, 30, 34), free=1., rope=.5); F['final'] = [mix(r, x, .55) | dict(eyes='fierce'), x, x | dict(lean=39)] + [mix(x, idle, t) | dict(hat=u, eyes='fierce') for t, u in ((.5, 1.), (.8, 0.))]; F['gather'], F['cast'] = F['raise'], F['final']
    q = pose(pos=(-4, 0, 0), lean=-7, handF=(15, 68, -21), handN=(-3, 69, 27), free=1., turn=10, mouth=1., nod=-8, pop=.7, eyes='open', phase=.0, footN=(-6, 0, 12), footF=(7, 0, -11)); F['shock'] = [q, q | dict(pop=.45, lean=-4, handF=(15, 70, -21)), q | dict(pop=.55, lean=-9), q | dict(pop=.45, lean=-4, handN=(-3, 71, 27))]
    hurt = pose(pos=(-7, 0, 0), lean=-15, twist=-10, handN=(-8, 44, 40), handF=(20, 56, -24), nod=-18, footF=(9, 5, -10), eyes='shut', mouth=.6, pop=.3, rope=.5); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # beaten, he sits down beside the door, and for once it is free
    d = pose(pos=(-4, -13, 0), lean=2, handF=(22, 14, -20), free=1., nod=14, footN=(17, 0, 11), footF=(20, 0, -9), handN=(12, 14, 26), eyes='shut'); F['down'] = [mix(hurt, d, .5) | dict(eyes='shut', free=1.), d | dict(pos=(-4, -14.5, 0)), d, d]
    return F
