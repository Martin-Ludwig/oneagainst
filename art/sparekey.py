"""Spare Key: he fits the door of a house that was pulled down, and he stands before everything and minds it.

bit: which bit points forward, 1 the one with Tau's sign (a dagger), -1 the one with Riva's (a cog wheel), 0 none is left. turn: 0 to 1 on the way to the other one."""
from smallstuff import *

W, H, OX, OY = SIZE = (228, 206, 122, 12)
MATS = STOVE | {'brassk': (R('4c3414', '8c6424', 'c89c40', 'f0d080', 'fffad4'), 1.1, .04), 'rustk': (R('4c2818', '84482c', 'b87048', 'e0a478'), .2, .10), 'enamT': (R('4c2c14', '8c5828', 'cc9050', 'f4d09c'), .5, .02), 'enamR': (R('84380c', 'c86820', 'f49c44', 'fcd090'), .5, .02), 'signw': (R('c4b8a8', 'f4ecdc', 'ffffff'), .2, .0)}
REST = BASE | dict(lean=0, la=(-46, 58), ra=(44, 58), step=0., hop=0., bit=1, turn=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .82, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(4, p['hop']) + D @ np.array([x, y * q, z], float); B = D @ rot('y', 180 * p['turn'])
    for s in (-1, 1): b = g(4 + 11 * s + 8 * p['step'] * s, 3 + p['hop'] * .7, 6); c.tube([k(5 * s, 14), b], [3], 'inkn'); c.blob(b + T @ np.array([-4, 0, 1]), (9.4, 4.4, 6), 'brassk')
    c.tube([k(0, 12), k(0, 112)], [7.4], 'brassk'); c.blob(k(0, 11), (8, 6, 8), 'brassk'); [c.hull(k(0, y), drum(2.6, r, 24), 'brassk', R=D) for y, r in ((66, 11), (74, 9.4), (106, 12), (113, 9.4))]; [c.tube([k(7.2 * np.cos(a), y, 7.6 * np.sin(a)) for a in (.6, 1.2, 1.9)], [1.5], 'rustk') for y in (88, 95)]
    # the two bits: teeth on both sides of the shaft, each with an enamel sign
    for s, who in ((-1, 1), (1, -1)):
        if p['bit'] == 0: c.tube([k(6 * s, 30), k(10 * s, 33), k(8 * s, 40)], [3, 2, 2.6], 'rustk'); continue
        d = s * p['bit']; K = lambda x, y, z=0.: k(0, y) + B @ np.array([x * d, 0, z], float); m = 'enamT' if who > 0 else 'enamR'; [c.hull(K(17, y), slab(12, 4.6 * q, 5, 1), 'brassk', R=B) for y in (24, 38, 52)]; c.hull(K(12, 38), slab(7, 19 * q, 4.6, 1), 'brassk', R=B)
        for z in (-1, 1):
            o = K(17, 38, 5.6 * z); c.hull(o, drum(1.2, 9.4, 24), m, R=B @ rot('x', 90)); w = lambda x, y: o + B @ np.array([x * d, y, 1.8 * z], float)
            if who > 0: c.tube([w(-5.6, -5.6), w(-3, -3), w(1.6, 1.6)], [.5, 2.2, 2.2], 'signw'); c.tube([w(.2, 4), w(4, .2)], [1], 'signw'); c.tube([w(3, 3), w(5, 5)], [1.2], 'signw')
            else: [c.tube([w(3.4 * np.cos(a), 3.4 * np.sin(a)), w(6 * np.cos(a), 6 * np.sin(a))], [1.3], 'signw') for a in np.arange(0, 6.2, 1.047)]; c.tube([w(3.4 * np.cos(a), 3.4 * np.sin(a)) for a in np.linspace(0, 6.283, 15)], [1.2], 'signw')
    # the bow is his head: a ring with a face in it, and a tag round his neck
    n = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 118) + n @ np.array([x, y, z], float); c.tube([v(25 * np.cos(a), 25 + 23 * np.sin(a)) for a in np.linspace(0, 6.283, 37)], [6.4], 'brassk'); [c.blob(v(x, y), 7.6, 'brassk') for x, y in ((-25, 25), (25, 25), (0, 49))]; c.hull(v(0, 25), drum(4, 20, 30), 'boxp', R=n @ rot('x', 90))
    h = lambda x, y: v(-3 + x, 26 + y, 5); look(c, h, p, 0, 3, 3.4, 8.4, .9); [c.tube([h(4 * s, 12 - (3 if p['eyes'] == 'fierce' else 0)), h(13 * s, 11)], [1.7], 'rustk') for s in (-1, 1)]; [c.tube([h(1.4 * s, -5), h(8 * s, -7.4), h(13 * s, -4)], [2, 2.2, .8], 'rustk') for s in (-1, 1)]; lips(c, h, p, 0, -10, 2.6)
    c.tube([k(8, 112, 6), k(16, 98, 11), k(17, 92, 12)], [.8], 'tealw'); c.hull(k(18, 82, 12), slab(7.4, 9, 1, .6), 'boxp', R=D @ rot('z', 8)); [c.tube([k(18 + 3.6 * np.cos(a), 82 + 3.6 * np.sin(a), 14), k(18 + 5.6 * np.cos(a), 82 + 5.6 * np.sin(a), 14)], [.7], 'headm') for a in np.arange(0, 6.2, .785)]; c.blob(k(18, 82, 13), 2.4, 'headm'); H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 18); ends(c, k(7 * s, 90, 5), b, 'brassk', (3.4, 3, 3), 'whitew', 6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, v(24, 44, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """The moves without an ending show Tau's bit in front, her_* Riva's, bare_* none. turns: from his to hers, her_turns: back. breaks: the last one comes off. steps_aside, talk."""
    P = lambda **k: REST | k; F = acts(REST, dict(la=(-30, 84), lean=-8, eyes='fierce', pos=(8, 0, 0)), dict(la=(-80, 64), lean=15, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4), dict(la=(-50, 132), ra=(46, 130), eyes='fierce', mouth=.7), dict(la=(-82, 36), ra=(20, 88), lean=20, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., hop=5.), dict(lean=-10, eyes='shut', mouth=.4), (dict(la=(-22, 64), ra=(18, 64), eyes='shut'), dict(la=(-14, 68), ra=(10, 68), eyes='glad')), dict(lean=-9, squash=.80, eyes='shut', la=(-46, 14), ra=(46, 14)), lambda t: {})
    for n, w in ((-1, 'her'), (0, 'bare')): F |= {f'{w}_{a}': [q | dict(bit=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['turns'] = [P(turn=t, eyes='shut') for t in (.12, .3, .55, .8, 1.)]; F['her_turns'] = [q | dict(bit=-1) for q in F['turns']]; F['breaks'] = [P(bit=0, eyes='wide', hop=6., mouth=.6), P(bit=0, eyes='wide')]; F['talk'] = [P(mouth=.8, la=(-44, 70)), P()]; F['steps_aside'] = [P(bit=0, ra=(54, 70), la=(-20, 52), eyes='glad')]; return F
