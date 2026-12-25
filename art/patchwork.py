"""Patchwork: a hacker with cables for hair. Whatever she wears, holds or says was somebody else's before."""
import numpy as np
from raster import Canvas, bezier, ik, lerp, mix, rot, slab, hexc
from neon import CYAN, R, STREET, axes, disc, drum, orb, pose as make, sheet

MATS = STREET | {
    'skin':  (R('4c2440', '8c4c54', 'cc8468', 'f4bc90', 'ffe8c8'), .3, .04),
    'jade':  (R('0c2c3c', '18585c', '2c9080', '64c8a0', 'c8f8d0'), .3),
    'plum':  (R('2c1040', '541c64', '8c308c', 'cc5cb4', 'f8a8dc'), .3),
    'mustard': (R('4c2828', '8c5028', 'd08c30', 'f8c850', 'fff0a8'), .3),
    'tights': (R('10102c', '20204c', '383c74', '6068a8', 'a4b0e0'), .3),
    'boot':  (R('2c1430', '5c2444', 'a03c54', 'e06c68', 'ffb8a0'), .5),
    'wire1': (R('0c3048', '146878', '20a4a8', '58dcd0', 'c8fff0'), .5),
    'wire2': (R('400c44', '801c68', 'c83088', 'f868a8', 'ffc8e0'), .5),
}
W, H, OX, OY = 158, 122, 80, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=6, twist=0, handN=(17, 35, 13), handF=(21, 39, -10), footN=(-5, 0, 7), footF=(6, 0, -6), nod=0, turn=0, eyes='open', jaw=0.0,
            hair=0.0, rise=0.0, reach=0.0, wave=0.0, screen=1.0, key=0.0, charge=0.0, shot=0.0, body=0, shift=(0, 0, 0), phase=0.0)
