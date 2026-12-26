"""The Nose Dealer: a rabbit in a long coat full of carrots. Sells them honestly and suffers with every one. left says how many of the five hang in
the coat, bite is the one in its paw."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 200, 176, 104, 12
REST = BASE | dict(handN=(-14, 44, 33), handF=(37, 54, -18), aimN=30., lean=0, footN=(8, 0, 9), footF=(5, 0, -8), left=5, bite=0.)


def draw(p):
    f = Figure(p, SIZE, .98, yaw=66, pitch=9); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.283
    for s in (-1, 1): t_ = f.leg(s, (0, 12, 7 * s), 6, 6, [4, 3.6], 'fur'); c.blob(t_ + (5, -1.4, 0), (12, 3.6, 5), 'fur'); [c.mark(t_ + (16, -1, z), -1) for z in (-2, 2)]
    c.blob(at((-13, 22, 0)), (6, 6, 6), 'snow')
    far, el, _ = f.arm(-1, (0, 58, -13), 18, 17, [6, 5.6], 'coat'); c.tube([lerp(el, far, .82), lerp(el, far, .92)], [6.8], 'lining'); c.blob(far + (1, 0, 0), 4.6, 'fur')
    c.hull(at((-4, 36, 0)), drum(28, 20, 18, 13), 'coat', R=T); c.blob(at((3, 40, 0)), (12.5, 23, 13), 'fur', R=T); c.blob(at((7, 38, 0)), (9.6, 19, 9.6), 'lining', R=T)      # its own warm front between the sides of the coat
    pull = lambda s: np.array(p['handN' if s > 0 else 'handF'], float) + f.o
    for s in (-1, 1):                                                                                                 # it holds both sides open, for one has to see the goods
        hand = pull(s); edge = [at((8, 62, 8 * s)), lerp(at((8, 50, 26 * s)), hand, .45), at((8, 25, 38 * s)), at((6, 8, 34 * s))]; back_ = [at((2, 63, 8 * s)), at((2, 46, 13 * s)), at((1, 26, 15 * s)), at((0, 8, 16 * s))]
        for i in range(3):
            for m, d in (('lining', .9), ('coat', -.9)): o = T @ np.array([d, 0, 0]); c.poly([back_[i] + o, edge[i] + o, edge[i + 1] + o, back_[i + 1] + o], m, normal=T @ np.array([.95 * np.sign(d), .15, -.25 * s * np.sign(d)]), new=i == 0)
        c.tube(edge, [1.6], 'coat'); 
        for k, (z, y) in enumerate(((21, 47), (28, 33), (20, 23)) if s > 0 else ((19, 38), (29, 32))):               # a loop for each, all five where they can be counted
            a = at((7, y, z * s)); c.hull(a - (0, 4, 0), slab(.8, 3, 4, .4), 'coat', R=T)
            if (k if s > 0 else 3 + k) < p['left']: carrot(c, a + T @ np.array([3, 3, 0]), a + T @ np.array([3.4, -12, 1.5 * s]), 3.4)
    for s in (-1, 1): c.poly([at((9, 64, 3 * s)), at((3, 67, 15 * s)), at((11, 53, 14 * s))], 'coat', normal=T @ np.array([.8, .4, .5 * s]))
    c.blob(at((2, 63, 0)), (10, 5, 11), 'aqua', R=T)
    hd, F, h = f.head((5, 77, 0), 2); c.blob(h((0, 0, 0)), (12.4, 12, 12), 'fur', R=F); c.blob(h((8, -4.4, 0)), (7.4, 6.4, 8.4), 'lining', R=F)
    for s in (-1, 1): c.blob(h((9.4, -3.4, 4 * s)), (6, 4.8, 4.6), 'lining', R=F, new=False); e = h((9.6, 4, 6 * s)); c.blob(e, (2.6, 4.6, 3.8), 'white', R=F); eye(c, e + F @ np.array([2.6, -.4, 0]), 'tired' if p['eyes'] == 'open' else p['eyes'], 3, 5)
    c.blob(h((15.6, -.4, 0)), (1.8, 1.6, 2.4), 'candy'); [c.hull(h((13.6, -8.6, z)), slab(1, 2.6, 1.2, .2), 'white', R=F) for z in (-1.4, 1.4)]
    for s in (-1, 1): [line(c, h((14, -3 - y, 5 * s)), h((11, -3 - 2 * y, 15 * s)), hexc('fff4e0')) for y in (0, 1)]
    droop = -10 * p['nod'] * .05 + 4 * p['sway']
    for s, l, b in ((-1, 36, 3), (1, 34, -9)): r_ = [h((-2, 9, 5.4 * s)), h((-4 - droop, 9 + l * .55, 8 * s)), h((-7 - droop * 2 + b, 9 + l, (9 - b * .4) * s))]; c.tube(r_, [4.4, 5.6, 2.6], 'fur'); c.tube([lerp(r_[0], r_[1], .4) + F @ np.array([2.6, 0, 0]), r_[1] + F @ np.array([3.4, 0, 0]), lerp(r_[1], r_[2], .7) + F @ np.array([2, 0, 0])], [1.8, 2.8, 1.2], 'candy')
    K = F @ rot('z', 6); c.hull(h((-1, 11.4, 0)), drum(1, 15, 18), 'coat', R=K); c.hull(h((-2, 15.6, 0)), drum(3.6, 9.4, 18, 8.4), 'coat', R=K); c.hull(h((-1.6, 13.4, 0)), drum(1.2, 9.9, 18), 'aqua', R=K)       # a merchant's hat, and the price is stuck in it
    c.hull(h((8.6, 18, 5)), slab(.5, 5, 3.6, .1), 'paper', R=F @ rot('x', 12)); line(c, h((9.4, 20, 7)), h((9.4, 18.6, 3)), COAL); line(c, h((9.4, 16, 7)), h((9.4, 15, 4)), COAL)
    near, el, _ = f.arm(1, (0, 58, 13), 18, 17, [6, 5.6], 'coat'); c.tube([lerp(el, near, .82), lerp(el, near, .92)], [6.8], 'lining'); c.blob(near + (1, 0, 0), 4.8, 'fur'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); tip = g(18, 0, 0)
    if p['bite'] > 0: carrot(c, g(-4, 0, 2), g(16 - 9 * p['bite'], 0, 2), 4); [c.blob(h((18 + 3 * i, -10 - 3 * i, 3 * (-1) ** i)), 1.2, 'carrot') for i in range(3)]
    if p['sleep'] >= 0: sleepy(c, h((4, 30, 12)), p['sleep'])
    return f.finish(MATS, near, tip, far, ember=GLOW)


def frames(left=5):
    F = moves(REST | dict(left=left), reach=36, top=84, low=26, step=12, jump=14, heavy=.7, down=dict(handN=(26, 16, 24), handF=(26, 16, -22)))
    F['eat'] = [REST | dict(left=left - 1, bite=b, handN=(30, 66 + 2 * (i % 2), 14), aimN=150., eyes='shut', nod=4) for i, b in enumerate((.1, .4, .7, 1.))]
    return F
