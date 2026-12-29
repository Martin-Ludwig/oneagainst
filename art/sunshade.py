"""Sunshade: a roof on a stick with a hat of snow, and it does not know whom to protect from what."""
from snow import *

MATS = WINTER
SIZE = W, H, OX, OY = 170, 150, 86, 12
REST = BASE | dict(handN=(16, 24, 13), handF=(17, 30, -12), aimN=24., lean=2)


def draw(p):
    f = Figure(p, SIZE, 1.04, yaw=42, pitch=6); c, at, T = f.c, f.at, f.T; shut = np.clip(p['glow'], 0, 1) * .7 + (.75 if p['sleep'] >= 0 else 0); breath = .04 * np.sin(p['phase'] * 6.283)
    for s in (-1, 1): f.leg(s, (0, 14, 4 * s), 7, 7, [2, 1.9], 'wood', 'aqua', (5.4, 1.8, 3))
    far, _, _ = f.arm(-1, (0, 37, -4), 13, 12, [1.8, 1.7], 'wood'); c.blob(far, 3.2, 'lining')
    c.tube([at((0, 12, 0)), at((0, 72, 0))], [3.4, 2.8], 'wood'); [c.tube([at((0, y, 0)), at((0, y + 1.6, 0))], [4.2], 'steel') for y in (18, 34, 56)]
    K = T @ rot('y', -16); face = lambda *v: at((1.6, 45, 0)) + K @ np.array(v, float); c.blob(face(0, 0, 0), (10.4, 10.6, 10.6), 'lining', R=K)                                                        # its face sits on the pole, under the roof
    for s in (-1, 1): e = face(8.4, 1, 4.6 * s); c.blob(e, (2, 4.2, 3.4), 'white', R=K); eye(c, e + K @ np.array([2.2, -.2, 0]), p['eyes'], 3, 5); c.tube([face(10, 6.6, 1.8 * s), face(8, 5.8 + 2 * (p['eyes'] == 'open'), 7 * s)], [1], 'soot')
    c.blob(face(9.8, -5 - p['mouth'], 0), (1.2, 1 + 1.6 * p['mouth'], 1.8), 'maw')
    n = 10; top = np.array([0, 78, 0.]); R0 = 31 * (1 - .72 * shut) * (1 + breath); drop = 15 + 30 * shut                      # eight fields of cloth between ribs
    rim = [at((R0 * np.cos(a), top[1] - drop, R0 * np.sin(a))) for a in np.arange(n) * 2 * np.pi / n]; mid = [at((R0 * .62 * np.cos(a), top[1] - drop * .34, R0 * .62 * np.sin(a))) for a in np.arange(n) * 2 * np.pi / n]; tip_ = at(top)
    for i in range(n):
        j = (i + 1) % n; m = 'aqua' if i % 2 else 'cream'; a = (i + .5) * 2 * np.pi / n; nr = T @ np.array([np.cos(a), .9, np.sin(a)])
        c.poly([tip_, mid[i], mid[j]], m, normal=nr + (0, .6, 0)); c.poly([mid[i], rim[i], rim[j], mid[j]], m, normal=nr, new=False)
        fr = [lerp(rim[i], rim[j], t) for t in np.linspace(0, 1, 5)]; [c.poly([fr[k], lerp(fr[k], fr[k + 1], .5) - (0, 4.4, 0), fr[k + 1]], m, normal=nr) for k in range(4)]; c.tube([tip_, mid[i], rim[i]], [.7], 'aqua'); c.blob(rim[i], 1.3, 'sun')
    c.hull(at((0, 79, 0)), crag(7, 17 * (1 - .5 * shut), 7.4, 17 * (1 - .5 * shut), 24, .07), 'snow', R=T); c.tube([at((0, 82, 0)), at((0, 90, 0))], [1.4, 1], 'wood'); c.blob(at((0, 90, 0)), 2.4, 'sun')
    near, _, _ = f.arm(1, (0, 37, 4), 13, 12, [1.8, 1.7], 'wood'); D = rot('z', p['aimN']); g = lambda *v: near + D @ np.array(v, float); c.blob(near, 3.4, 'lining')
    c.tube([g(-7, 0, 0), g(9, 0, 0)], [1.5], 'wood'); c.hull(g(16, 0, 0), slab(7.4, 5, 1.2, 2), 'candy', R=D); c.tube([g(10, 0, 1.4), g(20, 0, 1.4)], [.8], 'candy')   # a child's sand shovel
    if p['sleep'] >= 0: sleepy(c, at((14, 58, 8)), p['sleep'])
    return f.finish(MATS, near, g(23, 0, 0), far, ember=GLOW)


def frames(): return moves(REST, reach=26, top=44, low=14, step=10, jump=9, heavy=.8) | {'wave': [REST | dict(handN=(26, 40, 16), aimN=-74. + 60 * (i % 2), mouth=.5) for i in range(4)]}   # wave: whoever leaves it in peace gets a goodbye
