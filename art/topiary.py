"""The Topiary, first boss of Evenfield: one neighbour has cut a peacock, the other one a teapot, and it is the same bush."""
import sys
import numpy as np
from evenfield import *
from raster import mix

W, H, OX, OY = SIZE = (224, 168, 110, 12)
MATS = EVEN
# side: 0 peacock, 1 teapot; turn: 0 to 1 half a turn, flat like a sign; both: stuck between them; fan: how far the tail is open; tip: how far it leans to pour
REST = BASE | dict(lean=0, side=0., turn=0., both=0., fan=1., tip=0., pour=0., wings=0., wild=0., urchin=0., swing=0., clap=0.)


def planter(c, o, t):
    """A tub of boards that both have painted, each in a color of their own, up to exactly the middle."""
    for i in range(8):
        x = -24.5 + 7 * i; m = 'creamp' if x < 0 else 'mintp'; c.hull(o + (x, 11, 17), slab(3.3, 9, 1.6, .7), m); c.mark(o + (x, 17, 19), -2, 3); c.mark(o + (x, 5, 19), -2, 3)
    c.hull(o + (0, 10, 0), slab(27, 8, 16), 'trunk'); c.hull(o + (28, 11, 0), slab(1.6, 9, 17, .7), 'mintp'); c.hull(o + (-28, 11, 0), slab(1.6, 9, 17, .7), 'creamp'); [c.tube([o + (29.8, 4, z), o + (29.8, 18, z)], [.4], 'mint', new=False) for z in (-8, 0, 8)]
    for y in (6, 16): c.tube([o + (-28, y, 18.8), o + (28, y, 18.8), o + (30, y, 0)], [1.1], 'steel')
    c.hull(o + (0, 19.6, 0), slab(26, 1.6, 15.6, .8), 'soil'); [c.blob(o + (x, 21, z), 1.6, 'soil', new=False) for x, z in ((-20, 9), (-9, 13), (4, 11), (15, 13), (21, 6))]
    for x in (-19, 19): c.hull(o + (x, 3, 19), disc(1.5, 4.2, 14), 'trunk', R=rot('y', 90)); c.blob(o + (x, 3, 21), 1.2, 'steel')
    for x, z, m in ((-22, 14, 'bloom'), (-14, 15, 'lilac'), (13, 15, 'bloom'), (22, 13, 'lilac')): c.tube([o + (x, 20, z), o + (x + np.sin(t + x), 25, z)], [.8], 'tea'); flower(c, o + (x + np.sin(t + x), 26.4, z), 1.5, m)


def tail(c, g, p, half=0):
    """The wheel: eleven feathers from the shears, each with a round eye and a flower in it."""
    F = facing(c); k = p['fan']; root = g(-6, 38, -7)
    for row, (n, r, w) in enumerate(((11, 55, 8.4), (8, 38, 7.4))):
        for i in range(n):
            u = i / (n - 1) * 2 - 1; a = np.radians(90 + u * (24 + 74 * k) + 6 * p['swing'] * (1 - abs(u)) + (1 - k) * 26); d = F @ np.array([np.cos(a), np.sin(a), 0.]); b = root + F[:, 2] * (row * 5 - 6 + .1 * i); e = b + d * (r + 4 * (1 - k))
            if half and d @ F[:, 0] > .1: continue
            c.tube([b + d * 14, b + d * (r - 6)], [3, 5.2], ('box', 'box2')[row], new=True); clipped(c, e, (w, w, 3.4), ('box', 'box2')[row], seed=i + 20 * row, R=F, n=16); q = e + F[:, 2] * 3
            ring(c, q, F[:, 0], F[:, 1], w * .56, .9, 'honey', 15); c.blob(q, (w * .5, w * .5, 1), 'lilac', R=F); c.blob(q + F[:, 2], (w * .22, w * .26, 1), 'berry', R=F)


