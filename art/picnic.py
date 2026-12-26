"""What the people of Checkered Hill have in common: dark ants, crumbs that are houses to them, and things from a basket."""
import numpy as np
from clock import disc, drum
from raster import bezier, crag, hexc, lerp, rot, slab
from snow import WINTER, R, ik, line
from tide import BASE, Figure, eye, frames as moves, ring, sleepy

PICNIC = WINTER | {
    'ant':    (R('141028', '30204c', '543c6c', '8c709c', 'dcc4e4'), .75, .04),
    'limb':   (R('141028', '2c2044', '503860', '806488', 'c4a8c4'), .4, .04),
    'crumb':  (R('805030', 'c08c50', 'ecc480', 'fce8b4', 'fffce4'), .05, .08),
    'crust':  (R('48241c', '7c4424', 'b0702c', 'dca04c', 'fcd88c'), .25, .05),
    'butter': (R('784420', 'b87c34', 'e8b45c', 'fcdc90', 'fff4c8'), .15, .07),
    'jam':    (R('1c0c34', '3c1c5c', '643088', '985cb8', 'e0b0f0'), .9, .06),
    'glass':  (R('4c5c7c', '849cb4', 'bcd4dc', 'e8f8f8', 'ffffff'), .9, .08),
    'mint':   (R('1c4c50', '3c8480', '78c0ac', 'bcecd0', 'f4fff0'), .2, .07),
    'wicker': (R('4c2c20', '885430', 'c08848', 'e8bc78', 'fce8b8'), .15, .05),
    'wicker2': (R('341c1c', '643c28', '986438', 'c89854', 'ecc890'), .15, .05),
    'cloth':  (R('a85c80', 'd890a4', 'f8c0c8', 'ffe0e0', 'fff8f4'), .1, .08),
    'white':  (R('8c7c98', 'c4b8c4', 'f0e8e4', 'fffcf4', 'ffffff'), .1, .1),
    'crown':  (R('8c5010', 'c88818', 'f8c030', 'fce064', 'fff4b0'), .15, .06),
    'enamel': (R('44609c', '88a8d0', 'd0e4f0', 'f8fcfc', 'ffffff'), .7, .08),
    'rim':    (R('142858', '24488c', '3c70b8', '74a8dc', 'c0e0f8'), .7, .05),
    'sugar':  (R('7480b0', 'acb8d8', 'e0e8f4', 'fcfcff', 'ffffff'), .35, .1),
    'grass':  (R('1c4c3c', '3c8048', '78b454', 'b8dc74', 'f0f8b0'), .1, .06),
    'cheese': (R('9c5c1c', 'dc9c2c', 'fccc4c', 'ffe88c', 'fffcd0'), .2, .08),
    'loaf':   (R('5c2c18', '9c5828', 'd49044', 'f4c47c', 'ffecb8'), .2, .06),
    'fallen': (R('141830', '2c3858', '4c6484', '7c9cb8', 'd4f0fc'), .8, -.03),        # the crumb of a falling star
}


def facing(c, turn=0., tip=0.):
    """Axes for something flat that shows its face: x to the right of the picture, z to the viewer."""
    n = c.toward(1); n = n / np.linalg.norm(n); y = np.array([0, 1., 0]); y -= n * (y @ n); y /= np.linalg.norm(y); return np.stack([np.cross(y, n), y, n], 1) @ rot('z', turn) @ rot('y', tip)


def leg(c, a, foot, up=7., r=(1.9, 1.5, 1.1), mat='limb'):
    """An ant leg: up to the knee, down to the ground, and a small foot."""
    a, b = np.array(a, float), np.array(foot, float); k = lerp(a, b, .48) + (0, up, 0); c.tube([a, k], r[:2], mat); c.tube([k, lerp(k, b, .8), b], [r[1], r[2], r[2]], mat, new=False); c.blob(k, r[0], 'ant', new=False); return k


def feelers(c, h, sway=0., droop=0., s=1.):
    for z in (-1, 1):
        a = h((3 * s, 5 * s, 2.4 * z * s)); k = h(((7 - sway) * s, (12.4 - 5 * droop) * s, 4.4 * z * s)); b = h(((13.6 - 2 * sway) * s, (12.6 - 11 * droop) * s, 6 * z * s)); c.tube([a, k], [1], 'limb'); c.tube([k, b], [.9, 1.3], 'limb', new=False)


