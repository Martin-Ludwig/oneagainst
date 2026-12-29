"""Warden Wicket: an old garden gate with a peaked cap and a bunch of keys. It has never opened, and it is proud of that."""
from nest import *

W, H, OX, OY = SIZE = (220, 190, 116, 12)
MATS = NEST | {'gatew': (R('4c5c60', '84989c', 'bcccc8', 'e8f0e4', 'ffffff'), .08, .07), 'postw': (R('3c2834', '64443c', '946850', 'c4987c'), .06, .08), 'hinge_': (R('24243c', '484c68', '7c84a0', 'bcc4d8'), .6, .04), 'capw': (R('142044', '243c70', '3c64a0', '7ca0d0'), .15, .03), 'mossw': (R('2c5438', '4c8450', '84b468', 'c4dc90'), .05, .10)}
REST = BASE | dict(lean=0, open=0., la=(-52, 62), ra=(56, 44), step=0., tap=0., tilt=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): b = g(36 * s + 7 * st * s, 4 + 5 * max(0, st * s), 4); c.blob(b + T @ np.array([-3, 0, 2]), (11, 4.4, 8), 'inkn'); c.hull(k(36 * s, 54), slab(6.4, 46, 6.4, 1), 'postw', R=D); c.hull(k(36 * s, 102), slab(8.4, 2.4, 8.4, 1), 'postw', R=D); c.blob(k(36 * s, 109), 6.4, 'postw'); c.blob(k(36 * s - 2, 101, 7), (6, 3.4, 3), 'mossw')
    # the leaf of the gate: it hangs on the right post
    a = 78 * p['open']; B = D @ rot('y', a); hg = k(30, 0, 0); q = lambda x, y, z=0.: hg + B @ np.array([x - 30, 0, z], float) + D @ np.array([0, y * p['squash'], 0])
    for i, x in enumerate(np.linspace(-23, 23, 6)): t = 82 + 12 * (1 - (x / 24) ** 2); c.hull(q(x, 14 + t / 2, 0), slab(3.7, t / 2, 1.6, .6), 'gatew', R=B); c.hull(q(x, 14 + t, 0), [((-.8, .6, 0), 1.8), ((.8, .6, 0), 1.8), ((0, -1, 0), 1), ((0, 0, 1), 1.6), ((0, 0, -1), 1.6)], 'gatew', R=B)
    for y in (26, 80): c.hull(q(0, y, 2.6), slab(27, 3.6, 1.4, .6), 'gatew', R=B); c.hull(q(23, y, 4.4), slab(8, 1.8, .8, .4), 'hinge_', R=B); [c.blob(q(x, y, 5.2), 1.3, 'hinge_') for x in (18, 27)]
    c.hull(q(-20, 50, 3), slab(5, 7, 1.6, 1), 'hinge_', R=B); c.blob(q(-20, 52, 5), 1.8, 'inkn')
    # a face between the two bars, a cap above it
    h = lambda x, y: q(-1 + x, 60 + y, 3.4); look(c, h, p, 0, 2, 3., 8.4, .3)
    for s in (-1, 1): c.tube([h(0, -7) + B @ np.array([0, 0, 2]), h(8 * s, -9) + B @ np.array([0, 0, 2]), h(15 * s, -5) + B @ np.array([0, 0, 1])], [3.6, 3, 1], 'flannel')
    lips(c, h, p, 0, -14, 3., 0)
    N = B @ rot('z', p['tilt']); o = q(0, 104, 1); v = lambda x, y, z=0.: o + N @ np.array([x, y, z], float); c.hull(v(0, 4), drum(5, 17, 22), 'capw', R=N); c.hull(v(0, 13), drum(4.6, 23, 24, 17), 'capw', R=N); c.hull(v(0, 17.6), drum(1.2, 23.4, 24), 'capw', R=N); c.hull(v(-2, 1, 12), slab(15, 1.6, 10, 5), 'inkn', R=N @ rot('x', 18)); c.hull(v(0, 1.6), drum(1.4, 17.8, 24), 'goldn', R=N); c.blob(v(0, 12, 21), (5, 5, 2), 'goldn')
    # arms from the posts: the left one with the bunch of keys
    e = g(*p['la'], 16); ends(c, k(-40, 70, 5), e, 'postw', (5, 4, 3.6), 'papern', 6); R0 = e + T @ np.array([-3, -6, 4]); c.tube([R0 + T @ np.array([10 * np.cos(w), -8 + 10 * np.sin(w), 0]) for w in np.linspace(0, 6.283, 18)], [1.6], 'goldn')
    for i, w in enumerate((-2.5, -1.9, -1.3, -.7)): u = R0 + T @ np.array([10 * np.cos(w), -8 + 10 * np.sin(w), 2]); d = T @ np.array([np.cos(w) * .5 + p['tap'] * .5, -1, 0]); d = d / np.linalg.norm(d); c.tube([u, u + d * 17], [1.8], ('silvern', 'golds')[i % 2]); c.hull(u + d * 15, slab(3.6, 2, 1.2), ('silvern', 'golds')[i % 2], R=T)
    e2 = g(*p['ra'], 14); ends(c, k(40, 70, 5), e2, 'postw', (5, 4, 3.6), 'papern', 6)
    if p['sleep'] >= 0: sleepy(c, v(24, 26, 4), p['sleep'])
    return f.finish(MATS, R0, e2, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-30, 92), lean=-6, eyes='fierce', pos=(8, 0, 0)), dict(la=(-78, 60), lean=8, eyes='fierce', pos=(-18, 0, 0), step=1., tap=-.8), dict(la=(-60, 110), ra=(62, 108), lean=-6, eyes='fierce', mouth=.7, tilt=-6), dict(la=(-80, 52), ra=(34, 28), lean=13, eyes='shut', mouth=1.2, pos=(-28, 0, 0), step=1., tilt=8), dict(lean=-9, eyes='shut', tilt=-14, open=.12), (dict(la=(-20, 60), eyes='shut'), dict(la=(-26, 66), eyes='glad')), dict(open=.9, eyes='shut', la=(-52, 30), ra=(56, 24), tilt=-12), lambda t: dict(tap=.35 * s(t), lean=.8 * s(t)))
    F['opens'] = [REST | dict(open=q, eyes=e) for q, e in ((.4, 'wide'), (.8, 'wide'), (.92, 'glad'))]; F['stands'] = [REST | dict(open=.84, eyes='open', nod=4)]; return F
