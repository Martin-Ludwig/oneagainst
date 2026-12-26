"""The Undertow: a long cloak of current with nobody in it. She bends forward like somebody who brings a blanket, and in her hem lies whatever she has ever carried."""
from guffaw import *
from raster import mix

WATER = ('1c3c74', '2c5c98', '4c88bc', '80b8dc', 'c8ecf8')
MATS = FAIR | {'deep': (R('183464', '244c84', '3870a4', '5c98c4', '94c8e4'), .15, .05), 'water': (R(*WATER), .2, .05), 'pale': (R('4478ac', '6ca4cc', '9cccE4', 'ccecf4', 'f8ffff'), .2, .05), 'mist': (R('6494bc', '94c0d8', 'c4e4ec', 'ecfcfc', 'ffffff'), .15, .06),
    'foam': (R('90b4d0', 'c8e0ec', 'f4fcfc', 'ffffff', 'ffffff'), .1, .12), 'lining': (R('b87c84', 'e0a898', 'f8d0b4', 'ffe8cc', 'fffaec'), .05, .02), 'night': (R('ffe4b0', 'fff4d4', 'fffcf0'), 'glow'), 'pearl': (R('c8dcec', 'f4fcff', 'ffffff'), .9, .1),
    'rubber': (R('9c6010', 'dc9c1c', 'fccc3c', 'fff080', 'fffcd8'), .7, .05), 'clog': (R('6c3c24', 'a86c3c', 'd8a060', 'f4d098', 'fff0d0'), .2, .06),
    'brass': (R('5c3410', '9c6418', 'd89c30', 'f8cc60', 'fff4b8'), .9, .05), 'pane': (R('14284c', '1c3c64', '2c5c84', '5c9cb8'), .9, .02), 'shoe': (R('38202c', '644030', '946444', 'bc8c60'), .3, .06), 'buoy': (R('8c5c10', 'd09820', 'f8cc48', 'fff0a0'), .4, .08), 'tub': (R('1c4c54', '2c7c7c', '54b0a4', '94dcc8', 'dcfcec'), .7, .06), 'enamel': (R('7c84a4', 'b8c0d4', 'e8ecf4', 'ffffff'), .8, .08),
    'plumea': (R('3c2c68', '644c98', '9478c8', 'c4acec', 'f0e4ff'), .2, .06), 'plumeb': (R('145058', '24848c', '58bcb8', 'a4e8dc', 'e8fff8'), .3, .06), 'fish': (R('b06818', 'f0a830', 'fcd868', 'fff4b8'), .3, .1)}
SIZE = W, H, OX, OY = 268, 176, 136, 16
REST = BASE | dict(handN=(33, 42, 17), handF=(35, 44, -13), lean=0, bend=0., quilt=1., throw=0., drift=0., hem=1., wear='', folded=0., hug=0.)


def bathtub(c, o, T):
    """It still has its feet, and somebody has left the brush in it."""
    g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); c.hull(g(0, 9), slab(13, 5.4, 7.4, 4.4), 'tub', R=T); c.hull(g(0, 14.6), slab(14.4, 1, 8.6, 3.4), 'enamel', R=T); c.hull(g(0, 15.6), slab(12, .5, 6.6, 3), 'pale', R=T)
    for x in (-9, 9): c.tube([g(x, 5, 6), g(x * 1.14, 1.6, 8), g(x * 1.2, 1, 9)], [1.6, 1.4], 'brass')
    c.tube([g(-12, 15, 0), g(-13, 22, 0), g(-8, 23, 0), g(-7, 20, 0)], [1.2], 'brass'); [c.blob(g(x, 17, z), r, 'foam') for x, z, r in ((3, 2, 2.6), (6, -1, 2.2), (0, -2, 2))]


