"""Tangle: a bundle of seagrass that has held on to one place all its life. Now it has found out that one can hold on to somebody."""
from guffaw import *
from raster import mix

MATS = FAIR | {'g1': (R('0c2c3c', '18505c', '2c8078', '5cb490', 'b0ecb8'), .2, .06), 'g2': (R('10304c', '1c5464', '349084', '74c89c', 'd0f8c4'), .2, .06), 'g3': (R('2c4434', '5c7c44', '94b05c', 'ccdc88', 'f8fcd0'), .2, .06), 'rope': (R('4c3020', '84583c', 'b88c60', 'e4c494', 'fff0cc'), .1, .05), 'sandy': (R('6c5844', 'a08c68', 'ccb88c', 'ecdcb4', 'fffce4'), .05, .04), 'sole': (R('a85c2c', 'ec9440', 'fcc470', 'ffecb4'), .5, .08), 'bottle': (R('1c5c4c', '3c9c78', '8ce0b0', 'e4fff0'), .9, .1)}
SIZE = W, H, OX, OY = 208, 168, 100, 12
REST = BASE | dict(handN=(30, 36, 22), handF=(30, 40, -20), lean=2, wave=0., slack=0., big=0.)


def braid(c, L, r, t=0.):
    """Two blades that have wound round each other."""
    for j in range(2):
        Q = []
        for i, q in enumerate(L): a = i * .95 + j * 3.14; Q.append(q + np.array([0, np.sin(a), np.cos(a)]) * r * .62)
        c.tube(Q, [r, r, r * .8], ('g1', 'g3')[j], new=True)


