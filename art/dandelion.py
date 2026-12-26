"""Dandelion: holds its breath at every gust, because it would like to keep all of its seeds."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, leaf, sleepy

MATS = SEA
SIZE = W, H, OX, OY = 150, 128, 78, 12
REST = BASE | dict(handN=(17, 20, 13), handF=(17, 24, -13), footN=(5, 0, 8), footF=(2, 0, -8))


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; sw = 4 * p['sway']; full = 1 + .1 * p['glow']
    for s in (-1, 1):                                        # roots for feet
        t = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 0 if f.o[1] < 0 else 1, 1); c.tube([at((0, 8, 0)), (at((0, 8, 0)) + t) / 2 + (2, 2, 2 * s), t + (0, 1.6, 0), t + (6, 1.4, 1.5 * s)], [3, 2.8, 2.4, 1.4], 'bark')
        leaf(c, at((-1, 8, 2 * s)), at((-13, 4 + 2 * p['sway'], 10 * s)), 4.6, 'leaf')
    stalk = bezier([at((0, 5, 0)), at((-3, 17, 0)), at((1 - sw * .4, 30, 0))], 9); c.tube(stalk, [3.6, 2.8], 'fresh')
    for i, (x, z) in enumerate(((-6, 0), (-3, 6), (3, 6), (6, 0), (0, -6))): leaf(c, at((0, 28, 0)), at((x * 1.7, 24 - i % 2 * 2, z * 1.7)), 2.8, 'leaf', side=(1, 0, 0) if z else (0, 0, 1))
    hd, F, h = f.head((2 - sw * .5, 44, 0)); r = 10.4 * full; c.blob(hd, r, 'cream', R=F)

    def seed(v, l, tip=2.2):
        v = np.array(v) / np.linalg.norm(v); a, b = h(v * (r - 1)), h(v * l); c.tube([a, b], [.55], 'sand'); c.blob(b, tip, 'cloud')
    n = 46
    for i in range(n):                                       # one parachute after the other, only the face is free
        y = 1 - 2 * (i + .5) / n; a = i * 2.39996; v = np.array([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)])
        if v @ (.87, -.1, .28) < .62: seed(v, (17.6 + 1.6 * (i % 3 == 0)) * full + .8 * np.sin(p['phase'] * 6.28 + i), 2.7)
    for s in (-1, 1):
        eye(c, h((9.4 * full, 2, 4.4 * s)), p['eyes'], 3, 5); c.blob(h((8 * full, -3, 5.6 * s)), (2.4, 2.2 + p['glow'], 2.6 + p['glow']), 'coral', R=F)
    if p['mouth'] > .2: c.dot(h((10.6, -4, 0)), 3, 1 + int(3 * p['mouth']), (28, 18, 48))
    hands = {}
    for s in (-1, 1):                                        # its arms are leaves with teeth
        a = at((0, 21, 2.4 * s)); b = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; hands[s] = b; m = (a + b) / 2 + (0, -3, 3 * s)
        c.tube([a, m, b], [1.8, 1.5], 'fresh'); d = (b - a) / (np.linalg.norm(b - a) + 1e-6); leaf(c, m, b + d * 7, 4.6, 'leaf', side=(0, .7, .7 * s))
        for u in (.2, .7): q = m + (b - m) * u; c.poly([q, q + d * 4, q + d * -1 + (0, 6, 0)], 'fresh')
    if p['mouth'] >= .6 and p['eyes'] != 'shut':             # then it breathes out after all
        for i in range(5): b = h((26 + 5 * i, 4 * np.sin(i * 2.1) - 2 + i, 9 * np.cos(i * 2.4))); c.tube([b, b + (-3, -3.4, 0)], [.5], 'sand'); c.blob(b, 2.2, 'cloud')
    if p['sleep'] >= 0: sleepy(c, h((10, 14, 10)), p['sleep'])
    return f.finish(MATS, hands[1], hands[1], hands[-1])


def frames(): return moves(REST, reach=21, top=42, low=12, step=10, jump=8, idle=lambda t: dict(glow=max(0, np.sin(2 * np.pi * t))))
