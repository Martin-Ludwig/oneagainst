"""The Stopper: a walrus with a cork on each tusk. He has been sitting on the largest barrel for years, out of duty, and
his legs have long been asleep. up lifts him off it, leak says how many holes the barrel has."""
from depot import *

MATS = STORE | {'octo': STORE['hide']}
SIZE = W, H, OX, OY = 208, 184, 106, 12
REST = BASE | dict(handN=(36, 66, 38), handF=(48, 92, -26), aimN=8., lean=0, up=0., leak=0.)


def barrel(c, q, r=32, tall=50, leak=0, t=0., wet=0.):
    """The largest barrel of the Depot: staves, four hoops, a tap and a brass plate that says what is inside."""
    n = 22
    for i in range(n):
        a = i * 2 * np.pi / n; u, v = np.cos(a), np.sin(a); prof = [(0, .84), (.25, .97), (.5, 1), (.75, .97), (1, .84)]
        c.tube([q((r * k * u, 2 + tall * y, r * k * v)) for y, k in prof], [4.2, 5, 5.2, 5, 4.2], 'stave', new=True, step=1.4)
    for y, k in ((.05, .9), (.27, 1.02), (.73, 1.02), (.95, .9)): ring(c, q((0, 2 + tall * y, 0)), (1, 0, 0), (0, 0, 1), r * k + 4, 2.1, 'hoop', 41); [c.mark(q(((r * k + 6) * np.cos(a), 2 + tall * y, (r * k + 6) * np.sin(a))), hexc('f8ffff')) for a in (.2, .9, 1.6)]
    c.hull(q((0, tall + 3.4, 0)), drum(1.6, r * .84, 22), 'edge')
    a = .92; K = rot('y', -np.degrees(a)); b = q(((r + 5.6) * np.cos(a), tall * .52, (r + 5.6) * np.sin(a))); c.hull(b, slab(.8, 7.4, 11, .8), 'brass', R=K); g = lambda y, z: b + K @ np.array([1.4, y, z])
    for y, l in ((3.4, 7.4), (0, 5), (-3.4, 6.4)): line(c, g(y, l), g(y, -l), hexc('503020'))
    a = .12; K = rot('y', -np.degrees(a)); b = q(((r + 4) * np.cos(a), 13, (r + 4) * np.sin(a))); g = lambda v: b + K @ np.array(v, float)      # the tap, tied shut with string
    c.tube([g((0, 0, 0)), g((8, 0, 0)), g((9.6, -5, 0))], [2.2, 2.2, 2.6], 'brass'); c.tube([g((6, 1, 0)), g((6, 5, 0))], [1.2], 'brass'); c.tube([g((6, 5.4, -4)), g((6, 5.4, 4))], [1.4], 'brass'); c.tube([g((4, 2, 3)), g((9, 3, 3)), g((8, 1, -3))], [.8], 'cork')
    for i, (a, y) in enumerate(((1.35, .62), (.5, .76))[:int(np.ceil(leak))]):                                              # two holes, and he can only sit on one
        u, v = np.cos(a), np.sin(a); s = [q(((r + 4 + 26 * k) * u, tall * y + 6 * k - 46 * k * k, (r + 4 + 26 * k) * v)) for k in np.linspace(0, 1, 7)]; c.blob(s[0], 3, 'void'); c.tube(s, [1.6, 2.6, 3.4 + .6 * np.sin(t * 2)], 'wave'); c.blob(q(((r + 28) * u, 1, (r + 28) * v)), (12, 1.6, 9), 'wave')
        for k in range(5): e = s[-1] + (5 * np.cos(k * 1.3 + t), 4 + 3 * np.sin(k * 2 + t), 4 * np.sin(k * 1.3)); c.blob(e, 1.5, 'snow')


