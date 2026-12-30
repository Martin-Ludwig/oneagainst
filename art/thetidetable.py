"""The Tide Table: a table full of numbers. He is printed, so he is right, and when he gets excited he stands on two legs.

rear: 0 on four legs, 1 on two. off: how many of his numbers are crossed out."""
from smallstuff import *

W, H, OX, OY = SIZE = (290, 200, 152, 12)
MATS = STOVE | {'tabl': (R('4c2c24', '845038', 'bc8454', 'e8bc88'), .15, .07), 'prin': (R('b0a084', 'e8dcbc', 'fffaec', 'ffffff'), .0, .02), 'blus': (R('1c4c74', '3478a8', '74b4d8'), .1, .0), 'pen_': (R('8c2c1c', 'd8602c', 'f8a060'), .2, .0)}
REST = BASE | dict(lean=0, la=(-70, 40), ra=(66, 40), step=0., hop=0., rear=0., off=0, spin=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .96, tip=-8); r = p['rear']; A = T @ rot('z', p['lean']); o = g(0, p['hop'] + 50 + 26 * r); k = lambda x, y, z=0.: o + A @ np.array([x, y * p['squash'], z], float)
    tip = rot('x', -34 + 24 * r)                                # the top leans towards us, so that one can read him
    t = lambda x, y, z=0.: k(0, 10) + A @ tip @ np.array([x, y, z], float)
    for s in (-1, 1): b = g(38 * s + 8 * p['step'] * s, 3 + p['hop'] * .6, 12); c.tube([t(44 * s, -30, -4), lerp(t(44 * s, -30, -4), b, .5) + T @ np.array([3 * s, 0, 0]), b], [5.4, 4.4, 3.4], 'tabl'); c.blob(b, (5.4, 3.4, 5.4), 'goldn')
    for s in (-1, 1): b = g((44 + 4 * r) * s, 8 + 36 * r + p['hop'], -20); c.tube([t(44 * s, 20, -5), b], [5, 3.4], 'tabl')
    c.hull(t(0, 0), slab(58, 36, 3.4, 1.6), 'tabl', R=A @ tip); c.hull(t(0, 0, 3.6), slab(53, 31.4, .8, .4), 'prin', R=A @ tip); R_ = A @ tip
    line = lambda a, b, w=.8, m='blus': c.tube([t(*a, 4.8), t(*b, 4.8)], [w], m)
    line((-50, 22), (50, 22), 1.3); [line((x, -29), (x, 29), .6) for x in (-34, -17, 17, 34)]
    for i, x in enumerate((-42, -25.6, 25.6, 42)):
        for j, y in enumerate((14, 5, -4, -13, -22)): line((x - 4.6, y), (x + (4 if (i + j) % 3 else .6), y), 1.2, 'inkn' if j % 2 else 'blus')
        c.hull(t(x, 26, 4.6), slab(5, 1.6, .4, .1), 'blus', R=R_)
    for n in range(round(p['off'])): x = (-42, -25.6, 25.6, 42, -42)[n % 5]; y = (14, -4, 5, -13, -13)[n % 5]; line((x - 7, y - 3), (x + 7, y + 3), 1.5, 'pen_'); line((x - 7, y + 3), (x + 7, y - 3), 1.5, 'pen_')
    h = lambda x, y: t(x, 2 + y, 5.4); look(c, h, p, 0, 1, 4, 8.4, .3); [c.tube([h(s * 3.4, 8 - (3 if p['eyes'] == 'fierce' else 0)), h(s * 13, 11)], [1.8, 1.2], 'inkn') for s in (-1, 1)]; lips(c, h, p, 0, -11, 4.4)
    c.tube([t(-7, -18, 5), t(-3, -20, 5.4), t(0, -18.6, 5.6), t(3, -20, 5.4), t(7, -18, 5)], [1.1], 'blus') if p['mouth'] < .2 else None; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 26); ends(c, k(57 * s, 8, 6), b, 'tabl', (4, 3.6, 3.4), 'whitew', 6.4); H_.append(b)
    b = H_[0]; c.tube([b + T @ np.array([2, -4, 7]), b + T @ np.array([-7, 13, 9])], [1.7], 'pen_'); c.blob(b + T @ np.array([2.6, -6, 7]), 1.3, 'inkn')
    if p['sleep'] >= 0: sleepy(c, t(44, 40, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """off1_, off2_, off3_ idle: numbers are crossed out. writes: he stands still and corrects himself. rocks: he is wrong. talk."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(rear=.5, lean=-7, la=(-54, 76), eyes='fierce', pos=(10, 0, 0)), dict(rear=.4, lean=12, la=(-88, 46), eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4), dict(rear=1., la=(-62, 116), ra=(60, 112), hop=4., eyes='fierce', mouth=.8), dict(rear=1., lean=14, hop=4., la=(-82, 36), ra=(46, 92), eyes='shut', mouth=1., pos=(-18, 0, 0), step=1.), dict(rear=.3, lean=-8, eyes='shut', mouth=.4), (dict(la=(-26, 62), ra=(18, 62), eyes='shut'), dict(la=(-16, 66), ra=(9, 66), eyes='glad')), dict(lean=-5, squash=.8, eyes='shut', la=(-70, 14), ra=(66, 14), off=3), lambda t: dict(lean=1.2 * s(t)))
    for n in (1, 2, 3): F |= {f'off{n}_{a}': [q | dict(off=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['writes'] = [P(la=(-36 + d, 58 + e), eyes='open', nod=1, off=1, mouth=.2) for d, e in ((0, 0), (8, 4), (16, 0), (6, -6))]; F['rocks'] = [P(rear=.2, lean=d, eyes='wide', mouth=.4) for d in (-6, 0, 6, 0)]; F['talk'] = [P(mouth=.6, la=(-64, 54)), P()]; return F
