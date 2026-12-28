"""Ringmaster: a man of glass with five reflections. He rehearsed with them for so long that he forgot which of the six he is."""
import numpy as np
from fair import GLOW, INK, R, SHOW, axes, disc, pose as make, shard, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = SHOW | {
    'skin':   (R('4c78b0', '80b8dc', 'b8e8f4', 'e8feff', 'ffffff'), .6, .16),
    'coat':   (R('401040', '781c5c', 'b83474', 'f06c98', 'ffc0d0'), .8),
    'tails':  (R('300c38', '581450', '8c2464', 'c04c80', 'f898b4'), .5),
    'frill':  (R('8880b4', 'c0c0e0', 'ececf8', 'ffffff', 'ffffff'), .2, .1),
    'plum':   (R('1c1440', '302060', '4c3488', '7c60bc', 'c4b0f0'), .5),
    'pane':   (R('182c58', '2c5484', '4884ac', '78b8d4', 'c0ecf8'), .5, -.12),
    'shade':  (R('5080ac', '80b4d0', 'b0dcec', 'e0f8ff'), .2, .1),
}
W, H, OX, OY = 226, 164, 116, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=3, twist=0, squash=1.0, handN=(29, 27, 22), handF=(27, 46, -22), whip=-20.0, crack=0.0, shardF=70.0, footN=(-4, 0, 9), footF=(5, 0, -8), nod=0, turn=0, eyes='open',
            fan=1.0, reach=1.0, wheel=0.0, tilt=0.0, puff=0.0, sway=0.0, sleep=-1.0, phase=0.0, broken=0.0, tune=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']; Z = np.linalg.inv(c.V)
    o = np.array(p['pos'], float) + (0, 22, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))
    # the wheel of his reflections. Each of them looks a moment later than he does
    hub = at((-9, 30, 0)) - c.toward(30)
    for i in range(0 if p['tune'] else 5):                    # with a trumpet in his hand he is only himself
        a = 90 + (i - 2) * 41 * p['fan'] + p['wheel']; D = Z @ rot('z', a); r = (43 - 3 * abs(i - 2) + 1.4 * np.sin(6.283 * p['phase'] + i * 1.3)) * p['reach']
        m = hub + D @ np.array([r, 0, 0]); f = Z @ rot('z', a - 90 + p['tilt'] * (i - 2)); c.tube([hub, hub + D @ np.array([max(r - 14, 1), 0, 0])], [1.8], 'gold')
        c.blob(m, (12.4, 16.2, 2.4), 'gold', R=f); c.blob(m + c.toward(1.6), (9.8, 13.6, 2), 'pane', R=f)
        g = lambda v: m + c.toward(4) + f @ np.array(v, float)
        c.blob(g((0, -2, 0)), (5, 5.4, 1), 'shade', R=f); c.blob(g((1, 4.2, .4)), (5.4, 3.4, 1), 'floss', R=f); c.blob(g((0, -12, 0)), (6.4, 4, 1), 'coat', R=f)
        shut = p['eyes'] == 'shut' or (int(p['phase'] * 6) + 2 * i) % 7 == 3
        for s in (-1, 1): c.dot(g((2 * s - 1, -2, 1)), 1, 1 if shut else 3, INK)
        c.blob(hub + D @ np.array([r + 17.5, 0, 0]), 2.4, 'lamp')
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):       # thin legs in tall boots
        foot = np.array(foot, float); hip = at((0, 2, 6 * s)); kn = lerp(hip, foot + (0, 3, 0), .5) + np.array((3, 1, 2 * s)); c.tube([hip, kn], [6.4, 5], 'frill'); c.tube([kn + (0, 1.6, 0), kn], [5.8], 'gold'); c.tube([kn, foot + (0, 3.4, 0)], [5, 3.8], 'plum'); c.blob(foot + (4, 2.8, 0), (7.4, 3.2, 4.2), 'plum')
        c.tube([foot + (10, 4, 0), foot + (12.6, 7, 0)], [1.6, 1], 'gold')
    for s in (-1, 1):                                          # the tails of the coat
        w = p['sway']; c.tube([at((-4, 18, 8 * s)), at((-12 - 3 * w, 4, 11 * s)), at((-22 - 8 * w, -8 + 5 * abs(w), 13 * s))], [9, 7.6, 1.6], 'tails')

    def arm(hand, s):
        sh = at((2, 36, 14 * s)); hand = np.array(hand, float) + p['pos']; el, hand = ik(sh, hand, 17, 17, (-.5, -.8, .7 * s))
        c.tube([sh, el, lerp(el, hand, .72)], [6.4, 4.8, 5.4], 'coat' if s > 0 else 'tails'); c.tube([lerp(el, hand, .7), lerp(el, hand, .82)], [6.2], 'frill'); c.blob(sh + (0, 3, 0), (7.4, 4, 7), 'gold'); c.blob(hand, (4.6, 4.4, 4.6), 'skin'); return hand
    far = arm(p['handF'], -1); p['tune'] or shard(c, far, p['shardF'], 1.25)
    c.blob(at((1, 8, 0)), (13, 11, 13.4), 'coat', R=T); c.blob(at((0, 24, 0)), (14, 17, 15), 'coat', R=T, new=False)
    c.blob(at((6, 24, 0)), (9.6, 15, 9.6), 'frill', R=T); c.tube([at((13, 10, -8)), at((14.6, 10, 0)), at((13, 10, 8))], [2.4], 'gold')
    for s in (-1, 1):
        c.tube([at((9, 38, 8 * s)), at((14, 26, 9 * s)), at((13, 14, 6.4 * s))], [2.4], 'gold')
        for y in (18, 25, 32): c.blob(at((16 - abs(y - 25) * .15, y, 3 * s)), 1.6, 'gem')
    for i in range(9): a = (i - 4) * .62; c.blob(at((8.4 * np.cos(a) + 2, 40, 13 * np.sin(a))), (5.2, 3.4, 5), 'frill')
    F = T @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); hd = at((5, 53, 0)); h = lambda v: hd + F @ np.array(v, float)
    c.blob(hd, (12.4, 12.4, 13), 'skin', R=F); c.blob(h((14, -1.6, 0)), 3, 'rose')
    # hair of candy floss, taller on some days
    u = p['puff']
    for x, y, z, r in ((-7, 6, 0, 11), (-3, 12, -7, 9), (-3, 12, 7, 9), (4, 13, 0, 9.4), (-1, 20 + 2 * u, 0, 9), (4, 25 + 4 * u, 0, 6.4), (9, 28 + 5 * u, 0, 4), (-11, -1, 8, 6), (-11, -1, -8, 6)): c.blob(h((x, y, z)), r * (1 + .05 * u), 'floss', R=F, new=y in (6, 20 + 2 * u, 12) and z >= 0)
    c.tube([h((-4, 18, 7)), h((5, 20, 8)), h((8, 15, 6))], [1.2], 'rose')
    for s in (-1, 1):
        e = h((11.6, 2.6, 5.4 * s))
        c.tube([h((14, -5, .4 * s)), h((13.2, -6.6, 5 * s)), h((9.6, -5.6, 11 * s)), h((8.4, -1.4, 15 * s)), h((10, .4, 13.4 * s))], [1.5, 1.6, 1.2, .9, .7], 'coat')
        if p['eyes'] == 'shut': c.dot(e, 5, 1, INK)
        else:
            c.dot(e, 3, 6 if p['eyes'] == 'open' else 4, INK); c.dot(e, 1, 2, hexc('ffffff'), dx=-1, dy=-1)
        
        if p['eyes'] == 'fierce': c.tube([h((13, 5.8, 2.8 * s)), h((10, 9.2, 9 * s))], [1.1], 'coat')
    near = arm(p['handN'], 1); D = rot('z', p['whip']); g = lambda v: near + D @ np.array(v, float)
    if p['tune']:                                              # a trumpet: he can be heard on the other side of any mountain
        g = lambda x, y=0.: h((14 + x, -7 + .24 * x + y, 3)); tip = g(34); c.tube([g(0), g(26)], [1.7, 1.9], 'gold'); c.tube([g(6), g(4, -8), g(19, -8), g(21)], [1.5], 'gold')
        for x in (9, 13, 17): c.tube([g(x, 1), g(x, 5)], [1.4], 'gold')
        for i in range(6): c.tube([g(25 + 1.7 * i), g(26.5 + 1.7 * i)], [2 + 1.2 * i + .16 * i * i], 'gold', new=i == 0)
    else:
        c.tube([g((-5, 0, 0)), g((9, 0, 0))], [1.9], 'gold'); k = p['crack']; n = 26
        line = [g((9 + 34 * t * (.55 + .45 * k), (1 - k) * (9 * np.sin(t * 9.4) * (1 - .3 * t) + 4 * t) - 3 * k * np.sin(3.1 * t), (1 - k) * 8 * np.cos(t * 9.4))) for t in np.linspace(0, 1, n)]
        for i in range(0, n - 1, 3): c.tube(line[i:i + 4], [2.2 - 1.5 * i / n, 2.1 - 1.5 * i / n], 'glass' if i % 2 else 'rose', new=i % 6 == 0)
        tip = line[-1]; c.blob(tip, 1.8 + 2.4 * k, 'gem')
    if p['sleep'] >= 0: sleepy(c, h((16, 14, 12)), p['sleep'])
    c.cut(H - OY + 5); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(tip), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(lean=3 + s, squash=1 + .012 * s, wheel=3 * s, sway=.2 * k, puff=.3 * s, handN=(29, 27 + s, 22), whip=-20 + 4 * k, handF=(27, 46 - s, -22), shardF=70 + 8 * k, nod=2 * k, phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    a = pose(pos=(-8, -1, 0), lean=-10, twist=-28, handN=(-14, 68, 22), whip=130, handF=(24, 50, -16), footN=(-11, 0, 10), wheel=-16, sway=-.3, puff=.6, **mad); F['wind'] = go(a)
    b = pose(pos=(11, -2, 0), lean=18, twist=24, handN=(39, 44, 12), whip=-8, crack=1, handF=(-2, 48, -24), shardF=120, footN=(-12, 0, 9), footF=(18, 0, -8), wheel=18, sway=1, puff=-.6, **mad); F['slash'] = [b, b | dict(whip=-22, sway=1.2)] + back(b, crack=0, **mad)
    d = pose(pos=(-6, -1, 0), lean=-5, twist=24, handF=(-10, 62, -20), shardF=100, handN=(20, 36, 24), footN=(-9, 0, 9), wheel=12, sway=-.2, **mad); F['draw'] = go(d)
    e = pose(pos=(13, -2, 0), lean=20, twist=-26, handF=(43, 50, -8), shardF=0, handN=(-2, 42, 26), whip=110, footN=(-13, 0, 9), footF=(20, 0, -7), wheel=-20, sway=1.1, **mad); F['stab'] = [e, e | dict(shardF=-8, handF=(45, 48, -8))] + back(e, **mad)
    # a tea with himself, or all of them breathing in at once
    g = pose(pos=(-1, 0, 0), handN=(20, 56, 18), whip=80, handF=(20, 58, -16), shardF=90, nod=-6, puff=1); F['gather'] = [mix(idle, g, t) | dict(wheel=u, reach=1 + .05 * j, phase=j / 6) for j, (t, u) in enumerate(((.4, 10), (.8, 24), (1, 38), (1, 41)))]
    v = pose(pos=(4, 0, 0), lean=9, handN=(35, 56, 20), whip=30, crack=.5, handF=(34, 60, -18), shardF=30, reach=1.1, fan=1.12, sway=.6, **mad); F['cast'] = [v, v | dict(reach=1.16, wheel=-6)] + back(v, crack=0)
    # the grand mirage: the wheel opens like the tail of a peacock
    r = pose(pos=(-6, 5, 0), lean=-10, handN=(6, 88, 20), whip=80, handF=(8, 90, -18), shardF=84, footN=(-10, 2, 9), footF=(4, 8, -8), fan=1.18, reach=1.14, puff=1.6, nod=-8, sway=-.4, **mad); F['raise'] = [mix(idle, r, t) | mad | dict(wheel=u, phase=t) for t, u in ((.35, 12), (.65, -14), (.9, 14), (1, 0))]
    x = pose(pos=(15, -3, 0), lean=26, handN=(43, 32, 14), whip=-24, crack=1, handF=(43, 38, -12), shardF=-20, footN=(-13, 0, 10), footF=(22, 0, -8), fan=1.1, reach=1.12, wheel=22, sway=1.6, puff=-1, **mad); F['final'] = [mix(r, x, .55) | mad | dict(crack=.2), x, x | dict(wheel=28)] + back(x, crack=0, **mad)
    hurt = pose(pos=(-9, 0, 0), lean=-17, handN=(16, 62, 26), whip=100, handF=(18, 68, -24), shardF=110, footF=(12, 7, -8), nod=-14, wheel=-20, tilt=12, puff=1.4, sway=-.8, broken=.5, eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # he sits down between the others, and for once they do the same
    d1 = pose(pos=(-3, -14, 0), lean=4, squash=.96, handN=(20, 12, 20), whip=-14, handF=(20, 14, -18), shardF=-10, footN=(16, 0, 11), footF=(18, 0, -10), nod=14, fan=.9, reach=.92, eyes='shut')
    d2 = d1 | dict(lean=8, squash=.92, nod=24, fan=.8, reach=.84, tilt=8., puff=-1, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut', broken=0.), d1, d2, d2 | dict(sleep=.45, squash=.94)]
    return F
