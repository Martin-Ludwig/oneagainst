"""The Clown of Guffaw. He tests the pies, stamps the tickets, and nobody has laughed at him for years. His nose is mustard, his trousers are pressed, and his hair is the only thing that will not obey."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 170, 156, 80, 12
REST = BASE | dict(handN=(15, 22, 10), handF=(12, 24, -10), footN=(3, 0, 6), footF=(0, 0, -6), lean=0, mood='calm', board=1., stamp=1., pie=0., show=0.)


def draw(p):
    f = Figure(p, SIZE, 1.2, yaw=33, pitch=8); c, at = f.c, f.at; K = facing(c); A = f.T; laugh = p['mood'] == 'glad'
    # shoes for somebody much larger, polished every morning, and trousers that end too early
    for s in (-1, 1):
        q = np.array(p['footN' if s > 0 else 'footF'], float) + f.o * (1, 0, 1); T = rot('y', 10 * s); c.blob(q + T @ np.array([3, 2.2, 0]), (6, 2.6, 3.6), 'bake', R=T); c.blob(q + T @ np.array([10, 3, 0]), (5, 3.4, 4.6), 'bake', R=T, new=False); c.tube([q + T @ np.array([2, 4.6, 0]), q + T @ np.array([7, 5.4, 0])], [.7], 'cream'); c.tube([q + (0, 4, 0), q + (0, 8, 0)], [2.3], 'cream'); c.tube([q + (0, 7, 0), at((0, 19, 5.4 * s))], [4.6, 5.4], 'mint' if s > 0 else 'mustard')
        c.tube([q + (4.4, 8, -2), at((5, 19, 5.4 * s))], [.7], 'cream')                                                        # the crease
    # a jacket of two halves, buttoned up to the top
    for s in (-1, 1): c.hull(at((0, 27, 4.4 * s)), drum(9, 8.4, 16, 6.6), 'mustard' if s > 0 else 'mint', R=A)
    c.blob(at((0, 35, 0)), (7, 4, 10.6), 'mustard', R=A); [c.blob(at((8.6 - .16 * i * 1.6, 21 + 5.4 * i, .4)), 1.7, 'cream') for i in range(3)]
    c.hull(at((7.4, 29, 7)), slab(.6, 2.2, 2.6), 'mint', R=A); c.tube([at((8, 30, 6.4)), at((8, 33.6, 6.4))], [.7], 'plume')   # a pen in the pocket
    for i in range(16): a = i * .3927; c.blob(at((8 * np.cos(a), 38 + .8 * (i % 2), 9 * np.sin(a))), (3.4, 1.8, 3), 'whip', new=i % 2 == 0)      # the ruff, starched
    far, _, _ = f.arm(-1, (0, 35, -9.6), 11, 11, [3.3, 3.2, 2.8], 'mint'); c.blob(far, 3, 'whip')
    if p['board']: B = K @ rot('x', -14); o = far + B @ np.array([1, 3.4, 1.4]); c.hull(o, slab(5, 6.6, .6, .4), 'bake', R=B); c.hull(o + B @ np.array([0, -.4, .8]), slab(4.2, 5.4, .3), 'white', R=B); c.hull(o + B @ np.array([0, 5.6, 1]), slab(1.8, .9, .6), 'tin', R=B); [c.mark(o + B @ np.array([x, 3 - 2 * j, 2]), INK, 4) for j in range(4) for x in np.arange(-3, 3.1, .7) if (int(x * 2 + 9) + j) % 4]
    # the head: white paint, a mouth that was drawn with a ruler, two tufts
    hd, F, h = f.head((1, 48, 0), -14); c.blob(hd, (8.6, 9, 8.6), 'face', R=F); c.blob(h((3, -2.8, 0)), (7.4, 5.4, 7.2), 'whip', R=F, new=False)
    for s in (-1, 1):
        c.blob(h((5, 2.6, 3.6 * s)), (3.6, 4, 3), 'whip', R=F, new=False); stamp(c, h((8.6, 2.2, 3.7 * s)), EYES['glad' if laugh else 'calm'], 5); c.mark(h((8, 5.8, 3.7 * s)), hexc('34807c'), 5); c.mark(h((8, 5., 3.7 * s)), hexc('34807c'), 5)
        for x, y, z, r in ((-2, 2, 9.6, 4.6), (-3, 6, 11.6, 4), (1, -1, 9.6, 3), (-1, 5, 14, 3), (-5, 1, 11, 3.6)): c.blob(h((x, y, z * s)), r, 'mint', new=(x, y) == (-2, 2))
    c.blob(h((10, -.4, 0)), 3., 'mustard'); stamp(c, h((9, -5.6, 0)), ['##########', '#~~~~~~~~#', '#~~****~~#', ' #~****~# ', '  ######  '] if laugh else ['**********', '##########', '**********'], 5)
    T = F @ rot('z', 6) @ rot('x', 6); g = h((-1, 8, 0)); c.hull(g, drum(.8, 6.2, 18), 'suit', R=T); c.blob(g + T @ np.array([0, .4, 0]), (4.4, 5, 4.4), 'suit', R=T); ring(c, g + T @ np.array([0, 1.4, 0]), T @ (1, 0, 0), T @ (0, 0, 1), 4.6, .8, 'cream', 21); c.tube([g + T @ np.array([0, 5, 0]), g + T @ np.array([1, 10, 0])], [.5], 'bake'); [c.blob(g + T @ np.array([1 + 1.7 * np.cos(a), 10.6 + 1.7 * np.sin(a), 0]), 1.2, 'cream') for a in np.arange(5) * 1.257]; c.blob(g + T @ np.array([1, 10.6, 1]), 1.1, 'mustard')
    near, _, _ = f.arm(1, (0, 35, 9.6), 11, 11, [3.3, 3.2, 2.8], 'mustard'); c.blob(near, 3.1, 'whip')
    if p['stamp']: c.tube([near + (0, 3, 0), near + (0, -3, 0)], [1.3], 'bake'); c.blob(near + (0, 4, 0), 2, 'bake'); c.hull(near + (0, -4.4, 0), drum(1.4, 3, 12), 'plume')
    if p['show']: c.tube([near, near + K @ np.array([-3, 3, 0])], [1.6, 1], 'whip', new=False)                                # an open hand
    if laugh: haha(c, hd, p['phase'], .9, 20)
    if p['sleep'] >= 0: sleepy(c, h((4, 14, 8)), p['sleep'])
    return f.finish(FAIR, near, near + (0, 4, 0), far)


def frames():
    F = moves(REST, reach=20, top=44, low=18, step=6); q = REST; F['idle'] = [r | dict(handN=q['handN'], handF=q['handF']) for r in F['idle']]
    F['show'] = [q | dict(handN=(20, 33 + y, 12), stamp=0., show=1., nod=n) for y, n in ((0, 0), (1, 2))]
    F['laugh'] = [q | dict(mood='glad', phase=i / 6, board=0., stamp=0., handN=(9, 25, 12), handF=(9, 25, -10), nod=-10 + 4 * np.sin(i * 1.05), lean=-5) for i in range(6)]
    return F
