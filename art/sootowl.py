"""Soot Owl: it lives in a chimney, and every sneeze is a small cloud."""
import numpy as np
from dusk import GLOW, INK, R, SOFT, axes, nightcap, pose as make, sheet, sleepy
from raster import Canvas, bezier, hexc, lerp, mix, rot

MATS = SOFT | {
    'soot':   (R('140f22', '2c2444', '50446e', '8c7eb0', 'd8ccec'), .1, .05),
    'wing':   (R('100c1c', '241d3a', '40365e', '786a9c', 'c8bce4'), .1, .04),
    'ash':    (R('544c68', '84799a', 'b8adc4', 'e4dce8', 'ffffff'), .1, .06),
    'iris':   (R('e07820', 'ffb030', 'ffe070', 'fff8c8'), 'glow'),
    'beak':   (R('78301c', 'c06020', 'f8a028', 'ffd860', 'fff8b8'), .5),
    'smoke':  (R('201830', '3c3054', '5c4e78', '8a7ca4', 'c4b8d4'), 0, .08),
}
W, H, OX, OY = 164, 116, 86, 12
SIZE = (W, H, OX, OY)
BASE = dict(pos=(0, 0, 0), lean=4, twist=0, squash=1.0, wingN=0.0, wingF=0.0, sweep=0.0, beak=0.0, tuft=0.0, turn=0, nod=0, eyes='open', soot=0.0, cap=-1.0, sleep=-1.0,
            footN=(2, 0, 7), footF=(5, 0, -7), claw=0.0)


def pose(**kw): return make(BASE, **kw)


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=32, pitch=9, mirror=True); c.world = rot('z', 0) * 1.15; c.stretched = True
    q = p['squash']; o = np.array(p['pos'], float) + (0, 6, 0); B = rot('z', -p['lean']); T = B @ rot('y', p['twist']); w = q ** -.5
    at = lambda v: o + T @ (np.array(v, float) * (w, q, w))
    for foot, s in ((p['footF'], -1), (p['footN'], 1)):
        foot = np.array(foot, float) + np.array(p['pos']) * (1, 1, 1) * (1 if p['pos'][1] > 3 else 0); c.tube([at((0, 4, 6 * s)), foot + (0, 2, 0)], [3.6, 2.2], 'soot')
        for a in (-34, 0, 34): c.tube([foot + (0, 1.6, 0), foot + rot('y', a) @ np.array([6 + 2 * p['claw'], 1 - 2 * p['claw'], 0])], [1.9, 1.1], 'beak')
    for z in (-6, 0, 6): c.tube([at((-12, 8, z)), at((-22, 5, z * 1.3))], [4.2, 2.4], 'wing')
    c.blob(at((0, 17, 0)), (18 * w, 17.5 * q, 18 * w), 'soot'); c.blob(at((0, 29, 0)), (16.4 * w, 12.5 * q, 17.4 * w), 'soot', new=False)
    c.blob(at((5, 12.5, 0)), (14.4, 11.4 * q, 13.6), 'ash')
    for y, n in ((17, 3), (12, 4), (7, 3)):                       # feathers like small roof tiles
        for i in range(n): z = (i - (n - 1) / 2) * 6.4; x = 19.4 - abs(z) * .32 - abs(y - 12) * .16; c.tube([at((x, y + 1.4, z)), at((x + .5, y - 1.2, z))], [1.5, .8], 'soot')

    def wing(u, s, sweep):
        """u: 0 lies on the body, 1 is spread out to the side; sweep brings it forward."""
        sh = at((-1, 27, 14.5 * s)); a = np.radians(-78 + 118 * u); out = np.array([22 * np.sin(np.radians(sweep)), 24 * np.sin(a), s * (4 + 20 * np.cos(a) * u * np.cos(np.radians(sweep)))])
        tip = sh + T @ out
        for i in range(5): t = i / 4; e = lerp(sh + T @ np.array([-9 + 1 * i, -19 + 3 * u * i, 2 * s]), tip + T @ np.array([-5 * (1 - t), -4 * (1 - t), 0]), .35 + .65 * t); c.tube([sh, lerp(sh, e, .55), e], [4.6, 4.6, 2.2], 'wing', new=i % 2 == 0)
        return tip
    far = wing(p['wingF'], -1, p['sweep'])
    F = T @ rot('y', -16 + p['turn']) @ rot('z', -p['nod']); hd = at((3, 30, 0)); h = lambda v: hd + F @ np.array(v, float)
    if p['cap'] < 0:
        for s in (-1, 1): c.tube([h((-2, 8, 9.6 * s)), h((-3 - 2 * p['tuft'], 15 + 4 * p['tuft'], 13.4 * s))], [4, .9], 'soot')
    for s in (-1, 1):                                             # a face like two plates
        c.blob(h((11.4, 0, 6.4 * s)), (4.6, 7.8, 7.8), 'ash', R=F @ rot('y', -16 * s))
        e = h((15.4, .4, 6.6 * s))
        if p['eyes'] == 'shut': c.dot(e, 6, 1, INK, dy=1); c.dot(e, 1, 1, INK, dx=-3); c.dot(e, 1, 1, INK, dx=3)
        else:
            c.blob(h((14.4, .4, 6.6 * s)), (1.8, 5, 5), 'iris', R=F @ rot('y', -16 * s)); c.dot(e, 4, 4, INK); c.dot(e, 1, 1, hexc('ffffff'), dx=-1, dy=-1)
            if p['eyes'] == 'fierce': c.tube([h((16.6, 6.4, 11 * s)), h((18, 2.8, 2 * s))], [1.7], 'soot')
    k = p['beak']; c.tube([h((16, -1.4, 0)), h((21, -3 + k, 0)), h((21.6, -6 + 1.4 * k, 0))], [3.2, 2.2, .7], 'beak')
    if k > .1: c.tube([h((16, -4, 0)), h((19.6, -6.6 - 3 * k, 0))], [2.4, .9], 'beak')
    if p['cap'] >= 0: nightcap(c, h((-1, 9, 0)), F, 10, p['cap'])
    near = wing(p['wingN'], 1, p['sweep'])
    m = h((25, -4, 0)); u = p['soot']
    if u > 0:
        r = np.random.default_rng(3)
        for i in range(9): d = np.array([4 + 20 * r.random() * u, 14 * (r.random() - .4) * u, 16 * (r.random() - .5) * u]); c.blob(m + d, (2.6 + 3.4 * r.random()) * min(.5 + u, 1.3), 'smoke', new=i % 2 == 0)
    if p['sleep'] >= 0: sleepy(c, h((6, 10, 8)), p['sleep'])
    c.cut(H - OY + 4); img, twin = c.finish(MATS, front=-1, ember=GLOW); ax = axes(c, W, H, OX, OY)
    return img, twin, dict(hilt=ax(near), tip=ax(m if u or k > .4 else near), off=ax(m))


