"""The Maitre: a swan with a towel over the wing. He answers the question before one has it, and on his sign stands what one is about to do."""
from threeships import *

W, H, OX, OY = SIZE = (212, 184, 108, 12)
MATS = SHIPS
# neck: how far its head goes forward and up, wing: where the wing with the towel is, sign: 1 he holds it up, 0 he writes a new one, tail: fanned
REST = BASE | dict(lean=0, big=0., neck=(-15, 116), nod=0., wing=(-27, 57), hold=(42, 70), sign=1., tail=1., tilt=0., beak=0., pen=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-22); D = T @ rot('z', p['tilt']); o = g(0, 38 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); hop = p['hop']
    for s in (-1, 1): c.tube([h(6 * s, -14), g(7 * s, 4 + max(hop, 0), 4)], [2.4], 'wine'); a = g(7 * s, 2 + max(hop, 0), 6); c.poly([a + T @ np.array([3, 0, 0.]), a + T @ np.array([-11, -1, -6.]), a + T @ np.array([-13, -1, 1.]), a + T @ np.array([-10, -1, 8.])], 'wine', normal=T @ np.array([0, .8, .6])); [c.tube([a + T @ np.array([2, 1, 0.]), a + T @ np.array([-12, 0, z])], [1.3], 'wine', new=False) for z in (-6., 1., 8.)]
    for i, a in enumerate((26, 44, 62, 80)): d = D @ np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), 0]); c.tube([h(16, 0, -4 + 2 * i), h(20, 2, -4 + 2 * i) + d * 13 * p['tail'], h(20, 2, -4 + 2 * i) + d * 24 * p['tail']], [4, 5.4, 1.2], 'swan')            # a tail like a fan
    c.blob(h(0, 0), (24, 22, 19), 'swan', R=D); c.blob(h(-4, 12), (17, 18, 16), 'swan', R=D, new=False)
    for s in (-1, 1): c.poly([h(4 * s - 5, 22, 17), h(17 * s - 4, 16, 14), h(20 * s - 1, -8, 14), h(8 * s - 3, -14, 20), h(1 * s - 4, 2, 20)], 'tails', normal=D @ np.array([.3 * s, .1, 1])); c.tube([h(14 * s, -10, 10), h(16 * s + 10, -24, 4)], [5.4, 1.6], 'tails')                         # a dress coat with two tails
    [c.blob(h(-4.5, y, 21), 1.2, 'wine') for y in (5, -1, -7)]
    ne = np.array(p['neck'], float); N = bezier([h(-4, 20, 3), h(8, 36, 3), g(ne[0] + 26, ne[1] - 24 + hop, 3), g(ne[0] + 14, ne[1] + 4 + hop, 3), g(ne[0], ne[1] + hop, 3)], 27); c.tube(N, [9.4, 7, 5.6, 5.2, 5.6], 'swan', new=False); bow(c, h(-4, 25, 13), D, 1.15, 'tails', 'wine')
    F = T @ rot('z', p['nod']); m = g(ne[0], ne[1] + hop, 3); k = lambda x, y, z=0.: m + F @ np.array([x, y, z], float); c.blob(m, (10.4, 9, 9), 'swan', R=F); [c.tube([k(4, 6), k(7 + 2 * i, 12 + 2 * i), k(13 + 2 * i, 12 + 3 * i)], [2.4, 1.6, .5], 'swan') for i in range(2)]        # smoothed back
    ob = 12 * p['beak']; Up, Lo = F @ rot('z', -ob * .5 + 8), F @ rot('z', ob + 12); c.tube([k(-8, -1), k(-8, -1) + Up @ np.array([-9, -1.4, 0.]), k(-8, -1) + Up @ np.array([-17, -4.4, 0.])], [4.6, 3.8, 1.8], 'wine'); p['beak'] > .2 and c.tube([k(-7, -4), k(-7, -4) + Lo @ np.array([-12, -2.4, 0.])], [2.6, 1.4], 'wine'); c.blob(k(-9, 3, 1), (4, 3, 5.4), 'ink'); [c.mark(k(-16 + x, -1.4, 5), INK, 5) for x in (0, .7)]
    for s in ((-1, 1) if p['eyes'] == 'wide' else (1,)):                      # an eye that is always half shut
        X = -1 + 7 * (s < 0) * -1; q = lambda x, y: k(X + x, 2.4 + y, 9.4)
        if p['eyes'] in ('shut', 'glad'): [c.mark(q(x, (.3 if p['eyes'] == 'shut' else -.3) * x * x * .5), INK, 8) for x in np.arange(-2.4, 2.5, .5)]
        else: [c.mark(q(x, y), INK, 8) for x in np.arange(-2, 2.1, .5) for y in np.arange(-2, 2.1, .5) if x * x + y * y < 4.6]; c.mark(q(.6, .8), WHITE, 9); p['eyes'] == 'wide' or [c.mark(q(x, 2.4 + (x * .5 if p['eyes'] == 'fierce' else 0)), INK, 9) for x in np.arange(-3.4, 3.5, .5)]
    # the far wing with the sign
    hx_, hy_ = p['hold']; B = g(hx_, hy_ + hop, 6); c.tube(bezier([h(18, 10, 4), h(26, 2, 6), g(hx_ + 2, hy_ - 14 + hop, 6), B], 11), [8, 8, 6, 4.4], 'swan'); [c.tube([B, B + T @ np.array([5 - 3 * i, 7, 1.])], [2.4, 1], 'swan', new=False) for i in range(3)]
    S = T @ rot('z', -4 + p['tilt'] * .5)
    if p['sign'] > .5:
        u = lambda x, y, z=0.: B + S @ np.array([x, y, z], float); c.tube([u(0, -10, 4), u(0, 18, 4)], [1.6], 'maple'); c.hull(u(0, 34, 4), coin(1.6, 19, 34), 'wine', R=S); c.hull(u(0, 34, 6), coin(.8, 16, 34), 'page', R=S); [c.mark(u(16 * np.cos(a) * .8, 34 + 16 * np.sin(a) * .8, 8), -1.6, 3) for a in np.arange(0, 6.283, .05)]
        p['sign'] < 1.5 and [c.mark(u(x + dx, 34 + y + dy, 8), INK, 5) for x, y in [(4 * np.cos(a), 3 + 4 * np.sin(a)) for a in np.arange(-1.2, 3.4, .1)] + [(1.6, -1.4), (1, -2.4), (1, -3.4), (1, -7)] for dx in (0, .7, 1.4) for dy in (0, .7)]                       # the game puts the skill here
    elif p['pen'] > .5: u = lambda x, y, z=0.: B + S @ np.array([x, y, z], float); c.hull(u(2, 8, 5), slab(10, 8, .8, .3), 'page', R=S); [c.mark(u(x, y, 7), -2, 4) for y in (11, 8, 5) for x in np.arange(-5, 8 - (y == 5) * 6, .6)]
    # the near wing, and over it a towel without a crease
    wx, wy = p['wing']; A = g(wx, wy + hop, 20); E = g((wx - 20) / 2 - 4, wy - 13 + hop, 21); c.tube(bezier([h(-11, 11, 14), E, A], 11), [9, 8.6, 5.4], 'swan'); [c.tube([A, A + T @ np.array([-7, 2.4 - 3 * i, 1.])], [2.4, 1], 'swan', new=False) for i in range(3)]
    if p['pen'] > .5: c.tube([A + T @ np.array([-3, -5, 3.]), A + T @ np.array([4, 16, 3.])], [.8, 3], 'rosef' if 'rosef' in MATS else 'sea')
    m_ = A + T @ np.array([6., 3, 7.]); L = lambda t, y, z=0.: m_ + T @ np.array([t, -y + .5 * t * (abs(wy - 57) < 12), z + (3 if y < 1 else 0)])
    c.new(); [c.poly([L(-7 + 3.5 * i, 0), L(-3.5 + 3.5 * i, 0), L(-3.5 + 3.5 * i, 27), L(-7 + 3.5 * i, 27)], 'linen', normal=T @ np.array([(.5, -.3, .4, -.2)[i], .1, 1]), new=False) for i in range(4)]; [c.tube([L(-7, y, .4), L(7, y, .4)], [.8], 'cushion') for y in (20, 23)]
    if p['sleep'] >= 0: sleepy(c, k(12, 16, 4), p['sleep'])
    return f.finish(MATS, A, k(-26, -4), B)


