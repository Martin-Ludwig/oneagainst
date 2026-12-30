"""Old Captain: lives in the crow's nest with a beard of cloud, a harpoon and a folding chair. He listens to a sea that is gone."""
import numpy as np
from sparkfly import bolt
from tide import BASE, SEA, Figure, bezier, disc, drum, eye, frames as moves, lerp, ring, rot, sleepy

MATS = SEA | {'coat': SEA['navy']}
SIZE = W, H, OX, OY = 226, 172, 124, 14
REST = BASE | dict(handN=(23, 34, 19), handF=(26, 44, -16), footN=(9, 0, 11), footF=(-4, 0, -10), aimN=72., lean=4)


def draw(p):
    f = Figure(p, SIZE, 1.06); c, at = f.c, f.at; t = p['phase'] * 6.283
    young = p.get('young')                                   # years before: no beard, no harpoon, and tired already
    for i in (0, 1) if not young else ():                    # the folded chair on his back
        for z in (-8, 8): c.tube([at((-17 - 2 * i, 24, z)), at((-15 - 2 * i, 66 - 6 * i, z * (1 if i else -1)))], [1.7], 'wood')
    for y in (32, 46, 60) if not young else (): c.tube([at((-17, y, -9)), at((-17, y, 9))], [2.4], 'red')
    for s in (-1, 1): f.leg(s, (0, 24, 7 * s), 12.5, 12.5, [7, 6], 'dark', 'black', (8.4, 3.6, 5))
    far, el, d = f.arm(-1, (1, 57, -15), 17, 17, [7, 6, 6.4], 'coat', cuff='gold'); c.blob(far, 4.6, 'skin')
    # a long coat that the wind pulls at
    for i in range(9):
        a = i * .785; b = np.array([14 * np.cos(a) - (9 * p['sway'] + 5) * (np.cos(a) < .2), 13 + 2 * np.sin(i + t), 16 * np.sin(a)]); c.tube([at((9 * np.cos(a), 38, 11 * np.sin(a))), at(b)], [8, 5.6], 'coat', new=i % 2 == 0)
    c.tube([at((0, 28, 0)), at((0, 44, 0)), at((1, 57, 0))], [13.5, 14.5, 13.5], 'coat')
    for z in (-6, 6):
        for y in (32, 40): c.blob(at((14.4, y, z)), 1.7, 'gold')
    c.hull(at((0, 28, 0)), drum(1.9, 15, 16), 'wood', R=f.T); c.blob(at((14.6, 28, 0)), 2.6, 'gold')
    for s in (-1, 1): c.hull(at((1, 64, 15 * s)), drum(1.4, 6.4, 12), 'gold', R=f.T @ rot('x', 18 * s))
    _, F, h = f.head((5, 77, 0)); c.blob(h((0, 0, 0)), (10.8, 11, 11), 'skin', R=F)
    for s in (-1, 1):
        eye(c, h((9.8, 1.8, 4.6 * s)), p['eyes'], 3, 5); c.tube([h((10.4, 6.4 - (2 if p['eyes'] == 'fierce' else 0), 1.8 * s)), h((8.4, 6.6, 8 * s))], [2], 'wood' if young else 'cloud')
    c.blob(h((11.6, -1.4, 0)), (2.8, 2.6, 2.8), 'coral', R=F)
    # the beard: weather of its own, and before a storm it glows
    lit = p['glow'] > .25
    for i, (x, y, z, r) in enumerate(() if young else ((8, -6, 0, 6), (7, -7, 6.4, 5.6), (7, -7, -6.4, 5.6), (2, -4, 10, 5), (2, -4, -10, 5), (10, -14, 3, 6.4), (10, -14, -4, 6.4), (6, -15, 9, 5.4), (6, -15, -9, 5.4), (12, -22, 0, 6), (9, -23, 6, 5), (10, -29, 1, 4.6), (9, -34, -1, 3))):
        k = max(-y - 8, 0) / 26; c.blob(h((x - 6 * p['sway'] * k, y + .8 * np.sin(t + i), z)), r, 'spark' if lit and i % 3 == 0 else 'cloud', new=i % 2 == 0)
    if young: c.tube([h((10.6, -5.4, -4)), h((11.4, -6.6, 0)), h((10.6, -5.4, 4))], [1], 'dark')
    else: c.tube([h((12.4, -5, 0)), h((11.4, -4.6, 5)), h((8, -2.4, 10))], [2.8, 2.6, 1.2], 'cloud'); c.tube([h((12.4, -5, 0)), h((11.4, -4.6, -5)), h((8, -2.4, -10))], [2.8, 2.6, 1.2], 'cloud')
    K = F @ rot('z', 6 + 5 * p['loose'] * .4); k = lambda v: h((-1, 8.4, 0)) + K @ np.array(v, float)
    if p.get('bare'):                                        # the hat lies on his knees
        for a in range(7): c.blob(h((-3 + 3 * np.cos(a * .9), 6, 8 * np.sin(a * .9))), (5.6, 5.4, 5), 'wood', new=a % 3 == 0)
    else:
        c.hull(k((0, 0, 0)), drum(2, 11.6, 18), 'gold', R=K); c.hull(k((0, 6, 0)), drum(4, 11.8, 18, 14.6), 'white', R=K); c.hull(k((0, 10.6, 0)), drum(.9, 14.8, 18), 'white', R=K); c.tube([k((9, -2, -7)), k((15, -3.4, 0)), k((9, -2, 7))], [2], 'black'); c.hull(k((13.6, 5.4, 0)), disc(1, 3, 8), 'gold', R=K)
    hand, el, d = f.arm(1, (1, 57, 15), 17, 17, [7, 6, 6.4], 'coat', cuff='gold'); c.blob(hand, 4.8, 'skin'); D = rot('z', p['aimN']); g = lambda v: hand + D @ np.array(v, float)
    if young: return f.finish(MATS, hand, g((9, 0, 0)), h((8, 0, 0)))
    c.tube([g((-28, 0, 0)), g((34, 0, 0))], [1.9], 'wood'); c.tube([g((34, 0, 0)), g((46, 0, 0))], [2.4, .6], 'steel'); tip = g((46, 0, 0))    # the harpoon
    for s in (-1, 1): c.tube([g((43, 0, 0)), g((36, 4.6 * s, 0))], [1.4, .6], 'steel')
    c.tube(bezier([g((30, 0, 0)), g((14, -9 - 3 * p['sway'], 3)), g((0, -4, 3)), g((-12, -10, 3))], 13), [.9], 'cream')
    if p['glow'] > 0:
        for i in range(3): a = 1.2 * i + p['glow']; bolt(c, tip, tip + np.array([24 * np.cos(a), 20 * np.sin(a), 4 * i - 4]) * p['glow'], i + int(9 * p['glow']), 1.4)
    if p['sleep'] >= 0: sleepy(c, h((8, 24, 10)), p['sleep'])
    return f.finish(MATS, hand, tip, far)


def frames(): return moves(REST, reach=32, top=76, low=18, step=12, jump=7, heavy=.85, down=dict(aimN=-6.))


def younger():
    """Years before the crow's nest: without a beard and without a harpoon."""
    s = lambda t: np.sin(6.283 * t); q = lambda **k: REST | dict(young=True, lean=2, handN=(12, 26, 16), handF=(4, 26, -17)) | k
    return dict(tired=[q(nod=-5, sway=.1 * s(t), eyes='open' if i % 4 else 'shut') for i, t in enumerate(np.arange(8) / 8)], looks=[q(nod=-16, handN=(22, 40, 8))], claps=[q(handN=(24, 50, 7), handF=(23, 50, -2), nod=-10, mouth=.5)], points=[q(handN=(31, 62, 12), mouth=.5)], sits=[q(squash=.9, nod=-10)])
