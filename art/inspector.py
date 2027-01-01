"""Inspector Stamp: a very tidy badger with a bowler hat. The stamp on his back is as large as a wardrobe."""
import numpy as np
from paper import *

MATS = DESK | {'wool': (R('5c4028', '94683c', 'c89c5c', 'e8c88c', 'fcecc0'), .05, .06), 'mustard': (R('1c4c54', '2c7878', '54a89c', '94d8c0', 'd8fce8'), .1, .05), 'suit': (R('181c34', '2c3454', '4c587c', '7c8cac', 'b8c4d8'), .15, .05), 'grey': (R('343848', '5c6478', '9098a8', 'c4ccd4', 'f0f4f4'), .1, .08)}
SIZE = W, H, OX, OY = 246, 196, 122, 14
REST = BASE | dict(handN=(32, 34, 24), handF=(38, 48, -20), aimN=0., lean=1, footN=(7, 0, 12), footF=(3, 0, -12))


def draw(p):
    """plain: without his uniform, as he stands at Counter 1. No stamp, no board, no case, a cardigan, and only the hat has stayed."""
    plain = p.get('plain', 0); suit = 'wool' if plain else 'suit'; tie = 'mustard' if plain else 'stamp'
    f = Figure(p, SIZE, 1.); c, at = f.c, f.at; F0 = f.T; big = p.get('lift', 0.)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    for s in (-1, 1): f.leg(s, (0, 16, 11 * s), 8, 8, [7, 6], suit, 'black', (9, 3.6, 5.6))
    # the stamp: a handle like a bedpost, a block like a wardrobe. For the great blow it hangs above him
    T = F0 @ rot('z', 12 - 12 * big); o = at((-30 + 44 * big, 62 + 62 * big, 0)); g = lambda v: o + T @ np.array(v, float)
    if not plain:
        c.hull(g((0, -18, 0)), slab(15, 17, 22, 2), 'wood', R=T); c.hull(g((0, -37, 0)), slab(16.4, 3, 23.4, .8), 'stamp', R=T); c.hull(g((0, 0, 0)), slab(16.4, 2.4, 23.4, .8), 'brass', R=T); c.tube([g((0, 2, 0)), g((0, 20, 0))], [6, 4.6], 'wood'); c.blob(g((0, 26, 0)), (9, 8.4, 9), 'wood', R=T)
        c.hull(g((15.6, -16, 0)), slab(.8, 7, 13, .3), 'paper', R=T)
    far, _, _ = f.arm(-1, (4, 58, -19), 17, 17, [7, 6, 5], suit, cuff='white'); c.blob(far, 5, 'grey')
    if big < .5 and not plain: b = far + (4, 8, 0); c.hull(b, slab(8, 11, 1.2, .4), 'wood', R=rot('y', -28) @ rot('z', -12)); c.hull(b + (1, 0, 1.6), slab(6.6, 9, .8, .2), 'paper', R=rot('y', -28) @ rot('z', -12)); [c.dot(b + np.array([1, 5 - 4 * i, 5]), 7, 1, LINE) for i in range(3)]
    c.hull(at((0, 40, 0)), slab(17, 25, 21, 7), suit, R=F0); c.hull(at((14.4, 48, 0)), slab(4, 15, 9, 3), 'white', R=F0); c.tube([at((19, 60, 0)), at((20, 46, 0)), at((19, 37, 0))], [2.2, 3.4, 1], tie)
    for s in (-1, 1): c.tube([at((13, 64, 8 * s)), at((20, 48, 6 * s)), at((18, 30, 1 * s))], [3, 3, 1.4], suit)
    for y in (28, 21): c.dot(at((18.4, y, 2)), 2, 2, hexc('fcd468'))
    if not plain: c.tube([at((-4, 66, -16)), at((8, 60, -19)), at((8, 40, -21))], [2.6], 'wood'); c.tube([at((-4, 66, 16)), at((8, 60, 20)), at((8, 40, 22))], [2.6], 'wood')     # straps
    _, F, h = f.head((8, 78, 0), -18)
    c.blob(h((0, 0, 0)), (15, 13.4, 15), 'white', R=F); c.tube([h((8, -3, 0)), h((20, -6, 0))], [9.4, 5.4], 'white', new=False); c.blob(h((25, -4.6, 0)), (3.2, 3, 3.8), 'black')
    for s in (-1, 1):
        c.tube([h((-9, 4, 10 * s)), h((4, 4.4, 9.4 * s)), h((14, -.6, 6.4 * s))], [6.4, 6, 2.6], 'black'); c.blob(h((-6, 11, 11 * s)), (3.4, 5, 4.6), 'grey', R=F)
        c.blob(h((11, 2.6, 7.6 * s)), (2.6, 3.8, 3), 'white', R=F); eye(c, h((13.4, 2.4, 8 * s)), p['eyes'], 3, 4); c.tube([h((14, 7 if p['eyes'] != 'fierce' else 5, 4 * s)), h((11, 7, 11 * s))], [1.2], 'white')
        c.tube([h((21, -9, 2 * s)), h((18, -11, 8 * s)), h((14, -9.6 + p['loose'] * .4, 14 * s))], [2.4, 2, .7], 'grey')                         # a moustache in order
    if p['mouth'] > .2: c.blob(h((18, -13, 0)), (3, 1.4 + 2 * p['mouth'], 3), 'stamp')
    K = F @ rot('z', -4); k = lambda v: h((-1, 12, 0)) + K @ np.array(v, float); c.hull(k((0, 0, 0)), drum(1.5, 17, 18), 'black', R=K); c.blob(k((0, 3, 0)), (12.6, 13, 12.6), 'black', R=K); c.hull(k((0, 3, 0)), drum(2, 13, 18), tie, R=K)
    near, _, _ = f.arm(1, (4, 58, 20), 17, 17, [7, 6, 5], suit, cuff='white'); c.blob(near, 5.4, 'grey'); D = rot('z', p['aimN'] * .35); q = lambda v: near + D @ np.array(v, float)
    if not plain: c.tube([q((-5, -2, 0)), q((-4, -6, 0)), q((4, -6, 0)), q((5, -2, 0))], [1.6], 'dark'); c.hull(q((0, -16, 0)), slab(14, 10, 4.6, 1.6), 'copper', R=D); c.hull(q((0, -11, 0)), slab(14.6, 2, 5.2, .5), 'wood', R=D); c.hull(q((0, -13, 5)), slab(2.4, 2.6, 1, .3), 'brass', R=D)
    tip = g((0, -40, 0)) if big else q((8, -16, 0))
    if p['glow'] > 0: [c.hull(h((36 * np.cos(a), 10 + 24 * np.sin(a), 18)), slab(4, 5, .6, .1), 'paper', R=rot('z', a * 57)) for a in np.arange(6) * 1.047 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, h((10, 30, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames():
    F = moves(REST, reach=44, top=80, low=22, step=9, jump=2, heavy=.6, sink=2)
    for i, v in enumerate((.3, .65, .95, 1.)): F['raise'][i]['lift'] = v
    for q, v in zip(F['final'], (.8, .5, .5, .3, .1)): q['lift'] = v
    return F