def face(c, h, F, kind, s=1., mouth=0.):
    for z in (-1, 1): c.tube([h((6 * s, -3 * s, 2.6 * z * s)), h((9.4 * s, -4.6 * s, 3.2 * z * s)), h((10.4 * s, -5.6 * s - mouth, .8 * z * s))], [1.5 * s, 1.2 * s, .7], 'limb'); c.blob(h((3.6 * s, 1.4 * s, 5 * z * s)), (3.2 * s, 3.5 * s, 2.4 * s), 'white', R=F)
    for z in (-1, 1):
        p = h((5.8 * s, 1.2 * s, 6 * z * s))
        if kind == 'shut': c.blob(h((3.8 * s, 1.4 * s, 5.2 * z * s)), (3.3 * s, 3.6 * s, 2.5 * s), 'ant', R=F, new=False); [c.mark(p + facing(c) @ np.array([x, 0, 0]), hexc('d0c0d8'), 5) for x in (-1, 0, 1)]
        else:
            [c.mark(p + facing(c) @ np.array([x, y, 0]), hexc('140c20'), 5) for x in (-.5, .5) for y in (-1, 0, 1)]
            if kind == 'fierce': c.tube([h((6.6 * s, 3.6 * s, 2.6 * z * s)), h((4 * s, 6 * s, 7.4 * z * s))], [1.1], 'ant')


def crumb(c, mid, r, seed, R=None, crust=True, raisins=0):
    """A chunk of bread: soft lumps with holes in them, and crust where the loaf ended."""
    r = np.array(r, float); R = np.eye(3) if R is None else R; g = np.random.default_rng(seed); mid = np.array(mid, float); at = lambda v, k=1.: mid + R @ (np.array(v) * r * k); n = c.toward(1); n = n / np.linalg.norm(n); F = facing(c); c.hull(mid, crag(seed, *(r * .98), 40, .10), 'crumb', R=R)
    def out(): v = g.normal(0, 1, 3); v -= n * min(v @ n, 0) * 2; return v / np.linalg.norm(v)
    for i in range(16): h = 1 - 2 * (i + .5) / 16; a = i * 2.4 + seed; v = np.array([np.sqrt(1 - h * h) * np.cos(a), h, np.sqrt(1 - h * h) * np.sin(a)]); h < .62 and i % 2 and c.blob(at(v, .50), r * g.uniform(.42, .52), 'crumb', R=R, new=False)
    if crust:
        c.new()
        for i in range(12): a = i * 2.4; q = (i / 12) ** .5; c.blob(at((.80 * q * np.cos(a), .92 - .42 * q ** 2 + .05 * np.sin(3 * a), .80 * q * np.sin(a))), (r[0] * .46, r[1] * .15, r[2] * .46), 'loaf', R=R, new=False)
    for i in range(int(6 + r[0] * r[1] / 6)):                                                                              # holes: dark, and light on the lower lip
        v = out()
        if crust and v[1] > .5: continue
        w, t = (int(g.integers(1, 4)), int(g.integers(1, 3))) if r.max() > 8 else (1, 1); p = at(v, .92)
        for x in range(w):
            for y in range(t): c.mark(p + F @ np.array([x, y, 0]), hexc(('8c5828', 'b47c3c')[y == 0 and t > 1]), 12)
            c.mark(p + F @ np.array([x, -1, 0]), 1.4, 12)
    for i in range(raisins): c.blob(at(out(), .95), (2.6, 2.1, 2.3), 'jam')


def beaker(c, x=0., y=0., z=0., h=20., r=15.):
    """An enamel cup from the picnic, upside down. It has been dropped before."""
    o = np.array([x, y, z], float); A = np.arange(20) * .31416; c.hull(o + (0, h / 2, 0), [((0, 1, 0), h / 2), ((0, -1, 0), h / 2)] + [((np.cos(a), .13, np.sin(a)), r - 1.4) for a in A], 'enamel'); ring(c, o + (0, 1.2, 0), (1, 0, 0), (0, 0, 1), r + .4, 1.3, 'rim', 33); ring(c, o + (0, h - .2, 0), (1, 0, 0), (0, 0, 1), r - 3, .8, 'rim', 33); F = facing(c); side = o + F[:, 0] * (r - .6)
    c.tube(bezier([side + (0, h * .8, 0), side + F[:, 0] * 10 + (0, h * .9, 0), side + F[:, 0] * 9 + (0, h * .2, 0), side + (0, h * .26, 0)], 11), [1.5], 'rim'); n = F[:, 2]
    for a, b in ((-4, .30), (-3, .30), (-3, .35), (-2, .30), (-4, .25), (6, .8), (7, .8), (7, .75)): c.mark(o + F[:, 0] * a + (0, h * b, 0) + n * (r - 2), hexc('44548c' if b > .26 else 'b0c4dc'), 5)


