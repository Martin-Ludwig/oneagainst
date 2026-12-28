"""Snowdrift: a wave of snow with a broom. It tidies up behind everybody, and afterwards nobody has been here."""
from whiteside import *

W, H, OX, OY = SIZE = (176, 132, 88, 12)
MATS = QUIET | {'drift': (R('7088c4', 'a8bce4', 'd8e4f8', 'fcfeff', 'ffffff'), .15, .05), 'driftd': (R('4c64a4', '7890cc', 'a8bce8', 'd0dcf8'), .1, .05)}
REST = BASE | dict(lean=0, curl=0., sweep=0., hold=0., tilt=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-8); u = p['curl']; G = facing(c)
    # a wave from the side: a long back on the right, and a crest that leans over on the left
    c.new(); [c.blob(g(x, y, 0), (rx, ry, rz), 'drift', new=False) for x, y, rx, ry, rz in ((34, 8, 32, 9, 22), (18, 16, 30, 17, 23), (4, 26, 27, 26, 22), (-4, 42, 23, 22, 19), (62, 4, 16, 5, 14), (-20, 5, 18, 6, 18))]
    P = bezier([g(6, 52, 0), g(2 - 4 * u, 80, 0), g(-20 - 14 * u, 88 - 4 * u, 0), g(-36 - 12 * u, 72 - 22 * u, 2)], 15); c.tube(P, [18, 16, 12, 7, 2.4], 'drift', new=False); [c.blob(P[i] + T @ np.array([0, r, 0]), (4.4, 3.4, 5), 'drift', new=False) for i, r in ((5, 13), (8, 10), (11, 6))]
    c.blob(g(-10, 40, 14), (17, 17, 9), 'driftd', new=False) if u < .6 else None
    h = lambda x, y: g(-7 + x, 44 + y, 25 - .012 * (x * x + y * y)); e = p['eyes']; mini(c, h, 0, 4, e if e != 'wide' else 'open', .7 if e not in ('fierce', 'glad') else 0, 2.7 if e != 'wide' else 3.4, 7.4); [c.mark(h(x, -7 + .05 * x * x - y), INK, 12) for x in np.arange(-4, 4.1, .5) for y in np.arange(0, .8 + 5 * p['mouth'], .5)]
    # two small arms and a broom of twigs
    a = np.radians(p['tilt'] + 8 + 42 * p['sweep']); o = g(-34 - 10 * p['sweep'], 34 + 6 * p['hold'], 26); d = T @ np.array([-np.sin(a), -np.cos(a), .0]); c.tube([o - d * 42, o + d * 18], [1.9], 'planks'); q = o + d * 20; c.hull(q, slab(4.4, 2.4, 4, 1), 'dishc', R=T @ rot('z', -np.degrees(a))); [c.tube([q + G @ np.array([i * 1.5, 0, 0]), q + d * 15 + G @ np.array([i * 3.4, 0, 0])], [1.7, 1.2], 'mustard', new=i % 2 == 0) for i in range(-3, 4)]
    [(c.tube(bezier([g(*s0), lerp(g(*s0), w, .5) + T @ np.array([0, -7, 4]), w], 7), [4, 3.2], 'drift'), c.blob(w, (4.4, 4, 4), 'dishc')) for s0, w in (((-24, 40, 16), o - d * 4), ((-16, 26, 22), o + d * 8))]
    if p['sleep'] >= 0: sleepy(c, g(0, 100, 6), p['sleep'])
    return f.finish(MATS, o, q, h(0, 0))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(sweep=-.7, lean=-5), dict(sweep=1., lean=9, pos=(-10, 0, 0), eyes='fierce', mouth=.4), dict(squash=1.08, curl=.2, sweep=-1., eyes='wide'), dict(curl=1., sweep=1., lean=12, pos=(-14, 0, 0), eyes='fierce', mouth=.9), dict(squash=.90, eyes='shut', lean=-9), (dict(eyes='glad', sweep=.3), dict(eyes='glad', sweep=-.3)), dict(squash=.62, eyes='shut'), lambda t: dict(sweep=.25 * s(t)))
    F['guard'] = [REST | dict(curl=u, eyes='half' if False else 'open', hold=u, squash=1 + .02 * i) for i, u in enumerate((.6, 1., 1.))]; F['shield'] = [REST | dict(curl=1.15, eyes='fierce', hold=1., squash=1 + .012 * (i % 2)) for i in range(4)]; return F
