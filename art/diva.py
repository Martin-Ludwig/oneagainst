"""The Diva: she wears the curtain, so the evening ends when she says so. Her hair is a harp that nobody hears."""
import numpy as np
from opera import GLOW, INK, R, SHINE, STAGE, axes, bubble, disc, drum, lash, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, ik, lerp, mix, rot

MATS = STAGE | {
    'skin':   (R('9c5060', 'dc907c', 'fcc8a4', 'ffe8cc', 'ffffff'), .1, .14),
    'drape':  (R('3c1468', '6c2c9c', 'a450d0', 'd48cf4', 'fce0ff'), .5, .04), 'fold': (R('240c48', '441c74', '6c34a0', '9c60d0', 'dca8f8'), .3), 'hair': (R('581c4c', '943068', 'd8506c', 'fc9074', 'ffe0a8'), .5, .04),
    'string': (R('fff0b0', 'ffffff', 'ffffff'), 'glow'), 'boa': (R('78206c', 'b83c94', 'f468b8', 'ff9cd4', 'ffd8f0'), .1, .06), 'glove': (R('8478b4', 'c0b8dc', 'f0ecfc', 'ffffff', 'ffffff'), .3, .1), 'lips': (R('8c1840', 'd42c5c', 'ff6c88', 'ffb0b8'), .4)}
