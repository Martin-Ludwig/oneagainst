"""The Concerned Goose: she asks how one is, and she brings the answer along. Under one wing is a casserole, and with the other she pats.

A large white goose with a headscarf that is knotted below her beak. Her neck does the asking: it bends, and her head comes much too close."""
from whiteside import *

W, H, OX, OY = SIZE = (194, 164, 104, 12)
MATS = QUIET | {'goosew': (R('6c7ca8', 'a8b4d4', 'dce4f4', 'fcfcff', 'ffffff'), .1, .05), 'beakc': (R('8c4418', 'cc7424', 'f4a83c', 'fcd078', 'fff0c0'), .3, .04)}
REST = BASE | dict(tilt=0., lean=0, neck=(-22, 116), la=(-40, 58), pot=1., offer=0., flap=0., worry=1.)


def pot_(c, P, D, k=1.):
    m = lambda x, y, z=0.: P + D @ (np.array([x, y, z], float) * k); [c.hull(m(0, y, 0), drum(1.6 * k, r * k, 22), 'mintc', R=D, new=y == 0) for y, r in ((0, 13), (3, 15), (6, 16), (9, 16.4), (12, 16.6))]; [c.tube([m(16 * s, 10, -3), m(21 * s, 10.6, 0), m(16 * s, 10, 4)], [1.8 * k], 'icing_') for s in (-1, 1)]
    [c.hull(m(0, y, 0), drum(1.2 * k, r * k, 22), 'mintc', R=D, new=y == 15) for y, r in ((15, 17), (17, 14), (19, 9))]; c.blob(m(0, 21.6, 0), 2.8 * k, 'icing_'); c.new(); [c.blob(m(-2 + 3 * np.sin(i), 27 + 6 * i, 0), (3.4 * k, 4 * k, 3 * k), 'icing_', new=False) for i in range(2)]


