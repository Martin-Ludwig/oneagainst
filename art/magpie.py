"""Baron Magpie: a ball on two thin legs, with a tail of price tags.

He wears nothing in teal and nothing in red: those belong to others. His plumage is his tailcoat, the violet vest does
not close over the belly, and one of its buttons is made of wood.
"""
import copy
import numpy as np
from raster import SS, Canvas, bezier, hexc, ik, lerp, mix, rot, slab

R = lambda *c: [hexc(x) for x in c]
MATS = {
    'black': (R('07061a', '100e2a', '1a1742', '302a68', '6a5cc4'), .5, -.13),                # with a violet sheen
    'wing':  (R('0c0a22', '1a163e', '2e2868', '5044a0', '9084e4'), .5, -.07),
    'white': (R('6c6490', 'a8a0c0', 'dcd6e4', 'f8f4f4', 'ffffff'), .2, .24),
    'vest':  (R('2a1240', '482066', '6e3894', '9a5cc0', 'd098ec'), .4),
    'gold':  (R('5c3418', '9c6424', 'dca03c', 'f8d468', 'fff8c8'), .7),
    'wood':  (R('3c2018', '6c4028', 'a06c40', 'c89460', 'e8c090'), .1, .10),
    'beak':  (R('14101c', '2c2636', '524a60', '8c849c', 'd8d0e0'), .7),
    'mouth': (R('3c1838', '5c2848'), 0),
    'leg':   (R('1c1420', '3c2c38', '6c5058', 'a07c74'), .3),
    'tag':   (R('7c6450', 'b09470', 'd8c090', 'f0deb0', 'fcf0cc'), .1, .02),
    'coat':  (R('1c2c3c', '2c4458', '44647c', '6c94a8'), .1, .03), 'coatl': (R('24384c', '3c5870', '5c8098', '90b8c8'), .15, .05),
    'cord':  (R('6c4420', 'b07c38', 'e8bc60'), .2),
    'glass': (R('b8b0d8', 'e4e0f4', 'ffffff'), .3, .3),
}
W, H, OX, OY = 176, 112, 78, 9
SIZE = (W, H, OX, OY)

BASE = dict(
    pos=(0, 0, 0), lean=0, squash=1.0, turn=0, nod=0, beak=0.0, eyes='open', look=(0, 0),
    handN=(7, 27, 30), handF=(20, 34, -25), gavel=(132, 0), held='gavel', spread=0.0,        # spread: wings open for flight
    footN=(2, 0, 8), footF=(3, 0, -8), tip=0.0,                                               # tip: on his toes
    reach=13, tail=0.0, fan=0.0, up=0.0, phase=0.0, tags=4,
)


def pose(**kw):
    p = copy.deepcopy(BASE); p.update(kw); return p


def tag(c, at, d, n, marks, size=1.0):
    """A price tag that hangs along d: two corners are cut, there is a hole in it, and somebody has written on it."""
    d = d / np.linalg.norm(d); s = np.cross(n, d); s /= np.linalg.norm(s); q = lambda u, v: at + (d * u + s * v) * size
    c.poly([q(0, -1.2), q(0, 1.2), q(3.0, 4.0), q(10, 4.0), q(10, -4.0), q(3.0, -4.0)], 'tag', normal=n)
    f = c.toward(.6)
    marks += [(q(2.4, 0) + f, 1, hexc('5c3418')), (q(5.4, 0) + f, 3, hexc('8c70a0')), (q(8.0, 0) + f, 2, hexc('8c70a0'))]


