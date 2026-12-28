"""Shoehorn: long, bent and quite sure that everything fits somewhere. It runs up and down the sleeve and tries it out."""
from giant import *

W, H, OX, OY = SIZE = (150, 146, 75, 12)
MATS = GIANT
REST = BASE | dict(tilt=0., lean=0, big=0., la=(-24, 40), lb=(22, 36), step=0., bow=0.)


def draw(p):
    b = p['big']; f, c, T, g = stand(p, SIZE, 1.02 + .1 * b, tip=-20); q = p['squash']; h = lambda x, y, z=0.: g(x, y * q, z); G = facing(c); top = 98 + 12 * b
    for s in (-1, 1): u = p['step'] * s; k = f.o + T @ np.array([7 * s + 6 * u, 3 + 3 * max(0, u), 4]); c.tube([h(4 * s, 16), k + T @ np.array([0, 3, -2])], [2.4], 'leather'); c.blob(k, (7, 4, 9), 'leather', R=T); c.tube([k + T @ np.array([-3, 3, 5]), k + T @ np.array([3, 3, 5])], [.9], 'creamw')
    # a spoon of metal: broad and hollow below, narrow above, and it bends when it runs
    P = lambda t: h((3 + 9 * p['bow']) * np.sin(t * 3.0) - 2, 14 + (top - 14) * t, 0); w = lambda t: 17 * (1 - t) ** 1.1 + 6.4
    c.new(); [c.hull(P(t), slab(w(t), 2.6, 4.2 + 1.6 * np.sin(t * 3), 2), 'hornm', R=T, new=False) for t in np.linspace(0, 1, 100)]; [c.tube([P(t) + T @ np.array([s * w(t), 0, 1]) for t in np.linspace(0, .98, 16)], [2.1], 'gold' if b else 'hornm', new=True) for s in (-1, 1)]
    e = P(1) + T @ np.array([0, 5, 0]); c.tube([e + T @ np.array([5 * np.cos(a), 5 * np.sin(a), 0]) for a in np.linspace(0, 6.283, 17)], [2.2], 'gold'); c.tube([e + T @ np.array([0, 5, 0]), e + T @ np.array([7, 12, 0]), e + T @ np.array([13, 6, 0])], [1.3], 'teal')
    F = lambda x, y: P(.36) + T @ rot('z', p['tilt']) @ np.array([x, y, 6.6]); look(c, lambda x, y: F(x, 6 + y), 6.8, p['eyes'], (2.7, 3.6), brow=.8, worry=.3 if p['eyes'] == 'open' else 0); snout(c, lambda x, y: F(x, -3 + y), p['mouth'], 4, 1.)
    E = []
    for s, e_, z in ((1, p['lb'], 8), (-1, p['la'], 13)): a = h(9 * s, 40, 3); t = g(e_[0], e_[1], z); m = lerp(a, t, .5) + G @ np.array([5 * s, -6, 4]); c.tube(bezier([a, m, m, t], 11), [2.4, 2.], 'hornm'); c.blob(t, 4.6, 'creamw'); E.append(t)
    t = E[1]; D = G @ rot('z', 14); c.blob(t + D @ np.array([-3, 5, 2]), (8, 4.4, 5), 'plum', R=D); c.blob(t + D @ np.array([3, 9, 2]), (4, 5, 4.4), 'plum', R=D, new=False); c.tube([t + D @ np.array([0, 12, 3]), t + D @ np.array([7, 12, 3])], [1.3], 'creamw')                               # a shoe that has not fitted anybody so far
    if p['sleep'] >= 0: sleepy(c, h(16, top - 6, 4), p['sleep'])
    return f.finish(MATS, t, t, E[0])


def frames():
    s = lambda t: np.sin(6.283 * t)
    return acts(REST, dict(pos=(7, 0, 0), lean=-10, la=(-16, 74), eyes='fierce', bow=-.6), dict(pos=(-14, 0, 0), lean=15, la=(-46, 30), eyes='fierce', bow=.8, step=1.), dict(pos=(0, 3, 0), lean=-14, bow=-1.2, la=(-20, 70), lb=(24, 66), eyes='wide', mouth=.7), dict(pos=(-21, 2, 0), lean=30, bow=1.4, la=(-44, 40), lb=(-20, 56), eyes='fierce', mouth=.7),
                dict(pos=(7, 0, 0), lean=-14, bow=-1., eyes='shut'), (dict(la=(-9, 50), lb=(7, 50), eyes='glad'), dict(la=(-22, 52), lb=(20, 52), eyes='glad')), dict(lean=-9, squash=.88, bow=1.6, la=(-30, 8), lb=(26, 8), eyes='shut'), lambda t: dict(bow=.2 * s(t), tilt=2 * s(t)))
