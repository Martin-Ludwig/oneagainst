"""Auntie Once: a goldfish with a bun made of fins, in a glass on four lion's feet. Round the rim hang sixty minutes on sixty hooks, and one hook is empty.

water: how full the glass is. x: where she swims. blank: she has just forgotten everything."""
from smallstuff import *

W, H, OX, OY = SIZE = (236, 190, 122, 12)
MATS = STOVE | {'glas': (R('4c7cb0', '7cb4dc', 'b8e4f4', 'e8fcff', 'ffffff'), .6, .0), 'glab': (R('24386c', '345490', '4c78b4'), .2, .0), 'wat': (R('2c64a0', '4494c8', '78c8e4', 'b4f0f4'), .3, .0), 'fish': (R('a44c10', 'e08420', 'fcb43c', 'ffe07c', 'fffad0'), .6, .03), 'finn': (R('c87828', 'f8b458', 'ffe09c', 'fffae0'), .3, .03), 'minu': (R('ffd060', 'fff0a4', 'ffffff'), .1, .0)}
REST = BASE | dict(lean=0, step=0., hop=0., water=1., x=0., y=0., fin=0., blank=False, splash=0., la=(0, 0), ra=(0, 0))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); q = p['squash']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x, y * q, z], float)
    for x, z in ((-26, -14), (26, -14), (-30, 14), (30, 14)): u = p['step'] * (6 if x < 0 else -6); c.tube([k(x * .9, 26, z), g(x * 1.16 + u, 15 + p['hop'], z), g(x * 1.02 + u, 5 + p['hop'] * .8, z + 3)], [5, 6, 4.4], 'goldn'); [c.blob(g(x * 1.02 + u - 3 + 4 * i, 3 + p['hop'] * .8, z + 8), (3, 2.8, 3.4), 'goldn') for i in (-1, 0, 1)]
    # the glass: its back wall, water, she herself, and light on the front
    r = lambda y: 47 * np.sqrt(max(.05, 1 - ((y - 62) / 46) ** 2)) if y < 86 else 40 + (y - 86) * .5
    c.blob(k(0, 62, -6), (48, 45 * q, 30), 'glab', R=D); w = 28 + 58 * p['water']
    for i, y in enumerate(np.arange(24, w, 5.)): c.hull(k(0, y, -3), drum(3, r(y) - 2.6, 34), 'wat', R=D, new=i == 0)
    c.tube([k((r(w) - 3) * np.cos(a), w + 1.2 * np.sin(3 * a), (r(w) - 6) * .62 * np.sin(a)) for a in np.linspace(0, 6.283, 33)], [1.5], 'glas')
    n = D @ rot('z', p['nod']); y0 = min(56 + p['y'], w - 12); v = lambda x, y, z=0.: k(p['x'], y0, 42) + n @ np.array([x, y, z], float); fl = np.sin(6.283 * p['fin'])
    c.tube([v(18, 0, -4), v(27, 7 + 3 * fl, -5), v(35, 13 + 5 * fl, -6)], [4, 6, 2], 'finn'); c.tube([v(18, -1, -4), v(27, -7 + 3 * fl, -5), v(33, -14 + 4 * fl, -6)], [4, 5.4, 1.8], 'finn')
    c.blob(v(0, 0), (21, 15, 11), 'fish', R=n); c.blob(v(-9, -3, 3), (11, 9.4, 9), 'fish', R=n, new=False); c.tube([v(4, -3, 11), v(12, -8 - 2 * fl, 13), v(16, -13 - 3 * fl, 12)], [3, 4, 1.4], 'finn'); [c.tube([v(x, y + 3, 10.4), v(x + 2.4, y, 11), v(x, y - 3, 10.4)], [.7], 'finn') for x, y in ((6, 4), (11, 0), (12, 6))]
    # her bun: fins, folded and pinned
    for i in range(5): a = np.radians(60 + 24 * i); c.tube([v(-2, 13), v(-2 + 9 * np.cos(a), 16 + 8 * np.sin(a)), v(-2 + 5 * np.cos(a + .7), 18 + 8 * np.sin(a + .7))], [3, 4, 2], 'finn', new=i == 0)
    c.tube([v(-11, 17, 3), v(8, 24, 3)], [1], 'plumw'); c.blob(v(9, 24.4, 3), 2, 'plumw')
    h = lambda x, y: v(-10 + x, y, 12.2 - .03 * x * x)
    if p['blank']: [c.blob(h(5.4 * s, 2), (4.6, 5, 1.6), 'whitew', R=n) for s in (-1, 1)]; [c.blob(h(5.4 * s - .4, 2) + n @ np.array([0, 0, 1.6]), 1.3, 'inkn') for s in (-1, 1)]; c.blob(h(-1, -6), (1.8, 2.2, 1), 'inkn')
    else: look(c, h, p, 0, 2, 2.8, 5.8, 0.); lips(c, h, p, -1, -5.6, 2.2); p['eyes'] != 'fierce' and [c.tube([h(5.4 * s - 2, 6.4), h(5.4 * s + 2, 7)], [.7], 'finn') for s in (-1, 1)]
    [c.blob(k(p['x'] - 21 - 3 * i, min(y0 + 9 + 9 * i, w - 3), 40), 1.4 + .5 * i, 'glas') for i in range(3)]
    c.tube([k(-38, 82, 30), k(-43, 66, 30), k(-42, 50, 30)], [1.4, 2.2, 1.2], 'whitew'); c.tube([k(-36, 42, 30), k(-33, 37, 30)], [1.6], 'whitew'); c.tube([k(40, 76, 28), k(43, 62, 28)], [1.2], 'glas')
    # the rim, its hooks, and what hangs there: every one a minute, and one is missing
    c.tube([k(43 * np.cos(a), 94, 27 * np.sin(a)) for a in np.linspace(0, 6.283, 41)], [3], 'goldn')
    for i, a in enumerate(np.linspace(-.25, 3.39, 13)): o = k(45 * np.cos(a), 93, 29 * np.sin(a)); c.tube([o, o + D @ np.array([0, -5, 2]), o + D @ np.array([2.4, -6.4, 3])], [.9], 'goldn'); i != 8 and c.blob(o + D @ np.array([0, -8.4, 3]), 2.7, 'minu')
    for i in range(int(6 * p['splash'])): a = -2.4 + .9 * i; c.blob(k(-34 - 9 * i, 98 + 9 * np.sin(i * 1.4), 20), (3.4, 4, 3.4), 'wat')
    if p['sleep'] >= 0: sleepy(c, k(32, 112, 4), p['sleep'])
    return f.finish(MATS, v(-21, 0), v(21, 0), h(0, 0))