def draw(p, left=True):
    ox = W - OX if not left else OX
    c = Canvas(W, H, ox, OY, yaw=38, pitch=8, mirror=left)
    q = p['squash']; a0 = 2 * np.pi * p['phase']
    mid = np.array([0, 35.5 + 4 * p['tip'], 0]) + np.array(p['pos'], float)
    T = rot('z', -p['lean']) @ rot('y', p['turn'])
    at = lambda v: mid + T @ (np.array(v, float) * (1 + (1 - q) * .6, q, 1 + (1 - q) * .6))

    marks = []
    # the tail: three strings of tags, each lies on the one below
    for k, (z, base) in enumerate(((-7, 10), (0, 24), (7, 2))):
        pt = at((-21, -4 + base * .25, z)); a = np.radians(180 - (base - 6 + p['up'] * 34 + p['fan'] * (k - 1) * 16)); step = 11.2; pts = [pt]
        for i in range(int(p['tags'])):
            w = 5 * np.sin(a0 - i * .8 + k) + p['tail'] * 5 * i
            b = a + np.radians(w + i * (3.4 if p['up'] < .5 else -2)); d = np.array([np.cos(b), np.sin(b), .10 * np.sign(z) * (1 + p['fan'])])
            tag(c, pt, d, np.array([.25, .55, .8]), marks, 1.0 + .04 * i); pt = pt + d * step; pts.append(pt - d * 1.2)
        c.tube([v - c.toward(.8) for v in pts], [.75], 'cord')

    # thin legs in spats, with long toes
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        f = np.array(foot, float); f[1] += 3.6 * p['tip']; hip = at((-1, -21, 7.5 * s)); ankle = f + np.array([0, 2.4, 0])
        knee, ankle = ik(hip, ankle, 8, 8.5, (-1, 0, 0)); c.tube([hip, knee], [2.6, 1.5], 'black'); c.tube([knee, ankle], [1.3, 1.2], 'leg')
        c.tube([lerp(knee, ankle, .45), ankle], [1.8, 2.4], 'white')
        for dz in (-3.2, 0, 3.2): c.tube([ankle, ankle + np.array([7 - abs(dz) * .4, -1.4 - 3.4 * p['tip'], dz])], [1.4, .8], 'leg', new=dz == -3.2)
        c.tube([ankle, ankle + np.array([-4, -1.4 - 3.0 * p['tip'], 0])], [1.2, .7], 'leg', new=False)

    def arm(hand, s):
        """A wing for an arm. Its last feathers are fingers, with a ring on each."""
        sh = at((-1, 12, 20.5 * s)); hand = np.array(hand, float) + np.array(p['pos'], float) + (0, 4 * p['tip'], 0)
        el, hand = ik(sh, hand, p['reach'], p['reach'], (-.5, -1, .5 * s)); d = hand - el; d /= np.linalg.norm(d); down = np.array([-.35, -1, 0]); k = p['spread']
        c.tube([sh, el, hand], [6.4, 5.4, 3.6], 'wing')
        c.blob(lerp(sh, el, .3) + np.array([0, 1, 1.5 * s]), (6.4, 5.4, 4.0), 'white')                       # the white patch on the shoulder
        n = 6
        for i in range(n):                                                                                  # flight feathers
            t = i / (n - 1); b = lerp(sh, el, .4 + t * 1.2) if t < .5 else lerp(el, hand, (t - .5) * 2)
            ln = 7 + 3 * np.sin(np.pi * t) + 13 * k * (.5 + t); dd = lerp(down, down + d * .9 * t + np.array([-.5 * (1 - t), 0, 0]) * k, 1); dd /= np.linalg.norm(dd)
            c.tube([b, b + dd * ln * .6, b + dd * ln], [3.0, 2.7, .9], 'black' if i % 2 else 'wing')
        for i, z in enumerate((-2.4, 0, 2.4)):                                                              # fingers
            e = hand + d * (5.4 - abs(z) * .4) + np.array([0, -1.0 * abs(z) * .3, z]); c.tube([hand + np.array([0, 0, z * .7]), e], [2.2, 1.2], 'wing'); c.blob(lerp(hand, e, .55), 1.9 if i != 1 else 2.1, 'gold')
        return hand, d

    far, df = arm(p['handF'], -1)

    # the ball
    c.blob(at((-1.5, 0, 0)), (24.5, 24.5 * q, 24.5), 'black', R=T)
    c.blob(at((3.2, -3.6, 0)), (21.6, 20.6 * q, 22.4), 'white', R=T)
    bl = lambda az, el_, r=1.0: at(np.array([3.2, -3.6, 0]) + np.array([np.cos(el_) * np.cos(az) * 21.6, np.sin(el_) * 20.6, np.cos(el_) * np.sin(az) * 22.4]) * r)
    # a vest that gave up long ago: two halves that do not meet
    for s in (-1, 1):
        for az in np.linspace(.66, 1.9, 26):
            top = .60 - 1.1 * max(0, .95 - az); c.tube([bl(az * s, e, .975) for e in np.linspace(-.62 - .25 * max(0, az - .9), top, 9)], [2.3], 'vest', new=az == .66)
        c.tube([bl(.66 * s, e, 1.02) for e in np.linspace(-.62, .30, 9)], [1.15], 'gold')
    for i, e in enumerate((-.52, -.16, .20)):
        b = bl(.76, e, 1.09)
        if i == 1:                                                                                          # this one is wood
            c.blob(b, 2.9, 'wood'); c.dot(b + c.toward(4), 1, 1, hexc('3c2018'), dx=-1); c.dot(b + c.toward(4), 1, 1, hexc('3c2018'), dx=1)
        else: c.blob(b, 2.2, 'gold')
    for z in np.linspace(-.62, .62, 14): c.blob(bl(z, -.16, 1.03), .75, 'cord', new=z < -.6)                    # and only a cord holds it

    if p.get('cloak'):                                                                                      # a dark coat over all of it, and nobody is fooled
        for az in np.linspace(1.25, 5.03, 34): c.tube([at(np.array([0, 13, 0]) + np.array([np.cos(az) * 15, 0, np.sin(az) * 16])), at(np.array([-1, -2, 0]) + np.array([np.cos(az) * 27, 0, np.sin(az) * 28])), at(np.array([-1, -23, 0]) + np.array([np.cos(az) * 25, 0, np.sin(az) * 27]))], [3.4, 3.4, 3], 'coat' if int(az * 9) % 3 else 'coatl', new=False)
        c.tube([at((0, 15, 0)) + T @ np.array([np.cos(a) * 17, 0, np.sin(a) * 18]) for a in np.linspace(.6, 5.7, 22)], [3.6], 'coatl'); c.tube([at((14, 14, 11)), at((17, 13, 3))], [1.2], 'gold')
    # head and beak grow out of the ball
    Hd = T @ rot('z', -p['nod']) @ rot('y', -12); hc = at((5.5, 25.5, 0)); h = lambda v: hc + Hd @ np.array(v, float)
    c.tube([at((2, 12, 0)), hc], [17, 13.5], 'black'); c.blob(hc, (14.6, 13.2, 14.4), 'black', R=Hd, new=False)
    c.tube([h((-4, 11.5, 0)), h((-9, 17.5, 0)), h((-15, 18.5, 0))], [3.4, 2.2, .7], 'black'); c.tube([h((-1, 12, 0)), h((-4, 19, 1)), h((-8, 22, 1))], [3.0, 1.9, .6], 'black')
    for s in (-1, 1): c.hull(at((21.5, 12.0, 0)) + T @ np.array([0, 0, 4.4 * s]), [((0, 0, s), 4.2), ((0, 0, -s), 4.2), ((1, 0, 0), 1.7), ((-1, 0, 0), 1.7), ((0, .85, -.5 * s), 2.0), ((0, -.85, -.5 * s), 2.0)], 'gold', R=T)
    c.blob(at((22.6, 12.0, 0)), (1.8, 2.2, 2.0), 'gold')
    o = p['beak']; up = lambda v: h((11, -1, 0)) + Hd @ rot('z', 10 * o) @ np.array(v, float); lo = lambda v: h((11, -3, 0)) + Hd @ rot('z', -26 * o) @ np.array(v, float)
    if o > .12: c.blob(h((13, -2.4, 0)), (5.0, 2.4 + 2 * o, 3.8), 'mouth', R=Hd)
    c.tube([lo((0, -1.2, 0)), lo((7, -1.6, 0)), lo((13, -1.8, 0))], [3.6, 2.4, .7], 'beak')
    c.tube([up((0, .8, 0)), up((8, .8, 0)), up((15, -1.6, 0)), up((18, -4.0, 0))], [4.6, 3.6, 2.0, .6], 'beak')
    ink, lid = hexc('181028'), hexc('342c64')
    for s, r in ((-1, 3.6), (1, 4.6)):
        e = h((10.2, 4.4, 7.4 * s)); E = Hd @ rot('y', -34 * s)
        if s > 0:
            c.blob(e - E @ np.array([.6, 0, 0]), (1.4, r + 1.9, r + 1.9), 'gold', R=E)                       # a coin with a hole is his monocle
            c.tube([e + E @ np.array([.5, -r - 1, 1]), e + E @ np.array([-1, -r - 9, 4]), at((13, 9, 17))], [.7], 'cord')
        c.blob(e, (1.7, r, r), 'glass' if s > 0 else 'white', R=E)
        v = e + E @ np.array([2.2, 0, 0]); lx, ly = p['look']
        if p['eyes'] == 'shut': c.dot(v, 5 if s > 0 else 4, 1, ink, dy=1)
        else:
            tall = {'open': 4, 'wide': 3, 'sly': 3}[p['eyes']]; wide = 2 if p['eyes'] == 'wide' else 3
            c.dot(v, wide, tall, ink, dx=int(lx), dy=int(ly)); c.dot(v, 1, 1, hexc('ffffff'), dx=int(lx), dy=int(ly) - 1)
            if p['eyes'] == 'sly': c.dot(v, 7 if s > 0 else 6, 2, lid, dy=-3)

    near, d = arm(p['handN'], 1)
    B = rot('z', p['gavel'][0]) @ rot('x', p['gavel'][1]); g = lambda v: near + d * 3 + B @ np.array(v, float)
    if p['held'] == 'gavel':
        c.tube([g((-4, 0, 0)), g((17, 0, 0))], [1.3], 'wood'); c.blob(g((-4.6, 0, 0)), 1.7, 'gold')
        c.tube([g((18, -6.5, 0)), g((18, 6.5, 0))], [4.2], 'gold')
        for y in (-7, 7): c.tube([g((18, y - .8, 0)), g((18, y + .8, 0))], [5.0], 'gold')
    for v, w, col in marks:                             # only where nothing is in front of the tag
        x, y = c.project(v); y, x = np.clip(int(y * SS), 0, H * SS - 1), np.clip(int(x * SS), 0, W * SS - 1)
        if c.z[y, x] < c.view(v)[2] + 1: c.dot(v, w, 1, col)
    img, twin = c.finish(MATS, front=-1 if left else 1)
    ax = lambda v: [round(float(t), 1) for t in (lambda s: (s[0] - ox, s[1] - (H - OY)))(c.project(v))]
    return img, twin, dict(hilt=ax(near), tip=ax(g((18, 0, 0)) if p['held'] == 'gavel' else near + d * 5), off=ax(far + df * 5))