W, H, OX, OY = 220, 168, 112, 14
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=0, twist=0, squash=1.0, handN=(30, 42, 24), handF=(24, 52, -20), whip=-40.0, crack=0.0, nod=0, turn=0, eyes='open', sing=0.0, note=0.0, sway=0.0, wide=1.0, harp=0.0, open_=0.0, sleep=-1.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=8, mirror=True); q = p['squash']
    o = np.array(p['pos'], float); T = rot('z', -p['lean']) @ rot('y', p['twist']); at = lambda v: o + T @ (np.array(v, float) * (1, q, 1))

    def arm(hand, s):
        sh = at((2, 60, 15 * s)); hand = np.array(hand, float) + o; el, hand = ik(sh, hand, 19, 19, (-.5, -.8, .7 * s))
        c.tube([sh, lerp(sh, el, .7)], [6, 5.2], 'skin'); c.tube([lerp(sh, el, .55), el, hand], [5.6, 5, 4], 'glove'); c.tube([lerp(sh, el, .5), lerp(sh, el, .6)], [6.2], 'gold'); c.blob(hand, (4.6, 4.8, 4.6), 'glove', new=False)
        for a in (-30, 0, 30): c.tube([hand, hand + rot('z', a) @ ((hand - el) / (np.linalg.norm(hand - el) + 1e-6) * 6.4)], [1.7, 1.2], 'glove', new=False)
        return hand
    far = arm(p['handF'], -1)
    # a curtain with gold at its hem, wide as the stage
    for i in range(17):
        a = (i - 8) * .39 + np.pi * 0; f = np.sin(i * 1.9 + p['phase'] * 6.283); r = (34 + 1.6 * f) * p['wide']; back = np.cos(a) < 0; w = p['sway'] * (7 if back else 2.5)
        low = np.array([r * np.cos(a) * .86 - w, 3.6 + (3 * abs(p['sway']) if back else 0), r * np.sin(a)]); m = 'drape' if i % 2 == 0 else 'fold'
        c.tube(bezier([at((8 * np.cos(a), 45, 9 * np.sin(a))), at((13 * np.cos(a), 34, 14 * np.sin(a))), at(low * (.70, 5, .70)), at(low)], 8), [4.6, 6, 7.2, 7], m); c.tube([at(low + (0, -1.6, -3.6 * np.cos(a))), at(low + (0, -1.6, 3.6 * np.cos(a)))], [3.4], 'gold')
    for s in (-1, 1):                                          # tied back with a cord, as curtains are
        c.tube([at((9, 42, 4 * s)), at((23, 26, 15 * s)), at((15, 20, 27 * s))], [1.8], 'gold'); c.blob(at((24, 25, 15 * s)), 3, 'gold'); c.tube([at((25, 23, 15 * s)), at((26, 14, 15.6 * s))], [2, 3.4], 'gold')
    c.blob(at((0, 45, 0)), (10.6, 9, 12), 'fold'); c.blob(at((3, 55, 0)), (13, 10.6, 15.4), 'drape', new=False)
    for i in range(7): z = (i - 3) / 3; c.blob(at((14 - 6 * z * z, 61 + 2 * z * z, 14 * z)), (3, 2.6, 3), 'gold')
    c.blob(at((1, 64, 0)), (9.6, 6, 13.4), 'skin'); c.tube([at((1, 64, 0)), at((3, 76, 0))], [5.6, 5], 'skin', new=False)
    F = T @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); hd = at((5, 83, 0)); h = lambda v: hd + F @ np.array(v, float)
    # the harp: two horns of hair, a yoke and five strings
    b = p['harp']; Z = np.linalg.inv(c.V @ c.world); L = lambda x, y, z=0.: h((-5, 5, 0)) + Z @ (rot('z', 2 * p['nod'] * .3) @ np.array([x, y, z], float))
    ends = {}
    for s in (-1, 1):
        pts = bezier([L(6 * s, 0), L((31 + 4 * b) * s, 12), L(9 * s, 34), L((23 + 5 * b) * s, 48)], 14) + [L((29 + 5 * b) * s, 50), L((32 + 5 * b) * s, 45), L((28 + 5 * b) * s, 42)]
        c.tube(pts, [8.6, 8.4, 7, 5.6, 4.6, 3.6, 2.4], 'hair'); ends[s] = pts
    c.tube([L(-19 - 3 * b, 41), L(0, 43 + b), L(19 + 3 * b, 41)], [2.1], 'gold'); 
    for x in (-7, -3.5, 0, 3.5, 7): c.tube([L(x, 6, 2), L(x * 1.25, 42, 2)], [.75], 'string', new=x == -7)
    c.blob(L(0, 44 + b, 1), 3, 'lamp')
    c.blob(hd, (12, 12.6, 12.4), 'skin', R=F); c.blob(h((-5.4, 3.4, 0)), (11.6, 11.6, 14), 'hair', R=F); c.blob(h((1, 9.4, 0)), (10.6, 6, 12), 'hair', R=F, new=False)
    for s in (-1, 1): c.tube([h((9, 9, 1 * s)), h((8, 7, 8 * s)), h((3, 0, 12.6 * s))], [3.4, 3.6, 2.4], 'hair', new=False); (c.blob(h((1, -5.4, 12.6)), 2.2, 'gold'), c.tube([h((1, -7, 12.8)), h((1, -12, 13))], [1.8, .7], 'lamp')) if s > 0 else None
    c.blob(h((12.4, -1.6, 0)), (3, 2.2, 2.2), 'skin', new=False)
    for s in (-1, 1):
        e = h((11, 2, 5.2 * s)); c.blob(e + F @ np.array((-.8, 2.2, .4 * s)), (2, 2.6, 4), 'violet', R=F)
        if p['eyes'] == 'shut': c.dot(e, 5, 1, INK, dy=1); c.dot(e, 1, 1, INK, dx=-3, dy=0); c.dot(e, 1, 1, INK, dx=3, dy=0)
        else: c.dot(e, 3, 5 if p['eyes'] == 'open' else 3, INK); c.dot(e, 1, 2, SHINE, dx=-1, dy=-1); c.dot(e, 6, 1, INK, dy=-3)
        k = 1 if p['eyes'] == 'fierce' else -.4; c.tube([h((12, 6.4 - k, 2 * s)), h((10.6, 8 + k, 6 * s)), h((8.4, 6.6 + k, 9.6 * s))], [1], 'hair')
        c.blob(h((9.4, -3.4, 7.4)), (1.7, 1.8, 2.6), 'boa', R=F) if s > 0 else None
    g = p['sing']
    if g > .1: c.blob(h((11, -6.6 - g, 0)), (2.2, 2.2 + 2.6 * g, 3 + 1.4 * g), 'lips', R=F); c.blob(h((12.4, -6.6 - g, 0)), (1.8, 1 + 2.4 * g, 1.8 + 1.4 * g), 'dark', R=F)
    else: c.blob(h((11, -6.4, 0)), (1.6, 1.3, 3), 'lips', R=F)
    bubble(c, h((44, 13, 4)), 13 * p['note'], (1, -1))
    # a boa that can do more than keep her warm
    near = arm(p['handN'], 1)
    for i, v in enumerate(bezier([at((-6, 62, -16)), at((14, 52, -20)), at((17, 49, 6)), at((3, 62, 19))], 12)): c.blob(v + (0, .8 * np.sin(i * 2.4), 0), 4.4, 'boa', new=i % 3 == 0)
    D = rot('z', p['whip']); k = p['crack']; m = 15; line = [near + D @ np.array([2 + 52 * t * (.55 + .45 * k), (1 - k) * (9 * np.sin(t * 6.4) - 8 * t) - 4 * k * np.sin(3.1 * t), (1 - k) * 7 * np.cos(t * 6.4)]) for t in np.linspace(0, 1, m)]
    for i, v in enumerate(line): c.blob(v, 4.2 - 1.4 * i / m + .5 * (i % 2), 'boa', new=i % 3 == 0)
    if p['sleep'] >= 0: sleepy(c, h((16, 10, 12)), p['sleep'])
    c.cut(H - OY + 5); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(line[-1]), off=ax(far))


