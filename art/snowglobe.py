"""Snow Globe: a house, a tree and a lot of night in one ball. It shakes itself, so that something happens inside."""
from mountain import *

W, H, OX, OY = SIZE = (160, 140, 80, 12)
MATS = HUSH
REST = BASE | dict(lean=0, big=0., la=(-21, 34), lb=(21, 34), roll=0., stir=.25)


def inside(u, v, t, stir, fill, seed=4):
    """The picture behind the glass at u, v from -1 to 1, or None for the night."""
    ground = -.52 + .5 * fill + .06 * np.sin(u * 5)
    if v < ground: return SNOW[1] if v < ground - .14 else SNOW[3]
    if abs(u + .2) < .27 and v < -.02 + .4 * fill: return hexc('ffd878') if abs(u + .2) < .1 and -.4 + .4 * fill < v < -.16 + .4 * fill else hexc('6c3c48')
    if abs(u + .2) < .4 - (v - .4 * fill + .04) * 1.15 and v < .32 + .4 * fill: return SNOW[0]
    if abs(u - .38) < .24 * (1 - ((v + .5) % .28) * 2.2) * (1 - (v + .5) * .7) + .02 and v < .22: return hexc('3c9080')
    return None


def draw(p):
    b = p['big']; k = 1 + .14 * b; f, c, T, g = stand(p, SIZE, 1.04 * k, tip=-10); hop = p['stir'] * 1.6 * abs(np.sin(p['phase'] * 6.283)); o = g(0, 19 + hop); h = lambda x, y, z=0.: o + T @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): boot(c, f.o + T @ np.array([8 * s, 2, 4]), T, 'teal', 1.05); c.tube([h(7 * s, -8, 2), f.o + T @ np.array([8 * s, 4, 3])], [2.6], 'plinth')
    c.hull(h(0, -5), drum(3.6, 19.5, 26, 17), 'plinth', R=T); c.hull(h(0, 2), drum(6.2, 17, 26, 14.5), 'plinth', R=T); c.hull(h(0, 8.6), drum(1.6, 15.6, 26), 'gold', R=T)
    face(c, lambda x, y: h(x, 3 + y * .8, 16.4), 5, p['eyes'], p['mouth'])
    Q = T @ rot('z', p['roll']); r = 20.5; m = h(0, 27); c.blob(m, r, 'dome'); F = facing(c); t = p['phase']; fill = .2 + .62 * b
    A = rot('z', -p['roll'] * 1.4)[:2, :2]
    for x in np.arange(-r, r, .5):
        for y in np.arange(-r, r, .5):
            if x * x + y * y > (r - 1.8) ** 2: continue
            u, v = A @ np.array([x, y]) / r; q = inside(u, v, t, p['stir'], fill); q is not None and c.mark(m + F @ np.array([x, y, np.sqrt(r * r - x * x - y * y)]), q, 2)
    rng = np.random.default_rng(7)
    for i in range(int(16 + 40 * p['stir'] + 16 * b)):
        a, d, s = rng.uniform(0, 6.283), r * .84 * rng.uniform(.1, 1) ** .5, rng.uniform(.5, 1); a += t * 6.283 * p['stir'] * (1 if i % 2 else 2) * (i % 3 > 0); x, y = d * np.cos(a), d * np.sin(a)
        [c.mark(m + F @ np.array([x + i_, y + j, np.sqrt(max(0, r * r - x * x - y * y))]), SNOW[3], 3) for i_ in (0, .5) for j in (0, .5)]
    [c.mark(m + F @ np.array([16.4 * np.cos(a), 16.4 * np.sin(a), 11]), SNOW[3], 5) for a in np.arange(2.0, 2.75, .02)]                                       # where the light falls on the glass
    if b: cap(c, h(0, 46), T, (9, 4.2, 9), 4)
    A_ = mitten(c, g, (*p['la'], 12), (-16, 21, 4), (-4, -5, 2), (2.6, 2.2), 'plinth', 'teal', T, .95); B = mitten(c, g, (*p['lb'], 12), (16, 21, 4), (4, -5, 2), (2.6, 2.2), 'plinth', 'teal', T, .95)
    if p['sleep'] >= 0: sleepy(c, h(17, 42, 6), p['sleep'])
    return f.finish(MATS, A_, A_, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(-4, 0, 0), lean=-10, roll=-16, la=(-23, 38), lb=(19, 32), eyes='fierce', stir=.6), dict(pos=(13, 0, 0), lean=20, roll=26, la=(-26, 30), lb=(17, 42), eyes='fierce', mouth=1., stir=1.), dict(pos=(-3, 6, 0), lean=-8, roll=-30, la=(-22, 44), lb=(22, 28), eyes='fierce', stir=1.),
                dict(pos=(17, 0, 0), lean=26, roll=46, squash=.92, la=(-24, 26), lb=(18, 46), eyes='fierce', mouth=1., stir=1.), dict(pos=(-6, 1, 0), lean=-15, roll=-20, la=(-26, 44), lb=(24, 44), eyes='shut', mouth=1., stir=.9),
                (dict(la=(-13, 16), lb=(13, 16), eyes='glad'), dict(la=(-4, 16), lb=(4, 16), eyes='glad')), dict(pos=(0, -4, 0), lean=-10, squash=.9, roll=24, la=(-27, 8), lb=(27, 8), eyes='shut', stir=0.), lambda t: dict(roll=7 * s(t), la=(-21 + 1.4 * s(t), 34 + 2 * s(t)), lb=(21 + 1.4 * s(t), 34 - 2 * s(t))))
