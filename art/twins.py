"""The Twins Next Door: two turtles in one sweater, and each of them thinks that it is theirs."""
from evenfield import *

W, H, OX, OY = SIZE = (232, 156, 128, 12)
MATS = EVEN | {
    'skinA': (R('1c4034', '3c7854', '70b470', 'b4dc90', 'f0fcc8'), .3, .04), 'skinB': (R('184050', '30747c', '60ac9c', 'a4dcbc', 'e8fce4'), .3, .04), 'shell': (R('3c2424', '6c4830', 'a47c48', 'd4b474', 'f8e8b4'), .5, .02),
    'wool':  (R('283474', '4458a4', '7490cc', 'acc8ec', 'e8f8ff'), .02, .04), 'wool2': (R('8c7c80', 'c0ac9c', 'e8d8b8', 'fcf4d8', 'ffffff'), .02, .02), 'wool3': (R('5c3c14', '986820', 'd0a03c', 'f0cc70', 'fcf0b8'), .02, .02)}
# pull: how far each leans away from the other; la, lb: the hands; long: the long sleeve flies out; wrap: the sleeve around both, ladder: how many of its stitches have run; torn: 0 to 1; two: a sweater for each
REST = BASE | dict(lean=0, pull=.35, la=(-46, 34), lb=(44, 33), long=0., wrap=0., ladder=0., torn=0., two=0., joy=0., step=0.)