def draw(p):
    f = Figure(p, SIZE, 1.06, yaw=30, pitch=11); c = f.c; o = f.o; t = p['phase'] * 6.283; K = facing(c); D = p['drift']; V_ = lambda *v: np.array(v, float)
    if p['folded'] > .5: return pile(f, p)
    b = p['bend']; hc = o + V_(18 + 9 * b - 9 * D, 76 - 9 * b + 1.2 * np.sin(t), 0); hr = rot('y', -26) @ rot('z', -16 - 14 * b + 14 * D)                               # the middle of the hood, and how far it bends down
    low_ = 1 - p['squash']; sway = p['sway']

    def stream(a, k):
        """One thread of the current: from the rim of the hood over the crown and the back down to the sand, and on from there."""
        s, q = np.sin(a), np.cos(a); w = np.sin(3 * a + t); w2 = np.sin(5 * a - t + 1)
        rim = hc + hr @ V_(3.4, 15.5 * s, 13 * q); crown = hc + hr @ V_(-9, 17 * s + 1, 15 * q); nape = hc + hr @ V_(-20, 9 * s - 8, 13 * q); back = 1 + .9 * max(s, 0)
        sh = o + V_(-3 - 14 * s, 57 + 3 * s, 16.5 * q); hip = o + V_(-7 - 19 * s * (1 + .1 * w) - 9 * D, 33, 20 * q + 1.2 * w); L = 1.2 * w2
        knee = o + V_(-9 - 24 * s * back + 2 * w - 20 * D - 5 * sway * k, 15 + 1.6 * w, 26 * q + 2 * w2); hem = o + V_(-10 - 30 * s * back + 4 * w - 34 * D - 9 * sway * k, 3.4 + 1.6 * abs(w2), 31 * q + 3 * w2); end = hem + V_(-9 * back * (s > -.2) + 5 * (s <= -.2) - 13 * D, 1.6 + 2 * abs(w), 3 * q)
        top = [rim, crown, nape] if s > -.35 else [rim, hc + hr @ V_(-6, 15 * s, 13 * q)]; return bezier(top[-3:] + [sh], 9), bezier([sh, hip, knee, hem, end], 17), L
    n = 26; A = [2 * np.pi * i / n + .12 for i in range(n)]; order = ('deep', 'water', 'pale', 'water', 'mist', 'water')
    # the lining: whoever looks in finds a small light and nobody
    c.hull(hc + hr @ V_(-3, 0, 0), disc(1.6, 14.6, 24), 'lining', R=hr)
    c.tube([o + V_(-4, 56, 0), o + V_(-8, 30, 0), o + V_(-12 - 16 * D, 10, 0)], [12, 13, 11], 'deep')
    for i, a in enumerate(A):
        up, down, L = stream(a, 1.); m = order[i % 6]; r = 4.3
        c.tube(up, [2.6, r, r, r + .3], m, new=True); c.tube(down, [r + .3, r + .7, r + .6, r, 1.6], m, new=False)
        if i % 3 == 0: P = down; [c.mark(P[j] + (V_(*(P[j] - (o + V_(-9, P[j][1] - o[1], 0)))) * V_(1, 0, 1)) / 12, 1.6, 3) for j in range(2, 15) if j % 5]                              # light on it
        e = down[-1]; c.blob(e, (3, 2.2, 3), 'foam'); i % 2 and c.blob(e + V_(-3, .4, 1.5), 1.8, 'foam')
    # a ruffle of foam around the hood, as on a nightcap
    for i in range(22): a = 2 * np.pi * i / 22; c.blob(hc + hr @ V_(4.6 + .8 * (i % 2), 16 * np.sin(a), 13.6 * np.cos(a)), 2.5 if i % 2 else 3.1, 'foam')
    c.hull(hc + hr @ V_(-1.6, 0, 0), disc(.6, 9.6, 20), 'night', R=hr)
    fx = hc + hr @ V_(3, -6 + .8 * np.sin(t), 2 + 2 * np.cos(t)); u = hr[:, 2]; c.blob(fx, (1.6, 2, 3.8), 'fish', R=hr); c.poly([fx - u * 3, fx - u * 7 + V_(0, 3, 0), fx - u * 7 - V_(0, 3, 0)], 'fish', normal=hr[:, 0]); [c.blob(hc + hr @ V_(3, y + np.sin(t + z), z), q, 'pearl') for y, z, q in ((1, 6, 1.1), (5, 4, .8), (8, 6.4, 1.2))]        # a small fish lives there, and that is all
    c.blob(hc + hr @ V_(0, -17, 0), (3.2, 3.6, 3.6), 'pearl')                                                                                         # what holds the cloak together
    if p['hem'] > .2: hem(c, o, D, t, p['hem'])
    # sleeves. Nothing looks out of them, and still they carry
    H_ = []
    for s in (-1, 1):
        h = V_(*p['handN' if s > 0 else 'handF']) + o; a = o + V_(2, 57, 15 * s); m = lerp(a, h, .5) + V_(-3, -9, 5 * s); L = bezier([a, m, h], 11)
        for j in range(3): off = V_(0, 2.6 * np.cos(j * 2.1), 2.6 * np.sin(j * 2.1)); c.tube([q + off * (.6 + .8 * i / 11) for i, q in enumerate(L)], [5.2, 5, 5.4], ('water', 'pale', 'mist')[j], new=True)
        d = (h - m) / np.linalg.norm(h - m); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u); v = np.cross(d, u); [c.blob(h + (u * np.cos(q) + v * np.sin(q)) * 5.4, 2.3, 'foam') for q in np.arange(8) * .785]; c.blob(h + d * .6, (3.4, 3.6, 3.6), 'lining')
        [c.tube([h + v * (6 * np.sin(q)) - V_(0, 4, 0), h + v * (5 * np.sin(q)) + V_(-3 - 5 * D, -11 - 3 * abs(np.sin(q + t)), 0), h + V_(-7 - 9 * D, -17, 2 * q)], [2.8, 2.2, 1], ('pale', 'water', 'mist')[i], new=True) for i, q in enumerate((-.8, 0, .8))]; H_.append(h)
    far, near = H_
    if p['throw'] > 0: spread(c, near, far, p['throw'], t)
    elif p['quilt'] > 0: quilt(c, (near + far) / 2 + V_(3, 5, 0), p['quilt'], K)
    wear(c, p['wear'], o, hc, hr, t)
    if p['glow'] > 0: [c.blob(o + V_(6 + 40 * np.cos(q), 50 + 16 * np.sin(2 * q), 36 * np.sin(q)), 1.7, 'pearl') for q in np.arange(9) * .698 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, hc + V_(8, 16, 6), p['sleep'])
    return f.finish(MATS, near, near + V_(5, 0, 0), far)