# ---------------------------------------------------------------- what King Ant can lift. Every load stands on the point o, R turns it

def biscuit(c, o, R):
    """Round, with a bite in it. Its edge is crimped, and it is browner there."""
    F = R @ facing(c, 0, 0); o = np.array(o, float); g = lambda x, y, z=0.: o + F @ np.array([x, y + 18.6, z], float); bite = lambda x, y: any((x - a) ** 2 + (y - b) ** 2 < q * q for a, b, q in ((13, 13, 6.4), (18, 5, 5.2), (5, 18, 5.2)))
    for rad, half, mat in ((18.6, 2.6, 'crust'), (16.4, 3.3, 'butter')):
        c.new()
        for y in np.arange(-19, 19.2, .8):
            xs = [x for x in np.arange(-20, 20, .4) if np.hypot(x, y) < rad + .8 * np.cos(np.arctan2(y, x) * 18) and not bite(x, y)]
            if xs: runs = np.split(xs, np.nonzero(np.diff(xs) > .5)[0] + 1); [c.hull(g((q[0] + q[-1]) / 2, y), slab((q[-1] - q[0]) / 2 + .3, .5, half), mat, R=F, new=False) for q in runs]
    for a in np.arange(12) * .5236: [c.mark(g(11.4 * np.cos(a) + d, 11.4 * np.sin(a), 3.4), -2, 3) for d in (0, .9) if not bite(11.4 * np.cos(a), 11.4 * np.sin(a))]
    for a in np.arange(6) * 1.0472 + .3: [c.mark(g(5 * np.cos(a) + d, 5 * np.sin(a), 3.4), -2, 3) for d in (0, .9)]
    for x, y in ((-13, 4), (-10, -10), (2, -14), (9, -8), (-3, 9), (-14, -3)): c.mark(g(x, y, 3.4), 1, 3)
    return 37


def jar(c, o, R, spilt=False):
    """Plum jam. Somebody has put a cap of cloth on it and tied it with a string."""
    o = np.array(o, float); g = lambda x, y, z=0.: o + R @ np.array([x, y, z], float); c.hull(g(0, 14), drum(14, 13.6, 20), 'glass', R=R); c.hull(g(0, 12.8), drum(11.6, 14, 20), 'jam', R=R); c.hull(g(0, 29.6), drum(2.4, 10.4, 20), 'glass', R=R); F = R @ facing(c)
    c.hull(g(0, 35), drum(3.2, 11.8, 20, 10), 'mint', R=R); [c.blob(g(12.6 * np.cos(a), 31.4 + .8 * np.cos(4 * a), 12.6 * np.sin(a)), (2.7, 2.2, 2.7), 'mint' if i % 2 else 'white', new=False) for i, a in enumerate(np.arange(20) * .31416)]; ring(c, g(0, 32.6), R @ (1, 0, 0), R @ (0, 0, 1), 11.7, .9, 'crust', 25)
    for i in range(-10, 11, 4): [c.mark(g(*(facing(c).T[0] * i)) + (0, 0, 0) + R @ np.array([0, 38.4, 0]) + F[:, 2] * k, 1.6, 6) for k in (-8, -6, -4, -2, 0, 2, 4, 6, 8)]
    q = o + R @ np.array([0, 13.6, 0]) + F[:, 2] * 15; c.hull(q, slab(7.6, 6, .8), 'white', R=F); c.blob(q + F @ np.array([-.4, -.6, 1.2]), (3, 2.8, .7), 'jam', R=F); c.tube([q + F @ np.array([-.2, 1.6, 1.4]), q + F @ np.array([1.6, 3.8, 1.4])], [.6], 'grass')
    for y in np.arange(-11, 11, .8): c.mark(o + R @ np.array([0, 13.6 + y, 0]) - F[:, 0] * 10.6 + F[:, 2] * 8.6, hexc('d0b0f0') if y < 8 else hexc('ffffff'), 5)
    return 39


