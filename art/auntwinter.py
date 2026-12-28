"""Aunt Winter: a polar bear, as wide as a door. She has a blanket for everybody but herself, and she whispers as if somebody next door were asleep."""
from mountain import *

W, H, OX, OY = SIZE = (290, 205, 154, 14)
MATS = HUSH
REST = BASE | dict(bare=0, lean=0, la=(-34, 42), lb=(33, 40), tilt=0., spread=0., fly=0., worry=1., shake=0., rug=1., snowy=0.)


def quilt(c, h, x0, x1, y0, y1, zf):
    """The seams of a quilted coat: slanting lines with a button where they meet."""
    for i in range(-9, 10):
        for s in (-1, 1): [c.mark(h(x, y, zf(x, y)), -1, 5) for y in np.arange(y0, y1, .45) if x0(y) < (x := i * 11 + s * (y - y0) * .82) < x1(y)]


def blanket(c, P, D, a, b, fold=0.):
    """A woollen blanket that hangs from its upper edge, with broad checks. a, b: half its width and its height."""
    wave = lambda x: 1.7 * np.sin(x * .33 + 1) + .8 * np.sin(x * .7); low = lambda x: -b + 1.6 * np.sin(x * .33 + .6); top = lambda x: -(2.4 + 3 * fold) * (1 - (x / a) ** 2)
    c.new()
    for x in np.arange(-a, a + .1, 2.): c.hull(P + D @ np.array([x, (top(x) + low(x)) / 2, wave(x)]), slab(1.4, (top(x) - low(x)) / 2, 1.4), 'mustard', R=D @ rot('y', -24 * np.cos(x * .33 + 1)), new=False)
    for x in np.arange(-a, a + .1, .5):
        for y in np.arange(low(x), top(x), .5):
            u, v = int((x + a) // 7) % 2, int((y + b) // 7) % 2; n = P + D @ np.array([x, y, wave(x) + 1.6])
            if u and v: c.mark(n, hexc('fcf4dc') if np.cos(x * .33 + 1) < .3 else hexc('dcc8a4'), 2.4)
            elif u or v: c.mark(n, .8, 2.4)
    [c.tube([P + D @ np.array([x, low(x), wave(x)]), P + D @ np.array([x * 1.02, low(x) - 4.4, wave(x)])], [1.2, .8], 'creamw', new=x < -a + 4) for x in np.arange(-a + 1.5, a, 3.4)]


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.04, tip=-16); sh = 3 * p['shake'] * np.sin(p['phase'] * 25); h = lambda x, y, z=0.: g(x + sh * min(1, y / 60), y, z); G = facing(c)
    for s in (-1, 1): c.blob(h(17 * s, 5, 7), (13, 6, 13), 'bearf'); [c.mark(h(17 * s - 5 + 4 * i, 3 + u, 20), -2, 5) for i in range(4) for u in (0, .6)]
    # a coat like a bedspread: it hangs down straight, so that she is a door
    P = lambda y: 37 + 3 * np.sin(y * .03) - 7 * max(0, (y - 74) / 26) ** 2
    bare = p['bare']; c.new(); [c.blob(h(0, y, 0), (P(y) - 5 * bare, 13, 24 - .07 * y), 'bearf' if bare else 'teal', R=T, new=False) for y in np.arange(21, 90, 3)]
    if bare: [shag(c, h(0, y, 0), T, (P(y) - 6, 9, 22 - .07 * y), 'bearf', 11, 5, 5, (-2.9, -.2)) for y in (26, 46, 66)]                         # she has left without it
    else: c.tube([h(x, 11, 24 * np.sqrt(max(0, 1 - (x / 39.5) ** 2))) for x in np.linspace(-39, 39, 27)], [4.4], 'bearf')                                        # a hem of fur
    zf = lambda x, y: (24 - .07 * y) * np.sqrt(max(0, 1 - (x / (P(y) + .1)) ** 2)); bare or quilt(c, h, lambda y: -P(y) * .97, lambda y: P(y) * .97, 16, 92, zf)
    if not bare: c.tube([h(1, y, zf(1, y) + 1) for y in np.arange(16, 86, 4)], [2.2], 'bearf'); [c.blob(h(7, y, zf(7, y) + 1.4), (2.8, 2.8, 1.6), 'gold', R=T) for y in (28, 46, 64)]
    if not bare: c.hull(h(-19, 34, zf(-19, 34) + .6), slab(9, 8, 1.4, 1), 'plum', R=T); c.tube([h(-22, 41, zf(-22, 41) + 2), h(-23, 48, zf(-23, 48) + 2)], [2.6], 'creamw')                            # in the pocket is always one more tissue
    if p['rug'] > 0 and not p['spread'] and not p['fly']:                                   # the next blanket lies over her arm
        r = h(p['lb'][0] * .92, p['lb'][1] + 3, 26); blanket(c, r, T, 10, 30)
    # her head sits on the shawl, small and round, with two small ears
    D = T @ rot('z', p['tilt']); o = h(-3, 108, 7); k = lambda x, y, z=0.: o + D @ np.array([x, y, z], float)
    for s in (-1, 1): c.blob(k(15.4 * s, 16, -3), (6.4, 6.4, 3.8), 'bearf', R=D); c.blob(k(15.4 * s, 15.6, -.2), (3.6, 3.8, 2), 'plum', R=D)
    c.blob(k(0, 3, 0), (21, 18.4, 17), 'bearf', R=D); c.blob(k(0, -6, 5), (19, 11, 13), 'bearf', R=D, new=False); shag(c, k(0, -5, 4), D, (18.4, 10, 12), 'bearf', 9, 6, 6, (-3.3, .2))
    c.blob(k(0, -4.4, 15), (10.4, 8, 9), 'bearf', R=D); c.blob(k(0, .4, 23), (4.6, 3.2, 2.6), 'nose', R=D); snout(c, lambda x, y: k(x, -3.6 + y, 24), p['mouth'], 4, 1.2 if p['worry'] < .7 else -.6)
    look(c, lambda x, y: k(x, 6 + y, 16), 9, p['eyes'], (2.2, 3), worry=p['worry'], lid=.22)
    c.tube([h(x, 89 - 6 * np.cos(x * .055), 25 * np.sqrt(max(0, 1 - (x / 36) ** 2)) + 2) for x in np.linspace(-34, 34, 23)], [7.4], 'plum'); c.tube([h(-6, 84, 28), h(-11, 74, 30), h(-14, 63, 29)], [4.6, 5.4, 5], 'plum'); c.blob(h(-5, 85, 31), 4.6, 'plum')
    def arm(e, s, z):
        a = h(31 * s, 80, 4); b = g(e[0], e[1], z); m = lerp(a, b, .5) + G @ np.array([7 * s, -6, 5]); c.tube(bezier([a, m, m, b], 11), [12.4, 12, 10.4], 'bearf' if bare else 'teal'); d = b - m; d = d / (np.linalg.norm(d) + 1e-6); c.tube([b - d * 1, b + d * 1.4], [11.4], 'bearf'); c.blob(b + d * 7, (10, 9, 8.4), 'bearf', new=False); [c.tube([b + d * 14 + G @ np.array([3.4 * i, 1.4 - abs(i), 5]), b + d * 17 + G @ np.array([3.6 * i, -abs(i), 5])], [1.3, .5], 'nose') for i in (-1, 0, 1)]
        return b + d * 7
    B = arm(p['lb'], 1, 22); A = arm(p['la'], -1, 25)
    if p['spread'] > 0: m = lerp(A, B, .5) + G @ np.array([0, 6, 9]); blanket(c, m, G, np.linalg.norm((A - B) @ G[:, :2]) / 2 + 3, 62 * p['spread'], .6)
    if p['fly'] > 0:                                                     # it has left her paws and opens on the way
        x = -50 - 42 * p['fly']; blanket(c, g(x, 80 - 14 * p['fly'], 26), G @ rot('z', 22 - 34 * p['fly']), 17 + 9 * p['fly'], 32)
    if p['snowy'] > 0: cap(c, k(0, 21, 0), D, (16, 5, 12), 5) if p['snowy'] < .3 else None; [c.blob(h(30 * s, 93, 4), (13, 4.4, 11), 'snowm') for s in (-1, 1) if p['snowy'] < .3]; p['snowy'] >= .3 and flakes(c, lambda x, y, z: g(x, y + 62, z + 14), 26, 62, p['snowy'], 5, 2.6)
    if p['sleep'] >= 0: sleepy(c, k(24, 20, 6), p['sleep'])
    return f.finish(MATS, A, A, B)


