"""Bitter Almond: small and pointed, with crossed arms. She says what she thinks, and somebody has to."""
from sugarloaf import *

W, H, OX, OY = SIZE = (132, 120, 70, 12)
MATS = SUGAR
REST = BASE | dict(lean=0, big=0., la=(7, 23), lb=(-7, 26), swing=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.06, tip=-16); D = T @ rot('z', p['swing']); o = g(0, 9 + p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); w = p['squash'] ** -.5
    for q in (-1, 1): ft = f.o + T @ np.array([6.5 * q, 2 + p['hop'] * .8, 3]); c.tube([h(5 * q, 6, 0), ft], [1.9], 'wood'); c.blob(ft + T @ np.array([-1.2, 0, 1]), (4.8, 2.5, 4.2), 'wood', R=T)
    n = 46                                                                    # broad below and pointed above
    for i in range(n):
        t = i / (n - 1); r = 16.6 * np.sin(np.clip(t * .86 + .2, 0, 1) * np.pi) ** .85 * (1 - .28 * t) + 1.4 * (1 - t) + .8; c.blob(h(1.5 * np.sin(t * 2.4), 6 + 49 * t, 0), (r * w, 3.4, r * .72 * w), 'almond', R=D, new=i == 0)
    c.tube([h(1.2, 50, 0), h(3.4, 62, 0)], [3.2, .8], 'almond', new=False)
    for x in (-10, -5, 5, 10): pts = [h(x * np.sin(np.clip(t * .86 + .2, 0, 1) * np.pi) * 1.04 + 1.5 * np.sin(t * 2.4), 8 + 44 * t, 11.6 * np.sin(np.clip(t * .86 + .2, 0, 1) * np.pi) * (1 - abs(x) * .035)) for t in np.linspace(.04, .93, 34)]; [c.mark(v, -1.6, 5) for j, v in enumerate(pts) if not 14 < j < 21 or abs(x) > 5]
    F = lambda x, y: h(x + .8, 35 + y, 13.4); eyes(c, F, 5, p['eyes'])
    if p['eyes'] in ('open', 'glad'): [c.mark(F(s * (1.6 + k), 3.6 + .55 * k), INK, 9) for s in (-1, 1) for k in np.arange(0, 6, .5)]                                                                       # she always frowns, even when she is glad
    v = p['mouth']; [c.mark(F(x, -6.4 - (abs(x) > 1.4) * (1 if p['eyes'] != 'glad' else -1) - u), INK, 9) for x in range(-2, 3) for u in ((0, 1) if v > .3 and abs(x) < 2 else (0,))]
    if b:                                                                     # the most honest one still has her shell, and she wears it like a coat
        for s in (-1, 1):
            for i in range(9): t = i / 8; r = 15 * np.sin(np.clip(t * .8 + .2, 0, 1) * np.pi) ** .8 + 3; c.blob(h(s * (r + 3.4), 4 + 50 * t, -3), (5.4, 4.8, 9.6), 'husked', R=D, new=i == 0)
        c.hull(h(0, 59, -2), drum(1.4, 9, 10, 10.4), 'gold', R=D); [c.tube([h(8.6 * np.cos(a), 59, 8.6 * np.sin(a)), h(10.4 * np.cos(a), 67, 10.4 * np.sin(a))], [2.2, .8], 'gold') for a in np.arange(5) * 1.257 + .3]
    A = mitten(c, g, (*p['la'], 18 if p['la'][0] > -10 else 13), tuple(np.linalg.solve(T, h(-14, 27, 5) - f.o)), (-3, -3, 7), (2, 1.8), 'wood', 'glove', T, .84); B = mitten(c, g, (*p['lb'], 16 if p['lb'][0] < 10 else 11), tuple(np.linalg.solve(T, h(14, 27, 5) - f.o)), (3, -3, 7), (2, 1.8), 'wood', 'glove', T, .84)
    if p['sleep'] >= 0: sleepy(c, h(9, 54, 5), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames(): return acts(REST, dict(pos=(-5, 0, 0), swing=-14, la=(-12, 40), lb=(20, 24), eyes='fierce'), dict(pos=(10, 0, 0), swing=16, la=(-35, 28), lb=(18, 18), eyes='fierce', mouth=1.), dict(pos=(-5, 4, 0), hop=4, swing=-24, la=(-22, 48), lb=(22, 44), eyes='fierce'), dict(pos=(14, 6, 0), hop=6, swing=62, la=(-28, 34), lb=(16, 40), eyes='fierce', mouth=1.),
    dict(pos=(-7, 1, 0), swing=-18, la=(-24, 40), lb=(25, 38), eyes='shut', mouth=1.), (dict(la=(-13, 26), lb=(11, 26), eyes='glad'), dict(la=(-5, 27), lb=(4, 27), eyes='glad')), dict(squash=.86, swing=-9, la=(-22, 6), lb=(20, 6), eyes='shut'), lambda t: dict(swing=1.6 * np.sin(6.283 * t)),
    dict(shy=[dict(swing=9, la=(5, 13 + i % 2), lb=(-4, 13), eyes='shut', turn=22) for i in range(4)]))
