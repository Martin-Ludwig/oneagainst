"""Porthole: one large eye in a frame of brass. It only ever looks at the other ship."""
from gangway import *

W, H, OX, OY = SIZE = (176, 132, 88, 12)
MATS = GANG
REST = BASE | dict(lean=0, big=0., la=(-23, 17), lb=(20, 14), look=(3.6, .6), lid=52., hop=0., foot=0., blink=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.06, tip=-14); y0 = 31 + p['hop']; D = T; o = g(0, y0); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); w = p['squash']
    for s in (-1, 1):
        k = p['foot'] if s < 0 else 0; ft = f.o + T @ np.array([7 * s - 25 * k, 2 + p['hop'] * .6 + 13 * k, 4 + 6 * k]); c.tube(bezier([h(6 * s, -14 * w, 0), h(6 * s - 6 * k, -19 * w, 3), ft], 7), [2.6, 2.2], 'steel'); c.blob(ft + T @ np.array([-1.6, 0, 1]), (5.4, 3, 4.4), 'coal' if 'coal' in MATS else 'steel', R=T)
    disc_ = lambda q, half, r, mat, E=D, n=26: c.hull(q, [((0, 0, s), half) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), r) for a in np.arange(n) * 2 * np.pi / n], mat, R=E)
    # the lid hangs behind it on a hinge, like a door that nobody shuts
    E = D @ rot('y', p['lid']); q = h(17.4, 0, -3) + E @ np.array([15, 0, 0]); disc_(q, 1.8, 15.4, 'brass', E); disc_(q + E @ np.array([0, 0, -1.4]), 1.4, 11, 'steel', E); disc_(q + E @ np.array([0, 0, 1.4]), 1.4, 11, 'steel', E); [c.hull(h(17.4, y, 0), drum(3, 2.4, 10), 'steel') for y in (-6, 6)]
    disc_(o, 4.4, 18.4, 'brass'); disc_(h(0, 0, 1.4), 4.2, 15, 'hemp2' if False else 'steel'); disc_(h(0, 0, 2.2), 4.2, 13.4, 'bloom')
    for a in np.arange(8) * .7854 + .39: c.blob(h(16.6 * np.cos(a), 16.6 * np.sin(a), 4.6), 1.8, 'steel')
    F = facing(c); u, v = p['look']; m = lambda x, y, t: c.mark(h(0, 0, 6.8) + D @ np.array([x, y, 0]), t, 10); e = p['eyes']
    for x in np.arange(-13, 13.1, .5):
        for y in np.arange(-13, 13.1, .5):
            if np.hypot(x, y) > 12.6: continue
            d = np.hypot(x - u, y - v); top = 2.2 - x * .55 if e == 'fierce' else 13                                                     # a heavy lid, and it slants towards whoever disturbs it
            if e in ('shut', 'glad'): q_ = 2 - .05 * x * x if e == 'glad' else .035 * x * x - 5; m(x, y, INK if abs(y - q_) < .9 else hexc('f0c058' if y > 5 else 'd8a040')); continue
            if y > top + 4: m(x, y, hexc('d8a040')); continue
            if y > top + 3: m(x, y, INK); continue
            if d < 3.4: m(x, y, INK)
            elif d < 7: m(x, y, hexc('2c7c94' if d > 5.8 else '58b4bc'))
            if np.hypot(x - u + 2.2, y - v - 2.4) < 1.4: m(x, y, WHITE)
    if p['big']: c.hull(h(0, 20, 0), drum(2, 8, 14, 10), 'coal' if 'coal' in MATS else 'steel')
    A = mitten(c, g, (*p['la'], 16), (-17, y0 - 3, 3), (-3, -3, 4), (2.1, 1.9), 'steel', 'glove', T, .9); B = mitten(c, g, (*p['lb'], 14), (15, y0 - 6, 5), (4, -3, 4), (2.1, 1.9), 'steel', 'glove', T, .9); toe = f.o + T @ np.array([-34, 15, 10])
    if p['sleep'] >= 0: sleepy(c, h(10, 20, 4), p['sleep'])
    return f.finish(MATS, A, toe if p['foot'] > .4 else A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); return acts(REST, dict(pos=(-6, 0, 0), lean=-6, la=(-12, 27), lb=(18, 30), eyes='fierce', look=(-1, 0)), dict(pos=(9, 0, 0), lean=9, la=(-42, 32), lb=(18, 22), eyes='fierce', look=(-4.6, 0)), dict(pos=(-6, 0, 0), lean=-14, hop=2, foot=.2, la=(-20, 40), lb=(24, 38), eyes='fierce', look=(-2, 0)), dict(pos=(10, 4, 0), lean=-20, hop=7, foot=1., la=(-14, 44), lb=(27, 30), eyes='fierce', look=(-4.6, -1.4)),
        dict(pos=(-6, 0, 0), lean=-14, la=(-24, 38), lb=(24, 38), lid=20, eyes='shut'), (dict(la=(-13, 22), lb=(12, 22), eyes='glad'), dict(la=(-5, 22), lb=(4, 22), eyes='glad')), dict(hop=-10, squash=.5, lean=-6, la=(-26, 5), lb=(24, 5), lid=12, eyes='shut'), lambda t: dict(look=(4.6, .6 + 1.2 * s(t)), lid=52 + 5 * s(t)),
        dict(sigh=[dict(look=(5.4, 2.4), la=(-13, 22), lb=(12, 24)) for _ in range(2)]))
