"""The Wheel: a cogwheel from inside the stove. It has no face, and nobody has told the street that it is only a wheel.

turn: degrees. ropes: none to four, each is held by many small hands beyond the edge."""
from smallstuff import *

W, H, OX, OY = SIZE = (244, 200, 122, 12)
MATS = STOVE | {'ironk': (R('14182c', '2c3450', '505c7c', '8490ac', 'c4ccdc'), .7, .05), 'rustk': (R('4c2414', '8c4c24', 'c07c3c', 'e8b070'), .1, .08), 'ropek': (R('5c4428', '9c7c4c', 'd8b87c', 'fce8b8'), .1, .06)}
REST = BASE | dict(lean=0, step=0., turn=0., ropes=0, jolt=0., la=(0, 0), ra=(0, 0))


def draw(p):
    f, c, T, g = stand(p, SIZE, .86, tip=-26); o = g(0, 82 * p['squash'] + p['jolt'], 0); D = T @ rot('z', p['lean']) @ rot('z', p['turn']); q = lambda r, a, z=0.: o + D @ np.array([r * np.cos(a), r * np.sin(a) * p['squash'], z], float)
    for i in range(12): a = 6.283 * i / 12; K = D @ rot('z', np.degrees(a)); c.hull(q(71, a), slab(9.4, 9.6, 11, 2), 'ironk', R=K)
    A = np.linspace(0, 6.283, 49)
    for z in (-7, 0, 7): c.tube([q(57, a, z) for a in A], [9], 'ironk', new=z == -7)
    c.tube([q(50, a, 14) for a in A], [1.8], 'rustk')
    for i in range(5): a = 6.283 * i / 5 + .3; c.tube([q(12, a, 3), q(52, a, 3)], [7.4, 5.6], 'ironk'); c.blob(q(57, a + .3, 14), 2.6, 'rustk')
    c.hull(o, drum(13, 18, 28), 'ironk', R=D @ rot('x', 90)); c.hull(o + D @ np.array([0, 0, 13]), drum(2, 11, 26), 'goldn', R=D @ rot('x', 90)); c.hull(o + D @ np.array([0, 0, 15]), drum(2, 5, 20), 'inkn', R=D @ rot('x', 90))
    for i in range(p['ropes']): a, y = ((2.4, 30), (.5, 66), (2.9, -8), (.1, 24))[i]; b = o + T @ np.array([56 * np.cos(a), 56 * np.sin(a), 12]); s = 1 if i % 2 else -1; c.tube([b, o + T @ np.array([118 * s, y + 18, 22])], [2.4], 'ropek'); c.blob(b, 5, 'ropek')
    return f.finish(MATS, o, o, o)


def frames():
    """roll: it moves on by one tooth. held_1 to held_4: with so many ropes. There is no hurt face, it only jolts."""
    P = lambda **k: REST | k; F = dict(idle=[P(turn=2 * np.sin(6.283 * i / 6)) for i in range(6)]); r = lambda a, b, n: [P(turn=a + (b - a) * i / max(1, n - 1)) for i in range(n)]
    F['wind'] = r(0, -10, 3); F['slash'] = [P(turn=20, pos=(-20, 0, 0)), P(turn=30, pos=(-26, 0, 0)), P(turn=16, pos=(-10, 0, 0)), P(turn=4)]; F['raise'] = [P(turn=-8 * i, pos=(6 * i, 0, 0)) for i in range(4)]; F['final'] = [P(turn=50, pos=(-34, 0, 0), jolt=6.), P(turn=66, pos=(-40, 0, 0)), P(turn=40, pos=(-22, 0, 0)), P(turn=14, pos=(-6, 0, 0))]
    F['draw'], F['stab'], F['gather'], F['cast'] = F['wind'], F['slash'], F['raise'], F['slash']; F['hurt'] = [P(jolt=5., turn=-7), P(jolt=0., turn=-3)]; F['ovation'] = [P(turn=t) for t in (0, 3, 0, -3)]; F['down'] = [P(turn=-6), P(turn=2, ropes=4), P(ropes=4)]; F['roll'] = r(0, 30, 4)
    for n in range(1, 5): F[f'held_{n}'] = [P(ropes=n, turn=t) for t in (0, 1.2, 0, -1.2)]
    return F
