"""The Lifeguard: a seal on a high chair with a whistle. There is no water any more, so it takes care that nobody slips. flip lifts the flipper that
is seen before every whistle."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 180, 182, 92, 12
REST = BASE | dict(handN=(27, 62, 24), handF=(24, 60, -24), aimN=20., lean=12, flip=0., blow=0.)


def draw(p):
    f = Figure(p, SIZE, .84, yaw=40, pitch=9); c, T = f.c, f.T; o = f.o; t = p['phase'] * 6.283; Y = 46; q = lambda *v: np.array(v, float) + o * (.5, 0, 1)
    for x in (-1, 1):                                                                                                  # the high chair: four thin legs, a ladder and a towel
        for z in (-1, 1): c.tube([q(20 * x, 0, 22 * z), q(12 * x, Y, 14 * z)], [2.4], 'wood')
    for z in (-1, 1): c.tube([q(17, 15, 19 * z), q(-17, 15, 19 * z)], [1.7], 'wood'); c.tube([q(16.6, 18, 18.6 * z), q(-13.6, 38, 15.4 * z)], [1.4], 'wood')
    for k in (.18, .42, .66, .88): c.tube([q(20 - 8 * k, Y * k, -(22 - 8 * k)), q(20 - 8 * k, Y * k, 22 - 8 * k)], [1.8], 'wood')
    c.hull(q(0, Y + 1, 0), slab(17, 2, 19, .6), 'wood'); [line(c, q(17.4, Y + 1, z), q(17.4, Y + 1, z + 5), -1) for z in (-16, -4, 8)]
    for z in (-1, 1): c.tube([q(-15, Y, 17 * z), q(-18, Y + 26, 17 * z)], [2.2], 'wood')
    for y in (10, 18, 25): c.hull(q(-16.5 - y * .1, Y + y, 0), slab(1.2, 2.8, 19, .5), 'wood')
    for i in range(6): c.hull(q(17 - i * 5.6 * .0 + 1.4, Y - 1 - 3.6 * i, 13), slab(.9, 1.9, 5.6, .2), 'candy' if i % 2 else 'cream')
    c.hull(q(-19, Y + 31, 0), crag(3, 5, 3.6, 19, 18, .1), 'snow')
    B = rot('z', -p['lean'] * .8); at = lambda *v: q(0, Y + 3, 0) + (0, max(o[1], 0) * .5, 0) + B @ T @ (np.array(v, float) * (f.w, f.q, f.w)); br = 1 + .02 * np.sin(t)
    def flipper(s):
        a = at(4, 26, 17 * s); hand = np.array(p['handN' if s > 0 else 'handF'], float) + o; el, hand = ik(a, hand, 21, 20, (-.2, -.6, .7 * s)); d = (hand - el) / np.linalg.norm(hand - el); D = np.stack([d, np.cross((0, 0, 1), d), (0, 0, 1)], 1)
        c.tube([a, el, hand], [6.6, 6, 5], 'seal'); c.blob(hand + d * 5, (9.4, 6.4, 3), 'seal', R=D, new=False); [line(c, hand + D @ np.array([6, k, 3]), hand + D @ np.array([13, k * 1.4, 1.6]), -1) for k in (-2.4, 0, 2.4)]; return hand
    far = flipper(-1)
    c.blob(at(-3, 14, 0), (21 * br, 16, 20 * br), 'seal'); c.blob(at(0, 28, 0), (17, 19, 16.6), 'seal', new=False); c.blob(at(6, 18, 0), (14.6, 15.6, 14), 'lining')          # a drop that sits
    for s in (-1, 1): c.tube([at(12, 6, 9 * s), at(24, 5, 12 * s)], [5, 4], 'seal'); c.blob(at(28, 6, 14 * s), (3.4, 6.6, 6), 'seal')
    for y, r in ((25, 17.8), (30, 17.4), (35, 16)): c.tube([at(r * np.cos(a) + .4, y - 1.4 * np.cos(a), r * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [2.7], 'sun', new=y == 25)      # a vest that has only ever been dry
    hd, F, _ = f.head((0, 0, 0), -14); F = B @ F; o_ = at(5, 50, 0); h = lambda *v: o_ + F @ np.array(v, float)
    c.blob(h(0, 0, 0), (13.6, 12.6, 13), 'seal', R=F); c.blob(h(10, -4, 0), (8, 6.4, 9), 'lining', R=F); c.blob(h(16.8, -.4, 0), (2.6, 2.2, 3.2), 'soot', R=F)
    for s in (-1, 1): e = h(10.4, 4.6, 6 * s); c.blob(e, (2.4, 4.4, 3.8), 'white', R=F); eye(c, e + F @ np.array([2.4, -.2, 0]), p['eyes'], 4, 5); [c.mark(h(17, -4 - 1.6 * k, (3 + 2 * k) * s), COAL) for k in (0, 1)]; [line(c, h(14, -5 - 2 * k, 6 * s), h(10, -7 - 3 * k, 17 * s), hexc('f4f8ff')) for k in (0, 1)]
    K = F @ rot('z', 5); c.hull(h(-1, 10.6, 0), drum(1.6, 12.4, 18), 'cream', R=K); c.hull(h(-1.4, 15, 0), drum(3.6, 11.4, 18, 13), 'cream', R=K); c.hull(h(11, 9.6, 0), slab(6, .9, 8.4, .5), 'aqua', R=K); c.tube([h(11.8 * np.cos(a) - 1, 11.8 + .9 * np.cos(a), 12.4 * np.sin(a)) for a in np.linspace(-1.8, 1.8, 15)], [1.3], 'aqua')
    c.hull(h(-1.4, 20, 0), crag(8, 11, 3.4, 11, 18, .08), 'snow', R=K)
    w = h(23, -8, 2) if p['blow'] > 0 else at(22, 24, 5); W_ = F if p['blow'] > 0 else T; c.tube([at(7, 41, 12), at(15, 34, 7), w], [1.1], 'aqua'); c.tube([at(7, 41, -12), at(15, 34, -6), w], [1.1], 'aqua')          # the whistle on its ribbon
    W_ = W_ @ rot('y', -50); c.blob(w, (7, 6.6, 4.4), 'carrot', R=W_); c.hull(w + W_ @ np.array([-6 if p['blow'] > 0 else 6, 4, 0]), slab(6.4, 2.4, 3, .5), 'carrot', R=W_); c.blob(w + W_ @ np.array([0, .4, 4]), (2.3, 2.3, 1), 'void', R=W_); c.tube([w + W_ @ np.array([2.6 * np.cos(a) , 8.4 + 2.2 * np.sin(a), 0]) for a in np.linspace(0, 6.283, 11)], [.8], 'brass')
    if p['blow'] > 0:
        X, U = (np.linalg.inv(c.V @ c.world) @ np.array(v, float) for v in ((-1, 0, 0), (0, 1, 0)))
        for k, r in enumerate((9, 15, 21)): c.tube([w + (X * np.cos(a) + U * np.sin(a)) * r * (.7 + .3 * p['blow']) for a in np.linspace(-.7, .7, 9)], [1.3], 'air')
    near = flipper(1)
    if p['sleep'] >= 0: sleepy(c, h(6, 26, 10), p['sleep'])
    return f.finish(MATS, near, near, far, ember=GLOW)



def towel(up=0.):
    """It lies in front of whoever is watched right now. up, 0 to 1, lifts a corner while it changes sides."""
    from raster import Canvas
    c = Canvas(112, 40, 56, 12, yaw=0, pitch=24); n = 12
    for i in range(n):
        x0, x1 = -40 + 80 * i / n, -40 + 80 * (i + 1) / n; y = lambda x: 1.4 + 1. * np.sin(x / 7) + 14 * up * max(0, x / 40) ** 2; m = ('aqua', 'cream', 'sun', 'cream')[i % 4]
        c.poly([(x0, y(x0), -12), (x1, y(x1), -12), (x1 + 1, y(x1), 12), (x0 + 1, y(x0), 12)], m, normal=(0, 1, .2)); c.poly([(x0 + 1, y(x0), 12), (x1 + 1, y(x1), 12), (x1 + 1, y(x1) - 2, 12), (x0 + 1, y(x0) - 2, 12)], m, normal=(0, -.2, 1), new=False)
    for x in (-41, 41): [c.tube([(x, 1.4, z), (x + 4 * np.sign(x), .4, z)], [.6], 'cream') for z in range(-11, 13, 3)]
    return c.finish(WINTER, front=1)[0], 56, 28


def frames():
    F = moves(REST, reach=42, top=100, low=44, step=4, jump=0, heavy=.8, sink=0, down=dict(handN=(30, 54, 22), handF=(30, 54, -20), lean=8))
    F['flip'] = [REST | dict(handN=(6 - 20 * k, 84 + 44 * k, 36), lean=4, eyes='fierce') for k in (.3, .7, 1.)]; F['whistle'] = [REST | dict(handN=(-14, 128, 36), lean=8, blow=b, eyes='fierce') for b in (.4, .7, 1.)]
    return F
