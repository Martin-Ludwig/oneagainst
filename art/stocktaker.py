"""The Stocktaker: a very large sheep that counts everything, itself too, and therefore falls asleep each time."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 256, 188, 132, 14
REST = BASE | dict(handN=(38, 34, 34), handF=(62, 52, -8), aimN=112., lean=2, footN=(14, 0, 15), footF=(18, 0, -13))


def wool(c, at, middle, r, n, k, new=True, seed=0, skip=None):
    """A cloud: many round locks over one ellipsoid."""
    middle, r = np.array(middle, float), np.array(r, float); c.blob(at(middle), r * .93, 'wool', new=new)
    for i in range(n):
        y = 1 - 2 * (i + .5) / n; a = i * 2.399963 + seed; v = np.array([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)])
        if skip and skip(v): continue
        c.blob(at(middle + v * r), k * (1 + .22 * np.sin(i * 2.3)), 'wool', new=i % 5 == 0)


def draw(p):
    f = Figure(p, SIZE, 1., yaw=40, pitch=10); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.283; b = 1 + .012 * np.sin(t)
    for x, z in ((-26, -13), (-24, 14)): c.tube([at((x, 26, z)), np.array([x - 1, 12, z]) + f.o * (1, 0, 1), np.array([x, 3, z]) + f.o * (1, 0, 1)], [5.4, 4, 3.8], 'soot'); c.hull(np.array([x + 1, 2.4, z]) + f.o * (1, 0, 1), slab(5, 2.4, 4.4, 1), 'dark')
    for s in (-1, 1): f.leg(s, (14, 28, 14 * s), 13, 13, [5.4, 4, 3.8], 'soot', 'dark', (5.6, 2.8, 4.6))
    fur = lambda s, a, m: (wool(c, lambda v: np.array(v, float), a, (9, 8, 8), 11, 4.4), c.tube([a, m], [6, 4.4], 'soot'))
    far, el, _ = f.arm(-1, (22, 60, -24), 20, 20, [5, 4.4, 3.8], 'soot'); wool(c, lambda v: np.array(v, float), at((20, 60, -24)), (11, 10, 9), 13, 4.8)
    K = T @ rot('y', -34) @ rot('z', 10); q = lambda v: far + (0, 12, 0) + K @ np.array(v, float)                                            # the clipboard, with a list that reaches the floor
    c.hull(q((0, 0, 0)), slab(1.2, 17, 13, .6), 'edge', R=K); c.hull(q((1.4, -1, 0)), slab(.5, 14.6, 11, .1), 'paper', R=K); c.hull(q((1.8, 16, 0)), slab(1.6, 2.4, 5, .6), 'brass', R=K)
    for i in range(7):
        y = 9.4 - 3.4 * i; [line(c, q((2.2, y + 1.6, z)), q((2.2, y - 1, z)), PEN) for z in np.arange(-8, 9 - 3 * (i % 3), 2.2)]; line(c, q((2.2, y - .6, -8.6)), q((2.2, y + 1.4, .6)), RED)          # tally marks, crossed out by five
    s0 = q((1.6, -15, 0)); pts = [s0, s0 + (3, -9, 0), np.array([s0[0] + 1, 2.4, s0[2] + 1]), np.array([s0[0] + 15, .8, s0[2] + 3])]; w = np.array([0, 0, 8.]); c.new()
    for u, v in zip(pts, pts[1:]): c.poly([u + w, v + w, v - w, u - w], 'paper', normal=(.5, .5, .4), new=False)
    wool(c, at, (-4, 49, 0), (37 * b, 29 * b, 31), 74, 9.4); wool(c, at, (-46, 52, 0), (9, 9, 9), 16, 4.6)                   # the cloud, and a small one behind it
    for x, y, z in ((-14, 63, 27.5), (8, 40, 33), (-28, 42, 28)): tag(c, at((x, y, z + 9)), T @ rot('y', -72), .95)           # it has counted itself
    _, F, h = f.head((37, 78, 0), -14)
    wool(c, h, (-9, 5, 0), (15, 15, 17), 30, 6.6); c.blob(h((4, 0, 0)), (14, 14.4, 12.4), 'soot', R=F); c.blob(h((14, -7, 0)), (11, 8.4, 9.4), 'soot', R=F, new=False); c.blob(h((22, -7.4, 0)), (4, 5.4, 6.6), 'gray', R=F)
    for s in (-1, 1):
        d = -.5 + .25 * np.sin(t * .5); c.tube([h((-2, 6, 12 * s)), h((-4, 4 + 5 * d, 21 * s)), h((-3, -3 + 7 * d, 28 * s))], [4, 5, 2.4], 'soot')                                                           # ears that hang
        c.blob(h((11, 4, 6.4 * s)), (3.8, 6.4, 5.6), 'white', R=F); k = p['eyes'] if p['eyes'] != 'open' else 'tired'; eye(c, h((14.8, 3.2, 6.4 * s)), k, 4, 7); c.dot(h((25.6, -6, 2.4 * s)), 1, 2, INK)
        if k == 'fierce': c.tube([h((14, 9, 3 * s)), h((11.4, 12.6, 10 * s))], [1.4], 'wool')
    c.blob(h((23.4, -12.4 - p['mouth'], 0)), (2, .8 + 2.4 * p['mouth'], 4), 'void', R=F)
    wool(c, h, (-3, 19, 0), (11, 7, 11), 16, 5.4)                                                                              # a tuft over the forehead, with a pencil in it
    c.tube([h((4, 21, 13)), h((-12, 27, 14.6))], [1.6], 'yellow'); c.tube([h((4, 21, 13)), h((8, 19.6, 12.6))], [1.6, .5], 'crate'); c.blob(h((-13.4, 27.6, 14.8)), 1.8, 'rose')
    near, el, _ = f.arm(1, (22, 58, 26), 20, 20, [5, 4.4, 3.8], 'soot'); wool(c, lambda v: np.array(v, float), at((20, 60, 26)), (12, 11, 10), 15, 5.2); c.blob(near, 4.4, 'dark'); c.blob(far, 4.2, 'dark')
    D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)                                                      # a crook, which is also the staff for turning pages
    c.tube([g((-30, 0, 0)), g((24, 0, 0))], [1.9], 'wood'); c.tube([g((24, 0, 0)), g((33, 1, 0)), g((38, 7, 0)), g((35, 14, 0)), g((28, 14, 0)), g((26, 9, 0))], [1.9, 2.2, 1.9], 'brass'); c.tube([g((-4, 0, 0)), g((4, 0, 0))], [2.5], 'plum'); tip = g((37, 9, 0))
    if p['glow'] > 0:                                                                                                         # what it counts jumps over it
        for i in range(5): a = .5 + i * .55 + p['glow'] * .3; lamb(c, h((52 * np.cos(a) - 14, -16 + 48 * np.sin(a), 22)), .62, i)
    if p['sleep'] >= 0: sleepy(c, h((6, 28, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def lamb(c, at, k=1., step=0, F=np.eye(3)):
    """One of the herd: small enough to jump over a sleeper."""
    q = lambda v: np.array(at, float) + F @ (np.array(v, float) * k); s = np.sin(step * 1.7) * 5
    for x, z, u in ((-7, 4, s), (6, 4, -s), (-7, -4, -s), (6, -4, s)): c.tube([q((x, 9, z)), q((x + u, 1, z))], [1.9 * k, 1.6 * k], 'soot')
    c.blob(q((0, 15, 0)), (11 * k, 8 * k, 8 * k), 'wool')
    for i in range(16): y = 1 - 2 * (i + .5) / 16; a = i * 2.4; c.blob(q((11 * np.sqrt(1 - y * y) * np.cos(a), 15 + 8 * y, 8 * np.sqrt(1 - y * y) * np.sin(a))), 3.4 * k, 'wool', new=False)
    c.blob(q((13, 18, 0)), (5.4 * k, 5 * k, 4.4 * k), 'soot'); c.blob(q((9, 23, 0)), 3.6 * k, 'wool')
    for z in (-1, 1): c.tube([q((10, 19, 4 * z)), q((9, 17, 8 * z))], [1.8 * k, 1 * k], 'soot'); c.dot(q((17.4, 19, 2.4 * z)), 1 if k < .9 else 2, 2, hexc('ffffff'))


def frames():
    """He always nods off a little, and somebody may lull him to sleep for good."""
    F = moves(REST, reach=46, top=92, low=26, step=10, jump=5, heavy=.5, sink=5, down=dict(handN=(48, 14, 26), handF=(46, 22, -20), aimN=4.))
    F['nap'] = [F['down'][2] | dict(sleep=i / 4) for i in range(4)]
    return F
