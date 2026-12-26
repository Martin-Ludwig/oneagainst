"""The Packer: an octopus with a roll of tape on every arm. She works on with six while two are talking, and she wraps
herself in brown paper too: wrap says how many of the four layers are still whole."""
from depot import *

MATS = STORE
SIZE = W, H, OX, OY = 270, 184, 136, 20
REST = BASE | dict(handN=(44, 24, 32), handF=(56, 60, -14), aimN=4., lean=0)
# where the six arms work that do not talk: hip, knee and end, then how they swing
ARMS = (((-8, 26, -14), (-34, 58, -26), (-54, 72, -22), 1.1), ((-14, 22, -4), (-46, 34, -12), (-74, 34, -8), 2.3), ((12, 20, -12), (30, 10, -30), (58, 7, -28), .4),
        ((-14, 20, 8), (-44, 14, 20), (-66, 6, 20), 3.6), ((-2, 20, 16), (-12, 9, 30), (-26, 6, 38), 4.4), ((12, 20, 12), (26, 8, 30), (44, 6, 34), 5.2))


def sheet_of(c, at, T, y0, y1, r0, r1, seed, mat='brown', squeeze=1.):
    """A layer of paper around her: creases, a seam with tape and an edge that is never quite even."""
    r = np.random.default_rng(seed); n = 11; a = np.arange(n) * 2 * np.pi / n + seed; j = r.uniform(.95, 1.07, (2, n)); e = r.uniform(-1.6, 1.6, (2, n))
    p = [[at((R0 * j[k][i] * np.cos(a[i]), y + e[k][i], R0 * j[k][i] * np.sin(a[i]) * squeeze)) for i in range(n)] for k, (y, R0) in enumerate(((y0, r0), (y1, r1)))]
    for i in range(n):
        m = (i + 1) % n; u, v = np.cos((a[i] + a[m] + (2 * np.pi if m == 0 else 0)) / 2), np.sin((a[i] + a[m] + (2 * np.pi if m == 0 else 0)) / 2); N = T @ np.array([u, .25 + .3 * (i % 2), v])
        c.poly([p[0][i], p[0][m], p[1][i]], mat, normal=N, new=i == 0); c.poly([p[1][i], p[0][m], p[1][m]], mat, normal=N + (.15, -.2, .1), new=False)


