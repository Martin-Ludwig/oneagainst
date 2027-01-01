"""Glimmer: a glow-worm that takes itself for a gem. It has had itself cut and set, and only the wings are still too small for that."""
from cavern import *

MATS = CAVE | {'gem': (R('6c4414', 'c0841c', 'f8cc40', 'fff09c', 'ffffff'), .9, .1), 'facet': (R('8c5818', 'e0a42c', 'ffe068', 'fffcc8'), .9, .16), 'glowing': (R('f8d048', 'fff098', 'ffffe0'), 'glow'), 'bug': (R('2c2040', '54406c', '88709c', 'c0a8cc'), .3, .05), 'wing': (R('7cb4c4', 'b8e4e8', 'ecffff', 'ffffff'), .3, .2), 'velvet': (R('3c1c50', '6c3c84', 'a06cb4', 'd8a8e4'), .1, .05)}
SIZE = W, H, OX, OY = 150, 134, 80, 12
REST = BASE | dict(handN=(15, 26, 11), handF=(16, 31, -10), aimN=20., lean=4, pos=(0, 3, 0), flap=0., proud=0.)


def cut(r, y, n=8):
    """Planes of a brilliant: a flat table, a crown, a point below."""
    out = [((0, 1, 0), y * .52)]
    for i in range(n): a = i * 6.283 / n + .39; ca, sa = np.cos(a), np.sin(a); out += [((ca, 0, sa), r), ((ca * .64, .77, sa * .64), (r * .64 + y * .20 * .77)), ((ca * .74, -.67, sa * .74), r * .74 + .06 * y)]
    return out


def draw(p):
    f = Figure(p, SIZE, 1.22); c, at = f.c, f.at; t = p['phase'] * 6.283; F = f.T @ rot('y', -24 + p['turn']); o = at((0, 32, 0)); h = lambda *v: o + F @ np.array(v, float)
    c.sunk = True                                            # its eyes lie deep in the head and are painted over it
    for s in (-1, 1):                                                                              # wings that are far too small
        a = p['flap'] + 22 * np.sin(2 * t + s); K = F @ rot('x', s * (52 + a)) @ rot('z', 34); [c.blob(h(-11, 9, 9 * s) + K @ np.array([0, 7 * k, 0]), (3.4 * k, 7.6 * k, .7), 'wing', R=K @ rot('z', d)) for k, d in ((1, 0), (.7, 34))]
    f_, _, _ = f.arm(-1, (4, 30, -12), 8, 8, [1.4, 1.2], 'bug'); far = f_; c.blob(far, 2.4, 'cream')
    for s in (-1, 1): c.tube([at((2, 19, 4 * s)), at((3 + s, 12, 5 * s)), at((6 + s, 9.4 + np.sin(t + s), 5 * s))], [1.4, 1.2, 1.5], 'bug')
    c.hull(o, cut(17, 26), 'gem', R=F); c.hull(h(0, 9, 0), cut(10.6, 11), 'facet', R=F)
    for i in range(8):                                                                             # the edges of the cut
        a, b = i * .785, i * .785 + .785; q = lambda a, r, y: h(r * np.cos(a), y, r * np.sin(a)); line(c, q(a, 17.6, 2.6), q(b, 17.6, 2.6), 1); line(c, q(a, 17.4, -3), q(a, 5, -16), 1)
    c.blob(h(-1, -15, 0), (5, 4, 5), 'glowing', R=F); ring(c, h(0, -10.5, 0), F @ np.array([1, 0, 0]), F @ np.array([0, 0, 1]), 9.6, 1.4, 'brass'); [c.tube([h(9.6 * np.cos(a), -10.5, 9.6 * np.sin(a)), h(14.6 * np.cos(a), -4, 14.6 * np.sin(a)), h(17 * np.cos(a), .6, 17 * np.sin(a))], [1.5, 1.2, 1.7], 'brass', new=True) for a in (.8, 2.36, 3.93, 5.5)]      # set like a ring
    X = 17.8
    for s in (-1, 1): c.blob(h(X - 1.6, 1.8, 5.4 * s), (1.6, 4, 3.6), 'cream', R=F); eye(c, h(X + .4, 1.4, 5.4 * s), p['eyes'], 3, 5); c.tube([h(4, 14, 3 * s), h(7, 21, 6 * s), h(12, 24 + np.sin(t + s), 8 * s)], [1, .8], 'bug'); c.blob(h(12.4, 24.4 + np.sin(t + s), 8.2 * s), 2.2, 'glowing')
    c.dot(h(X + .6, -4.6, 0), 5, 1 + int(3 * p['mouth']), (108, 56, 28)); c.dot(h(X + .6, -4.6, 0), 1, 1, (108, 56, 28), dx=3, dy=-1)
    near, _, _ = f.arm(1, (1, 30, 13), 8, 8, [1.4, 1.2], 'bug'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.tube([g(0, 0, 0), g(8, 0, 0)], [1.1], 'brass'); ring(c, g(12.4, 0, 0), D @ np.array([1, 0, 0]), D @ np.array([0, 1, 0]), 4.4, 1.1, 'brass'); c.blob(g(12.4, 0, 0), (3.8, 3.8, .7), 'ice', R=D); c.blob(near, 2.6, 'cream')                    # a magnifying glass, to look at itself
    for i in range(3 + int(5 * p['glow'])): a = i * 2.1 + t * .3; m = h(23 * np.cos(a), 4 + 15 * np.sin(a * 1.7), 20 * np.sin(a)); w = 2.6 + 1.6 * p['glow']; c.tube([m - (0, w, 0), m + (0, w, 0)], [.2, .8, .2], 'glowing'); c.tube([m - F @ np.array([0, 0, w]), m + F @ np.array([0, 0, w])], [.2, .8, .2], 'glowing')
    if p['sleep'] >= 0: sleepy(c, h(8, 20, 8), p['sleep'])
    return f.finish(MATS, near, g(16, 0, 0), far, ember=hexc('ffd870'))


def frames(): return moves(REST, reach=24, top=46, low=18, step=12, jump=12, heavy=.9, sink=6, idle=lambda t: dict(pos=(0, 3 + 2 * np.sin(6.283 * t), 0)))