def frames():
    s = lambda t: np.sin(6.283 * t); no = dict(rug=0.)
    F = acts(REST, no | dict(pos=(-4, 0, 0), lean=-6, la=(8, 66), lb=(38, 76), spread=.55, worry=.6), no | dict(pos=(9, 0, 0), lean=9, la=(-54, 62), lb=(28, 50), fly=.45, worry=.6, mouth=.6), no | dict(pos=(-2, 0, 0), lean=-5, la=(-47, 90), lb=(44, 92), spread=1., worry=.3),
             no | dict(pos=(17, 0, 0), lean=13, la=(-62, 66), lb=(6, 72), spread=1., worry=.3, mouth=.5), dict(pos=(-6, 0, 0), lean=-9, la=(-40, 64), lb=(38, 52), eyes='shut', tilt=-6, mouth=.4), (dict(la=(-24, 60), lb=(18, 60), eyes='glad', worry=0., rug=0.), dict(la=(-14, 60), lb=(8, 60), eyes='glad', worry=0., rug=0.)),
             dict(pos=(0, -9, 0), lean=0, squash=.9, tilt=8, la=(-20, 34), lb=(22, 34), eyes='shut', rug=0.), lambda t: dict(tilt=1.6 * s(t), la=(-34, 42 + 1.6 * s(t)), lb=(33, 40 + 1.2 * s(t))))
    F['snowed'] = [REST | dict(snowy=.1, eyes='shut', tilt=3), REST | dict(snowy=.12, eyes='open', tilt=-2)]
    F['shake'] = [REST | dict(snowy=u, shake=1., phase=u * .7, eyes='shut', tilt=9 * (-1) ** i, rug=0., la=(-44, 54), lb=(42, 54)) for i, u in enumerate((.32, .5, .72, .95))]
    F['kind'] = [REST | dict(worry=0., eyes='glad', la=(-24, 58), lb=(33, 40), tilt=4 * u) for u in (.4, 1.)]
    F['lean'] = [REST | dict(lean=-7, la=(-44, 52), lb=(44, 52), rug=0., tilt=6, worry=.6, eyes='shut', phase=i / 4) for i in range(2)]
    # both paws hold a door shut, or she lifts one because she feels a draught
    F['hold'] = [REST | no | dict(lean=9 + 4 * i, la=(-62, 84), lb=(-40, 60), worry=1., pos=(4 - 3 * i, 0, 0), tilt=4 * i) for i in range(2)]; F['paw'] = [REST | no | dict(la=(-40, 92), worry=1.)]; return F
