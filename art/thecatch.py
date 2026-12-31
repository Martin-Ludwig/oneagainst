"""The Catch: a large anglerfish with a bow tie. He bows to the net that caught him, for today he is the catch of the day."""
from kitchenfolk import *

W, H, OX, OY = SIZE = (330, 246, 176, 14)
MATS = FOOD | {'fisk': (R('14304c', '24547c', '3c80a0', '6cb0c0', 'b4e0dc'), .5, .04), 'fisl': (R('1c4c6c', '3c84a0', '64b4b8', 'a4dcc4', 'f4f8d0'), .6, .04), 'fisd': (R('101830', '1c2c50', '2c446c', '446488', '6888a8'), .3, .04), 'bely': (R('7c94a4', 'bcd0cc', 'f0f0d8', 'ffffff'), .3, .03), 'finn': (R('5c3468', '9c609c', 'd49cc4', 'f8d4e4'), .3, .04), 'maw': (R('241430', '3c2044', '5c3058', '7c4468'), .0, .02), 'lmpo': (R('fcc050', 'fce088', 'fff8c8', 'ffffff'), .2, .0), 'lmpd': (R('3c4458', '5c6880', '8894a8', 'b8c4d0'), .8, .0), 'bowt': (R('3c2c54', '785ca0', 'b898d8', 'ecdcfc'), .4, .03), 'comb': (R('8c5418', 'd09434', 'f8cc68', 'fffce4'), .7, .02)}
REST = BASE | dict(lean=0, la=(-58, 44), ra=(56, 50), step=0., lamp=0, wag=0., salt=0, comb=0, seat=0)


