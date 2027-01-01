"""Lake Queen: a ship that froze, half of her a woman of ice. She is polite and does not move much, because of the cracks."""
import numpy as np
from raster import slab
from tide import BASE, SEA, Figure, bezier, disc, drum, eye, frames as moves, lerp, ring, rot, sleepy

MATS = SEA | {'hull': SEA['navy'], 'gown': SEA['ice'], 'hair': SEA['snow'], 'face': (SEA['ice'][0][1:] + SEA['ice'][0][-1:], .5, .12)}
SIZE = W, H, OX, OY = 226, 184, 116, 14
REST = BASE | dict(handN=(24, 66, 20), handF=(27, 74, -18), aimN=80., lean=0)


def draw(p):
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at; o = f.o; rock = rot('z', -p['lean'] * .45); q = lambda v: o * (1, 0, 1) + rock @ np.array(v, float) * (1, .5 + .5 * f.q, 1)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    # the bow of the ship, which stands in the ice like a wide skirt
    for i in range(9):
        t = i / 8; y = 3 + 30 * t; L, B = 27 + 11 * t, 15 + 7 * t
        for s in (-1, 1): c.tube(bezier([q((-L * .75, y, B * .7 * s)), q((-2, y, B * 1.25 * s)), q((L * .8, y, B * .5 * s)), q((L + 5 * t, y + 2.4 * t, 0))], 13), [2.9], 'hull' if i != 6 else 'gold', new=i in (0, 6, 7) or s > 0 and i == 1, step=1.4)
    c.blob(q((-3, 20, 0)), (27, 16, 17), 'hull', new=False); c.tube([q((34, 4, 0)), q((39, 22, 0)), q((46, 40, 0))], [2.4, 2, 1.4], 'gold')     # stem
    for z in (-19.6, 19.6): c.blob(q((6, 18, z * .96)), (4.4, 4.4, 1.8), 'gold'); c.blob(q((6, 18, z * 1.06)), (2.8, 2.8, 1.2), 'frost')
    for i in range(11): a = i * .571; r = np.array([34 * np.cos(a), 0, 24 * np.sin(a)]); c.hull(o * (1, 0, 1) + r + (0, 3, 0), slab(6 + 2 * np.sin(i * 2), 3.4, 5, 2.4), 'ice', R=rot('y', 40 * i) @ rot('x', 14))
    for i in range(9): t = i / 8; c.tube([q((-18 + 50 * t, 33 + t * 3, 20 - 15 * t ** 2)), q((-18 + 50 * t, 25 + t * 3 - 4 * (i % 2), 20.6 - 15 * t ** 2))], [2, .4], 'ice')
    # the mast behind her, with a frozen sail
    m = lambda v: q(v) + (-2 * p['sway'] * (v[1] > 60), 0, 0); c.tube([m((-17, 34, 0)), m((-19, 116, 0))], [2.8, 1.8], 'wood'); c.tube([m((-17, 98, -21)), m((-17, 98, 21))], [1.6], 'wood')
    for i in range(6): z = -19 + 7.6 * i; c.tube([m((-17, 97, z)), m((-22 - 3 * p['sway'], 84, z)), m((-17, 70 - 3 * (i % 2), z * .94))], [3, 4, 2.4], 'deep' if i % 2 else 'ice', new=i % 2 == 0)

    def limb(s):
        hand, el, d = f.arm(s, (4, 74, 11 * s), 17, 17, [4.2, 3.2, 2.6], 'face'); c.tube([lerp(el, hand, .3), lerp(el, hand, .62)], [4, 6], 'gown'); c.blob(hand, (3.2, 3.4, 3), 'face'); return hand
    far = limb(-1)
    c.tube([at((2, 34, 0)), at((2, 46, 0)), at((2, 57, 0))], [19, 12, 7.6], 'gown'); c.tube([at((2, 57, 0)), at((4, 68, 0)), at((3, 76, 0))], [7.6, 10, 8.6], 'gown', new=False)
    for i in range(7): a = (i - 3) * .42; c.tube([at((2 + 8 * np.cos(a), 57, 8 * np.sin(a))), at((2 + 20 * np.cos(a), 35, 20 * np.sin(a)))], [.8, 2.2], 'hair')
    c.tube([at((4, 76, 0)), at((5, 84, 0))], [4, 3.6], 'face')
    _, F, h = f.head((6, 93, 0)); c.blob(h((-1, 0, 0)), (9, 10.6, 9.2), 'face', R=F)
    for s in (-1, 1):
        eye(c, h((8, .6, 3.8 * s)), p['eyes'], 3, 5); c.tube([h((8, 5.4 if p['eyes'] != 'fierce' else 4, 2 * s)), h((6.6, 6, 6.4 * s))], [.8], 'deep')
        c.tube(bezier([h((3, 9, 4 * s)), h((-1, 6, 12 * s)), h((-8 - 4 * p['sway'], -8, 11 * s)), h((-12 - 8 * p['sway'], -24, 9 * s))], 9), [4, 5, 4.4, 1.2], 'hair')
    c.tube(bezier([h((0, 9, 0)), h((-10, 8, 0)), h((-14 - 5 * p['sway'], -12, 0)), h((-18 - 9 * p['sway'], -30, 0))], 9), [7, 7, 6, 1.4], 'hair'); c.dot(h((9, -5, 0)), 3, 1 + int(2 * p['mouth']), (44, 60, 128))
    for i in range(7): a = (i - 3) * .5; l = 11 - 1.7 * abs(i - 3); b = h((5 * np.cos(a) - 1, 8.6, 8 * np.sin(a))); c.tube([b, b + F @ np.array([1.4 * np.cos(a), l, 2.4 * np.sin(a)])], [2.2, .5], 'ice' if i % 2 else 'frost')
    near = limb(1); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-26, 0, 0)), g((24, 0, 0))], [1.6], 'gold'); c.hull(g((29, 0, 0)), [((np.cos(a) * .9, np.sin(a) * .9, .43 * b), 4.8) for a in np.arange(6) * 1.047 for b in (-1, 1)], 'frost', R=D); tip = g((30, 0, 0))
    if p['glow'] > 0:
        for i in range(6): a = i * 1.047 + p['glow']; c.tube([tip + rot('z', np.degrees(a)) @ np.array([5, 0, 0]), tip + rot('z', np.degrees(a)) @ np.array([6 + 9 * p['glow'], 0, 0])], [1.4, .5], 'frost')
    if p['sleep'] >= 0: sleepy(c, h((6, 24, 8)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=33, top=96, low=52, step=6, jump=0, heavy=.6, sink=1, down=dict(handN=(26, 44, 18), handF=(26, 46, -16), aimN=8.))
