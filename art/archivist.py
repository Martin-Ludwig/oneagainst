"""The Archivist: a hamster who keeps files in his cheeks, because one was missing once."""
import numpy as np
from paper import *

MATS = DESK
SIZE = W, H, OX, OY = 226, 160, 114, 14
REST = BASE | dict(handN=(32, 30, 27), handF=(38, 44, -20), aimN=78., lean=2, footN=(8, 0, 13), footF=(5, 0, -13))


def draw(p):
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at; F0 = f.T; m = p['mouth']; puff = 1 + .05 * np.sin(p['phase'] * 6.28)
    for s in (-1, 1): c.blob(np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 0, 1) + (2, 3.6, 0), (10, 3.8, 5.6), 'rose')
    c.blob(at((-25, 14, 0)), 5, 'cream')

    def limb(s):
        hand, el, d = f.arm(s, (4, 46, 21 * s), 17, 16, [7, 6, 4.4], 'fur'); c.tube([lerp(el, hand, .18), lerp(el, hand, .86)], [7, 5.6], 'green'); [c.tube([lerp(el, hand, t), lerp(el, hand, t + .1)], [7.4 - 1.4 * t], 'black') for t in (.14, .8)]; c.blob(hand, 4.8, 'rose'); return hand
    far = limb(-1)
    b = far + (2, 9, 0); c.hull(b, slab(9, 12, 2.4, .6), 'old', R=rot('y', -26) @ rot('z', -8)); c.hull(b + (1, 1, 2), slab(8, 11, 1, .3), 'paper', R=rot('y', -26) @ rot('z', -4)); [c.dot(b + np.array([1, 7 - 4 * i, 5]), 8, 1, LINE) for i in range(4)]
    c.blob(at((0, 30, 0)), (24 * f.w, 27 * f.q, 24 * f.w), 'fur'); c.blob(at((7, 27, 0)), (20 * f.w, 23 * f.q, 20), 'cream', R=F0)
    for i in range(4): c.dot(at((27, 38 - 6 * i, 4)), 2, 2, hexc('10302c'))
    _, F, h = f.head((4, 70, 0), -18)
    for s in (-1, 1): c.blob(h((-5, 18, 14 * s)), (4, 8, 7.4), 'fur', R=F); c.blob(h((-2.4, 18, 14 * s)), (2.6, 5.4, 5), 'rose', R=F)
    c.blob(h((0, 2, 0)), (18, 17, 19), 'fur', R=F)
    for s in (-1, 1):                                                       # two cheeks, wider than he is himself
        o = h((5, -8, 21 * s)); c.blob(o, (17 * puff, 15, 17 * puff), 'cream', R=F)
        for k in (0, 1): e = o + F @ np.array([10 - 4 * k, 9 + 2 * k, 4 * s + 7 * k * s]); c.hull(e + (0, 4, 0), slab(1, 8, 6, .2), 'paper' if k else 'old', R=F @ rot('z', 14 - 26 * k) @ rot('y', 20 * s))       # corners of files
    c.blob(h((15, -7, 0)), (7, 7, 9), 'cream', R=F); c.blob(h((22, -3, 0)), (2.4, 2, 2.8), 'rose')
    for z in (-1.5, 1.5): c.hull(h((21, -11 - 2 * m, z)), slab(1, 2.6, 1.2, .2), 'white', R=F)
    for s in (-1, 1): eye(c, h((17, 5, 7.4 * s)), p['eyes'], 4, 6)
    if p['eyes'] == 'fierce': [c.tube([h((18, 9, 3 * s)), h((16, 13, 11 * s))], [1.4], 'dark') for s in (-1, 1)]
    K = F @ rot('z', -8); c.hull(h((7, 13, 0)), drum(1.2, 17, 18), 'green', R=K); c.hull(h((-1, 14, 0)), drum(2.4, 18, 18), 'black', R=K)     # an eyeshade
    near = limb(1); D = rot('z', p['aimN'] - 90); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((0, -8, 0)), g((0, 9, 0))], [2.6], 'wood'); c.blob(g((0, -9, 0)), 4, 'wood'); c.hull(g((0, 14, 0)), slab(9, 5, 7, 1.4), 'wood', R=D); c.hull(g((0, 20, 0)), slab(9.6, 1.8, 7.6, .4), 'stamp', R=D); tip = g((0, 21, 0))
    if p['glow'] > 0: [c.hull(h((34 * np.cos(a), 6 + 24 * np.sin(a), 16)), slab(4, 5, .6, .1), 'paper', R=rot('z', a * 57)) for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((10, 26, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=42, top=84, low=20, step=9, jump=5, heavy=.7, sink=3, down=dict(handN=(34, 14, 24), handF=(40, 18, -20), aimN=20.))
