"""Tumbler: a beetle who rolls a ball of locks before her, backwards, because then she sees where she has been.

n: how many locks hang on the ball (0 to 5). ball=False, bag=True: as she travels with the others later."""
from nest import *

W, H, OX, OY = SIZE = (222, 150, 116, 12)
MATS = NEST | {'shelt': (R('102c44', '1c5470', '3c8ca0', '84ccc8', 'e4fcf0'), 1.1, .03), 'belly_': (R('3c2838', '64444c', '94685c', 'c49878'), .1, .05), 'orbt': (R('3c2c34', '64504c', '94785c', 'c4a47c', 'ecd8ac'), .15, .10), 'coatt': (R('1c2c3c', '2c4458', '44647c', '6c94a8'), .1, .03), 'coatu': (R('24384c', '3c5870', '5c8098', '90b8c8'), .15, .05), 'scarft': (R('8c5c14', 'd09c28', 'f8d050', 'fff0a0'), .08, .05), 'lensn': (R('3c6c94', '84bcd8', 'd4f0fc', 'ffffff'), 1.4, -.05)}
REST = BASE | dict(lean=0, n=0, roll=0., step=0., la=(8, 60), ra=(54, 44), ball=True, bag=False, feel=0., push=0.)


def lock_(c, o, R_, m, r=8.):
    """A padlock."""
    q = lambda x, y, z=0.: o + R_ @ np.array([x, y, z], float); c.tube([q(-.5 * r, .3 * r), q(-.5 * r, 1.1 * r), q(0, 1.5 * r), q(.5 * r, 1.1 * r), q(.5 * r, .3 * r)], [.17 * r], 'silvern'); c.hull(q(0, -.2 * r), slab(.8 * r, .7 * r, .4 * r, .2 * r), m, R=R_); [c.mark(q(x, y - .1 * r, .46 * r), INK, 12) for x in np.arange(-1.4, 1.5, .4) for y in np.arange(-3, 1.7, .4) if np.hypot(x, y) < 1.5 or abs(x) < .6]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); st = p['step']; x0 = 26 if p['ball'] else 0; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(x0, 0) + D @ np.array([x, y * p['squash'], z], float)
    if p['ball']:
        o = g(-34 - 8 * p['push'], 37 + 9 * max(0., st)); Q = T @ rot('z', p['roll']); c.blob(o, (35, 35, 33), 'orbt', R=Q); [c.tube([o + Q @ np.array([35.4 * np.cos(a) * np.cos(b), 35.4 * np.sin(a) * np.cos(b), 33.4 * np.sin(b)]) for a in np.linspace(0, 6.283, 30)], [1.3], 'postk') for b in (.25, .95)]
        for i, (a, b, m) in enumerate(((2.6, .62, 'goldn'), (1.35, .70, 'plum'), (3.9, .60, 'teal' if 'teal' in MATS else 'gem'), (.1, .75, 'silvern'), (5.1, .72, 'golds'))[:int(p['n'])]): lock_(c, o + Q @ (38 * np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)])), T @ rot('z', (-16, 12, 24, -10, 6)[i]), m, 9.4)
    # legs: two on the ground, two against the ball
    for s in (-1, 1): b = g(x0 + 6 + 8 * s + 7 * st * s, 3 + 4 * max(0, st * s), 7 * s); c.tube([k(4, 22, 6 * s), k(10 + 4 * s, 13, 9 * s), b], [3.6, 3, 2.4], 'shelt'); c.blob(b + T @ np.array([-3, 0, 1]), (6.6, 3, 4.6), 'inkn')
    if p['ball']:
        for z, y in ((12, 30), (-8, 36)): c.tube([k(-6, y - 2, z * .5), k(-18, y + 9, z), g(-4 - 8 * p['push'], y + 4, z)], [3.2, 2.8, 2.2], 'shelt')
    c.blob(k(4, 40, 0), (19, 25, 17), 'belly_', R=D @ rot('z', -8)); [c.tube([k(4 + 18 * np.cos(a), y, 17 * np.sin(a)) for a in np.linspace(.4, 2.6, 9)], [1.], 'inkn') for y in (32, 40, 48)]
    for s in (-1, 1): c.blob(k(13, 42, 8 * s), (17, 26, 11), 'shelt', R=D @ rot('z', -10))
    if p.get('cloak'): [c.tube([k(4 + 12 * np.sin(a), 60, 11 * np.cos(a)), k(6 + 23 * np.sin(a), 38, 21 * np.cos(a)), k(6 + 26 * np.sin(a), 15, 23 * np.cos(a))], [3.6, 3.8, 3.4], 'coatt' if int(a * 7 + 20) % 3 else 'coatu', new=False) for a in np.linspace(.35, 5.2, 36)]
    c.tube([k(-6, 60, 8), k(0, 58, 14), k(9, 60, 10)], [4.4], 'scarft'); c.tube([k(2, 58, 14), k(-2, 48, 18)], [3.6, 2.6], 'scarft')
    n = D @ rot('z', p['nod']); h0 = k(-1, 75, 2); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (17, 15, 15), 'shelt', R=n)
    for s in (-1, 1): w = p['feel']; P = bezier([v(-4 + 6 * s, 12, 2), v(-8 + 12 * s, 34, 2), v(-24 + 24 * s - 6 * w, 38 + 6 * s * w, 4)], 9); c.tube(P, [1.6, 1.2], 'inkn'); [c.tube([P[-1], P[-1] + T @ np.array([-7, d, 0])], [1.6, 1], 'scarft') for d in (4, 0, -4)]
    [c.tube([v(-8, 13 - .4 * i, 9 + i), v(8, 14 - .4 * i, 9 + i)], [1.6], 'postk') for i in (0, 2)]; [c.hull(v(6.4 * s, 13, 13), drum(1.6, 5, 16), 'goldn', R=n @ rot('x', 70)) for s in (-1, 1)]; [c.blob(v(6.4 * s, 13.4, 14.6), (3.6, 3.4, 1.6), 'lensn') for s in (-1, 1)]
    h = lambda x, y: v(-4 + x, -1 + y, 14.6 - .03 * x * x); look(c, h, p, 0, 1, 2.5, 6.4, 0); lips(c, h, p, 0, -6, 3.6, .07); [c.blob(h(11 * s, -4), (2.6, 1.8, 1.4), 'blush') for s in (-1, 1)]
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 16 if s < 0 else 12); ends(c, k(9 * s + 2, 54, 8), b, 'shelt', (3.4, 3, 2.6), 'papern', 4.6); H_.append(b)
    b = H_[1 if p['bag'] else 0]
    if p['bag']: c.hull(b + T @ np.array([1, -13, 2]), slab(13, 7.6, 5, 2), 'orbt', R=T); c.tube([b + T @ np.array([-6, -6, 2]), b + T @ np.array([0, 1, 2]), b + T @ np.array([7, -6, 2])], [1.4], 'postk'); [c.tube([b + T @ np.array([x, -6, 2]), b + T @ np.array([x + d, 5, 2])], [1.4], 'silvern') for x, d in ((-8, -3), (10, 4))]; lock_(c, b + T @ np.array([1, -12, 8]), T, 'goldn', 4)
    else: c.tube([b, b + T @ np.array([-5, 9, 2]), b + T @ np.array([-3, 13, 2]), b + T @ np.array([1, 11, 2])], [1.2], 'silvern')
    if p['sleep'] >= 0: sleepy(c, v(14, 18, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


MATS |= {'postk': (R('241824', '4c3440', '7c5c5c', 'b0908c'), .2, .03)}


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(push=-.6, roll=-12, lean=-6, eyes='fierce', pos=(8, 0, 0), la=(18, 74)), dict(push=1.4, roll=26, lean=9, eyes='fierce', pos=(-14, 0, 0), step=1., la=(-14, 64)), dict(push=-1.4, roll=-34, lean=-10, eyes='fierce', la=(12, 98), ra=(58, 82), feel=1.), dict(push=3., roll=70, lean=14, eyes='shut', mouth=1., pos=(-22, 0, 0), step=1., la=(-20, 50), feel=-1.), dict(lean=-9, eyes='shut', push=-.4, feel=1.), (dict(la=(16, 62), ra=(34, 60), eyes='shut'), dict(la=(12, 66), ra=(40, 64), eyes='glad', mouth=.5)), dict(lean=-16, squash=.86, eyes='shut', la=(6, 24), ra=(56, 20), feel=-1.4), lambda t: dict(roll=5 * s(t), push=.2 * s(t), feel=.6 * s(t)))
    F['home'] = [REST | dict(ball=False, bag=True, la=(-24, 50), ra=(26, 40), feel=.6 * s(i / 6), nod=1.5 * s(i / 6)) for i in range(6)]; F['home_talk'] = [REST | dict(ball=False, bag=True, la=(-28, 58), ra=(26, 40), mouth=.8), REST | dict(ball=False, bag=True, la=(-26, 54), ra=(26, 40))]; F['bang'] = [REST | dict(ball=False, la=(-26, 92), ra=(26, 92), eyes='glad', mouth=1.2, feel=1.)]; return F


def locked(F, n):
    """The same movements with n locks on the ball."""
    return {a: [q | dict(n=n) for q in v] for a, v in F.items()}
