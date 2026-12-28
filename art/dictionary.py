"""The Dictionary: a thick book on short legs with a ribbon for a tongue. It opens itself, and on its right page there is room for one large letter."""
from threeships import *

W, H, OX, OY = SIZE = (208, 164, 116, 12)
MATS = SHIPS
# open: 0 shut, 1 open. letter: what stands on the page, the game may leave it empty and write its own (see spot)
REST = BASE | dict(lean=0, open=0., tilt=0., la=(-46, 34), lb=(44, 32), lick=.4, flutter=0., letter='', hopb=0.)
GLYPH = dict(A=[(0, 0, 4, 12), (4, 12, 8, 0), (1.6, 4.4, 6.4, 4.4)], S=[(8, 10, 5, 12), (5, 12, 1, 10), (1, 10, 1.6, 7), (1.6, 7, 6.6, 5), (6.6, 5, 7.6, 2), (7.6, 2, 4, 0), (4, 0, 0, 2)], L=[(1, 12, 1, 0), (1, 0, 7, 0)], K=[(1, 0, 1, 12), (7.4, 12, 1, 5), (3, 7, 8, 0)])


def boards(c, h, D, x, y, w, t, deep, ang, hinge):
    """One half of the book: a cover and its block of pages. Returns the way to a point on the page."""
    R_ = D @ rot('y', ang); o = h(hinge, y, 0); q = lambda a, b, d=0.: o + R_ @ np.array([a, b, d], float)
    c.hull(q(x * w, 0, -deep), slab(w + 1.6, t + 2.6, 1.8, .6), 'cover', R=R_); c.hull(q(x * w, 0, -deep / 2 + 1), slab(w, t, deep / 2 + .6, .3), 'page', R=R_)
    for k in np.arange(-deep + 2.6, 1.2, 1.7): c.tube([q(x * w * 2 + .1 * x, -t, k), q(x * w * 2 + .1 * x, t, k)], [.36], 'line', new=False); [c.mark(q(a, -t - .2, k), -1.4, 3) for a in np.arange(min(0, x * w * 2), max(0, x * w * 2), .6)]
    for s in (-1, 1): c.hull(q(x * w * 2 - 1.6 * x, s * (t - .6), -deep), slab(4.4, 4.4, 2.8, 1.4), 'gold', R=R_)
    return q


