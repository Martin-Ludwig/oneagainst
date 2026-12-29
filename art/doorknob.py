"""Door Knob: visitors push, prisoners pull, and it blushes either way."""
from nest import *

W, H, OX, OY = SIZE = (124, 116, 66, 12)
HOT = R('8c4418', 'd07038', 'f8a868', 'fcd4a4', 'fff4e0')
MATS = NEST | {'hot0': NEST['goldn'], 'plated': (R('4c3018', '80582c', 'b48848', 'dcbc7c'), .6, .03)} | {f'hot{i}': (R(*[''.join(f'{int(round(255 * ((1 - i / 2) * a + i / 2 * b))):02x}' for a, b in zip(np.array(x, float) / (255 if max(x) > 1 else 1), np.array(y, float) / (255 if max(y) > 1 else 1))) for x, y in zip(NEST['goldn'][0], HOT)]), .9, .03) for i in (1, 2)}
REST = BASE | dict(lean=0, turn=0., hot=0, step=0., la=(-26, 26), ra=(25, 26))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-12); D = T @ rot('z', p['lean']); st = p['step']; k = lambda x, y, z=0.: g(0, 46) + D @ np.array([x, y * p['squash'], z], float); m = f"hot{int(round(p['hot']))}"
    for s in (-1, 1): leg(c, k(8 * s, -20, 0), g(9 * s + 8 * st * s, 3 + 5 * max(0, st * s), 5 * s), 2.6, 'plated', (7, 3.4, 5), 'inkn')
    F = facing(c); q = lambda x, y, z=0.: k(0, 0, 0) + D @ np.array([x, y, z], float)
    c.hull(k(0, 0, -11), slab(16, 27, 2.4, 8), 'plated', R=D); [c.blob(k(0, y, -7.6), 2.6, 'goldn') for y in (-22, 22)]; c.blob(k(0, 0, -6), (14, 14, 6), 'goldn'); c.blob(k(0, 0, 6), (23, 22, 17), m)
    n = D @ rot('z', p['turn']); h = lambda x, y: k(0, 0, 0) + n @ np.array([x - 2, y, 23.4 - .018 * (x * x + y * y)], float); look(c, h, p, 0, 3, 2.6, 7.6, .3); lips(c, h, p, 0, -6, 3.6, .04); [c.blob(h(13 * s, -3), (3.4, 2.4, 1.4), 'blush') for s in (-1, 1)]
    H_ = [];
    for s, e in ((-1, p['la']), (1, p['ra'])): b = g(*e, 14); ends(c, k(18 * s, -6, 2), b, 'plated', (3, 2.6, 2.4), 'papern', 4.6, (3 * s, -6, 3)); H_.append(b)
    if p['sleep'] >= 0: sleepy(c, k(18, 26, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[1], h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(turn=28, eyes='fierce', la=(-14, 44), pos=(8, 0, 0), hot=1), dict(turn=-24, eyes='fierce', la=(-46, 42), lean=9, pos=(-18, 0, 0), step=1., hot=1), dict(turn=60, eyes='fierce', la=(-16, 66), ra=(18, 66), hot=2, lean=-6), dict(turn=-40, eyes='shut', la=(-50, 30), ra=(-34, 42), lean=16, pos=(-26, 0, 0), step=1., hot=2, mouth=1.), dict(turn=-16, eyes='shut', lean=-10, hot=2), (dict(eyes='shut', hot=1, la=(-10, 46), ra=(8, 46)), dict(eyes='glad', hot=2, la=(-13, 48), ra=(12, 48), mouth=.5)), dict(turn=90, squash=.86, eyes='shut', la=(-24, 10), ra=(24, 10)), lambda t: dict(turn=4 * s(t))); F['blushes'] = [REST | dict(hot=i, eyes='wide') for i in (1, 2)]; return F
