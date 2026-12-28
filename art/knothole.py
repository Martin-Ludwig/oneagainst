"""Knothole: a short board with a knot in it that looks at everything."""
from yard import *

W, H, OX, OY = SIZE = (150, 128, 80, 12)
MATS = YARD | {'dark': (R('0c0814', '1c1020', '34202c', '503038'), .1)}
REST = BASE | dict(lean=0, big=0., la=(-20, 14), lb=(20, 14), shield=0., gx=0., gy=0., lid=.16)


def draw(p):
    b = p['big']; k = 1 + .12 * b; f, c, T, g = stand(p, SIZE, 1.04 + .08 * b, tip=-18); D = T; o = g(0, 28); h = lambda x, y, z=0.: o + D @ np.array([x, y * p['squash'], z], float)
    for s in (-1, 1): ft = f.o + T @ np.array([6 * s, 2, 3]); c.tube([h(6 * s, -18, 0), ft], [2.2], 'trunk'); boot(c, ft, T, 'trunk', .9)
    m = 'pine' if not b else 'trunk'; c.hull(h(0, 0, 0), slab(14, 22, 3.6, .5), m, R=D); [spike(c, h(x, 18, z), h(x + 1.6, 22 + l, z), 3.6, m, new=False) for x, l, z in ((-11, 5, 0), (-6, 11, .4), (0, 6, 0), (5, 13, .4), (11, 7, 0))]                 # broken off at the top
    seam = hexc('8c5828' if not b else '3c2820')
    for x in (-12, -9.4, 9.4, 12): [c.mark(h(x, y, 4), seam, 2) for y in np.arange(-21, 20, .5)]
    for r in (12.4, 14.8): [c.mark(h(x_, y_, 4), seam, 2) for a in np.arange(0, 6.283, .05) for x_, y_ in ((r * .82 * np.cos(a), 5 + r * np.sin(a)),) if abs(x_) < 9.4]                                             # the grain runs round the knot
    c.blob(h(0, 5, 2.4), (10.6, 10.6, 3.6), 'trunk', R=D); c.blob(h(0, 5, 4.2), (9, 9, 2.8), 'dark', R=D); shut = p['eyes'] == 'shut'
    if not shut:
        c.blob(h(0, 5, 5.2), (7.8, 7.8, 3), 'bloom', R=D); x0, y0 = -1.6 + p['gx'], 5 + p['gy']; F = lambda x, y, t: c.mark(h(x0 + x, y0 + y, 8.6), t, 9); R0 = 4.6 if p['eyes'] != 'wide' else 3.6
        [F(x, y, hexc('4c8c5c') if x * x + y * y > (R0 - 2) ** 2 else INK) for x in np.arange(-5, 5.1, .4) for y in np.arange(-5, 5.1, .4) if x * x + y * y <= R0 * R0]; [F(-1.6 + x, 1.6 + y, WHITE) for x in (0, .5, 1) for y in (0, .5, 1)]
    low = dict(fierce=.40, glad=.5, shut=1.).get(p['eyes'], p['lid'])                                                # its lid is a piece of bark
    [c.mark(h(x, y, 8.8), hexc('6c4428' if y > 5 + 8 - 16 * low + 1.6 else '2c1820'), 10) for x in np.arange(-8, 8.1, .4) for y in np.arange(5 + 8 - 16 * low + (.35 * x if p['eyes'] == 'fierce' else 0), 13.2, .4) if x * x + (y - 5) ** 2 < 66]
    M = lambda x, y: c.mark(h(x, y, 4.2), INK, 9); [M(x, -11 + (.12 * x * x if p['eyes'] == 'glad' else 0) - v) for x in np.arange(-3, 3.1, .5) for v in ((0, 1, 2) if p['mouth'] > .3 and abs(x) < 2.4 else (0,))]
    if b: [c.blob(h(x, y, 3), (4, 2.4, 3), 'leaft') for x, y in ((-11, 14), (-13, 9), (10, -14), (13, -10))]; [c.tube([h(x, -15, 4), h(x * 1.2, -15 - l, 5)], [1.8, .8], 'leaft') for x, l in ((-6, 6), (-2, 10), (2, 9), (6, 6))]                              # moss, and a beard of it
    A = mitten(c, g, (*p['la'], 15), (-13, 26, 3), (-4, -2, 4), (2, 1.8), 'trunk', 'glove', T, .84); B = mitten(c, g, (*p['lb'], 12), (13, 26, 3), (4, -2, 4), (2, 1.8), 'trunk', 'glove', T, .84); tip = A
    if p['shield'] > 0:
        q = g(-21, 26, 20); E = facing(c) @ rot('y', -20) @ rot('z', 6); [c.hull(q + E @ np.array([0, y, 0]), slab(15, 5.4, 1.8, .5), 'pine', R=E) for y in (-11, 0, 11)]; [c.hull(q + E @ np.array([x, 0, 2.4]), slab(2.4, 17, .9, .4), 'trunk', R=E) for x in (-9, 9)]; tip = q                       # three laths and two cross pieces
    if p['sleep'] >= 0: sleepy(c, h(10, 26, 6), p['sleep'])
    return f.finish(MATS, A, tip, B)


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(pos=(-5, 0, 0), lean=-9, la=(-14, 30), lb=(20, 18), eyes='fierce'), dict(pos=(11, 0, 0), lean=13, la=(-38, 25), lb=(18, 16), eyes='fierce', mouth=1.), dict(pos=(-5, 0, 0), lean=-14, la=(-18, 42), lb=(22, 40), eyes='wide', lid=0.), dict(pos=(14, 0, 0), lean=30, la=(-34, 18), lb=(-14, 14), eyes='fierce', mouth=1.),
        dict(pos=(-6, 1, 0), lean=-15, la=(-24, 34), lb=(24, 34), eyes='shut', mouth=1.), (dict(la=(-12, 20), lb=(12, 20), eyes='glad'), dict(la=(-4, 20), lb=(4, 20), eyes='glad')), dict(squash=.82, lean=-14, la=(-24, 5), lb=(24, 5), eyes='shut'), lambda t: dict(gx=-1.4 + 1.8 * s(t), gy=.6 * s(2 * t)))
    F['guard'] = [REST | dict(shield=1., la=(-20, 22), lb=(12, 22), lean=-4, eyes='fierce', phase=i / 6) for i in range(4)]; F['shield'] = F['guard'][:2]; return F
