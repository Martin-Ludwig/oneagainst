"""The Hour Candle: a thick candle with a stroke for every hour. She gives every guest one evening, and she gets shorter from it.

burnt: 0 to 1, how much of her is gone. She sits on a saucer with a lace edge, and she bends when she looks under the table."""
from smallstuff import *

W, H, OX, OY = SIZE = (250, 220, 138, 12)
MATS = STOVE | {'waxc': (R('c08c64', 'ecc89c', 'fcecc8', 'fffaf0', 'ffffff'), .3, .02), 'waxh': (R('8c4c10', 'd08824', 'f4bc4c', 'fce498'), .3, .02), 'waxd': (R('d8a47c', 'fcdcb4', 'fff8e4', 'ffffff'), .5, .0), 'stri': (R('9c4c1c', 'd88034', 'f8b868'), .1, .0), 'sauc': (R('3c5488', '6c8cc0', 'acc8e8', 'f0f8ff'), .5, .03), 'glow_': (R('f8942c', 'fcc854', 'fff0a0', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, la=(-52, 54), ra=(52, 48), step=0., hop=0., burnt=0., bend=0., flame=1., drips=0)


def draw(p):
    f, c, T, g = stand(p, SIZE, .98, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; top = 96 - 42 * p['burnt']; o = g(0, p['hop'])
    def k(x, y, z=0.): e = p['bend'] * (max(y - 30, 0) / 90) ** 1.6; return o + D @ np.array([x - 46 * e, y * q - 16 * e, z], float)
    for s in (-1, 1): b = g(11 * s + 8 * p['step'] * s, 3.4 + p['hop'] * .7, 8); c.tube([k(9 * s, 14), b], [3], 'inkn'); c.blob(b + T @ np.array([-3, 0, 1]), (8, 4, 5.6), 'goldn')
    # a saucer with a lace edge and a ring to carry it by, and on it the hours, one above the other
    c.tube([k(40 + 9 * np.cos(a), 20 + 9 * np.sin(a), 0) for a in np.linspace(0, 6.283, 17)], [2.6], 'sauc'); c.hull(k(0, 15), drum(3, 32, 40, 40), 'sauc', R=D); [c.blob(k(40 * np.cos(a), 18, 40 * np.sin(a)), 3.2, 'whitew', new=i % 2 == 0) for i, a in enumerate(np.linspace(0, 6.283, 21)[:-1])]
    n = int(np.ceil((top - 18) / 13)); hh = (top - 18) / n
    for i in range(n): y = 18 + hh * (i + .5); e = p['bend'] * (max(y - 30, 0) / 90) ** 1.6; c.hull(k(0, y), drum(hh / 2 + .3, 33 - .6 * i, 36), 'waxh' if i % 2 else 'waxc', R=D @ rot('z', 40 * e))
    e = p['bend'] * (max(top - 30, 0) / 90) ** 1.6; Q = D @ rot('z', 40 * e); m = lambda x, y, z=0.: k(0, top) + Q @ np.array([x, y, z], float)
    # the rim is as uneven as the evening was long
    c.tube([m(29 * np.cos(a), 2 + 3 * np.sin(3 * a + 1), 29 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [4.6], 'waxd'); c.hull(m(0, 1), drum(1, 26, 28), 'stri', R=Q)
    for a, l in ((-1.5, 20), (-.75, 11), (.75, 26), (1.4, 14), (2.4, 20), (3.6, 16)): x, z = 32 * np.sin(a), 32 * np.cos(a); c.tube([m(x * .94, 2, z * .94), m(x * 1.04, -l * .6, z * 1.04), m(x * 1.04, -l, z * 1.04)], [4.6, 3.6, 4.8], 'waxd')
    w = m(0, 12); c.tube([m(0, 0), w], [1.8], 'inkn')
    if p['flame']: t = p['phase'] * 6.283; u = p['flame']; c.blob(w + T @ np.array([0, 8 * u, 0]), (10 * u, 10 * u, 9 * u), 'glow_'); c.tube([w + T @ np.array([0, 11 * u, 0]), w + T @ np.array([1.6 * np.sin(t), 22 * u, 0]), w + T @ np.array([3.4 * np.sin(t), 31 * u, 0])], [8.4 * u, 4.6 * u, .8], 'glow_', new=False)
    fy = max(top - 40, 33) - 14; fy = -(top - max(top - 34, 34)); h = lambda x, y: m(-3 + x, fy + y, 33 - .02 * (x - 3) ** 2); look(c, h, p, 0, 1, 3.8, 8, .4); [c.tube([h(s * 5, 11 - (3 if p['eyes'] == 'fierce' else 0)), h(s * 13, 13)], [1.8, 1.], 'walnut') for s in (-1, 1)]; lips(c, h, p, 0, -9, 3.6); [c.blob(h(13 * s, -6), (3.4, 2.4, 1), 'coralw' if 'coralw' in MATS else 'stri') for s in (-1, 1)]; H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): sh = 50 if p['burnt'] < .75 else 40; b = g(e[0], e[1] + p['hop'] - 14 * p['burnt'], 26); ends(c, k(32 * s, sh, 4), b, 'waxd', (4.4, 4, 3.8), 'whitew', 5.8); H_.append(b)
    for i in range(round(p['drips'])): c.blob(g(-58 - 12 * i, 40 - 9 * i + 6 * (i % 2), 10), (3.6, 4.8, 3.4), 'waxd')
    if p['sleep'] >= 0: sleepy(c, k(34, top + 16, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """b1_, b2_, b3_: shorter and shorter. bends: she looks under the table. enjoys: ten minutes left. talk."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-7, la=(-34, 86), eyes='fierce', pos=(10, 0, 0), flame=1.2), dict(lean=11, bend=.5, la=(-72, 50), eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.4, drips=2), dict(la=(-46, 116), ra=(46, 114), hop=4., eyes='fierce', mouth=.8, flame=1.4), dict(lean=13, bend=1., hop=3., la=(-66, 34), ra=(36, 92), eyes='shut', mouth=1., pos=(-14, 0, 0), step=1., flame=1.5, drips=4), dict(lean=-8, eyes='shut', flame=.7), (dict(la=(-22, 60), ra=(16, 60), eyes='shut'), dict(la=(-13, 64), ra=(8, 64), eyes='glad')), dict(lean=-4, squash=.94, eyes='shut', la=(-46, 26), ra=(46, 26), flame=.55, burnt=.9), lambda t: dict(phase=0.) if False else dict(lean=.8 * s(t)))
    for n, b in ((1, .3), (2, .6), (3, .88)): F |= {f'b{n}_{a}': [q | dict(burnt=b) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['bends'] = [P(bend=b, eyes='wide', la=(-58, 40)) for b in (.4, .9, 1.2, 1.2)]; F['enjoys'] = [P(burnt=.88, eyes='glad', phase=t, la=(-40, 60)) for t in (0., .5)]; F['talk'] = [P(mouth=.6, la=(-46, 70)), P()]; return F
