"""What the figures of The Inside have in common: upholstery, knitted wool, turned wood and china. Nothing here is red, the warmest is terracotta."""
from giant import *

HOUSE = GIANT | {
    'terra':  (R('54281c', '8c4c34', 'c47c54', 'e4ac7c', 'f8d8b0'), .05, .07),
    'rubber': (R('143448', '20586c', '388c98', '74c0bc', 'c8f0e4'), .9, .04),
    'velvet': (R('2c2044', '4c3868', '7c5c94', 'ac8cbc', 'dcc0e0'), .25, .05),
    'uphol':  (R('1c3c40', '2c6460', '4c9488', '84c0ac', 'c4e8d0'), .1, .05),
    'uphol2': (R('183438', '285850', '408478', '70ac98', 'a8d4bc'), .1, .04),
    'pinc':   (R('6c4c18', 'a87c28', 'dcb044', 'f8dc84', 'fff8cc'), .2, .06),
    'linen_': (R('7c6458', 'b09880', 'dcc8a8', 'f4e8cc', 'ffffff'), .05, .05),
    'mauve':  (R('4c2c54', '7c5078', 'b088a8', 'd8b4cc', 'f8e0ec'), .15, .06),
    'china_': (R('283450', '48587c', '7890b0', 'b0c8dc', 'f0f8ff'), 1., .04),
    'dachs':  (R('4c2818', '8c5430', 'c08858', 'e4b884', 'fce4bc'), .05, .08),
    'dachs2': (R('3c2018', '6c3c28', '9c6440', 'c89464', 'ecc498'), .05, .08),
    'tramy':  (R('5c4410', 'a07c18', 'e0b830', 'fce478', 'fffcd0'), .9, .04),
    'petrol': (R('0c2c38', '14485c', '207484', '4cacb0', 'a0e0d8'), .3, .05),
    'glim':   (R('58e8c8', '98fce0', 'e8fff4', 'ffffff'), 'glow'),
    'headl':  (R('fcd058', 'fff0a0', 'ffffff', 'ffffff'), 'glow'),
    'hairb':  (R('14142c', '24284c', '3c4874', '6878a8', 'a8b8dc'), .8, .05),
    'skint':  (R('6c3c30', 'a86c4c', 'd89c70', 'f4c89c', 'ffe8c8'), .1, .05),
    'hollow': (R('0c0818', '181028', '241838'), .0, .02),
    'tape':   (R('8c6818', 'd0a42c', 'f8d850', 'fff094', 'fffcd8'), .3, .03),
    'water':  (R('2c5c94', '5898cc', '98d0f0', 'e0f8ff'), 1.2, .04),
}


def limb(c, G, a, b, r, mat, hand=None, palm=None, sag=(0, -5, 4), new=True):
    """An arm from a to b that hangs through a little, and at its end a hand. Returns where the hand is."""
    m = lerp(a, b, .5) + G @ np.array(sag, float); c.tube(bezier([a, m, b], 9), list(np.atleast_1d(r)), mat, new=new); d = b - m; d = d / (np.linalg.norm(d) + 1e-6)
    if hand: c.blob(b + d * palm * .7, (palm, palm * .95, palm * .85), hand)
    return b + d * (palm or 0) * .7


def ribs(c, k, x0, x1, y0, y1, zf, step=4., tone=-1):
    """The rows of something knitted: V after V, every second pixel."""
    for x in np.arange(x0, x1 + .1, step):
        for y in np.arange(y0, y1, 3.): [c.mark(k(x + u, y + abs(u) * .9, zf(x + u, y)), tone, 4) for u in (-1., -.5, 0, .5, 1.)]