def draw(p):
    f, c, T, g = stand(p, SIZE, 1.06, tip=-16); D = T @ rot('z', p['tilt']); op = p['open']; o = g(0, 46 + p['hop'] + p['hopb']); h = lambda x, y, z=0.: o + D @ np.array([x, y, z], float); t = 31; wide = 10 + 14 * op
    for s in (-1, 1): ft = f.o * (1, 0, 1) + T @ np.array([wide * s, 3, 5.]) + np.array([0, max(f.o[1] + p['hopb'] * .7, 0), 0]); c.tube([h(wide * .8 * s, -t + 3, -3), ft], [4], 'cover'); c.blob(ft + T @ np.array([-1, 0, 2.]), (7, 3.6, 6.4), 'gold', R=T)
    if op < .5:
        c.hull(h(0, 0, 0), slab(23, t, 11, .4), 'page', R=D)
        for k in np.arange(-9, 10, 2.2): c.tube([h(23.2, -t, k), h(23.2, t, k)], [.4], 'line', new=False); c.tube([h(-22, t + .1, k), h(22, t + .1, k)], [.4], 'line', new=False)
        for z in (-12, 12): c.hull(h(.6, 0, z), slab(25, t + 2.4, 2, .8), 'cover', R=D); [c.hull(h(20.4, s * (t - 2), z), slab(6, 6, 3, 2), 'gold', R=D) for s in (-1, 1)]
        for i in range(9): a = np.radians(-90 + 180 * i / 8); c.tube([h(-23 - 4 * np.cos(a), -t - 1.6, 12 * np.sin(a)), h(-23 - 4 * np.cos(a), t + 1.6, 12 * np.sin(a))], [2.6], 'cover', new=False)
        for y in (-19, 19): c.tube([h(-22.6 - 5.4 * np.cos(a), y, 13.6 * np.sin(a)) for a in np.linspace(-1.5, 1.5, 11)], [1.7], 'gold')
        c.hull(h(1, 2, 14), slab(18, 23, .7, .3), 'cover', R=D); [c.tube([h(1 + 18.4 * s, -21, 14.8), h(1 + 18.4 * s, 25, 14.8)], [.8], 'gold') for s in (-1, 1)]; [c.tube([h(-17.4, 2 + 23 * s, 14.8), h(19.4, 2 + 23 * s, 14.8)], [.8], 'gold') for s in (-1, 1)]
        c.hull(h(1, 17, 15), slab(13, 4.4, .6, .3), 'gold', R=D); [c.mark(h(x, 17 + (1 if i % 2 else -.6), 16.4), INK, 5) for i, x in enumerate(np.arange(-9, 11.5, .8)) if i % 5 != 4]                                    # its name, too small to read
        e = lambda x, y: h(1 + x, 4 + y, 15.4); m = lambda x, y: e(x, y - 11); tong = [h(1, -9, 15.4)]; fx = 0
        for s in (-1, 1): c.blob(e(8 * s, 0) - D[:, 2] * 1., (5.6, 6.4, 1.4), 'page', R=D)
        eyes(c, lambda x, y: e(x, y) + D[:, 2] * 3.4, 8, p['eyes'], 1.2)
        c.hull(h(1, -9.6, 15), slab(10, 1.6 + 1.4 * p['mouth'], .5, .4), 'ink', R=D)
    else:
        a = 16 * op; q1 = boards(c, h, D, -1, 0, 19, t - 2, 9, a, -1); q2 = boards(c, h, D, 1, 0, 19, t - 2, 9, -a, 1); c.tube([h(0, -t, -8), h(0, t, -8)], [4], 'cover')
        r = np.random.default_rng(6); write_lines(c, lambda x, y: q1(x, y, 1.7), [(24, -33, -10), (21, -33, -5)] + [(y, -33, -4 - 9 * r.random()) for y in range(-25, -7, 3)], -2); write_lines(c, lambda x, y: q2(x, y, 1.7), [(y, 5, 33 - 9 * r.random()) for y in (-25, -22, -19, -16)], -2)
        for s in (-1, 1): [c.mark(q2(19 + 14.6 * s, y, 1.7), hexc('e05060'), 4) for y in np.arange(-11.6, 25, .5)]
        for y in (-11.6, 25): [c.mark(q2(x, y, 1.7), hexc('e05060'), 4) for x in np.arange(4.4, 34, .5)]                                        # the empty place for the letter, framed with the pencil of the teacher
        if p['letter']: [c.tube([q2(9.6 + 2.3 * x0, -7.6 + 2.3 * y0, 2), q2(9.6 + 2.3 * x1, -7.6 + 2.3 * y1, 2)], [1.7], 'ink') for x0, y0, x1, y1 in GLYPH[p['letter']]]
        e = lambda x, y: q1(-18.5 + x, 9 + y, 1.6); eyes(c, lambda x, y: e(x, y) + D[:, 2] * .6, 8, p['eyes'], 1.2); c.hull(q1(-18.5, -2.4, 1.6), slab(8, 1.5 + 1.4 * p['mouth'], .5, .4), 'ink', R=D @ rot('y', a)); tong = [q1(-18.5, -2.4, 2)]
        for i in range(int(5 * p['flutter'] + .01)): b = np.radians(20 + 30 * i); u = D @ np.array([np.cos(b), 0, np.sin(b)]); P = [h(0, s * (t - 4), 0) + u * d + D @ np.array([0, 0, 2.]) for s, d in ((-1, 3), (1, 3), (1, 33), (-1, 33))]; c.poly(P, 'page', normal=tuple(D @ np.array([.5 - .22 * i, .5, .8])))
    k = p['lick']; u = lambda x, y, z: tong[0] + D @ np.array([x, y, z], float); L = bezier([u(0, 0, 0), u(-3, 0, 5), u(-5 - 4 * k, -9, 7), u(-4 - 13 * k, -11 - 2 * (1 - k), 8), u(-9 - 14 * k, -15 + 14 * k, 8)], 13); c.tube(L, [2.2, 2.6, 2.8, 2.4], 'pencil'); c.tube([L[-1], L[-1] + D @ np.array([-4, -1.5, 0.])], [1.6], 'pencil', new=False)            # the ribbon, with which it turns its pages
    w = 25 if op < .5 else 38; A = mitten(c, g, (*p['la'], 20), solve(T, f.o, h(-w, 0, 0)), (-2, -8, 4), (3, 2.6), 'cover', 'glove', T, 1.2); B = mitten(c, g, (*p['lb'], 14), solve(T, f.o, h(w, 0, 0)), (2, -8, 4), (3, 2.6), 'cover', 'glove', T, 1.2)
    if p['sleep'] >= 0: sleepy(c, h(18, 34, 4), p['sleep'])
    return f.finish(MATS, A, A, B)


def spot(p):
    """Where the middle of the letter lies, in the pixels of the picture from its feet: x to the right, y up."""
    f, c, T, g = stand(p, SIZE, 1.06, tip=-16); D = T @ rot('z', p['tilt']); o = g(0, 46 + p['hop'] + p['hopb']); x, y = c.project(o + D @ np.array([1, 0, 0.]) + D @ rot('y', -16) @ np.array([19, 6.6, 2])); return x - OX, H - y - OY


def frames():
    s = lambda t: np.sin(6.283 * t)
    F = acts(REST, dict(pos=(-6, 0, 0), tilt=-10, la=(-26, 66), eyes='fierce', lick=1.), dict(pos=(12, 0, 0), tilt=13, la=(-66, 34), eyes='fierce', mouth=1.), dict(pos=(-8, 5, 0), hopb=6, tilt=-16, la=(-38, 78), lb=(42, 76), eyes='fierce', mouth=1.), dict(pos=(17, 0, 0), tilt=27, la=(-62, 22), lb=(20, 30), eyes='fierce', mouth=1., lick=1.),
        dict(pos=(-9, 0, 0), tilt=-13, la=(-46, 56), lb=(46, 54), eyes='shut', mouth=1., lick=.9), (dict(la=(-28, 44), lb=(26, 44), eyes='glad'), dict(la=(-10, 46), lb=(8, 46), eyes='glad')), dict(tilt=-8, hopb=-6, la=(-42, 8), lb=(40, 8), eyes='shut', lick=.1), lambda t: dict(tilt=1.6 * s(t), lick=.4 + .2 * s(t)))
    op = dict(la=(-60, 40), lb=(58, 40)); F['turn'] = [REST | op | dict(open=1., flutter=1. - .25 * i, lick=1., eyes='shut', phase=i / 4) for i in range(4)]; F['open'] = [REST | op | dict(open=1., tilt=1.4 * s(i / 4), lick=.5 + .3 * s(i / 4), phase=i / 4) for i in range(4)]
    F['open_hurt'] = [REST | op | dict(open=1., pos=(-8, 0, 0), tilt=-12, eyes='shut', mouth=1., flutter=.6)] * 2; F['listen'] = [REST | op | dict(open=1., eyes='glad', lick=1., tilt=-4)] * 2; return F