def welly(c, o, T):
    """One yellow boot of rubber."""
    g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); c.tube([g(0, 12), g(0, 2)], [3.8, 3.2], 'rubber'); c.tube([g(0, 0), g(7, -.4)], [3.2, 3], 'rubber', new=False); c.tube([g(-3, -2.6), g(9.6, -2.6)], [1.2], 'pane'); c.hull(g(0, 13), drum(1, 4.2, 12), 'buoy', R=T); c.hull(g(0, 13.8), drum(.4, 3, 12), 'pane', R=T)


def clog(c, o, T):
    """One wooden shoe, painted by hand."""
    g = lambda x, y, z=0.: o + T @ np.array([x, y, z], float); c.tube([g(-6, 1), g(1, 1), g(7, .6), g(11, 3.6)], [3.6, 4, 3.4, 1], 'clog'); c.blob(g(-3, 4), (4.4, 1.6, 2.8), 'pane', R=T); c.blob(g(5.6, 3), (1.6, 1.4, 1.6), 'mint'); c.hull(g(-4, -2.4), slab(2, 1.4, 3, .3), 'clog', R=T)


def hem(c, o, D, t, k):
    """What lies in the folds. All of it is folded or at least put down with care."""
    g = lambda x, y, z: o + np.array([x - 22 * D, y, z], float)
    bathtub(c, g(-47, 5 + .8 * np.sin(t), 33), rot('y', 14) @ rot('z', 5))
    welly(c, g(13, 3.6, 28), rot('y', 24)); clog(c, g(-1, 3.4, 37), rot('y', -30) @ rot('z', 8))                                                       # two single shoes that have never met
    q = g(-14, 12, 35); c.blob(q, (6, 7, 6), 'buoy'); c.hull(q, drum(1.6, 6.3, 16), 'cream'); c.tube([q + (0, 6, 0), q + (1, 13, 0)], [1.4], 'iron' if 'iron' in MATS else 'tin'); c.blob(q + (1, 14, 0), 2.2, 'night')
    q = g(27, 8, 12); c.blob(q, (4.6, 5.4, 4.6), 'mint'); c.hull(q, drum(1.3, 4.9, 14), 'cream'); c.blob(q + (0, 6, 0), 1.6, 'brass')
    for i, (x, y, z, a) in enumerate(((-29, 13, 31, 12), (-25, 17, 30, -16), (22, 6, 24, 24))): T = rot('y', 8) @ rot('z', a); e = g(x, y, z); c.hull(e, slab(5.6, 3.8, .5, .2), 'cream', R=T); c.tube([e + T @ np.array(v, float) for v in ((-5, 3.4, .9), (0, -.4, .9), (5, 3.4, .9))], [.5], 'suit')


