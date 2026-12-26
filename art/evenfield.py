"""What the people of Evenfield have in common: clipped green, painted wood, and everything twice."""
import numpy as np
from clock import disc, drum
from picnic import PICNIC, facing
from raster import bezier, hexc, lerp, rot, slab
from snow import R
from tide import BASE, Figure, leaf, ring, sleepy

EVEN = PICNIC | {
    'box':    (R('0c2c34', '14504c', '24785c', '50a868', 'a8dc8c'), .1, .02),       # boxwood on the side of the peacock
    'box2':   (R('10383c', '1c6458', '349474', '6cc488', 'c4f0ac'), .1, .03),
    'tea':    (R('284018', '4c6c20', '7c9c30', 'b4cc50', 'ecf49c'), .1, .04),       # and on the side of the teapot
    'tea2':   (R('34501c', '608028', '94b43c', 'cce068', 'f8fcb8'), .1, .05),
    'trunk':  (R('2c1c20', '543830', '805c40', 'b08c58', 'e0c890'), .1, .04),
    'mintp':  (R('1c4c50', '3c8480', '74bcac', 'b4e4d0', 'f0fff4'), .3, .06),       # the paint of the one neighbour
    'creamp': (R('6c5464', 'a89080', 'dcc89c', 'f8ecc4', 'fffff0'), .3, .06),       # and of the other
    'soil':   (R('20141c', '402830', '684440', '946c54', 'c8a07c'), .05, .02),
    'steel':  (R('343c58', '64708c', '9ca8bc', 'd4dce4', 'ffffff'), .9, .05),
    'blade':  (R('343c60', '5c6c90', '8c9cb8', 'bcc8d8', 'fcfeff'), .8, -.14),
    'honey':  (R('6c400c', 'a87018', 'e4ac30', 'fcdc6c', 'fffcd0'), .5, .05),
    'bloom':  (R('9c8cb4', 'd0c4dc', 'f4ecf4', 'ffffff', 'ffffff'), .1, .12),
    'lilac':  (R('483478', '7458ac', 'a88cd8', 'd4c0f4', 'f8f0ff'), .1, .08),
    'berry':  (R('0c0c20', '1c1c38', '343458', '5c6088', 'd8e0f8'), .9, .02),
    'water':  (R('3878b0', '60a8d8', 'a0dcf4', 'e4fcff', 'ffffff'), .9, .12),
}
INK, WHITE = hexc('141428'), hexc('ffffff')


def clipped(c, p, r, mat, seed=0, R=None, new=True, n=None, wild=0.):
    """Something cut from boxwood: smooth from afar, and many small leaves when one looks. wild: how far it has grown out again."""
    r = np.array([r] * 3 if np.isscalar(r) else r, float); p = np.array(p, float); Q = np.eye(3) if R is None else R; g = np.random.default_rng(seed); c.blob(p, r, mat, R=R, new=new); F = facing(c); z = F[:, 2]
    for i in range(n or int(r[0] * r[1] * .42)):
        v = g.normal(0, 1, 3); v /= np.linalg.norm(v); v = v if v @ (Q.T @ z) > 0 else -v; q = p + Q @ (v * r * .98); d = g.integers(0, 2) * 2 - 1
        c.mark(q, 1.2, 1.6); c.mark(q + F @ np.array([d, 1., 0]), .8, 1.6); c.mark(q + F @ np.array([0, -1., 0]), -1.2, 1.6)
    for i in range(int(wild * 26)):
        a = g.uniform(0, 6.283); v = F @ np.array([np.cos(a), np.sin(a), g.uniform(-.2, .5)]); q = p + Q @ ((Q.T @ v) * r * .9); s = g.uniform(3, 7) * wild; c.tube([q, q + v * s], [1.5, .7], mat, new=False); c.blob(q + v * s, 1.5, mat, new=False)


