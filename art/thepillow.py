"""The Pillow: two people sleep on it, and nobody thanks it. Two of its corners are feet, two are hands, and a seam at its side has come undone."""
from threeships import *

W, H, OX, OY = SIZE = (216, 160, 112, 12)
MATS = SHIPS | {'tick': (R('6c8cac', 'a4c4d4', 'd4e8ec', 'f4fcfc', 'ffffff'), .05, .08), 'case': (R('847ca4', 'bcb4cc', 'e8e0e8', 'fffcf8', 'ffffff'), .05, .10), 'turq': (R('14585c', '2c8c88', '5cc0b4', 'a4e8dc'), .1, .05)}
# full: how much feather is in it, wide, high: its size, ha, hb: where its upper corners are drawn to, sigh: air goes out of it, tear: how far the seam has come undone, flat: it falls onto somebody
REST = BASE | dict(lean=0, big=0., full=1., wide=1., high=1., ha=(0, 0), hb=(0, 0), tilt=0., sigh=0., tear=.3, step=0., brow=0.)
N = 17


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.1, tip=-16); D = T @ rot('z', p['tilt']); k = p['full'] * (1 - .25 * p['sigh']); w, hh = 33 * p['wide'] * (.86 + .14 * k), 34 * p['high'] * (.74 + .26 * k) * (1 - .10 * p['sigh']); o = g(0, hh + 4 + p['hop']); U = np.linspace(-1, 1, N); wr = np.random.default_rng(5).normal(0, 1, (N, N)) * (1 - k) * 1.8
    corner = {(-1, 1): np.array([*p['ha'], 0.]), (1, 1): np.array([*p['hb'], 0.]), (-1, -1): np.array([0, max(p['step'], 0), 0.]), (1, -1): np.array([0, max(-p['step'], 0), 0.])}
    def at(u, v, side=1, off=0.):                                             # a point of its skin: the edges bend inwards, and every corner is a tip
        x = u * w * (1 - .20 * (1 - v * v)); y = v * hh * (1 - .19 * (1 - u * u)); z = (24 * k + 3) * max((1 - u ** 4) * (1 - v ** 4), 0) ** .55; sag = -7 * (1 - k) * (1 - u * u) * (v + 1) / 2; q = np.array([x, y + sag, z * side + off])
        for (a, b), d in corner.items(): q = q + d * max((1 + a * u) / 2, 0) ** 4.2 * max((1 + b * v) / 2, 0) ** 4.2
        return q
    P = np.array([[at(u, v) for v in U] for u in U]); P[..., 2] += wr * (1 - np.abs(U[:, None])) * (1 - np.abs(U[None])); n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6); h = lambda q: o + D @ np.asarray(q, float)
    c.new()
    for i in range(N - 1):
        for j in range(N - 1):
            m = 'turq' if i in (2, 13) else 'tick' if i in (1, 3, 12, 14) else 'case'; nn = n[i, j] + n[i + 1, j + 1]; nn = nn * np.sign(nn[2] + 1e-6); c.poly([h(P[i, j]), h(P[i + 1, j]), h(P[i + 1, j + 1]), h(P[i, j + 1])], m, normal=D @ (nn / np.linalg.norm(nn)), new=False)
    E = [at(u, v, 0) for u, v in [(q, -1) for q in U] + [(1, q) for q in U] + [(-q, 1) for q in U] + [(-1, -q) for q in U]]; c.tube([h(q) for q in E], [1.7], 'case', new=False)                                          # a border all around
    for (a, b) in corner:                                                     # tassels like little hands and feet
        q = at(a, b, 0); d = np.array([a * .75, b * .66 if b > 0 else -.15, 0]); c.tube([h(q), h(q + d * 5)], [2.6, 2.], 'turq'); [c.tube([h(q + d * 5), h(q + d * 10 + (-b * 2.4 * t * a, 2.4 * t * (1 if b > 0 else .3), 0))], [1.8, 1.3], 'turq', new=t == -1) for t in (-1, 0, 1)]
    for s in (-1, 1):                                                         # folds run from the corners to the middle
        for y0 in (-1, 1):
            for t0 in (.16, .3): [c.mark(h(at(s * (.94 - t), y0 * (.94 - t * (1 if t0 < .2 else .55)), 1, .6)), -1.1, 2) for t in np.arange(.04, .30, .012)]
    t = p['tear']; V = np.linspace(.30 - .5 * t, .30 + .5 * t, 9)              # the seam at its right side, and what looks out of it
    c.new(); [c.poly([h(at(.95 - .10 * np.sin(np.pi * i / 8) * (1 + t), V[i], 1, 1)), h(at(.985, V[i], 1, 1)), h(at(.985, V[i + 1], 1, 1)), h(at(.95 - .10 * np.sin(np.pi * (i + 1) / 8) * (1 + t), V[i + 1], 1, 1))], 'ink', normal=D[:, 2], new=False) for i in range(8)]
    for i, v in enumerate((.18, .34, .46)): q = np.array(at(.96, v, 1, 2)); a = 20 + 24 * i; d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), .1]); c.tube([h(q), h(q + d * 7), h(q + d * 12)], [1.6, 3.2, .6], 'swan')
    for v in np.arange(-.75, .95, .12): abs(v - .3) > .5 * t and c.tube([h(at(.96, v - .03, 1, .6)), h(at(.90, v + .03, 1, .8))], [.7], 'turq')
    e = lambda x, y: h(at((x - 3) / w, y / hh + .16, 1, 1.4)); m = lambda x, y, q=INK: c.mark(e(x, y), q, 9); kind = p['eyes']                         # a face pressed into it: heavy lids and a mouth that would rather say nothing
    for s in (-1, 1):
        X = 9.5 * s
        if kind in ('shut', 'glad'): [m(X + x, (-1 if kind == 'shut' else 1) * abs(x) * .4 + y) for x in np.arange(-4, 4.1, .5) for y in (0, .8)]
        else:
            [m(X + x, y, (1.8 if kind == 'wide' and x * x + y * y < 2 else INK)) for x in np.arange(-3, 3.1, .5) for y in np.arange(-3, 3.1, .5) if x * x + y * y < 9.4]; m(X + 1, 1, WHITE); m(X + .5, 1, WHITE)
            lid = 4.2 if kind == 'wide' else 2. if kind == 'open' else 2.6; [m(X + x, lid + (x * s * .55 if kind == 'fierce' else -x * s * .22) + y) for x in np.arange(-5, 5.1, .5) for y in (0, .8)]
        [m(X + x, -5.4 - .4 * np.sqrt(max(9 - x * x, 0)) * .6, -1.2) for x in np.arange(-3.4, 3.5, .5)]
    if p['sigh'] > .3 or p['mouth'] > .3: [m(x, y - 13) for x in np.arange(-4, 4.1, .5) for y in np.arange(-3, 3.1, .5) if (x / 4) ** 2 + (y / 3) ** 2 < 1]
    else: [m(x, -13 - .10 * x * x * (1 if kind != 'glad' else -1) + 1 + y) for x in np.arange(-4, 4.1, .5) for y in (0, .8)]
    if p['sigh'] > .3: [c.tube(bezier([e(-7, -13 + 3 * i) + D[:, 2] * 3, e(-16, -8 + 6 * i) + D[:, 2] * 6, e(-26 - 6 * i, -14 + 9 * i) + D[:, 2] * 8], 9), [1.8, .4], 'wind') for i in range(2)]
    if p['sleep'] >= 0: sleepy(c, h((20, hh + 8, 4)), p['sleep'])
    return f.finish(MATS, h(at(-1, 1)), h(at(-1, 1)), h(at(1, 1)))


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-9, 0, 0), tilt=-15, ha=(4, 12), hb=(6, 4), eyes='fierce', step=5), dict(pos=(16, 0, 0), tilt=20, ha=(-14, -6), hb=(2, 6), eyes='fierce', mouth=1., step=-6), dict(pos=(-12, 0, 0), hop=12, tilt=-24, ha=(2, 16), hb=(6, 14), wide=1.08, eyes='fierce', step=8), dict(pos=(24, 0, 0), hop=5, tilt=58, wide=1.22, high=.94, ha=(-6, 0), hb=(0, 4), eyes='fierce', mouth=1.),
        dict(pos=(-9, 0, 0), tilt=-12, wide=1.08, high=.90, ha=(-6, 6), hb=(6, 6), eyes='shut', mouth=1., tear=.6), (dict(ha=(14, 10), hb=(-14, 10), eyes='glad'), dict(ha=(26, 8), hb=(-26, 8), eyes='glad')), dict(tilt=84, hop=2, full=.35, eyes='shut', tear=.9), lambda t: dict(high=1 + .02 * s(t), ha=(0, 1.4 * s(t)), hb=(0, 1.4 * s(t + .1)), step=0),
        dict(sigh=[dict(sigh=q, eyes='shut', ha=(0, -4), hb=(0, -4)) for q in (.4, .9, 1, .5)], fall=[dict(pos=(30, 0, 0), hop=22, tilt=74, wide=1.2, eyes='shut'), dict(pos=(34, 0, 0), hop=0, tilt=88, wide=1.3, high=.8, eyes='shut')]))
    thin = dict(full=.32, tear=.75); F |= {'thin': [q | thin for q in F['idle']], 'thin_hurt': [q | thin for q in F['hurt']], 'thin_wind': [q | thin for q in F['wind']], 'thin_slash': [q | thin for q in F['slash']]}; F['soft'] = [REST | dict(full=.8, eyes='glad', ha=(3, 6), hb=(-3, 6), tear=.1)] * 2; return F
