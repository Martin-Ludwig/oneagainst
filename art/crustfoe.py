"""Crust: the hard end of a loaf. She used to be on the outside, and it made her tough. Her arms are crossed whenever she does not need them."""
from smallstuff import *

W, H, OX, OY = SIZE = (176, 144, 98, 12)
MATS = STOVE | {'crum': (R('a8743c', 'd8a868', 'f0d098', 'fcecc8', 'fffbec'), .03, .08), 'crus': (R('4c2414', '84441c', 'b86c2c', 'dc9c50', 'f8d090'), .3, .07), 'crud': (R('8c5c30', 'b88448', 'd8a868'), .03, .06)}
REST = BASE | dict(lean=0, la=(12, 42), ra=(-20, 34), step=0., hop=0., cross=True)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for s in (-1, 1): b = g(12 * s + 7 * p['step'] * s, 3, 4); c.tube([k(11 * s, 18), b], [3.8], 'crus'); c.blob(b + T @ np.array([-3, 0, 1]), (8.4, 4, 5.6), 'inkn')
    # a slice with a thick dark back: round on top, two shoulders
    A = [(-24, 12), (24, 12), (25, 44), (30, 56), (28, 70), (17, 79), (0, 82), (-17, 79), (-28, 70), (-30, 56), (-25, 44)]
    for z, m, e in ((-9, 'crus', 1.05), (-4, 'crus', 1.08), (1, 'crus', 1.07), (6, 'crus', 1.04)): P = [k(x * e, 47 + (y - 47) * e, z) for x, y in A]; c.tube(P + [P[0]], [5], m, new=z == -9)
    c.hull(k(0, 34), slab(23, 23 * q, 9.4, 1), 'crum', R=D); c.poly([k(x, y, 9.6) for x, y in A], 'crum', normal=tuple(D @ np.array([0, 0, 1.]))); r = np.random.default_rng(7)
    for i in range(20): x, y = r.uniform(-22, 22), r.uniform(17, 75); (abs(x + 4) < 16 and 45 < y < 72) or c.blob(k(x, y, 10), (r.uniform(1, 2.6), r.uniform(.8, 1.8), .6), 'crud', R=D)
    h = lambda x, y: k(-4 + x, 58 + y, 10.4); look(c, h, p, 0, 2, 3, 8, .9); lips(c, h, p, 0, -7, 3.6, -.3); [c.tube([h(13.4 * s, 8.4), h(4.6 * s, 9.4 - (1.4 if p['eyes'] != 'glad' else 0))], [1.4, 1.8], 'crus') for s in (-1, 1)]; H_ = []
    X_ = p['cross']
    for s, e in ((-1, p['la']), (1, p['ra'])):
        b = g(e[0], e[1] + p['hop'], 19 if X_ and s > 0 else 16)
        if X_: c.tube([k(27 * s, 48, 3), k(25 * s, 37, 14), b], [4.6, 4.4, 4.2], 'crus'); c.blob(b, 5.6, 'whitew')
        else: ends(c, k(27 * s, 48, 3), b, 'crus', (4.6, 4.2, 4), 'whitew', 5.8)
        H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(28, 88, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    F = acts(REST, dict(lean=-12, la=(-24, 58), ra=(38, 40), eyes='fierce', pos=(8, 0, 0)), dict(lean=16, la=(-62, 44), ra=(34, 50), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4), dict(la=(-42, 88), ra=(42, 86), eyes='fierce', mouth=.7), dict(lean=19, hop=5., la=(-64, 24), ra=(20, 66), eyes='shut', mouth=1., pos=(-16, 0, 0), step=1.), dict(lean=-11, eyes='shut', la=(-34, 40), ra=(36, 40)), (dict(la=(-22, 44), ra=(14, 44), eyes='shut'), dict(la=(-15, 48), ra=(7, 48), eyes='glad')), dict(lean=-5, squash=.84, eyes='shut', la=(-40, 12), ra=(40, 12)))
    for n, L in F.items(): F[n] = [q | dict(cross=n == 'idle') for q in L]
    return F
