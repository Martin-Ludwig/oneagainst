"""The String: one long string around one small parcel. Its two ends have not looked at each other for years.

The Quick End is thin and frayed, the Slow End is thick and carries a knot like a fist. Each of them is a curve of three
points, a for the quick one and b for the slow one, so the outline alone says which of the two draws back."""
from guffaw import *
from raster import mix
from tide import leaf

MATS = FAIR | {'kraft': (R('5c3c24', '946440', 'c4925c', 'e4bc84', 'fce4b4'), .08, .06), 'kraft2': (R('4c3020', '7c5234', 'a87c4c', 'cca470', 'ecd0a0'), .08, .06), 'twine': (R('5c4c5c', '9c8c88', 'd8c8a8', 'f8ecc8', 'ffffff'), .15, .06), 'rope': (R('4c3c2c', '7c6438', 'b4944c', 'dcc078', 'f8eab4'), .1, .05), 'bay': (R('24403c', '446850', '6c9060', '9cb87c', 'd4e0ac'), .2, .06)}
SIZE = W, H, OX, OY = 236, 176, 126, 14
REST = BASE | dict(lean=0, a1=(10, 46, 6), a2=(26, 52, 9), a3=(25, 66, 9), b1=(-12, 42, -4), b2=(-31, 42, -5), b3=(-28, 62, -5), limpA=0., limpB=0., box=0., wag=1., undone=0., eyesA='open', eyesB='open')


