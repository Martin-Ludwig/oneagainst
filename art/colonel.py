"""Colonel Latch, large: the same stoat as on the mountain, an upright line with a black point beside it, and this time he stands so near that one can count his keys.

He never strikes anybody. He shuts something. lock: how far the padlock in his hand is held out. ride: he stands on the round hatch that comes down the hill with him."""
from whiteside import *
from mountain import HUSH, eyes

W, H, OX, OY = SIZE = (236, 206, 124, 14)
MATS = HUSH | QUIET | {'capn': (R('1c2c4c', '34507c', '5474a4', '88a8cc', 'c8dcf0'), .1, .05), 'brs': (R('6c4414', 'b07c24', 'e8b844', 'fce08c', 'fffce0'), 1., .03), 'padl': (R('4c3414', '94682c', 'd8a84c', 'f8dc8c', 'fffcdc'), .9, .03), 'hatchm': (R('343858', '5c6890', '94a4c4', 'ccd8ec', 'fcffff'), .8, .03)}
REST = BASE | dict(lean=0, la=(-24, 60), lb=(20, 66), tail=0., step=0., lock=0., snow=0., ride=0., list_=0., tilt=0., salute=0.)


def padlock(c, o, D, k=1., open_=0.):
    """A padlock with a keyhole. open_: the shackle has sprung open."""
    q = lambda x, y, z=0.: o + D @ (np.array([x, y, z], float) * k); c.tube([q(-6, 4), q(-6, 12 + 4 * open_), q(-3.6, 17 + 4 * open_), q(3.6, 17 + 4 * open_), q(6, 12 + 4 * open_), q(6, 4 + 9 * open_)], [2.1 * k], 'metalp'); c.hull(q(0, -3), slab(10.4 * k, 8.6 * k, 4.4 * k, 1.8 * k), 'padl', R=D); [c.mark(q(x, -2 + y, 4.8), INK, 8) for x in np.arange(-1.9, 2, .4) for y in np.arange(-1.9, 2, .4) if np.hypot(x, y) < 1.9]; [c.mark(q(x, -3 - y, 4.8), INK, 8) for y in np.arange(0, 5, .4) for x in np.arange(-.7 - y * .16, .8 + y * .16, .4)]


