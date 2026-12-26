"""Old Stag: the wooden figurehead of a ship that sank. He lay alone for years, then he took root and had company."""
import numpy as np
from tide import BASE, SEA, Figure, bezier, eye, frames as moves, leaf, lerp, ring, rot, sleepy

MATS = SEA
SIZE = W, H, OX, OY = 230, 178, 118, 14
REST = BASE | dict(handN=(24, 26, 20), handF=(30, 30, -18), lean=2)


def draw(p):
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at
    for i in range(9):                                       # the trunk he stands on, and its roots
        a = i * .7 + .2; v = np.array([np.cos(a), 0, np.sin(a)]); l = 24 + 7 * np.sin(i * 2.1)
        c.tube(bezier([np.array(f.o) * (.4, 0, 1) + v * 8 + (0, 20, 0), v * 15 + (0, 7, 0), v * l + (0, 1.6, 0)], 7), [6.5, 4.6, 1.4], 'bark', new=i % 2 == 0)
    c.tube([at((-4, 6, 0)), at((-5, 24, 0)), at((0, 42, 0)), at((3, 56, 0))], [14, 15, 17, 13], 'bark')
    c.tube([at((4, 28, 0)), at((8, 42, 0)), at((8, 54, 0))], [9, 14, 11], 'wood')          # the chest is still carved and varnished
    for y in (33, 40, 47): ring(c, at((5.5, y, 0)), (1, .1, 0), (0, 0, 1), 17.6 if y == 40 else 16, 1.0, 'gold')
    ring(c, at((22.6, 42, 0)), (0, 1, 0), (0, 0, 1), 4.6, 1.2, 'gold'); c.tube([at((23, 46, 0)), at((23, 36, 0))], [1.1], 'gold')  # an anchor is carved in it

    def foreleg(s):
        hand, el, d = f.arm(s, (4, 50, 13 * s), 17, 17, [7, 5, 4], 'wood'); c.tube([hand - d, hand + d * 4], [4.4, 5], 'dark'); c.tube([hand - d * 4, hand - d * 2.6], [5], 'gold'); return hand + d * 4
    far = foreleg(-1)
    c.tube([at((4, 54, 0)), at((8, 68, 0)), at((10, 78, 0))], [11.5, 8.6, 8.4], 'wood')
    for i in range(7): a = i * .9 - 2.7; c.blob(at((2 + 5 * np.cos(a), 56 + 3 * np.sin(i * 2), 13 * np.sin(a))), 5.4, 'leaf' if i % 2 else 'fresh')
    _, F, h = f.head((11, 80, 0), -20)
    c.blob(h((0, 2, 0)), (10.5, 9, 9), 'wood', R=F); c.tube([h((6, 0, 0)), h((17, -4.4, 0)), h((22, -5.4, 0))], [7.6, 5.4, 4.6], 'wood', new=False)
    c.blob(h((25.4, -4, 0)), (2.6, 2.4, 3.4), 'dark', R=F)
    if p['mouth'] > .1: c.tube([h((9, -8 - 3 * p['mouth'], 0)), h((19, -10 - 5 * p['mouth'], 0))], [3.6, 2.6], 'wood')
    for i in range(3): c.tube(bezier([h((10 - 3 * i, -8, 0)), h((9 - 3 * i, -15, 2)), h((6 - 3 * i - 3 * p['sway'], -21 + 2 * i, 0))], 5), [3, .8], 'leaf')   # a beard of moss
    for s in (-1, 1):
        c.tube([h((-4, 6, 7 * s)), h((-8, 8, 14 * s)), h((-12, 6, 19 * s))], [3.4, 4, 1], 'wood')
        c.blob(h((8.4, 3.2, 6.4 * s)), (2.6, 3.4, 2.6), 'cream', R=F); eye(c, h((10.6, 3, 7.4 * s)), p['eyes'], 3, 4)
        # antlers that grew on as branches
        beam = bezier([h((-1, 9, 4 * s)), h((-8, 22, 15 * s)), h((4, 34, 24 * s)), h((10, 46, 20 * s))], 13); c.tube(beam, [4, 3.4, 2.6, 1.6], 'bark')
        for i, v in ((4, (13, 10, 2 * s)), (7, (-12, 9, 7 * s)), (9, (14, 6, 7 * s))):
            t = beam[i] + F @ np.array(v, float); c.tube([beam[i], lerp(beam[i], t, .5) + (0, 1.6, 0), t], [2.6, 1], 'bark')
            for j in range(3): c.blob(t + np.array([3 * np.cos(j * 2.1), 2 + 2 * np.sin(j * 2.1 + p['phase'] * 6.28), 4 * np.sin(j * 2.1)]), 4.4 + .5 * j, 'fresh' if j == 1 else 'leaf')
        for j in range(3): c.blob(beam[-1] + np.array([4 * np.cos(j * 2.1), 3, 4 * np.sin(j * 2.1)]), 4.8, 'leaf' if j else 'fresh')
    n = h((6, 30, -20))                                       # a lantern of the old ship hangs in it
    c.tube([n, n + (0, -7, 0)], [.7], 'dark'); c.blob(n + (0, -10, 0), (3, 3.6, 3), 'spark'); c.blob(n + (0, -6.6, 0), (3.4, 1.2, 3.4), 'gold')
    near = foreleg(1)
    if p['glow'] > 0:
        for i in range(6): a = i * 1.05 + 3 * p['glow']; c.blob(h((26 * np.cos(a), 34 + 14 * np.sin(a), 22 * np.sin(a))), 1.4 + 1.6 * p['glow'], 'spark')
    if p['sleep'] >= 0: sleepy(c, h((10, 22, 14)), p['sleep'])
    return f.finish(MATS, near, h((4, 44, 0)) if p['glow'] else near, far)


def frames(): return moves(REST, reach=36, top=76, low=16, step=9, jump=0, heavy=.75, sink=1, down=dict(lean=16, handN=(28, 8, 18), handF=(30, 9, -14)))
