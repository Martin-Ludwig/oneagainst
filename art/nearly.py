"""Nearly: a small cuckoo who carries his own little door like a rucksack, and never comes out of it altogether. He is honest about everything, only not about the one thing.

out: how far he leans out. glow: he holds a minute in his wings. drop: how many fall. shut: his door is closed."""
from smallstuff import *

W, H, OX, OY = SIZE = (150, 130, 78, 12)
MATS = STOVE | {'cuck': (R('2c3c64', '4c6494', '7c98c4', 'b4cce8', 'e8f4ff'), .1, .06), 'cucb': (R('8c8ca8', 'd0d0e0', 'f8f8ff', 'ffffff'), .1, .06), 'cbox': (R('3c2018', '70442c', 'a87044', 'd8a470', 'f8d8a4'), .2, .07), 'croo': (R('1c4438', '30705c', '50a484', '94dcb0'), .2, .05), 'minu': (R('ffd060', 'fff0a4', 'ffffff'), .1, .0), 'cdar': (R('0c0a18', '1c1830', '2c2844'), 0., .02)}
REST = BASE | dict(lean=0, la=(-22, 40), ra=(16, 40), step=0., hop=0., out=1., glow=False, drop=0, shut=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-16); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(8, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g((8 if not p.get('bare') else 3) + 7 * s + 6 * p['step'] * s, 3 + p['hop'] * .7, 4); c.tube([k(6 * s, 16) if not p.get('bare') else k(5 * s - 5, 27, 12), b], [1.8], 'mustw'); [c.tube([b, b + T @ np.array([-6 + 2 * i, -1.4, 4 - 4 * i])], [1.5, .9], 'mustw') for i in range(3)]
    # the little house: a door that stands open, a roof, a chain with a fir cone
    bare = p.get('bare'); puff = 1 + .5 * p.get('puff', 0.)
    if not bare: c.hull(k(0, 38), slab(19, 23, 11, 1.4), 'cbox', R=D); [c.hull(k(12.6 * s, 65), slab(18, 2.4, 14, .8), 'croo', R=D @ rot('z', -40 * s)) for s in (-1, 1)]; c.blob(k(0, 75, 6), 3, 'goldn'); c.tube([k(12, 16, 6), k(13, 8, 7)], [.7], 'goldn'); c.blob(k(13, 5, 7), (2.4, 4, 2.4), 'walnut'); [c.tube([k(12 * s, 18, 12), k(14 * s, 56, 12)], [1.6], 'croo') for s in (-1, 1)]
    if p['shut']: c.hull(k(-1, 38, 11.6), slab(10.6, 16, 1, .5), 'croo', R=D); c.blob(k(6, 37, 13.4), 1.5, 'goldn'); return f.finish(MATS, k(-10, 38), k(10, 38), k(0, 44))
    if not bare: c.hull(k(-1, 38, 11), slab(11, 16.4, 1, .5), 'cdar', R=D); c.hull(k(15, 38, 19), slab(1, 16, 8, .4), 'croo', R=D @ rot('y', -24))
    o_ = p['out'] if not bare else .2
    # he himself
    u = lambda x, y, z=0.: k(-2 - 9 * o_, 34, 16 + 8 * o_) + D @ np.array([x, y, z], float); c.tube([k(1, 32, 11), u(3, -1)], [8.6, 10], 'cuck'); c.blob(u(0, 0), (11 * puff, 13 * puff ** .5, 10 * puff), 'cuck', R=D); c.blob(u(-3 * puff, -2, 4 * puff), (8 * puff, 10 * puff ** .5, 7.6 * puff), 'cucb', R=D); [c.tube([u(-9 + abs(y) * .1, y, 9.4), u(-3, y - 1, 12.2), u(4, y, 9.6)], [.8], 'cuck') for y in (3, -1.4, -5.6)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: u(-3, 17, 1) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (11, 10.4, 10), 'cuck', R=n); [c.tube([v(3 + 2 * i, 9), v(8 + 4 * i, 15 + 3 * i)], [2, .7], 'cuck') for i in range(3)]
    h = lambda x, y: v(-3 + x, y, 9.8 - .05 * x * x); look(c, h, p, 0, 1.4, 2.7, 4.8, .5); m = p['mouth']; c.tube([v(-7, -2, 8), v(-16, -3.4 + 1.4 * m, 10)], [3, .6], 'mustw'); m > .15 and c.tube([v(-7, -4.4, 8), v(-14, -5.6 - 4 * m, 10)], [2.2, .6], 'mustw'); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])):
        b = g(a[0] - 2, a[1] + p['hop'], 30); r0 = u(8 * s, 5, 4); c.tube([r0, lerp(r0, b, .5) + np.array([0, -2, 2]), b], [3.4, 4.4, 3], 'cuck'); [c.tube([b, b + T @ np.array([(-5 + 1.6 * i) if s < 0 else 5 - 1.6 * i, -2 - 2 * i, 1])], [2, .7], 'cuck') for i in range(3)]; H_.append(b)
    if p['glow']: o = lerp(H_[0], H_[1], .5) + T @ np.array([0, 1, 8]); c.blob(o, 6, 'minu')
    for i in range(round(p['drop'])): c.blob(g(-30 - 13 * i, 5 + (18 if i == 0 else 8 if i == 1 else 0), 20), 5, 'minu')
    if p['sleep'] >= 0: sleepy(c, v(8, 12, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """idle, talk, points, shrugs, spills: three minutes roll away. locks: he puts one inside. sorry, glad, listens, peeps, shut."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k
    return dict(idle=[P(nod=3 * s(i / 6), out=1 + .06 * s(i / 6)) for i in range(6)], talk=[P(mouth=.8, la=(-30, 46)), P(mouth=.1, la=(-28, 42))], points=[P(la=(-36, 52), mouth=.6), P(la=(-35, 50))], shrugs=[P(la=(-32, 48), ra=(24, 48), nod=-6, mouth=.4), P(la=(-30, 44), ra=(22, 44), nod=-4)], locks=[P(glow=True, la=(-18, 34), ra=(-4, 34), eyes='glad'), P(glow=True, la=(-12, 34), ra=(2, 34), eyes='shut', out=.6)], holds=[P(glow=True, la=(-24, 34), ra=(-10, 34))], spills=[P(drop=n, eyes='wide', mouth=.8, la=(-28, 52), ra=(18, 52), nod=8) for n in (1, 2, 3)], sorry=[P(eyes='shut', nod=14, la=(-16, 32), ra=(6, 32)), P(nod=12, la=(-16, 32), ra=(6, 32))], glad=[P(eyes='glad', la=(-32, 58 + 4 * i), ra=(22, 60 - 4 * i), mouth=.6) for i in range(2)], listens=[P(la=(-24, 58), nod=-8), P(la=(-24, 58), nod=-8, eyes='shut')], peeps=[P(out=.1, eyes=e, la=(-12, 36), ra=(6, 36)) for e in ('open', 'open', 'shut')], shut=[P(shut=True)])