def peacock(c, g, p, half=False):
    """Slim in front, a wheel behind. half: only what lies in front."""
    s = p['swing']; clipped(c, g(2, 41, 0), (17, 14, 12), 'box2', 1, R=rot('z', 14), n=70)
    N = bezier([g(10, 47, 0), g(24, 56, 2), g(8 + 4 * s, 70, 2), g(20 + 7 * s, 84, 2)], 12); [clipped(c, q, 8.6 - .46 * i, 'box2', 40 + i, new=i == 0, n=7) for i, q in enumerate(N)]
    h = N[-1]; clipped(c, h, (8.2, 7.4, 7), 'box2', 60, n=12); F = facing(c); f = lambda x, y: h - F[:, 0] * (2 - x) + F[:, 1] * (y + 1) + F[:, 2] * 7; eyes(c, f, 3.4, p['eyes'])
    b = h + (7, -1, 0); m = p['mouth']; c.tube([b, b + (6, -1 + m, 0), b + (10, -3.6 + 2 * m, 0)], [2.6, 2, .7], 'honey'); m > .2 and c.tube([b + (0, -2, 0), b + (6, -4 - 3 * m, 0)], [1.8, .7], 'honey')
    for i, a in enumerate((-26, 0, 26)): d = rot('z', a + 8 - 8 * s) @ np.array([0, 1., 0]); q = h + d * 6; c.tube([q, q + d * 9], [.8], 'trunk'); clipped(c, q + d * 11, 2.7, 'box', 70 + i, n=4); c.blob(q + d * 11 + F[:, 2] * 2.4, 1.1, 'lilac')
    for z in (-1, 1): w = p['wings']; a = g(-2, 45, 11 * z); e = a + np.array([-12 + 22 * w, -4 + 20 * w, 7 * z]); c.tube([a, lerp(a, e, .5) + (0, 3, 2 * z), e], [6.4, 6, 2.6], 'box'); [c.tube([lerp(a, e, q), lerp(a, e, q) + np.array([-5 + 4 * w, -5, 1 * z])], [2.8, 1.2], 'box') for q in (.3, .6, .9)]


def pot(c, g, p, half=False):
    """Round and low, with a lid, a spout in front and a handle behind. half: only what lies behind."""
    s = p['swing']; F = facing(c); B = g(0, 48, 0)
    H_ = bezier([g(-20, 62, 0), g(-60, 78, 0), g(-62, 28, 0), g(-20, 34, 0)], 17); [clipped(c, q, 5.6, 'tea', 100 + i, new=i == 0, n=5) for i, q in enumerate(H_)]
    clipped(c, B, (29, 23, 24), 'tea2', 90, n=0 if half else 230); c.hull(g(0, 27, 0), drum(2.6, 17, 20, 15), 'tea')
    R_ = g(0, 0, 0) * 0; ring(c, g(0, 66, 0), (1, 0, 0), (0, 0, 1), 16.6, 2.4, 'tea', 30); clipped(c, g(0, 68, 0) + p['tip'] * np.array([3, 2, 0]), (15, 6.4, 13), 'tea2', 95, n=40); k = g(0, 77, 0) + p['tip'] * np.array([5, 3, 0]); clipped(c, k, 4.6, 'tea', 96, n=10); flower(c, k + (0, 4.6, 1), 1.8)
    if half: return
    S = bezier([g(20, 40, 0), g(42, 40, 0), g(36, 60, 0), g(54, 68, 0)], 14); [clipped(c, q, 8.6 - .36 * i, 'tea2', 120 + i, new=i == 0, n=7) for i, q in enumerate(S)]; e = S[-1]; ring(c, e + (2.4, 1.4, 0), rot('z', -40) @ np.array([0, 1., 0]), (0, 0, 1), 4, 1.6, 'tea', 15); c.blob(e + (2.6, 1.6, 0), (2, 3, 3), 'berry')
    for i in range(9):                                                                                                                                 # a band of flowers, as on good china
        a = -1.25 + i * .32; q = B + F @ np.array([25 * np.sin(a), -8 - 3 * np.cos(a), 21 * np.cos(a)]); flower(c, q + F[:, 2] * 3, 1.7, ('bloom', 'lilac')[i % 2])
    f = lambda x, y: B - F[:, 0] * (8 - x) + F[:, 1] * (y + 5) + F[:, 2] * 24; eyes(c, f, 6, p['eyes']); mo = lambda x, y: c.mark(f(x, y), INK, 9)
    if p['mouth'] > .3: [mo(x, y) for x in (-2, -1, 0, 1, 2) for y in (-5, -6, -7) if abs(x) + abs(y + 6) < 3]
    else: [mo(x, -5 - (abs(x) < 2)) for x in (-3, -2, -1, 0, 1, 2, 3)]
    for z in (-1, 1):
        if p['wings'] > .05: w = p['wings']; a = g(4, 50, 23 * z); e = a + np.array([14 * w + 4, 4 + 16 * w, -3 * z * w]); c.tube([a, e], [5, 3.6], 'tea'); clipped(c, e, 5, 'tea2', 130 + z, n=8)


def stream(c, a, b, k, t):
    """Tea, or only rain water. It hits the foe, and the rest its own tub."""
    a, b = np.array(a, float), np.array(b, float); L = bezier([a, a + (12, 4, 0), lerp(a, b, .8) + (6, 14, 0), b], 22); n = int(22 * k); c.tube(L[:max(2, n)], [2, 3.2, 4], 'water')
    for i in range(int(9 * k)): q = L[min(n - 1, 3 + 2 * i)]; c.blob(q + (3 * np.sin(i * 2.4 + t), 5 + 2 * np.cos(i * 1.7), 3), 1.3, 'water')
    if k > .9:
        for i in range(9): a_ = i / 9 * 6.283; c.blob(b + (9 * np.cos(a_), 3 + 5 * abs(np.sin(a_ + t)), 7 * np.sin(a_)), 1.8, 'water')


