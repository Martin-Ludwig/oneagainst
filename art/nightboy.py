"""Night Mayor, aged seven: the same boy of night as nightmayor.py, long before the beard. A hat that he will grow into, a bed sheet for a cloak and a torch, because he is not tired."""
import raster
from guffaw import *
from nightmayor import MATS as NIGHT
from raster import mix

MATS = FAIR | NIGHT | {'sheet': (R('6c78b4', 'a4b0dc', 'd8e0f8', 'f8faff', 'ffffff'), .05, .1), 'short': (R('5c4a24', '947838', 'ccac58', 'f0d888', 'fff8c8'), .1, .06), 'torch': (R('6c3c10', 'b07018', 'f0a830', 'ffd860', 'fff4b8'), .5, .06), 'dusk': (R('20307c', '3850b0', '5c7cdc', '90b4f8', 'dcecff'), .05, .08), 'hush': (R('182458', '2c3c80'), 0, 0), 'beam': (R('fff0a0', 'fff8c8', 'ffffff'), 'glow'), 'shoe': (R('241c40', '40346c', '68589c', '9c90cc'), .1, .05)}
SIZE = W, H, OX, OY = 196, 146, 104, 12
REST = BASE | dict(handN=(19, 27, 15), handF=(8, 24, -15), footN=(4, 0, 6), footF=(-3, 0, -6), aimN=8., lean=0, yawn=0., over=0., beam=.55, hat=0., wave=0., tired=0.)
MOON = ['  oo ', ' oo  ', ' oo  ', '  oo ']


def light(img, a, b, length):
    """The light of the torch: a cone that one can see through, in three steps and with its near end brightest."""
    if length < 2: return img
    a, b = np.array(a, float) + (OX, H - OY), np.array(b, float) + (OX, H - OY); d = b - a; n = np.linalg.norm(d)
    if n < 2: return img
    d = d / n; yy, xx = raster.units(H, W); yy, xx = yy + .5, xx + .5; u = (xx - b[0]) * d[0] + (yy - b[1]) * d[1]; v = np.abs((yy - b[1]) * d[0] - (xx - b[0]) * d[1]); m = (u > 0) & (u < length * 1.1 - .02 * v * v) & (v < 4.6 + .36 * u) & (img[..., 3] == 0)
    img = img.copy(); img[m, :3] = (255, 236, 150); img[m, 3] = np.array([176, 128, 84])[np.clip(u[m] / length * 3, 0, 2).astype(int)]; return img


