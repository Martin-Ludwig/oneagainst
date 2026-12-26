"""Tape Measure: measures whoever comes along without asking, and is then startled by the number."""
import numpy as np
from paper import *

MATS = DESK
SIZE = W, H, OX, OY = 156, 112, 88, 12
REST = BASE | dict(handN=(15, 15, 15), handF=(17, 18, -14), lean=2)


def draw(p):
    f = Figure(p, SIZE, 1.15); c, at = f.c, f.at; F = f.T
    for s in (-1, 1): f.leg(s, (0, 10, 6 * s), 6, 6, [3, 2.6], 'black', 'stamp', (6, 2.8, 3.6))
    far, _, _ = f.arm(-1, (0, 24, -9), 10, 10, [2.6, 2.2], 'black'); c.blob(far, 3.8, 'stamp')
    o = at((0, 29, 0)); Q = F @ rot('y', 90); h = lambda v: o + F @ np.array(v, float)
    c.hull(o, disc(9.5, 20, 18), 'black', R=Q); c.hull(o, disc(10.6, 17, 18), 'yellow', R=Q); c.hull(o, disc(11.4, 8.4, 16), 'black', R=Q); c.hull(o, disc(12.2, 5, 14), 'yellow', R=Q)
    c.hull(h((9, 13, 0)), slab(9, 6, 9.4, 3), 'yellow', R=F @ rot('z', -36)); c.hull(h((13, -13, 0)), slab(7, 7, 9.4, 2), 'yellow', R=F)
    for s in (-1, 1): c.blob(h((9.4, 21, 6.4 * s)), (5.4, 7, 5.8), 'white', R=F); eye(c, h((14.6, 21, 6.4 * s + 1)), p['eyes'], 3, 5)
    if p['eyes'] == 'fierce': [c.tube([h((14, 25, 1.6 * s)), h((12, 29, 11 * s))], [1.7], 'black') for s in (-1, 1)]
    # the tape is its tongue: it hangs out a little, and shoots forward when it strikes
    m = p['mouth']; out = 9 + 34 * m; dip = 7 * (1 - m); c.hull(h((19, -4, 0)), slab(2.2, 2.6, 7.6, .8), 'black', R=F)
    pts = [h((20 + out * t, -4 - dip * t * t + 1.5 * np.sin(3 * t + p['sway']), 0)) for t in np.linspace(0, 1, 9)]; side = F @ np.array([0, 0, 5.4])
    for a, b in zip(pts, pts[1:]): c.poly([a + side, b + side, b - side, a - side], 'paper', new=False)
    for i, q in enumerate(pts[1:]): n = .3 if i % 2 else -.5; look = c.toward(1.4); [c.dot(q + side * k + look, 1, 1, RED if i == 3 else INK) for k in np.linspace(1 if n < 0 else 1, n, 4)]
    c.hull(pts[-1], slab(1.2, 3.4, 6, .4), 'steel', R=F)
    near, _, _ = f.arm(1, (0, 24, 10), 10, 10, [2.6, 2.2], 'black'); c.blob(near, 4, 'stamp')
    if p['glow'] > 0: [c.blob(h((26 * np.cos(a + p['glow']), 26 * np.sin(a + p['glow']), 12)), 1.2 + 1.4 * p['glow'], 'spark') for a in np.arange(6) * 1.047]
    if p['sleep'] >= 0: sleepy(c, h((8, 34, 8)), p['sleep'])
    return f.finish(MATS, near, pts[-1], far)


def frames(): return moves(REST, reach=22, top=38, low=10, step=9, jump=8)
