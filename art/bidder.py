"""The Highest Bidder: a peacock with bidding cards where others have feathers. He buys himself every year, so that the price does not drop."""
from nest import *

W, H, OX, OY = SIZE = (256, 200, 132, 12)
MATS = NEST | {'peak': (R('102c5c', '1c4c94', '3c80c8', '7cbce8', 'dcf4fc'), .5, .05), 'peag': (R('10444c', '1c7470', '44a894', '98dcc0'), .4, .05), 'coatp': (R('3c2058', '643c8c', '9468bc', 'ccaae4', 'f4e4fc'), .3, .04), 'cardw': (R('a090a8', 'dcd0d4', 'fcf8f0', 'ffffff'), .05, .04)}
REST = BASE | dict(lean=0, fan=1., up=0., hand=(-28, 62), aim=100., step=0., flare=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * p['squash'], z], float); F = facing(c)
    # the fan: eleven cards on sticks, each with a number that is higher than the one before
    N = 11
    for i in sorted(range(N), key=lambda i: -abs(i - 5)):
        a = np.radians(90 + (i - 5) * 19.5 * p['fan']); L = 64 + (9 if i % 2 else 0) + 16 * p['flare'] + (20 * p['up'] if i == 3 else 0); b = k(9, 54, -14); e = b + F @ np.array([L * np.cos(a), L * np.sin(a), -4 - .4 * abs(i - 5) + (3 if i % 2 else 0)]); c.tube([b, e], [2.2], 'goldn'); Q = F @ rot('z', np.degrees(a) - 90); c.hull(e, slab(14, 18, 1.2, 3), 'peag' if i % 2 else 'peak', R=Q); q = e + Q @ np.array([0, 0, 1.6]); c.hull(q, slab(11, 15, .5, 2), 'cardw', R=Q)
        z = q + Q @ np.array([0, 0, 1.4]); [c.mark(z + Q @ np.array([x + dx, y, 0]), hexc('3c3068' if i % 2 else '1c5c74'), 9) for dx in (-3.6, 1.6) for x in np.arange(-1.6, 1.7, .4) for y in np.arange(-4.4, 4.5, .4) if abs(x) > .9 or abs(y) > 3.4]; [c.mark(z + Q @ np.array([x, -7.6, 0]), hexc('d8a03c'), 9) for x in np.arange(-5, 5.1, .4)]
    for s in (-1, 1): leg(c, k(9 * s, 24, 0), g(8 * s + 9 * st * s, 3 + 5 * max(0, st * s), 7 * s), 2.2, 'billn', (7.4, 2.6, 4.6))
    c.tube([k(6, 22), k(4, 36), k(0, 56), k(-3, 72)], [13, 20, 15, 9], 'coatp'); c.tube([k(-3, 68), k(-8, 86), k(-4, 104)], [9, 7, 7.4], 'peak'); c.hull(k(-3, 70), drum(2.4, 11, 20, 9), 'cardw', R=D); [c.blob(k(-13 + .8 * i, 58 - 9 * i, 13 + 1.6 * i), 2, 'goldn') for i in range(3)]
    n = D @ rot('z', .8 * p['nod']); h0 = k(-6, 110); v = lambda x, y, z=0.: h0 + n @ np.array([x, y, z], float); c.blob(v(0, 0), (13, 12, 12), 'peak'); m = p['mouth']; c.tube([v(-10, 0, 3), v(-19, -1, 4), v(-26, -5, 4)], [4.4, 2.8, .7], 'billn'); c.tube([v(-10, -3 - 2 * m, 3), v(-20, -5 - 4 * m, 4)], [2.6, .7], 'billn')
    [(c.tube([v(4, 10, 0), v(5 + d, 23 - abs(d) * .3, 0)], [.8], 'goldn'), c.blob(v(5 + d * 1.1, 25 - abs(d) * .3, 0), 2.6, 'peag')) for d in (-8, 0, 8)]; h = lambda x, y: v(-4 + x, 2 + y, 11.4 - .04 * x * x); look(c, h, p, 1, 1, 2.2, 5., 0)
    # the hammer hand holds one more card
    e = g(*p['hand'], 18); A = T @ rot('z', p['aim'] - 90); ends(c, k(-9, 60, 12), e, 'coatp', (6, 5, 4.4), 'peak', 5.4); c.tube([e + A @ np.array([0, -8, 0]), e + A @ np.array([0, 18, 0])], [1.6], 'goldn'); c.hull(e + A @ np.array([0, 28, 0]), slab(11, 12, 1.4, 2), 'goldn', R=A); c.hull(e + A @ np.array([0, 28, 1.6]), slab(8.8, 9.8, .5, 1.4), 'cardw', R=A); [c.mark(e + A @ np.array([x, 28 + y, 3]), hexc('643c8c'), 12) for x in np.arange(-5, 5.1, .4) for y in np.arange(-6, 6.1, .4) if abs(x) < 1.3 or (y > 1 and abs(abs(x) - (6 - y)) < 1.2)]
    ends(c, k(12, 58, 10), k(22, 42, 18), 'coatp', (6, 5, 4.4), 'peak', 5, (6, -4, 4))
    if p['sleep'] >= 0: sleepy(c, v(14, 20, 4), p['sleep'])
    return f.finish(MATS, e + A @ np.array([0, 40, 0]), e, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(hand=(-14, 80), aim=64, lean=-6, eyes='fierce', pos=(8, 0, 0), fan=.9), dict(hand=(-46, 58), aim=158, lean=9, eyes='fierce', pos=(-16, 0, 0), step=1.), dict(hand=(-20, 98), aim=84, lean=-6, eyes='fierce', flare=.7, mouth=.6, nod=-10), dict(hand=(-50, 40), aim=176, lean=13, eyes='fierce', flare=.9, mouth=1., pos=(-26, 0, 0), step=1.), dict(hand=(-24, 40), aim=130, lean=-9, eyes='shut', fan=.62), (dict(hand=(-18, 60), eyes='shut'), dict(hand=(-26, 66), eyes='glad', mouth=.5)), dict(hand=(-26, 22), aim=170, fan=.3, squash=.86, lean=6, eyes='shut'), lambda t: dict(fan=1 + .03 * s(t), nod=2 * s(t)))
    F['bids'] = [REST | dict(up=1., mouth=.8, hand=(-22, 88), aim=92, eyes='glad'), REST | dict(up=.6, hand=(-24, 78), aim=96)]; return F
