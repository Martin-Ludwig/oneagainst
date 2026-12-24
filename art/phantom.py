"""Phantom: a dress shirt that was never picked up from the laundry. It hangs in the air
like a bell, and a small light inside is its tongue."""
import numpy as np
from raster import Canvas, bezier, lerp, mix, rot, hexc
from graveyard import BONE, GHOST, R, SOUL, axis, pose as make, rags, sheet, wisp

MATS = GHOST | BONE | {
    'linen': (R('4a5ca4', '7494cc', 'a4c8e4', 'd4ecf4', 'ffffff'), .1, .13),
    'stripe': (R('3c4a94', '5474b8', '749cd0', '94c4dc', 'c0e4ec'), .1, .12),
    'lining': (R('16244c', '1e3c68', '285c80', '348490', '58b4b0'), .1),
    'tie':   (R('1a0c34', '3c1450', '6c1c60', 'a83470', 'e86c8c'), .4),
    'face':  (R('0c1030', '10183c', '142448', '1c3458', '284c6c'), 0),
}
W, H, OX, OY = 132, 116, 66, 10
SIZE = (W, H, OX, OY)

BASE = dict(pos=(0, 0, 0), swing=0, twist=0, flare=0.0, long=1.0, wave=1.0, phase=0.0, cuffN=(-9, 33, 27), cuffF=(19, 35, -19), eyes='open', mouth=.35, look=0.0,
            hair=1.0, tongue=0.0, light=.5, guests=0.0, flat=0.0, drag=0.0, elbow=9.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=56, pitch=7, mirror=True)
    a0 = 2 * np.pi * p['phase']; L = 47 * p['long'] * (1 - .80 * p['flat']); low = 12 * (1 - p['flat'])
    top = np.array([0, low + L, 0]) + np.array(p['pos'], float)
    T = rot('z', p['swing']) @ rot('y', p['twist'])          # it swings from its collar
    at = lambda v: top + T @ np.array(v, float)
    f = 1 + p['flare']

    def body(u, v, out=0.):
        a = 2 * np.pi * u - np.pi                             # the front is in the middle
        s = np.interp(v, (0, .03, .08, .30, .62, 1), (5.0, 5.4, 13.0, 12.8, 13.0, 15.6 + 8 * p['flat'])); d = np.interp(v, (0, .03, .08, .30, .62, 1), (4.6, 5.0, 7.6, 9.4, 10.0, 12.0 + 8 * p['flat']))
        w = max(v - .50, 0) / .50; k = 1 + (f - 1) * w ** 1.2
        fold = (1.3 * w * np.cos(a * 6 + a0) + 1.0 * w * np.cos(a * 3 - a0 + 1)) * p['wave']
        y = -L * v ** (1.0) - 1.0 * abs(np.sin(a)) * min(v / .08, 1) * (v < .3)
        x = (d * k + fold + out) * np.cos(a) + p['drag'] * -11 * w ** 1.6 + 1.6 * np.sin(a0 - v * 4) * w * p['wave']
        return at((x, y + 1.5 * w * np.cos(a * 3 + a0) * p['wave'], (s * k + fold * .8 + out) * np.sin(a)))
    reach = rags(8, 8, .17)

    # the light inside, that rings it
    tongue = at((L * .1 * 0 + 11 * p['tongue'] - 9 * p['drag'], -L * 1.02 - 1.5 + 1.5 * abs(p['tongue']), 0))
    if p['flat'] < .5:
        c.tube([at((0, -L * .55, 0)), tongue], [.8], 'dusk')
        r = 2.6 + 2.6 * p['light']; c.blob(tongue, r, 'orb')

    def sleeve(cuff, s):
        sh = at((-.5, -6.6 + 3 * p['flat'], 11.4 * s)); cuff = np.array(cuff, float) + np.array(p['pos'], float) * (1, 1, 0) + np.array([0, low - 9, 0])
        el = lerp(sh, cuff, .55) + np.array([0, p['elbow'] * (1 - p['flat']), 1.6 * s]) + np.array([0, 1.6 * np.sin(a0 + s), 0]) * p['wave']
        pts = np.array(bezier([sh, el, cuff], 9)); d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
        cut = rags(5, 11 + s, .16)
        def tube(u, v):
            q = np.array([np.interp(v * 8, range(9), pts[:, k]) for k in range(3)]); e = np.array([np.interp(v * 8, range(9), d[:, k]) for k in range(3)])
            n1 = np.cross(e, (0, 0, 1)) + 1e-6; n1 /= np.linalg.norm(n1); n2 = np.cross(e, n1)
            a = 2 * np.pi * u; r = (4.6 + 1.7 * v ** 2) * (1 - .35 * p['flat']) + .7 * v * np.cos(a * 4 + a0) * p['wave'] + 1.3 * (v > .74)
            return q + r * (np.cos(a) * n1 + np.sin(a) * n2)
        sheet(c, tube, 20, 10, lambda u, v: 'stripe' if int(u * 20) % 4 == 1 and v < .72 else 'linen', 'lining', lambda u, v: v < cut(u) + .04)
        e = d[-1]; c.blob(cuff - e * 1.5, 2.4, 'dusk' if p['flat'] < .5 else 'face')
        return cuff + e * 3
    far = sleeve(p['cuffF'], -1)
    sheet(c, body, 64, 20, lambda u, v: 'stripe' if int(u * 64) % 4 == 1 else 'linen', 'lining', lambda u, v: v < reach(u))

    # collar and buttons
    if p['hair'] > .15: wisp(c, at((0, -1.5, 0)), 17 * p['hair'], 4.6 * min(p['hair'], 1.1), (-5 - 8 * p['drag'], 0), p['phase'], 3)
    c.blob(at((.4, .6, 0)), (4.4, 1.2, 4.6), 'face', R=T)
    c.tube([at((5.0 * np.cos(a), 1.6 + .8 * -np.cos(a), 5.4 * np.sin(a))) for a in np.linspace(.75, 2 * np.pi - .75, 14)], [1.6], 'linen')
    c.poly([at((7.0, 1.0, -3.4)), at((7.0, 1.0, 3.4)), at((9.4, -5.4, 0))], 'face')
    for s in (-1, 1):
        c.poly([at((8.6, 2.0, 1.6 * s)), at((3.6, 2.8, 6.6 * s)), at((11.4, -4.4, 9.4 * s)), at((11.6, -4.0, 3.4 * s))], 'linen', normal=T @ np.array([.5, .7, .4 - .3 * s]))
        c.hull(at((12.6, -5.0, 4.2 * s)), [((0, 0, 1), 3.2), ((0, 0, -1), 3.2), ((1, 0, 0), 1.6), ((-1, 0, 0), 1.6), ((0, .8, -.45 * s), 2.0), ((0, -.8, -.45 * s), 2.0)], 'tie', R=T)
    c.blob(at((13.4, -5.0, 0)), (1.5, 1.7, 1.5), 'tie')

    # the face has slipped down to the chest
    fr = lambda y, z: (lambda q: q + T @ np.array([.4, 0, 0]))(body(.5 + np.arctan2(z, 10) / (2 * np.pi), y))
    shut, fierce = p['eyes'] == 'shut', p['eyes'] == 'fierce'
    if p['flat'] < .6:
        for s in (-1, 1):
            if shut: c.tube([fr(.36, 9.0 * s) + c.toward(1.5), fr(.395, 5.6 * s) + c.toward(1.5), fr(.36, 2.4 * s) + c.toward(1.5)], [1.1], 'face'); continue
            c.blob(fr(.38, 5.6 * s), (2.0, 5.4 if not fierce else 4.4, 4.0), 'face', R=T @ rot('x', (26 if fierce else -12) * s))
            c.blob(fr(.395, 5.3 * s) + T @ np.array([1.9, .9 * p['look'], 0]), (1.0, 2.3, 1.9), 'orb', R=T)
        m = p['mouth']
        c.blob(fr(.55 + .03 * m, .3), (2.2, 1.2 + 5.6 * m, 2.6 + 2.2 * m), 'face', R=T)
        if m > .6: c.blob(fr(.58 + .05 * m, .3) + T @ np.array([1.4, 0, 0]), (1.2, 2.4 * m, 2.2 * m), 'dusk', R=T)
        c.blob(fr(.79, 0) + T @ np.array([.4, 0, 0]), 1.2, 'gold')
    near = sleeve(p['cuffN'], 1)

    k = p['guests']
    if k > 0:                               # small lights gather around the cuffs
        for i in range(7):
            w = a0 + i * .9; t = (i / 7 + p['phase']) % 1
            for q, s in ((near, 1), (far, -1)):
                b = q + np.array([5 * np.cos(w * 2 + s), 3 + 17 * t * k, 4 * np.sin(w * 2)]) + c.toward(4); r = (1.9 - 1.3 * t) * k
                if (i + (s > 0)) % 2: c.blob(b, r + .5, 'soul0'); c.blob(b + c.toward(2), r, 'soul2')
    img, twin = c.finish(MATS, front=-1, ember=SOUL)

    # cloth lets the night through, most of all where it is worn; light does not
    glow = np.zeros(img.shape[:2], bool)
    for name, m in MATS.items():
        if m[1] == 'glow' or name == 'face':
            for col in m[0]: glow |= (img[..., :3] == col).all(-1)
    foot = np.clip((H - OY - low * .4 - np.arange(H)) / (L * .62 + 4), 0, 1)[:, None] * np.ones((1, W))
    thin = np.array([128, 160, 190, 212])[np.clip(foot * 4, 0, 3).astype(int)]
    if p['flat'] > .5: thin[:] = 224
    img[..., 3] = np.where(img[..., 3] == 0, 0, np.where(glow, 255, thin))
    ax = axis(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(near), off=ax(far if p['guests'] > 0 else tongue))


