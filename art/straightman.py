"""The Straight Man: a penguin in tails who has told the first half of one joke for thirty years. He is an exclamation mark: broad on top, narrow below, and the drum he stands on is the dot. Whatever happens, he keeps his posture."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 250, 176, 125, 14
DRUM = 8.
REST = BASE | dict(handN=(20, 27, 9), handF=(6, 22, -10), aimN=90., footN=(3, 0, 4), footF=(1.4, 0, -4), lean=0, mood='calm', beak=0., brow=0., hat=0., fell=0., watch=0., cane=1., stage=1.)


def draw(p):
    f = Figure(p, SIZE, 1.26, yaw=33, pitch=7); c, at = f.c, f.at; K = facing(c); base = np.array([0, DRUM * p['stage'], 0.]); o0 = f.o.copy(); f.o = f.o + base
    if p['stage']:
        q = np.array([0, 0, 0.]) if p['fell'] else (o0 * (1, 0, 1)); c.hull(q + (0, DRUM / 2, 0), drum(DRUM / 2, 11.4, 22), 'cream'); ring(c, q + (0, DRUM - .4, 0), (1, 0, 0), (0, 0, 1), 11.8, 1.1, 'mustard', 29); ring(c, q + (0, 1, 0), (1, 0, 0), (0, 0, 1), 11.8, 1.1, 'mustard', 29)
        for i in range(14): a = i * .4488; b = a + .2244; c.tube([q + (11.9 * np.cos(a), 1.4, 11.9 * np.sin(a)), q + (11.9 * np.cos(b), DRUM - 1.4, 11.9 * np.sin(b)), q + (11.9 * np.cos(a + .4488), 1.4, 11.9 * np.sin(a + .4488))], [.5], 'mint')
    if p['fell']: T = rot('z', 90 * p['fell']); keep = f.T; f.T = T @ f.T; f.o = f.o + (-2, 3 * p['fell'], 0)
    A = f.T
    # two narrow feet with spats, heels together
    for s in (-1, 1): q = at((1.6, 1.4, 3.1 * s)); c.tube([at((0, 9, 2.4 * s)), at((0, 2, 2.8 * s))], [2.3, 2], 'suit'); c.blob(q, (4.8, 1.6, 2.2), 'mustard', R=A); c.blob(at((-.2, 3, 2.9 * s)), (2.6, 2.1, 2.3), 'white', R=A)
    # the body widens upwards, and the tails of the coat hang behind it, pressed
    for s in (-1, 1): c.poly([at((-4, 21, 1.4 * s)), at((-4.4, 21, 6.4 * s)), at((-9.4, 3, 4.2 * s)), at((-9.8, 3, 1.4 * s))], 'suit', normal=A @ (-.6, .2, .6 * s))
    P = [(13, 5.), (17, 6.), (22, 7.4), (30, 8.8), (37, 9.4), (38, 9.2)]; c.new()
    for (y0, r0), (y1, r1) in zip(P, P[1:]):
        for t in np.linspace(0, 1, 9): r = r0 + (r1 - r0) * t; c.blob(at((0, y0 + (y1 - y0) * t, 0)), (r * .94, 7.5, r), 'suit', R=A, new=False)
    c.new()
    for y in np.linspace(12, 41, 22): r = np.interp(y, [q[0] for q in P], [q[1] for q in P]); w = .34 + .30 * (y - 12) / 29; c.blob(at((r * .40, y, 0)), (r * .64, 2, r * w * 1.12), 'white', R=A, new=False)
    [c.mark(at((np.interp(y, [q[0] for q in P], [q[1] for q in P]) * 1.04 + .4, y, 0)), hexc('484878'), 4) for y in (18, 23, 28, 33)]                                   # studs
    # a bow tie, and a watch chain across the shirt
    for s in (-1, 1): c.hull(at((9.6, 41.4, 2.9 * s)), slab(1.1, 2.3 , 2.3, .6), 'mustard', R=A); 
    c.blob(at((10.6, 41.4, 0)), 1.4, 'gold'); c.tube(bezier([at((6, 27, 6)), at((9.4, 21.6, 3)), at((9.4, 23, -3))], 9), [.6], 'gold')
    far, _, _ = f.arm(-1, (0, 39, -8.8), 10, 10, [2.4, 2.6, 1.8], 'suit') if not p['fell'] else (at((0, 21, -10)), 0, 0)
    if p['fell']: c.tube([at((0, 38, -9)), at((0, 21, -10))], [2.6, 1.8], 'suit')
    if p['watch']: q = far + (2, 1.6, 0); c.hull(q, drum(1.2, 4, 14), 'gold', R=K @ rot('x', 90)); c.hull(q + K[:, 2] * 1, drum(.8, 3, 14), 'white', R=K @ rot('x', 90)); [c.mark(q + K @ np.array([a, b, 3.]), INK, 3) for a, b in ((0, 0), (0, .8), (0, 1.6), (-.8, 0))]; c.tube([q + (0, -4, 0), at((7, 27, 3))], [.6], 'gold')
    # head: small, grey at the temples, a long level beak
    hd, F, h = f.head((1, 49, 0), -22); c.blob(hd, (7.2, 7, 7), 'plume', R=F); c.tube([at((0, 42, 0)), hd], [6.6, 6], 'plume', new=False)
    for z in (-1, 1): c.blob(h((3.6, .4, 3.5 * z)), (4, 4.2, 3.5), 'white', R=F, new=z < 0); stamp(c, h((7.6, .8, 3.8 * z)), dict(shut=['###'], wide=EYES['wide'], fierce=['###', ' ##', ' ##']).get(p['eyes'], ['## ', '## ', '## ']), 4); b = 4.6 + p['brow'] * (1 if z > 0 else .2); c.tube([h((7, b, 1.6 * z)), h((5.6, b + .4, 6 * z))], [1.], 'steam')
    o = p['beak']; c.tube([h((7, -2 + .3 * o, 0)), h((19, -2.4 + 1. * o, 0))], [2.6, .9], 'mustard'); c.tube([h((7, -3.4 - .6 * o, 0)), h((16, -4 - 3.4 * o, 0))], [2., .8], 'bake')
    # the hat is as straight as he is
    u = p['hat']; T = F @ rot('z', -14 * min(u, 1) ); g = h((-.6, 6 + 9 * u, 0)); c.hull(g, drum(.9, 10, 22), 'black', R=T); c.hull(g + T @ np.array([0, 9, 0]), drum(8.4, 6.8, 22), 'black', R=T); ring(c, g + T @ np.array([0, 2.6, 0]), T @ (1, 0, 0), T @ (0, 0, 1), 6.9, 1.2, 'mint', 27)
    # the cane. At rest it stands beside him like a second exclamation mark
    if p['fell']: near = at((1, 21, 10)); c.tube([at((0, 38, 9)), near], [2.6, 1.8], 'suit'); D = A
    else: near, _, _ = f.arm(1, (0, 39, 8.8), 12, 12, [2.4, 2.6, 1.8], 'suit'); D = rot('z', p['aimN'] - 90)
    q = lambda y: near + D @ np.array([0, y, 0.])
    if p['cane']: low = -25.5 if abs(p['aimN'] - 90) < 1 else -22; c.tube([q(low), q(5)], [1.1], 'black'); c.tube([q(low), q(low + 3)], [1.3], 'white'); c.blob(q(6.6), 2.3, 'gold')
    c.blob(near, 2.2, 'white')
    if p['glow'] > 0: [c.blob(at((22 * np.cos(a), 44 + 6 * np.sin(2 * a), 22 * np.sin(a))), 1.3, 'spark') for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(FAIR, near, q(7), far)


def frames():
    F = moves(REST, reach=22, top=50, low=22, step=6, jump=0, heavy=.12, idle=lambda t: dict(handN=REST['handN'], aimN=90., lean=0, nod=0, squash=1 + .008 * np.sin(6.283 * t))); q = REST
    for k in ('wind', 'draw', 'raise', 'gather', 'cast', 'stab', 'slash'): F[k] = [r | dict(squash=1.) for r in F[k]]
    F['cast'] = [r | dict(beak=1.) for r in F['cast']]
    bow = lambda l, h: q | dict(lean=l, handF=(4 + l * .16, 26 - l * .05, -11), handN=(16 + l * .25, 26, 11), hat=h, eyes='shut')                                         # Deep Bow: he folds like a rule
    F['raise'] = [q | dict(lean=-2 * i, handF=(-4, 30 + 2 * i, -12), nod=-3 * i, eyes='shut') for i in range(4)]; F['final'] = [bow(34, 0), bow(62, 0), bow(66, 0), bow(40, 0), bow(12, 0)]
    F['ask'] = [q | dict(beak=b, handF=(17, 34 + y, -8), nod=-6, brow=1.6) for b, y in ((.4, 0), (1., 2), (.3, 1), (1., 2))]
    F['wait'] = [q | dict(watch=1., handF=(12, 33, -3), nod=n, turn=-8, brow=2.4) for n in (6, 7, 8, 7)]
    F['stall'] = [q | dict(lean=-9, hat=h, eyes='wide', beak=.7, handF=(10, 40, -14), aimN=90.) for h in (.5, .9, .4)]
    F['fallen'] = [q | dict(fell=t, eyes='open', hat=h) for t, h in ((.35, 0.), (.8, .3), (1., .5), (1., .35))]
    F['tell'] = [q | dict(turn=t, beak=b, handF=(12, 37 + y, -20), handN=(6, 36 + y, 20), cane=1., aimN=150., eyes='shut', brow=2.) for t, b, y in ((-30, 1., 2), (-30, .3, 0), (-20, 1., 2), (-20, .3, 0))]
    F['hurt'] = [q | dict(lean=-7, hat=.4, eyes='shut', beak=.5), q | dict(lean=-3, hat=.1)]
    F['down'] = [F['fallen'][1], F['fallen'][2], q | dict(fell=1., eyes='shut', sleep=.1, hat=.35), q | dict(fell=1., eyes='shut', sleep=.45, hat=.35)]
    return F
