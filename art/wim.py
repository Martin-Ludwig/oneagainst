"""Wim: the scout, and for the first time from the front. Long and thin, hair that has been under a hat all day, a hole in the left boot, and a face that is glad about everybody.

He is always a little on the way: even when he sits, one heel is already in the air. up: 0 he sits, .5 half risen, 1 he stands. He is only ever on the edge."""
from whiteside import *
from mountain import HUSH

W, H, OX, OY = SIZE = (130, 132, 66, 12)
MATS = HUSH | QUIET | {'wskin': (R('8c5444', 'c88868', 'f0b890', 'fcdcb8', 'fff0dc'), .05, .03), 'wblush': (R('c07868', 'e89c84', 'f8b89c'), 0, .02), 'whair': (R('30181c', '583030', '845440', 'b08058', 'd8b080'), .1, .06), 'wcoat': (R('14304c', '1c4c5c', '2c6c68', '4c9080', '8cbca0'), .1, .05), 'wsock': (R('b88830', 'e8c058', 'fcec9c'), 0, .03), 'wboot': (R('30181c', '583030', '845440', 'b08058'), .15, .05), 'crumb': (R('5c3014', '8c5428', 'c88c48', 'e4b478'), .05, .04), 'wpants': (R('241c30', '443450', '6c5870', '988098'), .05, .04), 'wneck': (R('8c7c70', 'c4b4a0', 'ece0cc', 'fffaf0'), .05, .04)}
REST = BASE | dict(lean=0, up=1., la=(-15, 34, 6), lb=(15, 34, 6), nod=0., turnh=0., brow=1., laugh=0., bread=0., look_=0., heel=0., tuck=0., pack=0., bowl=0., wind=0., step=0.)


