"""The Prompter: a hermit crab in a prompter's box, with reading glasses and the book of this morning.

cue: whose head is on the card he holds up, 'tau' or 'riva'. lost: he has lost his page, and it flies away."""
from smallstuff import *

W, H, OX, OY = SIZE = (272, 192, 146, 12)
MATS = STOVE | {'crab': (R('2c2458', '54489c', '8478cc', 'b8b0f0', 'e8e4ff'), .5, .03), 'boxw': (R('3c1c24', '6c3838', 'a06450', 'd4a078', 'f4d0a8'), .15, .07), 'boxi': (R('100c1c', '20182c', '342840'), 0., .03), 'hairt': (R('140c14', '2c1c24', '4c343c', '74545c'), .1, .10), 'hairr': (R('8c5410', 'd09024', 'f8c848', 'fff0a0'), .2, .04), 'skt': (R('5c3424', '8c5838', 'b88054'), .1, .03), 'skr': (R('bc7c54', 'e8b48c', 'fcdcb8'), .1, .03)}
REST = BASE | dict(lean=0, la=(-52, 46), ra=(44, 40), step=0., cue='', lost=0., book=True)


def head(c, o, F, who):
    """Tau's or Riva's head, as somebody would draw it on a card."""
    q = lambda x, y, z=0.: o + F @ np.array([x, y, z], float)
    if who == 'tau': c.blob(q(0, 3), (11, 10, 2), 'hairt', R=F); c.blob(q(1, -3, 1.4), (6, 6.4, 2), 'skt', R=F); [c.tube([q(x, 6, 2.4), q(x + 1, 10, 2.4)], [1.2], 'goldn') for x in (-4, 1)]
    else: c.tube([q(-6, 5, 0), q(-12, 5, 0), q(-13, -4, 0)], [3, 3, 1.4], 'hairr'); c.blob(q(0, 0), (8.4, 9, 2), 'hairr', R=F); c.blob(q(2, -2.4, 1.4), (6, 6, 2), 'skr', R=F); c.tube([q(-6, 5, 2.6), q(2, 6, 3.6), q(8, 1, 3)], [2, 2.4, 1], 'hairr')
    [c.blob(q(x, -2.4, 3.2), (.9, 1.5, .8), 'inkn') for x in (0, 5)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .94, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, 0) + D @ np.array([x, y * q, z], float)
    # the box: a round hood of boards, open in front, and four legs that carry it
    for s in (-1, 1): [c.tube([k(26 * s, 20, z), g((46 + 4 * i) * s, 24 - 4 * i, z + 4), g((54 - 3 * i + 5 * p['step']) * s, 2, z + 8)], [4.4, 3.8, 1.4], 'crab') for i, z in enumerate((14, 0))]
    c.hull(k(0, 14), slab(44, 8, 24, 2), 'boxw', R=D)
    [c.tube([k(40 * np.cos(a), 22 + 74 * np.sin(a), z) for a in np.linspace(0, np.pi, 25)], [7], 'boxw', new=True) for z in (-18, -8, 2)]; c.blob(k(0, 58, -2), (38, 38, 14), 'boxi', R=D); c.tube([k(43 * np.cos(a), 22 + 79 * np.sin(a), 14) for a in np.linspace(0, np.pi, 25)], [3], 'goldn'); c.hull(k(0, 21, 24), slab(43, 2, 3, .8), 'goldn', R=D)
    # the crab: a body, two eyes on stalks, spectacles low on them
    c.blob(k(-2, 38, 12), (25, 19, 14), 'crab', R=D); n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(-4, 46, 22) + n @ np.array([x, y, z], float); e = p['eyes']; r = 7.4 if e != 'wide' else 8.6
    for s in (-1, 1):
        o = v(11 * s, 24, 4); c.tube([v(8 * s, 2), v(10 * s, 16, 2), o], [3.4, 3, 3], 'crab'); c.blob(o, (r, r * 1.06, 6), 'crab', R=n)
        if e in ('shut', 'glad'): t = 2.4 if e == 'glad' else -2.4; c.tube([o + n @ np.array([-5, 0, 6]), o + n @ np.array([0, t, 7]), o + n @ np.array([5, 0, 6])], [1, 1.4, 1], 'whitew')
        else: c.blob(o + n @ np.array([-1, 0, 3]), (r - 1.6, r - 1, 4.4), 'whitew', R=n); c.blob(o + n @ np.array([-3, -1.6, 6.8]), (2.9, 3.4, 1.4), 'inkn', R=n); e == 'fierce' and c.tube([o + n @ np.array([-7 * s, 3, 7]), o + n @ np.array([7 * s, 8, 6])], [2.2, 1.6], 'crab')
        c.tube([o + n @ np.array([8.6 * np.cos(a), -3.4 + 5.4 * np.sin(a), 8.4]) for a in np.linspace(0, 6.283, 19)], [1.1], 'goldn')
    c.tube([v(-3, 20.6, 13), v(3, 20.6, 13)], [1.1], 'goldn'); h = lambda x, y: v(x, y - 6, 5); lips(c, h, p, 0, -2, 3.6); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])):
        b = g(a[0], a[1], 36); ends(c, k(22 * s, 34, 18), b, 'crab', (5, 4.6, 4.4), 'crab', 7.4, (0, -6, 6)); u = T @ np.array([s * .35, .94, .1]); w = T @ np.array([.94, -s * .35, 0]); H_.append(b)
        [c.tube([b + w * 3.4 * i, b + u * 8 + w * 6.4 * i, b + u * 15 + w * 1.4 * i], [4.2, 4, 1.2], 'crab') for i in (-1, 1)]
    if p['book']: o = H_[1] + T @ np.array([-3, 6, 9]); F = T @ rot('z', -8); [c.hull(o + F @ np.array([9 * s, 0, 0]), slab(9, 12, 1.4, .6), 'plumw', R=F @ rot('y', 16 * s)) for s in (-1, 1)]; [c.hull(o + F @ np.array([8.4 * s, .6, 1.8]), slab(7.6, 10.4, 1, .4), 'papern', R=F @ rot('y', 16 * s)) for s in (-1, 1)]; [c.tube([o + F @ np.array([8 * s - 5, y, 3.4]), o + F @ np.array([8 * s + 4, y, 3.4])], [.6], 'inkn') for s in (-1, 1) for y in (6, 2, -2, -6)]
    if p['lost'] > 0: [c.hull(g(-30 + 26 * i, 84 + 22 * p['lost'] + 9 * (i % 2), 40), slab(7, 9, .8, .3), 'papern', R=T @ rot('z', 26 - 34 * i) @ rot('x', 20)) for i in range(4)]
    if p['cue']: o = H_[0] + T @ np.array([-1, 26, 8]); F = T @ rot('z', 5); c.tube([H_[0], o], [1.4], 'matchw'); c.hull(o + T @ np.array([0, 10, 0]), slab(17, 17, 1.4, 1), 'papern', R=F); c.tube([o + T @ np.array([0, 10, 1.6]) + F @ np.array([x, y, 0.]) for x, y in ((-15, -15), (15, -15), (15, 15), (-15, 15), (-15, -15))], [1], 'tealw' if p['cue'] == 'riva' else 'headm'); head(c, o + T @ np.array([0, 9, 2.6]), F, p['cue'])
    if p['sleep'] >= 0: sleepy(c, k(34, 104, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], v(0, 24, 6))