def draw(p):
    f = Figure(p, SIZE, 1.16, yaw=36, pitch=9); c, at, T = f.c, f.at, f.T; K = facing(c); t = p['phase'] * 6.283; q = p['over']; fl = p['sway'] + p['wave']
    # two thin legs in short trousers. One sock has given up
    for s in (-1, 1):
        ft = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 0 if f.o[1] < 0 else 1, 1); hip = at((0, 19, 4.6 * s)); an = ft + (0, 4, 0); kn, an = ik(hip, an, 8.4, 8.4, (1, .1, .1 * s))
        c.tube([hip, lerp(hip, kn, .9)], [5.2, 5.8], 'short'); c.tube([kn, an], [2.5, 2.2], 'dusk'); c.tube([lerp(kn, an, .3 if s < 0 else .72), an], [3., 2.7], 'white'); c.blob(ft + (1.8, 2.4, 0), (5, 2.6, 3.2), 'shoe')
    c.blob(at((0, 25, 0)), (8.6, 9, 8.8), 'body'); c.blob(at((0, 31, 0)), (7.4, 6, 8.4), 'body', new=False); c.blob(at((0, 20.4, 0)), (8, 3.4, 8.2), 'short'); [c.mark(at((8.6, 24 + 4 * i, 1.6)), hexc('ffffff')) for i in range(3)]
    # the sheet: knotted at his neck, and it hangs down to the ground behind him
    top, low = 35 + 10 * q, 2.
    for z in np.linspace(-1, 1, 11):
        u = np.sin(z * 7 + t) * 1.2; back = -9 - 8 * abs(1 - abs(z)) - 14 * fl * (1.2 - abs(z)); a = at((-2, 35, 6.4 * z)); m = at((-9 - 5 * fl + u, 22 + 3 * fl, 13 * z)); e = at((back + u, low + max(0, 11 * fl) + .8 * np.sin(z * 9), 14.5 * z * (1 + .2 * fl)))
        c.tube(bezier([a, m, e], 9), [2.4, 3.4, 3.6], 'sheet', new=z == -1)
        for k, v in enumerate((.42, .78)):
            if int(round(z * 5)) % 3 == k: w = lerp(m, e, v) + K[:, 2] * 3.8; stamp(c, w, [' oo', 'oo ', ' oo'], 3, tones={'o': hexc('7c8ccc')})
    c.tube([at((5, 34.6, -6)), at((8.6, 33, 0)), at((5, 34.6, 6))], [2.4], 'sheet'); c.blob(at((9.2, 32.4, 1.6)), 2.6, 'sheet'); [c.tube([at((9.2, 32, 1.6)), at((10.6, 27.4, 1.6 + 3 * s))], [1.7, 1.2], 'sheet') for s in (-1, 1)]
    far, _, _ = f.arm(-1, (0, 32, -8.6), 9, 9, [3, 2.6, 2.4], 'dusk' if q < .6 else 'sheet'); c.blob(far, 3, 'glove')
    # the head of a child: large and round, with a small yawn or a very wide smile
    o, F, h = f.head((2.4, 45.4 - 1.4 * p['yawn'], 0), -22); c.blob(o, (11.6, 11, 12.2), 'dusk', R=F); c.blob(h((11.6, -1.8, 0)), (2., 1.7, 1.9), 'dusk', R=F); [c.blob(h((-1, -1, 12 * s)), (2.4, 3, 1.8), 'dusk', R=F) for s in (-1, 1)]
    for y, z in ((-3.4, 7.4), (-4.8, 9.2), (-2.6, 9.6), (-3.6, -7)): v = np.array([np.sqrt(max(1 - (y / 11) ** 2 - (z / 12.2) ** 2, .02)) * 11.7, y, z]); c.mark(h(v), hexc('f4f8ff'), 2)            # stars, where others have freckles
    look = p['eyes']
    for s in (-1, 1):
        e = h((10.2, 2.2, 5 * s))
        if look == 'shut': stamp(c, e + K[:, 2] * 1.6, ['o   o', ' ooo '], 5, tones={'o': hexc('f0f4ff')})
        else: c.blob(e, (2.6, 4.6 - 1.4 * p['tired'], 4), 'moon', R=F); c.dot(e + F @ np.array([2.4, -.2, -.2 * s]), 3, 4, INK); c.dot(e + F @ np.array([2.4, -.2, -.2 * s]), 1, 1, WHITE, dx=-1, dy=-1); (look == 'fierce' or p['tired']) and c.tube([h((12.4, 6.4 - 1.6 * p['tired'], 1.6 * s)), h((10, 6.4 + (1.6 if look == 'fierce' else -3), 9 * s))], [1.3], 'dusk')
    r = max(p['yawn'], p['mouth'] * .5)
    if r > .15: c.blob(h((10.2, -6.4 - r, 0)), (2.2, 1.4 + 2.6 * r, 2.2 + 1.4 * r), 'hush', R=F)
    else: stamp(c, h((11.6, -6.2, 0)), ['o    o', ' oooo '] if look != 'shut' else [' ooo '], 5, tones={'o': hexc('f0f4ff')})
    # the hat of somebody much larger. It rests on his ears and on nothing else
    a = p['hat']; G = F @ rot('z', 7 + 14 * a) @ rot('x', 7); k = lambda *v: h((-1.6 + 3 * a, 7.2 + 2 * max(-a, 0) - 3.4 * max(a, 0), 0)) + G @ np.array(v, float)
    c.hull(k(0, 0, 0), drum(1.4, 16.4, 20), 'hat', R=G); c.hull(k(0, 10, 0), drum(9, 11, 18, 12.4), 'hat', R=G); c.hull(k(0, 3.4, 0), drum(2.3, 11.8, 18), 'band', R=G); c.hull(k(0, 19.2, 0), drum(.9, 13, 18), 'hat', R=G); c.hull(k(11, 11, 2), disc(.8, 3.6, 12), 'moon', R=G)
    if q > .05:                                                    # the sheet over everything: he is a ghost now, and ghosts have no bedtime
        c.new(); base = h((0, 0, 0))
        for y in np.linspace(0, 1, 12):
            yy = lerp(base[1] + 10, 5, y * q); r0 = 13.4 + 7 * y ** 1.3; c.hull(np.array([base[0] - 2 * y, yy, base[2]]), drum(2.6, r0, 22, r0 - .6), 'sheet', new=False)
        c.blob(base + (0, 9, 0), (13.4, 7, 13.4), 'sheet', new=False)
        for s in (-1, 1): e = base + K[:, 2] * 13.4 + F @ np.array([5.4, 2, 5 * s]); stamp(c, e, ['###', '###', '###', '###'], 14)
        stamp(c, base + K[:, 2] * 13.6 + F @ np.array([6, -7, 0]), [' ### ', '#####', ' ### '], 14)
        for i in range(9): x = (i - 4) * 4.6; stamp(c, np.array([base[0], 12 + 9 * (i % 3), base[2]]) + K[:, 0] * x + K[:, 2] * 19, [' oo', 'oo ', ' oo'], 12, tones={'o': hexc('7c8ccc')})
    if p.get('blind'):                                              # the knot has slipped up, over his eyes
        [c.tube([h((12.6 * np.cos(a), 1.6 + y, 13 * np.sin(a))) for a in np.linspace(-1.9, 1.9, 15)], [2.3], 'sheet', new=y == -2) for y in (-2, 1, 4)]
    near, _, d = f.arm(1, (0, 32, 8.6), 9, 9, [3, 2.6, 2.4], 'dusk' if q < .6 else 'sheet')
    # the torch of the large family
    D = rot('z', p['aimN']); g = lambda x, y=0, z=0: near + D @ np.array([x, y, z], float); b = p['beam']
    if q < .6:
        c.tube([g(-6), g(8)], [2.8], 'torch'); c.tube([g(7), g(12)], [3, 5.4], 'torch'); c.hull(g(12.6), slab(1, 5.8, 5.8, 1.6), 'torch', R=D); c.blob(g(13.4), (1.6, 4.9, 4.9), 'beam', R=D); c.blob(near, 3.2, 'glove')
    else:                                                           # it shines through the cloth, from below, as it should
        c.blob(near, 4.6, 'sheet', new=False); c.blob(far, 4.6, 'sheet', new=False); v = h((0, 0, 0)) + K[:, 2] * 17 + (2, -19, 0); c.blob(v, (6.4, 7.6, 1.2), 'beam', R=K)
    if p['sleep'] >= 0: sleepy(c, h((4, 24, 8)), p['sleep'])
    img, twin, ax = f.finish(MATS, near, g(12), far); return light(img, ax['hilt'], ax['tip'], 34 * b if q < .6 else 0), twin, ax


