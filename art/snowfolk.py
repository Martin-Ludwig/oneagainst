"""The snow people of Whitecap: every one of them has once been built by a guest, and one can see that. who chooses hat, scarf and the shape, k the
size, and the small ones are the children who stand behind Nana Flake."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 120, 130, 60, 10
SCARF = ('aqua', 'sun', 'shawl', 'wool', 'candy', 'green')


def body(c, at, T, who=0, k=1., wave=0., nose=True, sad=False, thaw=False):
    r = np.random.default_rng(who + 5); q = lambda *v: np.array(at, float) + T @ (np.array(v, float) * k); n = 2 if who % 3 == 1 else 3; m = SCARF[who % 6]; w = 1 + .16 * r.random()
    balls = ((11, 15 * w, 13), (28, 11 * w, 10), (42, 9, 9)) if n == 3 else ((11, 15 * w, 13), (30, 11, 11)); [c.blob(q(0, y, 0), (a * k, b * k, a * k), 'snow', R=T, new=i > 0) for i, (y, a, b) in enumerate(balls)]
    y, a, _ = balls[-1]; F = T @ rot('y', -14); h = lambda *v: q(0, y, 0) + F @ (np.array(v, float) * k)
    for s in (-1, 1): e = h(a * .88, 2.4, 3.6 * s); c.blob(e, (1.2 * k, (2.1 if not sad else 1.4) * k, 1.9 * k), 'soot', R=F); c.mark(e + F @ np.array([1.4 * k, .7 * k, .4 * k]), hexc('ffffff'))
    if nose: carrot(c, h(a * .9, -.6, 0), h(a + 8 + 3 * r.random(), -1.6, 1), 2.2 * k, False)
    [c.blob(h(a * .9 - .05 * z * z, -4.4 + (.10 if not sad else -.08) * z * z + (0 if not sad else .8), z), .8 * k, 'soot') for z in (-4, -2, 0, 2, 4)]
    ys = y - a * .86; c.tube([q(9.4 * np.cos(t), ys, 9.4 * np.sin(t)) for t in np.linspace(0, 6.283, 17)], [2.6 * k], m); c.tube([q(9.6, ys, 4), q(12, ys - 9, 6), q(13.4, ys - 15, 6)], [2.4 * k, 2 * k], m)
    for i in range(3): c.blob(q(14.4 * w - .5 * i * i - (i > 1) * 2, 20 - 5 * i + (n == 3) * 7, 0), 1.2 * k, 'soot')
    ay = 28 if n == 3 else 22
    for s in (-1, 1):
        up = wave if s > 0 else wave * .3; el = q(4, ay + 1 + 8 * up, 18 * s); hd = q(9, ay - 6 + 26 * up, (22 + 2 * up) * s); c.tube([q(0, ay, 9 * s), el, hd], [1.4 * k, 1.1 * k], 'edge')
        if (who + (s > 0)) % 2: c.blob(hd, (2.4 * k, 3 * k, 2.6 * k), m)
        else: [c.tube([hd, hd + T @ (np.array([1.5, 4, 2.4 * j]) * k)], [.7 * k], 'edge') for j in (-1, 0, 1)]
    top = y + a * .82; u = who % 6
    if u == 0: c.hull(q(0, top + 2, 0), drum(4.6 * k, 6.4 * k, 14, 5 * k), 'hoop', R=T @ rot('z', 8)); c.tube([q(6 * np.cos(t), top + 7, 6 * np.sin(t)) for t in np.linspace(-.6, 3.7, 12)], [.7 * k], 'soot')       # a bucket
    elif u == 1: c.blob(q(-1, top + 1.6, 0), (9 * k, 6.4 * k, 9.2 * k), 'wool'); c.tube([q(9 * np.cos(t), top - .4, 9 * np.sin(t)) for t in np.linspace(0, 6.283, 15)], [1.9 * k], 'cream'); c.blob(q(-1, top + 9.4, 0), 3 * k, 'cream')
    elif u == 2: c.hull(q(0, top, 0), drum(1 * k, 13 * k, 18), 'post', R=T); c.hull(q(0, top + 3.6, 0), drum(3 * k, 7 * k, 16, 5.6 * k), 'post', R=T); c.hull(q(0, top + 2, 0), drum(1 * k, 7.6 * k, 16), 'aqua', R=T)      # a straw hat, for it is a seaside resort
    elif u == 3: c.hull(q(0, top + .4, 0), drum(1 * k, 9.6 * k, 16), 'soot', R=T); c.hull(q(0, top + 6, 0), drum(5.4 * k, 6 * k, 16, 6.6 * k), 'soot', R=T); c.hull(q(0, top + 2.4, 0), drum(1.2 * k, 6.4 * k, 16), 'candy', R=T)
    elif u == 4: [c.tube([q(9 * np.sin(t) * .2, y + 9.4 * np.cos(t), 9.6 * np.sin(t)) for t in np.linspace(-1.5, 1.5, 11)], [1.2 * k], 'aqua')]; [c.blob(q(0, y, 10 * s), (3 * k, 3.6 * k, 2 * k), 'aqua') for s in (-1, 1)]
    else: [c.tube([q(.5, top - 1, 1.5 * j), q(-1, top + 6, 4 * j)], [.9 * k], 'green') for j in (-1, 0, 1)]
    if thaw: [c.tube([q(9, 24 - 5 * i, 11 - 8 * i), q(10, 19 - 5 * i, 11 - 8 * i)], [.6 * k, 1.1 * k], 'ice') for i in range(3)]


def draw(p):
    f = Figure(p | dict(lean=0), SIZE, 1., yaw=44, pitch=9); body(f.c, f.o * (1, 0, 1), f.T, p.get('who', 0), p.get('k', .8), p.get('wave', 0), p.get('nose', True), p.get('sad', False), p.get('thaw', False)); return f.finish(MATS, np.zeros(3), np.zeros(3), np.zeros(3), ember=GLOW)


def frames(who=0, k=.8, **kw):
    b = BASE | dict(who=who, k=k) | kw; return dict(idle=[b, b], wave=[b | dict(wave=w) for w in (.6, .9, 1.)], sad=[b | dict(sad=True)])
