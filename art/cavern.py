"""What lives in the Singing Caves: dust that hangs in rings, crystal with flat faces, and a light edge on everything, for it is dark there."""
import numpy as np
from clock import R, disc, drum, pose, sheet
from raster import bezier, crag, hexc, lerp, mix, rot, slab
from depot import line
from snow import WINTER
from tide import BASE, Figure, eye, frames as moves, ring, sleepy

CAVE = WINTER | {
    'lip':      (R('8c78b8', 'c4b0e0', 'f0e4fc', 'ffffff', 'ffffff'), .1, .25),
    'dust':     (R('5c5490', '8c84bc', 'bcb4e0', 'e4dcf8', 'ffffff'), .05, .12),
    'dusk':     (R('443c74', '6c64a0', '948cc4', 'bcb4e0'), .05, .06),
    'veil':     (R('2c2858', '3c3870', '544c8c', '746ca8'), .05, .02),
    'throat':   (R('1c1840', '2c2458', '443474'), 0, .1),
    'deepest':  (R('0c0c28', '14143c'), 0, 0),
    'rock':     (R('2c2850', '484474', '706c9c', 'a09cc4', 'd8d4ec'), .1, .05),
    'crystal':  (R('14505c', '1c8088', '44b8b4', '94e8dc', 'f0fff8'), .8, .02),
    'crystal2': (R('1c3c64', '2c6890', '54a0bc', '9cd8e0', 'f0ffff'), .8, .02),
    'lit':      (R('30b0ac', '70e4d0', 'c0fcec', 'ffffff'), 'glow'),
    'lit2':     (R('209ca0', '54d0c4', '98f4e0', 'f4fffc'), 'glow'),
    'ringing':  (R('70e4d0', 'c0fcec', 'ffffff'), 'glow'),
}
GLOW = hexc('78d8d0')


def crystal(c, at, K, L, w, mat, n=6):
    """A prism with a point, standing along the y axis of K."""
    side = [((np.cos(a), .06, np.sin(a)), w) for a in np.arange(n) * 6.283 / n + .3]; tip = [((np.cos(a) * .80, .60, np.sin(a) * .80), w * .80 + (L * .5 - w * 1.0) * .60) for a in np.arange(n) * 6.283 / n + .3]
    c.hull(np.array(at, float) + K @ np.array([0, L * .5, 0]), [((0, -1, 0), L * .5)] + side + tip, mat, R=K)


def dust(c, at, r, mat, seed, loose=0., t=0., grains=16):
    """A ring of dust: grains of all sizes along at(angle). loose shakes them out of it."""
    g = np.random.default_rng(seed); c.new(); n = 46; a = np.linspace(0, 6.283, n, endpoint=False); k = .78 + .44 * g.random(n)
    for i in range(n): c.blob(np.array(at(a[i] + .05 * t)) + g.normal(0, .35 + loose * .5, 3), r * k[i], mat, new=False)
    for i in range(grains): c.blob(np.array(at(g.uniform(0, 6.283))) + g.normal(0, r * .8 + loose, 3), r * g.uniform(.3, .55), mat, new=False)
