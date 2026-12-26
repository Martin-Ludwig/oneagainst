"""Rolling Ladder: cannot stand still, and has an express parcel for somebody who is always one aisle further."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 176, 150, 92, 12
REST = BASE | dict(handN=(20, 32, 21), handF=(22, 36, -20), aimN=12., lean=10, footN=(9, 0, 11), footF=(9, 0, -11))


def draw(p):
    f = Figure(p, SIZE, 1.08, yaw=54, pitch=9); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.28; roll_ = 2.2 * np.sin(t) if p['sleep'] < 0 else 0
    air = f.o[1] > 1; g = lambda x, z: np.array([f.o[0] + x + roll_, max(f.o[1], 0) + 4.6, z])
    top = lambda y, z: at((0, y, z)); far, _, _ = f.arm(-1, (0, 57, -11), 15, 15, [2.2, 2], 'edge')
    wheel = lambda x, z: (c.hull(g(x, z), disc(1.7, 5, 14), 'plum', R=rot('y', 90)), c.hull(g(x, z) + (0, 0, 1.6 * np.sign(z)), disc(.8, 2.2, 10), 'brass', R=rot('y', 90)), [c.mark(g(x, z) + (3.6 * np.cos(a + t * 2), 3.6 * np.sin(a + t * 2), 2.2), hexc('e0c0d0')) for a in (0, 2.1, 4.2)])
    for z in (-15, 15): c.tube([g(-19, z), top(60, z * .72)], [2, 1.9], 'edge'); wheel(-19, z)                          # the back legs, one step behind
    c.tube([lerp(g(-19, -15), top(60, -9), .3), lerp(g(-19, 15), top(60, 9), .3)], [1.4], 'edge')
    for z in (-15, 15): c.tube([g(11, z), top(72, z * .76)], [2.6, 2.4], 'crate'); wheel(11, z)
    n = 7
    for i in range(n):                                                                                                     # rungs worn down in the middle
        u = (i + .8) / n; a, b = lerp(g(11, -15), top(72, -9.9), u), lerp(g(11, 15), top(72, 9.9), u)
        if i in (5,): continue
        c.tube([a, lerp(a, b, .5) - (0, .5, 0), b], [1.9, 1.5, 1.9], 'edge' if i != 2 else 'teal'); [c.mark(v + (1.6, 0, 2), hexc('fff0c0')) for v in (a, b)]
    u = lerp(g(11, 0), top(72, 0), .34); c.tube([u + (1, 3, -3), u + (3, -1, -2.4), u + (2.6, -5, -1)], [1.2], 'teal')     # a bandage for the third rung, tied in a bow
    c.hull(top(63, 0) + T @ np.array([1.6, 0, 0]), slab(3, 10, 15.4, 1.4), 'crate', R=T)                                 # the board with the number is its face
    fr = lambda y, z: top(63 + y, z) + T @ np.array([5, 0, 0])
    for z in (-13.6, 13.6): [c.mark(fr(y, z), hexc('fff0c0')) for y in (-7.8, 7.8)]
    for s in (-1, 1):
        c.blob(fr(1.6, 6 * s), (1.6, 5.6, 5), 'white', R=T); eye(c, fr(1.6, 6 * s) + T @ np.array([1.6, 0, 0]), p['eyes'], 4, 6)
        if p['eyes'] != 'shut': c.tube([fr(6.4 + 1.6 * (p['eyes'] != 'fierce'), 3 * s), fr(7.4, 8.8 * s)], [1], 'soot')
    c.blob(fr(-6, 0), (1, 1 + 2 * p['mouth'], 3.4), 'soot', R=T)
    c.hull(top(73.4, 0), slab(6, 1.4, 14, .5), 'edge', R=T)                                                               # on the top step lies its cap
    b = top(75, 0); c.hull(b, drum(1.6, 8.4, 16), 'navy', R=T); c.hull(b + T @ np.array([-1, 4.4, 0]), drum(3, 8, 16, 9.4), 'navy', R=T); c.hull(b + T @ np.array([8, .2, 0]), slab(5, .9, 6, .5), 'soot', R=T); c.blob(b + T @ np.array([9, 4.4, 0]), (1, 2, 2), 'brass')
    bell = top(56, 15); c.blob(bell, (3.6, 3.2, 3.6), 'brass'); c.blob(bell + (0, 3.4, 0), 1.1, 'steel')
    near, _, _ = f.arm(1, (0, 57, 12), 15, 15, [2.3, 2.1], 'edge'); c.blob(near, 4, 'crate'); c.blob(far, 3.6, 'crate')
    tip = opener(c, near, p['aimN'], 25)
    K = T @ rot('z', 10); h = far + (4, 1, 0); c.hull(h, slab(9, 6, 7, .5), 'brown', R=K); c.hull(h, slab(9.3, 1.3, 7.3, .2), 'plum', R=K); c.hull(h, slab(1.3, 6.3, 7.3, .2), 'plum', R=K); label(c, h + K @ np.array([9.4, 3, 2]), K, 3, 1.8, 1)
    if p['glow'] > 0:
        for i in range(7): y = 14 + 11 * i; x = -20 - 5 * (i % 3); c.tube([f.o + (x, y, 10 - 5 * (i % 4)), f.o + (x - 14 * p['glow'], y, 10 - 5 * (i % 4))], [1.3, .5], 'tone')
    if p['sleep'] >= 0: sleepy(c, top(84, 6), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames(): return moves(REST, reach=34, top=80, low=18, step=16, jump=5, heavy=1., down=dict(handN=(24, 12, 16), handF=(26, 14, -12), aimN=-20.))
