"""Cuckoo Bird: it hatched in its clock, grew legs and took the house along."""
import numpy as np
from raster import Canvas, bezier, ik, mix, rot, slab, hexc, lerp
from clock import GLOW, METAL, R, axes, disc, pose as make, sheet, spring

MATS = METAL | {
    'wood':  (R('24141e', '4c2828', '7e4830', 'b8783c', 'ecb868'), .3),
    'roof':  (R('14202c', '20403c', '347050', '68a860', 'c0dc84'), .3),
    'moss':  (R('142830', '285040', '488450', '88b858', 'd8e890'), .3, .06),
    'dial':  (R('8c7c84', 'c4b4a4', 'ecdcbc', 'fcf0d4', 'fffdf0'), .3, .18),
    'dark':  (R('0c0a16', '141222', '1e1a30', '2e2844', '443c60'), 0),
    'bird':  (R('183058', '2858a0', '409cdc', '80d8f4', 'dcfcff'), .3, .05),
    'breast': (R('74382c', 'b86838', 'f0a448', 'ffd884', 'fff4c8'), .2, .05),
    'beak':  (R('78301c', 'c06020', 'f8a028', 'ffd860', 'fff8b8'), .5),
    'leg':   (R('58281c', '984c20', 'd88428', 'f8bc4c', 'ffeca0'), .4),
    'cone':  (R('20161c', '40282c', '6c4438', '9c6c48', 'd0a070'), .3),
}
W, H, OX, OY = 164, 124, 92, 12
SCALE = 1.12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, roll=0, out=0.0, door=0.0, bird=(0, 0), wing=0.0, beak=0.0, eyes='open', hands=300.0, swing=0.0,
            footN=(3, 0, 9), footF=(6, 0, -8), body=0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=36, pitch=9, mirror=True)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    c.world = rot('z', p['body']) * SCALE; c.stretched = True
    B = rot('z', -p['lean']) @ rot('x', p['roll'])
    o = np.array([-2, 21, 0]) + np.array(p['pos'], float)      # below the middle of the house
    at = lambda v: o + B @ np.array(v, float)

    def leg(foot, s):
        hip = at((0, 1, 7 * s)); foot = np.array(foot, float)
        knee, foot = ik(hip, foot + (0, 2, 0), 11, 13, (-1, .3, .3 * s))
        c.tube([hip, lerp(hip, knee, .6), knee], [4.2, 3.2, 1.9], 'bird')
        c.tube([knee, foot], [1.7, 1.6], 'leg')
        for a in (-32, 0, 32): c.tube([foot, foot + rot('y', a) @ np.array([6.6, -1.2, 0])], [1.7, 1.0], 'leg')
        c.tube([foot, foot + (-3.8, -1.2, 0)], [1.5, .9], 'leg')
    leg(p['footF'], -1)
    for z, L, k in ((-5, 13, 1), (5, 9, -1)):                    # weights shaped like cones of a fir
        a = at((-2, 0, z)); b = a + np.array([p['swing'] * 6 * k, -L, 0])
        c.tube([a, b], [.7], 'brass')
        c.blob(b - (0, 2.6, 0), (2.6, 4.4, 2.6), 'cone')

    # tail of carved feathers
    for z in (-4, 0, 4): c.tube([at((-11, 8, z)), at((-19, 11, z * 1.6)), at((-25, 17 + 2 * p['swing'], z * 2.2))], [2.6, 2.4, 1.2], 'bird')
    # the house
    c.hull(at((0, 14, 0)), slab(11, 14, 14, 1), 'wood', R=B)
    c.hull(at((0, 1, 0)), slab(13, 2, 16, 1), 'wood', R=B)
    up = B @ np.array([0, 1., 0])
    for s in (-1, 1):                                            # gable and roof
        for i in range(4):                                       # rows of shingles, each over the next
            for j in range(4):
                x = -11.6 + 7.75 * j + (1.9 if i % 2 else -1.9) * (0 < j < 3)
                c.hull(at((x, 41.6 - 5.0 * i, (2.8 + 5.6 * i) * s)), slab(3.8, 1.5, 4.6, .9), 'roof' if (i * 3 + j * 5) % 4 else 'moss', R=B @ rot('x', 34 * s))
    c.hull(at((0, 28, 0)), [((1, 0, 0), 11), ((-1, 0, 0), 11), ((0, -1, 0), 1)] + [((0, .77, .64 * s), 9.4) for s in (-1, 1)], 'wood', R=B)
    c.tube([at((-16, 43.4, 0)), at((16.5, 43.4, 0))], [1.6], 'copper')
    c.blob(at((17, 44, 0)), 2.6, 'brass')
    # the dial
    c.hull(at((11.6, 11.6, 0)), disc(1.4, 10.2, 18), 'brass', R=B)
    c.hull(at((12.4, 11.6, 0)), disc(1.4, 8.4, 18), 'dial', R=B)
    ink = hexc('241830')
    for a, L in ((p['hands'], 6.2), (p['hands'] * 12 + 40, 4.2)):
        d = B @ np.array([0, np.cos(np.radians(a)), np.sin(np.radians(a))]); m = at((14.2, 11.6, 0))
        c.tube([m, m + d * L], [.8, .5], 'black')
    c.blob(at((14.4, 11.6, 0)), 1.3, 'copper')
    for a in range(0, 360, 90): c.dot(at((14, 11.6 + 7 * np.cos(np.radians(a)), 7 * np.sin(np.radians(a)))), 1, 1, ink)

    # the little door and who lives behind it
    y = 28.5; e = p['out']
    c.hull(at((10.9, y, 0)), slab(1, 6.2, 6, 1.6), 'dark', R=B)
    for s in (-1, 1):
        D = B @ rot('y', -s * 115 * p['door'])
        c.hull(at((12, y, 6.2 * s)) + D @ np.array([0, 0, -3.1 * s]), slab(.8, 5.8, 3.0, .4), 'copper', R=D)
    if p['door'] > .3:
        b = at((9 + 6 * min(e * 3, 1) + 24 * e, y + p['bird'][1] - .5, p['bird'][0]))
        if e > .12: spring(c, at((9, y - 1, 0)), b + (-4, -.5, 0), 3.0, 2 + 4 * e, 'brass', 1.0)
        c.blob(b, (7.2, 6.4, 6.0), 'bird'); c.blob(b + (2.2, -1.8, 0), (6.0, 5.0, 5.0), 'breast')
        q = b + np.array([5.2, 6.2, 0])
        c.blob(q, (6.2, 5.8, 5.6), 'bird')
        for x, h in ((-1, 6.4), (-3.4, 5.0), (1, 5.0)): c.tube([q + (x, 4, 0), q + (x - 2.4, 4 + h, 0)], [1.8, .6], 'bird')
        j = p['beak'] * 2.8
        c.tube([q + (4.6, .4 + j * .4, 0), q + (11.4, .2 + j, 0)], [2.5, .7], 'beak')
        c.tube([q + (4.4, -1.4 - j * .3, 0), q + (10, -1.4 - j, 0)], [2.0, .6], 'beak')
        w = p['wing']
        for s in (-1, 1):
            r = b + np.array([-1, 2, 5 * s])
            for i in range(3): c.tube([r, r + np.array([-4 - 2 * i, 5 * w + 2 - 3 * i + 4 * w * (2 - i), (3 + 8 * w) * s])], [2.8, 1.1], 'bird')
        for z in (4.4, -3.6):
            v = q + np.array([2.8, 1.6, z])
            if p['eyes'] == 'shut': c.dot(v, 3, 1, ink)
            else:
                c.dot(v, 3, 4, ink); c.dot(v, 1, 1, hexc('ffffff'), dx=-1, dy=-1)
                if p['eyes'] == 'fierce': c.dot(v, 4, 1, hexc('183058'), dy=-3)
        tip = q + (10, 0, 0)
    else: tip = at((14, y, 0))
    leg(p['footN'], 1)
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=GLOW)
    ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(at((13, y, 0))), tip=ax(tip), off=ax(tip))