def frames():
    F = moves(REST, reach=20, top=52, low=16, step=9, jump=5, heavy=.7); s = lambda t: np.sin(6.283 * t)
    F['idle'] = [REST | dict(phase=i / 6, squash=1 + .025 * s(i / 6), aimN=8 + 9 * s(i / 6), nod=3 * s(i / 6), handF=(8, 24 + s(i / 6), -15), hat=.12 * s(i / 6)) for i in range(6)]; I = F['idle'][0]
    a = REST | dict(pos=(-5, 0, 0), lean=-9, handN=(-6, 40, 16), aimN=96, beam=.3, eyes='fierce', wave=.1); b = REST | dict(pos=(8, 0, 0), lean=9, handN=(25, 32, 9), aimN=-4, beam=1., eyes='fierce', wave=.7, mouth=1)
    F['wind'] = [mix(I, a, k) for k in (.4, .8, 1)]; F['slash'] = [b, b | dict(aimN=-14), mix(b, I, .5), mix(b, I, .85)]
    r = REST | dict(pos=(-3, 0, 0), handN=(4, 54, 22), handF=(4, 54, -22), over=1., beam=.2, aimN=80, eyes='fierce', wave=.2)
    F['raise'] = [REST | dict(handN=(4, 44, 13), handF=(0, 46, -13), aimN=80, wave=.5, beam=.2, eyes='fierce'), r | dict(over=.35), r | dict(over=.7), r]; x = r | dict(pos=(14, 7, 0), lean=12, handN=(16, 44, 25), handF=(16, 46, -25), aimN=0, beam=.8, wave=.6)
    F['final'] = [x | dict(pos=(6, 10, 0)), x, x | dict(pos=(14, 0, 0), squash=.92), mix(x, I, .5) | dict(over=.4), I]
    y = REST | dict(yawn=1., eyes='shut', lean=-7, nod=-10, handF=(11, 41, -4), elbow=0, aimN=-50, beam=.25, hat=-.3); F['yawn'] = [mix(I, y, .5) | dict(eyes='open', tired=1.), y, y | dict(yawn=.8, nod=-7), mix(I, y, .4) | dict(eyes='open', tired=1.)]
    z = REST | dict(eyes='shut', lean=8, nod=20, squash=.95, handN=(15, 18, 14), aimN=-64, beam=.2, handF=(9, 17, -13), hat=.55, blind=1); F['nap'] = [z | dict(squash=.95 + .02 * s(i / 4), sleep=i / 4, lean=8 + 2 * s(i / 4)) for i in range(4)]
    h = F['hurt'][0] | dict(hat=-1., beam=.3); F['hurt'] = [h, mix(h, I, .5) | dict(eyes='shut')]
    d = z | dict(blind=0, pos=(0, -3, 0), squash=.86, hat=.2, beam=.1, handF=(13, 30, 2)); F['down'] = [mix(h, d, .6) | dict(eyes='shut'), d | dict(squash=.92), d | dict(sleep=.1), d | dict(sleep=.5)]; return F
