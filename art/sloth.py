"""Sloth: falls asleep in the middle of the fight and hits anyway."""
import numpy as np
from clock import R
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, leaf, sleepy

MATS = SEA | {'fur': (R('2c2428', '5c4c44', '8c7860', 'bca884', 'e8dcb8'), .05, .05), 'face': (R('8c6c58', 'ccac84', 'f0dcb0', 'fffae0', 'ffffff'), .1, .08), 'mask': (R('201820', '3c2c34', '5c4448'), 0), 'claw': SEA['cream']}
SIZE = W, H, OX, OY = 180, 132, 92, 12
REST = BASE | dict(handN=(22, 5, 15), handF=(20, 9, -15), footN=(2, 0, 9), footF=(-1, 0, -9), lean=16, nod=4, eyes='half', aimN=-50.0, aimF=-50.0)


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at
    for s in (-1, 1):
        t = f.leg(s, (-3, 11, 8 * s), 6, 6, [5.6, 5], 'fur')
        for z in (-2.4, 0, 2.4): c.tube([t + (2, 0, z), t + (8.4, -1.6, z * 1.3)], [2, .8], 'claw')

    def limb(s):                                             # longer than the whole rest of it
        hand, el, d = f.arm(s, (3, 28, 11 * s), 17, 17, [6, 5, 4.4], 'fur', bend=(-.7, -.3, .8)); a = np.radians(p['aimN' if s > 0 else 'aimF']); q = np.array([np.cos(a), np.sin(a), 0]); n = np.array([-q[1], q[0], 0])
        for i in range(3): leaf(c, el + (hand - el) * (.2 + .25 * i), el + (hand - el) * (.2 + .25 * i) + (-3, -7, 1.5 * s), 2, 'fur')
        for z in (-3, 0, 3): c.tube(bezier([hand + (0, 0, z), hand + q * 8 + n * 2.4 + (0, 0, z * 1.4), hand + q * 17 - n * 4 + (0, 0, z * 1.6)], 6), [2.3, 1.9, .8], 'claw')
        return hand, hand + q * 13
    far, _ = limb(-1)
    c.blob(at((-1, 18, 0)), (12.4 * f.w, 14 * f.q, 12.6 * f.w), 'fur'); c.blob(at((5, 16, 0)), (8.4, 10.6, 9.4), 'face', R=f.T)
    for x, y, z in ((-9, 26, 6), (-12, 20, 2), (-8, 14, 10)): c.blob(at((x, y, z)), (4.4, 3, 4), 'leaf')      # moss that has moved in
    hd, F, h = f.head((8, 38, 0), -30); c.blob(hd, (11, 10.4, 11.6), 'fur', R=F); c.blob(h((3.6, -1, 0)), (8.6, 8.4, 9.8), 'face', R=F)
    shut = p['eyes'] in ('shut', 'half')
    for s in (-1, 1):
        c.tube([h((10.6, 1.4, 3.4 * s)), h((9.4, .2, 6.4 * s)), h((5, -2.6, 10 * s))], [2.7, 2.8, 1.6], 'mask'); e = h((12.8, 1.6, 4 * s))
        if shut: c.dot(e, 3, 1, (250, 240, 214))
        else: c.dot(e, 3, 3, (255, 250, 232)); c.dot(e, 1, 2, (24, 14, 30), dx=-1)
    c.blob(h((12.6, -2, 0)), (2, 1.6, 2.4), 'mask', R=F); c.tube([h((11.6, -5.6, -4)), h((12.4, -6.6, 0)), h((11.6, -5.2, 4))], [.7], 'mask')
    if p['mouth'] > .5: c.dot(h((12.6, -6.4, 0)), 4, 3, (80, 28, 40))
    for i, z in enumerate((-4, 0, 4)): c.tube(bezier([h((-1, 9, z)), h((5, 14, z)), h((10 + 2 * p['sway'], 9 - i % 2, z * 1.4))], 5), [2.4, 1], 'fur')
    leaf(c, h((-3, 10, 2)), h((-10, 18 + 2 * p['sway'], 5)), 3.6, 'fresh')
    near, tip = limb(1)
    if p['glow'] > 0:
        for i in range(5): a = i * 1.257 + p['glow']; q = at((22 * np.cos(a), 30 + 9 * np.sin(2 * a), 22 * np.sin(a))); leaf(c, q, q + (4, 4, 0), 2.4, 'fresh')
    if p['sleep'] >= 0: sleepy(c, h((8, 13, 8)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames():
    F = moves(REST, reach=30, top=44, low=8, step=9, jump=4, heavy=.8, idle=lambda t: dict(nod=6 + 9 * max(0, np.sin(np.pi * t)), eyes='shut' if .2 < t < .8 else 'half', sway=.2 * np.sin(6.28 * t)))
    return F
