"""Old Manual: a thick booklet with dog's ears that speaks eight languages, and it always starts with the wrong one.

open: 0 shut, 1 a page turns."""
from smallstuff import *

W, H, OX, OY = SIZE = (204, 160, 108, 12)
MATS = STOVE | {'cover': (R('5c3010', '9c5c1c', 'd8983c', 'f8cc7c', 'fff0c8'), .2, .04), 'pages': (R('8c7c70', 'ccbca4', 'f0e8d0', 'fffcf0'), .05, .10), 'tape': (R('3c6c80', '6ca4b0', 'b0dcd8'), .4, .03)}
REST = BASE | dict(lean=0, la=(-48, 40), ra=(46, 40), step=0., hop=0., open=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .96, tip=-10); D = T @ rot('z', p['lean']) @ rot('y', 14); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(16 * s + 7 * p['step'] * s, 3 + p['hop'] * .7, 5); c.tube([k(14 * s, 14), b], [3], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8.4, 4, 5.6), 'tealw')
    c.hull(k(1, 50), slab(29, 37 * q, 11, .8), 'pages', R=D); [c.hull(k(0, 50, z), slab(31.4, 39.4 * q, 1.6, .8), 'cover', R=D) for z in (-12, 12)]; c.hull(k(-31, 50), slab(1.8, 39 * q, 12.6, 1), 'cover', R=D); [c.tube([k(-31.6, y, z) for z in (-10, 10)], [1.3], 'tinm') for y in (30, 70)]
    # dog's ears, a strip of tape, a label with eight small flags
    c.hull(k(24, 84, 14), slab(8, 8, 1, .2), 'pages', R=D @ rot('z', 45)); c.hull(k(27, 14, 14), slab(6, 6, 1, .2), 'pages', R=D @ rot('z', 45)); c.hull(k(-22, 82, 14), slab(12, 3.6, .7, .2), 'tape', R=D @ rot('z', 34))
    for i, m in enumerate(('tealw', 'plumw', 'mustw', 'leafw', 'headm', 'navyw', 'whitew', 'boxb')): c.hull(k(-17 + 11.4 * (i % 4), 32 - 8 * (i // 4), 14), slab(4.4, 2.7, .8, .3), m, R=D)
    if p['open']: [c.tube([k(26, 86 - i * 4, 14), k(34 + 8 * p['open'], 92 - i * 3, 18), k(44 + 8 * p['open'], 82 - 4 * i, 20)], [3, 2.6, .8], 'pages') for i in range(5)]
    h = lambda x, y: k(-4 + x, 60 + y, 14.4); look(c, h, p, 0, 3, 3.4, 9.4, .9); [c.tube([h(9.4 * s + 6 * np.cos(a), 3 + 6.6 * np.sin(a)) + D @ np.array([0, 0, 1.]) for a in np.linspace(0, 6.283, 17)], [1], 'goldn') for s in (-1, 1)]; c.tube([h(-3.4, 4), h(3.4, 4)], [1], 'goldn'); lips(c, h, p, 0, -9, 4); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(31 * s, 50, 6), b, 'cover', (3.6, 3.2, 3), 'whitew', 5.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(30, 90, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """reads: it turns to another language."""
    F = acts(REST, dict(lean=-8, la=(-32, 66), eyes='fierce', pos=(8, 0, 0)), dict(lean=14, la=(-72, 50), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-46, 104), ra=(44, 102), hop=4., eyes='fierce', mouth=.8, open=.6), dict(lean=22, hop=14., la=(-66, 34), ra=(26, 78), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., open=1.), dict(lean=-11, eyes='shut', open=.5), (dict(la=(-22, 44), ra=(16, 44), eyes='shut'), dict(la=(-14, 47), ra=(8, 47), eyes='glad')), dict(lean=-6, squash=.84, eyes='shut', la=(-46, 14), ra=(44, 14)), lambda t: {}); F['reads'] = [REST | dict(open=o, mouth=m, la=(-34, 58)) for o, m in ((.3, .6), (1., .2), (.6, .8), (0., .2))]; return F
