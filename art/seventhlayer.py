"""The Seventh Layer: a leaning tower of seven layers. All of it is sorry, and only the lowest one has nothing to be sorry for.

asleep: on the market square it is still a cake for everybody, without a face and without hands."""
from sugarloaf import *

W, H, OX, OY = SIZE = (208, 178, 106, 12)
MATS = SUGAR
STEP, R0 = 14.4, 33.
REST = BASE | dict(lean=0, la=(-40, 40), lb=(38, 36), n=7, sag=0., bend=0., cut=0., fork=60., held=1., bubbles=1., asleep=0.)
#        side        icing on it   from the top, the first one has the candle
LAYERS = (('soapy', 'icing'), ('stale', 'soapy'), ('sponge', 'icing'), ('soapy', 'lilac'), ('stale', 'icing'), ('soapy', 'mintp'), ('sponge', 'creamp'))


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); n = int(round(p['n'])); s = np.sin(p['phase'] * 6.283); up = STEP * p['squash']; rad = lambda j: R0 - 3.1 * j                       # j: counted from below, 0 is the good one
    off = lambda j: (4.6 * np.sin(j * 1.9 + .5) * min(1, j / 1.5) + (p['bend'] + s * .35) * j * j * .36 + p['sag'] * j * 1.2); y0 = lambda j: 4 + up * j * (1 - .16 * p['sag'])
    mid = lambda j: T @ np.array([off(j), y0(j) + up / 2, 0.]) + f.o; turn = lambda j: T @ rot('z', -1.7 * (p['bend'] + s * .35) * j - 3 * np.cos(j * 1.9)) @ rot('x', 0)
    c.hull(T @ np.array([0, 1.6, 0]) + f.o * (1, 0, 1), drum(1.4, 40, 30, 43), 'icing'); c.hull(T @ np.array([0, 3.2, 0]) + f.o * (1, 0, 1), drum(.7, 37, 30), 'gold')
    F = facing(c)
    for j in range(n):
        side, top = LAYERS[6 - j]; r = rad(j); m, D = mid(j), turn(j); at = lambda a, y, k=1.: m + D @ np.array([r * k * np.sin(a), y, r * k * np.cos(a)]); half = up / 2
        c.hull(m, drum(half - .4, r, 28), side, R=D)
        c.hull(m + D @ np.array([0, half - 1.2, 0]), drum(1.7, r + 1.3, 28, r + .4), top, R=D); g_ = np.random.default_rng(j + 3)
        for i, a in enumerate(np.arange(-3, 4) * .46 + .1 * j): c.tube([at(a, half - 1.4, 1.0), at(a, half - 2.4 - (3.8 if i % 2 else 1.2), 1.0)], [3.6, 2.8], top, new=False)          # a few large drops
        if j == 0: [c.blob(at(a, half + .8, 1.02), 2.6, 'grape' if i % 2 else 'honey') for i, a in enumerate(np.arange(-3, 4) * .42)]                                              # berries, and it still smells of butter
    h, D = mid(n - 1), turn(n - 1); r = rad(n - 1); face_ = lambda x, y: h + D @ np.array([x, y - 1.2, r + 2.2 - 60 * (p['asleep'] > .5)]); sorry(c, lambda x, y: face_(x, y + 1.6), 6.2, p['eyes']); v = p['mouth']
    for x in range(-2, 3): c.mark(face_(x, -4.4 + (1 if abs(x) < 2 else 0) * (-1 if p['eyes'] == 'glad' else 1)), INK, 10); v > .3 and abs(x) < 2 and c.mark(face_(x, -5.4), INK, 10)
    for q in (-1, 1): [c.mark(face_(q * (6.2 + k) , 5.6 + .9 * k * -1 + (p['eyes'] == 'fierce') * 0), INK, 10) for k in (0, 1, 2)]                                                    # its brows are always sorry
    # what sticks to the three layers that have a rule: a wave, a stamp, a bow. They sit on the side, so that the face stays free
    for j, sign in ((5, 'wave'), (3, 'stamp'), (1, 'bow')):
        if j >= n: continue
        m, E = mid(j), turn(j) @ rot('y', 34 if j != n - 1 else 52); q = rad(j) + 1.6; z = lambda x, y, d=0.: m + E @ np.array([x, y - .4, q + d])
        if sign == 'bow': bow(c, z(0, 1.4, 2), E, 1.25, 'grape'); continue
        c.hull(z(0, 0), slab(7, 5.8, 1., .5), 'wax' if sign == 'stamp' else 'grape', R=E)
        if sign == 'wave': [c.mark(z(x, 1.4 * np.sin(x * 1.05) + y, 1.6), WHITE, 6) for x in np.arange(-5, 5.1, .5) for y in (-2, 1.6)]
        else: [c.mark(z(x, y, 1.6), hexc('5c3c94'), 6) for x in np.arange(-5, 5.1, .5) for y in np.arange(-4, 4.1, .5) if abs(x) > 4 or abs(y) > 3 or abs(y) < .6]
    top = h + D @ np.array([0, up / 2 + 1, 0]); ch = top + D @ np.array([1.5, 5.4, 2]); c.tube(bezier([ch, ch + D @ np.array([1, 9, 0]), ch + D @ np.array([7, 14, 0])], 7), [.9], 'husked'); c.blob(ch, (6, 5.6, 6), 'cherry')
    if n == 7: a = top + D @ np.array([-8.5, 0, 3]); c.tube([a, a + D @ np.array([-1, 9, 0])], [1.7], 'wax'); c.blob(a + D @ np.array([-1.2, 13, 0]), (1.6, 2.8, 1.6), 'flame')
    # soap comes out of it, as long as there is soap in it
    if n > 1 and p['bubbles'] > 0:
        for i in range(5):
            t = (p['phase'] + i * .37) % 1; j = i % (n - 1) + 1; b = mid(min(j, n - 1)) + T @ np.array([(rad(j) + 7 + 5 * np.sin(i * 2.1)) * (1 if i % 2 else -1), -3 + 13 * t, 5]); c.blob(b, 1.6 + 1.5 * ((i * .61) % 1), 'soapy')
    k = mid(min(max(n - 2, 0), 4)); sh = lambda s_: tuple(np.linalg.solve(T, k + T @ np.array([s_ * rad(min(max(n - 2, 0), 4)) * .92, 0, 6]) - f.o)); dy = -(7 - n) * 5.4
    if p['asleep'] > .5: return f.finish(MATS, top, top, top)
    A = mitten(c, g, (p['la'][0], max(p['la'][1] + dy + 10, 12), 17), sh(-1), (-3, -5, 3), (2.4, 2.1), 'wood', 'glove', T); B = mitten(c, g, (p['lb'][0], max(p['lb'][1] + dy + 10, 12), 15), sh(1), (3, -5, 3), (2.4, 2.1), 'wood', 'glove', T)
    tip = A
    if p['held'] > .5:                                                        # the server for the big slice
        a = np.radians(p['fork']); d = T @ np.array([-np.cos(a), np.sin(a), .2]); u = T @ np.array([np.sin(a), np.cos(a), 0.]); r_ = A + T @ np.array([0, 0, 4.]); c.tube([r_ - d * 9, r_ + d * 11], [1.7], 'wood'); c.tube([r_ + d * 11, r_ + d * 15], [1.6], 'gold'); e = r_ + d * 15; z = T[:, 2]
        c.poly([e - u * 3, e + u * 3, e + d * 13 + u * 7.4, e + d * 24, e + d * 13 - u * 7.4], 'steel', normal=z * .8 + u * .3); tip = e + d * 24
        if p['cut'] > .3: o_ = e + d * 9 + u * 7; [c.poly([o_ - d * 9 + u * (1 + y), o_ + d * 10 + u * (1 + y), o_ + d * 10 + u * (7 + y), o_ - d * 9 + u * (7 + y)], m_, normal=z) for y, m_ in ((0, 'soapy'), (7, 'icing'), (9, 'stale'))]; c.blob(o_ + u * 18 - d * 4, 3, 'cherry')
    if p['sleep'] >= 0: sleepy(c, top + D @ np.array([10, 6, 4]), p['sleep'])
    return f.finish(MATS, tip, tip, B)


