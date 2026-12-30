"""Late Fee: a number that comes after everybody else, and it is twice the size. It wears a watch, so that nobody can say that it did not know."""
from nest import *

W, H, OX, OY = SIZE = (184, 150, 100, 12)
MATS = NEST | {'feel': (R('6c3418', 'b0602c', 'e8964c', 'fcc484', 'fff0d0'), .5, .03), 'feed': (R('4c2414', '7c4020', 'b06838', 'd89860'), .2, .03)}
REST = BASE | dict(lean=0, la=(-50, 44), ra=(52, 40), step=0., apart=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); st = p['step']; D = T @ rot('z', p['lean']); k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); q = p['apart']
    for s in (-1, 1): b = g(20 * s + 8 * st * s, 3 + 5 * max(0, st * s), 5); c.tube([k(19 * s, 24), b], [3.4], 'feed'); c.blob(b + T @ np.array([-3, 0, 1]), (8.4, 3.8, 5.4), 'inkn')
    # a nine and a nought, as thick as bolsters
    nine = [k(-22 - q + 14 * np.cos(a), 72 + 15 * np.sin(a)) for a in np.linspace(0, 6.283, 26)]; tail = bezier([k(-8 - q, 72), k(-7 - q, 48), k(-12 - q, 30), k(-33 - q, 25)], 10); o = [k(24 + q + 15 * np.cos(a), 56 + 31 * np.sin(a)) for a in np.linspace(0, 6.283, 34)]
    for z, r, m in ((-7, 9.4, 'feed'), (0, 9.4, 'feel')): [c.tube([v + T @ np.array([0, 0, z]) for v in P], [r], m, new=False) for P in (nine, tail, o)]
    c.blob(k(-1, 24, 6), 5, 'goldn')                                                                                              # the point before the small change
    c.hull(k(-22 - q, 72, 2), drum(3, 9.6, 24), 'papern', R=D @ rot('x', 82)); h = lambda x, y: k(-22 - q + x, 73 + y, 7.4); look(c, h, p, 0, 1, 2.4, 5.4, .3); lips(c, h, p, 0, -6, 2.6)
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 14); ends(c, k((36 if s > 0 else -31) * 1. + q * s, 50, 5), b, 'feed', (3.4, 3, 2.8), 'papern', 5.4); H_.append(b)
    b = H_[0] + T @ np.array([-2, 12, 4]); c.hull(b, drum(2.4, 9.6, 22), 'goldn', R=T @ rot('x', 80)); c.hull(b + T @ np.array([0, 0, 2]), drum(1.4, 7.4, 22), 'papern', R=T @ rot('x', 80)); c.tube([b + T @ np.array([0, 4.6, 5]), b + T @ np.array([0, 0, 5]), b + T @ np.array([3.4, -1.6, 5])], [1.], 'inkn'); c.blob(b + T @ np.array([0, 11.4, 0]), 2.4, 'goldn')
    if p['sleep'] >= 0: sleepy(c, k(22, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(la=(-40, 66), lean=-7, eyes='fierce', pos=(8, 0, 0)), dict(la=(-68, 44), lean=10, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(la=(-44, 92), ra=(54, 86), lean=-6, eyes='fierce', mouth=.7, apart=5.), dict(la=(-64, 24), ra=(44, 66), lean=15, eyes='shut', mouth=1., pos=(-20, 0, 0), step=1., apart=2.), dict(lean=-11, eyes='shut', apart=7.), (dict(la=(-30, 40), ra=(20, 42), eyes='shut'), dict(la=(-22, 44), ra=(14, 44), eyes='glad')), dict(lean=-3, squash=.80, eyes='shut', la=(-46, 14), ra=(50, 12), apart=4.), lambda t: dict(apart=.8 * s(t)))
