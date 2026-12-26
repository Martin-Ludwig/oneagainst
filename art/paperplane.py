"""Paper Plane: a letter that did not want to wait for the post. It has folded itself and has been looking for its address ever since."""
from guffaw import *
from raster import mix

MATS = FAIR | {'sheet': (R('8088b4', 'b8bcd8', 'e8e8f0', 'fffcf8', 'ffffff'), .1, .08), 'fold': (R('545c90', '8088b4', 'b8bcd8', 'dcdcec', 'f4f4fc'), .1, .05), 'edge1': (R('24488c', '3c74b4', '74a8d8', 'b4d8f0'), .1, .05), 'edge2': (R('9c6a20', 'd8a02c', 'f8cc58', 'fff4b8'), .1, .05), 'wind': (R('a8b8e0', 'dce8ff', 'ffffff'), 'glow')}
SIZE = W, H, OX, OY = 196, 136, 94, 12
REST = BASE | dict(fly=30., flap=0., bent=0., rush=0., big=0., lean=-6, roll=0.)


def draw(p):
    f = Figure(p, SIZE, 1.24 + .2 * p['big'], yaw=38, pitch=15); c = f.c; K = facing(c); t = p['phase'] * 6.283; o = f.o + (0, p['fly'], 0); T = f.T @ rot('x', 10 + p['roll']); g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); n = lambda x, y, z: T @ np.array([x, y, z], float); M = lambda x, y: K[:, 0] * x + np.array([0, y, 0])
    B = p['bent']; nose = g(36 - 9 * B, 1 - 12 * B); up = 5 + p['flap']; bow = lambda x, z: (abs(z) / 30) ** 2 * up * (1 - (x + 30) / 70)
    def wing(s):                                                               # a dart: long and narrow in front, and its two hind corners are lifted
        N = 12; a = [(36 - 66 * i / N, 0) for i in range(N + 1)]
        for i in range(N):
            for j in range(4):
                u0, u1 = i / N, (i + 1) / N; z = lambda u, j: s * (1.4 + 31 * u * j / 4); x = lambda u: 36 - 66 * u - 0.; y = lambda u, j: 1 - 12 * B * max(0, 1 - 3 * u) + bow(x(u), z(u, j)) + 1.6 * np.sin(3 * u + t) * j / 4 * u
                m = 'sheet'
                if j == 3: m = ('edge1', 'sheet', 'edge2', 'sheet')[i % 4]                         # the edge of air mail, blue and yellow
                c.poly([g(x(u0) - 9 * B * (u0 < .2), y(u0, j), z(u0, j)), g(x(u1), y(u1, j), z(u1, j)), g(x(u1), y(u1, j + 1), z(u1, j + 1)), g(x(u0) - 9 * B * (u0 < .2), y(u0, j + 1), z(u0, j + 1))], m, normal=n(-.1, 1, -.35 * s), new=i == 0 and j == 0)
    wing(-1)
    for s in (-1, 1): c.poly([nose, g(-30, 1, 1.6 * s), g(-27, -14, 0), g(20 - 6 * B, -4 - 8 * B, 0)], 'fold', normal=n(0, -.2, s))
    wing(1)
    for k in range(3):                                                         # what is written on it, as far as one can read it
        for x in np.arange(-22 + 3 * k, -2 - 3 * k, .7): z = 8 + 4.6 * k; (int(x * 1.3 + k) % 5) and c.mark(g(x, 1.6 + bow(x, z) + .5, z), hexc('8084b0'), 4)
    c.hull(g(-23, 3 + bow(-23, 9), -9), slab(3.8, .5, 3.4), 'mint', R=T); c.hull(g(-23, 3.4 + bow(-23, 9), -9), slab(2.4, .5, 2), 'cream', R=T)         # a stamp that nobody has cancelled
    # eyes on both sides of the fold, near the nose
    for s in (-1, 1):
        e = g(13 - 3 * B, 5.2 - 5 * B, 3.4 * s)
        c.blob(e, (4.6, 5, 3.8), 'white', R=T)
        if p['eyes'] == 'shut': stamp(c, e + K[:, 2] * 4, ['#   #', ' ### '], 5)
        else: c.blob(e + T @ np.array([3, .2, 0]) + K[:, 2] * 1.6, (2., 2.7, 2.2), 'black', R=T); c.blob(e + T @ np.array([4, 1.6, 0]) + K[:, 2] * 3, .9, 'white')
        if p['eyes'] == 'fierce': c.tube([e + T @ np.array([-3, 6, 0]), e + T @ np.array([5.4, 2.8, 0]) + K[:, 2] * 2], [1.2], 'fold')
    if p['big']:                                                               # Longest Flight has been everywhere: a tail of tickets on a thread
        q = bezier([g(-28, 0), g(-40, -4 + 3 * np.sin(t)), g(-50, 6), g(-62, -2 + 4 * np.sin(t + 1))], 16); c.tube(q, [.6], 'cream')
        for i, j in enumerate((3, 7, 11, 15)): c.hull(q[j] - (0, 3, 0), slab(3, 3.4, .5), ('mint', 'mustard', 'plume', 'cream')[i], R=rot('z', 14 * np.sin(t + i)) @ rot('y', 30))
        for i, m in enumerate(('mustard', 'plume')): c.hull(g(-15 + 7 * i, 3 + bow(-15, 9), -10 + i), slab(2.8, .5, 3), m, R=T)
    if p['rush'] > .05: [c.tube([o + M(x, y), o + M(x - l * p['rush'], y)], [.9, .4], 'wind') for x, y, l in ((-36, -8, 18), (-40, 4, 24), (-30, 16, 16))]
    if p['glow'] > 0: [c.blob(g(26 * np.cos(q), 6 + 9 * np.sin(2 * q), 26 * np.sin(q)), 1.3, 'spark') for q in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, g(8, 14, 6), p['sleep'])
    return f.finish(MATS, nose, nose + (4, 0, 0), g(-28, 4, 26))


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, fly=30 + 3 * s(i / 6), flap=3 * s(i / 6 + .2), lean=-6 + 3 * s(i / 6 + .3), roll=4 * s(i / 6)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    def blow(a, b, more=()): return [mix(first, a, k) for k in (.4, .8, 1.)] + list(more), [b, b | dict(rush=.6), mix(b, first, .5) | dict(rush=0.), mix(b, first, .85) | dict(rush=0.)]
    F['wind'], F['slash'] = blow(REST | dict(pos=(-16, 4, 0), lean=-26, flap=9, eyes='fierce'), REST | dict(pos=(20, -5, 0), lean=9, rush=1., eyes='fierce', flap=-3))
    F['draw'], F['stab'] = blow(REST | dict(pos=(-10, 6, 0), lean=-14, roll=40, eyes='fierce'), REST | dict(pos=(12, 0, 0), lean=4, roll=-46, rush=1., eyes='fierce'))
    F['gather'] = [mix(first, REST | dict(pos=(-4, 10, 0), lean=-30, flap=10, eyes='shut'), k) | dict(eyes='shut', glow=u) for k, u in ((.4, 0), (.8, .3), (1, .7), (1, 1))]; F['cast'] = F['slash']
    r = REST | dict(pos=(-14, 26, 0), lean=-46, flap=12, glow=1.2, eyes='fierce'); F['raise'] = [mix(first, r, k) | dict(eyes='fierce', glow=u) for k, u in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]
    F['final'] = blow(first, REST | dict(pos=(22, -13, 0), lean=30, rush=1.4, eyes='fierce', flap=-4))[1]; F['final'].insert(0, REST | dict(pos=(4, 10, 0), lean=10, rush=1., eyes='fierce'))
    h = REST | dict(pos=(-10, -2, 0), lean=-20, roll=24, bent=1., eyes='shut', flap=8); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]
    d = REST | dict(fly=13., lean=3, flap=-9, bent=.7, eyes='shut'); F['down'] = [mix(h, d, .6) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
