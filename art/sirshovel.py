"""Sir Shovel: a snow shovel in armour. Clears the road down to the sea and back every day, for guests who never come. pile, 0 to 1, is the snow
that he heaps up in front of him, and it shakes when it is about to fall on him."""
from snow import *

MATS = WINTER | {'steel': (R('24304c', '4c6890', '84a4c4', 'c0d8e8', 'f8ffff'), .7, .05)}
SIZE = W, H, OX, OY = 208, 178, 110, 12
REST = BASE | dict(handN=(22, 33, 21), handF=(20, 36, -20), aimN=52., lean=0, pile=0., shake=0., buried=0., footN=(5, 0, 10), footF=(1, 0, -10))


def heap(c, x, k, shake=0.):
    """Layer upon layer, each one a shield. Before it falls it leans back over him, a crack runs through it and the first flakes are off."""
    if k <= 0: return
    for i in range(int(np.ceil(k * 3))):
        g = min(1, k * 3 - i); s = -abs(shake) * 4.6 * i ** 1.3 + shake * 1.6; K = rot('z', 9 * i * abs(shake)); c.hull(np.array([x + s, 7 + 15 * i, 4]), crag(21 + i, (24 - 5 * i) * (.5 + .5 * g), 10 * g + 1, (25 - 5 * i) * (.5 + .5 * g), 26, .08), 'snow', R=K)
        for a in np.linspace(.2, 1.7, 6): c.mark(np.array([x + s + (22 - 5 * i) * np.cos(a), 3 + 15 * i, 4 + (23 - 5 * i) * np.sin(a)]), -1)

    if shake:
        pts = [np.array([x + 9 - 5 * abs(shake), 44, 22]), np.array([x + 3, 37, 26]), np.array([x + 10, 29, 27]), np.array([x + 2, 21, 29]), np.array([x + 8, 11, 30])]; [line(c, a, b, hexc('283c78')) for a, b in zip(pts, pts[1:])]; [line(c, a + (0, -1.2, 0), b + (0, -1.2, 0), hexc('4c6cac')) for a, b in zip(pts, pts[1:])]
        r = np.random.default_rng(int(shake * 3 + 9))
        for i in range(11): c.blob(np.array([x + r.uniform(-34, 26), r.uniform(12, 74), r.uniform(8, 30)]), r.uniform(1.2, 2.8), 'snow')


def buried(p):
    """All of it lies on him. The visor looks out, one glove with the small shovel, and a tip of brass."""
    f = Figure(p, SIZE, 1., yaw=44, pitch=9); c, T = f.c, f.T; w = .6 * np.sin(p['phase'] * 6.283)
    for i, (x, y, z, r, h) in enumerate(((0, 12, 0, 42, 20), (-9, 27, -4, 31, 18), (14, 20, 10, 23, 15), (-27, 9, 8, 21, 12), (33, 5, 14, 13, 7))): c.hull((x, y, z), crag(31 + i, r, h, r * .84, 30, .07), 'snow')
    c.hull((-12, 49, -4), slab(2, 9, 21, 2), 'steel', R=T @ rot('x', 13)); c.tube([np.array([-12, 57.4, -4]) + T @ rot('x', 13) @ np.array([0, 0, z]) for z in (-21, 0, 21)], [2], 'brass')
    B = T @ rot('y', -20) @ rot('x', 9); h = lambda *v: np.array([18, 35 + w, 16]) + B @ np.array(v, float); c.hull(h(0, 0, 0), slab(4, 8, 18, 2.4), 'steel', R=B); c.hull(h(4, 1, 0), slab(.8, 4.2, 14.6, .3), 'void', R=B)
    for s in (-1, 1): e = h(5, 1, 6.6 * s); c.blob(e, (.8, 3.8, 4.4), 'white', R=B); eye(c, e + B @ np.array([1.2, .2, 0]), 'tired', 3, 4); c.blob(h(4, 1, 16 * s), 1.8, 'brass')
    c.hull(h(0, 9.6, 0), crag(12, 7, 4.4, 17, 20, .1), 'snow', R=B); [c.tube([h(4.6, -5, z), h(5.4, -12 - 1.2 * (i % 2), z * .8)], [2.3, 1.2], 'snow') for i, z in enumerate((-7, -3.4, 0, 3.4, 7))]
    a = np.array([-24, 22, 22]); g = np.array([-31, 45 + 2 * w, 24]); c.tube([a, g], [4.4, 3.8], 'steel'); c.blob(g, 4.8, 'steel'); c.tube([g + (0, -8, 0), g + (-3, 23, 0)], [1.8], 'wood'); c.hull(g + (-4, 31, 0), slab(8, 9, 1.2, 1.6), 'steel', R=rot('z', 7) @ rot('y', 24)); c.hull(g + (-5, 40, 0), slab(7.6, 1, 1.4, .4), 'brass', R=rot('z', 7) @ rot('y', 24)); r = np.random.default_rng(3)
    for i in range(7): c.blob((r.uniform(-52, 56), 2 + 3 * r.random(), r.uniform(12, 30)), r.uniform(2, 4.4), 'snow')
    return f.finish(MATS, g, g + (0, 30, 0), g, ember=GLOW)


