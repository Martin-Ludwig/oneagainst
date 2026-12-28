"""Snore: a large Z that has lost whoever it came from. It goes from bed to bed and asks, and nobody answers, for they are asleep."""
from nighttrain import *

W, H, OX, OY = SIZE = (140, 138, 70, 12)
MATS = TRAIN
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-26, 26), lb=(24, 24), puff=0., tail=1.)


def zed(c, k, s, r, mat='steamy', new=True):
    """One Z out of small clouds."""
    P = [np.array(q, float) for q in ((-17, 21), (17, 21), (-15, -19), (18, -19))]; c.new() if new else None; g = 0
    for a, b in zip(P, P[1:]):
        n = int(np.linalg.norm(b - a) / 4.4) + 1
        for t in np.linspace(0, 1, n): q = lerp(a, b, t); g += 1; w = r * (1 + .13 * np.sin(g * 1.9)); c.blob(k(*(q * s), 0), (w, w * .95, w * .86), mat, new=False)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.02 + .13 * b, tip=-14); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); P = T @ rot('z', p['tilt']); o = h(0, 40)
    k = lambda x, y, z=0.: o + P @ np.array([x, y * q, z], float); u = 1 + .12 * p['puff']
    for i in range(int(3 * p['tail'] + .01)):                                  # small ones trail behind it, and each is quieter than the one before
        a = p['phase'] * 6.283 + i; zed(c, lambda x, y, z=0., i=i, a=a: k(26 + 9 * i + x, 24 + 12 * i + 2 * np.sin(a) + y, -8 + z), .30 - .06 * i, 2.6 - .4 * i, 'liner')
    for s in (-1, 1): boot(c, f.o + T @ np.array([10 * s, 2, 4]), T, 'liner', 1.05)
    zed(c, k, u, 7.6 * u); face = lambda x, y: k(-2 + x, 21 * u + y, 8.4 * u); look(c, face, 6.4, p['eyes'], (2.2, 3.), worry=.7); snout(c, lambda x, y: k(-2 + x, 14.4 * u + y, 8), p['mouth'], 2.6, .6)
    c.hull(k(9, 30 * u, 1), drum(2.4, 7.4, 16, 6), 'livery', R=P @ rot('z', -18)); c.tube([k(10, 33 * u, 1), k(15, 39 * u, 1), k(24, 38 * u, 2), k(27, 31 * u, 3)], [5, 4, 2.6, 1.6], 'livery'); c.blob(k(27.4, 29 * u, 3), 3.2, 'gold' if b else 'creamw')                                 # a nightcap, as there has to be some order
    A = mitten(c, h, (*p['la'], 12), (-13, 40, 6), (-6, -4, 3), (3, 2.6), 'steamy', 'liner', T); B = mitten(c, h, (*p['lb'], 11), (15, 36, 6), (6, -4, 3), (3, 2.6), 'steamy', 'liner', T)
    if p['sleep'] >= 0: sleepy(c, k(6, 38, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(6, 0, 0), lean=-9, la=(-16, 60), puff=1., eyes='fierce'), dict(pos=(-11, 0, 0), lean=12, la=(-42, 32), eyes='fierce', mouth=.6), dict(pos=(0, 5, 0), puff=2.6, la=(-32, 48), lb=(32, 46), eyes='shut', mouth=.4), dict(pos=(-13, 0, 0), lean=13, puff=-1.4, la=(-40, 40), lb=(-10, 28), eyes='shut', mouth=1.),
                dict(pos=(6, 1, 0), lean=-12, la=(-26, 46), lb=(26, 44), eyes='wide', mouth=.6), (dict(la=(-16, 34), lb=(15, 34), eyes='glad'), dict(la=(-6, 34), lb=(6, 34), eyes='glad')), dict(squash=.66, tilt=8, la=(-34, 6), lb=(32, 6), eyes='shut'), lambda t: dict(puff=.5 * s(t), la=(-26, 26 + 1.6 * s(t))))
