"""What the bailiffs of the fourth act have in common: paper, ink, office steel and a lot of beige."""
import numpy as np
from clock import R, disc, drum
from raster import bezier, hexc, lerp, rot, slab
from tide import BASE, SEA, Figure, eye, frames as moves, ring, sleepy

DESK = SEA | {
    'paper':  (R('8c7c84', 'c8bcb0', 'f0e8d4', 'fffcf0', 'ffffff'), .1, .12),
    'old':    (R('7c6454', 'b89870', 'e0c898', 'f8ecc8', 'fffcec'), .1, .08),
    'ink':    (R('141430', '242c54', '3c4c84', '6078b4', 'a0b8e0'), .3, .05),
    'stamp':  (R('541020', '94202c', 'd43840', 'f8705c', 'ffc0a8'), .4, .06),
    'yellow': (R('6c3c18', 'b87820', 'f0b830', 'ffe064', 'fffac0'), .5, .08),
    'beige':  (R('54403c', '8c7060', 'c0a488', 'e4d0b0', 'fcf4dc'), .1, .08),
    'coat':   (R('5c4438', '8c6c54', 'b89470', 'dcc098', 'f8e8c4'), .1, .1),
    'brass':  (R('502c20', '905c28', 'd89c38', 'fcd468', 'fffcc8'), .8, .02),
    'green':  (R('0c2428', '183c3c', '2c6054', '549074', '9ccca0'), .3, .05),
    'fur':    (R('5c3428', '9c6038', 'd8984c', 'f8cc80', 'fff0c0'), .1, .06),
    'black':  (R('10101c', '20222e', '3c404e', '666c7c', 'a4acb8'), .2, .04),
    'gray':   (R('2c2c38', '4c4e5c', '787c8c', 'a8b0bc', 'dce4e8'), .1, .05),
    'rose':   (R('8c3c44', 'c86864', 'f09c8c', 'ffc8b4', 'fff0e4'), .1, .08),
}
INK, RED, LINE = hexc('1c1230'), hexc('c83040'), hexc('8ca0c0')


def feather(c, a, b, w, mat='paper', side=(0, 0, 1)):
    """A sheet of paper from a to b."""
    a, b = np.array(a, float), np.array(b, float); s = np.array(side, float) * w; c.poly([a + s, b + s, b - s, a - s], mat)
