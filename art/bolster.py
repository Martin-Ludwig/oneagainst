"""Old Bolster: the oldest of the dead has bought every pillow there was. He wears them all, tied on with bed linen, and has
not slept for a minute. In his fist he swings the largest of them, on his nose sits his night cap."""
import numpy as np
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot, slab
from graveyard import BONE, MIST, R, axis, pose as make

MATS = BONE | {
    'skin':  (R('24304c', '4a6478', '7c9c9c', 'b4ccb8', 'e8f0d8'), .3),
    'far':   (R('1c2440', '38485e', '5c7680', '88a098', 'b0c0ac'), .2),
    'white': (R('5c6088', '9c9cbc', 'd0cce0', 'f0ece8', 'fffff4'), .1),
    'cream': (R('6c5870', 'ac9498', 'dcc8b4', 'f4e8cc', 'fffce8'), .1),
    'blue':  (R('2c3c74', '4c68a4', '7c9ccc', 'b0ccec', 'e0f0ff'), .1),
    'plum':  (R('3c2458', '643c80', '946cac', 'c49cd4', 'ecd4f4'), .1),
    'rope':  (R('54382c', '94683c', 'd0a058', 'f4d890'), .2),
    'eye':   (R('c87818', 'f8c02c', 'ffe868', 'fffcd0'), 0, .22),
    'down':  (R('b8b4d4', 'f0ecf4', 'ffffff'), 0, .1),
}
W, H, OX, OY = 208, 150, 106, 10
SIZE = (W, H, OX, OY)
INK = hexc('241834')

BASE = dict(pos=(0, 0, 0), lean=4, puff=1.0, nod=0, jaw=.1, eyes='tired', handN=(2, 33, 28), handF=(26, 34, -20), club=152, footN=(-12, 0, 12), footF=(8, 0, -10), cap=0.0, down=0.0, phase=0.0, sink=0.0)


def pose(**kw): return make(BASE, **kw)