def frames():
    F = {}
    F['idle'] = []
    for i in range(8):          # hangs in the air as if on a line
        t = i / 8; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(phase=t, pos=(1.0 * k, 1.8 * s, 0), swing=2.5 * k, cuffN=(-9 + 1.5 * k, 33 + 2.4 * k, 27), cuffF=(19 - 1.5 * s, 35 + 2.4 * s, -19), elbow=9 - 2 * k, tongue=.22 * k, light=.5 + .1 * s))
    idle = F['idle'][0]
    go = lambda b, **kw: [mix(idle, b, t) | dict(phase=i / 4) | kw for i, t in enumerate((.35, .7, .9, 1))]
    # it is the bell: it swings back, and then it tolls
    back = pose(pos=(-5, 3, 0), swing=-24, flare=.34, wave=.6, cuffN=(-22, 47, 22), cuffF=(13, 52, -20), elbow=0, eyes='fierce', mouth=.15, tongue=-.9, light=1.0, hair=1.15, drag=.1)
    F['gather'] = go(back)
    toll = pose(pos=(6, 1, 0), swing=30, flare=.46, wave=.7, cuffN=(-6, 40, 30), cuffF=(29, 42, -20), elbow=4, eyes='fierce', mouth=1.0, tongue=1.0, light=1.2, hair=1.1, phase=.2)
    F['cast'] = [toll, toll | dict(swing=-14, tongue=-1.0, phase=.5, pos=(2, 1, 0)), toll | dict(swing=12, tongue=.8, phase=.8, mouth=.7, flare=.25, pos=(1, 1, 0)), mix(toll, idle, .7)]
    # it spreads its sleeves and somebody comes
    rise = pose(pos=(-1, 9, 0), swing=-5, long=1.10, wave=1.4, cuffN=(-9, 63, 26), cuffF=(17, 65, -20), elbow=-7, eyes='shut', mouth=.75, light=.9, hair=1.5, guests=.8)
    F['call'] = go(rise)
    greet = pose(pos=(3, 5, 0), swing=8, flare=.22, wave=1.4, cuffN=(-4, 56, 31), cuffF=(30, 56, -20), elbow=-5, eyes='open', mouth=1.0, light=1.3, hair=1.3, guests=1.2, look=1)
    F['come'] = [greet, greet | dict(phase=.4), mix(greet, idle, .6) | dict(guests=.5, phase=.7)]
    hurt = pose(pos=(-6, 3, 0), swing=-16, long=.90, wave=1.8, cuffN=(-2, 55, 28), cuffF=(24, 52, -18), elbow=-3, eyes='shut', mouth=.9, hair=.6, drag=-.8, tongue=.8, light=.2, phase=.4)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    # the light goes out and what falls down is laundry
    d1 = pose(pos=(-2, 2, 0), long=.95, flat=.25, wave=1.4, cuffN=(-6, 50, 26), cuffF=(17, 50, -18), elbow=0, eyes='shut', mouth=.6, hair=.45, light=0, phase=.3)
    d2 = pose(pos=(0, 0, 0), flat=.72, wave=1.1, cuffN=(-7, 13, 28), cuffF=(20, 15, -20), eyes='shut', hair=.12, light=0, phase=.5)
    d3 = pose(pos=(0, 1.0, 0), flat=.97, wave=.9, cuffN=(-9, 9.5, 29), cuffF=(22, 10, -21), eyes='shut', hair=0, light=0, phase=.6)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d3]
    F['wind'], F['slash'] = F['gather'], F['cast']         # it has no hands to hit with
    return F
