"""Miss Beige: a chameleon in a beige coat. Only the tail, which she has forgotten, still wears every colour."""
import numpy as np
from paper import *

RAIN = ('red', 'copper', 'gold', 'fresh', 'ice', 'navy', 'cap')
MATS = DESK | {'red': DESK['stamp'], 'skinb': (R('5c4844', '94786c', 'c8ac90', 'ecd8b8', 'fffae4'), .1, .1)}
SIZE = W, H, OX, OY = 196, 172, 92, 14
REST = BASE | dict(handN=(23, 40, 18), handF=(27, 60, -15), aimN=12., lean=1, footN=(5, 0, 7), footF=(1, 0, -7))


def draw(p):
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at; F0 = f.T; sw = p['sway']
    # the tail: a spiral with one colour after the other
    n = 34; a = np.linspace(0, 4.4 * np.pi, n); r = 19 * (1 - a / a[-1]) ** .8 + 2.4; mid = at((-37 - 2 * sw, 34 + 2 * np.sin(p['phase'] * 6.28), 0)); sp = [mid + np.array([r[i] * np.cos(a[i] - .9), r[i] * np.sin(a[i] - .9), 0]) for i in range(n)]
    path = bezier([at((-4, 26, 0)), at((-12, 12, 0)), at((-20, 8, 0)), sp[0]], 7) + sp[1:]
    path = [np.array(q) for q in path]; rad = np.interp(np.arange(len(path)), [0, 6, len(path) - 1], [6.4, 5, 2.2])
    for i in range(len(path) - 1): c.tube([path[i], path[i + 1]], [rad[i], rad[i + 1]], 'skinb' if i < 4 else RAIN[(i // 4) % 7], new=i % 4 == 0)
    for s in (-1, 1): f.leg(s, (0, 24, 5.6 * s), 13, 13, [4, 3.4], 'skinb', 'beige', (7, 2.8, 3.6))
    far, _, _ = f.arm(-1, (2, 64, -9), 16, 16, [4.4, 3.8, 3], 'coat', cuff='beige'); c.blob(far, 3.6, 'skinb')
    b = far + (4, -3, 0); c.hull(b + (0, -6, 0), drum(5.4, 5, 14, 6.4), 'steel'); c.hull(b + (0, -.6, 0), drum(.7, 5.8, 14), 'red'); c.tube([b + (-6, 0, 0), b + (0, 7, 0), b + (6, 0, 0)], [.6], 'dark')      # the bucket with the last red
    c.tube([at((-1, 20, 0)), at((0, 40, 0)), at((1, 52, 0)), at((3, 70, 0))], [15 + 2 * abs(sw), 10.4, 8.6, 9.4], 'coat'); c.hull(at((.6, 46, 0)), drum(1.8, 10.2, 16), 'beige', R=F0); c.hull(at((10.6, 46, 3)), slab(1, 2.6, 2.6, .4), 'brass', R=F0)
    c.tube([at((11, 42, 1)), at((14, 24, 2 + 2 * sw)), at((14.6, 16, 2))], [1, .9], 'beige')
    for y in (58, 64): c.dot(at((10.6, y, 4)), 2, 2, hexc('6c5448'))
    for s in (-1, 1): c.tube([at((-3, 74, 5 * s)), at((6, 73, 7 * s)), at((11, 62, 2 * s))], [3.4, 2.2], 'beige')    # the collar is up
    _, F, h = f.head((5, 84, 0), -20)
    c.tube([h((-4, -10, 0)), h((-1, -3, 0))], [5.6], 'skinb'); c.blob(h((0, 0, 0)), (11, 9.6, 9), 'skinb', R=F); c.tube([h((6, -2, 0)), h((17, -4.4, 0))], [7, 4.4], 'skinb', new=False)
    c.hull(h((-6, 10, 0)), [((-.5, .87, 0), 7), ((.62, .78, 0), 7), ((0, -1, 0), 8), ((0, .2, 1), 4), ((0, .2, -1), 4), ((-1, 0, 0), 11)], 'skinb', R=F)                                                # the high crest
    c.tube([h((17, -6, 5)), h((9, -7.6 - 2 * p['mouth'], 7)), h((4, -5, 8))], [.9], 'dark'); [c.blob(h((x, -9.5, 3)), 1.4, 'beige') for x in (0, 4, 8)]
    for s in (-1, 1):                                                       # each eye looks where it wants
        d = F @ rot('y', (-34 if s > 0 else 20) + 8 * sw) @ np.array([1., .1, 0]); e = h((4.6, 3.6, 7 * s)); c.blob(e, 6.4, 'coat'); q = e + d * 4 + (0, 0, 2.4 * s)
        c.blob(q, 3.6, 'white'); eye(c, q + d * 3 + c.toward(1.5), p['eyes'], 3, 4)
    near, _, _ = f.arm(1, (2, 64, 10), 16, 16, [4.6, 3.8, 3], 'coat', cuff='beige'); c.blob(near, 3.8, 'skinb'); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-9, 0, 0)), g((20, 0, 0))], [1.8], 'wood'); c.hull(g((22, 0, 0)), slab(2.4, 7.6, 3, .6), 'brass', R=D); c.hull(g((30, 0, 0)), slab(6.4, 8, 3.2, .6), 'beige', R=D); c.hull(g((36, 0, 0)), slab(2.4, 7.4, 3.4, .8), 'coat', R=D); tip = g((38, 0, 0))    # a broad brush
    if p['glow'] > 0: [c.blob(tip + rot('z', b * 57.3 + 60 * p['glow']) @ np.array([8 + 6 * p['glow'], 0, 0]), 1.6 + p['glow'], RAIN[i]) for i, b in enumerate(np.arange(7) * .9)]
    if p['sleep'] >= 0: sleepy(c, h((8, 22, 8)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=36, top=92, low=22, step=9, jump=4, heavy=.8, sink=4, down=dict(handN=(28, 18, 18), handF=(30, 24, -15), aimN=-10.))
