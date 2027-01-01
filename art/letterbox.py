"""Letterbox: nobody has written to it for years, so it takes everybody for the postman and hops along behind on its one leg."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 150, 130, 78, 12
REST = BASE | dict(handN=(18, 26, 19), handF=(17, 28, -17), aimN=30., lean=0)


def draw(p, size=SIZE, S=1.1):
    """big: the one that guards the third hut, under as much snow as fits on top of it."""
    big = p.get('big', 0.); f = Figure(p, size, S, yaw=46, pitch=10); c, at, T = f.c, f.at, f.T; hop = 2.4 * max(0, np.sin(p['phase'] * 6.283)); up = lambda v: at(np.array(v, float) + (0, hop, 0))
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    c.blob(np.array([2, 2 + hop * .6, 0]) + f.o * (1, 0, 1), (7, 3, 6), 'soot'); c.tube([np.array([0, 3 + hop * .6, 0]) + f.o * (1, 0, 1), up((0, 22, 0))], [2.8, 2.8], 'wood'); c.tube([up((-1, 10, 0)), up((-1, 13, 0))], [3.6], 'edge')
    far, _, _ = f.arm(-1, (0, 34 + hop, -13), 10, 10, [2, 1.8], 'soot'); c.blob(far, 3.4, 'cream')
    X, Y, Z = 11, 14, 13.5; q = lambda x, y, z: up((x, 36 + y, z))
    c.hull(q(0, 0, 0), slab(X, Y, Z, 1.2), 'post', R=T); c.tube([q(-X, Y - 1, 0), q(X, Y - 1, 0)], [Z - 1.2], 'post', new=False)                   # a box with a round roof
    for x in (-X + 1, X - 1): c.tube([q(x, Y - 1 + (Z - 1) * np.sin(a), (Z - 1) * np.cos(a)) for a in np.linspace(0, np.pi, 13)], [1.3], 'edge')
    for y in (-Y + 1, Y - 1): line(c, q(X + .6, y, -Z + 2), q(X + .6, y, Z - 2), -1)
    m = .55 + .3 * p['mouth'] + .08 * np.sin(p['phase'] * 6.283); G = T @ rot('z', -118 * m)                                                  # its flap hangs open, there is nothing in it
    c.hull(q(X + .2, -2.4, 0), slab(.6, 5.4, Z - 3, .3), 'void', R=T); g = q(X + 1, -7.4, 0); c.hull(g + G @ np.array([0, 5.4, 0]), slab(.8, 5.6, Z - 2.6, .3), 'post', R=G); c.hull(g + G @ np.array([.9, 8.6, 0]), slab(.6, 1, 4, .2), 'steel', R=G)
    if p['glow'] > 0 or p['mouth'] > .5: [c.hull(q(X + 8 + 7 * i, 1 + 5 * np.sin(i * 2), (-7, 6, 0)[i]), slab(4, .5, 3, .1), 'paper', R=T @ rot('z', 30 * i - 20)) for i in range(3)]
    for s in (-1, 1): e = q(X + .6, 9, 5.4 * s); c.blob(e, (1.6, 4.4, 3.8), 'white', R=T); eye(c, e + T @ np.array([1.8, -.4, 0]), p['eyes'], 3, 5); c.tube([e + T @ np.array([2, 5.4, -2.4 * s]), e + T @ np.array([1.6, 6.2 + (1.4 if p['eyes'] == 'open' else -2) , 3 * s])], [.9], 'soot')
    for y in (4, 0, -4): line(c, q(-6, y - 3, Z + .5), q(5 - (y == -4) * 5, y - 3, Z + .5), hexc('8c5418'))                                              # whom it belongs to
    k = 4 if p['eyes'] == 'fierce' else -30 + 10 * p['sway']; F = T @ rot('z', k); b = q(-5, 9, Z + 1.4); c.tube([b, b + F @ np.array([0, 13, 0])], [1.1], 'steel'); c.hull(b + F @ np.array([4, 11.4, 0]), slab(4, 2.6, .6, .2), 'aqua', R=F)   # the flag: there is post
    cap(c, lambda v: q(*v), T, -1, Y + 11, 0, (13, 8, 11), 5)
    if big: cap(c, lambda v: q(*v), T, -2, Y + 15, 0, (17, 12, 15), 8); cap(c, lambda v: q(*v), T, -4, Y + 23, 1, (11, 9, 9), 4); [c.tube([q(X + .6, Y + 6, z), q(X + .9, Y + 6 - l, z)], [2, .3], 'ice') for z, l in ((-11, 9), (11, 11))]
    for z, l in ((-7, 4), (2, 6), (8, 3)): c.tube([q(X + .6, Y + 7, z * .8), q(X + .8, Y + 7 - l, z * .8)], [1.5, .3], 'ice')
    near, _, _ = f.arm(1, (1, 34 + hop, 14), 10, 10, [2, 1.8], 'soot'); D = rot('z', p['aimN']); r = lambda *v: near + D @ np.array(v, float)
    c.hull(r(9, 0, 0), slab(9, 6, .8, .2), 'paper', R=D); line(c, r(1, 5, 1), r(9, -.5, 1), hexc('a89888')); line(c, r(17, 5, 1), r(9, -.5, 1), hexc('a89888')); c.hull(r(14.6, 3.2, 1), slab(1.6, 1.6, .4, .1), 'aqua', R=D); c.blob(near, 3.6, 'cream')     # a letter it has written to itself
    if p['sleep'] >= 0: sleepy(c, q(8, 28, 6), p['sleep'])
    return f.finish(MATS, near, r(18, 0, 0), far, ember=GLOW)


def frames(): return moves(REST, reach=24, top=46, low=18, step=11, jump=12, heavy=.8)