def eyes(c, h, gap, kind='open', k=1.):
    """Two berries. h(x, y) is a place on the face as one sees it."""
    F = facing(c); F = F / max(1e-6, np.linalg.norm(c.V @ c.world @ F[:, 0]))
    for s in (-1, 1):
        q = h(gap * s, 0); m = lambda x, y, t: c.mark(q + F @ np.array([x, y, 0.]), t, 9)
        if kind == 'shut': [m(x, -abs(x) * .5, INK) for x in (-2, -1, 0, 1, 2)]; continue
        if kind == 'glad': [m(x, 1 - abs(x) * .7, INK) for x in (-2, -1, 0, 1, 2)]; continue
        w = 3 if kind == 'wide' else 2
        for x in range(-w, w + 1):
            for y in range(-w, w + 1): x * x + y * y <= w * w + 1 and m(x, y, INK if kind != 'wide' or abs(x) + abs(y) < 3 else WHITE)
        m(-1, 1, WHITE); kind == 'open' and m(0, 1, WHITE)
        if kind == 'fierce': [m(x, 3 - x * s * .5, INK) for x in (-2, -1, 0, 1, 2)]


def flower(c, p, r=1.4, mat='bloom'):
    F = facing(c); c.new(); [c.blob(p + F @ np.array([r * 1.1 * np.cos(a), r * 1.1 * np.sin(a), 0]), r * .8, mat, new=False) for a in np.arange(5) * 1.257]; c.blob(p + F[:, 2] * 1.2, r * .7, 'honey')


def stand(p, size, S=1., tip=-24, base=0.):
    """A figure that shows its face. Returns the figure, its canvas, its axes and g(x, y, z): x to the right of the picture, so the heroes stand at -x."""
    f = Figure(p, size, S, yaw=26, pitch=9); c = f.c; c.V = np.diag([-1., 1, 1]) @ c.V; f.o = f.o * (-1, 1, 1); T = facing(c, p['lean'], tip + p['turn']); q = p['squash']; w = q ** -.5; U = facing(c, 0, tip + p['turn']); o = f.o
    return f, c, T, lambda x, y, z=0.: o + U @ np.array([0, base, 0.]) + T @ (np.array([x, y - base, z], float) * (w, q, w))


def mitten(c, g, p, a, bend=(0, 0, 0), r=(2.6, 2.2), arm='trunk', mat='creamp', T=None, k=1.):
    """A thin arm with a glove at the end of it: p is where the hand is, in the places of g."""
    a, b = g(*a), g(*p); m = lerp(a, b, .5) + (g(*bend) - g(0, 0, 0)); c.tube(bezier([a, m, m, b], 9), list(r), arm); c.blob(b, 4 * k, mat); F = facing(c) if T is None else T
    d = b - m; d = d / (np.linalg.norm(d) + 1e-6); c.blob(b + d * 3 * k, (3.6 * k, 3.6 * k, 2.8 * k), mat, new=False); c.tube([b, b + F @ np.array([-3.4, 2.4, 1.]) * k], [1.8 * k, 1.4 * k], mat, new=False); return b


def acts(rest, wind, slash, high, final, hurt, clap, down, sway=lambda t: {}, own={}):
    """All moves of somebody small. Every one is a dict of what differs from standing. clap: two dicts, hands open and closed."""
    s = lambda t: np.sin(6.283 * t); from raster import mix
    P = lambda **k: rest | k; I = [P(phase=i / 6, squash=1 + .02 * s(i / 6), **sway(i / 6)) for i in range(6)]; O = I[0]; go = lambda a, ks: [mix(O, P(**a), k) | {q: v for q, v in a.items() if isinstance(v, str)} for k in ks]; F = dict(idle=I)
    F['wind'] = go(wind, (.4, .8, 1)); F['slash'] = [P(**slash), P(**slash)] + go(slash, (.5, .2)); F['draw'], F['stab'] = F['wind'], F['slash']; F['raise'] = go(high, (.35, .65, .9, 1)); F['final'] = [P(**final), P(**final)] + go(final, (.6, .25)); F['gather'], F['cast'] = F['raise'], F['slash']
    F['hurt'] = go(hurt, (1, .5)); F['ovation'] = [P(**clap[i % 2]) for i in range(4)]; F['down'] = go(hurt, (.6,)) + go(down, (.6, 1, 1)); F['down'][-1] = F['down'][-1] | dict(sleep=.4); return F | {k: [P(**x) for x in v] for k, v in own.items()}