def draw(p):
    f = Figure(p, SIZE, 1.04, yaw=30, pitch=11); c = f.c; K = facing(c); t = p['phase'] * 6.283; o = f.o; T = rot('z', -p['box']) @ rot('y', 8); g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); M = lambda x, y: K[:, 0] * x + np.array([0, y, 0]); X, Y, Z = 20., 13., 16.
    # the parcel: brown paper that somebody has used once before, with folded ends
    c.hull(g(0, Y), slab(X, Y, Z, 1.2), 'kraft', R=T)
    for s in (-1, 1): c.poly([g(-X - .3, 2, Z * s * .96), g(-X - .3, 2 * Y - 2, Z * s * .96), g(-X - .4, Y, 0)], 'kraft2', normal=T @ np.array([-1, 0, 0.]), new=False); c.poly([g(X + .5, 1.6, Z * s * .96), g(X + .5, 2 * Y - 1.6, Z * s * .96), g(X + .8, Y, 0)], 'kraft2', normal=T @ np.array([1, 0, .3 * s]), new=False)
    r = np.random.default_rng(4)
    for _ in range(26): u, v = r.uniform(-X + 3, X - 3), r.uniform(3, 2 * Y - 3); [c.mark(g(u + k, v + .5 * np.sin(k + u), Z + .6), (1, -1)[_ % 2], 2) for k in np.arange(0, r.uniform(2, 6), .6)]
    c.hull(g(-9.6, 17.4, Z + .6), slab(6, 4.4, .3), 'cream', R=T @ rot('z', 4)); [c.tube([g(-14 + 1.5 * i, 19.4 - 2.4 * i + .1 * x, Z + 1.5), g(-6 - 1.4 * i, 19.4 - 2.4 * i, Z + 1.5)], [.4], 'black') for i, x in ((0, 1), (1, 0))]     # an address nobody can read
    if p['undone'] < .5:                                                        # the string runs around it both ways and meets on top
        for q in ([(0, 0, Z), (0, 2 * Y, Z), (0, 2 * Y, -Z), (0, 0, -Z)], [(X, 0, 2), (X, 2 * Y, 2), (-X, 2 * Y, 2), (-X, 0, 2)]): c.tube([g(*(np.array(v, float) * (1.05, 1.03, 1.06))) for v in q], [1.3], 'twine', step=.8)
    else: c.tube([o + np.array([20 + 17 * np.cos(a) * (1 - .02 * a), 1.2, 24 + 7 * np.sin(a)]) for a in np.arange(0, 12, .4)], [1.2], 'twine'); c.poly([g(-X, 2 * Y + .4, -Z), g(X, 2 * Y + .4, -Z), g(X + 3, 2 * Y + 8, 3), g(-X - 3, 2 * Y + 8, 3)], 'kraft2', normal=(0, 1, .3)); c.poly([g(X, 2 * Y, Z), g(X, 2 * Y, -Z), g(X + 10, 2 * Y + 6, -Z * .8), g(X + 10, 2 * Y + 6, Z * .8)], 'kraft', normal=(.4, 1, 0))
    k = g(0, 2 * Y + 2.6, 2)
    leaf(c, k + (-1, -1.4, 5), k + K @ np.array([-15, .6, 9]), 2.7, 'bay', side=K @ np.array([.25, 1, 0]))                                                                    # a bay leaf lies below the knot
    if p['undone'] < .5: c.blob(k, (4.4, 3.4, 4.2), 'twine'); [c.tube([k + (3.6 * np.cos(a), 2.4 * np.sin(a) + .6, -3), k + (3.8 * np.cos(a + .7), 2.6 * np.sin(a + .7) + .6, 3.6)], [1.1], 'rope', new=False) for a in (.2, 1.3, 2.3)]
    ends = {}
    for name, rad, mat in (('b', (3.2, 3.6, 4.2), 'rope'), ('a', (1.5, 1.4, 1.2), 'twine')):
        limp = p['limp' + name.upper()] > .5; w = p['wag'] * (not limp); s = 1 if name == 'a' else -1
        pts = [k, *(o + np.array(p[name + str(i)], float) + (w * (1.6 * np.sin(t * (1 if s < 0 else 2) + i)), w * .8 * np.cos(t + i), 0) for i in (1, 2, 3))] if not limp else [k, g(s * (X - 2), 2 * Y + 3, 9 * s + 4), g(s * (X + 5), 6, 9 * s + 5), o + np.array([s * (X + 15), 2.6, 12 * s + 8.]), o + np.array([s * (X + 30), 2.6, 11 * s + 7.])]
        q = bezier(pts, 34)
        if s > 0: c.tube(q, rad, mat, step=1.)
        else:                                                                     # a real rope: three strands around each other
            w1 = K[:, 2]; c.tube(q, [2.2], mat); L = np.cumsum([0, *np.linalg.norm(np.diff(q, axis=0), axis=1)])
            for h in range(3):
                v = []
                for i, z in enumerate(q): d = q[min(i + 1, 33)] - q[max(i - 1, 0)]; d = d / (np.linalg.norm(d) + 1e-6); w2 = np.cross(w1, d); w2 = w2 / (np.linalg.norm(w2) + 1e-6); a = L[i] * .26 + h * 2.094; v.append(z + (w1 * np.sin(a) + w2 * np.cos(a)) * (1.7 + .5 * i / 33))
                c.tube(v, [2.1, 2.5], mat, step=.8)
        for i in np.arange(2, 33 if s > 0 else 0, .24):                                                      # the lay of the string
            j = int(i); v = q[j] + (q[j + 1] - q[j]) * (i - j); R_ = rad[1]; np.cos(i * 7) > .2 and c.mark(v + K[:, 2] * R_ + M(0, np.sin(i * 7) * R_ * .8), -1, 2.2)
        e, d = q[-1], q[-1] - q[-4]; d = d / (np.linalg.norm(d) + 1e-6); side = np.cross(K[:, 2], d); ends[name] = e
        look = K[:, 0] * s; eye_ = p['eyes' + name.upper()] if not limp else 'shut'                                          # they look away from each other
        if s > 0:                                                                 # thin, with a tuft of threads, and two eyes that are always wide open
            for a in (-52, -28, -8, 12, 34, 56): R3 = np.cos(np.radians(a)) * d + np.sin(np.radians(a)) * side; c.tube([e, e + R3 * 6 + (0, .6, 0), e + R3 * 11 + side * np.sin(a + t) * 1.4], [1., .8, .5], 'twine', new=a == -52)
            c.blob(e, (3.2, 3.4, 3.2), 'twine'); c.tube([e - d * 5 - side * 2, e - d * 4.6 + side * 2], [1.6], 'mint')
            for z in (-1, 1):
                v = e + K[:, 0] * (1 + 3.4 * z) + K[:, 2] * 3 + (0, -.6, 0)
                if eye_ == 'shut': stamp(c, v, ['#  #', ' ## '], 5)
                else: c.blob(v, (3, 3.4, 2), 'white', R=K); c.blob(v + look * .9 + K[:, 2] * 1.6, (1.3, 1.6, .9), 'black', R=K)
        else:                                                                     # a knot like a fist, and lids that are half way down
            c.blob(e, (9.4, 9, 9), 'rope'); G = K @ rot('z', 20)
            for a in (-.8, .8): c.tube([e + G @ np.array([9.6 * np.cos(q_) * np.cos(a), 9.6 * np.sin(a), 9.6 * np.sin(q_) * np.cos(a)]) for q_ in np.linspace(-.3, np.pi + .3, 11)], [2.5], 'rope')      # the turns of the knot, above and below the face
            c.tube([e + d * 6, e + d * 14 + side * 3], [3.6, 2.8], 'rope'); c.tube([e + d * 12.6 + side * 2.4 - side * 2.6, e + d * 12.6 + side * 5], [2.2], 'mint')
            for z in (-1, 1):
                v = e + K[:, 0] * (-1.4 + 4.2 * z) + K[:, 2] * 9 + (0, .4, 0)
                if eye_ == 'shut': stamp(c, v, ['#   #', ' ### '], 5)
                else: c.blob(v, (3.2, 3.4, 2), 'white', R=K); c.blob(v + look * .9 + K[:, 2] * 1.6 - (0, .8, 0), (1.5, 1.7, .9), 'black', R=K); c.blob(v + (0, 2.2, 0) + K[:, 2] * .8, (3.6, 2, 2), 'rope', R=K); c.tube([v + K @ np.array([-3.2, .6, 2.6]), v + K @ np.array([3.2, .6, 2.6])], [.6], 'black')
            stamp(c, e + K[:, 2] * 9 + K[:, 0] * -1.4 - (0, 5, 0), [' ####'] if eye_ != 'fierce' else [' ### ', '#   #'], 5)
        if p['glow'] > 0 and name == 'b': [c.blob(e + M(15 * np.cos(q_), 15 * np.sin(q_)), 1.3, 'spark') for q_ in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, k + (4, 14, 8), p['sleep'])
    return f.finish(MATS, ends['a'], ends['a'] + (4, 0, 0), ends['b'])


