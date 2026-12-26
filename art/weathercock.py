"""Weathercock: never knows where to go, and says so with great confidence."""
import numpy as np
from clock import METAL, disc, drum
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, rot, sleepy, slab

MATS = SEA | METAL | {'body': METAL['copper'], 'plume': METAL['brass'], 'iron': METAL['black'], 'comb': SEA['red']}
SIZE = W, H, OX, OY = 164, 136, 82, 12
REST = BASE | dict(handN=(14, 30, 12), handF=(14, 32, -12), lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; spin = 22 * p['sway'] + p['twist'] * .4
    # an iron foot and the four winds, of which it trusts none
    base = np.array(f.o) * (1, 0 if f.o[1] < 0 else 1, 1); c.hull(base + (0, 1.8, 0), drum(1.8, 8.4, 14, 6), 'iron'); c.blob(base + (0, 5, 0), 3, 'plume')
    top = at((0, 20, 0)); c.tube([base + (0, 4, 0), (base + top) / 2 + (0, 1, 0), top], [1.8, 1.5], 'iron'); hub = base + (top - base) * .62; Y = rot('y', spin * 2 + 20)
    for i in range(4):
        d = Y @ rot('y', 90 * i) @ np.array([1., 0, 0]); q = hub + d * 14; c.tube([hub, q], [1], 'iron'); s = Y @ rot('y', 90 * i)
        if i == 0: c.poly([q + s @ np.array([0, 3.6, 0]), q + s @ np.array([0, -3.6, 0]), q + d * 6], 'plume')
        else: c.hull(q, slab(1, 2.4, 2.4, .5), 'plume', R=s @ rot('x', 45))
    c.blob(hub, 2.6, 'plume')
    T = f.T; far = np.array(p['handF'], float) + f.o; near = np.array(p['handN'], float) + f.o

    def wing(s, hand):
        a = at((-1, 33, 8 * s))
        for i in range(4): e = hand + (a - hand) * .28 * i + (0, -3.4 * i, 1.6 * s); c.tube([a + (-1.5 * i, -1.5 * i, 0), (a + e) / 2 + (0, 1, 2 * s), e], [2.8, 2.8, 1.5], 'body' if i % 2 else 'plume')
    wing(-1, far)
    # the tail: five sickles of sheet brass
    for i in range(5):
        w = 3 * p['sway']; k = i - 2; c.tube(bezier([at((-8, 30, k * 1.6)), at((-20 - i, 44 - 3 * i + w, k * 2.4)), at((-27 + 1.5 * i - w, 38 - 7.5 * i, k * 3))], 8), [2.8, 3, 1.2], ('plume', 'body', 'comb')[i % 3])
    c.blob(at((-1, 28, 0)), (12.6 * f.w, 9.6 * f.q, 8.6 * f.w), 'body', R=T @ rot('z', 18)); c.tube([at((6, 32, 0)), at((8, 40, 0)), at((7, 45, 0))], [7.6, 5.6, 5.4], 'body')
    for i in range(5): a = -1.1 + .55 * i; c.blob(at((9 - abs(i - 2) * .5, 35 - abs(i - 2), 6.4 * np.sin(a))), (2.6, 3.6, 2.4), 'plume', R=T)     # a collar of small plates
    hd, F, h = f.head((8, 48, 0)); c.blob(hd, (7.4, 7, 7), 'body', R=F)
    for i, (x, r) in enumerate(((-5, 2.8), (-.4, 3.6), (4.4, 3))): c.blob(h((x, 8.4 + i % 2 * 1.4, 0)), (r, r * 1.35, 1.7), 'comb', R=F, new=i == 0)
    o = p['mouth']; c.tube([h((6, .4, 0)), h((13.4, -1 + o, 0))], [2.8, .7], 'plume'); 
    if o > .3: c.tube([h((6, -2, 0)), h((11.4, -4.4 - o, 0))], [1.9, .6], 'plume')
    c.tube([h((7, -3.6, 1)), h((8, -8 - p['sway'], 1.4))], [1.6, 2.2], 'comb')
    for s in (-1, 1): c.blob(h((3.4, 1.8, 5.4 * s)), (3, 3.2, 2.2), 'enamel', R=F); eye(c, h((4.8, 1.8, 7 * s)), p['eyes'], 3, 4)
    for x, y in ((-7, 25), (-1, 22), (5, 25)): c.mark(at((x, y, 8.4)), 1)
    wing(1, near)
    if p['glow'] > 0:
        for i in range(4): a = i * 1.571 + p['glow'] * 2; q = at((24 * np.cos(a), 34 + 6 * np.sin(2 * a), 24 * np.sin(a))); c.tube([q, q + (3, 4, 0), q + (1, 5, 0), q + (5, 10, 0)], [1.2, .8], 'spark')
    if p['sleep'] >= 0: sleepy(c, h((6, 14, 8)), p['sleep'])
    return f.finish(MATS, near, near, far)


def frames(): return moves(REST, reach=23, top=52, low=22, step=10, jump=12, idle=lambda t: dict(turn=(0, 0, 26, 26, -20, -20)[int(t * 6 + .01)], sway=.35 * np.sin(6.283 * t)), down=dict(handN=(9, 22, 12), handF=(9, 22, -12)))
