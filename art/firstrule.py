"""The First Rule: a sheet of paper on many thin feet, and still wet at the bottom. One has to win, and one has to lose."""
from smallstuff import *

W, H, OX, OY = SIZE = (226, 208, 118, 12)
MATS = STOVE | {'frp': (R('b8a078', 'ecdcb4', 'fff8e0', 'ffffff'), .05, .03), 'frw': (R('5c80a0', '98bcd0', 'd0e8ec'), 1.2, .0), 'fri': (R('141c3c', '2c3c70', '5c74b0'), .3, .0), 'frn': (R('1c5c8c', '4ca0d0', 'b0e4f8', 'ffffff'), 1.4, .0), 'frs': (R('8c5c14', 'd8a034', 'fce080', 'fffce0'), .4, .0)}
REST = BASE | dict(lean=0, la=(-40, 46), ra=(40, 46), step=0., rows=0., wet=0., smear=0., bend=0.)
WORDS = ((9, 5, 8), (6, 9, 5), (8, 4, 9))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.2, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']
    def k(x, y, z=0.): t = (y - 14) / 84; return g(0, p['hop']) + D @ np.array([x, y * q, z + 5 * np.sin(t * 3 + p['phase'] * 6.283) * (.5 + abs(p['bend'])) - 8 * p['bend'] * t * t], float)
    for i in range(7): x = -24 + 8 * i; w = 3 * np.sin(p['phase'] * 6.283 + i * 1.7); b = g(x * 1.08 + 7 * p['step'] * (-1) ** i, 1.6 + max(0, w) * .8 + p['hop'] * .6, 6 * (-1) ** i); c.tube([k(x, 16), (k(x, 16) + b) / 2 + np.array([2, 0, 0]), b], [1.1], 'fri'); c.blob(b + T @ np.array([-1.6, 0, 1]), (3.6, 1.9, 2.8), 'fri')
    n = 12
    for i in range(n): y = 17.4 + 7 * i; c.hull(k(0, y), slab(31, 3.9 * q, 1.3, .2), 'frw' if i == 0 else 'frp', R=D, new=i < 2)
    [c.blob(k(x, 12.4 - d, 1), (2.4, 3.4 + d * .4, 1.6), 'frn') for x, d in ((-20, 1), (4, 3), (22, 0))]                                       # what still drips
    # rows of writing; the newest one may be wet, and somebody may have wiped it
    for r in range(int(round(p['rows']))):
        x = -25; wet = p['wet'] > .5 and r == int(round(p['rows'])) - 1; y = 47 - 11 * r
        for w in WORDS[r]:
            if x + w * 1.9 > 27: break
            c.tube([k(x + t * w * 1.9, y + (1.3 if j % 2 else -1.3), 2.4) for j, t in enumerate(np.linspace(0, 1, max(3, w)))], [1.5 if wet else 1.2], 'frn' if wet else 'fri'); x += w * 1.9 + 4
        if wet and p['smear'] > .1: c.tube([k(-26, y + 1, 3), k(-26 + 52 * p['smear'], y - 1, 3)], [3.4], 'frw')
    h = lambda x, y: k(-2 + x, 74 + y, 2.6); look(c, h, p, 0, 2, 3.6, 10, .2); lips(c, h, p, 0, -9, 4.4, -.03)
    c.hull(k(0, 98.6, 1), slab(9, 3, 2, .6), 'frs', R=D); c.blob(k(0, 101, 1), (4, 3.4, 2.4), 'frs'); H_ = []                                          # a clip, his only crown
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 13); ends(c, k(30 * s, 56, 0), b, 'fri', (1.6, 1.5, 1.4), 'whitew', 4.6); H_.append(b)
    b = H_[0]; c.tube([b + T @ np.array([3, -6, 3]), b + T @ np.array([-7, 13, 3])], [1.5, 1.2], 'frp'); c.tube([b + T @ np.array([3, -6, 3]), b + T @ np.array([5.4, -10, 3])], [1.4, .4], 'fri')                     # and a pen
    if p['sleep'] >= 0: sleepy(c, k(30, 100, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """r1_ to r3_: so many rows are written and dry. w1 to w3: the newest one is wet, he writes it. s1 to s3: it is wiped. talk, dries: he takes a break."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-7, la=(-26, 66), eyes='fierce', pos=(8, 0, 0), bend=-.6), dict(lean=13, la=(-58, 48), eyes='fierce', pos=(-14, 0, 0), step=1., bend=.8), dict(la=(-42, 86), ra=(42, 86), hop=6., eyes='wide', bend=-.8), dict(lean=18, hop=5., la=(-54, 30), ra=(34, 78), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., bend=1.), dict(lean=-9, eyes='shut', bend=-.8), (dict(la=(-18, 50), ra=(10, 50), eyes='shut'), dict(la=(-11, 54), ra=(4, 54), eyes='glad')), dict(lean=-5, squash=.86, eyes='shut', la=(-38, 12), ra=(38, 12)))
    for r in (1, 2, 3):
        F |= {f'r{r}_{a}': [q | dict(rows=float(r)) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}; F[f'w{r}'] = [REST | dict(rows=float(r), wet=1., la=(x, 52 - 11 * r), eyes='shut', phase=i / 4) for i, x in enumerate((-26, -10, 8, 24))]; F[f's{r}'] = [REST | dict(rows=float(r), wet=1., smear=m, eyes='wide') for m in (.5, 1.)]
    F['talk'] = [REST | dict(mouth=.6, la=(-44, 62)), REST | dict()]; F['dries'] = [REST | dict(eyes='shut', phase=i / 6) for i in range(6)]; return F
