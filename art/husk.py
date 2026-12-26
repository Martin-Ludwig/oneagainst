"""What Old Cobalt has worn: the armour of a horseshoe crab in any size. The shelf is full of it, and Riva gets a piece."""
import numpy as np
from clock import R
from raster import rot

HUSK = {'husk': (R('141c30', '283854', '44607c', '7090a0', 'b4ccc8'), .5, .05),
    'husk2': (R('2c2434', '54444c', '846c60', 'b49c7c', 'e4d4a8'), .4, .05),
    'husk3': (R('241c3c', '443864', '6c5c90', 'a090b8', 'd8d0e4'), .5, .05),
    'gaze': (R('2c5ca4', '58a0dc', 'c0f0ff'), .9, .1),
    'hollow': (R('0c1020', '141c30', '202c44'), .1, 0),
    'inner': (R('0c1020', '18243c', '2c3c5c', '486084', '7c98b0'), .05, .03)}


def husk(c, o, S, mat='husk', turn=0, dent=False, tail=True, empty=True, sting=0., tip=0., eyes='gaze'):
    """The armour of a horseshoe crab: a helmet, a smaller plate with teeth on its rim, and a long stick. empty: the slit in front is open. Returns where its parts are."""
    T = rot('y', turn) @ rot('z', tip); g = lambda x, y, z=0.: np.array(o, float) + T @ np.array([x, y, z], float) * S; n, m = 34, 9

    def rim(q): x, z = np.cos(q), np.sin(q); return (21 * x if x > 0 else 13 * x - 9 * abs(z) ** 3, 21 * z * (1 - .06 * max(-x, 0)))       # round in front, two horns behind
    P = [[(lambda a, b, y: g(a, y, b))(rim(q)[0] * np.cos(e) - 1.5 * np.sin(e), rim(q)[1] * np.cos(e), 2 + 21 * np.sin(e)) for q in np.linspace(-np.pi, np.pi, n + 1)] for e in np.linspace(0, np.pi / 2, m + 1)]; c.new()
    for i in range(m):
        for k in range(n): a, b, d, e = P[i][k], P[i][k + 1], P[i + 1][k + 1], P[i + 1][k]; N = T @ ((T.T @ ((a + b + d + e) / 4 - g(-1, 1))) * (1, .8, 1)); N = N / np.linalg.norm(N); c.poly([a, b, d], mat, normal=N, new=False); c.poly([a, d, e], mat, normal=N, new=False)
    q = np.linspace(-2.9, 2.9, 27); c.tube([g(rim(a)[0], 1.8, rim(a)[1]) for a in q], [1.7 * S], mat)                         # the thick rim
    c.tube([g(16, 13), g(4, 23.4), g(-9, 19)], [.9 * S, 1.5 * S, 1.1 * S], mat); [c.tube([g(13, 11.6, 9.4 * s), g(2, 18.4, 11.8 * s), g(-10, 13, 12.6 * s)], [.8 * S, 1.5 * S, .9 * S], mat) for s in (-1, 1)]      # three ridges
    for s in (-1, 1): c.blob(g(4, 16.6, 14.4 * s), 2.2 * S, 'hollow' if empty else eyes)
    hinge = [g(-11, 14 * np.sqrt(max(0, 1 - (z / 14.4) ** 2)) + 1, z) for z in np.linspace(-14, 14, 13)]; c.tube(hinge, [1.6 * S], 'hollow')
    c.new(); R0 = [(-11, 14.4, 13), (-17, 14.8, 12), (-24, 11.6, 9), (-31, 6.4, 5)]
    for (x0, w0, h0), (x1, w1, h1) in zip(R0, R0[1:]):
        for z0, z1 in zip(np.linspace(-1, 1, 9), np.linspace(-1, 1, 9)[1:]):
            f = lambda x, w, h, z: g(x, 1.4 + h * np.sqrt(max(0, 1 - z * z)), w * z); a, b, d, e = f(x0, w0, h0, z0), f(x0, w0, h0, z1), f(x1, w1, h1, z1), f(x1, w1, h1, z0); N = T @ np.array([-.25, 1., (z0 + z1) * .8]); N /= np.linalg.norm(N); c.poly([a, b, d], mat, normal=N, new=False); c.poly([a, d, e], mat, normal=N, new=False)
    for x, w, h in R0[1:]: c.tube([g(x, 1.6 + h * np.sqrt(max(0, 1 - z * z)), w * z) for z in np.linspace(-1, 1, 11)], [.9 * S], mat)
    for i in range(5): t = i / 4; [c.tube([g(-15 - 4 * i, 2.4, (14.6 - 7.4 * t) * s), g(-20 - 4.2 * i, 1.8, (19.6 - 8 * t) * s)], [1.3 * S, .4 * S], mat) for s in (-1, 1)]
    if tail: c.tube([g(-31, 4), g(-46, 6 + 10 * sting), g(-68, 3 + 34 * sting)], [2.1 * S, 1.5 * S, .5 * S], mat)
    if empty: c.tube([g(20.4 * np.cos(a), 3.6, 19.6 * np.sin(a)) for a in np.linspace(-.9, .9, 11)], [1.5 * S], 'hollow')       # it has split in front: this is where one walks out
    r = np.random.default_rng(5); [(lambda a, e, q: (c.blob(g(20.6 * np.cos(a) * np.cos(e) * (1 if np.cos(a) > 0 else .66), 2 + 21 * np.sin(e), 21 * np.sin(a) * np.cos(e)), q * S, mat, new=False), c.dot(g(21.6 * np.cos(a) * np.cos(e) * (1 if np.cos(a) > 0 else .66), 2 + 22.2 * np.sin(e), 22 * np.sin(a) * np.cos(e)), 1, 1, (28, 36, 60))))(r.uniform(.2, 2.8) * (1 if i % 2 else -1), r.uniform(.12, .5), r.uniform(1.1, 1.9)) for i in range(12)]          # somebody small has settled on it
    for w in (.42, .72): c.tube([g(rim(a)[0] * np.cos(w) - 1.5 * np.sin(w), 2 + 21.5 * np.sin(w), rim(a)[1] * np.cos(w) * 1.02) for a in np.linspace(-1.7, 1.7, 25)], [.5 * S], mat, new=False)        # a ring for every year
    if dent: [c.blob(g(3 + dx, 21.6 - dy, 6 + dz), (r * S, 1.4 * S, r * .8 * S), 'hollow') for dx, dy, dz, r in ((0, 0, 0, 4.2),)]; c.tube([g(7, 21.6, 1), g(11, 18, 5), g(9, 17, 10)], [.7 * S], 'hollow')
    return g


