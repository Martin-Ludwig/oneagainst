"""The Repossessor: a very polite man in grey with a very large sack. He says thank you before he takes something, and he means it.

hat: 1 the hat of somebody else sits on his head, a little too wide for him. bow: he bows to what he is going to take. takes: his hand is around it."""
from nest import *

W, H, OX, OY = SIZE = (220, 196, 116, 12)
MATS = NEST
REST = BASE | dict(lean=0, bow=0., la=(-24, 58), lb=(20, 98), step=0., hat=0., sack=0., spoon=0., full=1.)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=-10); st = p['step']; B = T @ rot('z', 46 * p['bow']); w0 = g(0, 54); b = lambda x, y, z=0.: w0 + B @ np.array([x, y - 54, z], float)
    # the sack on his back: whatever sticks out was somebody's favourite
    u = p['full']; sw = 3 * p['sack']; q = b(30 + sw, 86, -16); c.tube([b(12, 112, 6), b(18, 116, -4), q + B @ np.array([-3, 22, 2])], [4, 5, 7], 'sackn')
    c.new(); [c.blob(q + B @ np.array(v, float) * (.7 + .3 * u), np.array(r_, float) * (.7 + .3 * u), 'sackn', new=False) for v, r_ in (((0, 0, 0), (27, 27, 22)), ((5, -20, 2), (31, 24, 24)), ((-4, 16, 0), (17, 13, 15)), ((16, -30, 4), (19, 15, 17)))]
    c.hull(q + B @ np.array([17, 19, 2]), drum(4.4, 4, 14, 9.4), 'goldn', R=B @ rot('z', -34)); c.tube([q + B @ np.array([13, 12, 2]), q + B @ np.array([8, 2, 4])], [2], 'goldn')          # a lamp
    c.hull(q + B @ np.array([2, 34, 8]), disc(2.4, 8.4, 20), 'papern', R=facing(c) @ rot('y', 90)); [c.mark(q + B @ np.array([2, 34, 8]) + facing(c) @ np.array([x, y, 2.8]), INK, 9) for x, y in [(0, v) for v in np.arange(0, 5.4, .4)] + [(v, 0) for v in np.arange(0, 3.8, .4)]]      # a clock
    c.hull(q + B @ np.array([11, -16, 28]), slab(7.4, 7.4, 1, .6), 'flannell', R=B @ rot('z', 12)); [c.tube([q + B @ np.array([11 + 9 * s_, -16 + 9 * t_, 29]), q + B @ np.array([11 + 5 * s_, -16 + 5 * t_, 30])], [.6], 'papern') for s_ in (-1, 1) for t_ in (-1, 1)]
    for s in (-1, 1): fx = 7 * s + 14 * st * s; leg(c, g(5.4 * s, 54, 3 * s), g(fx, 5 + 4 * max(0, st * s), 5 * s), 5.6, 'flannel', (9.4, 4, 5.6), 'inkn'); c.blob(g(fx - 1, 9 + 4 * max(0, st * s), 5 * s + 1), (5.6, 3, 5.6), 'creamw')
    # a coat without a crease, long at the back
    c.tube([b(0, 50), b(-1, 70), b(-1, 90), b(0, 106)], [14.6, 13, 14.6, 11], 'flannel'); c.hull(b(3, 47), slab(15.6, 12, 11, 5), 'flannel', R=B); c.poly([b(-9, 108, 12.4), b(5, 108, 12.4), b(-3, 78, 15.4)], 'creamw', normal=(0, .1, 1)); c.tube([b(-9, 109, 11.6), b(-9, 96, 14.4), b(-3, 78, 15.4)], [2.4], 'flannell'); c.tube([b(6, 109, 11.6), b(4, 96, 14.4), b(-3, 78, 15.4)], [2.4], 'flannell')
    c.tube([b(-3, 104, 14), b(-3, 90, 16)], [2, 2.6], 'heronk'); [c.blob(b(-2, y, 15.4 - .02 * (70 - y)), 1.5, 'silvern') for y in (70, 60)]; c.hull(b(9, 92, 13), slab(4.4, 1, 1, .4), 'papern', R=B)
    # head: hair that knows where it belongs, a moustache of two strokes, and brows that are sorry
    o = b(-2, 124, 1); k = lambda x, y, z=0.: o + B @ np.array([x, y, z], float); c.tube([b(-1, 104), o], [6, 6], 'skinn'); c.blob(o, (14.6, 16.4, 14), 'skinn', R=B); c.blob(k(-1, -9, 3), (10, 8, 10), 'skinn', R=B, new=False); c.blob(k(-4, -2, 14), (3.4, 4, 4), 'skinn', R=B); [c.blob(k(15 * s, -1, -1), (2.8, 4.4, 3.4), 'skinn') for s in (-1, 1)]
    c.blob(k(2.6, 6.4, -4.6), (14.6, 11.4, 13.6), 'hairn', R=B); c.tube([k(-7, 11.6, 9), k(2, 15, 7), k(12, 10, 6)], [2.4, 3, 2.4], 'hairn', new=False); c.tube([k(-7, 11.6, 9), k(-12, 7.6, 7)], [2.4, 1.4], 'hairn', new=False)
    h = lambda x, y: k(-2 + x, 1 + y, 13.6 - .018 * x * x); look(c, h, p, 0, 0, 1.9, 5.4, 1.); [c.mark(h(s * v, -8.4 - .8 * np.sin(v * .5) + .06 * v * v + j) + c.toward(3), hexc('1c2444'), 12) for s in (-1, 1) for v in np.arange(.8, 7.4, .4) for j in (0, .7)]; lips(c, lambda x, y: h(x, y) + c.toward(2), p, 0, -11.6, 2.)
    H_ = []
    for q_, (x, y), z in ((-1, p['la'], 20), (1, p['lb'], 8)): a = b(13 * q_, 102, 4); e = b(x, y, z); ends(c, a, e, 'flannel', (6, 5, 4.2), 'creamw', 5, T @ np.array([5 * q_, -9, 5])); c.blob(lerp(e, a, .13), (5.2, 4.6, 5), 'creamw'); H_.append(e)
    if p['spoon']: s0 = H_[0] + T @ np.array([-2, 2, 5]); c.tube([s0 + T @ np.array([4, -10, 0]), s0 + T @ np.array([-3, 10, 0])], [1.4], 'silvern'); c.blob(s0 + T @ np.array([-5, 16, 0]), (4.4, 6.4, 2), 'silvern', R=T @ rot('z', 18))
    if p['hat']:
        A = B @ rot('z', 12); v = lambda x, y: k(1, 13) + A @ np.array([x, y, 0.]); c.hull(v(0, 0), drum(1.6, 24, 30), 'flannell', R=A); c.hull(v(0, 3.6), drum(2.6, 16.4, 28), 'mintc', R=A); c.hull(v(0, 11), drum(6, 16, 28, 14), 'flannell', R=A); c.blob(v(0, 16.6), (14, 2.6, 14), 'flannell', R=A, new=False)
    if p['sleep'] >= 0: sleepy(c, k(8, 30, 4), p['sleep'])
    return f.finish(MATS, H_[0], H_[0], k(0, 0, 14))


