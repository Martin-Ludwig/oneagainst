"""Old Fluff: a ball of dust as old as the ship, with spectacles. Eleven single socks hang on him, and he knows every one by name.

size: 1 to 4. The moves without an ending are the second size, s1_, s3_ and s4_ the others. held: how much he puts his arms round the socks."""
from smallstuff import *
from dustbunny import DUST, fuzz

W, H, OX, OY = SIZE = (264, 212, 136, 12)
MATS = STOVE | DUST | {'glsg': (R('7ca4c4', 'b8dcec', 'f0fcff'), 1.4, .0)}
REST = BASE | dict(lean=0, la=(-60, 40), ra=(54, 40), step=0., size=2, sway=0., hug=0., roll=0.)
SIZES = {1: .62, 2: .80, 3: .98, 4: 1.14}
# where each sock hangs: angle on the front, how far out, two colours, one tilt
SOCKS = [(-172, .74, 'tealw', 'whitew', 8), (-148, .98, 'mustw', 'plumw', -6), (-122, .96, 'plumw', 'whitew', 6), (-97, .90, 'leafw', 'mustw', -5), (-70, .94, 'navyw', 'headm', 4), (-44, .96, 'whitew', 'tealw', -8), (-18, .92, 'headm', 'navyw', 8), (8, .84, 'plumw', 'mustw', -6), (32, .86, 'leafw', 'whitew', 10), (150, .88, 'navyw', 'whitew', -10), (62, .92, 'mustw', 'tealw', 12)]


def sock(c, o, F, a, b, k=1.):
    """A sock that hangs by its opening: stripes, a heel, a foot that points to the left."""
    q = lambda x, y, z=0.: o + F @ (np.array([x, y, z]) * k); c.tube([q(0, 0), q(0, -10), q(-1, -17)], [4.8 * k, 4.5 * k, 4.8 * k], a); c.tube([q(-1, -17), q(-7, -20), q(-11, -20.6)], [4.8 * k, 4.6 * k, 4 * k], a, new=False)
    c.hull(q(0, 0), drum(2.2 * k, 5.8 * k, 14), b, R=F); [c.tube([q(-4.4, y, 2.6), q(0, y, 4.9), q(4.4, y, 2.6)], [1.1 * k], b) for y in (-6, -11)]; c.blob(q(-12, -20.6, 1), (3.6 * k, 4 * k, 4 * k), b)


def draw(p):
    f, c, T, g = stand(p, SIZE, .90, tip=-8); D = T @ rot('z', p['lean']); u = SIZES[p['size']]; q = p['squash']; r = np.array([54 * u, 50 * u * q, 40 * u]); o = g(0, 8 + 50 * u * q); k = lambda x, y, z=0.: o + D @ (np.array([x * 54, y * 50 * q, z * 40]) * u)
    for s in (-1, 1): b = g(24 * s * u + 8 * p['step'] * s, 4, 10); c.blob(b + T @ np.array([-4, 0, 3]), (13, 6, 9), 'tealw' if s < 0 else 'mustw')
    B = D @ rot('z', p['roll']); c.blob(o, r, 'dusty', R=B); fuzz(c, o, B, r, 'dusty', 52, 6 * u + 2, 4, 2.6); [c.tube([k(x, y, .93 * np.sqrt(max(.05, 1 - x * x - y * y)) + .04), k(x + .10, y + .07, .93 * np.sqrt(max(.05, 1 - x * x - y * y)) + .12), k(x + .20, y - .01, .86 * np.sqrt(max(.05, 1 - x * x - y * y)) + .06)], [1.4], 'dustl') for x, y in ((-.62, .56), (.34, .62), (.60, .30), (-.76, .10), (.2, -.30), (-.28, -.44), (.44, -.12), (-.50, -.22))]
    for i, (a, d, m, n, t) in enumerate(SOCKS): a = np.radians(a); x, y = d * .92 * np.cos(a), d * .80 * np.sin(a) + .16; z = np.sqrt(max(.08, 1 - x * x - y * y)); sock(c, k(x, y, z) + D @ np.array([0, 0, 3.]), D @ rot('z', t + 6 * np.sin(p['sway'] * 6.283 + i)), m, n, .74 + .26 * u)
    # an old face: brows of dust, spectacles, a moustache
    e = .52 + .40 * u; h = lambda x, y: o + D @ (np.array([(-9 + x / u * e) , 15 + y / u * e, 40.6 * np.sqrt(max(.1, 1 - ((-9 + x / u * e) / 54) ** 2 - ((15 + y / u * e) / 50) ** 2))]) * u)
    G = lambda x, y, z=3.: h(x, y) + D @ np.array([0, 0, z]); [c.blob(h(10.6 * s, 2), (7.6 * e, 8 * e, 2), 'whitew', R=D) for s in (-1, 1)]; look(c, lambda x, y: G(x, y, 1.6), p, 0, 1, 3 * e, 10.6, .3)
    for s in (-1, 1): c.tube([G(10.6 * s + 9.4 * np.cos(a), 2 + 9.6 * np.sin(a), 4) for a in np.linspace(0, 6.283, 21)], [1.5], 'goldn')
    c.tube([G(-1.6, 4, 5), G(1.6, 4, 5)], [1.4], 'goldn'); y_ = 16 if p['eyes'] != 'fierce' else 14; [c.tube([G(4 * s, y_ - (3 if p['eyes'] == 'fierce' else 0), 2), G(11 * s, y_ + 2, 3), G(20 * s, y_ - 1, 1)], [2.6 * e, 3.6 * e, 1.4 * e], 'whitew') for s in (-1, 1)]
    lips(c, lambda x, y: G(x, y, 2), p, 0, -15, 4.4); [c.tube([G(1 * s, -8, 3), G(9 * s, -11, 4), G(19 * s, -8, 1)], [3 * e, 3.4 * e, 1 * e], 'whitew') for s in (-1, 1)]; c.blob(G(0, -6, 4), (3.6 * e, 3 * e, 3 * e), 'dustl'); H_ = []
    for s, w in ((-1, p['la']), (1, p['ra'])): b = g(w[0] * (.45 + .68 * u), w[1] * (.35 + .8 * u), 40 * u + 8); ends(c, k(.88 * s, -.02, .4), b, 'dusty', (6.4, 5.8, 5.4), 'whitew', 7.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(.8, 1.06), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """talk. hugs: arms round his children. rolls: aside, and the way is free."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-40, 78), lean=-6, eyes='fierce', pos=(8, 0, 0)), dict(la=(-84, 52), lean=10, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.5), dict(la=(-52, 116), ra=(52, 114), eyes='fierce', mouth=.7), dict(la=(-82, 30), ra=(28, 74), lean=15, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1.), dict(lean=-8, eyes='shut', mouth=.4), (dict(la=(-26, 52), ra=(20, 52), eyes='shut'), dict(la=(-18, 56), ra=(13, 56), eyes='glad')), dict(lean=-4, squash=.80, eyes='shut', la=(-58, 14), ra=(56, 14)), lambda t: dict(sway=t))
    for n in (1, 3, 4): F |= {f's{n}_{a}': [q | dict(size=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['talk'] = [P(mouth=.7, la=(-54, 58)), P()]; F['hugs'] = [P(la=(-34, 30), ra=(28, 28), eyes='glad'), P(la=(-30, 32), ra=(24, 30), eyes='shut')]; F['rolls'] = [P(roll=a, lean=l, pos=(x, 0, 0), eyes='wide', step=1.) for a, l, x in ((0, -8, 0), (-14, -14, 12), (-26, -10, 24), (-34, 0, 34))]; return F
