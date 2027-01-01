"""Brick: has been looking for its house for years. The roof is already there."""
import numpy as np
from clock import R
from raster import crag
from tide import BASE, SEA, Figure, eye, frames as moves, rot, sleepy, slab

MATS = SEA | {'clay': (R('481820', '843428', 'bc5838', 'e48854', 'fcc48c'), .05, .05), 'mortar': SEA['stone'], 'tile': SEA['navy'], 'iron': SEA['stone']}
SIZE = W, H, OX, OY = 150, 124, 78, 12
REST = BASE | dict(handN=(5, 12, 22), handF=(22, 22, -15), aimN=20.0, footN=(4, 0, 8), footF=(2, 0, -8))


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; fl = f.T @ rot('y', -34 + p['turn'] * .5); mid = at((0, 24, 0)); h = lambda v: mid + fl @ (np.array(v, float) * (f.w, f.q, f.w))
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    for s in (-1, 1): f.leg(s, (0, 12, 7 * s), 6, 6, [3.4, 3.2], 'clay', 'dark', (6, 3, 4.2))
    far, _, _ = f.arm(-1, (7, 24, -13), 9, 9, [3.2, 3], 'clay'); c.blob(far, 4, 'mortar')
    c.hull(mid, slab(7.4 * f.w, 14.4 * f.q, 15 * f.w, 1.6), 'clay', R=fl)
    for y, z in ((-9.4, -8), (-9.4, 0), (-9.4, 8)): c.blob(h((7, y, z)), (1.2, 2.2, 2.2), 'dark', R=fl)       # the holes that every good brick has
    for i, z in enumerate((-10, -4, 3, 9)): c.hull(h((4.6, 13.4 - i % 2, z)), crag(i + 3, 4.4, 3 + i % 2, 4.4, 14), 'mortar', R=fl)
    for s in (-1, 1):                                        # eyes like two small windows
        c.hull(h((7.6, 3.4, 6 * s)), slab(1, 4.4, 4, .6), 'cream', R=fl); eye(c, h((9, 3.2, 6 * s)), p['eyes'], 3, 5)
        c.tube([h((8.4, 9 - (2 if p['eyes'] == 'fierce' else 0), 2.6 * s)), h((8.4, 9, 10 * s))], [1.3], 'dark')
    c.tube([h((8, -3.6, -3)), h((8.4, -4.6 - p['mouth'], 0)), h((8, -3.6, 3))], [.9], 'dark')
    # a roof for one
    w = 1.6 * p['loose']; r = lambda v: h(np.array(v, float) + (0, 16 + max(0, w), 0)); K = fl @ rot('x', 2 * w)
    for s in (-1, 1): c.hull(r((0, 5, 9 * s)), slab(11, 1.5, 11.6, .6), 'tile', R=K @ rot('x', 34 * s)); 
    for s in (-1, 1):
        for x in (-6, 0, 6): c.tube([r((x, 10.4, 2.4 * s)), r((x, .6, 17 * s))], [.8], 'deep')
    c.tube([r((-11, 11.6, 0)), r((11, 11.6, 0))], [2], 'tile'); c.hull(r((-4, 12, 8)), slab(2.8, 6, 2.8, .4), 'clay', R=K); c.hull(r((-4, 18, 8)), slab(3.6, 1.2, 3.6, .4), 'mortar', R=K)
    for i in range(3): t = (p['phase'] + i / 3) % 1; c.blob(r((-5 - 5 * t, 21 + 11 * t, 8)), 1.4 + 1.8 * t, 'cloud')
    near, _, _ = f.arm(1, (-7, 24, 13), 9, 9, [3.2, 3], 'clay'); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)
    c.tube([g((-3, 0, 0)), g((5, 0, 0)), g((8, 3, 0))], [1.7, 1], 'wood'); c.blob(near, 4.2, 'mortar')              # a trowel
    c.poly([g((7, 3, -5)), g((7, 3, 6)), g((21, 1, .5))], 'iron', normal=(.2, .8, .5)); c.blob(g((11, 4, 0)), (4, 2, 3), 'mortar'); tip = g((20, 1, 0))
    if p['glow'] > 0:
        for i in range(5): a = i * 1.257 + p['glow']; q = at((23 * np.cos(a), 30 + 7 * np.sin(2 * a), 23 * np.sin(a))); c.hull(q, slab(4, 2, 2.4, .4), 'clay', R=rot('z', 30 * i))
    if p['sleep'] >= 0: sleepy(c, h((8, 28, 10)), p['sleep'])
    return f.finish(MATS, near, tip, far)


def frames(): return moves(REST, reach=22, top=42, low=10, step=9, jump=7)