def frames():
    F = {'idle': []}
    for i in range(6):          # it hops on the spot, and the bird has a look
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, 1.4 * s, 0), roll=3 * k, swing=.5 * k, door=.8, out=.10 + .05 * s, bird=(1.0 * k, 0), hands=300 + 60 * i))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-7, -2, 0), lean=-10, door=.35, out=0, footN=(-3, 0, 10), footF=(2, 0, -9), eyes='fierce', swing=-1)
    F['wind'] = go(a, eyes='fierce')
    hit = pose(pos=(6, 0, 0), lean=9, door=1, out=.95, wing=.3, beak=.2, footN=(-2, 0, 9), footF=(14, 0, -8), eyes='fierce', swing=1)
    F['slash'] = [hit, hit | dict(out=1.05, beak=.8)] + back(hit, eyes='fierce', beak=0)
    # it is always the full hour when it wants it to be
    g = pose(pos=(-3, -5, 0), lean=-5, door=0, out=0, footN=(0, 0, 13), footF=(4, 0, -12), swing=0)
    F['gather'] = [mix(idle, g, t) | dict(hands=300 + 85 * i, roll=4 * (-1) ** i) for i, t in enumerate((.4, .75, 1, 1))]
    call = pose(pos=(3, 5, 0), lean=-6, door=1, out=.75, wing=1.1, beak=1.5, bird=(0, 5), footN=(4, 3, 10), footF=(8, 3, -9), eyes='fierce', swing=1.4, hands=360)
    F['cast'] = [call, call | dict(wing=.4, out=.85), call | dict(wing=1.1, beak=.8)] + back(call, eyes='open', beak=0)
    hurt = pose(pos=(-8, 1, 0), lean=-20, door=1, out=.4, bird=(3, 6), wing=.9, beak=1.2, footN=(5, 6, 11), footF=(9, 3, -9), eyes='shut', swing=-1.6)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', beak=0)]
    d1 = pose(pos=(-3, -9, 0), lean=8, door=1, out=.45, bird=(2, -2), wing=.4, footN=(9, 0, 15), footF=(13, 0, -14), eyes='shut', swing=1)
    d2 = pose(pos=(0, -17, 0), lean=5, roll=10, door=1, out=.62, bird=(3, -9), wing=.1, footN=(17, 0, 17), footF=(20, 0, -15), eyes='shut', swing=0)
    d3 = d2 | dict(bird=(3, -14), out=.66)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d3]
    return F
