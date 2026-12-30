"""The Knot of Bands: a ball made of forty rubber bands. They have never spent a day apart, and one of them is new.

thin: 1 it is stretched long before it lets go. gap: 1 it stands open."""
from smallstuff import *

W, H, OX, OY = SIZE = (252, 206, 130, 12)
BANDS = {'b1': (R('5c2410', 'a04c1c', 'dc843c', 'f8b878', 'ffe0b8'), .2, .03), 'b2': (R('103c44', '1c6c70', '34a49c', '7cd8c4', 'd0f8e8'), .2, .03), 'b3': (R('5c4010', 'a4781c', 'e0b43c', 'f8dc80', 'fff8cc'), .2, .03), 'b4': (R('1c2c58', '34508c', '5c80c0', '98b8e4', 'dcecfc'), .2, .03), 'b5': (R('34184c', '5c307c', '8c58b0', 'bc90d4', 'e8ccf4'), .2, .03), 'corek': (R('3c1c34', '6c3048', 'a8505c', 'e88c74'), .0, .05), 'newb': (R('24643c', '44a45c', '88dc7c', 'd4fcb0'), .4, .0)}
MATS = STOVE | BANDS
REST = BASE | dict(lean=0, la=(-64, 40), ra=(60, 40), step=0., hop=0., thin=0., gap=0., sway=0.)
SPIN = [(np.random.default_rng(300 + i).uniform(0, 180), np.random.default_rng(400 + i).uniform(-62, 62), np.random.default_rng(500 + i).uniform(-.30, .30)) for i in range(15)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .90, tip=-8); D = T @ rot('z', p['lean']); t, gp = p['thin'], p['gap']; rx, ry, rz = 42 - 17 * t + 4 * gp, (42 + 21 * t - 3 * gp) * p['squash'], 36 - 14 * t; o = g(0, 8 + ry + p['hop']); k = lambda x, y, z=0.: o + D @ np.array([x * rx, y * ry, z * rz], float)
    for s in (-1, 1): b = g(18 * s * (1 - .3 * t) + 8 * p['step'] * s, 4 + p['hop'] * .7, 8); c.tube([k(.4 * s, -.8), b], [4], 'b2' if s < 0 else 'b1'); c.blob(b + T @ np.array([-4, 0, 1]), (10, 5, 7), 'inkn')
    c.blob(o, (rx * .93, ry * .93, rz * .93), 'corek', R=D)
    for i, (a, tilt, off) in enumerate(SPIN):
        if gp: a, tilt, off = 90 + (a - 90) * .16, tilt * .3, (.38 + .1 * (i % 5)) * (-1) ** i
        K = rot('z', a + 6 * p['sway'] * (-1) ** i) @ rot('x', tilt); r = np.sqrt(1 - off * off); P = [K @ np.array([r * np.cos(u), off, r * np.sin(u)]) for u in np.linspace(0, 6.283, 33)]; P = [k(q[0] * 1.01, q[1] * 1.01, q[2] * 1.01) for q in P]; c.tube(P, [4.9 - 1.0 * t], 'b%d' % (i % 5 + 1))
    # the new one sticks out, and it is nervous
    u = p['sway']; c.tube([k(.52, .74, .4), k(.86, 1.10 + .04 * u, .3), k(1.12, 1.0, .3), k(.96, .70, .4), k(.70, .60, .5)], [2.3], 'newb')
    if gp: [c.tube([k(.1 * j - .14, .1 + .16 * j, 1.04), k(.3 * j - .5, -.16 + .1 * j, 1.16), k(.2, -.3 * j, 1.02)], [2.2], m) for j, m in ((0, 'b3'), (1, 'b1'))]
    F_ = lambda x, y: k((-7 + x) / rx, .16 + y / ry, 0) + D @ np.array([0, 0, rz * np.sqrt(max(.1, 1 - ((-7 + x) / rx) ** 2 - (.16 + y / ry) ** 2)) + 5.4]); e = 1 - .18 * t; [c.blob(F_(10 * s * e, 3), (7.4 * e, 8.4, 2.4), 'whitew', R=D) for s in (-1, 1)]; look(c, lambda x, y: F_(x, y) + D @ np.array([0, 0, 2.6]), p, 0, 2, 3.2, 10 * e, .2); c.tube([F_(-5, -11 - 1.4 * p['mouth']), F_(0, -13 - 4 * p['mouth']), F_(5, -11 - 1.4 * p['mouth'])], [1.6, 1.6 + 2.6 * p['mouth'], 1.6], 'inkn'); H_ = []
    for s, w in ((-1, p['la']), (1, p['ra'])): b = g(w[0], w[1] + p['hop'], 24); ends(c, k(.92 * s, .04, .3), b, 'b1' if s < 0 else 'b4', (3.8, 3.4, 3.4), 'whitew', 6.6); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(.9, 1.1), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], F_(0, 0))


def frames():
    """stretches: thin, for two seconds. lets_go: it jumps back. opens: a costly blow came in between, it lies open. holds: it has something to hold again."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(la=(-42, 74), lean=-7, eyes='fierce', pos=(8, 0, 0)), dict(la=(-86, 50), lean=12, eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.5), dict(la=(-52, 112), ra=(50, 110), eyes='fierce', mouth=.6, thin=.5), dict(la=(-84, 28), ra=(32, 74), lean=17, eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., hop=6.), dict(lean=-9, eyes='shut', mouth=.4), (dict(la=(-26, 48), ra=(20, 48), eyes='shut'), dict(la=(-17, 52), ra=(12, 52), eyes='glad')), dict(lean=-4, squash=.78, eyes='shut', la=(-62, 14), ra=(60, 14)), lambda t: dict(sway=.5 * s(t)))
    F['stretches'] = [P(thin=a, la=(-40, 60 + 40 * a), ra=(36, 60 + 40 * a), sway=b, eyes='wide') for a, b in ((.6, 0), (1., .3), (1., -.3), (1., .3))]; F['lets_go'] = [P(squash=.84, mouth=1., eyes='fierce', la=(-90, 46), ra=(84, 46)), P(squash=1.06, la=(-80, 40), ra=(74, 40), mouth=.5)]; F['opens'] = [P(gap=1., eyes='wide', mouth=.6, la=(-70, 24), ra=(66, 24), sway=b) for b in (.2, -.2)]; F['talk'] = [P(mouth=.8), P()]; F['holds'] = [P(la=(-20, 34), ra=(12, 32), eyes='glad')]; return F
