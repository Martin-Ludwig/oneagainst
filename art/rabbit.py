"""Rabbit in a Hat: does not want to come out, because it is so comfortable in there."""
import numpy as np
from clock import disc, drum
from fair import SHOW
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, rot, sleepy, slab

MATS = SEA | SHOW | {'hat': SHOW['boot'], 'band': SHOW['rose'], 'fur': SEA['snow'], 'inner': SEA['coral']}
SIZE = W, H, OX, OY = 156, 132, 80, 12
REST = BASE | dict(handN=(18, 32, 14), handF=(16, 40, -13), aimF=70.0, footN=(4, 0, 6), footF=(2, 0, -6))


def card(c, at, a, n):
    D = rot('z', a) @ rot('x', 28); q = at + D @ np.array([6, 0, 0]); c.hull(q, slab(6.4, 4.4, .7, .5), 'cream', R=D); c.dot(q + D @ np.array([0, 0, 1.]), 3, 3, (216, 72, 88) if n % 2 else (36, 28, 68)); return at + D @ np.array([12, 0, 0])


def draw(p):
    f = Figure(p, SIZE, 1.18); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 6, 6 * s), 4, 4, [3, 2.8], 'fur', 'fur', (7.4, 2.6, 3.8))                 # the hat has two holes by now
    U = f.T; mid = at((0, 16, 0))
    c.hull(mid, [((0, 1, 0), 11.4 * f.q), ((0, -1, 0), 11.4 * f.q)] + [((np.cos(a), -.1, np.sin(a)), 12.6 * f.w) for a in np.arange(16) * .3927], 'hat', R=U)
    c.tube([at((13.2 * np.cos(a), 22, 13.2 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [2.4], 'band')
    c.hull(at((0, 27.6, 0)), [((0, 1, 0), 1.3), ((0, -1, 0), 1.3)] + [((np.cos(a), 0, np.sin(a)), 19.5 + 1.2 * np.cos(2 * a)) for a in np.arange(20) * .31416], 'hat', R=U)
    c.hull(at((0, 28.4, 0)), drum(1.1, 12.4, 16), 'boot', R=U)
    up = 2.4 * p['sway'] - (6 if p['eyes'] == 'shut' and p['sleep'] >= 0 else 0)
    far, _, _ = f.arm(-1, (1, 32 + up * .4, -7), 9, 9, [3, 2.8], 'fur'); off = card(c, far, p['aimF'], 0); c.blob(far, 3.8, 'fur')
    c.blob(at((0, 31 + up * .5, 0)), (8.8, 7.4, 9), 'fur')
    hd, F, h = f.head((2, 44 + up, 0)); c.blob(hd, (9.8, 8.8, 9.8), 'fur', R=F); c.blob(h((6.4, -3, 0)), (4.6, 3.8, 5.8), 'white' if 'white' in MATS else 'fur', R=F); c.blob(h((10.8, -1.2, 0)), (1.5, 1.2, 1.8), 'inner', R=F)
    for s in (-1, 1): eye(c, h((8.4, 2.2, 4.8 * s)), p['eyes'], 3, 5)
    for d in (-1, 0): c.dot(h((11, -5.4, 0)), 1, 2, (250, 250, 255), dx=d)
    for s in (-1, 1):                                        # one ear up, one ear bent
        k = 1 if s > 0 else 0; d = 5 * p['sway'] + (10 if p['eyes'] == 'shut' else 0)
        pts = bezier([h((-3, 6, 4 * s)), h((-5 - d * .3, 18, 6 * s)), h((-3 - d + 13 * k, 30 - 9 * k - d * .5, 8 * s))], 8); c.tube(pts, [2.8, 4.2, 1.8], 'fur'); c.tube([q + F @ np.array([2.7, 0, .4 * s]) for q in pts[2:7]], [1.4, 2, 1], 'inner')
    near, _, _ = f.arm(1, (1, 32 + up * .4, 7), 9, 9, [3, 2.8], 'fur'); tip = card(c, near, p['aimN'], 1); c.blob(near, 4, 'fur')
    if p['glow'] > 0:
        for i in range(5): a = i * 1.257 + p['glow'] * 1.5; card(c, at((23 * np.cos(a), 34 + 7 * np.sin(2 * a), 23 * np.sin(a))), 57 * i, i)
    if p['sleep'] >= 0: sleepy(c, h((8, 12, 8)), p['sleep'])
    return f.finish(MATS, near, tip, off)


def frames(): return moves(REST, reach=22, top=48, low=20, step=12, jump=16, idle=lambda t: dict(turn=(0, 0, -14, -14, 10, 10)[int(t * 6 + .01)], sway=.5 * np.sin(6.283 * t)), down=dict(handN=(15, 27, 12), handF=(15, 27, -11)))