def frames():
    """tau_, riva_: with the card. lost: he has lost his page. whispers, talk. line: has anybody got my line?"""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-6, la=(-34, 72), eyes='fierce', pos=(8, 0, 0)), dict(lean=9, la=(-84, 46), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-46, 100), ra=(44, 92), eyes='fierce', mouth=.7), dict(lean=11, la=(-80, 28), ra=(30, 70), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., lost=1.), dict(lean=-7, eyes='shut', mouth=.4), (dict(la=(-24, 48), ra=(18, 48), eyes='shut', book=False), dict(la=(-15, 52), ra=(10, 52), eyes='glad', book=False)), dict(lean=-4, squash=.90, eyes='shut', la=(-52, 14), ra=(48, 14), book=False), lambda t: dict(nod=2 * s(t)))
    for w in ('tau', 'riva'): F |= {f'{w}_{a}': [q | dict(cue=w) | (dict(la=(-54, 60)) if a in ('idle', 'hurt') else {}) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['lost'] = [P(lost=t, eyes='wide', mouth=.6, la=(-46, 70), ra=(44, 60), book=False) for t in (.2, .6, 1.)]; F['whispers'] = [P(la=(-26, 58), mouth=.5, nod=5), P(la=(-26, 58), nod=5)]; F['talk'] = [P(mouth=.6, la=(-50, 58)), P()]; return F