def draw(p):
    """lamp: 0 it shines on him, 1 on the audience in front of him, 2 it is out, 3 it flickers. salt: he floats in grains. comb: he has one in his hand. seat: he sits on a chair."""
    f, c, T, g = stand(p, SIZE, .99, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; up = 14 if p['salt'] else 0; k = lambda x, y, z=0.: g(0, p['hop'] + up) + D @ np.array([x, y * q, z], float); w = p['wag']; L = int(p['lamp']); m = ('fisl', 'fisk', 'fisd', 'fisk')[L]
    # the tail stands on the floor, two fins are his feet
    if p['seat']: c.hull(g(2, 14, -2), slab(28, 2.4, 18, 1), 'woo_'); [c.tube([g(x, 14, z), g(x * 1.1, 0, z)], [2.4], 'woo_') for x in (-22, 26) for z in (-12, 12)]; c.hull(g(33, 44, -4), slab(2.4, 32, 17, 1), 'woo_')
    for s in (-1, 1): b = k(17 * s + 9 * p['step'] * s, 5, 10) if not p['seat'] else k(-24 + 8 * s, 6, 14); c.tube([k(12 * s, 26, 4), b], [5, 4], m); c.hull(b + np.array([-4, -.6, 2]), slab(11, 2.4, 8, 1.4), 'finn', R=rot('y', -10 * s))
    c.tube([k(40, 48, -6), k(58, 46 + w, -8), k(72, 52 + 2 * w, -8)], [15, 9, 5], m); [c.hull(k(82, 52 + 2 * w + 11 * s, -8), slab(14, 7, 2, 1.6), 'finn', R=D @ rot('z', 40 * s)) for s in (-1, 1)]
    c.blob(k(4, 68), (47, 44 * q, 38), m); c.blob(k(-4, 48, 9), (38, 26 * q, 30), 'bely'); [c.hull(k(12 + 13 * i, 112 - 4 * i + .6 * w, -4), slab(8, 11 - 2 * i, 2, 1.8), 'finn', R=D @ rot('z', -24 - 10 * i)) for i in (0, 1)]
    # a wide mouth with a few small teeth, and he smiles with it
    o = 1. + .7 * p['mouth']; h = lambda x, y: k(-12 + x, 62 + y, 57 - .012 * x * x - .006 * y * y); c.poly([h(x, 3 - (1 - (x / 27) ** 2) * 6) for x in np.linspace(-27, 27, 13)] + [h(x, 3 - (1 - (x / 27) ** 2) * (9 + 11 * o)) for x in np.linspace(27, -27, 13)], 'maw', normal=D @ np.array([0, 0, 1.])); [c.hull(h(x, -.6 - (1 - (x / 27) ** 2) * 6) + D @ np.array([0, 0, 1.]), slab(1.9, 2.8, 1., .8), 'whitew', R=D) for x in (-18, -9, 0, 9, 18)]
    e = lambda x, y: k(-12 + x, 86 + y, 38 - .016 * x * x); [c.blob(e(13.6 * s, 2) - D @ np.array([0, 0, 3.]), (9.6, 10, 6), 'whitew') for s in (-1, 1)]; look(c, lambda x, y: e(x, y) + D @ np.array([0, 0, 4.]), p, -1.5, 1, 4.4, 13.6, .1)
    # a bow tie below his mouth
    n = k(-12, 33, 43); [c.hull(n + D @ np.array([8 * s, 0, 0]), slab(7, 5.6, 2, 1.4), 'bowt', R=D @ rot('z', 12 * s)) for s in (-1, 1)]; c.blob(n + D @ np.array([0, 0, 2.]), (3.4, 3.4, 2.4), 'bowt')
    # the lamp on its stalk
    P = {0: [(6, 110), (-2, 134), (-26, 146), (-42, 136)], 1: [(6, 110), (-8, 132), (-44, 142), (-74, 122)], 2: [(6, 110), (2, 128), (-22, 130), (-36, 112)]}[0 if L == 3 else L]; c.tube([k(x + (w if i > 1 else 0), y, 6 + 6 * i) for i, (x, y) in enumerate(P)], [3, 2.4, 2, 1.8], m); x, y = P[-1]; b = k(x + w, y - 6, 26); c.blob(b, (9, 9.6, 9), 'lmpd' if L >= 2 else 'lmpo'); c.hull(b + np.array([0, 9, 0]), drum(1.8, 5, 16), 'gold_')
    H_ = arms(c, k, g, p, m, 40, 58, 10, (4.4, 4, 4), 'finn', 7.4, 34)
    if p['comb']: v = H_[1] + np.array([-5, 5, 5]); c.hull(v, slab(9, 1.8, 1, .4), 'comb', R=rot('z', -30)); [c.tube([v + rot('z', -30) @ np.array([x, -1, 0]), v + rot('z', -30) @ np.array([x, -6, 0])], [.6], 'comb') for x in np.arange(-7, 8, 2.8)]
    if p['salt']: [c.hull(k(a, 8 + 5 * np.sin(i), 26), slab(3, 3, 3, .5), 'whitew', R=rot('y', 40 * i)) for i, a in enumerate((-36, -18, 0, 18, 36))]
    if p['sleep'] >= 0: sleepy(c, k(30, 122, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], e(0, 0))


def frames():
    """Without a prefix his lamp shines on himself. f_: on the audience, d_: it is out. flickers: one second before it turns. floats: salt holds him up, with f_ and d_ as well. bows, combs, looks: is anybody still there, tells: on his chair."""
    f = lambda **k: REST | k; F = moves(REST, 92, 122, 46, sway=lambda t: dict(wag=3 * np.sin(6.283 * t))); base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}
    for n, l in (('f_', 1), ('d_', 2)): F |= {n + a: [q | dict(lamp=l) for q in v] for a, v in base.items()}
    F['flickers'] = [f(lamp=3), f(lamp=0), f(lamp=3), f(lamp=1)]; F['floats'] = [q | dict(salt=1) for q in base['idle']]; F['f_floats'] = [q | dict(salt=1, lamp=1) for q in base['idle']]; F['d_floats'] = [q | dict(salt=1, lamp=2) for q in base['idle']]
    F['bows'] = [f(lean=14, la=(-40, 40), eyes='shut'), f(lean=26, la=(-24, 40), ra=(60, 74), eyes='shut'), f(lean=14, la=(-40, 40), eyes='glad')]; F['combs'] = [f(comb=1, ra=(28, 116), eyes='shut'), f(comb=1, ra=(36, 110), eyes='glad')]; F['looks'] = [f(lamp=2, eyes='wide', la=(-46, 88)), f(lamp=2, eyes='wide', la=(-46, 88), mouth=.4)]; F['tells'] = [f(seat=1, hop=12, la=(-62, 70), mouth=.5, eyes='glad'), f(seat=1, hop=12, la=(-56, 58), ra=(60, 74))]; F['talk'] = [f(mouth=.6), REST]; return F
