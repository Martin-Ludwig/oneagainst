"""What the figures of the Glass Fair have in common: desert glass, stripes and lamps."""
import numpy as np
from dusk import GLOW, INK, R, SHINE, SOFT, axes, disc, drum, eye, pose, sheet, sleepy
from raster import bezier, hexc, rot

SHOW = SOFT | {
    'glass':  (R('1c4468', '3480a8', '64c0dc', 'b0f0fc', 'ffffff'), .9),
    'mirror': (R('4c6c94', '88b4d4', 'c0e8f4', 'f0ffff', 'ffffff'), 1.),
    'rose':   (R('6c2460', 'b04488', 'f07cc0', 'ffb8e0', 'fff0fc'), .5, .04),
    'floss':  (R('a04888', 'dc78b4', 'ffa8d8', 'ffd4f0', 'ffffff'), .1, .12),
    'cream':  (R('8c6474', 'ccA898', 'f4e0b8', 'fffae0', 'ffffff'), .2, .06),
    'red':    (R('4c1434', '8c2444', 'd84858', 'f88874', 'ffd0b0'), .3),
    'lamp':   (R('ffc860', 'ffeca0', 'ffffff'), 'glow'),
    'gem':    (R('60d8ff', 'b0f4ff', 'ffffff'), 'glow'),
    'boot':   (R('141028', '241c44', '3c3068', '64549c', 'a494d8'), .5),
}


def shard(c, at, a, size=1., mat='glass'):
    """A splinter of glass in a hand. a: where it points."""
    D = rot('z', a); g = lambda v: at + D @ (np.array(v, float) * size)
    c.poly([g((0, -1.6, .6)), g((3, 3, .6)), g((17, .4, 0))], mat, normal=(.5, .8, .4)); c.poly([g((0, -1.6, .8)), g((17, .4, 0)), g((5, -3, .4))], mat, normal=(.1, .2, .9), new=False)
    return g((17, .4, 0))