def basket(c, o, R, full=True):
    """The whole basket, with a lunch for two in it and a corner of the cloth hanging out."""
    o = np.array(o, float); g = lambda x, y, z=0.: o + R @ np.array([x, y, z], float); Z = np.linspace(0, 2 * np.pi, 41)
    c.hull(g(0, 12), [((0, 1, 0), 12), ((0, -1, 0), 12)] + [((np.cos(a), -.16, np.sin(a)), np.hypot(23 * np.cos(a), 14 * np.sin(a))) for a in np.arange(24) * .2618], 'wicker2', R=R)
    for j in range(7):
        y = 1.8 + 3.5 * j; k = 1 + .025 * j; c.new()
        for i, a in enumerate(np.arange(44) * 2 * np.pi / 44): c.blob(g(23.6 * k * np.cos(a), y, 14.6 * k * np.sin(a)), (2.0, 1.5, 1.7) if (i // 2 + j) % 2 else (1.6, 1.2, 1.1), 'wicker' if (i // 2 + j) % 2 else 'wicker2', new=False)
    c.tube([g(27.4 * np.cos(a), 25.4, 17 * np.sin(a)) for a in Z], [1.9], 'wicker'); c.tube([g(27.6 * np.cos(a), 26.8 + .5 * np.sin(12 * a), 17.2 * np.sin(a)) for a in Z], [.8], 'wicker2')
    if full:
        c.tube([g(-12, 20, -4), g(-19, 48, -6)], [4.6, 4.2, 3.4], 'loaf'); [c.tube([g(-12.6 - 1.3 * i, 28 + 5 * i, -.6 - .4 * i), g(-16.8 - 1.3 * i, 30 + 5 * i, -1 - .4 * i)], [.8], 'crumb') for i in range(4)]                              # a loaf
        c.tube([g(13, 18, -4), g(13.6, 36, -4), g(14, 41, -4), g(14.2, 50, -4)], [4.8, 4.8, 2.2, 1.9], 'mint'); c.hull(g(14.2, 50, -4), drum(2, 2.4, 10), 'crust', R=R)                                                                    # lemonade
        c.blob(g(1, 29, 2), (7.4, 6.6, 7), 'cheese'); c.blob(g(-6.4, 29, 7), 5, 'grass'); c.tube([g(-6.4, 33, 7), g(-5.4, 36, 7)], [.7], 'crust')
    K = R @ facing(c)
    for i in range(6):                                                                                                       # a corner of the cloth
        for j in range(5):
            if abs(i - 2.5) < 3.4 - j * .72: c.poly([o + R @ np.array([0, 27.6 - 4 * (j + v), 0]) + K[:, 0] * (4 * (i + u) - 10) + K[:, 2] * (24.6 + .8 * np.sin(i + u + j)) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))], 'cloth' if (i + j) % 2 else 'white', normal=K @ (.3 * np.cos((i + .5) * 1.4), .3, 1), new=i + j == 0)
    c.tube([g(25 * np.cos(a), 25 + 31 * np.sin(a), 0) for a in np.linspace(0, np.pi, 25)], [2.1], 'wicker', new=True)
    for i in range(18): a = .1 + i * .172; c.tube([g(25 * np.cos(a), 25 + 31 * np.sin(a), -2.2), g(25 * np.cos(a + .06), 25 + 31 * np.sin(a + .06), 2.2)], [.7], 'wicker2')
    return 58


LOADS = dict(biscuit=biscuit, jar=jar, basket=basket)


# ---------------------------------------------------------------- small things

def starcrumb(c, o, k=1., glow=True):
    """The crumb of a falling star: as small as a nut and as heavy as an anvil. It has the holes of bread, and there is light in them."""
    o = np.array(o, float); F = facing(c); c.hull(o, crag(12, 7.8 * k, 6.4 * k, 6.8 * k, 13, .3), 'fallen')
    for x, y, r in ((-2.6, 1.8, 1.5), (2.4, 2.8, 1.1), (1.6, -1.6, 1.7), (-3, -2.6, 1.)):
        for i in np.arange(-r, r + .1, .5):
            for j in np.arange(-r, r + .1, .5):
                if i * i + j * j <= r * r: c.mark(o + F @ np.array([(x + i) * k, (y + j) * k, 6.6 * k]), hexc('fff0a0') if i * i + j * j < r * r * .35 else hexc('f0b040'), 9)


def star(c, o, R):
    """As a load it is the smallest one, and his legs say what it weighs."""
    starcrumb(c, np.array(o, float) + (0, 6, 0)); return 13


LOADS['star'] = star
