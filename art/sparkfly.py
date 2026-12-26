"""Sparkfly: loves woollen jumpers, because they crackle so nicely."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, rot, sleepy

MATS = SEA | {'wing': SEA['cloud'], 'coat': SEA['navy']}
SIZE = W, H, OX, OY = 150, 124, 80, 12
REST = BASE | dict(pos=(0, 12, 0), handN=(14, 15, 9), handF=(15, 18, -9), lean=12, footN=(-2, 4, 5), footF=(-4, 5, -5))


def bolt(c, a, b, seed, r=1.2, mat='spark', wild=4.):
    """A small lightning from a to b."""
    g = np.random.default_rng(seed); n = 5; a, b = np.array(a, float), np.array(b, float)
    c.tube([a + (b - a) * i / n + (0 if i in (0, n) else 1) * g.normal(0, wild, 3) * (1, 1, .4) for i in range(n + 1)], [r, r * .7], mat, step=.4)


def draw(p):
    f = Figure(p, SIZE, 1.25); c, at = f.c, f.at; t = p['phase'] * 6.283
    for s in (-1, 1):                                        # wings that never rest
        b = 26 * np.sin(2 * t + s * .4) + 16 * p['sway']
        for u, l in ((38, 24), (4, 18)): d = f.T @ rot('x', -s * (20 + b * .5)) @ rot('z', 180 - u - b * .3) @ np.array([l, 0, 0]); a = at((-4, 24, 4 * s)); m = a + d * .55 + (0, 0, 5 * s); c.blob(m, (l * .56, 1.3, 5.4), 'wing', R=rot('z', np.degrees(np.arctan2(d[1], d[0]))) @ rot('x', 30 * s))
    far, _, _ = f.arm(-1, (4, 21, -5), 7, 7, [1.8, 1.4], 'coat')
    for s in (-1, 1): c.tube([at((-2, 14, 4 * s)), at((0, 9, 7 * s)), at((-3, 5, 6 * s))], [1.6, 1.1], 'coat')
    c.blob(at((3, 21, 0)), (7.4, 8, 7.6), 'coat')
    r = 9.4 + 1.3 * np.sin(2 * t) + 3.4 * p['glow']; b = at((-10, 13, 0)); c.blob(b, (r, r * .86, r * .9), 'spark'); 
    for i, x in enumerate((-5, -10)): c.tube([at((x + 3 * np.cos(a) * .3, 14.6 - i * 1.4 + (9.6 - i) * np.sin(a), (9.8 - i) * np.cos(a))) for a in np.linspace(0, 6.283, 15)], [1.1], 'coat')
    _, F, h = f.head((8, 32, 0)); c.blob(h((0, 0, 0)), (8.6, 8.2, 9), 'coat', R=F); c.blob(h((3.4, -2, 0)), (6.4, 5.4, 7), 'sand', R=F)
    for s in (-1, 1):
        c.blob(h((5, 2, 5.4 * s)), (4.4, 5, 4.2), 'white', R=F); eye(c, h((9, 1.8, 5.8 * s)), p['eyes'], 3, 5)
        q = bezier([h((1, 7, 3 * s)), h((4, 15, 6 * s)), h((11, 17 + 2 * p['sway'], 8 * s))], 7); c.tube(q, [1.2, .8], 'coat'); c.blob(q[-1], 2.1, 'spark')
        tipn = q[-1]
    if p['mouth'] > .2: c.dot(h((9.6, -4, 0)), 3, 1 + int(2 * p['mouth']), (28, 18, 48))
    near, _, _ = f.arm(1, (4, 21, 5), 7, 7, [1.8, 1.4], 'coat')
    if p['eyes'] != 'shut' or p['glow']:
        bolt(c, near, far, int(p['phase'] * 6) + 3, 1.1, wild=2.5)
        if p['glow'] > 0:
            for i in range(4): a = i * 1.57 + p['glow']; bolt(c, b, b + np.array([26 * np.cos(a), 24 * np.sin(a), 6]), i + 9, 1.4)
    if p['sleep'] >= 0: sleepy(c, h((4, 12, 6)), p['sleep'])
    return f.finish(MATS, near, near, b)


def frames(): return moves(REST, reach=20, top=34, low=8, step=13, jump=26, sink=0, idle=lambda t: dict(pos=(0, 12 + 2.4 * np.sin(2 * np.pi * t), 0)), down=dict(lean=4, pos=(0, -1, 0), handN=(11, 6, 9), handF=(12, 7, -8)))
