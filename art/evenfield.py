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
    F = facing(c)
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
