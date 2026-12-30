"""Battery: it sits on its bench and does not know whether it is full or empty. It finds out during the fight.

glow: how full it is just now, 0 to 1."""
from smallstuff import *

W, H, OX, OY = SIZE = (172, 146, 92, 12)
MATS = STOVE | {'cop': (R('6c3414', 'b06428', 'e8a050', 'fcd898', 'fff4dc'), .9, .03), 'cell': (R('142040', '24386c', '3c5ca0', '6c94cc', 'b0d0f0'), .4, .03), 'spark': (R('ffc040', 'fff0a0', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, la=(-36, 40), ra=(34, 40), step=0., hop=0., glow=.3)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(10 * s + 7 * p['step'] * s, 3 + p['hop'] * .7, 5); c.tube([k(9 * s, 16), b], [3], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.6), 'mustw')
    c.hull(k(0, 30), drum(18 * q, 19, 32), 'cell', R=D); c.hull(k(0, 60), drum(12 * q, 19.2, 32), 'cop', R=D); [c.hull(k(0, y), drum(1.3, 20, 32), 'tinm', R=D) for y in (11, 48, 72.6)]; c.hull(k(0, 76), drum(3.4, 7.4, 20), 'tinm', R=D); c.hull(k(0, 80), drum(1.4, 5.4, 20), 'tinm', R=D)
    # a plus below its face, a minus on its back, and five lights that are never sure
    fr = lambda x, y, z=19.6: k(x, y, np.sqrt(max(1, z * z - x * x))); c.tube([fr(-4, 21, 20), fr(4, 21, 20)], [1.7], 'whitew'); c.tube([fr(0, 17, 20), fr(0, 25, 20)], [1.7], 'whitew'); n = round(p['glow'] * 5)
    for i in range(5): c.blob(fr(-12 + 6 * i, 41, 20), (2.2, 3, 1.4), 'spark' if i < n else 'inkn', R=D)
    h = lambda x, y: fr(-5 + x, 61 + y, 19.8); look(c, h, p, 0, 1, 2.9, 5.8, .9); lips(c, h, p, 0, -5.6, 2.8); H_ = []
    if p['glow'] > .8:
        for a in np.linspace(.4, 2.74, 5): u = np.array([np.cos(a), np.sin(a), 0]); w = np.array([-u[1], u[0], 0]); o = k(0, 82); c.tube([o + u * 10, o + u * 15 + w * 3, o + u * 17 - w * 3, o + u * 24], [1.5, 1.3, 1.2, .5], 'spark')
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 16); ends(c, k(18 * s, 46, 5), b, 'inkn', (3, 2.8, 2.6), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(20, 78, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-22, 60), eyes='fierce', pos=(8, 0, 0), glow=.6), dict(lean=14, la=(-60, 48), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, glow=.8), dict(la=(-38, 92), ra=(36, 90), hop=5., eyes='wide', mouth=.8, glow=1.), dict(lean=18, hop=4., la=(-62, 30), ra=(16, 72), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., glow=1.), dict(lean=-12, eyes='shut', glow=0.), (dict(la=(-19, 48), ra=(12, 48), eyes='shut'), dict(la=(-13, 52), ra=(5, 52), eyes='glad')), dict(lean=-6, squash=.86, eyes='shut', la=(-36, 14), ra=(34, 14), glow=0.), lambda t: dict(glow=.4 + .3 * s(t))); F['sits'] = [REST | dict(squash=.98, la=(-26, 34), ra=(24, 34), glow=.4)]; return F
