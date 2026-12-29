"""Price Gun: it sticks a number on everybody and is ashamed of it at once. That is why its cheeks are pink after every hit."""
from nest import *

W, H, OX, OY = SIZE = (170, 128, 92, 12)
MATS = NEST
REST = BASE | dict(lean=0, tilt=0., pull=0., out=.35, blush=0., step=0.)


def label(c, o, D, k=1., n=2):
    """A price tag with its hole, and on it a number that nobody asked for."""
    q = lambda x, y, z=0.: o + D @ (np.array([x, y, z], float) * k); c.hull(q(-10, 0), slab(9 * k, 6.4 * k, .9 * k, .6), 'papern', R=D); c.hull(q(-20, 0), slab(3 * k, 4 * k, .8 * k, .6), 'papern', R=D, new=False)
    [c.mark(q(-20 + .8 * np.cos(a) * r, .8 * np.sin(a) * r, 1.4), hexc('6c4c3c'), 6) for a in np.arange(0, 6.2, .5) for r in (.5, 1.4)]
    for i in range(n): [c.mark(q(-14 + 7 * i + x, y, 1.6), hexc('34406c'), 6) for x, y in [(2.6 * np.cos(a), 3.4 * np.sin(a)) for a in np.arange(0, 6.3, .16)] ] if i else [c.mark(q(-14 + x, y, 1.6), hexc('34406c'), 6) for x, y in [(0, v) for v in np.arange(-3.4, 3.5, .4)] + [(-v, 3.4 - v) for v in np.arange(0, 2, .4)]]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['tilt']); o = g(4, 58); k = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float); st = p['step']
    for s in (-1, 1): leg(c, g(8 + 6 * s, 34, 3 * s), g(8 + 9 * s + 7 * st * s, 4 + 5 * max(0, st * s), 5 * s), 3, 'gunk', (7.4, 3.6, 5), 'gunk')
    c.tube([k(12, -4), k(20, -22), k(26, -34)], [9, 8.4, 8.6], 'gunk'); c.tube([k(-2, -10), k(-6, -20 + 3 * p['pull']), k(-1 + 6 * p['pull'], -30 + 2 * p['pull'])], [2.8, 2.4, 2], 'goldn'); [c.mark(k(14 + y * -.34 + x, -10 + y, 9.4), hexc('8494b8'), 6) for y in (-4, -8, -12, -16) for x in np.arange(0, 8, .5)]
    c.hull(k(0, 4), slab(30, 17, 12, 5), 'gunp', R=D); c.hull(k(-31, 2), slab(7, 9.6, 10, 2), 'gunk', R=D); c.hull(k(14, 23), slab(13, 4, 9, 2), 'gunk', R=D); c.hull(k(14, 26), disc(5, 12, 22), 'papern', R=D @ rot('y', 90)); c.hull(k(14, 26), disc(5.6, 4, 14), 'goldn', R=D @ rot('y', 90))
    if p['out'] > .05: label(c, k(-30 - 14 * p['out'], -1, 8), D @ rot('z', -4), .92 + .2 * p.get('big', 0.))
    h = lambda x, y: k(-6 + x, 5 + y, 12.4); look(c, h, p, 0, 2, 2.4, 6.4, .8); lips(c, h, p, 0, -6, 2.6, -.05 if p['eyes'] != 'glad' else .06)
    b = p['blush']; F = facing(c); [c.mark(h(12.6 * s + u, -2.6 + v), hexc('f07ca0' if b > .5 else 'f4a868'), 11) for s in (-1, 1) for u in np.arange(-3.4 - b, 3.5 + b, .5) for v in np.arange(-2.2 - b, 2.3 + b, .5) if np.hypot(u / (3.4 + b), v / (2.2 + b)) <= 1]
    if p['sleep'] >= 0: sleepy(c, k(0, 40, 6), p['sleep'])
    return f.finish(MATS, k(-38, 0, 8), k(-44, 0, 8), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(tilt=-12, pull=1., eyes='fierce', out=.1), dict(tilt=5, pull=0., pos=(-14, 0, 0), eyes='fierce', out=1.2, step=.8), dict(tilt=-26, pull=1., eyes='wide', out=.1, step=-.6), dict(tilt=8, pos=(-18, 0, 0), out=1.9, eyes='shut', mouth=.8, blush=1., step=1.), dict(tilt=-14, eyes='shut', squash=.92), (dict(tilt=-5, eyes='shut', blush=1.), dict(tilt=5, eyes='open', blush=1.)), dict(tilt=16, eyes='shut', squash=.8, blush=1.), lambda t: dict(step=.35 * s(t), tilt=2 * s(t), out=.35 + .1 * s(t)))
