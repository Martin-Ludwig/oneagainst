"""The Agreeable at the head of her table: the white ship as somebody one can sit opposite to. Not one corner, very friendly, and she does not know what to do when somebody says no.

She has everything that the ship has: the round room on the roof is her hair, the beads at her side are her necklace, the window with the light is her brooch."""
from threeships import *
from agreeable import MATS as HULL

W, H, OX, OY = SIZE = (228, 180, 116, 12)
MATS = SHIPS | {k: HULL[k] for k in ('milk', 'milk2', 'satin', 'satin2', 'honey', 'peach', 'pane', 'halo')} | {'lampy': (R('e8a858', 'f8c878', 'ffe4a0', 'fff4cc'), 'glow')}
# la, lb: her hands, lamp: how bright the window in her is, nod: her head, puff: how wide her dress stands
REST = BASE | dict(lean=0, big=0., la=(-40, 46), lb=(40, 46), nod=0., puff=1., tilt=0., finger=0., brow=0., tears=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, .98, tip=-14); D = T @ rot('z', p['tilt']); o = g(0, p['hop']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); w = p['puff']; an = np.arange(37) * 6.2832 / 36
    K = [(2, 40, 26), (9, 42, 28), (20, 40, 27), (34, 34, 24), (48, 28, 21), (60, 23, 18), (70, 17, 14), (76, 11, 10)]; c.new()
    for (y0, a0, b0), (y1, a1, b1) in zip(K, K[1:]):                          # a dress like a hull, with seams that run upwards
        for i in range(36):
            a, b = an[i], an[i + 1]; m = (a + b) / 2; k = 1 + .035 * (i % 2) * (y0 < 40); c.poly([h(a0 * k * w * np.cos(a), y0, b0 * k * np.sin(a)), h(a0 * k * w * np.cos(b), y0, b0 * k * np.sin(b)), h(a1 * k * w * np.cos(b), y1, b1 * k * np.sin(b)), h(a1 * k * w * np.cos(a), y1, b1 * k * np.sin(a))], 'milk', normal=D @ np.array([np.cos(m) + .20 * (1 if i % 2 else -1) * (y0 < 40), .3, np.sin(m)]), new=False)
    for y, a, b, r, m in ((4, 41, 27, 3.8, 'satin'), (36, 33.4, 23.6, 2., 'honey')): c.new(); [c.blob(h(a * w * np.cos(t), y + (0 if y > 5 else .6 * (i % 2)), b * np.sin(t)), (r * 1.25, r, r), m, R=D, new=False) for i, t in enumerate(np.linspace(0, 3.1416, 23 if y < 5 else 40))]
    [c.hull(h(x * w, 20, 27 - abs(x) * .16), coin(.8, 4.6, 20), 'honey', R=D @ rot('y', x * .8)) or c.hull(h(x * w, 20, 28 - abs(x) * .16), coin(.6, 3.2, 18), 'lampy' if p['eyes'] != 'shut' else 'pane', R=D @ rot('y', x * .8)) for x in (-25, -9, 8, 24)]                             # four small windows in the skirt
    c.hull(h(-1, 58, 18), coin(1, 7.4, 26), 'honey', R=D @ rot('x', -14)); c.hull(h(-1, 58.2, 19.4), coin(.8, 5.6, 24), 'lampy', R=D @ rot('x', -14))
    F = D @ rot('z', p['nod']); m = h(-1, 90, 3); k = lambda x, y, z=0.: m + F @ np.array([x, y, z], float); c.tube([h(0, 72), h(0, 82, 2)], [9, 8], 'milk', new=False); [c.blob(h(15 * np.cos(t), 74.6, 13 * np.sin(t) + 1), 2.7, 'satin', new=i == 0) for i, t in enumerate(np.linspace(-.1, 3.24, 13))]
    c.blob(k(0, 0), (21, 18.6, 18), 'milk', R=F); [c.blob(k(12.4 * s - 1, -5, 11.6), (4.6, 3.2, 3.4), 'peach', R=F, new=False) for s in (-1, 1)]
    c.new()                                                                   # her hair: a round roof, whipped, with a tip, and a band around it
    for i in range(52): t = i / 51; a = i * .72; r = 17.6 * (1 - t) ** .75; c.blob(k(r * np.cos(a) + 1.4 * t, 13 + 21 * t, r * np.sin(a) * .9), (5.8 - 3.2 * t, 4.4 - 2 * t, 5.8 - 3.2 * t), 'milk2' if i % 2 else 'milk', new=i % 9 == 0)
    [c.blob(k(20 * np.cos(t), 10.6 + 1.4 * np.cos(t), 17 * np.sin(t)), 2.5, 'satin', new=i == 0) for i, t in enumerate(np.linspace(-.2, 3.34, 17))]; c.blob(k(1.4, 35.6), 2.5, 'honey')
    c.tube(bezier([k(19, 0, 0), k(27, 1, 2), k(29, 8, 2), k(33, 13, 3)], 9), [2, 2.4, 3.6, 5.6], 'honey'); c.blob(k(34, 14.6, 4), (5, 4, 4.6), 'satin2')                                             # the horn that she hears with
    e = lambda x, y: k(x - 3, y + 1, 18.4); eyes(c, e, 7.6, p['eyes']); q = p['brow']; [c.mark(e(7.6 * s + x, 5.6 + q * .5 + x * s * (.30 if q > 0 else -.35 if q < 0 else -.06)), hexc('8c6c5c'), 9) for s in (-1, 1) for x in np.arange(-3.4, 3.5, .5) for _ in (0,)]
    if p['mouth'] > .4: c.blob(e(0, -8.4) - F[:, 2] * 1.2, (3.4, 2.6, 1.8), 'ink')
    else: [c.mark(e(x, -7.4 + (.16 if q <= 0 else -.10) * x * x + y), INK, 9) for x in np.arange(-3.6, 3.7, .5) for y in ((0, .7) if q <= 0 else (0,))]
    if p['tears']: [c.blob(e(8.4 * s, -4 - 2 * p['tears']) + F[:, 2], (1.6, 2.2, 1.4), 'glassy') for s in (-1, 1)]
    H_ = []
    for s, u, z in ((-1, p['la'], 23), (1, p['lb'], 19)):                      # soft arms with puffed sleeves
        A, B = h(17 * s, 63, 8), g(*u, z); M = lerp(A, B, .5) + T @ np.array([5 * s, -7, 5.]); c.tube(bezier([A, M, B], 13), [7, 6, 5], 'milk'); c.blob(h(18 * s, 65, 7), (8.4, 7.6, 8), 'satin'); c.blob(lerp(M, B, .86), 5.8, 'satin'); c.blob(B, 5.6, 'milk'); d = (B - M) / (np.linalg.norm(B - M) + 1e-6); up = p['finger'] and s < 0
        [c.tube([B + d * 3 + T @ np.array([(i - 1) * 2.4, (i - 1) * 1.2, 1.]), B + d * (9 if not up or i == 1 else 5) + T @ np.array([(i - 1) * 3.4, 2 + (i - 1) * 1., 1.])], [2.5, 1.9], 'milk', new=False) for i in range(3)]; up and c.tube([B, B + T @ np.array([-1., 14, 2])], [2.6, 2.1], 'milk'); c.tube([B, B + T @ np.array([-5. * s, 4, 2])], [2.4, 1.8], 'milk', new=False); H_.append(B)
    if p['sleep'] >= 0: sleepy(c, k(20, 26, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-4, 0, 0), tilt=3, la=(-30, 74), lb=(36, 40), nod=5, eyes='glad'), dict(pos=(8, 0, 0), tilt=-5, la=(-62, 50), lb=(30, 44), nod=-6, eyes='open', mouth=1.), dict(pos=(-3, 0, 0), la=(-40, 100), lb=(40, 100), puff=1.06, eyes='shut'), dict(pos=(12, 0, 0), tilt=-6, la=(-58, 58), lb=(-26, 58), puff=1.1, nod=-8, eyes='glad'),
        dict(pos=(-6, 0, 0), tilt=5, la=(-34, 64), lb=(36, 64), nod=9, eyes='wide', mouth=1., brow=2.), (dict(la=(-16, 58), lb=(16, 58), eyes='glad'), dict(la=(-6, 60), lb=(6, 60), eyes='glad')), dict(squash=.9, la=(-20, 34), lb=(18, 34), nod=-10, eyes='shut', brow=2.), lambda t: dict(la=(-40, 46 + 1.6 * s(t)), lb=(40, 46 + 1.6 * s(t + .1)), nod=2.4 * s(t), puff=1 + .012 * s(t)),
        dict(lost=[dict(la=(-17, 80 + q), lb=(15, 80 + q), nod=4 - q, eyes='wide', brow=2.) for q in (0, 1)], ask=[dict(la=(-44, 58), lb=(44, 58), nod=8, eyes='wide', brow=2., mouth=m) for m in (0, 1.)], contradict=[dict(finger=1., la=(-31, 88 + q), lb=(27, 42), nod=-5, eyes='open', brow=-2., mouth=m) for q, m in ((0, 1.), (3, 0.))], joy=[dict(la=(-13, 60), lb=(12, 60), nod=6, eyes='glad', mouth=1.), dict(la=(-15, 63), lb=(14, 63), nod=3, eyes='glad', mouth=1.)]))
    F['down'][-1]['sleep'] = -1; return F