def tools(c, g):
    """What both have forgotten in it: shears, a line with pegs, and a small label that they could not agree on."""
    a = g(-14, 36, 15); F = facing(c)
    for s in (-1, 1): d = F @ np.array([.5 * s, 1, 0.]); c.tube([a, a - d * 11], [1, .5], 'steel'); c.tube([a, a + d * 7], [1.1], 'steel'); c.tube([a + d * 7, a + d * 13], [1.8], 'honey')
    c.blob(a + F[:, 2] * 1.4, 1.4, 'steel')


def urchin(c, f, p):
    """What both have cut together afterwards: a hedgehog, because it looks good from every side."""
    o = f.o; b = o + (0, 40, 0); g = np.random.default_rng(5); F = facing(c); clipped(c, b, (30, 24, 24), 'box', 3, n=100)
    for i in range(110):
        v = g.normal(0, 1, 3); v /= np.linalg.norm(v)
        if v[0] > .62 or v[1] < -.35: continue
        q = b + v * (29, 23, 23); d = v * (1, 1, 1) + (-.5, .35, 0); d /= np.linalg.norm(d); c.tube([q, q + d * 9], [2.8, .7], ('box2', 'tea', 'tea2')[i % 3])
    h = b + (25, -4, 2); clipped(c, h, (15, 13, 13), 'tea2', 7, n=40); n = h + (14, 0, 2); c.tube([h + (8, 0, 1), n], [7, 3], 'tea2', new=False); c.blob(n + (3, 1, 0), 3, 'berry')
    eyes(c, lambda x, y: h + F @ np.array([x - 1, y + 3, 17.]), 5, 'glad' if p['eyes'] == 'open' else p['eyes']); [clipped(c, h + (-5, 11, 9 * z), 4, 'box2', 8, n=5) for z in (-1, 1)]; [c.blob(o + (x, 21, 15), (5, 3, 4), 'tea') for x in (-12, 12)]; flower(c, b + (-4, 24, 12), 2.4)


