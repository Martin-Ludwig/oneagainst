"""Giggles, who had the second half of every joke. The Straight Man is an exclamation mark, she is a question mark: a crest that bends over in front, a round body below it, and the ball she stands on is the dot."""
import numpy as np
from guffaw import *

SIZE = W, H, OX, OY = 180, 156, 84, 12
REST = BASE | dict(handN=(13, 20, 14), handF=(10, 20, -14), footN=(2, 0, 4.4), footF=(0, 0, -4.4), lean=6, mood='calm', ball=0., case=1., beak=0., wing=0.)


def draw(p):
    f = Figure(p, SIZE, 1.24, yaw=33, pitch=7); c, at = f.c, f.at; K = facing(c); A = f.T; laugh = p['mood'] == 'glad'
    if p['ball']:
        q = f.o * (1, 0, 1); f.o = f.o + (0, 17, 0); c.blob(q + (0, 8.6, 0), 8.6, 'cream')
        for a in np.arange(3) * 1.047 + .5: u, v = np.array([np.cos(a), .3, np.sin(a)]), np.array([0, 1, 0.]); u /= np.linalg.norm(u); ring(c, q + (0, 8.6, 0), u, v, 8.3, 1.1, 'mint', 33)
    foot = lambda s: np.array(p['footN' if s > 0 else 'footF'], float) + f.o
    for s in (-1, 1): q = foot(s); c.blob(q + (2, 1.2, 0), (4.6, 1.5, 2.8), 'mustard'); [c.tube([q + (2, 1.4, 0), q + (6.6, .9, d)], [1.3, .8], 'mustard', new=False) for d in (-2, 0, 2)]
    # round, light, and feathers in no order
    c.blob(at((0, 16, 0)), (11.6, 13, 12), 'plume', R=A); c.blob(at((3.6, 15, 0)), (9.6, 11.4, 9.6), 'white', R=A); r = np.random.default_rng(4)
    for i in range(16): a = 2 + i * .22; v = A @ np.array([np.cos(a) * 11, 0, np.sin(a) * 11.4]); q = at((0, 10 + 14 * r.random(), 0)) + v; c.tube([q, q + v * .18 + (0, 2 - 4 * r.random(), 0)], [1.6, .4], 'plume', new=False)
    c.tube([at((-9, 8, 0)), at((-16, 7, 0)), at((-19, 11, 0))], [4, 2.6, .8], 'plume')
    for i in range(18): a = i * .349; b = 1.2 * (i % 2); q = lambda k, y: at((k * np.cos(a), y, k * np.sin(a))); c.tube([q(10.6, 9.6), q(15.4, 7.4 + b)], [2.4, 1.4], 'mint' if i % 2 else 'cream')                # a skirt of ribbons
    ring(c, at((0, 10.4, 0)), A @ (1, 0, 0), A @ (0, 0, 1), 11.4, 1.2, 'mustard', 31)
    far, _, _ = f.arm(-1, (0, 24, -10.6), 8, 8, [2.8, 3.4, 1.4], 'plume')
    hd, F, h = f.head((2.4, 34, 0), -20); c.blob(hd, (8.4, 8, 8.2), 'plume', R=F)
    for i in range(14): a = i * .449; c.blob(at((1 + 7.4 * np.cos(a), 26.6 + .8 * (i % 2), 7.6 * np.sin(a))), (2.8, 1.5, 2.6), 'mustard' if i % 2 else 'cream', new=True)
    for s in (-1, 1):
        c.blob(h((4, .6, 3.8 * s)), (4.4, 4.8, 3.9), 'white', R=F, new=s < 0); stamp(c, h((8.4, 1, 4 * s)), ['  ##  ', ' #  # ', '#    #'] if laugh else ['#o', '##', '##', '##'], 5); c.blob(h((6, -3, 6 * s)), (1.4, 1.3, 1.5), 'jam' if False else 'bake', new=False)
    o = p['beak']; c.tube([h((7.4, -1.6 + .6 * o, 0)), h((13.4, -1 + 1.4 * o, 0))], [2.6, .8], 'mustard'); c.tube([h((7, -3 - .8 * o, 0)), h((11.8, -2.8 - 3 * o, 0))], [2., .7], 'bake')
    # the crest is the curl of the question mark
    w = 1.2 * np.sin(6.283 * p['phase']) if laugh else 0; crest = bezier([h((-3, 6, 0)), h((-14, 20, 0)), h((2, 32 + w, 0)), h((14 + w, 23, 0)), h((9 + w, 14, 0))], 25); c.tube(crest, [3.6, 3.4, 3.6, 3.2, 2.2], 'plume'); c.tube(crest[14:] - K[:, 2] * -2.6, [1.4, .9], 'mint'); c.blob(crest[-1], 2.8, 'mustard')
    near, _, _ = f.arm(1, (0, 24, 10.6), 8, 8, [2.8, 3.4, 1.4], 'plume')
    if p['case']:                                                                                                              # one small suitcase, with labels of towns that have laughed
        q = near + (0, -7, 0); c.tube([q + (-3, 4.6, 0), q + (-2, 7, 0), q + (2, 7, 0), q + (3, 4.6, 0)], [.8], 'bake'); c.hull(q, slab(7, 4.8, 2.6, .8), 'bake'); [c.hull(q + (x, 0, 0), slab(.7, 5, 2.9), 'gold') for x in (-4.6, 4.6)]; c.hull(q + (.4, .6, 2.7), slab(2, 1.4, .4), 'mint', R=rot('z', 12)); c.hull(q + (-1.6, -2, 2.7), slab(1.6, 1.1, .4), 'cream', R=rot('z', -9))
    if laugh: haha(c, hd + (0, 6, 0), p['phase'], .9, 19)
    if p['sleep'] >= 0: sleepy(c, h((4, 16, 8)), p['sleep'])
    return f.finish(FAIR, near, near, far)


def frames():
    F = moves(REST, reach=18, top=36, low=16, step=6); q = REST; F['idle'] = [r | dict(handN=q['handN'], handF=q['handF']) for r in F['idle']]
    F['answer'] = [q | dict(beak=b, handF=(16, 30 + y, -14), nod=-6, lean=8) for b, y in ((1., 1), (.3, 0))]
    F['laugh'] = [q | dict(mood='glad', beak=1., phase=i / 6, case=0., handN=(11, 19, 11), handF=(11, 19, -10), nod=-8 + 5 * np.sin(i * 1.05)) for i in range(6)]
    F['ball'] = [r | dict(ball=1., case=0., handN=(4, 27, 20), handF=(4, 27, -20)) for r in F['idle']]
    return F