def quilt(c, o, k, K):
    """The next blanket, folded, warm side in."""
    for i in range(4): c.hull(o + (0, 2.6 * i, 0), slab(8.6 - .4 * (i % 2), 1.3, 13 * k, .9), ('water', 'mist', 'pale', 'lining')[i]); c.tube([o + np.array([8.8, 2.6 * i, z]) for z in (-12 * k, 12 * k)], [1.3], ('water', 'mist', 'pale', 'lining')[i], new=False)
    for z in (-7, 0, 7): c.hull(o + np.array([0, 9.6, z * k]), slab(8, .4, 1.6), 'foam')


def spread(c, a, b, k, t):
    """The blanket flies out and comes down over somebody, up to the chin."""
    n = 9
    for i in range(n):
        q = i / (n - 1); s = lerp(np.array(b), np.array(a), q); s = s + (0, 3 * np.sin(q * np.pi), 0); L = [s + np.array([x * 48 * k, 13 * np.sin(x * 3.1) * k - 26 * x ** 2 * k + 1.6 * np.sin(6 * x + i + t), (q - .5) * 22 * x]) for x in np.linspace(0, 1, 11)]; m = ('water', 'pale', 'lining', 'mist')[i % 4]
        for j in range(10): c.tube([L[j], L[j + 1]], [3.3], m, new=j == 0)
        c.blob(L[-1], 2.9, 'foam'); c.blob(L[-1] + (1.8, 1, 1.6), 1.8, 'foam')