def draw(p):
    f = Figure(p, SIZE, .80, yaw=38, pitch=9); c = f.c; o = f.o; t = p['phase'] * 6.283; rock = rot('z', -p['lean'] * .16); q = lambda v: o * (.6, 0, 1) + rock @ np.array(v, float); up = p['up']
    TALL = 50; barrel(c, q, 32, TALL, p['leak'], t)
    if up > 2:                                                                                                                # the sea looks out as soon as he rises
        for i in range(13):
            a = i * 2.4; r = 5 + 2.2 * i; hgt = up * (1.05 - .03 * i); s = [q((r * np.cos(a) * k * 1.3, TALL + 4 + hgt * np.sin(k * 2.2), r * np.sin(a) * k * 1.3)) for k in np.linspace(0, 1, 6)]; c.tube(s, [4.6, 3.4, 2.4, 1.6], 'wave'); c.blob(s[-1], 2.4, 'snow')
    M = f.T; y0 = TALL + 4 + up; at = lambda v: q((0, y0, 0)) + (0, max(o[1], 0) * .4, 0) + rock @ M @ (np.array(v, float) * (f.w, f.q, f.w)); T = rock @ M; swing = .12 * np.sin(t)
    for s in (-1, 1):                                                                                                         # legs that hang and sleep, in striped socks
        k = up * .2; pts = [at((22, 9, 13 * s)), at((36, 6 + k, 15 * s)), at((41, -9 + k, 16 * s)), at((42 + 6 * swing, -20 + k * .4, 16 * s))]; c.tube(pts, [8, 6.8, 5.4, 5], 'hide'); c.tube(pts[:2], [9.6, 8], 'plum')
        for j in range(4): c.tube([lerp(pts[2], pts[3], .1 + .22 * j), lerp(pts[2], pts[3], .32 + .22 * j)], [6], 'teal' if j % 2 == 0 else 'white')
        c.blob(pts[3] + (6, -4, 0), (10, 4.4, 6.4), 'teal'); c.blob(pts[3] + (14, -3.4, 0), (3.6, 3.6, 4.6), 'white')

    def limb(s):
        a = at((9, 45, 25 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + o + (0, up, 0); el, hand = ik(a, hand, 21, 20, (-.3, -.9, .8 * s)); d = (hand - el) / np.linalg.norm(hand - el)
        c.tube([a, el, lerp(el, hand, .35)], [10.6, 9, 7.6], 'navy'); c.tube([lerp(el, hand, .3), lerp(el, hand, .4)], [8.2], 'brass'); c.tube([lerp(el, hand, .4), hand], [6.6, 5.6], 'hide'); D = np.stack([d, np.cross((0, 0, 1), d), (0, 0, 1)], 1); c.blob(hand + D @ np.array([5, 0, 0]), (10, 7, 3.6), 'hide', R=D, new=False); [line(c, hand + D @ np.array([7, k, 3.6]), hand + D @ np.array([14, k * 1.5, 1.6]), -1) for k in (-3, 0, 3)]
        return hand
    far = limb(-1)
    b = 1 + .014 * np.sin(t); c.blob(at((-3, 17, 0)), (37 * b, 21, 36 * b), 'plum'); c.blob(at((-1, 37, 0)), (32, 26, 31), 'navy')      # one hill, and the barrel disappears under its edge
    c.blob(at((14, 26, 0)), (23.6, 25, 21), 'hide', R=T); c.blob(at((19, 25, 0)), (20, 20, 17), 'cream', R=T)
    for s in (-1, 1): c.tube([at((14, 56, 13 * s)), at((29, 44, 18 * s)), at((33, 28, 20.4 * s)), at((29, 14, 20 * s))], [2], 'brass'); [c.blob(at((31.6 - .06 * (y - 32) ** 2 * .3, y, 23.4 * s)), 1.8, 'brass') for y in (22, 32, 42)]
    for i in range(5): a = -.9 + .45 * i; line(c, at((33 * np.cos(a * .8) + 3, 26 - 3 * abs(a), 24 * np.sin(a))), at((31 * np.cos(a * .8) + 4, 12, 23 * np.sin(a))), -1)
    e = at((25, 51, 21)); c.hull(e, disc(1, 4, 12), 'brass', R=T @ rot('y', -36) @ rot('z', 14)); c.tube([e, e + (2, -6, 1)], [2, 1.4], 'white')      # a medal for sitting
    _, F, _ = f.head((0, 0, 0), -14); F = rock @ F; h = lambda v: at((10, 64, 0)) + F @ np.array(v, float)
    c.blob(h((0, 0, 0)), (20, 18, 20), 'hide', R=F); c.blob(h((-6, -9, 0)), (22, 13, 23), 'hide', R=F, new=False)
    m = p['mouth']; c.blob(h((15, -12 - 3 * m, 0)), (8, 5 + 2 * m, 8), 'void', R=F)
    for s in (-1, 1):
        c.blob(h((16, -4, 7 * s)), (11, 9.4, 9.6), 'cream', R=F)                                                              # two cheeks for the bristles, in place of a moustache
        for i, (y, z) in enumerate(((-1, 12), (-5, 13.6), (-9, 12.6))): line(c, h((24 - i, y, (6 + i) * s)), h((22, y - 4, (13 + z * .4) * s)), hexc('6c4c50')); c.tube([h((22, y, 11 * s)), h((20, y - 5, (z + 9) * s))], [.7], 'soot')
        for y, z in ((-1, 5), (-4, 9), (-6, 4)): c.mark(h((26.6, y, z * s)), hexc('6c4c50'))
        tk = [h((18, -11, 6.4 * s)), h((22, -20, 7 * s)), h((22, -29, 6.6 * s))]; c.tube(tk, [3.4, 3, 2.2], 'tusk'); d = tk[2] - tk[1]; d /= np.linalg.norm(d); c.tube([tk[2] - d, tk[2] + d * 6.4], [4.4, 5.2], 'cork'); [c.mark(tk[2] + d * k + np.array([3, 0, z]), -1) for k, z in ((1, 3), (3, 1), (4, 4))]    # the corks
        e = h((14.6, 8, 8 * s)); c.blob(e, (3.4, 4.4, 4.2), 'white', R=F); eye(c, e + F @ np.array([3.4, -.2, 0]), 'tired' if p['eyes'] == 'open' else p['eyes'], 4, 5)
        c.tube([h((17, 13.4 - 1.6 * (p['eyes'] == 'fierce'), 3.4 * s)), h((14, 14.4 + 2 * (p['eyes'] == 'fierce'), 12 * s))], [1.8], 'soot')
    c.blob(h((25, 2, 0)), (3, 2.8, 4.4), 'plum', R=F)
    k = h((-2, 16.4, 0)); K = F @ rot('z', 6); c.hull(k, drum(2, 13.4, 18), 'navy', R=K); c.hull(k + K @ np.array([-1, 4.6, 0]), drum(3.4, 12.6, 18, 14.6), 'navy', R=K); c.tube([k + K @ np.array([13.8 * np.cos(a), 1, 13.8 * np.sin(a)]) for a in np.linspace(-1.7, 1.7, 13)], [1.1], 'brass'); c.hull(k + K @ np.array([12, -1, 0]), slab(6, .9, 9, .6), 'soot', R=K); c.blob(k + K @ np.array([14, 5, 0]), (1.2, 2.6, 2.6), 'cork')
    near = limb(1); D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)                                       # a cooper's mallet, for corks that move
    c.tube([g((-12, 0, 0)), g((20, 0, 0))], [2.2], 'wood'); c.hull(g((24, 0, 0)), disc(7, 7.6, 14), 'crate', R=D @ rot('z', 90)); [c.hull(g((24, y, 0)), disc(1.1, 8.2, 14), 'hoop', R=D @ rot('z', 90)) for y in (-5.4, 5.4)]; tip = g((31, 0, 0))
    if p['glow'] > 0:
        for i in range(9): a = i * .7 + p['glow']; c.blob(at((52 * np.cos(a), 40 + 40 * np.sin(a), 24 * np.sin(2 * a))), 2.6 + 1.4 * np.sin(i), 'wave' if i % 2 else 'snow')
    if p['sleep'] >= 0: sleepy(c, h((4, 26, 10)), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames(leak=0.):
    """leak: 0 before half of his life, 2 after. In the great blow he leaves the barrel, that is when one hits him twice."""
    base = REST | dict(leak=leak); F = moves(base, reach=46, top=128, low=52, step=5, jump=0, heavy=.6, sink=0, down=dict(handN=(40, 62, 30), handF=(42, 62, -26), aimN=-20., lean=6), slam=dict(handN=(50, 58, 24), handF=(48, 62, -20), lean=10))
    for f, u in zip(F['raise'], (4, 12, 22, 28)): f['up'] = u
    for f, u in zip(F['final'], (30, 26, 14, 6, 0, 0)): f['up'] = u
    F['air'] = [F['idle'][i] | dict(up=26 + 2 * np.sin(i * 1.05), eyes='fierce', handN=(30, 104, 34), handF=(30, 106, -30), aimN=110., mouth=1.) for i in range(4)]      # as long as he hangs there
    return F