def frames():
    F = {'idle': []}
    for i in range(6):                                            # it turns its head as only owls can
        t = i / 6; s, k = np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)
        F['idle'].append(pose(squash=1 + .025 * s, turn=16 * s, nod=2 * k, wingN=.05 + .03 * k, wingF=.05, tuft=.2 * s))
    idle = F['idle'][0]; go, back = sheet(idle, mix)
    a = pose(pos=(-6, 4, 0), lean=-12, wingN=.95, wingF=.9, sweep=-34, footN=(2, 1, 8), footF=(6, 2, -8), eyes='fierce', tuft=1, squash=1.04)
    F['wind'] = go(a)
    b = pose(pos=(12, 2, 0), lean=24, wingN=.55, wingF=.5, sweep=74, eyes='fierce', tuft=-.6, footN=(-2, 0, 8), footF=(4, 0, -7))
    F['slash'] = [b, b | dict(wingN=.35, wingF=.3)] + back(b, eyes='fierce')
    d = pose(pos=(-5, -1, 0), lean=-16, nod=-18, squash=.94, wingN=.3, wingF=.3, sweep=-20, eyes='fierce', beak=.2, tuft=.6)
    F['draw'] = go(d)
    e = pose(pos=(13, 1, 0), lean=32, nod=10, squash=1.05, wingN=.7, wingF=.7, sweep=-50, eyes='fierce', beak=.9, tuft=-1, footN=(-4, 0, 7), footF=(3, 0, -7))
    F['stab'] = [e, e | dict(beak=.1)] + back(e, eyes='fierce')
    # up it goes, and then all of it comes down
    r = pose(pos=(-2, 20, 0), lean=-14, wingN=1.15, wingF=1.1, sweep=-10, footN=(6, 3, 7), footF=(9, 4, -7), claw=1, eyes='fierce', tuft=1, squash=1.05)
    F['raise'] = [mix(idle, r, t) | dict(eyes='fierce', wingN=u, wingF=u) for t, u in ((.4, .5), (.7, 1.1), (.9, .6), (1, 1.15))]
    x = pose(pos=(15, 0, 0), lean=26, wingN=.8, wingF=.8, sweep=48, footN=(10, 0, 8), footF=(14, 0, -7), claw=1, eyes='fierce', squash=.86, tuft=-1, beak=.5)
    F['final'] = [mix(r, x, .55) | dict(eyes='fierce'), x, x | dict(squash=.94)] + back(x, eyes='fierce')
    # a sneeze
    g = pose(pos=(-4, 0, 0), lean=-14, nod=-26, squash=1.08, wingN=.2, wingF=.2, sweep=20, eyes='shut', beak=.5, tuft=.8)
    F['gather'] = go(g, eyes='shut')
    v = pose(pos=(6, -1, 0), lean=26, nod=8, squash=.88, wingN=.4, wingF=.4, sweep=-40, eyes='shut', beak=1, tuft=-1, soot=.5)
    F['cast'] = [v, v | dict(soot=1.1), v | dict(soot=1.5, beak=.3), mix(v, idle, .6) | dict(soot=0, eyes='open')]
    hurt = pose(pos=(-8, 3, 0), lean=-22, wingN=.8, wingF=.8, sweep=30, eyes='shut', nod=-10, footF=(10, 6, -7), beak=.7, tuft=1)
    F['hurt'] = [hurt, mix(hurt, idle, .5) | dict(eyes='shut')]
    d1 = pose(pos=(-1, -3, 0), lean=4, squash=.9, wingN=.15, wingF=.15, eyes='shut', nod=12, footN=(4, 0, 8), footF=(6, 0, -8))
    d2 = pose(pos=(0, -5, 0), lean=6, squash=.82, wingN=0, wingF=0, eyes='shut', nod=20, cap=1.0, footN=(8, 0, 8), footF=(9, 0, -8), sleep=.1)
    F['down'] = [mix(hurt, d1, .6) | dict(eyes='shut'), d1, d2, d2 | dict(sleep=.45, squash=.85)]
    return F
