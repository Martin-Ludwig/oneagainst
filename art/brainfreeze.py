"""Brain Freeze: an icicle with a headband, friendly and very patient. He hurts a little, and he means it well."""
from kitchenfolk import *
import smallcube

W, H, OX, OY = SIZE = (260, 230, 134, 12)
MATS = smallcube.MATS | {'icem': (R('3c6c9c', '78b0d8', 'b8e4f4', 'f0fcff', 'ffffff'), 1.1, .02), 'band': (R('7c3064', 'c45c94', 'f498bc', 'ffd8e4'), .1, .05), 'band2': (R('a88c9c', 'e4d4d8', 'fff8f4', 'ffffff'), .05, .04)}
REST = BASE | dict(lean=0, la=(-50, 48), ra=(50, 48), step=0., size=1., open_=0., wag=0.)


def draw(p):
    """size: 1 whole, .84 and .68 after he has dripped for a while. open_: for a moment he stands open."""
    f, c, T, g = stand(p, SIZE, 1.05, tip=-10); D = T @ rot('z', p['lean']); q = p['squash']; S = p['size']; k = lambda x, y, z=0.: g(0, p['hop']) + D @ np.array([x * S, y * q * S, z * S], float); m = 'icem'
    S < 1 and c.blob(g(4, 1.4, 4), (30 + 60 * (1 - S), 1.8, 16), 'icel')
    for s in (-1, 1): b = g((8 * s + 9 * p['step'] * s) * S, 3.4 + p['hop'] * .6, 5); c.tube([k(5 * s, 24), b], [3.2 * S], m); c.blob(b + np.array([-3, 0, 1.]), (8 * S, 4, 5 * S), 'band')
    # wide on top, a point below, as an icicle hangs; four smaller ones grow beside him
    c.hull(k(0, 50), drum(34 * S * q, 7 * S, 9, 25 * S), m, R=D @ rot('y', 12)); c.hull(k(0, 100), drum(18 * S * q, 25 * S, 9, 28 * S), m, R=D @ rot('y', 12)); c.blob(k(0, 118), (28 * S, 13 * S * q, 24 * S), m)
    for x, y, l, r in ((-24, 96, 38, 6), (24, 98, 46, 7), (-13, 80, 34, 6), (17, 72, 26, 5)): c.hull(k(x, y - l / 2, 8 if abs(x) > 20 else 14), drum(l / 2 * S, .8, 8, r * S), m, R=D)
    for x, y, r in ((-16, 126, 8), (2, 131, 10), (17, 126, 8)): c.blob(k(x, y, 2), (r * S, r * .8 * S, r * S), 'whitew')
    ring = [k(27.4 * np.cos(a), 112 + 1.4 * np.sin(a), 26 * np.sin(a)) for a in np.linspace(0, 6.283, 26)]; c.tube(ring, [5.4 * S], 'band'); c.tube([v + D @ np.array([0, 0, .4]) for v in ring], [2 * S], 'band2'); c.tube([k(6, 98, 24), k(2, 60, 14), k(0, 30, 7)], [1.4 * S], 'whitew', new=False)
    h = lambda x, y: k(-3 + x, 94 + y, 26.6 - .014 * x * x + .06 * y); look(c, h, p, 0, 1, 4.6 * S, 10, .3); lips(c, h, p, 0, -9, 4.4 * S, .3)
    if p['open_']: [c.tube([k(x, y, 24), k(x + 4, y - 9, 22), k(x - 1, y - 17, 20)], [1.1], 'mist' if 'mist' in MATS else 'band') for x, y in ((9, 82), (-9, 76))]; c.blob(k(1, 64, 18), (6 * S, 9 * S, 5 * S), 'icel')
    if S < 1: smallcube.drops(c, k, [(-24, 52, 10), (22, 46, 10), (-10, 38, 14)][:2 + (S < .8)])
    H_ = arms(c, k, g, p, m, 23 * S, 78 * S, 6, (3.6, 3.2, 3), 'whitew', 6., 26); p['sleep'] >= 0 and sleepy(c, k(26, 130, 4), p['sleep']); return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    """w1_, w2_ in front of every pose: he has become smaller and drips. waits: he shows what comes, opens: four drops, now it hurts him, practises: one step at a time, waves."""
    f = lambda **k: REST | k; F = moves(REST, 80, 108, 50, sway=lambda t: dict(lean=1.4 * np.sin(6.283 * t))); F['waits'] = [f(la=(-30, 104), eyes='shut'), f(la=(-30, 108), eyes='open')]; F['opens'] = [f(open_=1., eyes='wide', mouth=.5, lean=-6), f(open_=1., eyes='shut', lean=-4)]; F['practises'] = [f(la=(-46, 70), ra=(40, 60), step=1., eyes='glad'), f(la=(-40, 60), ra=(46, 70), eyes='glad')]; F['waves'] = [f(la=(-46, 100), eyes='glad'), f(la=(-58, 94), eyes='glad')]; F['talk'] = [f(mouth=.45), REST]
    base = {a: F[a] for a in ('idle', 'wind', 'slash', 'raise', 'final', 'hurt', 'down', 'waits', 'opens', 'waves')}
    for n, s in (('w1_', .84), ('w2_', .68)): F |= {n + a: [q | dict(size=s) for q in v] for a, v in base.items()}
    return F
