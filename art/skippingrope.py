"""Skipping Rope: it stands on its two handles and jumps through itself. Now and then it stays caught in there, mostly on purpose."""
from whiteside import *

W, H, OX, OY = SIZE = (180, 190, 92, 12)
MATS = QUIET | {'ropea': (R('8c4c1c', 'c07c2c', 'ecb050', 'fcd88c', 'fff4c8'), .05, .06), 'ropeb': (R('24486c', '3c74a0', '6ca4cc', 'a8d4ec', 'e8f8ff'), .05, .06)}
REST = BASE | dict(turnr=0., gap=0., hop=0., lean=0, tilt=0., caught=0.)


def strand(c, P, r=4.):
    """A thick rope in two colors, so that one sees it turn."""
    P = np.array(bezier(P, 34)) if len(P) < 9 else np.array(P); n = len(P); j = 0
    for i in range(0, n - 1, 3): c.tube([*P[i:min(n, i + 4)]], [r], ('ropea', 'ropeb')[(j // 1) % 2], new=i == 0 or True); j += 1


def draw(p):
    f, c, T, g_ = stand(p, SIZE, 1., tip=-8); g = lambda x, y, z=0.: g_(x, y + p['hop'], z); gp = p['gap']; q = T @ rot('z', p['tilt'])
    # the handles are its legs, turned wood with a round end
    top = []
    for s, z in ((-1, 6), (1, -4)):
        x = s * (15 + gp); t = T @ rot('z', s * (6 + gp * .5)); m = lambda y: g(x, 0, z) + t @ np.array([0, y, 0.]); c.hull(m(4), drum(4, 7.4, 18, 6), 'planks', R=t); c.hull(m(16), drum(9, 5.4, 18, 6.4), 'planks', R=t); c.hull(m(25), drum(2, 7, 18), 'mustard', R=t); [c.hull(m(y), drum(.9, 6.4, 18), 'planks2', R=t) for y in (11, 15)]; top.append(m(27))
    # what is left of the rope is wound up in the middle, and there it has its face
    o = g(0, 62, 0); k = lambda x, y, z=0.: o + q @ np.array([x, y, z], float); [strand(c, [a, a + T @ np.array([-s * 1, 10, 0]), k(s * 7, -19, 0)], 3.8) for s, a in zip((-1, 1), top)]
    for i, y in enumerate(np.linspace(-16, 16, 5)): r = 21 - .020 * y * y * 1.6; strand(c, [k((r + .6 * (i % 2)) * np.sin(a), y + 2.4 * np.sin(a + i), r * .92 * np.cos(a)) for a in np.linspace(0, 6.283, 28)], 4.6)
    c.blob(k(0, 0, 0), (18, 19, 17), 'ropea', R=q); e = p['eyes']; h = lambda x, y: k(x, y, 24.6); c.hull(k(0, 1, 22.6), drum(1.6, 14, 24), 'cream', R=q @ rot('x', 90)); mini(c, h, 0, 3, e if e != 'wide' else 'open', .6 if e not in ('fierce', 'glad') else 0, 2.1 if e != 'wide' else 2.8, 5.4); [c.mark(h(x, -5 + .07 * x * x - y), INK, 12) for x in np.arange(-3.4, 3.5, .5) for y in np.arange(0, .7 + 4 * p['mouth'], .5)]
    # the big loop goes over its head and under its feet
    a = 6.283 * p['turnr']; w = 54 + 10 * p.get('big', 0); R_ = 66 + 13 * p.get('big', 0)
    if p['caught']: strand(c, [k(-19, 12, 6), g(-46, 88, 12), g(-52, 30, 22), g(-10, 8, 26), g(34, 12, 22), g(48, 44, 12), k(19, 8, 6)], 3.6)
    else: P = [(-20, 8, 0), (-w, 6 + R_ * .52 * np.cos(a), R_ * .5 * np.sin(a)), (-w * .8, 4 + R_ * 1.24 * np.cos(a), R_ * 1.1 * np.sin(a)), (0, 2 + R_ * 1.36 * np.cos(a), R_ * 1.3 * np.sin(a)), (w * .8, 4 + R_ * 1.24 * np.cos(a), R_ * 1.1 * np.sin(a)), (w, 6 + R_ * .52 * np.cos(a), R_ * .5 * np.sin(a)), (20, 8, 0)]; strand(c, [k(*v) for v in P], 3.6)
    if p['sleep'] >= 0: sleepy(c, k(0, 30, 8), p['sleep'])
    return f.finish(MATS, k(-30, 30, 10), k(-30, 30, 10), k(0, 0, 20))


def frames():
    F = acts(REST, dict(turnr=-.10, lean=-6, squash=.94), dict(turnr=.30, lean=12, pos=(-10, 0, 0), hop=6, mouth=.8), dict(hop=16, turnr=0., eyes='wide', gap=3), dict(turnr=.34, lean=16, hop=8, pos=(-14, 0, 0), mouth=1., gap=5), dict(caught=1., lean=-12, eyes='shut', tilt=-8), (dict(hop=12, turnr=0., eyes='glad', mouth=.5), dict(hop=0, turnr=.12, eyes='glad', squash=.94)), dict(caught=1., eyes='shut', tilt=12, gap=8, squash=.92), lambda t: dict(turnr=.05 * np.sin(6.283 * t), hop=2.5 * abs(np.sin(6.283 * t))))
    F['trips'] = [REST | dict(caught=1., tilt=-10, lean=-9, eyes='wide', mouth=.6), REST | dict(caught=1., tilt=6, eyes='glad')]; return F
