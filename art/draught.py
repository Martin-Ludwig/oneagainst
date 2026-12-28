"""Draught: a bit of cold air that has put on a nightcap out of dust. It has no feet, only a thin end that gets in under every door."""
from threeships import *

W, H, OX, OY = SIZE = (166, 142, 86, 12)
MATS = SHIPS | {'gust': (R('4868a8', '7ca0d4', 'b0d4f0', 'e0f4ff', 'ffffff'), .4, .08)}
# puff: how full its cheeks are, blow: how hard it blows, sway: where the body bends, duck: how low the head is
REST = BASE | dict(lean=0, big=0., puff=0., blow=0., sway=0., duck=0., curl=0., la=(-24, 32), lb=(26, 34))


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.1, tip=-14); q = p['sway']; hy = 58 - p['duck'] + p['hop']
    S = bezier([(24, 2, 0), (-2, 1, 4), (-20, 9, 0), (14 - q, 20 + .2 * hy, -4), (16 + q, hy * .72, 0), (0, hy - 6, 0)], 67); c.new()
    for i, v in enumerate(S): u = i / 66; c.blob(g(*v), (1.4 + 9 * u ** 1.3, 1.4 + 6.6 * u, 1.6 + 8 * u ** 1.3), 'gust', new=False)                                           # a ribbon of wind, wider and wider
    for w, z in ((-1, 6), (1, 6)):                                            # and lines in it that go the same way
        for v, n in zip(S[12:-9:2], S[14::2]): m = lambda t: g(*(lerp(np.array(v), np.array(n), t) + (0, w * 3.2, z + 3))); [c.mark(m(t), 1.6 if w > 0 else -1, 6) for t in np.linspace(0, 1, 5)]
    F = T @ rot('z', q * .3 + p['curl']); h = lambda x, y, z=0.: g(0, hy) + F @ np.array([x, y, z], float); k = p['puff']
    c.blob(h(0, 0), (16 + 2 * k, 14 + k, 13), 'gust', R=F); [c.blob(h(9.4 * s - 1, -4, 7), (6 + 2.4 * k, 5.4 + 2 * k, 5), 'gust', R=F, new=False) for s in (-1, 1)]
    e = lambda x, y: h(x - 2, 2.6 + y, 13); eyes(c, e, 6, p['eyes'])
    if p['blow'] > 0:                                                         # it blows to where the heroes stand
        c.blob(h(-4, -6.4, 13), (3.6, 3.6, 2), 'cover')
        for i, y in enumerate((-10, -5, 0)):
            L = 30 * p['blow'] + 8 * (i % 2); c.tube(bezier([h(-13, y + 2, 10), h(-20, y + 6, 10), h(-24 - L * .5, y - 5, 10), h(-26 - L, y + 3 * i - 4, 10)], 11), [2.2, 1.8, .5], 'gust')
    elif k > .4: c.blob(h(-2, -5.4, 14), (2, 1.7, 1.4), 'cover')
    else: smile(c, lambda x, y: e(x, y - 7), p['mouth'], 2.6)
    # the cap: grey dust, a hem like a roll, and at its end a ball of fluff
    for i, t in enumerate(np.linspace(0, 6.283, 17)[:-1]): c.blob(h(14 * np.cos(t), 10 + 1.4 * np.cos(t), 10.6 * np.sin(t)), (4.2, 3.6, 4), 'dusty', new=i == 0)
    C = bezier([h(0, 11), h(3, 27), h(17, 32 + 4 * q * .1), h(27 + 5 * k, 20 - 8 * p['blow'])], 13); c.tube(C, [13, 10.4, 6, 3], 'dusty', new=False); c.blob(C[-1], 5.4, 'fleece'); r = np.random.default_rng(3)
    for i in range(20): t, a = r.uniform(.05, .8), r.uniform(-1.2, 1.2); v = C[int(t * 12)] + F @ np.array([(11 - 9 * t) * np.sin(a), 0, (11 - 9 * t) * np.cos(a)]); [c.mark(v + F @ np.array([x, .4 * x, 0]), 1.4 if i % 2 else -1.4, 4) for x in (0, .8, 1.6)]
    for x, y, z in ((-23, 22, 0), (31, 44, -4), (-15, 36, -4)): c.blob(g(x + q, y + hy - 40), (1.6, 1.3, 1.3), 'dusty')
    if b: [c.tube([h(x, 7, 11), h(x, 7 - l, 12)], [2.2, .3], 'crystal') for x, l in ((-12, 9), (12, 8))]; [c.tube([h(x, -11, 9), h(x, -13 - l, 9)], [2.8, .4], 'crystal') for x, l in ((-9, 7), (-4, 12), (1, 15), (6, 11), (10, 6))]      # the coldest one has a beard
    hands = [c.tube(bezier([g(-6 * np.sign(v[0]) * -1, hy - 16, 6), g(v[0] * .8, hy - 24, 8), g(v[0], v[1] - 6 + hy - 40 + 8, 10), g(v[0] * 1.02, v[1] + hy - 40 + 12, 10)], 9), [4, 4.4, 1.4], 'gust') or g(v[0], v[1] + hy - 32, 10) for v in (p['la'], p['lb'])]
    if p['sleep'] >= 0: sleepy(c, h(20, 34, 4), p['sleep'])
    return f.finish(MATS, hands[0], h(-26, -6, 10), hands[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-6, 0, 0), puff=1., sway=8, curl=-8, eyes='shut', la=(-22, 42), lb=(24, 44)), dict(pos=(8, 0, 0), blow=.7, sway=-7, curl=8, eyes='fierce', la=(-32, 26), lb=(20, 26)), dict(pos=(-9, 0, 0), puff=1.7, sway=14, hop=9, curl=-14, eyes='shut', la=(-20, 50), lb=(26, 52)), dict(pos=(10, 0, 0), blow=1.2, sway=-12, duck=8, curl=10, eyes='fierce', la=(-34, 20), lb=(28, 46)),
        dict(pos=(-9, 2, 0), sway=16, curl=-20, eyes='shut', mouth=1., la=(-32, 46), lb=(30, 48)), (dict(la=(-14, 54), lb=(14, 54), eyes='glad'), dict(la=(-5, 56), lb=(5, 56), eyes='glad')), dict(duck=36, sway=6, curl=-10, eyes='shut', la=(-30, 26), lb=(30, 26)), lambda t: dict(sway=5 * s(t), hop=1.5 * s(t + .3), curl=3 * s(t + .1)))
