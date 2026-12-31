"""Salt Cellar: a large shaker with a stern face. All the salt of the sea is in him, and he has counted every grain, twice."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (330, 212, 174, 14)
MATS = FOOD | {'salt': (R('8494b8', 'bccce4', 'e8f0fc', 'ffffff'), .25, .04), 'glsb': (R('2c5470', '4c84a4', '7cb4cc', 'c4e4f0'), .9, .0), 'cap_': (R('283050', '4c5c84', '7888b0', 'a8b8d8', 'e4ecfc'), .9, .02)}
REST = BASE | dict(lean=0, la=(-48, 52), ra=(48, 48), step=0., full=.8, pour=0., count=0)


def draw(p):
    """full: how much salt is left. pour: he trickles, 0 to 1. count: a grain between two fingers."""
    f, c, T, g = stand(p, SIZE, 1.08, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    feet(c, k, g, p, 'cap_', 14, 14, 3.4); c.hull(k(0, 18), drum(5, 27, 8), 'cap_', R=D); c.hull(k(0, 64), drum(42, 25, 8, 20), 'glsb', R=D); top = 24 + 74 * p['full']; c.hull(k(0, (24 + top) / 2, 2.4), drum((top - 24) / 2, 24.6, 8, 24.6 - 5 * p['full']), 'salt', R=D)
    c.hull(k(0, 108), drum(4, 22.4, 24), 'cap_', R=D); c.blob(k(0, 113), (22, 19 * q, 22), 'cap_'); [c.dot(k(17 * np.sin(b) * np.cos(a), 113 + 18.6 * np.cos(b) * q, 21 * np.sin(b) * np.sin(a) + .6), 2, 2, INK) for a, b in ((1.57, .5), (.6, .62), (2.5, .62), (1.1, .25), (2.1, .25))]
    h = lambda x, y: k(-2 + x, 74 + y, 26.4 - .006 * x * x); look(c, h, p, 0, 2, 5, 10, -.3); lips(c, h, p, 0, -10, 5, -.35); [c.tube([h(s * 2.4, 11.6), h(s * 9, 14)], [1.6], 'cap_') for s in (-1, 1)]
    H_ = arms(c, k, g, p, 'cap_', 24, 66, 6, (3.4, 3, 2.8), 'whitew', 5.4, 26)
    if p['count']: c.hull(H_[0] + np.array([-4, 7, 3]), slab(2, 2, 2, .4), 'salt', R=rot('y', 30))
    if p['pour']:
        r = np.random.default_rng(3); a = np.radians(p['lean']); o = k(0, 131)
        for i in range(int(26 * p['pour'])): t = r.random(); s = 1 if a < 0 else -1; c.blob(o + np.array([s * (4 + 22 * t) + r.uniform(-5, 5), 8 * t - 96 * t * t, r.uniform(12, 26)]), (2.6, 2.6, 2.6), 'whitew')
    if p['sleep'] >= 0: sleepy(c, k(24, 126, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """l_ in front of every pose: he has lost a good part of it. counts, trickles: somebody shook him, thanks: that was a good shake."""
    f = lambda **k: REST | k; F = moves(REST, 78, 106, 50, sway=lambda t: dict(lean=1.6 * np.sin(6.283 * t))); base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}; F |= {f'l_{a}': [q | dict(full=.4) for q in v] for a, v in base.items()}
    F['counts'] = [f(count=1, la=(-32, 84), eyes='open'), f(count=1, la=(-32, 86), eyes='shut', mouth=.3)]; F['trickles'] = [f(lean=17, pour=.7, eyes='wide', mouth=.8, full=.6, la=(-50, 80), ra=(52, 78)), f(lean=-16, pour=1., eyes='wide', mouth=1., full=.5, la=(-50, 78), ra=(52, 80)), f(lean=14, pour=.8, eyes='shut', mouth=.6, full=.45, la=(-52, 76), ra=(50, 76))]; F['thanks'] = [f(full=.12, eyes='glad', la=(-22, 60), ra=(20, 60)), f(full=.12, eyes='shut', la=(-22, 60), ra=(20, 60), lean=8)]; F['talk'] = [f(mouth=.5), REST]; return F
