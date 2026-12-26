"""Snowhare: used to play tag with the waves. Now it throws snowballs and counts only its own hits."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, rot, sleepy

MATS = SEA | {'inner': SEA['coral']}
SIZE = W, H, OX, OY = 144, 124, 78, 12
REST = BASE | dict(handN=(12, 18, 12), handF=(15, 24, -10), footN=(5, 0, 7), footF=(2, 0, -7), lean=8)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at
    for s in (-1, 1): f.leg(s, (-2, 12, 7 * s), 8, 8, [5.4, 3], 'snow', 'snow', (8, 2.4, 3.6))
    c.blob(at((-13, 13, 0)), 4.6, 'snow')
    far, _, _ = f.arm(-1, (2, 25, -8), 9, 9, [3.4, 2.8], 'snow'); c.blob(far + (1, 4, 0), 5.2, 'ice')               # always one ready
    c.blob(at((-2, 15, 0)), (12 * f.w, 11.5 * f.q, 11.5 * f.w), 'snow'); c.blob(at((1, 24, 0)), (9, 9 * f.q, 9.4), 'snow', new=False)
    c.tube([at((-2, 29, -8)), at((7, 28.6, 0)), at((-2, 29, 8))], [2.8], 'coral'); e = at((0, 28, 9)); c.tube([e, e + (-7 - 3 * p['sway'], -4, 2), e + (-13 - 5 * p['sway'], -6 + 3 * p['sway'], 3)], [2.6, 2.2, 2.8], 'coral')
    _, F, h = f.head((4, 38, 0)); c.blob(h((0, 0, 0)), (10.4, 9, 9.6), 'snow', R=F); c.blob(h((7, -3, 0)), (4.4, 3.8, 5.4), 'white', R=F); c.blob(h((11.4, -1.4, 0)), (1.4, 1.2, 1.6), 'coral', R=F)
    for s in (-1, 1): eye(c, h((8.6, 2, 5.2 * s)), p['eyes'], 3, 5)
    if p['mouth'] > .2: c.dot(h((11, -5, 0)), 3, 1 + int(2 * p['mouth']), (28, 18, 48))
    for s in (-1, 1):                                        # ears that tell what it thinks
        d = 5 * p['sway'] + (9 if p['eyes'] == 'shut' else 0); pts = bezier([h((-3, 7, 4 * s)), h((-5 - d * .4, 18, 6 * s)), h((-6 - d * 1.6, 28 - abs(d) * .7, 8 * s))], 7)
        c.tube(pts, [2.6, 4, 1.4], 'snow'); c.tube([q + F @ np.array([2.4, 0, .4 * s]) for q in pts[2:6]], [1.4, 1.9, 1], 'inner')
    hand, _, _ = f.arm(1, (2, 25, 8), 9, 9, [3.4, 2.8], 'snow'); b = hand + rot('z', p['aimN']) @ np.array([4, 2, 0]); r = 4.6 + 3 * p['glow']; c.blob(b, r, 'ice' if p['glow'] else 'snow')
    if p['sleep'] >= 0: sleepy(c, h((6, 14, 8)), p['sleep'])
    return f.finish(MATS, hand, b, far)


def frames(): return moves(REST, reach=20, top=44, low=10, step=13, jump=16, idle=lambda t: dict(pos=(0, 2.6 * max(0, np.sin(4 * np.pi * t)), 0)))