def frames(n=7):
    s = lambda t: np.sin(6.283 * t); q = lambda **k: dict(n=n) | k
    F = acts(REST | dict(n=n), q(pos=(-7, 0, 0), bend=.55, la=(-22, 64), fork=112, eyes='fierce'), q(pos=(8, 0, 0), bend=-.8, la=(-54, 30), fork=4, eyes='fierce', mouth=1.), q(pos=(-9, 0, 0), bend=.95, la=(-26, 84), lb=(34, 58), fork=96, eyes='fierce', cut=1.), q(pos=(9, 0, 0), bend=-1.25, la=(-56, 22), lb=(44, 52), fork=-16, eyes='fierce', mouth=1., cut=1.),
        q(pos=(-5, 0, 0), bend=.9, la=(-44, 62), lb=(46, 58), fork=84, eyes='shut', mouth=1.), (q(la=(-20, 34), lb=(20, 34), eyes='glad'), q(la=(-14, 36), lb=(14, 36), eyes='glad')), q(squash=.72, bend=.5, la=(-46, 6), lb=(46, 4), fork=2, eyes='shut'), lambda t: dict(la=(-40, 40 + 2 * s(t))),
        dict(shy=[q(la=(-9, 53 + (i % 2)), lb=(9, 53 + (i % 2)), eyes='shut', bend=.35, held=0.) for i in range(4)], worn=[q(squash=.9, bend=.4, la=(-38, 28), lb=(38, 26), fork=20, eyes='shut')] * 2))
    return F
