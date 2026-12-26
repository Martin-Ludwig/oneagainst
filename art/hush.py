"""Madame Hush: a pillow with feelers and the wings of a moth. She carries the sounds she took in jars, and nobody was ever as polite."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, drum, nightcap, pose as make, sheet, sleepy
from raster import Canvas, hexc, lerp, mix, rot

MATS = SOFT | {
    'silk':  (R('8078b0', 'b8b0d8', 'e4dcf0', 'fffaf8', 'ffffff'), .2, .06), 'fuzz': (R('6c5c90', 'a094bc', 'd0c4dc', 'f4ecf8', 'ffffff'), .1, .1),
    'wing':  (R('2c2058', '483888', '6c5cb4', '9890d8', 'd4d0f8'), .15, .04), 'edge': (R('4c3c80', '7c70b4', 'b4acdc', 'e4e0f8'), .1), 'lid': (R('a8a0d8', 'd8d0f0', 'fff8ff'), .1, .1), 'awake': (R('ffc860', 'ffecb0', 'ffffff'), 'glow'),
    'face':  (R('a06478', 'dc9c98', 'f8cfb8', 'fff0dc'), .1, .06), 'blush': (R('d07888', 'f09ca0', 'ffc0b8'), .1), 'seam': (R('742c54', 'b0507c', 'e48ca4', 'ffc8c8'), .2), 'jar': (R('c88c38', 'ffe08c', 'ffffe0'), 'glow'), 'slip': (R('702450', 'b84470', 'ec809c', 'ffc4cc'), .2)}
W, H, OX, OY = 230, 164, 118, 16
SIZE = (W, H, OX, OY)
K = .72
BASE = dict(pos=(0, 9, 0), lean=0, turn=0, squash=1.0, handL=(-34, 40, 20), handR=(32, 38, 20), wing=0.0, eyes='tired', nod=0, feel=0.0, slip=0.0, sleep=-1.0, dust=0.0, open_=0.0, note=0.0, phase=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    """Her front is +z, and she turns to the left where the hero stands."""
    c = Canvas(W, H, OX, OY, yaw=26 - p['turn'], pitch=6); q = p['squash']; T = rot('z', p['lean']); o = np.array(p['pos'], float)
    at = lambda x, y, z=0: o + T @ (np.array([x * q ** -.5, y * q, z * q ** -.5], float) * K); s = lambda *v: tuple(np.array(v, float) * K)
    ax_ = lambda *v: tuple(np.array(v, float) * K * np.array([q ** -.5, q, q ** -.5]))
    for x in (-1, 1):                                             # the wings are a blanket, and on each an eye sleeps
        a = p['wing'] * 34; B = T @ rot('z', x * (14 + a * .5)); up = 16 * p['wing']; far = 47 + 12 * p['wing']
        c.blob(at(x * far, 56 + up, -10), s(31, 38 + 6 * p['wing'], 5), 'wing', R=B); c.blob(at(x * (far + 17), 84 + up, -10), s(15, 20, 4), 'wing', R=T @ rot('z', -x * 30), new=False); c.blob(at(x * (far - 8), 18 + up * .4, -9), s(22, 24, 5), 'wing', R=T @ rot('z', -x * 24), new=False)
        for i in range(5): t = -1.1 + i * .36; v = B @ (np.array([x * 28 * np.cos(t), 38 * np.sin(t), 0]) * K); c.blob(at(x * far, 56 + up, -8) + v, 3.6 * K, 'edge', new=i == 0)
        e = at(x * (far + 5), 62 + up, -4); c.blob(e, s(12, 10, 2.4), 'edge', R=B)
        if p['open_'] > .5: c.blob(e + (0, 0, 2), s(8.4, 7.4, 2), 'awake', R=B); c.dot(e + (0, 0, 5), 3, 5, INK)
        else: c.tube([e + B @ np.array(s(-8, 1, 3)), e + B @ np.array(s(0, -4, 3.6)), e + B @ np.array(s(8, 1, 3))], [1.5], 'wing')
    for x in (-1, 1):                                             # small feet in slippers, one is loose when she throws it
        if x < 0 and p['slip'] > 0:
            f = at(-34 - 60 * p['slip'], 14 + 46 * np.sin(np.pi * min(p['slip'], 1) * .8), 26); D = rot('z', 260 * p['slip'])
        else: f = at(x * 15, -4 + 2 * np.sin(6.283 * p['phase'] + x), 14); D = T
        c.blob(f, s(10, 5, 12), 'slip', R=D); c.blob(f + D @ np.array(s(0, 5, 8)), 3.6 * K, 'fluff')
        if x < 0 and p['slip'] > 0: c.blob(at(-15, -3, 10), s(7, 4.4, 8), 'face')
    c.blob(at(0, 38), ax_(33, 36, 25), 'silk', R=T)
    for x in (-1, 1): c.blob(at(x * 26, 11, 6), s(9, 8, 8), 'silk', R=T, new=False); c.blob(at(x * 27, 64, 4), s(8, 7, 7), 'silk', R=T, new=False)
    c.tube([at(-28, 13, 15), at(-10, 9, 25), at(12, 9, 25), at(28, 13, 15)], [1.3], 'seam'); c.tube([at(0, 14, 25.4), at(0, 34, 26), at(0, 54, 22)], [.9], 'seam')
    for i in range(13): a = np.pi * i / 12; c.blob(at(24 * np.cos(a), 70 + 2 * np.sin(i * 2.3), 18 * np.sin(a)), 8 * K, 'fuzz', new=False)
    F = T @ rot('z', 6) @ rot('x', p['nod']); hd = at(0, 91, 4); h = lambda x, y, z: hd + F @ (np.array([x, y, z], float) * K)
    c.blob(hd, s(22, 19, 18), 'fuzz', R=F); c.blob(h(0, -2, 7), s(17, 14, 13), 'face', R=F)
    nightcap(c, h(1, 13, 5), F @ rot('x', 12) @ rot('z', -8), 15 * K, .7, 'cap', 1.25)
    for x in (-1, 1):
        w = p['feel'] * x
        tip = lambda k: h(x * (9 + 28 * k) + w * 8 * k, 13 + 20 * min(k * 1.7, 1) + 6 * k - 6 * abs(w) * k, 4)
        c.tube([tip(k) for k in (0, .35, .7, 1)], [1.2], 'wing')
        for k in np.linspace(.14, 1, 9): v = tip(k); c.tube([v, v + F @ np.array(s(x * 6, -10 + 5 * k, 0))], [1.1], 'fuzz', new=False); c.tube([v, v + F @ np.array(s(x, 8 - 3 * k, 0))], [.9], 'fuzz', new=False)
        c.blob(h(10.4 * x, -6, 15.6), s(3.8, 2.6, 2), 'blush', R=F, new=False); e = h(6.8 * x, 1.2, 20)
        if p['eyes'] == 'shut': c.dot(e, 5, 1, INK, dy=1); c.dot(e, 1, 1, INK, dx=-3); c.dot(e, 1, 1, INK, dx=3)
        else:
            c.dot(e, 5, 4, hexc('fff8ff')); c.dot(e, 2, 3, INK, dy=1 if p['eyes'] == 'tired' else 0); c.dot(e, 7, 2 if p['eyes'] == 'tired' else 1, hexc('8c78b8'), dy=-2); c.dot(e, 7, 1, INK, dy=-1 if p['eyes'] == 'tired' else -2)
    if p['note'] > 0: c.dot(h(0, -8, 20), 4, 4, hexc('8c3450')); c.dot(h(0, -8, 20), 2, 2, hexc('3c1430'))
    else: c.dot(h(0, -8, 20), 3, 1, hexc('8c3450')); c.dot(h(0, -8, 20), 1, 1, hexc('8c3450'), dx=-2, dy=-1); c.dot(h(0, -8, 20), 1, 1, hexc('8c3450'), dx=2, dy=-1)
    hands = []
    for x, hand in ((-1, p['handL']), (1, p['handR'])):
        end = at(*hand); sh = at(24 * x, 58, 10); c.tube([sh, lerp(sh, end, .55) + (0, -3, 2), end], [8 * K, 6.8 * K, 5 * K], 'fuzz'); c.blob(end, 5.4 * K, 'fluff'); hands.append(end)
    if p['dust'] > 0:                                             # what falls off a moth
        r = np.random.default_rng(4)
        for i in range(16): u = r.uniform(0, 1); c.blob(hands[0] + np.array([-36 * p['dust'] * u - 2, 12 * r.uniform(-1, 1) * p['dust'] - 6 * u, 6 * r.uniform(-1, 1)]), .9 + 1.1 * (1 - u), 'awake')
    if p['sleep'] >= 0: sleepy(c, h(12, 22, 12), p['sleep'])
    img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(hands[0]), tip=ax(hands[0] + (-6, 4, 0)), off=ax(hands[1]))


def frames():
    F = {'idle': []}
    for i in range(6):                                            # she floats, and her wings do hardly anything
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(pos=(0, 9 + 2.4 * s, 0), wing=.12 * k, lean=1.4 * k, feel=.25 * s, phase=t, handL=(-34, 40 + 2 * k, 20), handR=(32, 38 - 2 * k, 20)))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(6, 11, 0), lean=-9, turn=8, handL=(-22, 74, 22), handR=(36, 50, 14), eyes='open', wing=.3, slip=.05); F['wind'] = go(a)
    b = pose(pos=(-8, 9, 0), lean=9, turn=-10, handL=(-54, 34, 26), handR=(36, 56, 10), eyes='open', wing=-.1); F['slash'] = [b | dict(slip=.35), b | dict(slip=.8)] + back(b, slip=0, eyes='open')
    d = pose(pos=(4, 11, 0), lean=-6, handL=(-14, 62, 34), handR=(12, 60, 34), eyes='shut', wing=.4); F['draw'] = go(d)
    e = pose(pos=(-10, 9, 0), lean=10, handL=(-58, 50, 26), handR=(20, 50, 30), eyes='open', wing=.2); F['stab'] = [e, e | dict(wing=.4)] + back(e, eyes='open')
    g = pose(pos=(2, 12, 0), lean=-4, handL=(-12, 66, 36), handR=(14, 64, 36), eyes='shut', nod=8, wing=.5); F['gather'] = [mix(idle, g, t) | dict(eyes='shut') for t in (.4, .7, .9, 1)]
    v = pose(pos=(-5, 11, 0), lean=6, handL=(-56, 60, 26), handR=(44, 60, 14), eyes='tired', wing=.7); F['cast'] = [v | dict(dust=.6), v | dict(dust=1.2, wing=.5)] + back(v, dust=0)
    # the lullaby: the wings open, and what slept on them looks at you
    r = pose(pos=(3, 18, 0), lean=-4, squash=1.05, handL=(-46, 78, 20), handR=(46, 78, 20), eyes='shut', nod=-8, wing=1.0, feel=.6)
    F['raise'] = [mix(idle, r, t) | dict(eyes='shut', open_=u, note=u) for t, u in ((.35, 0), (.65, 0), (.9, 1), (1, 1))]
    x = pose(pos=(-7, 14, 0), lean=7, handL=(-60, 58, 24), handR=(54, 62, 16), eyes='shut', nod=4, wing=1.15, feel=-.6)
    F['final'] = [mix(r, x, .55) | dict(open_=1, note=1, eyes='shut'), x | dict(open_=1, note=1), x | dict(open_=1, note=1, wing=1.25)] + back(x, open_=0, note=0, eyes='shut')
    hurt = pose(pos=(9, 11, 0), lean=-12, handL=(-40, 70, 22), handR=(44, 66, 18), eyes='shut', nod=-10, wing=.6, feel=-1); F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # she sits down on the stage, only to rest her feet
    z = pose(pos=(0, 5, 0), squash=.92, lean=5, nod=16, handL=(-24, 28, 26), handR=(22, 28, 26), eyes='shut', wing=-.5, feel=1)
    F['nap'] = [z | dict(squash=.92 + .03 * np.sin(np.pi * i / 2), sleep=i / 4, phase=.25) for i in range(4)]
    F['down'] = [mix(hurt, z, .6) | dict(eyes='shut'), z, z | dict(squash=.88, sleep=.1), z | dict(squash=.92, sleep=.45)]
    return F