def frames():
    """forgets: two seconds of nothing. half_: her glass is half empty. pours: it fills again. talk, greets, still: she sees a feather."""
    s = lambda t: np.sin(6.283 * t); P = lambda **k: REST | k; F = acts(REST, dict(lean=-6, x=10., eyes='fierce', pos=(8, 0, 0)), dict(lean=11, x=-15., eyes='fierce', pos=(-14, 0, 0), step=1., mouth=.5, splash=.5), dict(hop=7., y=14., eyes='fierce', mouth=.8), dict(lean=14, x=-17., y=8., eyes='shut', mouth=1., pos=(-16, 0, 0), step=1., splash=1.), dict(lean=-9, x=8., eyes='shut'), (dict(eyes='shut'), dict(eyes='glad', y=4.)), dict(lean=-4, eyes='shut', y=-14., squash=.92), lambda t: dict(fin=t, y=2 * s(t)))
    F |= {f'half_{a}': [q | dict(water=.46) for q in F[a]] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down')}; F['forgets'] = [P(blank=True, fin=i / 6, y=1.5 * s(i / 6)) for i in range(6)]; F['talk'] = [P(mouth=.7, x=-6.), P(x=-6.)]; F['greets'] = [P(eyes='glad', x=-10., nod=n) for n in (0, 12, 0)]; F['still'] = [P(eyes='shut', y=-6.), P(y=-6.)]; F['pours'] = [P(water=w, eyes='glad') for w in (.46, .7, 1.)]; return F