def draw(p, wrap=0):
    f = Figure(p, SIZE, 1., yaw=40, pitch=10); c, at, T = f.c, f.at, f.T; t = p['phase'] * 6.283; o = f.o; busy = p['sleep'] < 0

    def arm(pts, k, swing, r=6.2):
        """One arm with its suckers and the roll that sits on the end."""
        d = (0, 0, 0) if k is None else np.array([2.4 * np.sin(t + swing), 3 * np.sin(t * 2 + swing) * busy + (0 if pts[2][1] < 20 else 1), 0]); a, m, e = (np.array(v, float) for v in pts); e = e + d; flip = 1 if e[0] > a[0] else -1
        curl = [e, e + (5 * flip, 3, 1), e + (6 * flip, 9, 2)] if k is not None else [e]
        q = bezier([a, lerp(a, m, .8) + (0, 3, 0), m + (0, 5, 0) + np.array(d) * .5, e], 9) + curl[1:]; c.tube(q, [r, r * .9, r * .72, r * .5, r * .36, r * .3], 'octo')
        for i in range(2, len(q) - 1): u = q[i]; w = r * (1 - .075 * i) * .62; c.blob(u + (0, -w * .9, w * .75), max(w * .42, .8), 'belly')
        if k is not None:
            K = rot('y', 40 + 12 * flip) @ rot('z', 20 * swing); roll(c, e + (1.5 * flip, 3.4, 2), K, 6.8, 2.8, 6 + 3 * np.sin(t + swing) if k % 2 == 0 else 0)
        return q[-1]
    for i, (a, m, e, sw) in enumerate(ARMS[:3]): arm([at(a), o + m, o + e], i, sw)
    far = np.array(p['handF'], float) + o; arm([at((8, 30, -12)), lerp(at((8, 30, -12)), far, .5) + (0, -12, -6), far], None, 0, 5.6)
    c.blob(at((0, 24, 0)), (18, 13, 18), 'octo'); c.blob(at((10, 21, 0)), (9, 8, 12), 'belly')                             # where the arms meet
    _, F, h = f.head((2, 38, 0), -10); m = 1 + .02 * np.sin(t)
    c.blob(h((0, 8, 0)), (18, 17, 19), 'octo', R=F); c.blob(h((-7, 30, 0)), (22 * m, 25 / m, 21 * m), 'octo', R=F @ rot('z', 16), new=False); c.blob(h((-3, 19, 0)), (19, 17, 19), 'octo', R=F, new=False)
    for y, x, z, r in ((44, -2, 10, 3.6), (36, -8, 18.6, 2.8), (48, -12, 11, 2.6), (28, -18, 18, 3.2), (40, -20, 15, 2.2), (50, -4, 0, 2.6)): c.blob(h((x + 1, y, z + .6)), (r, r * .9, r * .8), 'belly', R=F)
    if wrap >= 1:                                                                                                         # from the top down: a bonnet with a bow
        sheet_of(c, lambda v: h((np.array(v, float) - (7, 0, 0))), F, 42, 58, 25, 9, 4); k = h((-9, 58, 0))
        for a in np.linspace(0, 5.4, 7): e = k + F @ np.array([8 * np.cos(a), 9, 8 * np.sin(a)]); u = F @ np.array([-3 * np.sin(a), 0, 3 * np.cos(a)]); c.poly([k + (0, -1, 0), e + u, e - u], 'brown', normal=(np.cos(a), .5, np.sin(a)))
        c.tube([k + F @ np.array([5 * np.cos(a), .5, 5 * np.sin(a)]) for a in np.linspace(0, 6.3, 11)], [1.5], 'teal')
        for s in (-1, 1): c.tube([k + (3, 1, 3), k + F @ np.array([7, 5, 7 * s + 4]), k + F @ np.array([8, -2, 10 * s + 4]), k + (3, 0, 3)], [1.5], 'teal')
    if wrap >= 2: sheet_of(c, lambda v: h((np.array(v, float) - (5, 0, 0))), F, 21, 45, 23, 25.6, 3)                       # the whole head
    if wrap >= 3:                                                                                                         # a coat, tied with string, with a label on it
        sheet_of(c, at, T, 19, 45, 29, 21.4, 2); ring(c, at((0, 33, 0)), T @ np.array([1., 0, 0]), T @ np.array([0, 0, 1.]), 26.4, 1.3, 'teal', 25)
        a = 1.0; label(c, at((27.4 * np.cos(a), 26, 27.4 * np.sin(a))), T @ rot('y', -np.degrees(a)) @ rot('z', 10), 5.4, 3.6)
    if wrap >= 4: sheet_of(c, at, T, 1, 24, 41, 28, 1)                                                                    # and a skirt down to the floor
    # apron pocket with what one needs: scissors and a pen
    if wrap < 3:
        for z in np.linspace(-12, 12, 7): c.tube([at((17.6 - abs(z) * .24, 30, z)), at((21 - abs(z) * .28, 12, z * 1.1))], [2.3, 2.7], 'plum', new=z == -12)
        b = at((21.4, 21, 4)); c.hull(b, slab(1, 4, 6, .4), 'octo', R=T @ rot('z', 10)); line(c, b + T @ np.array([1.4, 4, 6]), b + T @ np.array([1.4, 4, -6]), hexc('90ecd4'))
        for z in (1.6, 6): ring(c, b + T @ np.array([.6, 7.6, z - 3]), (0, 1, 0), T @ np.array([0, 0, 1.]), 2, .8, 'steel', 9)
        c.tube([b + (0.4, 3, 5), b + (-.6, 9.6, 5.4)], [1, .7], 'brass')
    for s in (-1, 1):                                                                                                      # eyes far apart, spectacles low on them
        e = h((14.6, 13.6, 9.6 * s)); c.blob(e, (3.6, 7.4, 6.8), 'white', R=F); eye(c, e + F @ np.array([3.6, -.4, 0]), p['eyes'], 4, 8)
        if p['eyes'] != 'shut': lo = p['eyes'] == 'fierce'; c.tube([h((18, 20 + (-2.4 if lo else 2), 5 * s)), h((16.4, 20.6 + (1.4 if lo else -1), 13.6 * s))], [1.3], 'plum')
        ring(c, h((20, 7.4, 8.4 * s)), F @ np.array([0, 1., 0]), F @ np.array([0, 0, 1.]), 5, .7, 'brass', 13); c.tube([h((19.4, 11, 13.2 * s)), h((6, 14, 19.4 * s))], [.7], 'brass')
    c.tube([h((20.2, 10, -3.6)), h((20.6, 10.6, 0)), h((20.2, 10, 3.6))], [.7], 'brass')
    c.tube([h((17.6, 1, 2)), h((22 + 3 * p['mouth'], 0, 3)), h((24 + 4 * p['mouth'], 1.4, 3.4))], [3.4, 3, 3.6], 'octo'); c.blob(h((26 + 4 * p['mouth'], 1.8, 3.6)), (1, 2.2, 2.2), 'soot', R=F)         # she sighs through this
    c.tube([h((4, 24, 20.4)), h((-9, 27, 20))], [1.2], 'brass'); c.blob(h((5, 23.8, 20.6)), 1, 'soot')                      # a pencil where others have an ear
    for i, (a, m2, e, sw) in enumerate(ARMS[3:]): arm([at(a), o + m2, o + e], i + 3, sw)
    near = np.array(p['handN'], float) + o; s0 = at((8, 28, 14)); arm([s0, lerp(s0, near, .5) + (0, -12, 8), near], None, 0, 5.8)
    D = rot('z', p['aimN']); g = lambda v: near + D @ np.array(v, float)                                                   # the great dispenser with its teeth
    c.tube([g((-4, -3, 0)), g((4, 1, 0))], [2.6], 'plum'); c.hull(g((9, 3, 0)), slab(6, 2, 4, .6), 'hoop', R=D); roll(c, g((9, 11, 0)), D, 9, 4); c.hull(g((19, 4, 0)), slab(3, 1.4, 4.4, .4), 'steel', R=D)
    for z in (-3, 0, 3): c.mark(g((22, 5, z)), hexc('ffffff'))
    tip = g((21, 4, 0)); L = 8 + 5 * abs(p['sway']); c.poly([g((16, 14, -3.4)), g((16, 14, 3.4)), g((20 + L, 9, 3.4)), g((20 + L, 9, -3.4))], 'tape')
    roll(c, far + (3, 3, 0), rot('y', 40) @ rot('z', p['aimF']), 7.4, 3, 9)
    if p['glow'] > 0:
        for i in range(8): a = i * .785 + p['glow']; q = h((40 * np.cos(a), 18 + 32 * np.sin(a), 18 * np.sin(2 * a))); c.hull(q, slab(6, .5, 5, .1), 'brown', R=rot('z', i * 50) @ rot('x', 30))
    if p['sleep'] >= 0: sleepy(c, h((4, 58, 10)), p['sleep'])
    return f.finish(MATS, g((9, 11, 0)), tip, far, ember=GLOW)


def frames(): return moves(REST, reach=50, top=84, low=20, step=8, jump=5, heavy=.6, sink=3, down=dict(handN=(48, 12, 26), handF=(46, 14, -22), aimN=-10.))
