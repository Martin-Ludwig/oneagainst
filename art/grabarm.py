"""The Long Arm: a claw of brass that reaches down from the crown of the tree, politely and very far. Eleven rings sit on its talons, and none of them is its own. In the wrist sits the dial of a scale: that is how it looks at things.

reach: how far it comes down. grip: how far it is closed. chain: a piece of the anchor chain between its talons. jolt: it stands still and shakes."""
from nest import *

W, H, OX, OY = SIZE = (290, 270, 140, 14)
MATS = NEST
REST = BASE | dict(lean=0, tilt=0., reach=0., grip=.25, side=0., needle=.3, chain=0., slack=0., lie=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-6); ly = p['lie']; q0 = g(-6 + p['side'], 104 - 26 * p['reach'] - 52 * ly, 4); D = T @ rot('z', p['tilt'] + 52 * ly); k = lambda x, y, z=0.: q0 + D @ np.array([x, y, z], float); F = facing(c)
    # two long pieces and a joint, out of the upper right corner
    j = lerp(k(0, 24), g(120, 262, -14), .46) + T @ np.array([26, -4 - 10 * p['reach'], 0]); e = g(128, 274, -20)
    for a, b, r in ((k(0, 22), j, (9, 7.6, 9)), (j, e, (10, 9, 12))):
        c.tube([a, lerp(a, b, .5), b], list(r), 'goldn'); d = (b - a) / np.linalg.norm(b - a); n = np.linalg.norm(b - a); u = np.cross(d, F[:, 2]); [c.tube([a + d * t - u * 8, a + d * t + u * 8], [2.2], 'golds') for t in np.arange(14, n - 10, 15)]
    c.hull(j + F @ np.array([0, 0, 7]), disc(6, 13, 22), 'golds', R=F @ rot('y', 90)); c.hull(j + F @ np.array([0, 0, 13]), disc(2, 6, 14), 'goldn', R=F @ rot('y', 90))
    # the wrist, with a cuff of lace, for one is somebody, and the dial
    c.hull(k(0, 27), drum(5, 18, 26, 13), 'heronk', R=D); [c.blob(k(18.6 * np.sin(a), 22, 18.6 * np.cos(a)), (4.6, 3.6, 4.6), 'creamw', new=a == 0) for a in np.arange(0, 6.28, .52)]
    c.hull(k(0, 6), drum(15, 21, 24, 15), 'goldn', R=D); c.hull(k(0, 6, 19), disc(3, 15.6, 28), 'golds', R=F @ rot('y', 90)); c.hull(k(0, 6, 20.6), disc(3, 13, 28), 'papern', R=F @ rot('y', 90)); o = k(0, 6, 20.6) + F @ np.array([0, 0, 3.6]); m = lambda x, y, col, z=9: c.mark(o + F @ np.array([x, y, 0.]), col, z)
    [m(r_ * np.sin(a), r_ * np.cos(a), INK) for a in np.linspace(-2, 2, 9) for r_ in np.arange(9, 12, .4)]; a = -2 + 4 * p['needle']; [m(r_ * np.sin(a) + v, r_ * np.cos(a), hexc('b0587c'), 11) for r_ in np.arange(-3, 9.4, .4) for v in (-.4, 0, .4)]; [m(x, y, INK, 12) for x in np.arange(-2, 2.1, .4) for y in np.arange(-2, 2.1, .4) if np.hypot(x, y) < 2]
    # three talons in front and one behind. Two joints each, and rings on them: three, three, three, two
    gp = p['grip']; tips = []; N = 0
    for i, (x, z, n) in enumerate(((13, -13, 2), (-24, 4, 3), (0, 16, 3), (24, 4, 3))):
        s = np.sign(x) if i else .6; op = 1 - gp; r0 = k(x * .56, -8, z * .7); r1 = k(x * .9 + s * 20 * op, -30, z * 1.1 + 8 * op); r2 = k(x * .8 + s * 25 * op, -56 + 6 * op, z + 6 * op); r3 = k(x * .22 + s * 23 * op, -76 + 9 * op, z * .5 + 4 * op); P = bezier([r0, r1, r1, r2], 12); m_ = 'golds' if i == 0 else 'goldn'
        c.tube(P, [8, 7.6, 6.6], m_); c.tube(bezier([r2, lerp(r2, r3, .5) + D @ np.array([s * 3, 0, 0]), r3], 8), [6.4, 4.6, .9], 'heronk'); tips.append(r3)
        for v in range(n): w = P[3 + 3 * v]; d = P[4 + 3 * v] - w; c.tube([w, w + d * .36], [8.8], ('silvern', 'mintc', 'goldn')[(i + v) % 3] if m_ != 'x' else m_); c.hull(w + d * .18 + c.toward(1) * 1 + F @ np.array([0, 0, 9]), slab(3.4, 3.4, 2.4, 1.6), ('gem', 'berryc', 'mintc', 'gunp')[(i * 2 + v) % 4], R=F @ rot('z', 45)); N += 1
    assert N == 11, N
    if p['chain']:                                              # a piece of the anchor chain, from the left through its grip
        a, b = g(-118, 58 - 20 * p['slack'], 14), k(0, -52, 12); n = 9
        for i in range(n): t = (i + .5) / n; w = lerp(a, b, t) + T @ np.array([0, -26 * p['slack'] * 4 * t * (1 - t), 0]); R_ = T @ rot('z', np.degrees(np.arctan2(b[1] - a[1], b[0] - a[0]))) @ rot('x', 80 * (i % 2)); c.tube([w + R_ @ np.array([9 * np.cos(v), 5 * np.sin(v), 0]) for v in np.linspace(0, 6.283, 17)], [1.9], 'silvern')
    if p['sleep'] >= 0: sleepy(c, k(24, 34, 4), p['sleep'])
    return f.finish(MATS, tips[1], tips[2], o)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(reach=-.5, side=16, tilt=8, grip=0., needle=.6), dict(reach=.6, side=-26, tilt=-22, grip=.5, needle=.9), dict(reach=-.9, side=6, grip=-.25, needle=1.), dict(reach=1.25, side=-20, grip=1., needle=.05), dict(tilt=16, side=18, grip=.0, needle=1.15), (dict(grip=.9, needle=.5), dict(grip=.3, needle=.5)), dict(lie=1., grip=.1, needle=-.05), lambda t: dict(side=3 * s(t), tilt=2.4 * s(t), needle=.3 + .06 * s(t)))
    F['holds'] = [REST | dict(chain=1., grip=.8, side=2 * (i % 2), needle=.85 + .04 * (i % 2)) for i in range(4)]; F['jolt'] = [REST | dict(chain=1., grip=.8, reach=.35, side=(-5, 5, -3, 3)[i], tilt=(-3, 3, -2, 2)[i], needle=(1.1, .6, 1., .8)[i], slack=.4 * (i % 2)) for i in range(4)]
    F['lifts'] = [REST | dict(reach=-.6, grip=.9), REST | dict(reach=-1., grip=.9, needle=1.)]; return F
