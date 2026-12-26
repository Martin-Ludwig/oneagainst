"""Penguin: clears a path wherever nobody walks, and is always very pleased with it."""
import numpy as np
from tide import BASE, SEA, Figure, eye, frames as moves, rot, sleepy, slab
from raster import crag

MATS = SEA | {'coat': SEA['navy'], 'beak': SEA['gold'] if 'gold' in SEA else SEA['sand'], 'cap': SEA['leaf'], 'iron': SEA['stone']}
SIZE = W, H, OX, OY = 168, 128, 88, 12
REST = BASE | dict(handN=(16, 15, 15), handF=(13, 14, -12), aimN=22.0, footN=(4, 0, 7), footF=(3, 0, -7), lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at
    for s in (-1, 1):
        t = f.leg(s, (0, 7, 6 * s), 4, 4, [3, 2.8], 'coat')
        for z in (-3, 0, 3): c.tube([t + (0, -.4, 0), t + (8, -1, z * 1.2)], [2.2, 1.5], 'beak', new=z == -3)
    c.tube([at((-9, 8, 0)), at((-17, 4, 0))], [4, 1.4], 'coat')
    far = np.array(p['handF'], float) + f.o; c.tube([at((0, 27, -10)), at((3, 21, -14)), far], [3.6, 4, 2], 'coat')
    c.blob(at((0, 18, 0)), (12.2 * f.w, 15.6 * f.q, 12.4 * f.w), 'coat'); c.blob(at((4.4, 16, 0)), (9.2, 12.8, 9.8), 'snow', R=f.T)
    hd, F, h = f.head((1.4, 38, 0)); c.blob(hd, (9.6, 9, 9.8), 'coat', R=F)
    for s in (-1, 1): c.blob(h((4.6, .4, 4.2 * s)), (5.6, 5.8, 5), 'snow', R=F, new=s < 0); eye(c, h((9.6, 1.6, 4.2 * s)), p['eyes'], 3, 5); c.blob(h((8, -3.4, 7 * s)), (1.4, 1.4, 1.8), 'coral', R=F)
    o = 1.6 * p['mouth']; c.tube([h((8.6, -1.6 + o * .4, 0)), h((17, -3 + o, 0))], [3.4, 1], 'beak'); 
    if o > .4: c.tube([h((8.6, -4 - o * .4, 0)), h((14, -5.4 - o, 0))], [2.4, .8], 'beak')
    # a knitted cap with a bobble that is too large
    c.blob(h((-1.6, 6, 0)), (9.6, 7.4, 9.8), 'cap', R=F); c.tube([h((9.4 * np.cos(a) - 1, 5.4, 9.8 * np.sin(a))) for a in np.linspace(0, 6.283, 21)], [2.1], 'fresh'); c.blob(h((-4 - 2 * p['sway'], 15.4, 0)), 4.6, 'cream')
    near = np.array(p['handN'], float) + f.o; D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-17, 0, 0)), g((17, 0, 0))], [1.6], 'wood'); c.tube([g((-17, 0, -3.6)), g((-17, 0, 3.6))], [1.6], 'wood'); B = D @ rot('x', 58)
    c.hull(g((23, 0, 0)), slab(8, 8.4, 1.1, 1), 'coral', R=B)                                                         # a shovel for a whole street
    c.hull(g((24, 0, 0)) + B @ np.array([0, 0, 2.6]), crag(5, 6.4, 6.4, 3.4 + p['glow'], 20, .12), 'snow', R=B); tip = g((29, 0, 0))
    c.tube([at((0, 27, 10)), at((5, 22, 15)), near], [3.6, 4.2, 3], 'coat')
    if p['glow'] > 0:
        for i in range(6): a = i * 1.047 + p['glow']; c.blob(at((23 * np.cos(a), 34 + 7 * np.sin(2 * a), 23 * np.sin(a))), 1.8, 'frost')
    if p['sleep'] >= 0: sleepy(c, h((8, 14, 8)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=22, top=40, low=11, step=11, jump=7, idle=lambda t: dict(lean=5 * np.sin(6.283 * t), footN=(4, 2.4 * max(0, np.sin(6.283 * t)), 7), footF=(3, 2.4 * max(0, -np.sin(6.283 * t)), -7)))