def inside(c, g, S, mat='inner'):
    """The view into it from below: a bowl with ribs, and nobody there."""
    n, m = 30, 7; P = [[g(.93 * (21 * np.cos(q) if np.cos(q) > 0 else 13 * np.cos(q)) * np.cos(e) - 1.5 * np.sin(e), 1.8 + 18.6 * np.sin(e), .93 * 21 * np.sin(q) * np.cos(e)) for q in np.linspace(-np.pi, np.pi, n + 1)] for e in np.linspace(0, np.pi / 2, m + 1)]; mid = g(0, -4); c.new()
    for i in range(m):
        for k in range(n): a, b, d, e = P[i][k], P[i][k + 1], P[i + 1][k + 1], P[i + 1][k]; N = mid - (a + b + d + e) / 4; N = N / np.linalg.norm(N); c.poly([a, b, d], mat, normal=N, new=False); c.poly([a, d, e], mat, normal=N, new=False)
    for x in (-7, 0, 7, 13): w = 19 * np.sqrt(max(0, 1 - (x / 21) ** 2)); c.tube([g(x, 1.8 + 16.4 * np.sqrt(max(0, 1 - (z / w) ** 2 * .98 - (x / 24) ** 2 * .5)), z) for z in np.linspace(-w * .96, w * .96, 13)], [.8 * S], mat)