def wear(c, what, o, hc, hr, t):
    """Costumes that somebody has left in her hem. They are all too small for her."""
    g = lambda x, y, z=0.: hc + hr @ np.array([x, y, z], float)
    if what == 'helm':
        c.blob(g(-1, 1), (18.6, 19.6, 18), 'brass', R=hr); c.hull(g(-3, -17), drum(2.2, 15, 22, 13), 'gold', R=hr); [c.blob(g(-3 + 14.6 * np.cos(a), -18, 14.6 * np.sin(a)), 1.3, 'brass') for a in np.arange(12) * .5236]
        for turn, r_, up in ((-8, 11, 0), (-82, 6.4, 1), (72, 6.4, 1)):                                    # a large window in front and a small one on each side
            R_ = hr @ rot('y', turn); z = R_[:, 0]; e = g(-1, up) + z * 16.4; at_ = lambda x, y, d: e + z * d + R_ @ np.array([0., y, x]); c.hull(e, disc(2.6, r_ + 2.4, 22), 'gold', R=R_); c.hull(at_(0, 0, 2.2), disc(1, r_, 22), 'pane', R=R_); c.tube([at_(-r_ * .5, r_ * .5, 3.4), at_(-r_ * .1, r_ * .72, 3.4)], [.9], 'foam')
            for x in ((-r_ / 3, r_ / 3) if r_ > 8 else (0,)): c.tube([at_(x, -r_, 3.6), at_(x, r_, 3.6)], [.8], 'brass'); c.tube([at_(-r_, x, 3.6), at_(r_, x, 3.6)], [.8], 'brass')
        c.tube([g(-3, 19), g(-3, 24)], [3, 2.4], 'gold'); c.tube([g(-3, 24), g(-9, 28), g(-17, 27)], [1.8], 'suit')
    elif what == 'beard':
        for i, (x, y, z, r) in enumerate(((8, -10, 0, 8), (6, -8, 9, 7.4), (6, -8, -9, 7.4), (10, -20, 5, 8), (10, -20, -6, 8), (7, -20, 12, 6.4), (12, -31, 0, 7.6), (10, -31, 8, 6.4), (12, -41, 3, 6), (11, -49, 2, 4))): c.blob(g(x + 1.4 * np.sin(t + y / 9), y, z), r, 'whip', new=i % 2 == 0)
        [c.tube([g(9, -7, 0), g(10, -6, 7 * s), g(7, -2, 13 * s)], [3, 2.8, 1], 'whip') for s in (-1, 1)]; [c.tube([g(3, 17, -1), g(-13, 6, 16.4 * s), g(5, -5, 14 * s)], [.8], 'suit') for s in (1,)]
    elif what == 'plumes':
        for i in range(26):
            a = i / 26 * 6.283; r = 18 + (i % 2) * 2; q = o + np.array([-1 + r * np.cos(a), 58 + 2 * np.cos(2 * a), r * 1.05 * np.sin(a)]); d = np.array([np.cos(a), -1.1 - .3 * (i % 2), np.sin(a)]); c.tube([q, q + d * 7, q + d * 13 + (0, 1.5 * np.sin(t + i), 0)], [2.4, 3.4, 1], ('plumea', 'plumeb')[i % 2]); c.blob(q + d * 11, 1.8, 'gold' if i % 4 == 0 else 'foam')
        for i, a in enumerate((-34, -12, 10, 30)): d = hr @ rot('x', a) @ np.array([-.25, 1, 0]); q = g(-3, 13); c.tube([q, q + d * 12, q + d * 21 + (-5, 0, 0)], [2, 4.2, 1.4], ('plumea', 'plumeb')[i % 2]); c.blob(q + d * 20 + (-5, 0, 0), 2.4, 'gold')


def pile(f, p):
    """She has laid herself down and folded her own hem, edge to edge."""
    c = f.c; o = f.o; t = p['phase'] * 6.283; k = 1 + .02 * np.sin(t); M = ('deep', 'water', 'pale', 'water', 'mist')
    for i in range(5):
        r = 34 - 1.6 * (i % 2); y = 2.4 + 5 * i * k; c.hull(o + (-4, y, 0), slab(r, 2.4, 20, 1.8), M[i]); c.tube([o + np.array([r - 4, y, z]) for z in (-19, 19)], [2.4], M[i], new=False); c.tube([o + np.array([x, y + .3, 20.4]) for x in (-r - 2, r - 6)], [.8], 'foam')
    for x in np.arange(-32, 27, 6.4): c.blob(o + (x, 25 * k, 19), 2.3, 'foam')                                     # the ruffle lies on top like the edge of a sheet
    h = o + np.array([12, 32 * k, 0]); T = rot('z', 74)
    for i in range(16): a = 2 * np.pi * i / 16; s, q = np.sin(a), np.cos(a); c.tube(bezier([h + T @ np.array([3, 13 * s, 14 * q]), h + T @ np.array([-5, 14 * s, 15 * q]), h + T @ np.array([-13, 9 * s - 3, 12 * q]), h + (-22, -4, 10 * q)], 9), [2.4, 4, 3.6, 2.6], ('water', 'pale', 'mist', 'water')[i % 4])
    c.hull(h + T @ np.array([.6, 0, 0]), disc(1.2, 13.6, 22), 'lining', R=T); [c.blob(h + T @ np.array([4, 14 * np.sin(a), 14.6 * np.cos(a)]), 2.5, 'foam') for a in np.arange(18) * .349]; c.blob(h + T @ np.array([1.6, 0, 0]), (1.4, 5, 5), 'night', R=T)
    for s in (-1, 1): a = o + np.array([-14, 28, 15 * s]); b = o + np.array([24, 28, 12 * s]); c.tube(bezier([a, lerp(a, b, .5) + (0, 5, 5 * s), b], 9), [5, 5, 4.6], 'pale'); [c.blob(b + (1, 4 * np.cos(q), 4 * np.sin(q)), 2, 'foam') for q in np.arange(7) * .9]
    welly(c, o + (52, 4, 16), rot('y', 30) @ rot('z', 90))                                                                                            # it has fallen out and nobody minds
    if p['sleep'] >= 0: sleepy(c, h + (6, 14, 8), p['sleep'])
    return f.finish(MATS, h, h + (3, 0, 0), h)