def hats(F): return {n: [q | dict(hat=1.) for q in v] for n, v in F.items()}


def frames():
    s = lambda t: np.sin(6.283 * t); F = acts(REST, dict(la=(-10, 78), lean=-6, eyes='fierce'), dict(la=(-50, 74), lean=9, pos=(-10, 0, 0), step=1., eyes='open'), dict(la=(-26, 110), lb=(24, 104), lean=-9, sack=1.5, eyes='open'), dict(la=(-44, 62), lb=(-22, 104), bow=.5, pos=(-16, 0, 0), step=1.2, eyes='shut', sack=-3.), dict(lean=-10, eyes='wide', la=(-30, 88), step=-.6), (dict(la=(-11, 78), lb=(3, 78)), dict(la=(-6, 78), lb=(-1, 78), eyes='glad')), dict(bow=.9, eyes='shut', la=(-20, 44), squash=.96), lambda t: dict(sack=.35 * s(t), bow=.02 * s(t)))
    F['bows'] = [REST | dict(bow=.5, eyes='shut', la=(-14, 78)), REST | dict(bow=.95, eyes='shut', la=(-10, 80)), REST | dict(bow=.8, eyes='open', la=(-12, 80))]
    F['takes'] = [REST | dict(la=(-52, 80), lean=8, step=.8, eyes='shut'), REST | dict(la=(-20, 84), sack=1., eyes='glad')]; F['spoons'] = [REST | dict(bow=.8, la=(-30, 34), spoon=1., eyes='open'), REST | dict(la=(-24, 86), spoon=1., eyes='glad')]
    F['suits'] = [REST | dict(hat=1., la=(-18, 118), eyes='shut'), REST | dict(hat=1., la=(-20, 122), eyes='glad')]; F['hatted'] = [q | dict(hat=1.) for q in F['idle']]; return F
