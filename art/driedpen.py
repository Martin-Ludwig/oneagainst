"""Dried Pen: a felt pen that has one line left, and it is saving it."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 160, 94, 12)
MATS = STOVE | {'barrel': (R('6c5a50', 'a89888', 'd8ccb8', 'f4ecdc', 'fffcf4'), .5, .03), 'capg': (R('143c30', '1c6448', '34987c', '7cd0ac', 'c8f4dc'), .6, .03), 'felt': (R('142c28', '244c40', '3c6c58', '5c907c'), .05, .08)}
REST = BASE | dict(lean=0, la=(-34, 40), ra=(32, 40), step=0., hop=0., cap=0., line=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .96, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(9 * s + 7 * p['step'] * s, 3 + p['hop'] * .7, 5); c.tube([k(6 * s, 14), b], [2.6], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (7.6, 3.6, 5), 'plumw')
    c.hull(k(0, 14), drum(3 * q, 12, 26), 'capg', R=D); c.hull(k(0, 45), drum(30 * q, 12.6, 28), 'barrel', R=D); c.hull(k(0, 26), drum(5 * q, 13, 28), 'capg', R=D); c.hull(k(0, 78), drum(4, 9.4, 24, 7), 'barrel', R=D); c.hull(k(0, 85), drum(4, 5, 18, 3.4), 'felt', R=D); c.blob(k(0, 90), (3.4, 4, 3.4), 'felt')
    # the cap is worn like a hat, a bit back, and it comes off for greetings
    t = D @ rot('z', -16 - 20 * p['cap']); o = k(5 + 8 * p['cap'], 94 + 16 * p['cap'], -2); c.hull(o, drum(10, 9.6, 24, 11), 'capg', R=t); c.hull(o + t @ np.array([0, 10.4, 0]), drum(1.4, 8.4, 22), 'capg', R=t); c.tube([o + t @ np.array([a, b, 5.]) for a, b in ((11, 9), (14.6, 8), (14.6, -8))], [1.5], 'capg')
    fr = lambda x, y, z=13.: k(x, y, np.sqrt(max(1, z * z - x * x))); h = lambda x, y: fr(-3 + x, 61 + y); look(c, h, p, 0, 1, 2.8, 4.9, .9); [c.tube([h(1.6 * s, 6 if p['eyes'] == 'fierce' else 8), h(7.4 * s, 7)], [1.3], 'capg') for s in (-1, 1)]; lips(c, h, p, 0, -6, 2.4)
    [c.tube([fr(-6 + i * 1.4, 36 + 3.2 * i, 13.4), fr(3 + i, 35.6 + 3.2 * i, 13.4)], [.7], 'capg') for i in range(3)]
    if p['line']: L = p['line']; c.tube([g(-30, 72, 20), g(-30 - 16 * L, 66, 20), g(-30 - 34 * L, 40, 20), g(-26 - 44 * L, 20, 20)], [1, 4, 5, 2], 'felt')
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 15); ends(c, k(12 * s, 48, 4), b, 'capg', (3, 2.8, 2.6), 'whitew', 5); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(16, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """greets: it lifts its cap. line: the one it has saved."""
    F = acts(REST, dict(lean=-9, la=(-22, 60), eyes='fierce', pos=(8, 0, 0)), dict(lean=17, la=(-60, 48), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-36, 96), ra=(34, 92), hop=4., eyes='fierce', mouth=.7), dict(lean=22, hop=5., la=(-58, 30), ra=(16, 72), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., line=1.), dict(lean=-12, eyes='shut', cap=.4), (dict(la=(-17, 48), ra=(12, 48), eyes='shut'), dict(la=(-11, 52), ra=(5, 52), eyes='glad')), dict(lean=-7, squash=.84, eyes='shut', la=(-34, 14), ra=(32, 14)), lambda t: {}); F['greets'] = [REST | dict(cap=.5, ra=(26, 88)), REST | dict(cap=1., ra=(30, 104), eyes='glad')]; return F
