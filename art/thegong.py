"""The Gong: the round one that has started every fight. He hangs in his own frame of wood, and the frame has two arms.

Round his rim sit thirteen rivets, one for every stroke of the first evening. His cap hangs on the frame, because he takes it off to eat."""
from whiteside import *

W, H, OX, OY = SIZE = (214, 190, 112, 13)
MATS = QUIET | {'brassg': (R('54300c', '94601c', 'd09c38', 'f4cc68', 'fff0b0'), .9, .03), 'brassd': (R('4c2c10', '7c4c18', 'b07c2c', 'd8a848', 'f4d484'), .6, .03), 'beam': (R('2c1c28', '54343c', '845450', 'b08064', 'dcb48c'), .1, .10), 'capg': (R('1c2c4c', '34507c', '5c80ac', '94b4d4', 'd0e4f4'), .05, .05), 'felt': (R('8c7c98', 'c4b8c8', 'f0e8e8', 'ffffff'), .05, .05)}
REST = BASE | dict(tilt=0., lean=0, swing=0., cap=1., seat=0., hand=0., ring=0., arms=1., open_=0.)
# where the hand with the mallet is, and how far the mallet leans: at rest, in the three parts of the swing, the stroke itself
PATH = ((54, 46, 26, -156), (62, 66, 24, -52), (58, 104, 20, -18), (30, 138, 18, 22), (76, 24, 30, 62))


def cap_(c, at, D, k=1.):
    """A flat cap of blue wool. It is too small for a gong, and he likes it."""
    m = lambda x, y, z=0.: at + D @ (np.array([x, y, z], float) * k); c.hull(m(0, 2, 0), drum(2.4 * k, 13 * k, 24), 'capg', R=D); c.blob(m(1, 8, 0), (15 * k, 9.4 * k, 14 * k), 'capg', R=D, new=False); c.hull(m(-13, 1.6, 2), slab(6 * k, 1.3 * k, 9 * k, 1 * k), 'capg', R=D @ rot('z', 8)); c.blob(m(1, 18, 0), 2.4 * k, 'gold')


