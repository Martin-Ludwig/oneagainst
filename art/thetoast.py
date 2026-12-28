"""The Toast: a goblet on one thin leg that has been holding the same speech since the first course. As long as he talks nobody may get up."""
from threeships import *

W, H, OX, OY = SIZE = (212, 176, 106, 12)
MATS = SHIPS | {'claret': (R('4c1c4c', '7c3470', 'b05c94', 'e094b8', 'fcd4e0'), .6, .05)}
# talk: how many sheets of the speech are left, 3 to 0. swash: the drink in him leans over, hat: how far his foam is raised
REST = BASE | dict(lean=0, big=0., tilt=0., talk=3., swash=0., la=(-33, 66), lb=(33, 58), bent=0., foam=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-16); hop = p['hop']; D = T @ rot('z', p['tilt']); foot = g(0, 3 + max(hop, 0)); q = lambda x, y, z=0.: foot + D @ np.array([x + p['bent'] * (y / 60) ** 2, y - (hop < 0) * -hop * (y / 60), z], float)
    c.hull(q(0, 1), drum(1.4, 21, 36), 'crystal', R=D); c.hull(q(0, 4), drum(2.4, 16, 32, 4), 'crystal', R=D); c.hull(q(0, 1), drum(1, 21.8, 36), 'wine', R=D)
    c.tube([q(0, 5), q(0, 20), q(0, 38)], [2.6, 2.2, 3], 'crystal'); c.blob(q(0, 22), (5.4, 4.6, 5.4), 'wine', R=D); [c.blob(q(0, y), (3.6, 1.4, 3.6), 'wine', R=D) for y in (28, 16)]
    B = D @ rot('z', -p['bent'] * .8); o = q(0, 40); h = lambda x, y, z=0.: o + B @ np.array([x, y, z], float); R_ = [(0, 5), (4, 14), (9, 20.5), (16, 25), (26, 27.4), (38, 27), (50, 25), (56, 24.4)]; n = 28; c.new(); an = np.arange(n + 1) * 6.2832 / n
    for (y0, r0), (y1, r1) in zip(R_, R_[1:]):                                # his belly is glass, and one sees how much he has still got to say
        for i in range(n):
            a, b = an[i], an[i + 1]; m = (a + b) / 2; lvl = 36 + p['swash'] * np.cos(m) * .5; c.poly([h(r0 * np.cos(a), y0, r0 * np.sin(a)), h(r0 * np.cos(b), y0, r0 * np.sin(b)), h(r1 * np.cos(b), y1, r1 * np.sin(b)), h(r1 * np.cos(a), y1, r1 * np.sin(a))], 'claret' if (y0 + y1) / 2 < lvl else 'crystal', normal=B @ np.array([np.cos(m), .25 - .8 * (y1 < 17), np.sin(m)]), new=False)
    c.hull(h(0, 56), drum(1.2, 25.4, 36), 'wine', R=B); c.hull(h(0, 57.6), drum(.4, 23, 36), 'crystal', R=B)
    for y0, y1, x in ((20, 50, -19), (28, 46, -15.4)): [c.mark(h(x + (0 if y > 26 else (26 - y) * .5), y, 21), WHITE, 5) for y in np.arange(y0, y1, .5)]           # light on the glass
    r = np.random.default_rng(3)
    for i in range(9): c.mark(h(r.uniform(-15, 17), r.uniform(12, 31), 27), 1.6, 3)
    k = p['foam']; [c.blob(h(x * k, 58 + y * k, z), (s, s * .8, s), 'page', new=i == 0) for i, (x, y, z, s) in enumerate(((-15, 0, 6, 8), (-5, 2, 12, 9), (7, 1, 11, 9), (16, 0, 3, 8), (0, 4, 0, 11), (-9, 6, -3, 9), (9, 6, -3, 8), (1, 12, 0, 8), (5, 18, 0, 5)))]        # foam, combed like the hair of a chairman
    e = lambda x, y: h(x - 3, 34 + y, 27); eyes(c, e, 9, p['eyes'], 1.); ring(c, e(9, 0) + B[:, 2], B[:, 0], B[:, 1], 6, 1.1, 'wine', 25); c.tube([e(15, -1) + B[:, 2], e(19, -9), e(17, -18)], [.6], 'wine')                         # a monocle
    for s in (-1, 1): c.tube([e(1.2 * s, -7.4) + B[:, 2], e(6 * s, -9.4) + B[:, 2] * 2, e(11 * s, -6)], [2.6, 2.2, .6], 'ink')                                                      # and a moustache with two waves
    if p['mouth'] > .3: c.blob(e(0, -13) + B[:, 2] * .4, (5, 3.4, 1.6), 'ink')
    else: smile(c, lambda x, y: e(x, y - 12), 0., 2.6)
    bow(c, q(0, 34, 6), D, 1.1, 'grape', 'wine')
    H_ = [mitten(c, g, u, a, b_, (2.4, 2.1), 'tails', 'china', T, 1.1) for u, a, b_ in (((*p['la'], 20), (-23 + p['bent'], 68 + min(hop, 0), 6), (-2, -8, 8)), ((*p['lb'], 14), (23 + p['bent'], 68 + min(hop, 0), 4), (4, -8, 8)))]; L = p['talk']
    if L > .05:                                                               # the speech. Three sheets are glued together, and with each interruption one falls off
        t = H_[0] + T @ np.array([-7, 8, 5.]); N_ = int(3 + 10 * L); S = [t + T @ np.array([-2.4 * np.sin(i * .62) - .02 * i * i, -6 * i, 1.6 * np.sin(i * .9)]) for i in range(N_)]; low = foot[1]; j = 0; out = []
        for v in S: out.append(v if v[1] > low else np.array([v[0], low, v[2]]) + T @ np.array([-(low - v[1]) * .9, .6 * np.sin(j), 3.])); j += 1
        c.tube([t + T @ np.array([-10, 1, 0.]), t + T @ np.array([10, 1, 0.])], [2.2], 'page'); c.new(); u = T @ np.array([9., 0, 0])
        for i, (v, w) in enumerate(zip(out, out[1:])): c.poly([v - u, v + u, w + u, w - u], 'page', normal=T @ np.array([0, .3 * np.sin(i * .9), 1]), new=False); [c.mark(v + (w - v) * y + T @ np.array([x, 0, .6]), -2.2, 3) for y in (.25, .75) for x in np.arange(-6.6, 6.7 - (i * 5 % 4), .5) if int(x * 2 + i) % 7]
        [c.tube([out[i] - u, out[i] + u], [.7], 'pencil') for i in (10, 20) if i < N_ - 1]
    elif p['big'] < .5 and L < .05 and p['eyes'] != 'glad': c.tube([H_[0] + T @ np.array([-8, 5, 4.]), H_[0] + T @ np.array([8, 5, 4.])], [2.], 'page')
    if p['sleep'] >= 0: sleepy(c, h(20, 70, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], H_[1])


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-7, 0, 0), tilt=7, bent=8, la=(-26, 92), swash=-16, eyes='fierce', talk=1.), dict(pos=(13, 0, 0), tilt=-8, bent=-16, la=(-52, 60), lb=(24, 76), swash=22, eyes='fierce', mouth=1., talk=1.), dict(pos=(-6, 0, 0), la=(-34, 96), lb=(36, 96), foam=1.12, eyes='shut', mouth=1.), dict(pos=(10, 0, 0), tilt=-6, bent=-13, la=(-50, 78), lb=(42, 92), swash=16, eyes='fierce', mouth=1., foam=1.2),
        dict(pos=(-9, 0, 0), tilt=9, bent=10, la=(-38, 84), lb=(40, 84), swash=-24, eyes='wide', mouth=1., talk=2.), (dict(la=(-16, 62), lb=(16, 62), talk=0., eyes='glad'), dict(la=(-5, 64), lb=(5, 64), talk=0., eyes='glad')), dict(hop=-22, tilt=4, bent=14, la=(-34, 26), lb=(38, 26), swash=20, foam=.7, talk=0., eyes='shut'), lambda t: dict(swash=5 * s(t), lb=(33 + 2 * s(t), 58 + 3 * s(t))),
        dict(speak=[dict(la=(-34, 88), lb=(38 + q, 78 + 2 * q), mouth=m, eyes=e, tilt=1 - q * .3) for q, m, e in ((0, 1., 'open'), (4, 0., 'shut'), (0, 1., 'open'), (-3, .2, 'open'))], speak2=[dict(la=(-34, 88), lb=(38, 78), mouth=1., talk=2.)] * 2, speak1=[dict(la=(-34, 88), lb=(38, 78), mouth=1., talk=1.)] * 2, lost=[dict(la=(-30, 74), lb=(30, 46), eyes='wide', talk=0., swash=4), dict(la=(-30, 72), lb=(30, 44), eyes='wide', talk=0., swash=-4)]))
    return F
