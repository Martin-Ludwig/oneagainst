"""Overtime: a brass steam whistle with a flat cap and a shovel. She should whistle when work is over, but one more thing has to be done first.

coal: how often she has shoveled, 0 to 5: she glows from below. steam: she whistles."""
from smallstuff import *

W, H, OX, OY = SIZE = (290, 214, 154, 12)
MATS = STOVE | {'whis': (R('5c3414', 'a4681c', 'e0a838', 'fce08c', 'fffce0'), 1.1, .03), 'whio': (R('8c3410', 'd4641c', 'f89838', 'ffd078', 'fff4c0'), .9, .03), 'capt': (R('28303c', '465464', '748498', 'acbcc8'), .05, .07), 'shov': (R('2c3044', '545c78', '8c98b4', 'd0d8e8'), .7, .04), 'stea': (R('a8b0c8', 'e0e4f0', 'ffffff'), .0, .02), 'embr': (R('e06820', 'fca438', 'ffe078', 'fffcd0'), 'glow')}
REST = BASE | dict(lean=0, la=(-46, 48), ra=(44, 48), step=0., hop=0., coal=0, steam=0., shovel=(16., 1.), load=False, cap=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .98, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float); n = p['coal']
    for s in (-1, 1): b = g(15 * s + 10 * p['step'] * s, 5 + p['hop'] * .7, 8); c.tube([k(13 * s, 22), b], [4.8], 'capt'); c.blob(b + T @ np.array([-4, 0, 1]), (11, 5.4, 7.4), 'walnut')
    # a boiler below, a waist with a mouth that is cut out, a bell on top
    c.hull(k(0, 34), drum(16, 28, 40, 24), 'whio' if n >= 4 else 'whis', R=D); [c.hull(k(0, y), drum(2.4, r, 40), 'walnut' if y < 40 else 'whis', R=D) for y, r in ((18, 29), (50, 25.6))]
    c.hull(k(-3, 33, 24), drum(3, 9.6, 26), 'shov', R=D @ rot('x', 82)); c.hull(k(-3, 33, 27), drum(1.2, 7.4, 26), 'embr' if n else 'sootw', R=D @ rot('x', 82)); [c.tube([k(-3 + 3.4 * i, 26.6, 28.6), k(-3 + 3.4 * i, 39.6, 28.6)], [.8], 'shov') for i in (-1, 0, 1)]
    m = D @ rot('z', p['nod']); v = lambda x, y, z=0.: k(0, 54) + m @ np.array([x, y, z], float)
    c.hull(v(0, 27), drum(26, 22, 40, 23), 'whio' if n >= 3 else 'whis', R=m); c.hull(v(0, 54), drum(2.2, 24.4, 40), 'whis', R=m)
    c.hull(v(-14, 7.6, 14), slab(12, 3.4, 9, 1), 'sootw', R=m @ rot('y', -40)); c.tube([v(20, 20, 6), v(31, 26, 6), v(31, 42, 6)], [2.6, 2.4, 2], 'whis'); c.tube([v(31, 42, 6), v(37, 52, 6)], [1.4], 'mustw')
    h = lambda x, y: v(-5 + x, 30 + y, 22.6 - .024 * (x - 5) ** 2); look(c, h, p, 0, 2, 3.8, 8.4, .4); lips(c, h, p, 0, -10, 4)
    # the cap
    t = p['cap']; A = m @ rot('z', -20 * t); o = v(4 * t, 57 + 9 * t); w = lambda x, y, z=0.: o + A @ np.array([x, y, z], float); c.blob(w(2, 5), (27, 9.4, 25), 'capt', R=A); c.hull(w(-21, 0, 6), slab(12, 1.6, 15, 1), 'capt', R=A @ rot('z', 12)); c.blob(w(2, 14), 2.4, 'capt'); [c.tube([w(2, 14.2), w(2 + 24 * np.cos(a), 5, 22 * np.sin(a))], [.8], 'capt') for a in (.6, 1.6, 2.6)]
    if p['steam']: [c.blob(v(-30 - 11 * i, 12 + 8 * i + 5 * np.sin(i * 2 + 6 * p['steam']), 16), (7 + 2.4 * i, 6 + 2 * i, 7), 'stea') for i in range(5)]; [c.blob(v(31 + 4 * i, 48 + 11 * i, 6), 5 + 1.6 * i, 'stea') for i in range(3)]
    H_ = []
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(e[0], e[1] + p['hop'], 26 if s < 0 else 16); ends(c, k(24 * s, 48, 6), b, 'capt', (4.6, 4.2, 4), 'mustw', 6); H_.append(b)
    a, on = p['shovel']
    if on > .5:
        S = T @ rot('z', a); o = H_[0] + T @ np.array([0, 0, 5]); u = lambda x, y, z=0.: o + S @ np.array([x, y, z], float); c.tube([u(0, -34), u(0, 26)], [2], 'walnut'); c.tube([u(-6, -35), u(6, -35)], [2.2], 'walnut'); c.hull(u(0, 36), slab(10, 12, 2, 1.6), 'shov', R=S); c.hull(u(0, 37, 2), slab(7, 9, .8, .6), 'shov', R=S)
        if p['load']: [c.blob(u(x, y, 5), 4.6, 'embr' if i % 2 else 'sootw') for i, (x, y) in enumerate(((-4, 32), (4, 34), (0, 41), (-5, 42), (5, 42)))]
    if p['sleep'] >= 0: sleepy(c, v(28, 74, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """c1_ to c5_ before the poses of a fight: how much coal is in. shovels: one more. whistles: that was the end of the shift. home: without a shovel, her cap in the hand. talk."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-8, la=(-30, 82), shovel=(24., 1.), load=True, eyes='fierce', pos=(10, 0, 0)), dict(lean=12, la=(-66, 46), shovel=(86., 1.), eyes='fierce', pos=(-16, 0, 0), step=1., mouth=.4), dict(la=(-46, 104), ra=(46, 100), shovel=(-74., 1.), eyes='fierce', mouth=.8), dict(lean=14, hop=4., la=(-62, 34), ra=(34, 84), shovel=(98., 1.), eyes='shut', mouth=1., pos=(-18, 0, 0), step=1., load=True), dict(lean=-8, eyes='shut', mouth=.4, cap=.4), (dict(la=(-20, 50), ra=(14, 50), eyes='shut', shovel=(16., 0.)), dict(la=(-12, 54), ra=(7, 54), eyes='glad', shovel=(16., 0.))), dict(lean=-5, squash=.88, eyes='shut', la=(-46, 14), ra=(44, 14), shovel=(-84., 1.), cap=.3), lambda t: dict(nod=1.5 * s(t)))
    for n in (1, 2, 3, 4, 5): F |= {f'c{n}_{a}': [q | dict(coal=n) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt')}
    F['shovels'] = [P(la=(-56, 26), shovel=(120., 1.), load=True, lean=8, coal=1), P(la=(-34, 34), shovel=(64., 1.), load=True, coal=2), P(la=(-26, 36), shovel=(30., 1.), coal=3)]; F['whistles'] = [P(steam=t, hop=4 * t, eyes='wide', cap=.5 + .5 * t, coal=5, la=(-50, 70), ra=(48, 70), shovel=(34., 1.)) for t in (.4, 1., .7)]; F['stands'] = [P(eyes='shut', steam=.2), P(eyes='shut', nod=2)]; F['home'] = [P(shovel=(0., 0.), la=(-30, 34), ra=(28, 34), eyes=e) for e in ('glad', 'open')]; F['talk'] = [P(mouth=.6, la=(-50, 52)), P()]; return F