def draw(p):
    f, c, T, g_ = stand(p, SIZE, .94, tip=-6); G = facing(c); st = p['seat']; g = lambda x, y, z=0.: g_(x, y + 16 * st, z); D = T @ rot('z', p['tilt']); wood = lambda P, r=4.4, new=True: c.tube([g(*q) for q in P], [r], 'beam', new=new)
    if st:                                                      # a kitchen chair, and he is almost too wide for it
        c.hull(g_(4, 30, 0), slab(48, 2.8, 24, 1.4), 'planks', R=T); [c.tube([g_(x, 28, z), g_(x * 1.06, 1, z * 1.06)], [3], 'planks2') for x in (-38, 46) for z in (-17, 17)]; [c.tube([g_(x, 30, -20), g_(x, 92, -25)], [3.4], 'planks') for x in (-50, 58)]; [c.hull(g_(4, y, -24), slab(55, 4.4, 1.6, 1), 'planks', R=T) for y in (62, 82)]
    # the frame. Its feet are broad, and when he sits he puts them before the chair
    for x in (-46, 46):
        if st: c.tube([g(x * .74, 20, 4), g(x * .78, 17, 30), g(x * .78, -12, 33)], [5, 4.6, 4], 'beam'); c.hull(g(x * .78, -13.4, 37), slab(6, 2.6, 10, 1.4), 'beam', R=T)
        else: c.hull(g(x, 4, 0), slab(7, 4, 20, 2), 'beam', R=T); c.hull(g(x, 9, 0), slab(6, 2.4, 11, 1.6), 'beam', R=T, new=False)
        c.hull(g(x, 69 if not st else 74, 0), slab(5, 60 if not st else 55, 5, 1.6), 'beam', R=T); c.blob(g(x, 131, 0), (6, 4.4, 6), 'brassd')
    c.hull(g(0, 121, 0), slab(60, 5.4, 6, 2), 'beam', R=T); [c.hull(g(s * 63, 123, 0), slab(5, 5, 6.4, 2), 'beam', R=T @ rot('z', 26 * s)) for s in (-1, 1)]; st or c.hull(g(0, 16, 0), slab(46, 3.6, 3.6, 1.2), 'beam', R=T)
    # the disc hangs on two ropes and swings a little
    a = np.radians(p['tilt'] * 1.4 + p['ring']); o = g(0, 117, 6); q = o + T @ np.array([53 * np.sin(a), -53 * np.cos(a), 0]); Q = T @ rot('z', np.degrees(a)); k = lambda x, y, z=0.: q + Q @ np.array([x, y, z], float); [c.tube([g(s * 18, 118, 6), k(s * 22, 32, 2)], [1.7], 'snowm') for s in (-1, 1)]; Z = Q @ rot('y', 90)
    c.hull(k(0, 0, 0), disc(5, 42, 44), 'brassd', R=Z); c.hull(k(0, 0, 3), disc(4, 37, 44), 'brassg', R=Z); c.tube([k(29 * np.sin(t), 29 * np.cos(t), 7) for t in np.linspace(0, 6.283, 49)], [1.1], 'brassd'); [c.blob(k(39.4 * np.sin(t), 39.4 * np.cos(t), 5), 2.1, 'brassg') for t in np.arange(13) / 13 * 6.283]
    e = p['eyes']; h = lambda x, y: k(x, y, 8.4); w = lambda pts, r=0: [c.mark(h(x + i, y + j), INK, 12) for x, y in pts for i in np.arange(-.6 - r, .7 + r, .5) for j in np.arange(-.6 - r, .7 + r, .5)]
    for s in (-1, 1):
        x0 = 11 * s
        if e in ('shut', 'glad'): w([(x0 + u, 6 + (3 - abs(u) * .7) * (1 if e == 'glad' else -.6)) for u in np.arange(-4.6, 4.7, .5)], .4)
        else:
            r = 3.4 if e != 'wide' else 4.6; [c.mark(h(x0 + u, 6 + v), INK, 12) for u in np.arange(-r, r + .1, .5) for v in np.arange(-r * 1.4, (r * 1.4 if e != 'half' else .4) + .1, .5) if np.hypot(u / r, v / r / 1.4) <= 1.03]; [c.mark(h(x0 - 1 + i, 7.6 + j), WHITE, 14) for i in np.arange(-.8, .9, .4) for j in np.arange(-.8, .9, .4)] if e != 'half' else None
        w([(x0 + u, 15.4 - (u * s) * (.0 if e != 'fierce' else -.34) - .06 * u * u + (1.6 if e in ('wide', 'glad') else 0)) for u in np.arange(-5.4, 5.5, .5)], .5)     # thick brows, like somebody who has waited politely for a long time
    m = p['mouth']; w([(x, -9 + .045 * x * x) for x in np.arange(-7, 7.1, .5)], .4); m > .2 and [c.mark(h(x, -9 + .045 * x * x - y), INK, 12) for x in np.arange(-5, 5.1, .5) for y in np.arange(0, 9 * m * (1 - (x / 6) ** 2) + .1, .5)]
    if p['cap']: cap_(c, g(36, 127, 0), T @ rot('z', -10))
    # two arms out of the posts, long and thin, with hands that know wood
    n = p['swing']; i = int(min(3, n)); P = np.array(PATH[i], float) * (1 - (n - i)) + np.array(PATH[i + 1], float) * (n - i); b = g(*P[:3]); a0 = g(48, 88, 5); mid = lerp(a0, b, .5) + T @ np.array([12, -5, 5])
    if p['arms'] and not st:
        th = np.radians(P[3]); d = T @ np.array([np.sin(-th), np.cos(th), .12]); c.tube([b - d * 13, b + d * 34], [2.3, 2.1], 'planks'); c.blob(b + d * 41, (10, 10, 10), 'felt'); c.tube([b + d * 34 + np.cross(d, G[:, 2]) * u for u in (-7, 7)], [1.4], 'brassd')
        c.tube(bezier([a0, mid, b], 9), [4.2, 3.6], 'beam'); c.blob(b, (6, 5.4, 6), 'beam'); [c.tube([b + d * u + T @ np.array([-4, 0, 3]), b + d * u + T @ np.array([1, 0, 6])], [1.7], 'beam', new=False) for u in (-3.4, 0, 3.4)]
    v = p['hand']; off = g(-62 - 6 * v, 40 + 62 * v, 20) if not st else g(-24, 34, 34); a1 = g(-48, 88, 5); c.tube(bezier([a1, lerp(a1, off, .5) + T @ np.array([-13, -4, 4]), off], 9), [4.2, 3.6], 'beam'); c.blob(off, (6, 6, 5), 'beam'); [c.tube([off, off + T @ (np.array([np.sin(u) * 10, (-1 if v < .4 and not st else 1) * np.cos(u) * 10, 2]))], [2, 1.6], 'beam', new=False) for u in (-.6, -.1, .4)]
    if st: on = g(26, 34, 34); a0 = g(48, 88, 5); c.tube(bezier([a0, lerp(a0, on, .5) + T @ np.array([13, -4, 4]), on], 9), [4.2, 3.6], 'beam'); c.blob(on, (6, 6, 5), 'beam'); [c.tube([on, on + T @ np.array([np.sin(u) * 9, np.cos(u) * 9, 2])], [2, 1.6], 'beam', new=False) for u in (-.4, .1, .6)]
    if p['sleep'] >= 0: sleepy(c, g(-34, 134, 8), p['sleep'])
    return f.finish(MATS, b, b, k(0, 0, 8))


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(swing=1., eyes='half'), dict(swing=4., mouth=.7, lean=6, pos=(-6, 0, 0), ring=9), dict(swing=3., eyes='wide', tilt=4), dict(swing=4., eyes='glad', mouth=1., lean=8, pos=(-9, 0, 0), ring=11), dict(eyes='shut', ring=12, tilt=2, mouth=.4, swing=.3), (dict(eyes='glad', hand=1., mouth=.6), dict(eyes='glad', hand=.8, ring=5, mouth=.6)), dict(eyes='shut', lean=-3, swing=0.), lambda t: dict(ring=2.4 * s(t), eyes='open'))
    F['swing'] = [REST | dict(swing=float(i), eyes=('half', 'open', 'open', 'glad')[i - 1], ring=(0, 2, 4, 11)[i - 1], mouth=(0, 0, .2, .9)[i - 1], pos=(0 if i < 4 else -8, 0, 0)) for i in (1, 2, 3, 4)]
    F['sits'] = [REST | dict(seat=1., cap=0., eyes='glad' if i else 'open', mouth=.4 * i, ring=2. * i) for i in (0, 1)]; F['calls'] = [REST | dict(hand=1., mouth=1., eyes='open', ring=3.), REST | dict(hand=.9, mouth=.5, eyes='glad', ring=-3.)]; F['bows'] = [REST | dict(tilt=-3, ring=-5, eyes='shut', hand=.3)]
    F['still'] = [REST | dict(eyes='shut', arms=1.)]; F['bare'] = [REST | dict(cap=0.), REST | dict(cap=0., eyes='glad', mouth=.4)]; return F