def frames():
    s = lambda t: np.sin(6.283 * t); F = dict(idle=[REST | dict(phase=i / 6, bend=.06 * s(i / 6), handN=(33, 42 + 1.4 * s(i / 6), 17), handF=(35, 44 + 1.4 * s(i / 6), -13), sway=.2 * s(i / 6)) for i in range(6)]); I = F['idle'][0]
    go = lambda a, ks=(.4, .8, 1): [mix(I, a, k) for k in ks]; back = lambda b: [mix(b, I, .5), mix(b, I, .85)]
    a = REST | dict(handN=(12, 62, 30), handF=(16, 64, -26), quilt=0., bend=-.5, pos=(-5, 0, 0), sway=-.3); b = REST | dict(handN=(52, 34, 6), handF=(50, 40, -5), quilt=.6, bend=.8, pos=(9, 0, 0), sway=1.); F['wind'] = go(a); F['slash'] = [b, b | dict(handN=(54, 30, 4), handF=(52, 34, -4), quilt=.45)] + back(b)      # Fold: both sleeves close around it
    F['draw'] = F['wind']; F['stab'] = F['slash']
    g = REST | dict(handN=(24, 66, 26), handF=(26, 68, -22), quilt=1.1, bend=-.3, glow=1.); F['gather'] = [mix(I, g, k) | dict(glow=q) for k, q in ((.3, 0), (.6, .3), (.9, .7), (1, 1))]; F['cast'] = F['slash']
    r = REST | dict(handN=(4, 84, 30), handF=(8, 86, -26), quilt=1.15, bend=-.9, pos=(-9, 0, 0), sway=-.6, glow=1.2); F['raise'] = [mix(I, r, k) | dict(glow=q) for k, q in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]
    x = REST | dict(handN=(38, 50, 24), handF=(40, 52, -22), quilt=0., throw=1., bend=1.1, pos=(8, 0, 0), sway=1.4); F['final'] = [x | dict(throw=.5, handN=(24, 74, 26), handF=(26, 76, -22), bend=.2), x, x | dict(handN=(40, 42, 24), handF=(42, 44, -22), bend=1.25)] + [mix(x, I, .5) | dict(throw=0.), mix(x, I, .85) | dict(throw=0.)]        # Tuck In
    h = REST | dict(handN=(16, 60, 34), handF=(20, 64, -30), quilt=0., bend=-.9, pos=(-8, 0, 0), sway=-1.2); F['hurt'] = [h, mix(h, I, .5)]
    d = REST | dict(handN=(44, 52, 20), handF=(46, 56, -16), quilt=0., drift=.75, bend=-.2, pos=(-6, 1, 0)); F['drift'] = [mix(I, d, .5), d, d | dict(phase=.3), mix(I, d, .4)]                                        # her own current takes her along
    F['empty'] = [q | dict(hem=0., quilt=0., handN=(40, 50, 22), handF=(42, 53, -18)) for q in F['idle']]
    F['pull'] = [mix(F['empty'][0], F['empty'][0] | dict(drift=.7, handN=(50, 58, 14), handF=(52, 60, -10), bend=-.4), k) for k in (.5, 1, .6)]
    F['down'] = [mix(h, I, .4) | dict(hem=0.), REST | dict(quilt=0., bend=1.3, hem=0., handN=(26, 20, 22), handF=(28, 22, -20)), REST | dict(folded=1., hem=0.), REST | dict(folded=1., hem=0., sleep=.3, phase=.4)]; return F
