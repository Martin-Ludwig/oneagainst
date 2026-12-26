"""What the figures of the Depot have in common: pale crates, brown paper, tape and string, and labels in fine lettering."""
import numpy as np
from clock import R, disc, drum
from paper import DESK, feather
from raster import bezier, hexc, ik, lerp, rot, slab
from tide import BASE, Figure, eye, frames as moves, ring, sleepy

STORE = DESK | {
    'crate':  (R('50383c', '8c6450', 'c49468', 'ecc88c', 'fff0c0'), .1, .06),
    'edge':   (R('3c2830', '6c483c', 'a07048', 'd0a064', 'f8dc9c'), .1, .04),
    'brown':  (R('4c2c28', '845038', 'bc8048', 'e4b46c', 'fce4a4'), .15, .05),
    'tape':   (R('6c4818', 'b0802c', 'e8bc50', 'ffe890', 'fffcd8'), .8, .08),
    'core':   (R('4c3c3c', '84705c', 'bca47c', 'e4d0a4'), .1, .05),
    'octo':   (R('3c1c50', '6c3480', 'a458b0', 'dc8cd4', 'ffc8f0'), .35, .05),
    'belly':  (R('8c4c80', 'd088b0', 'f8bcd0', 'ffe4e8', 'ffffff'), .15, .08),
    'wool':   (R('747098', 'acacc8', 'dcdce8', 'fcfcfc', 'ffffff'), .05, .12),
    'soot':   (R('181420', '2c2834', '4c4450', '786c74', 'b0a4a4'), .1, .06),
    'void':   (R('14101c', '1c1626', '261e32'), 0, 0),
    'hide':   (R('34202c', '643c40', '98604c', 'c89068', 'f0c89c'), .2, .05),
    'tusk':   (R('8c7c70', 'd4c4a0', 'f8f0d0', 'ffffff'), .4, .1),
    'maw':    (R('6c1c54', '9c2c6c', 'c44c84'), .3),
    'bung':   (R('6c2c1c', 'b85c28', 'ec9840', 'ffd088'), .16, .1),                                         # corks one must see at once
    'cork':   (R('5c3c30', '946444', 'cc9860', 'ecc890'), .1, .06),
    'stave':  (R('2c1824', '583038', '8c5040', 'bc7c50', 'ecb87c'), .25, .04),
    'hoop':   (R('20243c', '3c4860', '687c94', 'a0b8c4', 'e4f4f4'), .6, .04),
    'wave':   (R('0c4c78', '1c84ac', '48bcd0', '98ecec', 'f0ffff'), .8, .1),
    'shelf':  (R('1c2440', '38466c', '6078a0', '98b4cc', 'd8ecf4'), .15, .05),
    'dim':    (R('161a30', '2a3254', '465478', '7088a8'), .1, .03),
    'plum':   (R('30203c', '543860', '805888', 'b088ac', 'e0c0d0'), .1, .05),
    'dorm':   (R('5c3830', '9c6444', 'd49c60', 'f4cc8c', 'fff0c4'), .1, .08),
    'gown':   (R('5c74a0', '94b0cc', 'c8dce8', 'f4fafa', 'ffffff'), .1, .1),
    'teal':   (R('0c4450', '18747c', '34b0a8', '90ecd4'), .2, .1),
    'heat':   (R('f06820', 'ffa838', 'ffe070', 'fffcd0'), 'glow'),
    'tone':   (R('3c8ce0', '78c8f8', 'c8f4ff', 'ffffff'), 'glow'),
    'mirth':  (R('e85898', 'ff98b8', 'ffd8a8', 'fff8d8'), 'glow'),
}
GLOW = hexc('a8b8d0')    # the light under the ceiling, which nobody has ever seen
INK, RED, PEN = hexc('1c1230'), hexc('b84048'), hexc('54607c')


def box(c, at, T, x, y, z, mat, cut=.8): c.hull(at, slab(x, y, z, cut), mat, R=T)


def line(c, a, b, tone, n=None):
    """One pixel wide, hidden by what stands in front of it."""
    a, b = np.array(a, float), np.array(b, float); n = n or int(np.linalg.norm(b - a) * 1.4) + 2
    for t in np.linspace(0, 1, n): c.mark(lerp(a, b, t), tone)


def label(c, at, T, w=5, h=3.4, rows=2):
    """A label that faces along x of T: whose it was, in fine lettering that is too small to read."""
    c.hull(at, slab(.5, h, w, .1), 'paper', R=T); f = lambda v: np.array(at, float) + T @ np.array(v, float)
    for i in range(rows):
        y = h * (.45 - .8 * i); l = w * (.7 if i == 0 else .45); line(c, f((.8, y, l)), f((.8, y, -l)), PEN if i == 0 else RED)


def tag(c, at, T, k=1., mat='paper'):
    """A paper tag on a string, hangs down from a point."""
    f = lambda v: np.array(at, float) + T @ (np.array(v, float) * k); c.tube([f((0, 0, 0)), f((.6, -3, .4))], [.5], 'soot')
    c.poly([f((1, -3, -1)), f((1, -3, 1.6)), f((1, -5, 3)), f((1, -12, 3)), f((1, -12, -2.4)), f((1, -5, -2.4))], mat); line(c, f((1.4, -7, 2)), f((1.4, -7, -1.6)), PEN); line(c, f((1.4, -9.4, 1)), f((1.4, -9.4, -1.6)), PEN)


def roll(c, at, T, r=7., wide=3., loose=0.):
    """A roll of tape seen from the side; loose is how long the free end is."""
    at = np.array(at, float); f = lambda v: at + T @ np.array(v, float)
    c.tube([f((r * .74 * np.cos(a), r * .74 * np.sin(a), 0)) for a in np.linspace(0, 6.283, 19)], [r * .32], 'tape', step=.8)
    c.tube([f((r * .42 * np.cos(a), r * .42 * np.sin(a), wide * .5)) for a in np.linspace(0, 6.283, 13)], [1.1], 'core')
    if loose > 0: a, b = f((r * .9, 0, 0)), f((r * .9 + loose * .4, -loose, 0)); e = T @ np.array([0, 0, wide]); c.poly([a + e, b + e, b - e, a - e], 'tape')


def opener(c, hand, deg, L=22):
    """A letter opener, the weapon of whoever works in the Depot. Returns its tip."""
    D = rot('z', deg); g = lambda v: hand + D @ np.array(v, float); c.tube([g((-5, 0, 0)), g((3, 0, 0))], [1.7], 'plum'); c.blob(g((-5.6, 0, 0)), 2, 'brass'); c.hull(g((4, 0, 0)), slab(1.1, 4, 1.6, .3), 'brass', R=D)
    for s, m in ((1, 'white'), (-1, 'steel')): c.poly([g((5, 0, .5)), g((L, 0, .5)), g((L * .7, 2.6 * s, 0)), g((5, 2.2 * s, 0))], m, normal=(.2, .5 * s, .6), new=s > 0)
    return g((L, 0, 0))