def draw(p):
    if p.get('buried'): return buried(p)
    f = Figure(p, SIZE, 1., yaw=44, pitch=9); c, at, T = f.c, f.at, f.T; bow = rot('z', -p['nod'] * .7)
    for s in (-1, 1):                                                                                                                   # legs in greaves
        t = f.leg(s, (0, 27, 7 * s), 13, 13, [3.6, 3.2], 'steel'); c.blob(t + (4, -1, 0), (8, 3.4, 4.6), 'steel'); c.blob(np.array([5, 13, 9 * s]) + f.o * (.6, .4, 1), (3.4, 4.2, 4), 'brass')
    far, el, _ = f.arm(-1, (0, 54, -15), 15, 15, [3.4, 3.2], 'soot'); c.tube([lerp(el, far, .15), lerp(el, far, .8)], [4.6, 4], 'steel'); c.blob(far, 4.6, 'steel')
    c.tube([at((0, 28, 0)), at((0, 74, 0))], [4.2, 4], 'wood')                                                                           # his stem, and what armour there is around it
    c.hull(at((0, 30, 0)), drum(4, 11.6, 14, 8), 'steel', R=T); [c.hull(at((9 * np.cos(a), 24.6, 10.6 * np.sin(a))), slab(1.2, 5, 3.4, .5), 'steel', R=T @ rot('y', -np.degrees(a))) for a in np.arange(9) * .698]
    c.hull(at((1, 45, 0)), slab(9, 11.5, 12.4, 4), 'steel', R=T); c.tube([at((10, 35.6, 0)), at((10.6, 55, 0))], [.9], 'brass'); c.tube([at((9.4, 36, z)) for z in (-10, 0, 10)], [1.4], 'brass')
    c.poly([at((10.6, 53, 6.6)), at((10.8, 53, -6.6)), at((11, 43.6, -5.4)), at((11.2, 40, 0)), at((11, 43.6, 5.4))], 'aqua'); [c.tube([at((11.6, 47.4, 0)), at((11.6, 47.4 + 3.6 * np.sin(a), 3.6 * np.cos(a)))], [.7], 'white', new=i == 0) for i, a in enumerate(np.arange(6) * np.pi / 3)]      # a flake for a coat of arms
    B = T @ bow @ rot('y', p['turn'] * .5 - 24); n = at((0, 60, 0)); h = lambda v: n + B @ np.array(v, float)                                      # his face is the broad blade
    Y = 23; half = 27.
    for s in (-1, 1): c.poly([h((2, 4, 0)), h((-1.5, 6, half * s)), h((-3, 2 * Y - 5, (half + 1.5) * s)), h((.5, 2 * Y - 3, 0))], 'steel', normal=B @ np.array([1, .15, .34 * s]), new=s < 0)
    for z in np.linspace(-half + 3, half - 3, 5): c.tube([h((3.4 - abs(z) * .16, 9, z)), h((1.4 - abs(z) * .16, 2 * Y - 8, z * 1.05))], [1.3], 'steel', new=True)
    c.tube([h((-3, 2 * Y - 5, half + 1.5)), h((-.6, 2 * Y - 2.6, half * .5)), h((.6, 2 * Y - 2.6, 0)), h((-.6, 2 * Y - 2.6, -half * .5)), h((-3, 2 * Y - 5, -half - 1.5))], [2], 'brass'); [c.tube([h((-1.5, 6, half * s)), h((-3, 2 * Y - 5, (half + 1.5) * s))], [1.7], 'steel') for s in (-1, 1)]; c.tube([h((-1.5, 6, half)), h((2.6, 3, 0)), h((-1.5, 6, -half))], [2.4], 'steel')
    c.poly([h((3, 7, 9)), h((3, 7, -9)), h((3.4, -4, -4)), h((3.4, -4, 4))], 'steel', normal=B @ np.array([1, -.3, 0])); c.tube([h((0, -8, 0)), h((1, 6, 0))], [5.6, 4.4], 'steel')
    v0 = 21; c.hull(h((4.4, v0, 0)), slab(1.6, 6.4, 16, 1.4), 'steel', R=B); c.hull(h((5.8, v0, 0)), slab(.5, 3.6, 13.4, .3), 'void', R=B)               # a visor, and in it two kind eyes
    for s in (-1, 1): e = h((6.6, v0, 6 * s)); c.blob(e, (.8, 3.2, 3.8), 'white', R=B); eye(c, e + B @ np.array([1.2, 0, 0]), p['eyes'], 3, 4)
    for z in (-15, 15): c.blob(h((6, v0, z)), 1.7, 'brass')
    for i, z in enumerate(np.linspace(-9, 9, 7)): c.tube([h((5, 15.6 - .11 * z * z * .2, z)), h((5.6, 7 + .06 * z * z - 1.6 * (i % 2), z * .82))], [2.3, 1.2], 'snow', new=i % 2 == 0)       # a moustache of frost
    c.hull(h((-2, 2 * Y - 1, 0)), crag(4, 7, 5, 23, 24, .1), 'snow', R=B)
    for s in (-1, 1): c.blob(at((0, 56, 15 * s)), (8, 7, 7.4), 'steel', R=T); c.tube([at((0 + 8 * np.cos(a), 52, 15 * s + 7.4 * np.sin(a))) for a in np.linspace(-1.6, 1.6, 9)], [1.1], 'brass')
    near, el, _ = f.arm(1, (0, 54, 15), 15, 15, [3.4, 3.2], 'soot'); c.tube([lerp(el, near, .15), lerp(el, near, .8)], [4.6, 4], 'steel'); c.blob(near, 4.8, 'steel')
    D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.tube([g(-16, 0, 0), g(20, 0, 0)], [1.9], 'wood'); c.tube([g(-16, 0, 0), g(-19, 3.6, 0), g(-23, 3.6, 0), g(-23, -3.6, 0), g(-19, -3.6, 0), g(-16, 0, 0)], [1.5], 'edge')       # a small one, held like a sword
    S = D @ rot('x', 40); c.hull(g(29, 0, 0), slab(9, 8.4, 1.1, 1.6), 'steel', R=S); c.hull(g(37.6, 0, 0), slab(1, 8, 1.4, .4), 'brass', R=S)
    if p['pile'] > 0 or p['glow'] > .2: c.hull(g(28, 0, 0) + S @ np.array([0, 0, 3]), crag(6, 7, 6.6, 3.4, 18, .1), 'snow', R=S)
    heap(c, 40 + f.o[0] * 0, p['pile'], p['shake'])
    if p['sleep'] >= 0: sleepy(c, h((8, 44, 10)), p['sleep'])
    return f.finish(MATS, near, g(38, 0, 0), far, ember=GLOW)


def frames():
    F = moves(REST, reach=38, top=78, low=22, step=12, jump=6, heavy=.7, down=dict(handN=(30, 14, 22), handF=(28, 14, -20), aimN=0., pos=(-4, -14, 0)))
    scoop = lambda k, a: REST | dict(pile=k, handN=(26, 22 + 8 * a, 20), aimN=-30 + 50 * a, lean=10 - 8 * a, handF=(28, 26, -14), eyes='fierce')
    F['scoop'] = [scoop(.2, 0), scoop(.4, 1), scoop(.6, 0), scoop(.8, 1), scoop(1., .5)]
    F['shaky'] = [scoop(1., .5) | dict(shake=s) for s in (.7, 1., .8)]; F['buried'] = [REST | dict(buried=1., phase=k) for k in (0., .25, .5, .75)]
    return F
