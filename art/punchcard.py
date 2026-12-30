"""Punch Card: a time card with holes and a strict look. It has one hole too many, and it worries about that."""
from smallstuff import *

W, H, OX, OY = SIZE = (184, 146, 98, 12)
MATS = STOVE | {'card_': (R('a08468', 'd8bc94', 'f8e8c4', 'fffaf0'), .05, .03), 'cline': (R('1c4c58', '2c7480', '54a8ac'), .0, .0), 'chole': (R('100c1c', '1c1830', '302844'), 0., .0)}
REST = BASE | dict(lean=0, la=(-32, 40), ra=(30, 40), step=0., hop=0., bend=0., stamp=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x - p['bend'] * ((y - 10) / 80) ** 2, y * q, z], float)
    for s in (-1, 1): b = g(10 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 6); c.tube([k(9 * s, 14), b], [2.8], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.4), 'walnut')
    for i in range(6): y = 18 + 13 * i; c.hull(k(0, y), slab(22, 7, 2.2, .4), 'card_', R=D @ rot('z', p['bend'] * .02 * i), new=i == 0)
    c.poly([k(22, 91, 2.6), k(22, 78, 2.6), k(12, 91, 2.6)], 'cline', normal=(0, 0, 1)); c.hull(k(0, 84, 2), slab(12, 2.4, .8, .2), 'cline', R=D)
    for i, (x, y) in enumerate(((-14, 26), (-5, 26), (4, 26), (13, 26), (-14, 36), (-5, 36), (4, 36), (13, 40), (13, 18))): c.hull(k(x, y, 2), slab(2.6, 3.2, 1., .3), 'chole', R=D)
    [c.tube([k(-18, y, 3), k(18, y, 3)], [.6], 'cline') for y in (31, 43)]
    h = lambda x, y: k(-2 + x, 61 + y, 3.4); look(c, h, p, 0, 1, 3.2, 7.4, 0.); p['eyes'] in ('open', 'fierce') and [c.tube([h(3 * s, 5.4), h(12 * s, 9)], [1.6, 1.1], 'inkn') for s in (-1, 1)]; lips(c, h, p, 0, -8, 4); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(20 * s, 48, 1), b, 'inkn', (2.8, 2.6, 2.4), 'whitew', 4.8); H_.append(b)
    if p['stamp']: b = H_[0]; c.hull(b + T @ np.array([-3, 5, 5]), drum(6, 3, 16), 'walnut'); c.hull(b + T @ np.array([-3, -2, 5]), slab(7, 2.4, 4, .8), 'cline')
    if p['sleep'] >= 0: sleepy(c, k(22, 92, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """worries: it counts its holes."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-9, la=(-26, 70), eyes='fierce', pos=(8, 0, 0), stamp=1., bend=-6.), dict(lean=14, la=(-60, 36), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, stamp=1., bend=10.), dict(la=(-40, 88), ra=(40, 88), hop=5., eyes='wide', mouth=.8), dict(lean=16, hop=4., la=(-58, 26), ra=(24, 70), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., stamp=1., bend=16.), dict(lean=-10, bend=-14., eyes='shut'), (dict(la=(-16, 44), ra=(10, 44), eyes='shut'), dict(la=(-9, 48), ra=(4, 48), eyes='glad')), dict(lean=-8, squash=.8, eyes='shut', la=(-32, 12), ra=(30, 12), bend=-10.), lambda t: dict(bend=2 * s(t))); F['worries'] = [REST | dict(eyes='wide', la=(-14, 24), ra=(26, 44), nod=1, mouth=.3), REST | dict(eyes='wide', la=(-4, 34), ra=(26, 44), mouth=.3)]; return F
