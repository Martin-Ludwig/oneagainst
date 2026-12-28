"""The Conductor: a bat who hangs from the rail with his head down and speaks by cards. He covers his ears before anybody has said anything."""
from nighttrain import *

W, H, OX, OY = SIZE = (200, 176, 100, 12)
MATS = TRAIN
TOP = 142.
REST = BASE | dict(tilt=0., lean=0, swing=0., la=(-34, 62), lb=(25, 78), card=1., cover=0., wrap=0., spread=0., punch=0., blanket=0., down=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.06, tip=-12); q = p['squash']; G = facing(c); rail = f.o * (1, 0, 1) + G @ np.array([-p['pos'][0], TOP - 14, 0.]); S = G @ rot('z', p['swing']); h = lambda x, y, z=0.: rail + S @ np.array([x, y - TOP, z], float)          # everything swings from the rail
    r0 = lambda x, y=0., z=0.: f.o * (1, 0, 1) + G @ np.array([x - p['pos'][0], TOP - 11 + y, z]); c.tube([r0(-34), r0(34)], [2.4], 'gold'); [(c.tube([r0(x), r0(x, 9)], [1.7], 'gold'), c.hull(r0(x, 10), drum(1.6, 5, 14), 'gold')) for x in (-27, 27)]
    for s in (-1, 1): c.tube([h(7 * s, 142), h(7 * s, 130), h(8 * s, 120)], [3, 3.4, 4], 'livery'); [c.tube([h(7 * s + d, 139, 4), h(7 * s + d, 144.6, 3), h(7 * s + d, 146, -2)], [1.4, 1.2], 'batfur') for d in (-3, 0, 3)]
    w = p['wrap']; ph = p['phase'] * 6.283
    # wings: he wears them like the tails of a coat. Spread out they are as wide as the corridor
    u = p['spread']; mids = []
    for s, e in ((-1, p['la']), (1, p['lb'])):
        a = h(15 * s, 98, 4); b = h(e[0], e[1], 13); m = h(s * (28 + 16 * u), 104 + 20 * u, 4); mids.append((a, m, b))
        if u > .05: tip_ = h(s * (30 + 46 * u), 76 + 34 * u, -4); [c.tube([lerp(m, a, t), lerp(tip_, h(14 * s, 72, -4), t)], [2.6], 'wing', new=j == 0) for j, t in enumerate(np.linspace(0, 1, 13))]; [c.tube([m, lerp(tip_, h(14 * s, 72, -4), t)], [1.7, 1.], 'batfur') for t in (0, .5)]
        else: [c.tube([h(s * (13 + 1.4 * i), 112 - 2 * i, -6 - i), h(s * (17 + 1.7 * i), 84, -7), h(s * (12 + 2 * i), 66 + 3 * i, -5)], [3, 3.2, 1.4], 'wing', new=i == 0) for i in range(5)]
    c.new(); [c.blob(h(0, y), (rx * q ** -.5, 9, 13), 'livery', new=False) for y, rx in ((116, 12.4), (106, 15.4), (96, 16.4), (87, 14.6))]; c.blob(h(-1, 99, 7), (8.6, 14, 8), 'creamw', R=S)
    for s in (-1, 1): c.tube([h(9 * s, 114, 11), h(6.4 * s, 100, 14.4), h(8 * s, 86, 12)], [2], 'gold')
    [c.blob(h(-1, y, 15.4), 1.6, 'gold') for y in (92, 99, 106)]
    K = S @ rot('z', p['tilt']); o = h(-1, 63, 2); k = lambda x, y, z=0.: o + K @ np.array([x, y, z], float) * 1.22; d = p['cover']
    c.tube([h(-9, 80, 8), h(0, 78, 11), h(9, 80, 8)], [3.4], 'teal'); c.tube([h(6, 79, 10), h(12, 72, 12), h(11, 62 - 0 * d, 13)], [2.8, 2.4], 'teal') if w < .5 else None
    c.blob(k(0, 0), (20, 17.4, 16), 'batfur', R=K)                          # his head is upside down: the brows are below, the chin is above
    [c.blob(k(-1 + 5.6 * s, -1.6, 8), (9.4, 9.4, 8), 'creamw', R=K, new=s < 0) for s in (-1, 1)]; c.blob(k(-1, 5.6, 8.4), (8, 6.2, 7.6), 'creamw', R=K, new=False)
    for s in (-1, 1): e = 1 - .8 * d; c.tube([k(10 * s, -8, -1), k((17 + 2 * d) * s, -17 * e - 4, -2), k((19 + 3 * d) * s, -30 * e - 3, -3)], [7, 6, 1.4], 'batfur'); c.tube([k(11 * s, -9, 4), k((17 + 2 * d) * s, -17 * e - 4, 3)], [4, 2.6], 'liner')
    c.hull(k(0, -11.6, 0), drum(2.8, 16, 24), 'livery', R=K); c.hull(k(0, -16.4, 0), drum(3.6, 18.4, 24, 16), 'livery', R=K); c.hull(k(0, -13, 0), drum(1.3, 16.8, 24), 'gold', R=K); c.hull(k(0, -10.4, 10), slab(11, 1.4, 6, 1.4), 'night', R=K)            # the cap holds, nobody knows how
    E = p['eyes']; flip = {'glad': 'shut', 'shut': 'glad'}.get(E, E); look(c, lambda x, y: k(-1 + x, -1.6 + y, 14.4), 5.6, flip, (2.4, 3.1))
    c.blob(k(-1, 4.6, 15), (2.4, 1.7, 1.4), 'nose'); snout(c, lambda x, y: k(-1 + x, 8. + y, 14.6), p['mouth'], 2.8, -.9)
    if E == 'fierce': [c.tube([k(-1 + 2.4 * s, -4.4, 15), k(-1 + 9.4 * s, -7.4, 13.6)], [1.1], 'nose') for s in (-1, 1)]
    P = []
    for a, m, b in mids:
        if w < .5: c.tube(bezier([a, m, m, b], 11), [3.8, 3.2, 2.8], 'livery'); c.blob(b, 4.4, 'batfur'); [c.tube([b, b + S @ np.array([v, 3.6, 2])], [1.4, .9], 'batfur') for v in (-3, 0, 3)]
        P.append(b)
    if w >= .5:                                                                # asleep he wraps himself in both wings
        for s in (1, -1): [c.tube([h(s * (15 - 2 * i), 110 - i, 6 + i), h(s * (17 - 4.4 * i), 90, 10 + 1.4 * i), h(s * (9 - 4 * i), 74 + i, 10 + i)], [4.4, 4.8, 2.4], 'wing', new=i == 0) for i in range(5)]
    elif p['card']: C = P[0] + S @ np.array([-3, 5, 3]); D = S @ rot('z', 5); c.hull(C, slab(13, 9.4, .8, .8), 'creamw', R=D); [c.tube([C + D @ np.array([x0, y, 1.2]), C + D @ np.array([x1, y, 1.2])], [.8], 'livery') for x0, x1, y in ((-9, 8, 4.4), (-9, 9, .6), (-9, 2, -3.2))]
    if p['punch'] and w < .5: Q = P[1]; [c.tube([Q, Q + S @ np.array([2 + 9, 6 * v, 3])], [1.8, 2.4], 'silver') for v in (-.7, .7)]                                      # pincers for the tickets
    if p['blanket']: A, B = P; [c.tube([lerp(A, B, t) + (0, -2, 2), lerp(A, B, t) + (0, -14, 4 + 2 * np.sin(5 * t)), lerp(A, B, t) + (0, -27 - 2 * np.sin(9 * t), 4)], [3], ('mustard', 'plum')[int(t * 8.99) // 3 % 2], new=j % 3 == 0) for j, t in enumerate(np.linspace(-.12, 1.12, 13))]
    if p['sleep'] >= 0: sleepy(c, k(12, 4, 8), p['sleep'])
    return f.finish(MATS, P[0], P[0], P[1])


def frames():
    s = lambda t: np.sin(6.283 * t); W_ = dict(card=0., punch=1.)
    F = acts(REST, dict(swing=16, la=(-22, 40), eyes='fierce', **W_), dict(swing=-30, la=(-40, 58), lb=(-14, 52), eyes='fierce', **W_), dict(swing=6, spread=1., la=(-60, 92), lb=(58, 92), eyes='fierce', mouth=.8, card=0.), dict(swing=-34, spread=.7, la=(-48, 62), lb=(26, 60), eyes='fierce', mouth=1., card=0.),
             dict(swing=22, la=(-20, 40), lb=(24, 42), card=0., eyes='shut', mouth=.5), (dict(la=(-14, 46), lb=(11, 46), card=0., eyes='glad'), dict(la=(-6, 46), lb=(4, 46), card=0., eyes='glad')), dict(wrap=1., card=0., eyes='shut', la=(-12, 84), lb=(12, 84)), lambda t: dict(swing=2.4 * s(t)))
    F['down'] = [REST | dict(swing=v, card=0., eyes='shut', wrap=w, la=(-12, 84), lb=(12, 84), sleep=z) for v, w, z in ((14, 0., -1), (-8, 1., -1), (3, 1., .1), (0, 1., .4))]
    F['dodge'] = [REST | dict(swing=v, card=0., la=(-20, 60), lb=(26, 66), spread=.25, eyes='wide') for v in (18, 34, 38, 20)]; F['ears'] = [REST | dict(cover=1., card=0., la=(-21, 54), lb=(19, 54), eyes='shut', swing=2 * (i % 2)) for i in range(2)]
    F['tuck'] = [REST | dict(card=0., blanket=1., la=(-22, 38 + 3 * (i % 2)), lb=(18, 38 - 2 * (i % 2)), tilt=-10, swing=-6 + 2 * (i % 2)) for i in range(4)]; F['write'] = [REST | dict(la=(-16, 48), lb=(6 + 4 * (i % 2), 50), tilt=6) for i in range(4)]; return F