def frames():
    F = {'idle': []}
    for i in range(6):                                        # she breathes in for a song and thinks better of it
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(lean=1 + s, squash=1 + .012 * s, handN=(30, 42 + s, 24), whip=-40 + 5 * k, handF=(24, 52 - s, -20), nod=-2 + 3 * k, harp=.2 * s, sing=(0, .3, .5, .2, 0, 0)[i], note=(0, .2, .35, .15, 0, 0)[i], sway=.15 * k, phase=t))
    idle = F['idle'][0]; go, back = sheet(idle, mix); mad = dict(eyes='fierce')
    a = pose(pos=(-7, 0, 0), lean=-9, twist=-24, handN=(-14, 82, 22), whip=125, handF=(26, 56, -15), sway=-.5, harp=.4, **mad); F['wind'] = go(a)
    b = pose(pos=(10, 0, 0), lean=15, twist=20, handN=(41, 58, 12), whip=-10, crack=1, handF=(-6, 56, -24), sway=1, harp=-.4, sing=.4, **mad); F['slash'] = [b, b | dict(whip=-24, sway=1.2)] + back(b, crack=0, **mad)
    d = pose(pos=(-5, 0, 0), lean=-5, twist=20, handF=(-12, 70, -20), handN=(20, 46, 26), sway=-.3, **mad); F['draw'] = go(d)
    e = pose(pos=(11, 0, 0), lean=15, twist=-20, handF=(43, 62, -8), handN=(-4, 52, 27), whip=-110, sway=1, sing=.5, **mad); F['stab'] = [e, e | dict(handF=(44, 58, -8))] + back(e, **mad)
    g = pose(pos=(-2, 0, 0), lean=-5, handN=(18, 62, 17), whip=-70, handF=(18, 66, -13), nod=-6, harp=.5, wide=1.04); F['gather'] = [mix(idle, g, t) | dict(sing=u, harp=v, phase=t) for t, u, v in ((.4, .1, .3), (.8, .3, .6), (1, .4, .5), (1, .5, .8))]
    v = pose(pos=(4, 0, 0), lean=9, handN=(37, 66, 20), whip=20, crack=.4, handF=(38, 68, -16), sing=1., note=1., harp=1, sway=.5); F['cast'] = [v, v | dict(note=1.12)] + back(v, crack=0, note=.5)
    # the highest note of her life, and all that comes out is a bubble
    r = pose(pos=(-5, 0, 0), lean=-12, handN=(4, 98, 21), whip=80, handF=(6, 98, -19), nod=-14, wide=1.12, harp=1, sing=.4, sway=-.4, **mad); F['raise'] = [mix(idle, r, t) | mad | dict(sing=u, phase=t) for t, u in ((.35, .1), (.65, .3), (.9, .5), (1, .6))]
    x = pose(pos=(12, 0, 0), lean=20, handN=(44, 56, 17), whip=-20, crack=1, handF=(43, 60, -14), nod=6, wide=1.16, harp=1.4, sing=1., note=1.2, sway=1.5, **mad); F['final'] = [mix(r, x, .55) | mad | dict(crack=.2, note=.6), x, x | dict(note=1.3)] + back(x, crack=0, note=.4, **mad)
    hurt = pose(pos=(-8, 0, 0), lean=-15, handN=(14, 78, 27), whip=60, handF=(17, 82, -25), nod=-14, sway=-.8, harp=-.6, sing=.6, eyes='shut'); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # the curtain comes down with her in it
    d1 = pose(pos=(-2, -7, 0), lean=4, squash=.86, wide=1.16, handN=(24, 26, 22), whip=-30, handF=(22, 28, -20), nod=14, eyes='shut')
    d2 = d1 | dict(pos=(-2, -10, 0), lean=9, squash=.72, wide=1.28, handN=(27, 14, 22), handF=(26, 15, -20), nod=26, harp=-.5, sleep=.1); F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut', sing=0.), d1, d2, d2 | dict(sleep=.45, squash=.74)]
    return F
