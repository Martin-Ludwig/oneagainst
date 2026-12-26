"""Turnip: it has two owners, a label of each, and listens to neither."""
from evenfield import *

W, H, OX, OY = SIZE = (140, 116, 80, 12)
MATS = EVEN | {'root': (R('7c6890', 'b8a4bc', 'e8dce0', 'fffaf0', 'ffffff'), .2, .06), 'top': (R('30184c', '5c2c80', '9450b0', 'c88cdc', 'f0ccf8'), .35, .04)}
REST = BASE | dict(lean=0, big=0., la=(-22, 28), lb=(24, 30), leafy=0.)


def tag(c, a, T, mat, seed):
    """A label on a string. Both say the same: mine."""
    b = a + T @ np.array([0, -9., 2]); c.tube([a, b], [.5], 'trunk'); q = b + T @ np.array([0, -4.6, 0]); c.hull(q, slab(4.6, 4.6, .6, .6), mat, R=T); [c.mark(q + T @ np.array([x, y, 1.4]), INK, 4) for y in (-2, 0, 2) for x in range(-3, 3 if y > -2 else 1) if (x + y + seed) % 5]


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.04 + .16 * b); t = p['phase'] * 6.283; s = np.sin(t)
    for x, z in ((-9, 3), (8, 1), (0, -4)): hop = max(0, p['hop'] - abs(x) * .0); c.tube([g(x * .8, 12, z), g(x * 1.2, 6, z + 2), f.o + T @ np.array([x * 1.5, 1.6 + hop, z + 3.])], [4, 2.6, 2.2], 'root'); c.blob(f.o + T @ np.array([x * 1.5 - 1.6, 1.6 + hop, z + 4.]), (3.6, 1.7, 2.4), 'root', R=T)
    c.tube([g(0, 10), g(3, 4, 5), g(9, 2.4, 8), g(14, 4 + s, 8)], [5, 2, 1.2, .5], 'root')
    c.blob(g(0, 25), (19, 17, 17), 'root', R=T); c.blob(g(0, 31, -.4), (19.4, 12.6, 17.4), 'top', R=T); F = T
    for y, a0, a1 in ((14, -40, 10), (18, 15, 60), (11, -15, 25), (33, -70, -40), (36, 20, 55), (30, 50, 75)):                              # rings, as they grow in the ground
        r = 19 * np.sqrt(max(0, 1 - ((y - 25) / 17) ** 2)); [c.mark(g(r * np.sin(np.radians(a)), y, 17 / 19 * r * np.cos(np.radians(a))), -1.3, 2) for a in np.arange(a0, a1, 3)]
    [c.blob(g(x, y, z), 1.3, 'soil') for x, y, z in ((-12, 15, 10), (9, 12, 12), (13, 20, 12))]
    eyes(c, lambda x, y: g(x - 1, 25 + y, 17), 6, p['eyes']); m = p['mouth']; [c.mark(g(x - 1, 19 - (abs(x) < 2) - m * 2, 17), INK, 6) for x in range(-3, 4)]; m > .4 and [c.mark(g(x - 1, 18.6, 17), INK, 6) for x in range(-2, 3)]
    n = 7
    for i in range(n):                                                                                                                         # the leaves: a bush on the head, and two of them are arms
        u = i / (n - 1) * 2 - 1; a = np.radians(90 - u * (48 + 14 * p['leafy']) + 5 * s * (1 - abs(u)) + 10 * p['sway']); d = np.array([np.cos(a), np.sin(a), .16 * (-1) ** i]); L = 25 - 6 * abs(u); q = [g(3.4 * u, 41, 0) + T @ (d * L * k + np.array([5 * u * k * k, -5 * abs(u) * k * k, 0])) for k in (0, .4, .7, 1)]; c.tube(q, [1.8, 1.4, 1], 'mint' if i % 2 else 'grass')
        for k in (.5, .68, .84, 1): e = q[0] + (q[-1] - q[0]) * k; c.blob(e, (4.8 - 2 * abs(k - .75), 5.4, 2), ('box2', 'tea2')[i % 2], R=T @ rot('z', np.degrees(a) - 90), new=k == .5)
        for k in (.5, .7, .9): c.mark(q[0] + (q[-1] - q[0]) * k + T[:, 2] * 2, 1.6, 4)
    for x, e, m in ((-1, p['la'], 'tea2'), (1, p['lb'], 'tea2')):
        a_, b_ = g(16 * x, 30, 6), g(*e, 14); c.tube([a_, lerp(a_, b_, .5) + T[:, 1] * -2, b_], [1.6, 1.3], 'grass'); d = b_ - a_; d /= np.linalg.norm(d); c.blob(b_ + d * 4, (4.2, 7.4, 2.2), m, R=T @ rot('z', np.degrees(np.arctan2(T[:, 1] @ d, T[:, 0] @ d)) - 90)); [c.mark(b_ + d * k + T[:, 2] * 2.4, -1.4, 4) for k in range(-1, 10)]
    tag(c, g(-15, 37, 11), T, 'mintp', 0); tag(c, g(16, 36, 9), T, 'creamp', 2)
    if b:                                                                                                                                       # the oldest one: a beard of roots and all the labels of the owners before
        for i in range(9): x = (i - 4) * 2.7; c.tube([g(x, 15, 14), g(x * 1.2, 7 + abs(x) * .3, 17), g(x * 1.1 + np.sin(i + t), 1.5 + abs(x) * .6, 17)], [1.7, 1.2, .5], 'root')
        for s_ in (-1, 1): c.tube([g(4 * s_ - 1, 31, 15.6), g(10 * s_ - 1, 29.6, 14.6)], [1.8, 1], 'root')
        tag(c, g(-19, 31, 4), T, 'bloom', 1); tag(c, g(20, 29, 2), T, 'honey', 3)
    if p['sleep'] >= 0: sleepy(c, g(6, 52, 8), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(*p['la'], 14), g(*p['lb'], 14))


def frames(): return acts(REST, dict(pos=(-6, 0, 0), lean=-14, la=(4, 40), eyes='fierce', sway=-.6), dict(pos=(9, 2, 0), lean=16, la=(-34, 24), eyes='fierce', mouth=1., sway=1.), dict(pos=(-5, 8, 0), hop=8, lean=-18, squash=1.08, la=(-14, 48), lb=(14, 48), eyes='fierce', leafy=1.), dict(pos=(12, 0, 0), lean=26, squash=.86, la=(-34, 18), lb=(-12, 14), eyes='fierce', mouth=1.),
    dict(pos=(-8, 2, 0), lean=-16, la=(-26, 42), lb=(26, 42), eyes='shut', mouth=1., sway=-1.), (dict(la=(-14, 36), lb=(12, 36), eyes='glad', squash=1.05, hop=2), dict(la=(-7, 38), lb=(4, 38), eyes='glad', squash=1.06, hop=0)), dict(pos=(0, -9, 0), lean=9, squash=.9, la=(-24, 14), lb=(24, 14), eyes='shut', leafy=1.6), lambda t: dict(sway=.3 * np.sin(6.283 * t)))
