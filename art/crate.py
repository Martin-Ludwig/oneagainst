"""Crate: never opened and terribly shy. It carries the only crowbar itself, so that nobody else can have it."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 150, 118, 78, 12
REST = BASE | dict(handN=(13, 14, 24), handF=(20, 24, -20), aimN=20., lean=1, footN=(4, 0, 9), footF=(2, 0, -9))


def draw(p, leak=False):
    f = Figure(p, SIZE, 1.12, yaw=46, pitch=10); c, at, T = f.c, f.at, f.T
    for s in (-1, 1): f.leg(s, (0, 10, 9 * s), 5, 5, [3.4, 3], 'edge', 'soot', (5.4, 2.6, 3.6))
    far, _, _ = f.arm(-1, (0, 26, -18), 11, 11, [2, 1.9], 'cork', bend=(-.4, -1, .3)); c.blob(far, 3.8, 'crate')          # its arms are the rope handles
    X, Y, Z, y0 = 18, 14.5, 19.5, 8; q = lambda x, y, z: at((x, y0 + y, z))
    c.hull(q(0, Y, 0), slab(X, Y, Z, .8), 'crate', R=T)
    for x in (-X, X):                                                                                                     # posts and boards with nails in them
        for z in (-Z, Z): c.hull(q(x * .93, Y, z * .95), slab(2.6, Y + .5, 2.6, .5), 'edge', R=T)
    for y in (1.8, 2 * Y - 2): [c.hull(q(x * .98, y, 0), slab(1.4, 2.6, Z - 3, .4), 'edge', R=T) for x in (X,)]; c.hull(q(0, y, Z * .98), slab(X - 3, 2.6, 1.4, .4), 'edge', R=T)
    for y in (9.6, 15, 20.4): line(c, q(X + .4, y, -Z + 5), q(X + .4, y, Z - 5), -1); line(c, q(-X + 5, y, Z + .4), q(X - 5, y, Z + .4), -1)
    for x, y, a in ((-6, 12.4, 1), (5, 17.8, -1), (9, 7, 1)): line(c, q(x - 3, y, Z + .5), q(x + 3, y + a, Z + .5), -1)    # the grain
    for y in (1.8, 2 * Y - 2):
        for z in (-12, 0, 12): c.mark(q(X + 1.8, y, z), hexc('f8ecc0'))
        for x in (-11, 0, 11): c.mark(q(x, y, Z + 1.8), hexc('f8ecc0'))
    lift = 7.6 + 1.4 * np.sin(p['phase'] * 6.28) + 4 * p['mouth'] + (2 if p['eyes'] == 'fierce' else 0); L = T @ rot('z', 1.5 * lift); hinge = q(-X, 2 * Y + .4, 0); g = lambda v: hinge + L @ np.array(v, float)
    c.hull(q(2, 2 * Y + .1, 0), slab(X - 1, .7, Z - 1, .1), 'void', R=T)                                                  # it is dark inside, and somebody looks out
    if p['eyes'] != 'shut':
        for s in (-1, 1): e = q(X - 1, 2 * Y + 2.6 + .2 * lift, 6.4 * s); c.blob(e, (1.6, 2.2 + .24 * lift, 4.4), 'white', R=T); eye(c, e + T @ np.array([1.6, 0, 0]), p['eyes'], 3, 4)
    c.hull(g((X, 2.4, 0)), slab(X + 1.6, 1.8, Z + 1.6, .6), 'crate', R=L)
    for z in (-13, 13): c.hull(g((X, 4.6, z)), slab(X + 1.8, .9, 2.4, .3), 'edge', R=L)
    for x in (6, 30): [c.mark(g((x, 6, z)), hexc('f8ecc0')) for z in (-13, 13)]
    c.tube([g((X - 14, 4.6, -2)), g((X - 8, 8, 0)), g((X - 2, 4.6, 2))], [.8], 'cork'); c.tube([g((9, 4.6, 5)), g((14, 9 - p['sway'], 6)), g((20, 5, 9))], [.8], 'cork')      # straw
    c.hull(q(X + .9, 13, 4), slab(.5, 5, 7.6, .1), 'paper', R=T)                                                          # "Taken by right, never opened."
    for y, l, k in ((15.4, 5.4, PEN), (13, 5.8, PEN), (10.6, 3, RED)): line(c, q(X + 1.7, y, 4 - l), q(X + 1.7, y, 4 + l), k)
    for x in (-9, -3): line(c, q(x, 9, Z + .6), q(x, 17, Z + .6), PEN); line(c, q(x - 2, 15, Z + .6), q(x, 17, Z + .6), PEN); line(c, q(x + 2, 15, Z + .6), q(x, 17, Z + .6), PEN)      # this side up
    if leak:
        for x, l in ((8, 9), (-10, 13)): c.tube([q(x, 12, Z + 1), q(x + .6, 12 - l, Z + 2)], [1.5, 2], 'wave')
        c.blob(np.array([6, .8, Z + 6]), (13, .9, 5), 'wave')
    near, _, _ = f.arm(1, (2, 26, 20), 11, 11, [2, 1.9], 'cork', bend=(-.4, -1, .5)); c.blob(near, 4, 'crate')
    D = rot('z', p['aimN']); b = lambda v: near + D @ np.array(v, float); tip = b((24, -5, 0))
    c.tube([b((-8, 3, 0)), b((-6, 0, 0)), b((17, 0, 0)), b((22, -1.4, 0)), tip], [1.8, 1.9, 1.9, 1.9, 1], 'steel'); c.tube([b((-2, 0, 0)), b((3, 0, 0))], [2.3], 'teal')
    if p['glow'] > 0:                                                                                                      # it wraps itself in air bubbles
        for i in range(14): a = i * 2.4; r = 24 + 7 * p['glow']; y = 24 + 24 * np.sin(i * 1.3); c.blob(np.array([r * np.cos(a), y, r * np.sin(a)]) + f.o, 3.2, 'tone' if i % 3 == 0 else 'ice')
    if p['sleep'] >= 0: sleepy(c, q(6, 38, 8), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames(): return moves(REST, reach=24, top=46, low=11, step=9, jump=8, heavy=.7, down=dict(handN=(18, 8, 22), handF=(22, 9, -18), aimN=0.))
