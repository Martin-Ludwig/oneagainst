"""The Pointer: a stroke with two circles. He stands as if there was a blackboard behind him, points at everything and has touched nothing."""
from threeships import *

W, H, OX, OY = SIZE = (212, 204, 120, 12)
MATS = SHIPS
# tilt: how he leans, la: his long finger, specs: 1 on his nose, 0 fallen to the floor. grope: he looks for them
REST = BASE | dict(lean=0, tilt=-9., la=(-42, 66), lb=(20, 52), specs=1., aim=0., drop=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.06, tip=-12); D = T @ rot('z', p['tilt']); o = g(0, 16 + p['hop'] - p['drop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for s in (-1, 1): ft = f.o * (1, 0, 1) + T @ np.array([8 * s, 2.6, 4.]) + np.array([0, max(f.o[1], 0), 0]); c.tube([h(2 * s, 4), lerp(h(2 * s, 4), ft, .6) + T @ np.array([1 * s, 1, 2.]), ft], [2.4, 2], 'ink'); c.blob(ft + T @ np.array([-3, 0, 2.]), (7.4, 2.8, 4.4), 'ink', R=T)
    c.tube([h(0, 0), h(0, 78), h(0, 132)], [5.6, 4.6, 3.], 'maple'); c.hull(h(0, 2), drum(3, 6.8, 16), 'gold', R=D); c.hull(h(0, 124), drum(5, 3.8, 14, 3.2), 'ink', R=D); c.blob(h(0, 133), 3.8, 'lacquer')                                        # wood, brass and a rubber tip
    for y in (110, 114): c.hull(h(0, y), drum(.9, 4.6, 14), 'gold', R=D)
    # a teacher's gown that is far too wide for a stick
    c.hull(h(0, 32), drum(17, 15, 20, 7), 'board', R=D); c.hull(h(0, 16.4), drum(1.6, 16, 20), 'honey', R=D); c.hull(h(0, 51), drum(3, 7.6, 18, 9), 'board', R=D); [c.tube([h(x, 48, 8), h(x * 1.9, 18, 14.6)], [1.], 'board') for x in (-5, 0, 5)]; bow(c, h(0, 54, 8), D, .95, 'honey', 'gold')
    F = D; m = h(-1, 84, 7); gap, r = 10, 9.2; F_ = facing(c, p['tilt'])
    if p['specs'] > .5:
        for s in (-1, 1): c.hull(m + F_ @ np.array([gap * s, 0, -.6]), coin(.5, r), 'glassy', R=F_)
        specs(c, m, F_, r, gap, 1.5); eyes(c, lambda x, y: m + F_ @ np.array([x, y, 2.4]), gap, p['eyes'], 1.2)
        if p['aim'] > .2: [c.mark(m + F_ @ np.array([gap * s + q, -5 + q * 0 + d, 1]), WHITE, 9) for s in (-1, 1) for q in np.arange(-5, 5, .5) for d in (0,)]
    else:                                                                    # without them his eyes are two tiny dots
        for s in (-1, 1): [c.mark(m + F_ @ np.array([2.6 * s + x, y, 1.]), INK, 9) for x in (-.5, .5) for y in (-.5, .5)] if p['eyes'] != 'shut' else [c.mark(m + F_ @ np.array([2.6 * s + x, 0, 1.]), INK, 9) for x in (-1, 0, 1)]
        q = f.o * (1, 0, 1) + T @ np.array([-37, 2, 22.]); F2 = T @ rot('x', -62); specs(c, q + (0, 1, 0), F2, 8, 9, 1.4)
    c.blob(h(-1, 76, 5), (2.6, 4, 4), 'maple', new=True); [c.mark(h(x, 68 + (0 if p['mouth'] < .3 else -abs(x) * .3), 6), INK, 7) for x in np.arange(-3, 3.1, .5)]; p['mouth'] > .3 and c.blob(h(-.4, 66.6, 5), (2.4, 2 + p['mouth'], 1.6), 'ink')
    A = g(*p['la'], 20); a0 = h(-6, 47, 4); mid = lerp(a0, A, .5) + T @ np.array([0, -8, 4.]); c.tube(bezier([a0, mid, A], 11), [4.6, 3.6, 4.4], 'board'); d = A - mid; d /= np.linalg.norm(d); c.tube([A - d * 1.5, A + d * .6], [4.8], 'honey'); c.blob(A + d * 4, 5.2, 'glove'); c.tube([A + d * 5, A + d * 17], [2.6, 2.], 'glove', new=False); n = np.cross(d, facing(c)[:, 2]); n = n * np.sign(n[1] + 1e-6); c.tube([A + d * 3, A + d * 5 + n * 6.6], [2, 1.7], 'glove', new=False); [c.blob(A + d * 7.4 - n * (2.6 + 1.4 * i) * .9 + T @ np.array([0, 0, 2. - i]), 2.4, 'glove', new=i == 0) for i in range(2)]
    B = mitten(c, g, (*p['lb'], 13), solve(T, f.o, h(6, 47, 2)), (6, -6, 3), (4.2, 3.4), 'board', 'glove', T, 1.05)
    if p['sleep'] >= 0: sleepy(c, h(8, 120, 6), p['sleep'])
    return f.finish(MATS, A + d * 17, A + d * 17, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-7, 0, 0), tilt=-20, la=(-18, 86), eyes='fierce'), dict(pos=(13, 0, 0), tilt=9, la=(-62, 56), eyes='fierce', mouth=1.), dict(pos=(-9, 0, 0), tilt=-24, la=(-30, 118), lb=(26, 80), eyes='fierce', aim=1.), dict(pos=(12, 0, 0), tilt=34, la=(-66, 26), lb=(24, 40), eyes='fierce', mouth=1.),
        dict(pos=(-9, 0, 0), tilt=-24, la=(-44, 80), lb=(36, 70), eyes='shut', mouth=1.), (dict(la=(-22, 66), lb=(18, 66), eyes='glad'), dict(la=(-10, 66), lb=(4, 66), eyes='glad')), dict(tilt=20, drop=9, la=(-42, 12), lb=(20, 30), eyes='shut'), lambda t: dict(tilt=-9 + 1.6 * s(t), la=(-42, 66 + 2 * s(t))))
    F['aim'] = [REST | dict(tilt=-3, la=(-64, 40 + (i % 2)), eyes='fierce', aim=1., phase=i / 4) for i in range(4)]                             # he points at one of the buttons
    F['blind'] = [REST | dict(specs=0., tilt=22 + 3 * s(i / 4), la=(-52 + 5 * s(i / 4), 26), lb=(-28 - 5 * s(i / 4), 24), eyes='wide', mouth=.6, phase=i / 4) for i in range(4)]; F['blind_hurt'] = [x | dict(specs=0.) for x in F['hurt']]; F['ask'] = [REST | dict(tilt=-14, la=(-34, 84), lb=(16, 46))] * 2; return F