def draw(p):
    k0 = 1.12 + .12 * p['big']; f = Figure(p, SIZE, k0, yaw=32, pitch=9); c, at = f.c, f.at; K = facing(c); t = p['phase'] * 6.283; r = np.random.default_rng(3)
    c.blob(f.o * (1, 0, 1) + (0, 2.6, 0), (15, 4.6, 14), 'sandy')                                                               # its own bit of the ground, it has brought it along
    for i in range(9): a = i * .7; c.tube([at((5 * np.cos(a), 5, 5 * np.sin(a))), f.o * (1, 0, 1) + (15 * np.cos(a), 1.6, 15 * np.sin(a))], [1.7, .7], 'rope')
    top = []
    for ring, (n, r0, r1, h, m) in enumerate(((9, 3, 5, 66, 'g1'), (13, 7, 13, 62, 'g2'), (17, 10, 20, 52, 'g1'))):                          # the sheaf: narrow where the rope is
        for i in range(n):
            a = i / n * 6.283 + ring; hh = h * r.uniform(.82, 1.12); q = np.cos(a), np.sin(a); s = np.sin(t + i * 1.7) * (1 + 2 * p['wave']); front = q[0] > .45 and ring == 2; d = r.uniform(4, 11) * (1 + p['slack'])
            if front: hh = r.uniform(33, 37); d = 3
            P = [(r0 * q[0], 4, r0 * q[1]), (r0 * .72 * q[0], 19, r0 * .72 * q[1]), (r1 * .92 * q[0], 36, r1 * .92 * q[1]), (r1 * q[0] * 1.06 + s - 4 * p['sway'], hh * .9, r1 * q[1] * 1.1), (r1 * q[0] * 1.06 + d * q[0] + 2 * s - 9 * p['sway'], hh - d * .5 * (ring > 0) - 14 * p['slack'], r1 * q[1] * 1.1 + d * q[1])]
            L = bezier([at(v) for v in P], 13); mm = ('g3' if (i * 5 + ring) % 7 == 0 else m); c.tube(L, [2.3, 2.7, 3.1, 2.9, .7], mm, new=True); [c.mark(L[j] + K[:, 2] * 2.9 + K[:, 1] * .6, 1.5, 2) for j in (5, 7, 9)] if i % 2 else 0
    for y in (17, 19.4, 21.8): c.tube([at((11.6 * np.cos(a), y + .8 * np.sin(2 * a), 11.6 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [1.7], 'rope')          # somebody has tied it up neatly
    q = at((13, 19.4, 4)); [c.tube(bezier([q, q + v, q + w], 7), [1.3, 1], 'rope') for v, w in (((4, 5, 5), (0, 0, 7)), ((3, 5, -5), (0, 0, -6)), ((3, -5, 1), (1, -11, 2)), ((3, -5, -2), (2, -9, -4)))]
    # whoever got into it: a sole that has given up, and a bottle
    e = at((-1, 27, 15)); c.blob(e, (3, 4.6, 7), 'sole', R=f.T @ rot('x', 34)); u = f.T @ rot('x', 34); [c.poly([e + u @ np.array([0, 0, 6]), e + u @ np.array([0, 4.6 * s, 12]), e + u @ np.array([0, 0, 9])], 'sole', normal=(0, .2, 1)) for s in (-1, 1)]; c.blob(e + u @ np.array([1.4, 1.4, -4.4]) + K[:, 2] * 2, 1.3, 'white'); c.dot(e + u @ np.array([1.4, 1.2, -4.4]) + K[:, 2] * 4, 1, 1, hexc('1c1230'))
    b = at((-8, 31, -13)); T = f.T @ rot('x', -24); c.tube([b, b + T @ np.array([0, 9, 0])], [4], 'bottle'); c.tube([b + T @ np.array([0, 9, 0]), b + T @ np.array([0, 15, 0])], [1.7], 'bottle'); c.tube([b + T @ np.array([0, 15, 0]), b + T @ np.array([0, 17, 0])], [1.9], 'rope')
    # a face between the blades, very pleased
    c.blob(at((9, 41.6, 0)), (9, 7.4, 13), 'void')
    for s in (-1, 1):
        q = at((17.4, 42.4 + 1.2 * p['mouth'], 5.4 * s)); wide = 1.2 if p['eyes'] == 'fierce' else 1
        if p['eyes'] == 'shut': c.blob(q, (2, 3.6, 3.5), 'g3'); stamp(c, q + K[:, 2] * 2, ['#  #', ' ## '] if p['mouth'] < .5 else [' ## ', '#  #'], 6)
        else: c.blob(q, (2, 4.2 * wide, 3.6 * wide), 'white'); stamp(c, q + K[:, 2] * 1.5 + K[:, 0] * .8 + (0, -.4, 0), ['##', '##', '##'], 6); c.dot(q + K[:, 2] * 5 + K[:, 0] * 1.4 + (0, 1.6, 0), 1, 1, hexc('ffffff'))
    m = p['mouth']; c.tube([at((18.2, 36.4 - (1.6 + 1.6 * m) * (1 - (v / 3.4) ** 2), v)) for v in np.linspace(-3.4, 3.4, 7)], [.8 + .9 * m], 'sole')
    # the arms: longer than anybody needs, and open
    out = []
    for s in (-1, 1):
        h = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; a = at((2, 33, 13 * s)); mid = (a + h) / 2 + (-2, -10 + 5 * p['wave'], 9 * s); L = bezier([a, mid, h], 15); braid(c, L, 2.7); d = L[-1] - L[-3]; d /= np.linalg.norm(d); v = np.cross(d, K[:, 2]); v /= np.linalg.norm(v)
        for i, b_ in enumerate((-.9, -.3, .3, .9)): e = h + (d * np.cos(b_) + v * np.sin(b_)) * 7; c.tube([h, e, e + (d * np.cos(b_ * 1.7) + v * np.sin(b_ * 1.7)) * 6], [2.2, 2.2, .6], ('g2', 'g3')[i % 2], new=True)
        c.tube([h - d * 4, h - d * 2], [3.4], 'rope'); out.append(h)
    far, near = out
    if p['big']:                                              # its leader has already found two who did not get away
        q = at((-3, 66, 0)); c.blob(q + (0, 2, 0), (5, 3, 5), 'sandy'); c.tube([q + (0, 3, 0), q + (0, 9, 0)], [3.4], 'rope'); [c.blob(q + (3, 7, 2.2 * s), 1.2, 'white') for s in (-1, 1)]
    if p['glow'] > 0: [c.blob(at((26 * np.cos(q), 40 + 14 * np.sin(2 * q), 26 * np.sin(q))), 1.5, 'spark') for q in np.arange(7) * .8976 + p['glow']]
    if p['sleep'] >= 0: sleepy(c, at((8, 66, 8)), p['sleep'])
    return f.finish(MATS, near, near + (6, 0, 0), far)


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, handN=(30, 36 + 2 * s(i / 6), 22), handF=(30, 40 + 2 * s(i / 6 + .2), -20), sway=.15 * s(i / 6)) for i in range(6)]; first = I[0]; F = dict(idle=I)
    go = lambda a, ks=(.4, .8, 1): [mix(first, a, k) for k in ks]; back = lambda b: [mix(b, first, .5), mix(b, first, .85)]
    a = REST | dict(handN=(2, 62, 38), handF=(6, 66, -34), lean=-10, pos=(-5, 0, 0), wave=1., mouth=.6, sway=-.4); b = REST | dict(handN=(44, 34, 2), handF=(43, 40, -2), lean=16, pos=(12, 0, 0), eyes='shut', mouth=1., sway=.8); F['wind'] = go(a); F['slash'] = [b, b | dict(handN=(40, 34, -3), handF=(39, 40, 3))] + back(b)              # a hug
    a = REST | dict(handN=(-12, 44, 30), handF=(26, 40, -18), lean=-6, wave=.6); b = REST | dict(handN=(54, 40, 6), handF=(16, 30, -24), lean=12, pos=(8, 0, 0), mouth=1.); F['draw'] = go(a); F['stab'] = [b, b | dict(handN=(50, 37, 6))] + back(b)
    g = REST | dict(handN=(12, 60, 16), handF=(14, 62, -14), eyes='shut', wave=1.); F['gather'] = [mix(first, g, k) | dict(eyes='shut', glow=q) for k, q in ((.4, 0), (.8, .3), (1, .7), (1, 1))]; F['cast'] = F['stab']
    r = REST | dict(handN=(-6, 72, 34), handF=(0, 74, -32), lean=-14, pos=(-8, 0, 0), wave=1.4, mouth=1.); F['raise'] = [mix(first, r, k) | dict(glow=q) for k, q in ((.35, 0), (.65, .3), (.9, .7), (1, 1.2))]; F['final'] = [REST | dict(pos=(4, 12, 0), handN=(30, 60, 26), handF=(30, 64, -24), mouth=1.)] + [q | dict(pos=(18, 0, 0)) for q in F['slash'][:2]] + F['slash'][2:]
    h = REST | dict(handN=(10, 56, 34), handF=(14, 58, -30), lean=-16, pos=(-8, 0, 0), eyes='shut', sway=-1., slack=.4); F['hurt'] = [h, mix(h, first, .5) | dict(eyes='shut')]
    d = REST | dict(handN=(24, 6, 26), handF=(26, 6, -24), slack=1.6, lean=8, eyes='shut', squash=.82); F['down'] = [mix(h, d, .5) | dict(eyes='shut'), d, d | dict(sleep=.1), d | dict(sleep=.45)]; return F
