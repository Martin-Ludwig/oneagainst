"""Soot Mite: a clump of soot with two large eyes. It has never seen its own feet."""
from smallstuff import *
from dustbunny import fuzz

W, H, OX, OY = SIZE = (168, 132, 92, 12)
MATS = STOVE | {'smit': (R('14142c', '2c2c4c', '484c74', '7078a4', 'a4b0d4'), .1, .10), 'smil': (R('3c4068', '6c74a0', 'a4b0d4', 'd4dcf4'), .1, .08)}
REST = BASE | dict(lean=0, la=(-38, 30), ra=(34, 30), step=0., hop=0., cloud=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; y0 = 12 + p['hop']; r = np.array([30, 28 * q, 25]); o = g(0, y0 + 28 * q); k = lambda x, y, z=0.: o + D @ np.array([x * 30, y * 28 * q, z * 25])
    for s in (-1, 1): b = g(12 * s + 8 * p['step'] * s, 3 + p['hop'] * .8, 6); c.tube([k(.36 * s, -.8), b], [2.6], 'smil'); [c.tube([b, b + T @ np.array([-6 + 1 * i, -1.4, 5 - 5 * i])], [2, 1.2], 'smil') for i in range(3)]
    for i in range(int(p['cloud'] * 9)): a = i * 2.4; c.blob(g(-14 - 40 * (i % 3) / 2 + 9 * np.cos(a), 26 + 11 * (i % 4) + 6 * np.sin(a), 24), 6 + 2.4 * (i % 3), 'smit')
    c.blob(o, r, 'smit', R=D); fuzz(c, o, D, r, 'smit', 46, 8, 3, 2.4); [c.tube([k(a, 1.02, .2), k(a * 1.5, 1.34, .2), k(a * 1.5 - .16, 1.52, .2)], [2, 1.6, .7], 'smil') for a in (-.22, .06, .34)]
    e = p['eyes']; W_ = 1.12 if e == 'wide' else 1.
    for s in (-1, 1):
        a, b = -.16 + .42 * s, .14; z = np.sqrt(1 - a * a - b * b) * .96; n = k(a, b, z)
        if e in ('shut', 'glad'): t = 3.2 if e == 'glad' else -3.2; c.tube([n + D @ np.array([-8, 0, 2]), n + D @ np.array([0, t, 3]), n + D @ np.array([8, 0, 2])], [1.2, 1.6, 1.2], 'whitew'); continue
        c.blob(n, (10.4 * W_, (12 if e != 'fierce' else 9) * W_, 4), 'whitew', R=D); c.blob(n + D @ np.array([-3, -1, 3.4]), (4.6, 5.6, 2), 'inkn', R=D); c.blob(n + D @ np.array([-1.4, 1.6, 5.2]), 1.5, 'whitew')
        if e == 'fierce': c.tube([n + D @ np.array([-9 * s, 5, 4]), n + D @ np.array([9 * s, 11, 4])], [2.6, 2], 'smit')
    m = p['mouth']; u = k(-.16, -.36, .92); c.blob(u + D @ np.array([0, 0, 1]), (4, .9 + 4 * m, 1.6), 'inkn' if m > .2 else 'smil', R=D); H_ = []
    for s, a in ((-1, p['la']), (1, p['ra'])): b = g(a[0], a[1] + p['hop'], 20); ends(c, k(.8 * s, -.1, .4), b, 'smil', (2.8, 2.6, 2.4), 'smil', 4.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(.8, 1.3), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], k(-.16, .14, 1))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(squash=.86, la=(-26, 42), eyes='fierce', pos=(8, 0, 0)), dict(lean=16, hop=8., la=(-58, 34), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.5), dict(hop=10., squash=1.08, la=(-34, 80), ra=(34, 80), eyes='wide', mouth=.9), dict(lean=16, hop=4., la=(-56, 30), ra=(20, 56), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., cloud=1.), dict(lean=-12, eyes='shut'), (dict(la=(-17, 34), ra=(8, 34), eyes='shut'), dict(la=(-9, 40), ra=(0, 40), eyes='glad')), dict(squash=.74, eyes='shut', la=(-36, 10), ra=(34, 10)), lambda t: dict(hop=1.4 + 1.4 * s(t)))
    F['feet'] = [REST | dict(lean=16, eyes=e, la=(-34, 18)) for e in ('wide', 'glad')]; return F