# what each end does. up: it draws back, high above everything else. low: it waits near the parcel until the other one is done
UP_A, LOW_A = dict(a1=(6, 52, 6), a2=(-7, 67, 8), a3=(9, 75, 8)), dict(a1=(12, 36, 8), a2=(27, 32, 10), a3=(31, 43, 10))
UP_B, LOW_B = dict(b1=(-8, 48, -4), b2=(-46, 48, -5), b3=(-22, 69, -5)), dict(b1=(-14, 34, -4), b2=(-31, 24, -5), b3=(-37, 13, 0))
HIT_A, HIT_B = dict(a1=(14, 44, 6), a2=(40, 58, 8), a3=(62, 36, 8)), dict(b1=(2, 62, -2), b2=(44, 82, 4), b3=(56, 24, 8))


def frames():
    s = lambda t: np.sin(6.283 * t); I = lambda **kw: [REST | dict(phase=i / 6, squash=1 + .01 * s(i / 6)) | kw for i in range(6)]; first = REST
    F = dict(idle=I(), quick=I(**UP_A, **LOW_B), slow=I(**UP_B, **LOW_A), limp_a=I(limpA=1.), limp_b=I(limpB=1.), quick_alone=I(limpB=1., **UP_A), slow_alone=I(limpA=1., **UP_B), loose=I(limpA=1., limpB=1., undone=1., wag=0.))
    a = REST | UP_A | LOW_B | dict(box=-3, eyesA='fierce'); b = REST | HIT_A | LOW_B | dict(box=5, pos=(4, 0, 0)); F['wind'] = [mix(first, a, k) for k in (.4, .8, 1.)]; F['slash'] = [b, b | dict(a3=(60, 30, 8)), mix(b, first, .5), mix(b, first, .85)]
    r = REST | UP_B | LOW_A | dict(box=9, glow=1., eyesB='fierce'); x = REST | HIT_B | LOW_A | dict(box=-13, pos=(5, 1, 0), eyesB='fierce'); F['raise'] = [mix(first, r, k) | dict(glow=k) for k in (.35, .65, .9, 1.)]; F['final'] = [mix(r, x, .55) | dict(glow=0, b2=(20, 100, 0), b3=(44, 78, 4)), x, x | dict(b3=(56, 20, 8)), mix(x, first, .5), mix(x, first, .85)]
    F['draw'], F['stab'], F['gather'], F['cast'] = F['wind'], F['slash'], F['raise'][:3], F['slash']
    h = REST | dict(pos=(-9, 2, 0), box=12, a2=(30, 60, 9), a3=(42, 72, 9), b2=(-34, 52, -5), b3=(-46, 60, -5), eyesA='shut', eyesB='shut'); F['hurt'] = [h, mix(h, first, .5) | dict(eyesA='shut', eyesB='shut')]
    d = REST | dict(limpA=1., limpB=1., wag=0.); F['down'] = [mix(h, REST | LOW_A | LOW_B, .6), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
