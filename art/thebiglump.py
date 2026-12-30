"""The Big Lump: three hundred grains of salt that got damp and stuck together. They only meant to hold hands for a minute."""
from kitchenfolk import *
import saltcellar

W, H, OX, OY = SIZE = (290, 216, 148, 14)
MATS = saltcellar.MATS | {'saltb': (R('5c74a0', '8ca4c8', 'bcd0e8', 'ecf4fc'), .3, .04)}
REST = BASE | dict(lean=0, la=(-66, 48), ra=(66, 48), step=0., loose=0.)
G = []; _r = np.random.default_rng(12)
for i in range(46):
    a = i * 2.4; y = 1 - 2 * (i + .5) / 46; e = np.sqrt(1 - y * y); G.append((e * np.cos(a), y, e * np.sin(a), 11 + 5 * _r.random(), _r.uniform(-40, 40), _r.uniform(-30, 30)))


def draw(p):
    """loose: how far the grains have let go of each other."""
    f, c, T, g = stand(p, SIZE, 1.1, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); L = 1 + .5 * p['loose']
    for s in (-1, 1): b = g(22 * s + 8 * p['step'] * s, 8 + p['hop'] * .6, 6); c.hull(b, slab(12, 8, 10, 2), 'saltb', R=rot('y', 14 * s))
    if p['loose'] < .5: c.blob(k(0, 66), (42, 44 * q, 32), 'saltb')
    small = []
    for i, (x, y, z, r, u, v) in enumerate(G):
        if z < -.45: continue
        o = k(46 * x * L, max(66 + 47 * y * L, 12), 34 * z * L); c.hull(o, slab(r * .82, r * .82, r * .82, 1.8), 'salt' if i % 3 else 'saltb', R=D @ rot('z', u) @ rot('y', v))
        if z > .25 and i % 5 == 2 and abs(x) > .4: small.append((o, r))
    # one of them speaks for everybody, two or three others look on
    c.hull(k(-4, 78, 40), slab(23, 20 * q, 8, 3), 'salt', R=D @ rot('z', 4)); h = lambda x, y: k(-5 + x, 81 + y, 49); look(c, h, p, 0, 1, 5.4, 11, .1); lips(c, h, p, 0, -11, 5, -.1)
    for o, r in small: [c.dot(o + np.array([s * 2.6, 1, r + 1.]), 2, 3, INK) for s in (-1, 1)]
    for x, y in ((-30, 34), (4, 26), (32, 40), (34, 92), (-34, 104)): [c.tube([k(x + s * 2, y, 34), k(x + s * 7, y + 3, 38)], [1.4, 1.8], 'cap_') for s in (-1, 1)]; [c.blob(k(x + s * 7.4, y + 3.4, 39), 2.6, 'whitew') for s in (-1, 1)]
    H_ = arms(c, k, g, p, 'salt', 42, 66, 8, (6, 5.4, 5), 'salt', 9., 26)
    if p['sleep'] >= 0: sleepy(c, k(34, 112, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """breaks: they let go of each other, four steps, then leave it out."""
    f = lambda **k: REST | k; F = moves(REST, 86, 112, 46, sway=lambda t: dict(lean=1.6 * np.sin(6.283 * t))); F['breaks'] = [f(loose=.1, eyes='wide'), f(loose=.3, eyes='wide', mouth=.6), f(loose=.6, eyes='glad'), f(loose=.9, eyes='glad', la=(-76, 40), ra=(76, 40))]; F['talk'] = [f(mouth=.5), REST]; return F