def frames():
    F = {'idle': []}
    for i in range(8):                                  # he rises on his toes and sinks again, and counts something
        t = i / 8; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(phase=t, squash=1 + .02 * s, tip=max(0, .55 * s), handN=(7, 27 + 1.4 * s, 30), handF=(20 + k, 34 + 1.4 * k, -25), gavel=(132 + 4 * k, 0), nod=1.5 * k))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = pose(pos=(-4, 0, 0), lean=-9, handN=(-2, 56, 25), handF=(26, 30, -18), gavel=(118, 0), eyes='sly', footN=(-4, 0, 9), footF=(8, 0, -8), tip=.6, up=.2)
    F['wind'] = go(back)
    knock = pose(pos=(9, -3, 0), lean=20, squash=.95, handN=(36, 23, 16), handF=(4, 40, -30), gavel=(-24, 0), eyes='sly', beak=.5, footN=(12, 0, 9), footF=(-7, 0, -8), up=.5, phase=.3)
    F['slash'] = [knock, knock | dict(phase=.5), mix(knock, idle, .4) | dict(eyes='sly'), mix(knock, idle, .75)]
    low = pose(pos=(-3, -4, 0), lean=-4, squash=.94, turn=16, handN=(-9, 24, 28), handF=(24, 40, -20), gavel=(200, 0), eyes='sly', footN=(-6, 0, 9), footF=(8, 0, -8))
    F['draw'] = go(low)
    poke = pose(pos=(10, 0, 0), lean=12, turn=-10, handN=(39, 38, 12), handF=(2, 38, -30), gavel=(4, 0), eyes='sly', beak=.7, footN=(13, 0, 9), footF=(-7, 0, -8), up=.4, phase=.4)
    F['stab'] = [poke, poke | dict(phase=.6), mix(poke, idle, .4) | dict(eyes='sly'), mix(poke, idle, .75)]
    # his eye falls on something shiny
    rub = pose(pos=(1, 1, 0), lean=7, handN=(6, 28, 30), handF=(30, 41, -8), gavel=(150, 0), eyes='wide', tip=1, footN=(1, 0, 7), footF=(4, 0, -7), up=.3)
    F['gather'] = go(rub)
    grab = pose(pos=(9, 2, 0), lean=17, handN=(4, 44, 28), handF=(42, 50, -8), gavel=(112, 0), eyes='wide', beak=.8, tip=.6, footN=(12, 0, 9), footF=(-6, 0, -8), up=.7, phase=.5)
    F['cast'] = [grab, grab | dict(phase=.7), mix(grab, idle, .5)]
    # going once: the hammer rises, the tail opens like a fan. Going twice: he leans in. Then it falls
    once = pose(pos=(0, 1, 0), lean=-4, handN=(8, 62, 22), handF=(37, 47, -13), gavel=(104, 0), beak=.6, tip=.8, fan=1, up=.8, eyes='wide')
    twice = pose(pos=(4, 2, 0), lean=8, handN=(4, 63, 21), handF=(39, 55, -10), gavel=(122, 0), beak=1, tip=1, fan=1.5, up=1.15, eyes='sly', footN=(4, 0, 8), footF=(5, 0, -8))
    F['summon'] = [mix(idle, once, .5) | dict(phase=.0)] + [mix(once, once, 0) | dict(phase=t, beak=b) for t, b in ((.2, .7), (.45, .1), (.7, .8))] + [mix(once, twice, .6) | dict(phase=.9)] + [twice | dict(phase=t, beak=b) for t, b in ((.15, 1), (.4, .2), (.7, 1))]
    sold = pose(pos=(7, -5, 0), lean=20, squash=.92, handN=(33, 13, 19), handF=(2, 56, -26), gavel=(-30, 0), beak=1, fan=1.6, up=1.2, eyes='shut', footN=(10, 0, 10), footF=(-6, 0, -9), phase=.2)
    F['erupt'] = [sold, sold | dict(phase=.4), sold | dict(phase=.6, squash=.97), mix(sold, idle, .4), mix(sold, idle, .75)]
    hurt = pose(pos=(-6, 1, 0), lean=-17, handN=(8, 50, 30), handF=(16, 52, -30), gavel=(150, 0), eyes='shut', beak=.9, footN=(6, 5, 8), footF=(2, 0, -8), up=.5, fan=.8, tail=1, phase=.4)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # never beaten: he bows and is off
    bow = pose(pos=(3, -7, 0), lean=30, squash=.96, handN=(26, 14, 22), handF=(-8, 44, -30), gavel=(-10, 0), eyes='shut', footN=(-4, 0, 8), footF=(7, 0, -8), up=1, fan=.7)
    F['down'] = [mix(hurt, bow, .5) | dict(eyes='shut'), bow]
    fly = lambda t, y, **kw: pose(pos=(0, 6, 0), lean=-10, handN=(-3, y, 41), handF=(-3, y + 2, -41), spread=1, held='none', gavel=(30, 0), eyes='wide', beak=.5, footN=(-6, 8, 6), footF=(-9, 10, -6), tip=0, up=-.1, phase=t, **kw)
    F['leap'] = [mix(idle, pose(pos=(-2, -9, 0), lean=12, squash=.88, handN=(-6, 40, 38), handF=(-6, 42, -38), held='none', eyes='wide', footN=(3, 0, 9), footF=(4, 0, -9), spread=.5), .9)] + [fly(.1, 68), fly(.35, 52), fly(.6, 26), fly(.85, 50)]
    return F


def stills():
    """Poses only the pictures of the story need."""
    bow = frames()['down'][1]
    return dict(
        bow=bow | dict(eyes='sly', beak=.4),
        watch=pose(handF=(4, 28, -20), handN=(4, 28, 22), held='none', lean=-4, nod=0, beak=.8, up=.5, fan=.6),
        reach=pose(reach=27, pos=(9, 2, 0), lean=19, handN=(62, 38, 6), handF=(6, 34, -26), held='none', eyes='wide', beak=.5, tip=1, footN=(8, 0, 8), footF=(-3, 0, -8), up=.6),
        sit=pose(pos=(0, -4, 0), lean=-3, squash=.97, handN=(31, 33, 17), handF=(34, 40, -14), held='none', eyes='sly', footN=(15, 9, 8), footF=(16, 7, -8), beak=.3, look=(-1, 0)),
        call=frames()['summon'][3], fly=frames()['leap'][1], idle=frames()['idle'][2],
    )