def spot(p):
    """Where the middle of the sign is, seen from the feet, in pixels of the figure: there the game puts the skill that he expects."""
    f, c, T, g = stand(p, SIZE, 1.04, tip=-22); B = g(p['hold'][0], p['hold'][1] + p['hop'], 6); x, y = c.project(B + T @ rot('z', -4 + p['tilt'] * .5) @ np.array([0, 34., 7])); return x - OX, H - y - OY


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-7, 0, 0), tilt=-8, neck=(4, 118), nod=-10, wing=(-18, 80), eyes='fierce', tail=1.2), dict(pos=(12, 0, 0), tilt=10, neck=(-46, 92), nod=16, wing=(-52, 50), eyes='fierce', beak=1.), dict(pos=(-8, 0, 0), hop=5, tilt=-10, neck=(8, 122), nod=-16, wing=(-30, 100), hold=(44, 84), eyes='fierce', tail=1.3), dict(pos=(16, 0, 0), tilt=16, neck=(-58, 70), nod=24, wing=(-60, 40), hold=(34, 80), eyes='fierce', beak=1.6, tail=1.3),
        dict(pos=(-9, 0, 0), tilt=-12, neck=(12, 106), nod=-22, wing=(-34, 70), eyes='wide', beak=1.4, tail=.8), (dict(wing=(-14, 62), hold=(22, 62), sign=0., eyes='glad'), dict(wing=(-3, 62), hold=(8, 62), sign=0., eyes='glad')), dict(hop=-14, squash=.92, neck=(-30, 44), nod=26, wing=(-34, 26), hold=(36, 30), sign=0., eyes='shut', tail=.6), lambda t: dict(neck=(-15 + 1.4 * s(t), 116 + 1.6 * s(t + .2)), hold=(42, 70 + 1.2 * s(t))),
        dict(knows=[dict(neck=(-28, 114), nod=6, beak=q, wing=(-27, 57), hold=(42, 78)) for q in (.8, .2)], write=[dict(sign=0., pen=1., hold=(16, 48), wing=(-9 + q, 60 - q), neck=(-13, 98), nod=22, eyes='shut') for q in (0, 3)], write_hurt=[dict(sign=0., pen=1., pos=(-8, 0, 0), tilt=-10, hold=(20, 54), wing=(-24, 74), neck=(10, 108), nod=-20, eyes='wide', beak=1.3)] * 2, free=[dict(sign=0., hold=(38, 56), wing=(-34, 76), eyes='wide', beak=q, neck=(-14, 120)) for q in (.6, .1)]))
    return F
