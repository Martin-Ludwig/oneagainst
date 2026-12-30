"""The Crowd: a heap of hats with forty arms. Nobody ever sees a face, and it was always on that side."""
from smallstuff import *

W, H, OX, OY = SIZE = (280, 196, 142, 12)
MATS = STOVE | {'ha': (R('1c2c50', '34507c', '6888b0', 'b0cce0'), .15, .03), 'hb': (R('6c3c1c', 'a86c34', 'e0a860', 'fcdca4'), .15, .06), 'hc': (R('24544c', '3c8878', '7cc4a8', 'd0f4dc'), .15, .03), 'hd': (R('5c3468', '8c589c', 'c090cc', 'ecccf0'), .15, .03), 'he': (R('a08038', 'e0c060', 'fce8a0', 'fffce4'), .1, .10), 'hs': (R('14142c', '28284c', '3c4070'), .0, .0), 'ga': (R('8c5838', 'c08858', 'ecc098'), .1, .0), 'gb': (R('4c2c20', '7c4c34', 'ac7450'), .1, .0), 'gc': (R('c0b8c8', 'f4f0f4', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, step=0., up=.45, side=0., flag=0.)
HATS = [(-38, 8, 10, 'bowler', 'ha'), (-14, 6, 20, 'straw', 'he'), (14, 7, 20, 'cap', 'hc'), (40, 8, 8, 'top', 'hd'), (-28, 27, 6, 'top', 'hb'), (0, 28, 14, 'bowler', 'hd'), (28, 27, 7, 'straw', 'he'), (-15, 47, 4, 'cap', 'ha'), (15, 47, 6, 'bowler', 'hc'), (0, 65, 2, 'top', 'ha')]


def hat(c, o, D, kind, m, k=1.):
    u = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); h = {'bowler': 9, 'straw': 6, 'cap': 6, 'top': 15}[kind] * k; w = {'bowler': 13, 'straw': 12, 'cap': 13, 'top': 11}[kind] * k; b = {'bowler': 17, 'straw': 22, 'cap': 14, 'top': 17}[kind] * k
    c.hull(u(0, 1), drum(1.4, b, 28), m, R=D)
    if kind in ('bowler', 'cap'): c.blob(u(0, 2), (w, h * 1.7, w), m, R=D, new=True); kind == 'cap' and (c.hull(u(-10 * k, 1.4, 5), slab(11 * k, 1.1, 8 * k, .8), m, R=D), c.blob(u(0, 2 + h * 1.7), 2.2, 'he'))
    else: c.hull(u(0, 1 + h), drum(h, w, 26, w * (1.08 if kind == 'top' else .92)), m, R=D)
    c.hull(u(0, 4.2 * k), drum(1.9 * k, w + .7, 26), 'he' if m != 'he' else 'hd', R=D)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.16, tip=-8); D = T @ rot('z', p['lean']); q = p['squash']; ph = p['phase'] * 6.283; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x + p['side'] * y * .34, y * q, z], float)
    for i in range(8): x = -45 + 13 * i; b = g(x + 5 * p['step'] * (-1) ** i, 2.4 + p['hop'] * .5, 12 * (-1) ** i); c.blob(b + T @ np.array([-2, 0, 1]), (6.4, 3.2, 4.6), ('hb', 'ha', 'hd')[i % 3])
    c.blob(k(0, 24, -6), (47, 24, 18), 'hs'); c.blob(k(0, 46, -6), (30, 26, 14), 'hs')                                                       # what is under the hats is only dark
    A = []
    for i in range(20):                                                                          # those of the back row wave as well
        s = -1 if i % 2 else 1; j = i // 2; a = np.radians(16 + 15.4 * j); r0, r1 = 27, 27 + (17 + 21 * p['up']) * (1 + .12 * np.sin(ph + i * 2.1)); a2 = a + .10 * np.sin(ph + i * 1.3); o = k(s * (12 + 18 * np.cos(a)), 26 + 32 * np.sin(a), -4 + 4 * (i % 3)); e = o + D @ np.array([s * np.cos(a2) * r1 * .82 + p['side'] * 13, np.sin(a2) * r1 * .82, 2 + 3 * (i % 3)]); m = ('ga', 'gb', 'gc')[(i * 2 + j) % 3]; c.tube([o, (o + e) / 2 + D @ np.array([0, -3, 2]), e], [2.7, 2.5, 2.2], ('ha', 'hb', 'hc', 'hd')[i % 4]); c.blob(e, 3.7, m); [c.tube([e, e + D @ np.array([s * np.cos(a2) * 5 + d, np.sin(a2) * 5 + 1.6, .4])], [1.3, 1.1], m, new=False) for d in (-2.4, 0, 2.4)]; A.append(e)
    for i, (x, y, z, kind, m) in enumerate(HATS): hat(c, k(x, y + 3 + 1.6 * p['up'] * np.sin(ph + i * 1.9), z), D @ rot('z', 7 * np.sin(i * 2.3) - 8 * p['side'] * (i % 2)), kind, m)
    if p['flag']: e = A[6] if p['side'] > 0 else A[7]; c.tube([e, e + D @ np.array([4, 22, 2])], [1.], 'hb'); c.poly([e + D @ np.array(v, float) for v in ((4, 22, 2), (22, 17, 2), (3, 11, 2))], 'he', normal=D @ np.array([0, 0, 1.]))
    if p['sleep'] >= 0: sleepy(c, k(20, 92, 4), p['sleep'])
    return f.finish(MATS, A[1], A[0], k(0, 40, 26))


def frames():
    """here: it cheers for the two (to the left). there: it cheers for itself. hoarse: no arm goes up any more. moves: it moves over a little."""
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(lean=-7, pos=(9, 0, 0), up=.2), dict(lean=11, pos=(-15, 0, 0), step=1., up=1.), dict(hop=8., up=1.2), dict(lean=16, hop=6., pos=(-15, 0, 0), step=1., up=1.3), dict(lean=-9, up=.1), (dict(up=.8), dict(up=1.1)), dict(lean=-4, squash=.80, up=-.5), lambda t: dict(up=.45 + .1 * s(t)))
    F['here'] = [REST | dict(side=-1., up=1., phase=i / 4, flag=1.) for i in range(4)]; F['there'] = [REST | dict(side=1., up=1., phase=i / 4, flag=1.) for i in range(4)]; F['hoarse'] = [REST | dict(up=-.45, squash=.93, phase=i / 4) for i in range(4)]; F['moves'] = [REST | dict(pos=(x, 0, 0), up=.1) for x in (6, 14)]; return F
