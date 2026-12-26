"""The Lodger of Number 44: a mole in a cardigan, with a cup of tea. Has never seen a hill from outside and has therefore put them on the wall."""
from guffaw import *

MATS = FAIR | {'velvet': (R('241c38', '3c3054', '5c4c74', '84749c', 'b8a8c8'), .15, .05), 'snout': (R('a86c74', 'd89c98', 'f8c8bc', 'ffe8dc', 'fffaf4'), .3, .08), 'cardigan': (R('1c4c50', '34787c', '5caca0', '98d8c0', 'e0fce8'), .05, .06), 'paw': (R('b07c7c', 'dca8a0', 'f8d0c0', 'fff0e0', 'ffffff'), .1, .08), 'roll': (R('5c8c7c', '7cac9c', 'a8d0b8', 'd4ecd4', 'f4fff0'), .05, .06), 'tea': (R('4c2814', '743f1c', 'a0602c', 'c88844', 'f4d49c'), .7, .02)}
SIZE = W, H, OX, OY = 130, 112, 62, 12
REST = BASE | dict(handN=(16, 24, 14), handF=(13, 17, -13), footN=(3, 0, 7), footF=(1, 0, -7), lean=1, cup=1., roll=1., tail=0.)


def draw(p):
    f = Figure(p, SIZE, 1.12, yaw=32, pitch=9); c, at = f.c, f.at; K = facing(c); t = p['phase'] * 6.283
    for s in (-1, 1): foot = np.array(p['footN' if s > 0 else 'footF'], float) + f.o; c.tube([at((0, 9, 6 * s)), foot + (0, 3, 0)], [4, 3], 'velvet'); c.blob(foot + (2.6, 2, 0), (5.4, 2.2, 3.8), 'mustard'); c.blob(foot + (5.4, 3.8, 0), 1.4, 'cream')
    c.blob(at((0, 18, 0)), (12.4, 13, 12.6), 'velvet', R=f.T); c.blob(at((-.6, 18.4, 0)), (12.8, 12, 13), 'cardigan', R=f.T); c.blob(at((5, 19, 0)), (8.6, 10, 7), 'cream', R=f.T)
    for y in (11, 17, 23): c.blob(at((12.6 - .03 * (y - 18) ** 2, y, 5.6)), 1.2, 'gold')
    c.tube([at((-11, 10, -3)), at((-16, 8, -4)), at((-19, 10 + np.sin(t), -5))], [1.6, .8], 'snout')
    o, F, h = f.head((2, 38, 0), -20); c.blob(o, (11, 10.6, 10.4), 'velvet', R=F); c.tube([h((6, -1.6, 0)), h((15, -2.6, 0))], [6.6, 3.8], 'velvet', new=False); c.blob(h((18.6, -2.2, 0)), (2.7, 2.6, 3), 'snout')
    for s in (-1, 1):
        for a in (-.5, .1, .6): c.tube([h((15, -3, 2.4 * s)), h((15.6, -3 + 5 * np.sin(a), 8.4 * s))], [.35], 'cream')
        # glasses with thick lenses, and behind them two very small eyes
        q = h((8.6, 2.6, 5.4 * s)); ring(c, q, F @ np.array([-.45 * s, 0, 1.]) / 1.1, F @ np.array([0, 1., 0]), 4.4, .9, 'gold', 17); c.blob(q, (1., 3.8, 3.6), 'glass', R=F)
        if p['eyes'] == 'shut': c.dot(q + F @ np.array([2, 0, 0]), 4, 1, (28, 18, 48))
        else: c.dot(q + F @ np.array([2, 0, 0]), 2, 2, (28, 18, 48))
    c.tube([h((9.6, 3, -1.4)), h((9.6, 3, 1.4))], [.7], 'gold'); c.tube([h((12, -6.4, -2)), h((13, -7.4, 0)), h((12, -6.4, 2))], [.6], 'black')
    T = F @ rot('x', 10) @ rot('z', 8); c.hull(h((-2, 10, 0)), drum(1.8, 8.4, 16, 7.4), 'mustard', R=T); [c.blob(h((-2 + 8 * np.cos(a), 8.8, 8 * np.sin(a))), 1.5, 'cream', new=False) for a in np.arange(14) * .449]; c.blob(h((-2, 13.4, 0)), (5, 2.6, 5), 'mustard', new=False); c.blob(h((-3, 16.4, 0)), 2.4, 'cream')            # a knitted cap for the house
    hands = []
    for s in (-1, 1):
        hnd, el, d = f.arm(s, (1, 27, 11 * s), 11, 11, [3.8, 3.6, 3.2], 'cardigan', bend=(-.6, -.7, .8), cuff='mustard'); c.blob(hnd + d * 1.4, (4.4, 4.2, 3), 'paw'); [c.blob(hnd + d * 4.6 + (0, y, 0), (2, .8, 1), 'paw', new=False) for y in (-2, 0, 2)]; hands.append(hnd)
    if p['cup']: q = hands[0] + (4, 4, 1.5); c.hull(q, drum(.5, 5.4, 16), 'white'); c.hull(q + (0, 3, 0), drum(2.6, 3, 14, 3.8), 'mint'); c.hull(q + (0, 5.6, 0), drum(.2, 3, 14), 'tea'); ring(c, q + (4.2, 3.2, 0), (1, 0, 0), (0, 1, 0), 1.7, .6, 'mint', 9); [c.blob(q + (1.4 * np.sin(k * 2 + t), 9 + 3.6 * k, 0), 1.3 - .25 * k, 'steam') for k in range(3)]
    if p['roll']:                                                                               # a roll of wallpaper below the other arm, and its end shows hills
        a = hands[1] + np.array([-14, 1, -4.]); b = hands[1] + np.array([13, -4, 5.]); c.tube([a, b], [3.6], 'roll'); d = (b - a) / np.linalg.norm(b - a); c.blob(b + d * 1.4, (1.4, 2.4, 2.4), 'cream'); [c.mark(lerp(a, b, u) + K[:, 2] * 3.6 + (0, 1.6 * np.cos(u * 26), 0), hexc('3c6c60'), 4) for u in np.linspace(0, 1, 40)]
    return f.finish(MATS, hands[0], hands[0] + (4, 0, 0), hands[1])


def frames():
    s = lambda t: np.sin(6.283 * t); I = [REST | dict(phase=i / 6, squash=1 + .012 * s(i / 6), nod=2 * s(i / 6), eyes='shut' if i == 5 else 'open') for i in range(6)]
    return dict(idle=I, show=[q | dict(cup=0., handN=(23, 23, 17), nod=-8) for q in I], look=[q | dict(nod=-16, roll=0.) for q in I], proud=[q | dict(roll=0., nod=-4) for q in I])
