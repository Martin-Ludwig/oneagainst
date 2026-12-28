"""What the figures of Lamp Harbour have in common: walrus, wet wood, tarred iron and lantern light. Nothing here is red."""
from nighttrain import *

HARBOUR = TRAIN | {
    'walrus': (R('3c2838', '6c4850', '9c706c', 'c89c8c', 'ecc8b0'), .35, .06),
    'whisk':  (R('7c5c58', 'b08c78', 'dcbc9c', 'f4dcbc', 'fff0dc'), .1, .06),
    'ivoryt': (R('8c7868', 'c4ac8c', 'ecdcb4', 'fcf4dc', 'ffffff'), 1., .04),
    'knit':   (R('182c44', '28486c', '40709c', '70a0c4', 'b0d0e4'), .05, .07),
    'tar':    (R('141828', '283048', '445070', '7080a0', 'b0c0d8'), .9, .05),
    'postm':  (R('34405c', '586888', '8498b4', 'a8bcd0', 'd4e4ec'), .4, .05),
    'leaf':   (R('1c4c34', '2c7444', '4c9c58', '84c878', 'c8f0a8'), .4, .04),
    'hemp':   (R('5c4028', '94703c', 'c8a060', 'ecd094', 'fff0c8'), .1, .07),
    'abyss':  (R('0c1c3c', '18386c', '28609c', '4c94c4', '9cd8f0'), .8, .05),
    'finm':   (R('183c5c', '2c6c8c', '50a4b4', '90d8d4', 'dcfcf0'), .7, .05),
    'sealf':  (R('505c80', '7c8cb0', 'b0bcd4', 'dce4f0', 'ffffff'), .3, .06),
    'oilsk':  (R('6c4410', 'b07c1c', 'e4b434', 'fce078', 'fffcc8'), .8, .05),
    'seat':   (R('3c2028', '704038', 'a87050', 'd8a470', 'f8d8a0'), .3, .05),
}


def still(c, p, tip):
    """A place that stays where it is while the figure moves: n(x, y, z)."""
    G = facing(c, 0, tip); return G, lambda x, y, z=0.: G @ np.array([x, y, z], float)


def lamp_(c, n, D, k=1., lit=1., mat='gold'):
    """A ship's lantern that hangs from n(0, 0): a ring, a cap, glass with a flame, a foot."""
    q = lambda x, y, z=0.: n(x * k, y * k, z * k); c.tube([q(2.4 * np.cos(a), -2 + 2.4 * np.sin(a), 0) for a in np.linspace(0, 6.283, 13)], [.8 * k], mat); c.hull(q(0, -6), drum(1.8 * k, 4.6 * k, 14, 1.8 * k), mat, R=D)
    c.hull(q(0, -12.4), drum(4.8 * k, 4.2 * k, 14), 'glowy' if lit else 'tar', R=D); [c.tube([q(4.8 * np.cos(a), -7.6, 4.8 * np.sin(a)), q(4.8 * np.cos(a), -17, 4.8 * np.sin(a))], [.7 * k], mat) for a in (.2, 1.57, 2.94)]; c.hull(q(0, -18), drum(1.4 * k, 5.4 * k, 14), mat, R=D)