def pillow(c, at, size, mat, Q, stripe=None):
    """Thick in the middle, with four ears."""
    at = np.array(at, float); x, y, z = size; g = lambda v: at + Q @ (np.array(v, float) * (x, y, z))
    c.blob(at, (x * .98, y * .94, z), mat, R=Q)
    for s in (-1, 1):
        c.blob(g((.42 * s, 0, 0)), (x * .55, y * .86, z * .82), mat, R=Q, new=False)
        for u in (-1, 1): c.tube([g((.6 * s, .55 * u, 0)), g((1.04 * s, 1.0 * u, 0))], [min(x, y) * .34, min(x, y) * .10], mat, new=False)
    if stripe:
        for k in (-.5, 0, .5): c.tube([g((k, v, np.sqrt(max(0, 1 - k * k - v * v * .9)) * 1.02)) for v in np.linspace(-.72, .72, 7)], [min(x, y) * .05 + .3], stripe, new=False)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=30, pitch=9, mirror=True); c.shift = np.array([0, 0., 0.])
    P = np.array(p['pos'], float); hip = np.array([-2, 20 - p['sink'], 0]) + P; T = rot('z', -p['lean']); f = p['puff']; b = lambda v: hip + T @ (np.array(v, float) * (f, 1, f))

    def leg(foot, s, mat):
        foot = np.array(foot, float); h = hip + (2, 0, 9 * s); k, a = ik(h, foot + (-1, 5, 0), 10, 10, (1, .4, .3 * s)); c.tube([h, k, a], [5, 3.8, 3], mat)
        c.blob(foot + (3, 2.4, 0), (7.4, 2.8, 4.6), 'plum' if s > 0 else 'far'); c.blob(foot + (8.6, 4.4, 0), 2.2, 'white')           # slippers with a bobble
    leg(p['footF'], -1, 'far')

    def arm(hand, s, mat):
        sh = b((4, 34, 17 * s)); hand = np.array(hand, float) + P; el, hand = ik(sh, hand, 19, 18, (-1, -.2, .7 * s)); c.tube([sh, el], [5, 3.6], mat); c.blob(el, 3.7, mat); c.tube([el, hand], [3.4, 3.2], mat); c.blob(hand, (4.8, 4.6, 4.4), mat)
        e = hand - el; e = e / (np.linalg.norm(e) + 1e-6)
        for z in (-2.4, 0, 2.4): c.tube([hand + e * 2 + (0, 1, z), hand + e * 5.4 + (1.6, -1.6, z)], [1.6, 1.2], mat)
        return hand + e * 3
    far = arm(p['handF'], -1, 'far')
    leg(p['footN'], 1, 'skin')

    # one pillow above the other, all around him
    c.blob(b((0, 18, 0)), (19 * f, 23, 18 * f), 'far')
    for (x, y, z), size, mat, a, tip, stripe in (((-15, 27, -4), (8, 15, 14), 'cream', 0, 10, None), ((-12, 8, 6), (9, 12, 14), 'blue', 20, 8, 'white'), ((10, 34, -9), (13, 9, 9), 'plum', -20, -10, None),
                                                 ((3, 7, 14), (18, 10, 8), 'white', 4, 0, 'blue'), ((13, 12, 3), (8, 12, 13), 'cream', 80, 4, None), ((-4, 24, 16), (15, 10, 8), 'plum', -8, 6, 'white'), ((13, 27, 5), (8, 10, 13), 'white', 76, -6, None), ((-3, 38, 10), (16, 8, 11), 'blue', -4, -4, None)):
        pillow(c, b((x, y, z)), np.array(size) * (1 + .4 * (f - 1)), mat, T @ rot('z', tip) @ rot('y', a if abs(a) < 60 else 0) @ (rot('y', 90) if abs(a) > 60 else np.eye(3)), stripe)
    for y, r in ((16.4, 21.4), (31, 20.6)):                                                                                     # torn sheets hold them together
        c.tube([b((r * 1.02 * np.cos(a), y + 1.6 * np.sin(3 * a), (r + 3) * np.sin(a))) for a in np.linspace(-.6, 3.0, 15)], [1.7], 'rope')
    k = b((15, 16, 17)); c.blob(k, 3, 'rope'); [c.tube([k, k + d], [1.6, 1], 'rope') for d in ((3, -7, 2), (-4, -7, 3))]

    # the head, tired for a hundred years
    F = T @ rot('z', -p['nod']) @ rot('y', -18); hc = b((7, 51, 0)); h = lambda v: hc + F @ np.array(v, float); j = p['jaw']
    c.tube([b((2, 40, 0)), hc], [7, 6], 'far'); c.blob(hc, (12.4, 11.4, 12), 'skin', R=F)
    c.blob(h((8.4, -4.4 - 2.5 * j, 0)), (4.6, 2.2 + 4 * j, 6), 'hole', R=F); c.blob(h((6, -8.4 - 5.4 * j, 0)), (7, 3, 7.4), 'skin', R=F)
    for z in (-3.6, 0, 3.6): c.tube([h((11.8 - .06 * z * z, -2.6, z)), h((12 - .06 * z * z, -5, z))], [1.2, .8], 'bone')
    c.blob(h((12.8, .6, 0)), (2.8, 2.4, 2.6), 'skin', R=F)
    for z in (5, -5):
        c.blob(h((9.2, 4, z)), (3.2, 4.6, 4.4), 'far', R=F)
        if p['eyes'] == 'shut': c.dot(h((12.4, 3, z)), 5, 1, INK); continue
        c.blob(h((10, 4, z)), (2.8, 3.6, 3.6), 'eye', R=F); c.dot(h((12.8, 3.4, z)), 2, 3, INK)
        lid = 5.4 if p['eyes'] == 'tired' else 7.4; slant = 0 if p['eyes'] == 'tired' else 2.2 * (1 if z > 0 else -1); c.tube([h((12, lid - .5 - slant * .4, z - 4)), h((12.6, lid + .3, z)), h((12, lid - .5 + slant * .4, z + 4))], [1.9], 'skin')
        c.blob(h((10.8, -.6, z)), (1.8, 1.2, 3.4), 'plum', R=F)                                                                     # bags under his eyes
    for s in (-1, 1): c.tube([h((-1, 2, 11 * s)), h((-4, 5, 17 * s))], [3, 1], 'skin' if s > 0 else 'far')
    q = p['cap']; tip = h((-21 - 3 * q, 9 + 15 * q, 6)); c.tube(bezier([h((0, 9, 0)), h((-4, 24 + 4 * q, 0)), h((-16, 24 + 8 * q, 3)), tip], 11), [11.6, 9, 6.4, 4, 2.4], 'plum'); c.tube([h((11.4 * np.cos(a), 7.6, 11.4 * np.sin(a))) for a in np.linspace(0, 6.283, 17)], [2.8], 'white'); c.blob(tip, 4, 'white')

    near = arm(p['handN'], 1, 'skin'); Q = rot('z', p['club']); d = Q @ np.array([1., 0, 0])
    big = near + d * 25; pillow(c, big, (20, 13, 8), 'white', Q, 'blue'); c.tube([near - d * 1, near + d * 8], [4.6, 5.4], 'white')
    if p['down']:                                                                                                                 # feathers everywhere
        r = np.random.default_rng(4)
        for i in range(26): a, u = r.uniform(0, 6.283), (r.random() + p['phase']) % 1; l = 16 + 44 * u; c.blob(big + (l * np.cos(a), l * np.sin(a) * .7 - 8 * u * u, r.uniform(-9, 14)), (2.4 * (1 - .5 * u) * p['down'], 1.1, 1.2), 'down', R=rot('z', r.uniform(0, 180)))
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=MIST); ax = axis(c, W, H, OX, OY); return img, twin, dict(hilt=ax(near), tip=ax(near + d * 44), off=ax(far))


