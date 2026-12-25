"""Scrapcat: a stray made of tins and pipes. Its tail is a cable from some shop sign, and there is still current on it."""
import numpy as np
from raster import Canvas, bezier, ik, lerp, mix, rot, slab, hexc
from neon import CYAN, R, STREET, axes, disc, orb, pose as make, sheet

MATS = STREET | {
    'tin':  (R('1c1a3c', '484a74', '8088a8', 'bcc8d4', 'f4fcf8'), .6),
    'teal': (R('0c2838', '185060', '2c8488', '60bcac', 'c0f0d0'), .4),
    'nose': (R('8c2458', 'e0508c', 'ffa0c0'), .3),
}
W, H, OX, OY = 146, 106, 78, 12
SIZE = (W, H, OX, OY)
BASE = dict(hip=(-15, 24, 0), chest=(9, 25, 0), head=(12, 13, 0), nod=0, turn=0, jaw=0.0, ear=0.0, eyes='open',
            fn=(13, 0, 6), ff=(17, 0, -6), bn=(-19, 0, 7), bf=(-13, 0, -6), t1=(-32, 32, 2), t2=(-36, 62, 4), t3=(-14, 66, 2), aim=-28, hot=.45,
            hair=0.0, body=0, shift=(0, 0, 0), shot=0.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=34, pitch=9, mirror=True)
    c.world = rot('x', p['body']); c.shift = np.array(p['shift'], float)
    hip, chest = np.array(p['hip'], float), np.array(p['chest'], float)
    d = chest - hip; a = np.degrees(np.arctan2(d[1], d[0])); B = rot('z', a)

    def leg(top, foot, s, back, mat):
        foot = np.array(foot, float); j = top + B @ np.array([0, -1, 5.6 * s])
        k, e = ik(j, foot + (-2.4 if back else -.6, 4.6, 0), 11.5, 10.5, (1, .2, .1 * s) if back else (-1, .1, .1 * s))
        c.hull(j, disc(2.0, 5.6 if back else 4.8, 10), mat, R=rot('y', 90))
        c.blob(j + (0, 0, 2.0 * s), 1.6, 'rust')
        c.tube([j, k], [3.0, 2.3], 'steel'); c.blob(k, 2.7, 'rust'); c.tube([k, e], [1.9, 1.6], 'chrome')
        c.blob(foot + (.8, 2.1, 0), (4.6, 2.7, 3.5), mat)
        for z in (-1.8, 1.8): c.dot(foot + (4.6, 1.2, z), 1, 2, hexc('141430'))
    leg(chest, p['ff'], -1, False, 'steel'); leg(hip, p['bf'], -1, True, 'steel')

    # the tail: a cable with a plug that spits light
    base = hip + B @ np.array([-9, 5, 0]); q1, q2, q3 = (np.array(p[k], float) for k in ('t1', 't2', 't3'))
    tail = bezier([base, q1, q2, q3], 14); c.tube(tail, [2.3, 2.1, 1.9], 'rubber')
    for i in (3, 6, 9): c.tube([lerp(tail[i], tail[i + 1], t) for t in (.2, .8)], [2.5], 'teal')
    D = rot('z', p['aim']); g = lambda v: q3 + D @ np.array(v, float)
    c.hull(g((3, 0, 0)), disc(4.6, 4.4, 12), 'black', R=D); c.hull(g((8.2, 0, 0)), disc(1.4, 5.2, 12), 'chrome', R=D)
    c.tube([g((-2, 0, 0)), g((-4, 0, 0))], [3.0], 'rust'); muzzle = g((11.5, 0, 0))
    orb(c, muzzle, 1.8 + 3.4 * p['hot'], 'cy')
    if p['shot'] > 0:
        for z in (-1, 1):
            for u, r in ((4, 2.2), (9, 1.6), (15, .9)): c.blob(g((11.5 + u * p['shot'], z * u * .55, z * 2)), r, 'cy1')

    # an old tin for a belly, a lunch box for a chest
    m = lerp(hip, chest, .46)
    c.hull(m, disc(np.linalg.norm(d) * .42, 7.8, 14), 'tin', R=B)
    for u in (-5, -1, 3): c.tube([m + B @ np.array([u, 7.7 * np.cos(t), 7.7 * np.sin(t)]) for t in np.linspace(-.4, 2.4, 9)], [.7], 'steel')
    c.hull(hip + B @ np.array([-1, 0, 0]), slab(8.2, 8.2, 7.4, 3.4), 'rust', R=B)
    c.hull(chest + B @ np.array([1, 0, 0]), slab(8.0, 8.8, 7.6, 3.2), 'teal', R=B)
    c.hull(chest + B @ np.array([1, 1, 7.6]), slab(4.2, 4.0, .7, .4), 'tin', R=B)
    for x, y in ((-2.4, 3.8), (4.4, 3.8), (-2.4, -1.8), (4.4, -1.8)): c.dot(chest + B @ np.array([x, y, 8.6]), 1, 1, hexc('1c1a3c'))
    k = p['hair']                                             # its back bristles with nails
    for i, u in enumerate(np.linspace(.0, 1, 5)):
        r = lerp(hip, chest, u) + B @ np.array([0, 7.6, 0]); c.tube([r, r + B @ np.array([-3 - k, 3.6 + 4.2 * k, 0])], [1.3, .4], 'chrome')

    leg(hip, p['bn'], 1, True, 'rust'); leg(chest, p['fn'], 1, False, 'teal')
    # the head, too large for it
    hd = chest + np.array(p['head'], float); F = rot('y', -26 + p['turn']) @ rot('z', -p['nod']); h = lambda v: hd + F @ np.array(v, float)
    c.tube([chest + B @ np.array([5, 5, 0]), hd + F @ np.array([-3, -4, 0])], [4.6, 4.0], 'rubber')
    c.hull(h((0, 0, 0)), slab(8.6, 8.2, 11.6, 4.2), 'tin', R=F)
    c.hull(h((0, 8.0, 0)), slab(6.2, 1.0, 9.0, .6), 'steel', R=F)
    j = p['jaw']
    c.hull(h((7.4, -3.4, 0)), slab(4.0, 2.7, 5.8, 1.8), 'chrome', R=F)
    if j > 0:
        c.hull(h((6.2, -7.4 - j, 0)), slab(3.8, 1.2 + 2.0 * j, 4.6, .8), 'black', R=F); c.hull(h((5.8, -9.0 - 3.6 * j, 0)), slab(4.4, 1.4, 5.2, .9), 'steel', R=F)
        for z in (-3, 3): c.tube([h((10, -5.4, z)), h((10, -8.8, z))], [1.0, .3], 'chrome')
    c.blob(h((11.6, -1.6, 0)), (1.4, 1.4, 2.0), 'nose')
    for s in (-1, 1):
        e = p['ear']; t = np.array([-1.5 - 7 * e, 19 - 8 * e, 11.0 * s + 3 * e * s])
        c.poly([h((3.5, 6.5, 3.6 * s)), h(t), h((2.0, 5.2, 11.4 * s))], 'tin' if s > 0 else 'rust', normal=F @ np.array([.8, .4, .2]))
        c.poly([h((4.6, 7.8, 5.4 * s)), h(t * (1, .84, .97) + (1.6, 0, 0)), h((3.4, 7.0, 9.8 * s))], 'nose', normal=F @ np.array([.7, .1, .2]))
        for i, y in enumerate((-1.6, -4.2)): c.tube([h((9.6, -2.6 - i, 5.2 * s)), h((9.0, y, 11.5 * s)), h((6.6, y + (1.6 if i == 0 else -1.8), 17.5 * s))], [.8, .55, .4], 'chrome')
    for z in (6.0, -5.8):                                     # two lamps look for you
        q = h((8.4, 2.8, z)); c.hull(q, disc(.9, 4.5, 12), 'black', R=F)
        if p['eyes'] == 'shut': c.dot(h((9.6, 2.4, z)), 5, 1, hexc('0c98a8')); continue
        fierce = p['eyes'] == 'fierce'; hue = 'mg' if fierce else 'ye'
        c.hull(h((9.1, 2.8, z)), disc(.9, 3.6, 12), hue + '1', R=F); c.hull(h((9.7, 3.6, z)), disc(.8, 1.9, 8), hue + '2', R=F)
        c.dot(h((10.2, 2.6, z)), 1, 5, hexc('1c0c30'))
        if fierce: s = np.sign(z); c.tube([h((9.6, 7.8, z + 4 * s)), h((10.4, 5.0, z - 4 * s))], [1.5], 'steel')
    c.cut(H - OY + 4)
    img, twin = c.finish(MATS, front=-1, ember=CYAN); ax = axes(c, H, OX, OY)
    return img, twin, dict(hilt=ax(q3), tip=ax(muzzle), off=ax(muzzle))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # it sits on its spring, the tail never rests
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(chest=(9, 25 + .8 * s, 0), hip=(-15, 24 - .5 * s, 0), head=(12, 13 + .5 * k, 0), nod=2 * s, t1=(-32 - 3 * k, 32, 2), t2=(-36 + 8 * k, 62 + 2 * s, 4), t3=(-15 + 5 * k, 66 + 2 * s, 2),
                         aim=-28 + 14 * s, hot=.40 + .2 * k, ear=.25 * (i == 3), eyes='shut' if i == 4 else 'open'))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    # down in front, tail over its head, and it means you
    a = pose(chest=(8, 17, 0), hip=(-15, 26, 0), head=(13, 9, 0), nod=2, ear=.7, eyes='fierce', hair=1, jaw=.3, fn=(19, 0, 7), ff=(22, 0, -6), t1=(-38, 38, 2), t2=(-28, 82, 4), t3=(-3, 70, 2), aim=-16, hot=1.0)
    F['gather'] = [mix(idle, a, t) | dict(eyes='fierce', hot=u) for t, u in ((.4, .3), (.75, .55), (1, .8), (1, 1.15))]
    b = pose(chest=(5, 19, 0), hip=(-18, 25, 0), head=(12, 11, 0), nod=-6, ear=.9, eyes='fierce', hair=1, jaw=1, fn=(18, 0, 7), ff=(21, 0, -6), t1=(-44, 36, 2), t2=(-40, 76, 4), t3=(-15, 73, 2), aim=-10, hot=1.3, shot=1)
    F['cast'] = [b, b | dict(t3=(-9, 71, 2), shot=.5, hot=.6), b | dict(shot=1, hot=1.2)] + [mix(b, idle, .6) | dict(shot=0, jaw=0, hot=.2)]
    F['wind'], F['slash'] = F['gather'], F['cast']
    hurt = pose(chest=(3, 30, 0), hip=(-18, 24, 0), head=(9, 14, 0), nod=-20, ear=1.1, eyes='shut', hair=1.2, jaw=.9, fn=(16, 11, 8), ff=(20, 7, -7), t1=(-40, 20, 2), t2=(-52, 44, 4), t3=(-46, 68, 2), aim=70, hot=.1)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut', jaw=0)]
    d1 = pose(chest=(9, 16, 0), hip=(-15, 14, 0), head=(12, 7, 0), nod=14, ear=1, eyes='shut', fn=(20, 0, 9), ff=(23, 0, -9), bn=(-22, 0, 11), bf=(-17, 0, -10), t1=(-34, 22, 2), t2=(-44, 26, 4), t3=(-48, 12, 6), aim=200, hot=.1)
    d2 = pose(chest=(9, 9, 0), hip=(-15, 9, 0), head=(13, 1, 2), nod=20, turn=-14, ear=1.2, eyes='shut', fn=(27, 0, 9), ff=(29, 0, -8), bn=(-24, 0, 14), bf=(-19, 0, -12), t1=(-30, 14, 2), t2=(-44, 8, 4), t3=(-47, 5, 9), aim=190, hot=-.35)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2 | dict(hot=0), d2]
    return F