def bread(c, o, D, k=1.):
    """Half a cheese sandwich, cut from corner to corner, as it has lain in every tin."""
    q = lambda z: o + D @ np.array([0, 0, z * k]); n = np.array([.62, .785, 0]); tri = lambda g, h: [(np.array([-1., 0, 0]), (5 + g) * k), (np.array([0, -1., 0]), (4 + g) * k), (n, (3.4 + g) * k), (np.array([0, 0, 1.]), h * k), (np.array([0, 0, -1.]), h * k)]
    for z, m, g in ((-2.6, 'crumb', 0), (0, 'mustard', .8), (2.6, 'crumb', 0)): c.hull(q(z), tri(g, 1.3), m, R=D)
    c.hull(q(4.1), tri(-1.3, .3), 'creamw', R=D)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-14); u = p['up']; G = facing(c); hip = lerp(25., 40., u); fwd = lerp(1., 0., u); bend = np.sin(np.pi * np.clip(u, 0, 1)); st = p['step']
    b = lambda x, y, z=0.: g(x - 5 * bend * (y / 30), hip + y, z + (6 * bend) * y / 30)
    if p['pack']: c.hull(b(3, 22, -12), slab(12, 13, 6, 3), 'planks', R=T); c.tube([b(-14, 38, -11), b(18, 38, -11)], [4.6], 'teal')
    # the legs, much too long for every bench
    for s in (-1, 1):
        t = p['tuck'] * (s > 0); kn = g(6.4 * s - 1.5 * fwd, lerp(hip + 7, 21, u) - 6 * t, lerp(17 - 7 * t, 2, u)); w = st * s; an = g(6.6 * s - 2 * fwd * (1 - t) + 8 * w, 8 + 3 * p['heel'] * (s < 0), lerp(15 - 25 * t, 1, u)); c.tube([b(4.6 * s, 0, 0), kn, an], [5, 4.2, 3.6], 'wpants'); fo = an - T @ np.array([0, 5.2, 0]); D = T @ rot('x', 18 * p['heel'] * (s < 0))
        c.hull(an + T @ np.array([0, 1, 0]), drum(3.6, 4.6, 16, 5), 'wboot', R=T); c.blob(fo + T @ np.array([-.4, .4, 4]), (4.8, 3.4, 7.6), 'wboot', R=D, new=False); c.hull(fo + T @ np.array([-.4, -2.2, 4]), slab(4.6, .8, 7.4, .4), 'nose', R=D)
        if s > 0: c.blob(fo + T @ np.array([-.6, .4, 9.6]), (4.4, 3, 2.6), 'nose', R=D); c.blob(fo + T @ np.array([-.6, .4, 11.4]), (2.5, 1.9, 1.6), 'wsock', R=D, new=False)                                         # and in the left one one sees his yellow sock
    # the coat: narrow, with a hem that has got wet often
    c.new()
    for y in np.arange(-8 * u + 1, 34, 2.6): q = y / 34; r = np.interp(q, (-.3, 0, .5, 1), (12.4, 10.6, 9.2, 10)); c.hull(b(0, y, 0), drum(1.7, r, 20, r - .2), 'wcoat', R=T, new=False)
    if u < .75: [c.tube([b(5 * s, 2, 4), g(6.6 * s - 1.5 * fwd, hip + 6 - 4 * u, 12)], [6.6, 6], 'wcoat', new=False) for s in (-1, 1)]
    c.blob(b(0, 33, 0), (11.6, 5, 8.6), 'wcoat', new=False); [c.blob(b(0, y, 9.6), 1.3, 'gold') for y in (6, 14, 22)]; c.tube([b(-8, 32, 5), b(0, 27, 10.6), b(8, 32, 5)], [1.8], 'wneck'); c.hull(b(0, 36, 0), drum(2.2, 6.6, 18), 'wneck', R=T); c.hull(b(5.4, 10, 8.4), slab(3.2, 2.6, .8, .5), 'wneck', R=T @ rot('y', 24))
    # the head
    D = T @ rot('z', p['tilt'] if 'tilt' in p else 0) @ rot('y', p['turnh']) @ rot('x', p['nod']); o = b(-1, 49, 2); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); lg = p['laugh']
    c.blob(k(0, 0, 0), (11, 12.6, 10.4), 'wskin', R=D); [c.blob(k(10.8 * s, -.6, -1), (2, 3.4, 2.4), 'wskin', R=D) for s in (-1, 1)]; [c.blob(k(6.8 * s, -4.4, 7.2), (2.4, 1.6, 1.6), 'wblush', R=D, new=False) for s in (-1, 1)]; c.blob(k(0, -2.2, 11.4), (2, 2.8, 2.8), 'wskin', R=D)
    c.blob(k(0, 7.4, -4), (11.8, 8.8, 9.4), 'whair', R=D)
    for i, (x, y, z, r_) in enumerate(((-10.6, 5, 0, 3.4), (10.6, 5, -1, 3.4), (-9.4, 10.6, 3, 4.2), (9.2, 10.8, 2, 4.4), (-4.6, 13.4, 5, 4.6), (4.8, 13, 5, 4.4), (0, 16, 1, 4.8), (-7.4, 15, -2, 4), (7, 15.6, -2, 4.2))): c.blob(k(x, y, z), (r_, r_ * .86, r_), 'whair', R=D, new=i % 2 == 0)
    # what stays of a day below a hat: a crest that will not lie down, and two tufts at the sides
    for P in (((1, 17, 1), (4 + 3 * p['wind'], 22, 1), (1 + 6 * p['wind'], 25.4, 1)), ((-4, 16, 0), (-7 + 2 * p['wind'], 20.4, 0), (-10.4 + 4 * p['wind'], 20.6, 0)), ((10, 8, -1), (14, 10, -1), (16.4, 8.4, -1)), ((-10.6, 7, 0), (-14.4, 8, 0), (-16, 5.6, 0)), ((-3, 11.4, 9), (-5.4, 9.4, 10.4), (-4.4, 7.4, 11)), ((3, 11.4, 9), (5, 10, 10), (7, 10, 9.6))): c.tube([k(*v) for v in bezier(P, 6)], [2.8, 2.2, .8], 'whair', new=False)
    e = p['eyes'] if lg < .5 else 'glad'; h = lambda x, y: k(x, y, 10.8 - .035 * x * x); F = G / max(1e-6, np.linalg.norm(c.V @ c.world @ G[:, 0]))
    for s in (-1, 1):
        q = h(4.3 * s + p['look_'], .8); m = lambda u_, v, col=INK, z=12: c.mark(q + F @ np.array([u_, v, 0.]), col, z)
        if e in ('shut', 'glad'): [m(x, (1.2 - abs(x) * .6) * (1 if e == 'glad' else -1) + j) for x in np.arange(-2.2, 2.3, .5) for j in (0, .5)]
        else: w, v_ = (1.2, 2.2) if e != 'wide' else (1.6, 2.7); [m(x, y) for x in np.arange(-w, w + .1, .5) for y in np.arange(-v_, v_ + .1, .5)]; [m(-.7 + i, 1.3 + j, WHITE, 14) for i in (0, .5) for j in (0, .5)]
        [c.mark(h(4.3 * s + x, 5.8 - .30 * x * s * p['brow'] + .4 * j + .8 * lg), hexc('583030'), 12) for x in np.arange(-2.6, 2.7, .5) for j in (0, 1, 2)]; [c.mark(h(x, y), hexc('c47c5c'), 11) for x, y in ((5.4 * s, -2.8), (7.2 * s, -2.2))]
    if lg > .4: [c.mark(h(x, -6.2 + .10 * x * x - y), hexc('7c2c3c') if y < 3 * lg else hexc('f08878'), 12) for x in np.arange(-3.8, 3.9, .5) for y in np.arange(0, (4.6 * lg) * (1 - (x / 4.2) ** 2) + .4, .5)]; [c.mark(h(x, -6.2 + .10 * x * x), WHITE, 13) for x in np.arange(-2.8, 2.9, .5)]
    else: [c.mark(h(x, -6.8 + .10 * x * x), hexc('8c3444'), 12) for x in np.arange(-3, 3.1, .5)]
    # long arms in sleeves that end too early
    H_ = []
    for n, s in (('la', -1), ('lb', 1)):
        x, y, z = p[n]; a = b(9.4 * s, 31, 0); e_ = b(x, y - 25, z); m = lerp(a, e_, .5) + T @ np.array([4.4 * s, -3, 1.5]); P = bezier([a, m, m, e_], 11); c.tube(P[:9], [4.2, 3.6, 3.2], 'wcoat'); c.tube(P[7:], [2.2], 'wskin'); c.blob(P[-1], (3.2, 3.2, 2.8), 'wskin'); H_.append(P[-1])
        d = P[-1] - P[-3]; d = d / (np.linalg.norm(d) + 1e-6)
        if y > 50 or (n == 'la' and p['bread'] == 0 and p['bowl'] == 0 and y > 40): [c.tube([P[-1], P[-1] + d * 5.4 + G @ np.array([1.8 * i, 0, 0])], [1.2, 1], 'wskin', new=False) for i in (-1.4, -.4, .7)]; c.tube([P[-1], P[-1] + G @ np.array([-4 * s, 1.4, 1])], [1.2], 'wskin', new=False)
        else: c.blob(P[-1] + d * 2, (2.8, 2.8, 2.6), 'wskin', new=False)
    if p['bread']: bread(c, H_[0] + T @ np.array([-2, 2, 3]), T @ rot('y', 20) @ rot('z', 8)); p['bread'] > 1 and bread(c, H_[1] + T @ np.array([2, 2, 3]), T @ rot('y', -20) @ rot('z', -8))
    if p['bowl']: q = lerp(H_[0], H_[1], .5) + T @ np.array([0, 1, 4]); c.hull(q, drum(3.4, 5, 20, 8.6), 'dishc', R=T); c.hull(q + T @ np.array([0, 3.6, 0]), drum(.5, 7.8, 20), 'mustard', R=T)
    if p['sleep'] >= 0: sleepy(c, k(8, 18, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], o)