def draw(p):
    f, c, T, g_ = stand(p, SIZE, .96, tip=-14); G = facing(c); rd = p['ride']; D0 = T @ rot('z', p['tilt']); g = lambda x, y, z=0.: g_(0, 20 * rd) + D0 @ np.array([x, y, z], float); s_ = p['step']
    if rd:                                                      # the round hatch, and in front of it the snow flies
        E_ = T @ rot('z', p['tilt']) @ rot('x', 74); q = g_(0, 14, 4); c.hull(q, disc(4, 52, 40), 'hatchm', R=E_ @ rot('y', 90)); c.tube([q + E_ @ np.array([44 * np.sin(a), 44 * np.cos(a), 4.6]) for a in np.linspace(0, 6.283, 41)], [2.2], 'hatchm'); [c.blob(q + E_ @ np.array([44 * np.sin(a), 44 * np.cos(a), 6.4]), 2.4, 'brs') for a in np.arange(8) * .785]
        [c.blob(g_(-52 - 9 * i, 8 + 9 * (i % 3), 10 + 8 * (i % 2)), (9 - i, 7 - .6 * i, 7), 'snowm', new=i == 0) for i in range(6)]
    P = bezier([g(6, 14, -6), g(34, 4, -8), g(50, 22 + 9 * p['tail'], -8), g(44 + 6 * p['tail'], 66, -8)], 15); c.tube(P, [5, 6, 6.6], 'stoat'); c.tube([P[-3], P[-1], P[-1] + T @ np.array([0, 13, 0])], [7, 8, 2], 'nose')
    for q in (-1, 1): fx = 6 * q + 17 * s_ * q; c.tube([g(5 * q, 24), g(fx, 6 + 4 * abs(s_) * (q > 0), 3)], [6, 4.6], 'stoat'); c.blob(g(fx - 3, 4 + 4 * abs(s_) * (q > 0), 6), (7.6, 3.8, 5.4), 'stoat', new=False)
    c.tube([g(0, 24), g(-2, 48), g(0, 76), g(0, 96)], [13.6, 12.6, 11, 9.6], 'stoat'); c.tube([g(-10, 80, 7), g(0, 62, 13), g(11, 42, 9)], [2.6], 'navyh'); c.tube([g(13.6 * np.sin(a), 38 + 1.2 * np.cos(a), 13.6 * np.cos(a)) for a in np.linspace(0, 6.283, 33)], [3], 'navyh'); c.hull(g(-1, 38, 14.6), slab(4.4, 4, 1.6, .8), 'brs', R=T)
    for i, (x, y) in enumerate(((5, 76), (9.6, 72), (5, 67))): c.blob(g(x, y, 11), 2.4, ('brs', 'metalp', 'brs')[i])                          # three medals. He has awarded them to himself, one for each door
    o = g(-2, 106, 2); D = D0; k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for q in (-1, 1): c.blob(k(12 * q, 12, -3), (5.6, 6, 3.4), 'stoat')
    c.blob(k(0, 0), (17, 15, 15), 'stoat', R=D); c.blob(k(-2, -5, 13), (9, 6.6, 8.6), 'stoat', R=D, new=False); c.blob(k(-3, -2.6, 22), (3.4, 2.8, 2.8), 'nose'); [c.tube([k(-3 + 5 * q, -6, 18), k(-3 + 19 * q, -4 - 2 * i, 17)], [.6], 'nose') for q in (-1, 1) for i in (0, 1.6)]
    c.hull(k(0, 17), drum(7, 15.4, 24, 18.4), 'capn', R=D); c.hull(k(0, 25), drum(2, 20, 26, 18.6), 'capn', R=D); c.hull(k(0, 10.6), drum(1.8, 16, 24), 'navyh', R=D); c.blob(k(-2, 9.4, 14), (13, 2, 8), 'nose', R=D); c.blob(k(-1, 19, 17.4), (4.4, 4.4, 2), 'brs', R=D)
    eyes(c, lambda x, y: k(-1.4 + x, 1.8 + y, 15.6), 7.4, p['eyes']); mo = p['mouth']; [c.mark(k(-3 + x, -10 - y, 20.6 - .02 * x * x), INK, 12) for x in np.arange(-3.4, 3.5, .5) for y in np.arange(0, .8 + 4 * mo, .5)]
    A_ = p['la'] if not p['salute'] else (-17, 116); H_ = []
    for n, q, (x, y), z in (('la', -1, A_, 20), ('lb', 1, p['lb'], 14)): a = g(11 * q, 84, 5); e = g(x, y, z); m = lerp(a, e, .5) + T @ np.array([7 * q, -9, 3]); c.tube(bezier([a, m, m, e], 10), [5.4, 4.6, 4], 'stoat'); c.blob(e, (5.4, 5, 4.6), 'stoat'); H_.append(e)
    # a ring as large as his head, with a key for every door that he has ever shut
    r = H_[1] + T @ np.array([2, -15, 4]); c.tube([r + T @ np.array([11 * np.cos(t), 11 * np.sin(t), 0]) for t in np.linspace(0, 6.283, 27)], [1.8], 'brs')
    for i, t in enumerate((-2.7, -2.15, -1.6, -1.05, -.5)):
        d = np.array([np.cos(t), np.sin(t), .12 * i]); e = r + T @ (d * 11); u = T @ np.array([-np.sin(t), np.cos(t), 0]); m = ('brs', 'metalp', 'keyb')[i % 3]; c.tube([e, e + T @ (d * 17)], [2], m); [c.tube([e + T @ (d * v), e + T @ (d * v) + u * 5], [1.8], m) for v in (11, 16)]
    if p['lock']: padlock(c, H_[0] + T @ np.array([-4, -15 - 0 * p['lock'], 8]), T, 1.25)
    if p['list_']: q = H_[0] + T @ np.array([-3, 3, 6]); L = T @ rot('z', 8) @ rot('x', -10); c.hull(q, slab(11, 15, .8, .4), 'icing_', R=L); [c.mark(q + L @ np.array([x, y, 1.2]), hexc('6c6880'), 5) for y in (9, 4, -1, -6) for x in np.arange(-7, 4, .5)]; [c.mark(q + L @ np.array([6 + v, y + abs(v - .8) - 1, 1.2]), hexc('34707c'), 5) for y in (9, 4, -1, -6) for v in np.arange(-1.4, 3, .4)]
    if p['snow']:
        w = p['snow']; [c.blob(q, r_, 'snowm', new=i in (0, 3)) for i, (q, r_) in enumerate(((k(0, 29), (19, 7, 17)), (k(-9, 27, 6), (10, 5, 9)), (k(10, 27, 5), (9, 5, 9)), (g(-10, 84, 6), (11, 6, 9)), (g(12, 85, 5), (10, 6, 9)))) if i < 5 * w + .5]; c.blob(g(0, 3, 6), (40 * w, 14 * w, 24), 'snowm'); c.blob(g(-28, 2, 12), (18 * w, 9 * w, 14), 'snowm', new=False); c.blob(g(30, 1, 10), (20 * w, 9 * w, 14), 'snowm', new=False)
    if p['sleep'] >= 0: sleepy(c, k(20, 28, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-22, 104), lean=-7, eyes='fierce', lock=1.), dict(la=(-54, 74), lean=10, pos=(-8, 0, 0), eyes='fierce', lock=1.), dict(la=(-26, 118), lb=(26, 116), lean=-5, eyes='fierce', mouth=.5), dict(la=(-56, 66), lb=(-36, 60), lean=15, pos=(-12, 0, 0), eyes='fierce', mouth=1.), dict(lean=-11, la=(-34, 96), lb=(34, 98), eyes='shut'), (dict(la=(-14, 74), lb=(6, 76)), dict(la=(-7, 74), lb=(1, 76))), dict(squash=.90, lean=5, eyes='shut', snow=1.), lambda t: dict(tail=.35 * s(t)))
    F['locks'] = [REST | dict(la=(-30, 84), lock=1.), REST | dict(la=(-54, 92), lock=1., lean=7, eyes='fierce'), REST | dict(la=(-50, 78), lean=5, eyes='glad' if False else 'open')]; F['salute'] = [REST | dict(salute=1.), REST | dict(salute=1., eyes='shut')]; F['reads'] = [REST | dict(la=(-22, 78), list_=1.), REST | dict(la=(-22, 80), list_=1., eyes='shut')]
    F['snowed'] = [REST | dict(snow=.6, eyes='shut', la=(-34, 96), lb=(34, 98)), REST | dict(snow=1., eyes='open', la=(-30, 60), lb=(28, 62)), REST | dict(snow=1., eyes='fierce', la=(-30, 60), lb=(28, 62))]; F['rides'] = [REST | dict(ride=1., salute=1., tilt=12 + 3 * (i % 2), tail=.6 * (i % 2)) for i in range(4)]; return F
