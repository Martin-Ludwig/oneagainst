"""Costume 212: a costume in which there is nobody. It takes off its hat all the same, for it was taught to."""
from inside import *

W, H, OX, OY = SIZE = (150, 150, 76, 12)
MATS = HOUSE
REST = BASE | dict(tilt=0., lean=0, la=(-26, 34), lb=(25, 30), hat=0., slump=0., flare=0.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.02, tip=-18); G = facing(c); q = p['squash'] * (1 - .55 * p['slump']); k = lambda x, y, z=0.: g(x, y * q, z); R_ = lambda y: np.interp(y, (0, 10, 30, 42, 58, 66), (30, 26, 17, 13, 15.4, 9)) * (1 + .3 * p['flare'] * (y < 34) + .35 * p['slump'])
    fold = lambda a, y: 1 + .07 * np.cos(9 * a) * max(0, 1 - y / 40)
    c.new(); [c.blob(k(0, y), (R_(y), 4, .72 * R_(y)), 'mauve', R=T, new=False) for y in np.arange(4, 65, 1.)]
    c.new(); [c.tube([k(R_(y) * fold(a, y) * np.sin(a), y, .72 * R_(y) * fold(a, y) * np.cos(a)) for y in (4, 12, 22, 32)], [3, 2.4, 1.6, 1], 'mauve', new=False) for a in np.linspace(-1.9, 1.9, 9)]; c.tube([k(R_(2) * 1.03 * np.sin(a), 2.4 + .8 * np.cos(9 * a), .74 * R_(2) * np.cos(a)) for a in np.linspace(-2, 2, 41)], [2.6], 'pinc')
    zf = lambda x, y: .72 * R_(y) * np.sqrt(max(.02, 1 - (x / R_(y)) ** 2)) + 1
    for x, y in ((-8, 52), (-9, 30), (9, 30), (0, 20), (-18, 14), (18, 14)):                                              # lozenges of gold
        [c.mark(k(x + u, y + v, zf(x + u, y)), hexc('f8dc84') if u + v > -1 else hexc('dcb044'), 6) for u in np.arange(-3, 3.1, .5) for v in np.arange(-4.4, 4.5, .5) if abs(u) / 3 + abs(v) / 4.4 <= 1]
    c.tube([k(13.6 * np.sin(a), 41, 10 * np.cos(a)) for a in np.linspace(-1.8, 1.8, 17)], [2], 'pinc')
    # a ruff, and in it a hole through which one can see the lining
    c.hull(k(0, 67), drum(1.6, 8.6, 20), 'hollow', R=T); top = k(0, 68); D = T @ rot('z', p['tilt'])
    for i, a in enumerate(np.linspace(0, 6.283, 19)[:-1]): c.hull(top + D @ np.array([14 * np.cos(a), 1.4 * (-1) ** i, 11 * np.sin(a)]), slab(3.6, 3.2, 1.3, 1), 'creamw', R=D @ rot('y', -np.degrees(a) + 90), new=True)
    c.blob(top + D @ np.array([0, 1.4, 1]), (9.4, 1.6, 6.8), 'hollow', R=D)
    A, B = [limb(c, G, k(14 * s, 58, 2), g(*e, 13), (6.4, 5.4, 7), 'mauve', 'creamw', 4.6, sag=(5 * s, -7, 4)) for s, e in ((-1, p['la']), (1, p['lb']))]
    for e, s in ((A, -1), (B, 1)): [c.tube([e, e + G @ np.array([1.9 * i - s, -6.4, 2])], [1.5, 1.2], 'creamw', new=False) for i in (-1, 0, 1)]
    v = lerp(B + G @ np.array([1, 5, 5]), top + D @ np.array([0, 17, 0]), p['hat']); E = G @ rot('z', -24 * (1 - p['hat'])); c.hull(v, drum(1.2, 13, 24), 'velvet', R=E); c.hull(v + E @ np.array([0, 9, 0]), drum(8, 8, 22, 9.4), 'velvet', R=E); c.hull(v + E @ np.array([0, 3.4, 0]), drum(1.8, 8.6, 22), 'pinc', R=E)
    # its number hangs from its collar
    t = k(6, 52, zf(6, 52) + 2); c.tube([k(5, 65, 11), t + G @ np.array([0, 4, 0])], [.6], 'pinc'); c.hull(t, slab(8.4, 5.6, .6, .6), 'linen_', R=G)
    for x0, rows in ((-5.6, ('###', '  #', '###', '#  ', '###')), (-.6, '#####'), (2., ('###', '  #', '###', '#  ', '###'))): [c.mark(t + G @ np.array([x0 + (u + i) * 1.2, 2.6 - (v + j) * 1.2, 1.]), INK, 6) for v, row in enumerate(rows) for u, ch in enumerate(row) if ch == '#' for i in (0, .5) for j in (0, .5)]
    if p['sleep'] >= 0: sleepy(c, top + G @ np.array([14, 10, 0]), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(la=(-6, 70), lean=-8, flare=.3), dict(la=(-46, 40), lean=15, pos=(-11, 0, 0), flare=.7, tilt=8), dict(la=(-34, 88), lb=(34, 88), hat=0., squash=1.08, flare=.5), dict(la=(-48, 44), lb=(-34, 54), lean=20, pos=(-14, 0, 0), flare=1.), dict(lean=-14, la=(-34, 58), lb=(36, 56), tilt=-10, squash=.95),
             (dict(la=(-9, 50), lb=(9, 50), hat=1.), dict(la=(-3, 50), lb=(3, 50), hat=1.)), dict(slump=1., la=(-34, 7), lb=(36, 7), tilt=8), lambda t: dict(tilt=3 * s(t), lean=1.4 * s(t), flare=.10 * s(t + .2)))
    F['bow'] = [REST | dict(hat=1.), REST | dict(lean=22, tilt=6, la=(-30, 24), lb=(-4, 30))]; F['walk'] = [REST | dict(lean=5 * (-1) ** i, flare=.4 * (i % 2), la=(-22 - 8 * (i % 2), 32), hat=1., lb=(24 - 6 * (i % 2), 30)) for i in range(4)]; return F