def draw(p):
    f, c, T, g = stand(p, SIZE, .86, tip=-20); G = facing(c); h = lambda x, y, z=0.: g(x, y, z)
    for s, x in ((-1, -8), (1, 14)):                                 # wide feet, turned a little inwards
        c.tube([h(x, 24, 4 * s), h(x - 1, 6, 5 * s)], [3.4], 'beakc'); c.poly([h(x - 1, 6, 5 * s), h(x - 17, 2, 5 * s + 10), h(x - 20, 2, 5 * s), h(x - 15, 2, 5 * s - 9)], 'beakc', normal=(0, 1, .3)); [c.tube([h(x - 1, 5, 5 * s), h(x - 19 + 2 * abs(z / 8), 2.4, 5 * s + z)], [2.6, 1.8], 'beakc', new=False) for z in (-9, 0, 10)]
    # her body is a cushion that ends in a point behind
    c.new(); S = bezier([h(-16, 50, 0), h(-14, 28, 0), h(24, 30, 0), h(58, 60, 0)], 22); [c.blob(q, (r, r * .98, r * .92), 'goosew', new=False) for q, r in zip(S, np.interp(np.linspace(0, 1, len(S)), (0, .2, .5, .8, 1), (20, 27, 28, 17, 5)))]
    [c.tube([h(46 + 3 * i, 56 + 2 * i, z), h(66 + 2 * i, 72 + 5 * i, z)], [5, 1.4], 'goosew') for i, z in enumerate((-5, 0, 5))]
    # the neck, and at its end a head that wants to know it exactly
    nx, ny = p['neck']; b, e_ = h(-20, 58, 2), h(nx, ny, 10); c.tube(bezier([b, h(-34 + .1 * nx, 80, 4), h(nx + 16, ny - 24, 6), e_], 14), [15, 11.4, 9.6, 9.4], 'goosew'); D = T @ rot('z', p['tilt']); k = lambda x, y, z=0.: e_ + D @ np.array([x, y, z], float)
    c.blob(k(0, 4, 0), (17, 16, 14.6), 'goosew', R=D)
    # beak: broad, and mostly open
    m = p['mouth']; c.blob(k(-18, 1 + m, 7), (11, 4.2, 7), 'beakc', R=D @ rot('z', 6 - 10 * m)); c.blob(k(-16, -4 - 3.4 * m, 7), (8.6, 3, 5.6), 'beakc', R=D @ rot('z', 8 + 16 * m)); [c.mark(k(-24, 3.6 + m, 11 + z), INK, 8) for z in (0, .6)]
    # the headscarf, with dots, and its knot below the beak
    c.blob(k(5, 7, -2), (16.4, 17, 15.6), 'mauve', R=D); c.tube([k(-7, 20, 8), k(-4, 13, 13.4), k(-1, 4, 15.4), k(-3, -6, 14), k(-8, -12, 9)], [3.6], 'mauve'); c.tube([k(-7, 20, 8), k(-12, 19, 0)], [3.6], 'mauve', new=False); [c.blob(k(-9 + 4 * s, -15 - 2 * abs(s), 10), (5, 3.4, 2.6), 'mauve', R=D @ rot('z', 34 * s)) for s in (-1, 1)]
    for a in range(10): u = np.array([np.sin(a * 2.4) * .8, np.cos(a * 1.7) * .7, .72]); u /= np.linalg.norm(u); q = k(7 + 15.4 * u[0] * .8, 7 + 16.6 * u[1], -2 + 15.6 * u[2]); [c.mark(q + G @ np.array([x, y, 1.0]), hexc('fce8f4'), 5) for x in np.arange(-1.2, 1.3, .5) for y in np.arange(-1.2, 1.3, .5) if np.hypot(x, y) < 1.4 and u[0] > -.2]
    look(c, lambda x, y: k(-6.4 + x * .86, 9 + y, 15 - .10 * abs(x)), 6, p['eyes'], (2.3, 3.4), worry=p['worry'] * 1.2, lid=.12)
    # one wing holds the casserole
    of_ = p['offer']; P = lerp(h(20, 38, 32), h(-52, 58, 24), of_); p['pot'] > .5 and pot_(c, P, G if of_ > .5 else T, 1.)
    def wing(a, b, drop, new=True, z=0): c.new(); q = bezier([a, lerp(a, b, .5) + G @ np.array([6, drop, 8]), b], 14); [c.blob(x, (9.4 * (1 - .45 * t), 13 * (1 - .4 * t), 5.4), 'goosew', new=False) for x, t in zip(q, np.linspace(0, 1, len(q)))]; d = b - q[-4]; d /= np.linalg.norm(d); sd = np.cross(G[:, 2], d); [c.tube([b, b + d * (15 - 2 * abs(j)) + sd * 5.4 * j], [4, 2.2], 'goosew', new=False) for j in (-1, 0, 1)]; return b + d * 14
    if of_ > .5: wing(h(6, 62, 22), P + G @ np.array([22, 6, 6]), -8)
    else: wing(h(6, 60, 24), h(24, 38, 48), 6)
    A = wing(h(-22, 60, 20), g(p['la'][0], p['la'][1], 26), 10 * p['flap'] - 6)
    if p['sleep'] >= 0: sleepy(c, k(12, 22, 6), p['sleep'])
    return f.finish(MATS, A, A, P)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(lean=-7, neck=(-6, 122), la=(-30, 86), pos=(6, 0, 0)), dict(lean=8, neck=(-52, 98), la=(-66, 60), pos=(-14, 0, 0), mouth=1.), dict(neck=(-16, 130), la=(-44, 100), flap=1., eyes='wide', mouth=1., squash=1.03), dict(lean=12, neck=(-60, 82), la=(-72, 40), pos=(-20, 0, 0), mouth=1.), dict(lean=-9, neck=(0, 112), eyes='shut', la=(-34, 44)),
             (dict(la=(-46, 74), mouth=.6), dict(la=(-40, 52), mouth=0.)), dict(neck=(-40, 62), tilt=8, eyes='shut', la=(-42, 24), squash=.84), lambda t: dict(neck=(-22 + 4 * s(t), 116 + 2 * s(2 * t)), tilt=5 * s(t + .1)))
    F['pats'] = [REST | dict(neck=(-46, 104), la=(-70, 74 - 16 * (i % 2)), tilt=9, eyes='glad' if i % 2 else 'open', mouth=.5 * (i % 2)) for i in range(4)]; F['offers'] = [REST | dict(offer=1., neck=(-34, 118), tilt=8 + 3 * i, mouth=.6 * i, la=(-68, 48)) for i in range(2)]; F['asks'] = [REST | dict(neck=(-60, 94), tilt=-14 + 5 * i, mouth=.8 * i) for i in range(2)]; F['glad'] = [REST | dict(eyes='glad', worry=0., neck=(-22, 118 + 2 * i), mouth=.4 * i) for i in range(2)]; return F