def knit(c, L, r, mats, T, w=3.6, n=(1, 1)):
    """A sleeve or a body of rows, two of one color and two of the other. L: its line, r: radii along it."""
    L = [np.array(q, float) for q in L]; d = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(L, L[1:])]); k = max(2, int(d[-1] / w) + 1); at = lambda u: np.array([np.interp(u * d[-1], d, [q[i] for q in L]) for i in range(3)])
    for i in range(k):
        u = i / (k - 1); q = at(u); R_ = np.interp(u, np.linspace(0, 1, len(r)), r); m = mats[(i // 2) % len(mats)]; c.blob(q, R_, m, new=True)
        for j in np.arange(-R_ + 1.5, R_ - .5, 3): t = at(min(u + .02, 1)) - at(max(u - .02, 0)); t /= np.linalg.norm(t) + 1e-6; s = np.cross(T[:, 2], t); p = q + s * j + T[:, 2] * np.sqrt(max(R_ ** 2 - j * j, 0)); c.mark(p, 1.1, 2.2); c.mark(p + s * 1 + t * 1, -.9, 2.2)


def turtle(c, base, T, s, lean, skin, p, eyes_, m, glad=False):
    """The neck and the head of one of them. s: -1 is the front one."""
    U = T @ rot('z', -s * lean); b = lambda x, y, z=0.: base + U @ np.array([x, y, z], float); st = 3 * p['step']; c.tube(bezier([b(0, -4), b(0, 6), b(s * 1.5, 14), b(s * 1, 22 + st)], 9), [7, 6.2, 5.8, 6], skin); [c.tube([b(-4, y, 5.4), b(0, y - 1, 6.8), b(4, y, 5.4)], [.5], 'berry', new=False) for y in (7, 11)]
    for y, r in ((-1, 10), (2.4, 10.4), (5.6, 9.4)): ring(c, b(0, y), U[:, 0], U[:, 2], r - 2, 2.2, 'wool' if y != 2.4 else 'wool2', 27)                                    # a proper turtleneck
    h = b(s * .5, 30 + st, 2); c.blob(h, (12.4, 10.4, 11), skin, R=U); c.blob(h + U @ np.array([0, -4, 4.]), (10, 6, 8.6), skin, R=U, new=False); q = lambda x, y: h + U @ np.array([x, y, 11.]); eyes(c, lambda x, y: q(x, y + 1.4), 6, 'glad' if glad else eyes_)
    [c.mark(q(x, (-5.4 + (.24 * x * x if glad else 0) - (abs(x) < 3) * (.6 + m * 1.6)) if not glad else -7 + .14 * x * x), INK, 6) for x in range(-5, 6)]; [c.mark(q(x, -2), -2, 6) for x in (-1, 1)]; [c.blob(h + U @ np.array([9 * k, -2.6, 6.4]), (2, 1.3, .8), 'lilac', R=U) for k in (-1, 1)]
    [c.mark(h + U @ np.array([x, y, 9.]), -1, 6) for x, y in ((-5, 8), (-2, 9), (3, 8.6), (6, 7))]
    if s < 0: c.tube([h + U @ np.array([-8, 8, 1]), h + U @ np.array([0, 12.4, 1]), h + U @ np.array([8, 8, 1])], [1.4], 'honey'); flower(c, h + U @ np.array([-7, 10, 5]), 2.2)                    # one wears a flower, the other has rolled up the hair
    else: [(c.tube([h + U @ np.array([x - 3, 9 - .3 * abs(x), 2]), h + U @ np.array([x + 3, 9 - .3 * abs(x), 2])], [2.6], 'lilac'), c.blob(h + U @ np.array([x, 11.4 - .3 * abs(x), 3.6]), 1.2, 'bloom')) for x in (-6, 1, 7)]
    return h


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-18); t = p['phase'] * 6.283; tw = p['two']; pu = p['pull']; gap = 17 + 6 * pu + 11 * tw; M = ('wool', 'wool2'); N = ('wool3', 'wool2') if tw else M; mats = (M, N); W_ = {-1: 'skinA', 1: 'skinB'}
    for s in (-1, 1):
        for k in (-1, 1): ft = f.o + T @ np.array([s * gap + 7 * k, 2.6, 4. - 2 * k]); c.tube([g(s * gap + 6 * k, 16, 0), ft], [6, 5], W_[s]); c.blob(ft + T @ np.array([-1.6, -.4, 2.6]), (6.4, 2.8, 5), W_[s], R=T, new=False); [c.blob(ft + T @ np.array([-5 + 3 * i, -1.2, 6.8]), 1, 'creamp') for i in range(3)]
        c.blob(g(s * (gap + 3), 38, -10), (20, 24, 13), 'shell', R=T); [c.tube([g(s * (gap + 3) + s * x0, y0, -4), g(s * (gap + 3) + s * x1, y1, -4)], [.8], 'trunk') for x0, y0, x1, y1 in ((14, 20, 21, 34), (21, 34, 16, 54), (15, 40, 22, 38))]
    lean = 7 + 16 * pu
    if tw or p['torn'] < .99:
        n = 15
        for i in range(n):                                                                                                                      # rows of wool, from the hem to the shoulders
            u = i / (n - 1); y = 13 + 40 * u; w = gap + 16 - 3 * abs(u - .4) * 4 + (7 * pu * (u - .3)); r = 3; mt = lambda s: mats[s > 0][(i // 2) % 2]
            rip = 0 if tw or p['torn'] <= 0 else max(0, 15 * p['torn'] * (u - .12) + 1.6 * np.sin(i * 2.4))
            for s in (-1, 1):
                a, b = (s * w if not tw else s * (gap + 17 - 9 * abs(u - .4))), (s * rip if not tw else s * (gap - 17 + 9 * abs(u - .4))); P = [g(a + (b - a) * k, y + (0 if tw else -2.4 * (1 - abs(a + (b - a) * k) / w) * u * 3 * (1 - p['torn'])), 13 * np.sqrt(max(0, 1 - ((a + (b - a) * k) / w) ** 2 * .7)) if not tw else 14 * np.sqrt(max(0, 1 - ((k - .5) * 1.9) ** 2)) - 1) for k in np.linspace(0, 1, 9)]
                c.tube(P, [r], mt(s), new=True); L = np.linspace(0, .999, 15)
                for v in L: j = int(v * 8); q = lerp(P[j], P[j + 1], v * 8 - j) + T[:, 2] * 2.6; c.mark(q, 1.1, 2.4); c.mark(q + T @ np.array([1, 1., 0]), -.9, 2.4)
                if rip > 3 and i % 2: c.tube([P[-1], P[-1] + T @ np.array([-s * 5, -3 + 2 * np.sin(i), 3.])], [.8, .5], mt(s))
        for s in (-1, 1) if tw else (0,): c.tube([g(s * gap + x, 11.4, 12 - .008 * x * x) for x in np.linspace(-(15 if tw else gap + 12), 15 if tw else gap + 12, 9)], [3.2], mats[s > 0][0])
    if p['torn'] > 0 and not tw: c.blob(g(0, 33, -2), (12, 19, 10), 'creamp', R=T); [c.mark(g(x, y, 8), -1.4, 6) for y in (26, 34, 42) for x in range(-6, 7)]
    heads = [turtle(c, g(s * (gap - 1 + 2 * pu), 53, 1), T, s, lean if not tw else 3 + 2 * np.sin(t + s), W_[s], p, p['eyes'], p['mouth'], p['joy'] > .5) for s in (-1, 1)]
    for s, e, k in ((-1, p['la'], p['long']), (1, p['lb'], 0)):
        a = g(s * (gap + 15), 43, 3); b = g(*e, 13); lm = lerp(a, b, .5) + T @ np.array([0, -6 + 14 * k, 2.]); L = bezier([a, lm, lm, b], 12); knit(c, L, (6.6, 5.6, 5.4), mats[s > 0], T); d = L[-1] - L[-2]; d /= np.linalg.norm(d)
        if k > .3: [c.blob(b + d * (3 + 3.6 * i) + T @ np.array([0, -2.2 * i * i * .4, 0]), (5.4 - .4 * i, 5 - .4 * i, 4), mats[0][i % 2], R=T) for i in range(5)]                                  # the sleeve goes on where the arm has ended
        else: c.blob(b + d * 5, (5, 4.6, 4.2), W_[s], R=T); [c.blob(b + d * 9 + T @ np.array([0, 2.4 * i, 1.]), 1, 'creamp') for i in (-1, 0, 1)]
    if tw: a, b = g(-gap + 14, 38, 12), g(gap - 14, 38, 12); m = lerp(a, b, .5) - T[:, 1] * 3; knit(c, [a, lerp(a, m, .7)], (4.6, 4), M, T); knit(c, [b, lerp(b, m, .7)], (4.6, 4), N, T); c.blob(m - T[:, 0] * 2, 4, 'skinA'); c.blob(m + T[:, 0] * 2, 4, 'skinB')
    if p['wrap'] > 0:                                                                                                                            # two turns around both, and the ladders in it say how long it will hold
        turns = 2 * min(1, p['wrap']); K = int(46 * turns); P = []
        for i in range(K + 1): v = i / 46; a = v * 6.283 - 1.9; P.append(g((gap + 24) * np.sin(a), 21 + 11 * v, 23 * np.cos(a)))
        for i in range(K): front = np.cos((i / 46) * 6.283 - 1.9) > -.35; front and c.tube([P[i], P[i + 1]], [5], M[(i // 5) % 2], new=i % 5 == 0)
        for i in range(K):
            if np.cos((i / 46) * 6.283 - 1.9) > .1:
                q = P[i] + T[:, 2] * 5; [c.mark(q + T[:, 1] * y, 1 if y else -1, 3) for y in (-2, 0, 2)]
                if (i * 7 % 23) / 23 < p['ladder']: [(c.mark(q + T @ np.array([0, y, .4]), INK, 5), c.mark(q + T @ np.array([1, y, .4]), INK if y % 2 else WHITE, 5), c.mark(q + T @ np.array([2, y, .4]), INK, 5)) for y in range(-4, 5)]
    if p['sleep'] >= 0: sleepy(c, heads[1] + (0, 14, 0), p['sleep'])
    return f.finish(MATS, g(*p['la'], 14), g(p['la'][0] - 5, p['la'][1], 14), g(*p['lb'], 14))


def frames():
    F = acts(REST, dict(pos=(6, 0, 0), pull=1., la=(-30, 50), lb=(58, 40), eyes='fierce', lean=-4), dict(pos=(6, 0, 0), pull=.9, la=(-70, 40), lb=(50, 28), eyes='fierce', mouth=1., lean=8), dict(pos=(-6, 0, 0), pull=1., la=(-20, 74), lb=(52, 24), eyes='fierce', lean=-9, squash=1.04, long=.2), dict(pos=(6, 0, 0), pull=.4, la=(-88, 36), lb=(46, 44), long=1., eyes='fierce', mouth=1., lean=11),
        dict(pos=(-8, 0, 0), pull=.05, lean=-10, la=(-48, 54), lb=(52, 52), eyes='shut', mouth=1.), (dict(la=(-34, 34), lb=(34, 34), pull=.5, eyes='glad', squash=1.02), dict(la=(-9, 36), lb=(9, 36), pull=.2, eyes='glad', squash=1.05)), dict(pos=(0, -5, 0), pull=.05, squash=.86, torn=1., la=(-40, 16), lb=(40, 16), eyes='shut'), lambda t: dict(pull=.35 + .12 * np.sin(6.283 * t), step=.3 * np.sin(6.283 * t)))
    F['down'] = F['down'][:2] + [REST | dict(torn=1., pull=.02, squash=.92, pos=(0, -4, 0), la=(-42, 16), lb=(42, 16), eyes='wide'), REST | dict(torn=1., pull=.0, squash=.92, pos=(0, -4, 0), la=(-42, 18), lb=(42, 18), eyes='glad', joy=1.)]
    F['wrapped'] = [REST | dict(wrap=1., ladder=k, pull=.1, la=(-46, 26), lb=(46, 26), phase=k) for k in (0, .3, .7)]; F['torn'] = [q | dict(torn=.7) for q in F['idle']]; F['two'] = [REST | dict(two=1., pull=0., joy=1., la=(-50, 20), lb=(50, 20), phase=i / 6) for i in range(6)]; return F
