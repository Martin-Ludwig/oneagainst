"""Kite: it belongs to whoever holds the string. At the moment it holds the string itself."""
from guffaw import *
from raster import mix

MATS = FAIR | {'sail1': (R('7c4410', 'bc781c', 'f0ac30', 'fccc58', 'ffe89c'), .1, .0), 'sail2': (R('14404c', '206c78', '349c98', '68ccb8', 'b0f0d8'), .1, .0), 'sail3': (R('301c54', '543488', '7c58b4', 'a888d8', 'dcc8f8'), .1, .0), 'sail4': (R('28508c', '4080c4', '70b0e8', 'b4dcfc', 'f0faff'), .1, .06), 'lathe': (R('3c1c1c', '6c3428', 'a05838', 'd08c54'), .3, .02), 'wind': (R('a8b8e0', 'dce8ff', 'ffffff'), 'glow')}
SIZE = W, H, OX, OY = 224, 176, 110, 10
REST = BASE | dict(fly=42., roll=0., bend=0., puff=.5, rush=0., big=0., handN=(20, 24, 12), lean=0)


def draw(p):
    k0 = 1.3 + .1 * p['big']; f = Figure(p, SIZE, k0, yaw=32, pitch=7); c = f.c; K = facing(c); t = p['phase'] * 6.283; o = f.o + (0, p['fly'] + 2 * p['big'], 0); T = f.T @ rot('y', -34) @ rot('z', 12) @ rot('x', p['roll'])
    b = p['puff'] * 4; q = lambda z, y: o + T @ np.array([b * (1 - (abs(z) / 17) ** 2) * (1 - abs(y - 4) / 30) - 9 * p['bend'] * max(0, y - 6) / 14 - 7 * p['bend'] * max(0, -y - 4) / 20, y, z], float); n = T @ np.array([1., .15, 0])
    A = dict(top=(0, 21), left=(-17, 5), low=(0, -24), right=(17, 5), mid=(0, 5))
    for (u, v), m, tilt in ((('top', 'left'), 'sail1', -.3), (('top', 'right'), 'sail2', .3), (('low', 'left'), 'sail3', -.35), (('low', 'right'), 'sail1', .35)):          # four pieces of cloth, each bent by the wind
        P = [A['mid'], A[u], A[v]]; N = 5; w = lambda i, j: q(*(np.array(P[0]) + (np.array(P[1]) - P[0]) * i / N + (np.array(P[2]) - P[0]) * j / N)); c.new()
        for i in range(N):
            for j in range(N - i):
                c.poly([w(i, j), w(i + 1, j), w(i, j + 1)], m, normal=n + T @ np.array([0, .1, tilt]), new=False)
                if i + j < N - 1: c.poly([w(i + 1, j), w(i + 1, j + 1), w(i, j + 1)], m, normal=n + T @ np.array([0, .1, tilt]), new=False)
    c.tube([q(0, y) - n * .8 for y in np.linspace(-24, 21, 13)], [1.], 'bake'); c.tube([q(z, 5) - n * .8 for z in np.linspace(-17, 17, 11)], [1.], 'bake')
    E = [A['top'], A['right'], A['low'], A['left'], A['top']]; [c.tube([q(*lerp(np.array(x, float), np.array(y, float), v)) for v in np.linspace(0, 1, 7)], [.9], 'cream') for x, y in zip(E, E[1:])]; [c.blob(q(*A[x]), 1.7, 'cream') for x in ('top', 'left', 'right', 'low')]
    c.hull(q(6.4, -7) + n * .6, slab(.5, 2.6, 2.4), 'mint', R=T @ rot('x', 14)); [c.mark(q(6.4 + z, -7 + y) + n * 1.6, hexc('fffcf0')) for y, z in ((2.6, 2.4), (-2.6, 2.4), (2.6, -2.4), (-2.6, -2.4))]           # mended once by somebody with a plaster
    # a face with the wind in it
    for s in (-1, 1):
        e = q(5.4 * s, 7) + n * 1.2
        if p['eyes'] == 'shut': stamp(c, e, ['#   #', ' ### '], 5)
        else: c.blob(e, (1.6, 3.8, 3.2), 'white', R=T); stamp(c, e + n * 1.6 + K[:, 0] * .8, ['##', '##', '##'], 5); p['eyes'] == 'fierce' and c.tube([e + T @ np.array([1.6, 5, 3 * s]), e + T @ np.array([1.8, 2.6, -3 * s])], [1.], 'bake')
        c.blob(q(9.4 * s, 2.6) + n * .4, (.8, 1.2, 1.7), 'candy' if 'candy' in MATS else 'custard', R=T)
    r = .5 + p['mouth']; c.blob(q(0, 0) + n * .8, (1., 1.2 + 1.8 * r, 2 + r), 'void', R=T)
    # the tail: paper bows on a string, and it writes in the air
    lo = q(*A['low']); X = [lo + (-34 * v ** 1.3 - 8 * p['sway'] * v, -15 * v + 14 * v * v * (1 + .5 * p['sway']), 3.6 * np.sin(t + 5 * v) * v) + K[:, 0] * 5 * np.sin(6 * v + t) * v for v in np.linspace(0, 1, 26)]; c.tube(X, [.7], 'cream')
    for i, j in enumerate((6, 12, 18, 24)):
        m = ('sail2', 'sail1', 'sail3', 'sail4')[i]; a = .5 * np.sin(t + i); U = np.array([np.cos(a), np.sin(a), 0]); [c.poly([X[j], X[j] + K @ (U * 6.4 * s + np.array([0, 3, 0])), X[j] + K @ (U * 6.4 * s - np.array([0, 3, 0]))], m, normal=K @ np.array([.3 * s, .2, 1])) for s in (-1, 1)]; c.blob(X[j], 1.4, 'cream')
    # it winds itself: two ribbons for arms, and the reel in the near one
    a = q(15, 4); h = np.array(p['handN'], float) + f.o; L = bezier([a, (a + h) / 2 + (-4, -6, 5), h], 9); c.tube(L, [1.9, 1.7], 'sail2')
    d = q(-15, 4); far = np.array(p['handF'], float) + (5, 22, -8) + f.o; c.tube(bezier([d, (d + far) / 2 + (0, -7, -3), far], 9), [1.9, 1.7], 'sail1'); c.blob(far, 2.6, 'cream')
    s0 = bezier([q(0, 3) + n * 3, (q(0, 3) + h) / 2 + (10, -4 + 2 * np.sin(t), 3), h], 15); c.tube(s0, [.55], 'cream')
    D = K @ rot('z', 24); c.tube([h - D[:, 0] * 6.4, h + D[:, 0] * 6.4], [1.4], 'lathe'); c.tube([h - D[:, 0] * 2.8, h + D[:, 0] * 2.8], [3.2], 'cream'); [c.blob(h + D[:, 0] * 3.6 * s, (1., 5, 5), 'lathe', R=D) for s in (-1, 1)]; [c.mark(h + D[:, 0] * x + D[:, 1] * y + K[:, 2] * 3.8, hexc('b09470')) for x in (-1, 1) for y in (-2, 0, 2)]
    if p['big']:                                                   # Highest Kite has met others up there, and one of them came along
        g = q(0, 21); u = g + (-7 + 2 * np.sin(t), 14, 0); c.tube([g, u], [.5], 'cream'); c.hull(u + (0, 4, 0), slab(.7, 5, 5), 'sail4', R=T @ rot('x', 45)); c.tube([u + (0, -3, 0) + n, u + (0, 11, 0) + n], [.6], 'bake'); stamp(c, u + (0, 4.4, 0) + n * 1.6, ['#  #', '#  #', '    ', ' ## '], 5); [c.blob(q(-6 + 12 * i, 13 - 1 * i) + n * .6, (.7, 1.6, 1.6), 'gold', R=T) for i in range(2)]
    if p['rush'] > .05: [c.tube([o + K[:, 0] * x + (0, y, 0), o + K[:, 0] * (x + l * p['rush']) + (0, y, 0)], [.8, .4], 'wind') for x, y, l in ((22, 12, 18), (24, 0, 24), (18, -12, 18))]
    if p['glow'] > 0: [c.blob(o + (26 * np.cos(v), 9 * np.sin(2 * v), 26 * np.sin(v)), 1.3, 'spark') for v in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, q(0, 21), p['sleep'])
    return f.finish(MATS, h, h + (4, 0, 0), far)


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, fly=42 + 3 * s(i / 6), roll=7 * s(i / 6 + .2), puff=.5 + .3 * s(i / 6), handN=(20, 24 + 2 * s(i / 6 + .1), 12)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    def blow(a, b): return [mix(first, a, k) for k in (.4, .8, 1.)], [b, b | dict(rush=.5), mix(b, first, .5) | dict(rush=0.), mix(b, first, .85) | dict(rush=0.)]
    F['wind'], F['slash'] = blow(REST | dict(pos=(-14, 10, 0), lean=-24, puff=1.2, eyes='fierce', handN=(8, 30, 14)), REST | dict(pos=(16, -12, 0), lean=30, rush=1., eyes='fierce', puff=.1, sway=1.4, handN=(4, 34, 14), mouth=1))
    F['draw'], F['stab'] = blow(REST | dict(pos=(-6, 6, 0), roll=-30, eyes='fierce', handN=(-8, 40, 14)), REST | dict(pos=(8, 0, 0), roll=16, eyes='fierce', handN=(42, 36, 6), sway=.6, mouth=1))
    F['gather'] = [mix(first, REST | dict(pos=(-2, 10, 0), puff=1.3, eyes='shut'), k) | dict(eyes='shut', glow=u) for k, u in ((.4, 0), (.8, .3), (1, .7), (1, 1))]; F['cast'] = F['stab']
    r = REST | dict(pos=(-10, 16, 0), lean=-34, puff=1.4, glow=1.2, eyes='fierce'); F['raise'] = [mix(first, r, k) | dict(eyes='fierce', glow=u) for k, u in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]
    F['final'] = [REST | dict(pos=(4, 10, 0), lean=20, rush=1., eyes='fierce')] + blow(first, REST | dict(pos=(20, -18, 0), lean=52, rush=1.3, eyes='fierce', sway=2., puff=0., handN=(0, 34, 14), mouth=1))[1]
    h = REST | dict(pos=(-10, -2, 0), lean=-20, roll=26, bend=1., eyes='shut', sway=-.6, handN=(24, 36, 14)); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]
    d = REST | dict(fly=25., lean=-10, roll=30, bend=.9, puff=0., eyes='shut', handN=(20, 5, 14), handF=(10, -14, -6), sway=1.4); F['down'] = [mix(h, d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