# where each strand starts on her head and how it falls: height, side, length, color
STRANDS = [(8.5, -4, 30, 'wire2'), (5, -7.5, 27, 'wire1'), (9.6, 0, 34, 'wire1'), (1, -5, 25, 'wire2'), (8.5, 4, 32, 'wire2'), (1.5, 5.5, 28, 'wire1'), (5.5, 7.8, 29, 'wire2')]


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    c.world = rot('z', p['body']); c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 28, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist'])
    at = lambda v: o + B @ np.array(v, float)
    tw = lambda v: o + T @ np.array(v, float)

    for foot, s in ((p['footF'], -1), (p['footN'], 1)):       # long legs in heavy boots
        foot = np.array(foot, float); hip = at((0, 0, 4.4 * s)); k, e = ik(hip, foot + (-1, 6, 0), 13, 12, (1, .2, .25 * s))
        c.tube([hip, k], [4.4, 3.2], 'tights'); c.tube([k, e], [3.1, 2.6], 'tights')
        c.tube([lerp(k, e, .45), e], [3.8, 4.0], 'boot'); c.hull(foot + (2, 3.0, 0), slab(6.4, 3.0, 4.0, 1.8), 'boot'); c.hull(foot + (2, .9, 0), slab(6.8, 1.1, 4.4, .4), 'cy1' if s > 0 else 'cy0')
        c.blob(k + (1.6, 0, 0), (2.4, 3.0, 3.0), 'mustard' if s > 0 else 'jade')

    def arm(hand, s):
        sh = tw((0, 18, 9.5 * s)); hand = o + B @ (np.array(hand, float) - (0, 28, 0)); el, hand = ik(sh, hand, 12, 12.5, (-.5, -.8, .5 * s)); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6)
        a, b = ('plum', 'mustard') if s > 0 else ('jade', 'jade')
        c.blob(sh, (5.0, 4.8, 4.6), a); c.tube([sh, el], [4.6, 4.4], a); c.tube([el, lerp(el, hand, .72)], [4.4, 5.2], b); c.tube([lerp(el, hand, .72), lerp(el, hand, .78)], [5.4], 'black')
        c.blob(hand + d, (2.9, 2.7, 2.7), 'skin')
        return hand, d
    fh, fd = arm(p['handF'], -1)
    c.tube([fh + fd * 2, fh + fd * 5.5], [1.4, 1.0], 'skin')

    F = T @ rot('y', -24 + p['turn']) @ rot('z', -p['nod']); hd = tw((3.5, 33, 0)); h = lambda v: hd + F @ np.array(v, float)
    ends = []
    def strands(front):                                       # her hair knows what she wants before she does
        for i, (y, z, L, mat) in enumerate(STRANDS):
            if (i >= 4) != front: continue
            root = h((-5.5 + .25 * y, y, z)); w = np.sin(2 * np.pi * p['wave'] + i * 1.7); sd = z / 8
            fall = [root, root + (-9, 5 + 1.2 * w, 2 * sd), root + (-14 - 2 * w, -L * .5, 5 * sd), root + (-9 - 3.0 * w - i % 3 * 2.4, -L, 7 * sd)]
            up = [root, root + (-12, 9, 3 * sd), root + (-17 + 2 * w - i % 4 * 2, 13 + 3 * i, 9 * sd), root + (-6 + 4 * w - i * 1.2, 15 + 3.4 * i, 12 * sd)]
            out = [root, root + (-10, 13 + i, 3 * sd), root + (12, 23 + 2 * i, 8 * sd), root + (27 + (i * 5) % 9, 3 + 3.4 * (i - 3), 9 * sd)]
            q = [lerp(lerp(a, b, p['rise']), k, p['reach']) for a, b, k in zip(fall, up, out)]
            s = bezier(q, 13); c.tube(s, [1.9, 1.8, 1.6], mat); d = s[-1] - s[-2]; d /= np.linalg.norm(d) + 1e-6
            c.tube([s[-1], s[-1] + d * 2.4], [2.4], 'black'); tip = s[-1] + d * 4.6; hue = 'cy' if mat == 'wire1' else 'mg'
            if p['charge'] > 0: orb(c, tip, 1.5 + 1.7 * p['charge'], hue)
            else: c.blob(tip, 1.3, 'chrome')
            ends.append(tip)
    strands(False)

    # a jacket sewn from five others
    c.hull(tw((0, 1, 0)), drum(3.4, 6.6, 12), 'tights', R=T)
    c.hull(tw((-.5, 11, 0)), slab(6.8, 9.2, 9.2, 3.4), 'jade', R=T)
    c.hull(tw((6.2, 13, -4.6)), slab(.9, 6.0, 3.6, .4), 'mustard', R=T); c.hull(tw((6.0, 6.0, 4.8)), slab(.9, 3.6, 3.6, .4), 'plum', R=T); c.hull(tw((-1, 13, 9.2)), slab(4.0, 4.6, .8, .4), 'mustard', R=T); c.hull(tw((0, 5, 9.0)), slab(5.4, 2.4, .8, .4), 'boot', R=T)
    for y in (5, 9, 13, 17): c.dot(tw((7.4, y, .4)), 1, 2, hexc('c8f8f0'))
    c.hull(tw((-.4, 1.8, 0)), drum(1.3, 9.4, 12), 'black', R=T)
    c.tube([tw((.5 + 5.6 * np.cos(a), 21.4 - np.cos(a), 6.8 * np.sin(a))) for a in np.linspace(0, 2 * np.pi, 17)], [2.6], 'plum')
    c.tube([tw((1, 21, 0)), hd + (0, -5, 0)], [2.8], 'skin')

    c.blob(h((-1.4, 2.4, 0)), (8.8, 9.0, 9.2), 'black', R=F)                                 # shaved, except for the sockets
    c.blob(h((1.2, .2, 0)), (8.4, 8.6, 8.2), 'skin', R=F); c.blob(h((4.4, -4.6, 0)), (4.6, 3.6, 4.6), 'skin', R=F)
    c.tube([h((7.0, 7.6, 6)), h((8.8, 8.0, 1)), h((7.6, 8.2, -6))], [2.4, 2.9, 2.0], 'wire2')
    for z, g in ((4.6, 3.7), (-4.3, 3.5)): c.hull(h((8.0, 8.2, z)), disc(1.7, g, 12), 'black', R=F); c.hull(h((9.2, 8.2, z)), disc(1.2, g - 1.1, 12), 'cy1', R=F); c.dot(h((10.6, 9.0, z)), 1, 1, hexc('ffffff'))
    ink = hexc('28103c')
    for z in (4.4, -3.6):
        q = h((9.0, .8, z))
        if p['eyes'] == 'shut': c.dot(q, 4, 1, ink); continue
        c.dot(q, 3, 4, ink); c.dot(q, 1, 2, hexc('50f0e0'), dy=1)
        if p['eyes'] == 'fierce': c.dot(q, 4, 1, ink, dy=-3, dx=-1 if z > 0 else 0)
    c.dot(h((8.8, -4.8, .4)), 3, 1 + int(2 * p['jaw']), hexc('8c2444')); c.dot(h((7.2, -2, 6.6)), 2, 1, hexc('f08078'))
    c.blob(h((0, -.5, 8.4)), (2.2, 2.6, 1.2), 'mustard')
    strands(True)
    near, nd = arm(p['handN'], 1)
    c.tube([near + nd * 2, near + nd * 5.5 + (0, -1.5 * p['key'], 0)], [1.4, 1.0], 'skin')

    k = p['screen']; mid = lerp(near, fh, .5) + (11, 8, 0)
    if k > .1:                                                # a screen of light between her hands
        S = rot('y', -8) @ rot('z', 16)
        c.hull(mid, slab(.5, 7.4 * k, 10.5 * k, .4), 'cy0', R=S); c.hull(mid + (-.8, 0, 0), slab(.5, 7.4 * k, 10.5 * k, .4), 'cy0', R=S)
        for i in range(4):
            y = 4.6 - 3 * i; L = (3.6, 6.4, 2.6, 5.0)[(i + int(p['phase'] * 6)) % 4]
            a, b = mid + S @ np.array([1.4, y * k, 8 * k]), mid + S @ np.array([1.4, y * k, (8 - 2 * L) * k]); c.tube([a, b], [.75], 'cy2' if i % 2 else 'cy1')
    tip = mid
    if p['reach'] > .5: tip = np.mean(ends, 0)
    if p['shot'] > 0:
        orb(c, tip + (4, 0, 6), 6.5 * p['shot'], 'cy')
        for i in range(7): a = i * .9 + p['shot'] * 2; c.blob(tip + (4 + 13 * np.cos(a), 11 * np.sin(a), 6), 1.5 * p['shot'], 'mg1' if i % 2 else 'cy1')
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=CYAN); ax = axes(c, H, OX, OY)
    return img, twin, dict(hilt=ax(mid), tip=ax(tip), off=ax(tip))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # she types, her hair looks around
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, .6 * s, 0), lean=6 + s, wave=t, phase=t, key=float(i % 2), handN=(17, 35 + 1.2 * (i % 2), 13), handF=(21, 39 + 1.2 * ((i + 1) % 2), -10), nod=6 + 2 * k, eyes='shut' if i == 4 else 'open'))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-4, -1, 0), lean=-3, rise=1, wave=.2, handN=(18, 40, 15), handF=(21, 46, -12), nod=-4, eyes='fierce', charge=1, screen=1.25, footN=(-11, 0, 8), footF=(7, 0, -7))
    F['gather'] = [mix(idle, a, t) | dict(eyes='fierce', charge=u, wave=.1 + .13 * i, phase=i / 4, key=float(i % 2)) for i, (t, u) in enumerate(((.4, 0.), (.75, .25), (1, .6), (1, 1.)))]
    b = pose(pos=(7, -2, 0), lean=16, twist=12, rise=1, reach=1, wave=.4, handN=(29, 47, 10), handF=(-6, 28, -14), nod=-8, jaw=.6, eyes='fierce', charge=1, screen=0, shot=1, footN=(-9, 0, 8), footF=(16, 0, -7))
    F['cast'] = [b, b | dict(shot=.55, wave=.55), mix(b, idle, .45) | dict(shot=0, eyes='fierce', charge=.3, screen=0), mix(b, idle, .8) | dict(charge=0, shot=0)]
    F['wind'], F['slash'] = F['gather'], F['cast']
    hurt = pose(pos=(-7, 0, 0), lean=-18, twist=-10, handN=(12, 50, 18), handF=(15, 54, -16), nod=-18, rise=.45, wave=.7, jaw=1, eyes='shut', screen=0, footF=(8, 6, -7), footN=(-8, 0, 7))
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', screen=0)]
    d1 = pose(pos=(-3, -13, 0), lean=22, handN=(17, 14, 15), handF=(20, 16, -12), nod=24, rise=.2, wave=.3, eyes='shut', screen=0, footN=(-15, 0, 9), footF=(-9, 0, -8))
    d2 = pose(pos=(0, 0, 0), body=-80, shift=(-34, 8, 0), lean=0, handN=(9, 60, 16), handF=(12, 66, -12), nod=-4, rise=.75, wave=.1, eyes='shut', screen=0, footN=(-2, 1, 7), footF=(1, 0, -6))
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, mix(d1, d2, .6) | dict(eyes='shut'), d2]
    return F
