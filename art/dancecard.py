"""Dance Card: it is full, and on every line stands the same: maybe. Its pencil hangs on a string and is always sharp."""
from nest import *

W, H, OX, OY = SIZE = (156, 128, 88, 12)
MATS = NEST | {'pinkc': (R('8c5474', 'c888a4', 'f0bccc', 'fce4e8', 'ffffff'), .1, .04), 'penc': (R('1c4c58', '2c7c84', '5cb8b0', 'b0ecdc'), .3, .02), 'lead': (R('241c30', '4c4460', '8c84a0'), .4, .02)}
REST = BASE | dict(lean=0, open=.35, hand=(-24, 34), aim=150., step=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 12) + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): leg(c, k(8 * s, 4), g(9 * s + 8 * st * s, 3 + 5 * max(0, st * s), 5 * s), 2., 'pinkc', (6.6, 3, 4.6), 'inkn')
    # the back half opens like a door
    a = 24 + 90 * p['open']; B = D @ rot('y', -a); hg = k(18, 34); c.hull(hg + B @ np.array([-17, 0, -3]), slab(17, 32, 1.2, 1), 'papern', R=B); [c.hull(hg + B @ np.array([-17, 20 - 9 * i, -1.4]), slab(12, .8, .4), 'pinkc', R=B) for i in range(5)]
    c.hull(k(0, 34, 2), slab(18.6, 33, 1.6, 1.2), 'pinkc', R=D); c.hull(k(0, 34, 4), slab(15.6, 30, .6, .8), 'papern', R=D); F = D
    for i in range(4): y = 32 - 7 * i; [c.mark(k(x, y, 5), hexc('a898b8'), 8) for x in np.arange(-12, 12.1, .5)]; [c.mark(k(x, y + 2.6 + 1.1 * np.sin(x * 1.5 + i), 5), hexc('4c4478'), 9) for x in np.arange(-10, 4 + 2 * (i % 3), .4)]
    c.tube([k(18, 60, 3), k(24, 54, 5), k(25, 40, 6)], [1.1], 'goldn'); c.hull(k(25, 36, 6), drum(4, 1.8, 12, 3.4), 'goldn')
    # the pencil on its string
    e = g(*p['hand'], 12); A = T @ rot('z', p['aim']); ends(c, k(-15, 34, 3), e, 'pinkc', (3, 2.6, 2.4), 'creamw', 4.4); q = lambda x: e + A @ np.array([x, 0, 0]); c.tube([k(-16, 62, 3), lerp(k(-16, 62, 3), q(-16), .5) + (0, -13, 4), q(-16)], [.8], 'goldn'); c.tube([q(-16), q(24)], [2.8], 'penc'); c.tube([q(24), q(33)], [2.8, .8], 'papern'); c.tube([q(31), q(35)], [1.2, .4], 'lead'); c.blob(q(-17), 3, 'goldn'); c.blob(e + (0, 0, 3), (4.4, 4, 3.4), 'creamw')
    ends(c, k(16, 32, 3), k(27, 22, 8), 'pinkc', (3, 2.6, 2.4), 'creamw', 4.2, (4, -3, 2))
    h = lambda x, y: k(-1 + x, 52 + y, 5.4); look(c, h, p, 0, 0, 2.3, 7., .3); lips(c, h, p, 0, -7, 3., -.02); [c.blob(h(12 * s, -4), (2.4, 1.6, .8), 'blush') for s in (-1, 1)]
    if p['sleep'] >= 0: sleepy(c, k(12, 70, 4), p['sleep'])
    return f.finish(MATS, q(34), q(0), h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(hand=(-8, 44), aim=168, eyes='fierce', lean=-7, pos=(6, 0, 0)), dict(hand=(-36, 36), aim=184, eyes='fierce', lean=9, pos=(-14, 0, 0), step=1.), dict(hand=(-14, 72), aim=112, eyes='fierce', open=.8, lean=-7), dict(hand=(-38, 24), aim=208, eyes='fierce', open=0., mouth=1., lean=15, pos=(-20, 0, 0), step=1.), dict(hand=(-22, 20), aim=226, eyes='shut', lean=-10, open=.9), (dict(open=0., eyes='shut', hand=(-20, 50), aim=110), dict(open=1., eyes='glad', hand=(-28, 50), aim=130, mouth=.6)), dict(hand=(-26, 12), aim=196, eyes='shut', squash=.86, lean=10), lambda t: dict(lean=1.6 * s(t), open=.35 + .06 * s(t), aim=150 + 4 * s(t)))
