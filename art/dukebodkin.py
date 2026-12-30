"""Duke Bodkin: long, thin and noble. He leans on things because he cannot stand up, here on a coat button.

sashes: 3 to 0. Without them he is only a needle, but a quick one."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 200, 132, 12)
MATS = STOVE | {'btn': (R('3c2010', '7c4c1c', 'b8843c', 'e8c078', 'fcecbc'), .5, .05)}
REST = BASE | dict(lean=0, la=(-48, 58), ra=(34, 58), step=0., sashes=3, hop=0., lies=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, .82, tip=-10); D = T @ rot('z', p['lean'] - 9); q = p['squash']; k = lambda x, y, z=0.: g(-6, p['hop']) + D @ np.array([x, y * q, z], float)
    # what he leans on
    b = g(40, 31, -8) if not p['lies'] else g(52, 6, 4); R_ = rot('y', -18) @ rot('z', -8) if not p['lies'] else rot('x', 90); c.hull(b, drum(5, 31, 34), 'btn', R=R_ @ rot('x', 90)); c.tube([b + R_ @ np.array([27 * np.cos(a), 27 * np.sin(a), 6]) for a in np.linspace(0, 6.283, 33)], [2.6], 'btn'); [c.blob(b + R_ @ np.array([7 * i, 7 * j, 5.4]), 3, 'inkn') for i in (-1, 1) for j in (-1, 1)]
    # a body like a bodkin: blunt below, and a long hole above
    c.tube([k(0, y) for y in (2, 16, 50, 92, 112)], [3.4, 7, 8.4, 9.4, 9.4], 'tinm'); [c.tube([k(7 * s, 6), g(-6 + (12 + 7 * p['step']) * s, 3 + p['hop'], 6)], [2.6], 'tinm') for s in (-1, 1)]; [c.blob(g(-9 + (12 + 7 * p['step']) * s, 3 + p['hop'], 7), (7, 3.4, 5), 'inkn') for s in (-1, 1)]
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 122) + n @ np.array([x, y, z], float); c.blob(v(0, 0), (16, 19, 14), 'tinm', R=n); c.tube([v(10.4 * np.cos(a), 31 + 15 * np.sin(a)) for a in np.linspace(-1.5, 4.64, 27)], [4.6], 'tinm')
    # a collar, three sashes, one over the other
    for i in range(8): a = 6.283 * i / 8; c.blob(k(12.6 * np.cos(a), 103, 12.6 * np.sin(a)), (6.6, 4.4, 6.6), 'whitew')
    for i, (m, x0, x1, y0, y1) in enumerate((('plumw', -10, 10, 94, 60), ('tealw', 10, -10, 88, 50), ('mustw', -10, 10, 76, 36))):
        if i >= p['sashes']: continue
        c.new(); [c.tube([k(lerp(x0, x1, t), lerp(y0, y1, t) + d, 11 * np.cos((t - .5) * 2.2)) for t in np.linspace(0, 1, 9)], [2.2], m, new=False) for d in (-3, 0, 3)]; e = (x1, y1); c.blob(k(e[0], e[1], 7), 4, m); [c.tube([k(e[0], e[1], 7), k(e[0] + (5 + 4 * j) * np.sign(x1), e[1] - 13 - 4 * j, 7)], [2.4, 3.4], m) for j in (0, 1)]; c.blob(k(0, (y0 + y1) / 2, 14), (4.4, 4.4, 1.6), 'goldn', R=D)
    h = lambda x, y: v(-5 + x, 1 + y, 14.2 - .035 * x * x - .02 * y * y); look(c, h, p, 0, 2, 2.6, 6.6, .9); c.tube([h(6.6 + 5 * np.cos(a), 2 + 5.4 * np.sin(a)) + n @ np.array([0, 0, 1.]) for a in np.linspace(0, 6.283, 17)], [1], 'goldn'); c.tube([h(11, 0), v(15, -14, 9), k(9, 96, 12)], [.6], 'goldn'); m = p['mouth']; [c.tube([h(1 * s, -6), h(6 * s, -7.6), h(10.6 * s, -4.6)], [1.8, 1.6, .6], 'inkn') for s in (-1, 1)]; m > .2 and c.blob(h(0, -10), (2.6, 1 + 1.8 * m, .8), 'inkn')
    c.blob(v(0, 48), (4, 4, 4), 'goldn'); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): a = g(e[0], e[1] + p['hop'], 16 if s < 0 else 8); ends(c, k(9 * s, 92, 4), a, 'tinm', (3.8, 3.4, 3.2), 'whitew', 5.4); H_.append(a)
    if p['sleep'] >= 0: sleepy(c, v(24, 18, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """idle has three sashes. two_*, one_* and none_* are the same moves with fewer. gives: he takes one off."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-30, 98), lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-82, 72), lean=20, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4), dict(la=(-52, 142), ra=(34, 140), eyes='fierce', mouth=.7), dict(la=(-86, 40), ra=(16, 92), lean=22, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1.), dict(lean=-8, eyes='shut'), (dict(la=(-34, 74), ra=(6, 72), eyes='shut'), dict(la=(-26, 78), ra=(-4, 76), eyes='glad')), dict(lean=-7, squash=.80, eyes='shut', la=(-46, 14), ra=(24, 40)), lambda t: dict(nod=1.6 * s(t)))
    for n, w in ((2, 'two'), (1, 'one'), (0, 'none')): F |= {f'{w}_{a}': [q | dict(sashes=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['gives'] = [REST | dict(la=(-22, 84), eyes='shut'), REST | dict(la=(-60, 66), nod=-6)]; F['talk'] = [REST | dict(mouth=.8), REST]; return F