SIT = dict(up=0., la=(-6, 32, 21), lb=(7, 32, 21))
def frames():
    s = lambda t: np.sin(6.283 * t); R_ = lambda **k: REST | k
    return dict(idle=[R_(phase=i / 6, squash=1 + .012 * s(i / 6)) for i in range(6)], sits=[R_(**SIT, phase=i / 4, squash=1 + .012 * s(i / 4), heel=1. * (i % 2)) for i in range(4)],
        half=[R_(up=.5, la=(-15, 30, 9), lb=(16, 28, 2), eyes='wide', brow=1.5, heel=1., look_=-.6), R_(up=.62, la=(-16, 31, 9), lb=(17, 30, 2), eyes='wide', brow=1.5, heel=1., look_=.6)],
        backs=[R_(step=.5, la=(-19, 38, 4), lb=(18, 38, 4), lean=-5, eyes='wide', brow=1.6)],
        laughs=[R_(**(SIT | dict(la=(-7, 40, 12), lb=(9, 36, 15))), laugh=1., nod=-10), R_(**(SIT | dict(la=(-7, 38, 13), lb=(9, 34, 15))), laugh=.8, nod=-2)],
        waves=[R_(la=(-21, 62, 4), eyes='glad', brow=.6), R_(la=(-15, 64, 4), eyes='glad', brow=.6)], sitwaves=[R_(**(SIT | dict(la=(-20, 60, 6))), eyes='glad', brow=.6), R_(**(SIT | dict(la=(-14, 62, 6))), eyes='glad', brow=.6)],
        bread=[R_(**(SIT | dict(la=(-11, 41, 19), lb=(8, 36, 19))), bread=1.), R_(**(SIT | dict(la=(-22, 38, 15), lb=(8, 34, 18))), bread=1., eyes='glad', brow=.6)], offers=[R_(la=(-25, 42, 11), bread=1., brow=.8)],
        tucks=[R_(**SIT, tuck=1., look_=1.4, brow=1.6)], shut=[R_(**SIT, eyes='shut', brow=.6, nod=4)], soup=[R_(**(SIT | dict(la=(-7, 38, 17), lb=(7, 38, 17))), bowl=1., eyes='glad', brow=.6)], pack=[R_(pack=1.)], behind=[R_(pack=1., turn=180.)])
