"""What the figures of Whitecap have in common: snow in blue shade, frozen things from a beach, and warm wool."""
import numpy as np
from clock import R, disc, drum
from depot import STORE, line
from raster import bezier, crag, hexc, ik, lerp, rot, slab
from tide import BASE, Figure, eye, frames as moves, ring, sleepy

WINTER = STORE | {
    'snow':   (R('5468a0', '8ca4d0', 'c4d8f0', 'f0f8ff', 'ffffff'), .1, .06),        # its shade is blue, or it would vanish on white ground
    'post':   (R('5c3414', 'a86c1c', 'e8ac30', 'ffd860', 'fff4b4'), .4, .05),
    'carrot': (R('742c14', 'b8501c', 'f0802c', 'ffb050', 'ffe0a0'), .3, .06),
    'green':  (R('1c4430', '347848', '64b058', 'a8dc78'), .1, .06),
    'aqua':   (R('0c4454', '1c7c8c', '3cb8b8', '8ce8dc', 'e0fff8'), .3, .06),
    'sun':    (R('8c5014', 'd8982c', 'fcd050', 'fff098', 'ffffe0'), .4, .06),
    'candy':  (R('702c5c', 'b44c80', 'f088a8', 'ffc0cc', 'fff0f0'), .3, .06),
    'walnut': (R('24141c', '482838', '784434', 'b0704c', 'e4ac78'), .7, .05),
    'coat':   (R('1c1c3c', '34305c', '544c84', '7c74b0', 'b8b0dc'), .1, .05),
    'lining': (R('745c58', 'b49c84', 'e4d4b4', 'fff4dc'), .1, .08),
    'fur':    (R('503838', '88644c', 'c0986c', 'e8c898', 'fff0d0'), .1, .08),
    'seal':   (R('202c48', '3c5070', '6c86a4', 'a0b8cc', 'dcecf4'), .7, .06),
    'wood':   (R('3c2430', '744440', 'b07c58', 'dcb484', 'fce8bc'), .15, .05),
    'wool':   (R('28386c', '4860a0', '7c98d0', 'b4ccec', 'e8f4ff'), .1, .08),
    'shawl':  (R('3c1c50', '6c3c84', 'a06cb4', 'd0a0dc', 'f4d8f4'), .1, .08),
    'apron':  (R('747098', 'b4acbc', 'ece0d0', 'fffaf0'), .1, .1),
    'red':    (R('56102c', '8c1a34', 'c62c38', 'ec5240', 'ff9660'), .2, .1),
    'air':    (R('ffb060', 'ffd890', 'fff0c0', 'ffffff'), 'glow'),
}
GLOW = hexc('b8d0f0')
COAL = hexc('201830')


def cap(c, h, F, x, y, z, r, seed=3, tall=.42, mat='snow'):
    """A cap of snow that has been lying there for years."""
    c.hull(h((x, y, z)), crag(seed, r[0], r[1] * tall * 2, r[2], 22, .06), mat, R=F)


def carrot(c, a, b, r=2.4, leaves=True):
    """A carrot from its thick end a to its tip b."""
    a, b = np.array(a, float), np.array(b, float); c.tube([a, lerp(a, b, .5), b], [r, r * .78, .5], 'carrot'); d = (b - a) / np.linalg.norm(b - a)
    for t in (.25, .5): p = lerp(a, b, t); c.mark(p + c.toward(r), -1)
    if leaves: [c.tube([a, a - d * 3.4 + np.array(v), a - d * 5.6 + np.array(v) * 1.8], [1, .8, .5], 'green', new=i == 0) for i, v in enumerate(((0, 1.6, 0), (0, .2, 1.6), (0, .2, -1.6)))]


def mitten(c, at, T, k=1., mat='red'):
    q = lambda *v: np.array(at, float) + T @ (np.array(v, float) * k); c.blob(q(0, 0, 0), (1.8 * k, 3.4 * k, 2.7 * k), mat, R=T); c.blob(q(.2, .6, 2.8), (1.3 * k, 1.8 * k, 1.2 * k), mat, R=T, new=False); c.hull(q(0, -3.6, 0), slab(1.6 * k, 1 * k, 2.4 * k, .3), 'cream', R=T)
