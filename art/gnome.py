"""Garden Gnome: only moves when it is sure that nobody looks. It is wrong about that rather often."""
import numpy as np
from clock import drum
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, rot, sleepy, slab

MATS = SEA | {'coat': SEA['navy'], 'hat': SEA['red'], 'iron': SEA['stone'], 'beard': SEA['cloud']}
SIZE = W, H, OX, OY = 160, 128, 84, 12
REST = BASE | dict(handN=(10, 13, 19), handF=(17, 18, -13), aimN=128.0, footN=(4, 0, 7), footF=(2, 0, -7))


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (0, 9, 6 * s), 5, 5, [4.4, 4], 'bark', 'dark', (6.4, 3.2, 4.4))
    far, _, _ = f.arm(-1, (0, 23, -10), 9, 9, [4.4, 3.6], 'coat', cuff='gold'); c.blob(far, 3.8, 'skin')
    c.blob(at((0, 15, 0)), (12.6 * f.w, 11.6 * f.q, 12.4 * f.w), 'coat')
    c.tube([at((12.2 * np.cos(a), 11.6, 12.2 * np.sin(a))) for a in np.linspace(0, 6.283, 21)], [1.8], 'dark'); c.hull(at((12.6, 11.6, 0)), slab(1.2, 2.8, 3.2, .6), 'gold', R=f.T)
    hd, F, h = f.head((2, 32, 0)); c.blob(hd, (10, 9.4, 10.2), 'skin', R=F)
    for s in (-1, 1): c.blob(h((-1, 0, 10.4 * s)), (2.4, 3.4, 2), 'skin', R=F)
    # a beard down to the belt
    w = 2.4 * p['sway']
    for i, (z, l) in enumerate(((-6, 13), (6, 13), (-3, 18), (3, 18), (0, 21))): c.tube([h((6.6, -2, z)), h((11 + w * .3, -9, z * .9)), h((10 + w, -2 - l, z * .45))], [4, 4.2, 1.4], 'beard', new=i in (0, 2, 4))
    for s in (-1, 1):
        c.tube([h((10.6, -2.4, 1 * s)), h((11.4, -4.4, 5 * s)), h((8, -3, 9.6 * s))], [2.2, 1.9, .8], 'beard'); eye(c, h((9.8, 3.2, 4 * s)), p['eyes'], 3, 4)
        c.tube([h((10, 6.6 - (1.6 if p['eyes'] == 'fierce' else 0), 2 * s)), h((8.4, 6.8, 7 * s))], [1.4], 'beard')
    c.blob(h((12.4, 0, 0)), 3.4, 'coral')
    # a hat that is taller than the rest of it
    pts = bezier([h((-.6, 7, 0)), h((-1, 24, 0)), h((-9 - 4 * p['sway'], 42 + 2 * p['sway'], 0))], 11); c.tube(pts, [11.4, 9.6, 7.4, 5, 2.6, 1], 'hat', step=.8)
    c.tube([h((11.4 * np.cos(a) - .6, 6.6, 11.6 * np.sin(a))) for a in np.linspace(0, 6.283, 21)], [2], 'hat')
    near, _, _ = f.arm(1, (0, 23, 10), 9, 9, [4.4, 3.6], 'coat', cuff='gold'); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-13, 0, 0)), g((13, 0, 0))], [1.5], 'wood'); c.tube([g((-13, 0, -3)), g((-13, 0, 3))], [1.5], 'wood'); c.blob(near, 3.9, 'skin')      # a spade
    B = D @ rot('x', 62); c.hull(g((20, 0, 0)), slab(7.4, 6, 1.2, 3), 'iron', R=B); c.hull(g((26, 0, 0)), slab(3.4, 4.2, 1, 2), 'iron', R=B, new=False); tip = g((28, 0, 0))
    if p['glow'] > 0:
        for i in range(5): a = i * 1.257 + p['glow']; c.blob(at((21 * np.cos(a), 34 + 7 * np.sin(2 * a), 21 * np.sin(a))), 1.6, 'spark')
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames():
    look = (-30, -30, 0, 34, 34, 0)                          # is anybody there?
    F = moves(REST, reach=22, top=38, low=9, step=11, jump=6, idle=lambda t: dict(turn=look[int(t * 6 + .01)], squash=1., lean=3))
    F['frozen'] = [REST | dict(lean=-5, footN=(13, 8, 9), footF=(0, 0, -5), handN=(12, 20, 21), handF=(13, 27, -15), aimN=114., nod=-4, turn=t, sway=-.7) for t in (-30, -30, -8)]             # somebody has looked: in the middle of a step, and only the eyes dare to move
    F['ovation'] = [REST | dict(handN=(23, 30, 4 + 11 * k), handF=(23, 30, -4 - 11 * k), aimN=90., eyes='shut', lean=-3, pos=(0, 2 * (1 - k), 0), sway=.4 * k) for k in (1, 0, 1, 0)]                         # in Evenfield everybody claps
    return F