def frames():
    F = {}; F['idle'] = []
    for i in range(6):                                                                                                            # he nods off, and never quite
        t = i / 6; s = np.sin(2 * np.pi * t); F['idle'].append(pose(puff=1 + .018 * s, nod=3 + 5 * (i in (3, 4)) + s, eyes='shut' if i == 4 else 'tired', handN=(2, 33 + s, 28), handF=(26, 34 + s, -20), club=152 + 2 * s, cap=.1 * s))
    idle = F['idle'][0]; go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    back = pose(pos=(-7, 0, 0), lean=-9, handN=(-14, 56, 26), handF=(28, 40, -20), club=118, jaw=.4, eyes='angry', nod=-6, cap=.4); F['wind'] = go(back, eyes='angry')
    hit = pose(pos=(10, 0, 0), lean=20, handN=(38, 24, 22), handF=(6, 34, -22), club=-14, jaw=.8, eyes='angry', footF=(17, 0, -10), cap=.9, down=.8, phase=.1)
    F['slash'] = [hit | dict(handN=(34, 46, 24), club=40, down=0), hit, mix(hit, idle, .4) | dict(eyes='angry', phase=.4, down=.6), mix(hit, idle, .75) | dict(phase=.7, down=.3)]
    low = pose(pos=(-9, 0, 0), lean=10, sink=5, handN=(-10, 26, 28), club=172, eyes='angry', jaw=.3, puff=1.05); F['draw'] = go(low, eyes='angry')
    ram = pose(pos=(14, 0, 0), lean=26, handN=(40, 34, 20), club=2, footF=(20, 0, -10), eyes='angry', jaw=.9, cap=1, puff=1.04); F['stab'] = [ram, ram | dict(jaw=.7, down=.5), mix(ram, idle, .4) | dict(eyes='angry'), mix(ram, idle, .75)]
    over = pose(pos=(-2, 2, 0), lean=-12, handN=(-16, 66, 22), handF=(18, 66, -20), club=104, eyes='angry', jaw=1, nod=-12, cap=.8, puff=1.08); F['gather'] = go(over, eyes='angry')
    slam = pose(pos=(8, -2, 0), lean=24, sink=3, handN=(37, 15, 20), handF=(35, 22, -16), club=-18, eyes='angry', jaw=1, footF=(15, 0, -10), cap=1.2, down=1.2, phase=.05)
    F['cast'] = [slam, slam | dict(phase=.3), slam | dict(phase=.55, down=.9), mix(slam, idle, .6) | dict(phase=.8, down=.5)]
    roar = pose(pos=(-3, 3, 0), lean=-6, handN=(-18, 52, 32), handF=(28, 60, -26), club=128, eyes='angry', jaw=1.2, nod=-16, puff=1.14, cap=.9); F['summon'] = [mix(idle, roar, t) | dict(eyes='angry') for t in (.3, .65, .88, 1)]
    burst = roar | dict(puff=1.22, down=1.3, phase=.1); F['erupt'] = [burst, burst | dict(phase=.35, puff=1.12), burst | dict(phase=.6, puff=1.05, down=1.), mix(burst, idle, .5) | dict(phase=.8, down=.6), mix(burst, idle, .8) | dict(down=.3, phase=.95)]
    hurt = pose(pos=(-8, 1, 0), lean=-14, handN=(-8, 40, 28), handF=(18, 46, -22), club=140, eyes='shut', jaw=.8, nod=-14, cap=.8, puff=.95, down=.7, phase=.2); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', down=.4, phase=.6)]
    d1 = pose(pos=(-4, 0, 0), lean=2, sink=10, handN=(20, 14, 26), handF=(22, 18, -20), club=20, eyes='shut', nod=14, footN=(-6, 0, 14), footF=(16, 0, -12)); d2 = d1 | dict(sink=15, nod=30, lean=8, handN=(24, 8, 26), handF=(26, 10, -20), club=4, jaw=.4, puff=1.06)      # asleep at last
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(jaw=.55, puff=1.09)]
    return F


if __name__ == '__main__':
    from PIL import Image
    fr = frames(); keys = list(fr); see = Image.new('RGBA', (W * 4, H * len(keys)), '#50507c')
    for y, k in enumerate(keys):
        for x, p in enumerate(fr[k][:4]): i = Image.fromarray(draw(p)[0]); see.alpha_composite(i, (x * W, y * H))
    see.save('/tmp/art/bolster.png')
