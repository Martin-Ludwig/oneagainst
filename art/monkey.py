"""Mirror Monkey: its fur is mirrors. It waves at itself and is glad whenever somebody waves back."""
import numpy as np
from fair import GLOW, INK, R, SHOW, axes, disc, pose as make, shard, sheet, sleepy
from raster import Canvas, bezier, crag, hexc, ik, lerp, mix, rot

MATS = SHOW | {
    'fur':    (R('243868', '40689c', '70a4cc', 'b4e4f4', 'ffffff'), .8, -.06),
    'dim':    (R('20305c', '38588c', '6090b8', '98d0e8', 'e0ffff'), .6),
    'face':   (R('8c4870', 'd08098', 'f8b8b4', 'ffe0d4', 'ffffff'), .1, .08),
}
W, H, OX, OY = 156, 108, 76, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=8, twist=0, handN=(27, 13, 16), handF=(24, 40, -20), glassN=66.0, shardF=80.0, footN=(0, 0, 8), footF=(4, 0, -7), nod=0, turn=0, tail=0.0, ear=0.0,
            eyes='open', body=0, shift=(0, 0, 0), sleep=-1.0, phase=0.0, out=0.0)


def pose(**kw): return make(BASE, **kw)


def looking(c, at, a, size, seen='open'):
    """A hand mirror, with whoever looks into it."""
    D = rot('z', a - 90) @ rot('y', -30); g = lambda v: at + D @ (np.array(v, float) * size)
    c.tube([g((0, -5, 0)), g((0, 5, 0))], [1.7 * size], 'gold'); m = g((0, 14, 0))
    c.hull(m, disc(1.4 * size, 9.4 * size), 'gold', R=D @ rot('y', -60)); f = D @ rot('y', -60) @ np.array([1, 0, 0]) * size
    c.hull(m + f, disc(1.2 * size, 7.2 * size), 'mirror', R=D @ rot('y', -60)); return m + f * 2.6


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=9, mirror=True)
    c.world = rot('z', p['body']) * 1.1; c.stretched = True; c.shift = np.array(p['shift'], float)
    o = np.array(p['pos'], float) + (0, 10, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); at = lambda v: o + T @ np.array(v, float)
    # a tail that ends in a spiral
    w = p['tail']; root = at((-9, 4, 0)); hub = at((-25, 24 + 5 * w, -4)); a0 = -1.9 + .25 * w
    curl = [hub + np.array([np.cos(a0 - t) * (13 - 1.75 * t), np.sin(a0 - t) * (13 - 1.75 * t), 0]) for t in np.linspace(0, 6.4, 26)]
    pts = bezier([root, root + (-8, -5, 0), curl[0] + (8, -3, 0), curl[0]], 6)[:-1] + curl
    for i in range(0, len(pts) - 1, 2): c.tube(pts[i:i + 3], [4.4 - 1.8 * i / len(pts), 4.3 - 1.8 * i / len(pts)], 'fur' if i % 4 else 'dim', new=True)
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float); hip = at((-1, 2, 7 * s)); kn = lerp(hip, foot, .5) + np.array((5, 2, 3 * s)); c.tube([hip, kn, foot + (0, 3, 0)], [5.4, 4.6, 3.6], 'dim' if s < 0 else 'fur'); c.blob(foot + (3.4, 2.4, 0), (6, 2.7, 4), 'face')

    def arm(hand, s):
        sh = at((3, 18, 9 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 12, 12, (-.6, -.7, .6 * s))
        c.tube([sh, el, hand], [4.6, 3.8, 3.6], 'dim' if s < 0 else 'fur'); c.blob(hand, 4.2, 'face'); return hand
    far = arm(p['handF'], -1)
    if p['out'] <= 0: shard(c, far, p['shardF'])
    c.hull(at((0, 10, 0)), crag(5, 13, 14.5, 13, 34, .1), 'fur', R=T); c.blob(at((5, 8.6, 0)), (9.6, 9.8, 9.2), 'face', R=T)
    F = T @ rot('y', -18 + p['turn']) @ rot('z', -p['nod']); hd = at((5, 33, 0)); h = lambda v: hd + F @ np.array(v, float)
    for s in (-1, 1):                                          # ears like the mirrors of a dressing table
        E = F @ rot('y', (24 + 8 * p['ear']) * s); e = h((-3, 6 + p['ear'], 19 * s)); c.hull(e, disc(1.8, 9.6), 'gold', R=E); c.hull(e + E @ np.array([1.4, 0, 0]), disc(1.2, 7.4), 'mirror', R=E)
    c.hull(hd, crag(11, 13.4, 13, 14.6, 36, .1), 'fur', R=F)
    for s in (-1, 1): c.blob(h((8, 2.6, 5.2 * s)), (6.4, 7, 6.2), 'face', R=F, new=s < 0)
    c.blob(h((9.6, -5.4, 0)), (7.4, 5.8, 9.4), 'face', R=F)
    for s in (-1, 1):
        e = h((14.2, 2.8, 5 * s))
        if p['eyes'] == 'shut': c.dot(e, 4, 1, INK)
        else:
            c.dot(e, 3, 5 if p['eyes'] == 'open' else 4, INK); c.dot(e, 1, 2, hexc('b0f4ff'), dx=-1, dy=-1)
            if p['eyes'] == 'fierce': c.dot(e, 5, 1, INK, dy=-3)
    c.tube([h((16.4, -4.6, -4)), h((17.4, -7, 0)), h((16.4, -4.6, 4))], [.8], 'red'); c.poly([h((2, 12, 0)), h((-3, 21, 0)), h((-5, 12, 0))], 'mirror', normal=(.4, .8, .4))
    c.poly([h((0, 11, 3)), h((-2, 17, 7)), h((-5, 10, 6))], 'glass', normal=(.4, .6, .6))
    near = arm(p['handN'], 1); m = looking(c, near, p['glassN'], 1.12)
    if p['eyes'] != 'shut':
        for d in (-2, 2): c.dot(m, 1, 2, INK, dx=d)
    if p['out'] > 0:
        for i in range(5): a = i * 1.257 + p['out']; shard(c, m + np.array([np.cos(a) * 10, np.sin(a) * 13, 5]) * p['out'], 57 * i, .5)
    if p['sleep'] >= 0: sleepy(c, h((4, 12, 6)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(m), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # it waves, and it answers
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, .8 + .8 * s, 0), lean=8 + s, handN=(27, 13 + s, 16), glassN=66 + 5 * k, handF=(24 + 3 * k, 40 - abs(k), -20), shardF=80 - 26 * k, nod=4 * k, tail=.5 * s, ear=.4 * k))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    F['ovation'] = [pose(eyes='shut', handN=(25, 38, 5 + 11 * k), handF=(25, 38, -5 - 11 * k), glassN=92., shardF=90., nod=-6, tail=.6, ear=1., pos=(0, 2, 0)) for k in (1, 0, 1, 0)]                                # it claps with the mirror, and so does the one in it
    a = pose(pos=(-6, -2, 0), lean=-8, twist=-34, handN=(-10, 40, 17), glassN=140, handF=(17, 24, -10), footN=(-9, 0, 9), tail=1, ear=-1, **mad); F['wind'] = go(a)
    b = pose(pos=(11, -1, 0), lean=26, twist=26, handN=(33, 18, 8), glassN=-20, handF=(-6, 24, -15), shardF=130, footN=(-10, 0, 8), footF=(17, 0, -7), tail=-.8, ear=1, **mad); F['slash'] = [b, b | dict(glassN=-36, handN=(32, 13, 8))] + back(b, **mad)
    d = pose(pos=(-5, -3, 0), lean=12, twist=26, handN=(8, 14, 16), glassN=30, handF=(-11, 32, -13), shardF=60, footN=(-9, 0, 8), tail=.9, **mad); F['draw'] = go(d)
    e = pose(pos=(13, -2, 0), lean=28, twist=-28, handN=(-7, 24, 17), glassN=150, handF=(36, 24, -4), shardF=4, footN=(-12, 0, 8), footF=(19, 0, -6), tail=-1, ear=1, **mad); F['stab'] = [e, e | dict(handF=(38, 22, -4))] + back(e, **mad)
    r = pose(pos=(-3, 12, 0), lean=-12, handN=(6, 52, 13), glassN=94, handF=(6, 50, -12), shardF=80, footN=(-9, 8, 8), footF=(5, 13, -7), tail=1.4, ear=-1, **mad); F['raise'] = go(r)
    x = pose(pos=(15, -3, 0), lean=36, handN=(33, 11, 10), glassN=-40, handF=(33, 15, -9), shardF=-30, footN=(-11, 0, 9), footF=(20, 0, -8), tail=-1.2, ear=1, **mad); F['final'] = [mix(r, x, .55) | mad, x, x | dict(tail=-.8)] + back(x, **mad)
    g = pose(pos=(0, -1, 0), lean=-2, handN=(29, 20, 12), glassN=84, handF=(18, 40, -14), nod=-6, tail=.6); F['gather'] = [mix(idle, g, t) | dict(ear=u) for t, u in ((.4, 0), (.8, 1), (1, -1), (1, 1))]
    v = pose(pos=(4, 1, 0), lean=10, handN=(32, 24, 14), glassN=50, handF=(14, 42, -18), tail=-.5, out=.8, **mad); F['cast'] = [v, v | dict(out=1.4)] + back(v, out=0)
    hurt = pose(pos=(-8, 1, 0), lean=-22, handN=(12, 40, 18), glassN=120, handF=(12, 38, -15), shardF=110, footF=(11, 7, -7), eyes='shut', tail=1.5, nod=-12, ear=-1.4); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # it falls asleep on its own picture
    d1 = pose(pos=(-2, -6, 0), lean=2, handN=(17, 9, 14), glassN=40, handF=(14, 8, -12), shardF=-20, footN=(10, 0, 10), footF=(13, 0, -9), eyes='shut', nod=16)
    d2 = pose(pos=(-3, -8, 0), lean=12, handN=(16, 7, 9), glassN=74, handF=(14, 6, -9), shardF=-14, footN=(12, 0, 11), footF=(13, 0, -10), eyes='shut', nod=22, tail=-1.2, ear=.6, sleep=.1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45)]
    return F