def draw(p):
    f = Figure(p, SIZE, 1., yaw=26, pitch=9); c = f.c; o = f.o; t = p['phase'] * 6.283; planter(c, o * (1, 0, 1), t); q = p['squash']; T = rot('z', -p['lean'] - 24 * p['tip']) ; mid = o + (0, 22, 0)
    if p['urchin']: urchin(c, f, p); return f.finish(MATS, o + (40, 36, 0), o + (40, 36, 0), o)
    g = lambda x, y, z: mid + T @ (np.array([x, (y - 22) * q, z], float) * (q ** -.5, 1, q ** -.5)); c.tube([mid, g(-1, 30, 2), g(1, 40, 0)], [5, 4, 5], 'trunk'); c.tube([mid + (6, 0, 3), g(5, 30, 2), g(1, 36, 0)], [2.4, 2], 'trunk')
    tn = p['turn']
    if tn:                                                                                                                                               # seen from the edge it is hardly there
        s = max(abs(np.cos(np.pi * tn)), .1); I = np.linalg.inv(c.V); c.stretched = True; c.world = I @ np.diag([s, 1, max(s, .3)]) @ c.V
        k = p | dict(eyes='shut'); first = (tn < .5) == (p['side'] < .5)
        if s > .3:
            if first: tail(c, g, k)
            (peacock if first else pot)(c, g, k)
        else: [clipped(c, g(0, y, 0), (24, 9, 14), ('box', 'tea', 'box2', 'tea2')[i % 4], i, n=20) for i, y in enumerate(range(32, 96, 9))]
        c.world = np.eye(3); c.stretched = False
    elif p['both'] > .5: pot(c, g, p, True); peacock(c, g, p, True); flower(c, g(-8, 60, 24), 1.8)
    elif p['side'] < .5: tail(c, g, p); peacock(c, g, p); tools(c, g)
    else: pot(c, g, p); tools(c, lambda x, y, z: g(x - 2, y + 8, z + 10))
    if p['clap']:                                                                                                                                        # two sprigs with a clipped hand each, high in front
        F = facing(c); w = 3.5 + 17 * (1 - p['clap']); m = ('tea2', 'box2')[p['side'] > .5]; y0 = 52 if p['side'] < .5 else 88
        for s_ in (-1, 1):
            a = g(0, 44, 12) + F @ np.array([22. * s_, 0, 6]); b = g(0, y0, 12) + F @ np.array([w * s_, 0, 22.]); c.tube([a, lerp(a, b, .6) + F[:, 0] * 9 * s_, b - F[:, 1] * 6], [3.4, 2.6], 'trunk'); clipped(c, b, (3.6, 6, 3.4), m, 9, R=F @ rot('z', 14 * s_), n=10)
            for i in range(4): c.tube([b + F @ np.array([(-1.6 + 1.5 * i) * s_, 4, 0.]), b + F @ np.array([(-1.6 + 2.6 * i) * s_, 11 - .7 * abs(i - 1), 0.])], [1.7, 1.2], m)
    if p['wild']:
        for i, (x, y, r) in enumerate(((-18, 42, 15), (14, 40, 15), (0, 54, 17), (-10, 62, 10), (18, 58, 9), (2, 38, 17))): clipped(c, g(x, y, 4), r, ('box', 'tea', 'box2', 'tea2')[i % 4], 200 + i, n=40, wild=p['wild'])
        F = facing(c); eyes(c, lambda x, y: g(6, 50, 22) + F @ np.array([x, y, 5.]), 7, p['eyes'])
    e = g(58, 70, 0)
    if p['pour']: stream(c, e, o + (94, 6, 6), p['pour'], t); [c.blob(o + (20 + 3 * i, 24 + 2 * np.sin(t + 2 * i), 16), 1.5, 'water') for i in range(4)]
    if p['sleep'] >= 0: sleepy(c, g(8, 82, 8), p['sleep'])
    tip = g(56, 68, 0) if p['side'] > .5 else g(32, 82, 0); return f.finish(MATS, tip, tip + (4, 0, 0), g(-20, 60, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); bird = REST; tea = REST | dict(side=1.); F = {}
    idle = lambda b: [b | dict(phase=i / 6, swing=.3 * s(i / 6), squash=1 + .015 * s(i / 6)) for i in range(6)]; F['idle'] = idle(bird); F['tea'] = idle(tea); F['stuck'] = [b | dict(both=1., eyes='wide', swing=.6 * s(b['phase'] * 2), lean=3 * s(b['phase'])) for b in idle(bird)]
    go = lambda I, a, ks=(.4, .8, 1): [mix(I, a, k) for k in ks]; back = lambda b, I: [mix(b, I, .5), mix(b, I, .85)]; I, J = F['idle'][0], F['tea'][0]
    a = bird | dict(fan=.1, lean=-9, swing=-.7, pos=(-5, 0, 0), eyes='shut'); b = bird | dict(fan=1.12, lean=11, swing=1., pos=(8, 0, 0), eyes='fierce', mouth=.8, wings=.9); F['wind'] = go(I, a); F['slash'] = [b, b | dict(fan=1.05)] + back(b, I); F['draw'], F['stab'] = F['wind'], F['slash']; F['gather'] = F['wind'] + [a]; F['cast'] = F['slash']
    a = tea | dict(tip=-.6, pos=(-6, 0, 0), squash=1.05, eyes='shut'); b = tea | dict(tip=1., pos=(6, 0, 0), eyes='fierce', mouth=.8, pour=.5); F['raise'] = go(J, a, (.35, .65, .9, 1)); F['final'] = [b, b | dict(pour=1.), b | dict(pour=1., phase=.3)] + [mix(b, J, k) | dict(pour=0.) for k in (.5, .85)]
    F['turn'] = [bird | dict(turn=k) for k in (.2, .36, .5, .64, .8)]; F['back'] = [tea | dict(turn=k) for k in (.2, .36, .5, .64, .8)]
    h = bird | dict(lean=-15, pos=(-7, 0, 0), fan=.75, swing=-1, eyes='shut', mouth=.7); F['hurt'] = [h, mix(h, I, .5)]; h2 = tea | dict(lean=-13, pos=(-7, 0, 0), eyes='shut', mouth=.7); F['teahurt'] = [h2, mix(h2, J, .5)]
    F['ovation'] = [b | dict(eyes='glad', squash=1.05, clap=(.25, 1.)[i]) for b in (bird, tea) for i in range(2)]
    F['down'] = [h, h | dict(fan=.2, lean=6), bird | dict(both=1., wild=1., eyes='shut', squash=.9), bird | dict(both=1., wild=1.1, eyes='glad', squash=.88)]; F['urchin'] = [REST | dict(urchin=1., phase=i / 6) for i in range(6)]
    return F


if __name__ == '__main__':
    from PIL import Image
    F = frames(); L = [F['idle'][0], F['tea'][0], F['turn'][0], F['turn'][2], F['turn'][4], F['stuck'][0], F['wind'][2], F['slash'][0], F['raise'][3], F['final'][1], F['hurt'][0], F['ovation'][1], F['ovation'][3], F['down'][2], F['urchin'][0]]
    q = Image.new('RGB', (W * 5, H * 3), '#a8c4b8')
    for i, p in enumerate(L): im = Image.fromarray(draw(p)[0]); q.paste(im, (W * (i % 5), H * (i // 5)), im)
    q.resize((q.width * 2, q.height * 2), 0).save(sys.argv[1])
