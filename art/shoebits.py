"""Who sits under the table of the feast: the little Hopper on a fifteenth pair of shoes. And the hour strokes beside the bar of the candle."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at


def shoeseat(p):
    """He sits on two large boots, his feet are behind them."""
    W, H = 150, 150; a = hopper_at(W, H, 62, 122, p['i'], 104); o = []
    for x, c, l in ((72, '6c4c94', '9c80c4'), (38, '7c5ca4', 'b098d8')):
        P = lambda g: [x - 2 - g, 96 - g, x + 24 + g, 96 - g, x + 24 + g, 134 + g, x - 26 - g, 134 + g, x - 27 - g, 126, x - 20 - g, 118 - g, x - 4 - g, 114 - g]
        o += [('polygon', P(1.8), '1c1428'), ('polygon', P(0), c), ('rectangle', (x - 2, 96, x + 24, 103), l), ('polygon', (x - 22, 123, x - 8, 118, x + 6, 118, x + 6, 121, x - 6, 122), l), ('rectangle', (x - 26, 131, x + 24, 134), '34243c'), ('rectangle', (x + 1, 108, x + 11, 114), 'f0c050'), ('rectangle', (x + 3, 110, x + 9, 112), c)]
    b = art(W, H, o); m = b[..., 3] > 0; a[m] = b[m]; s = slice(92 * raster.FINE, None), slice(97 * raster.FINE, None); a[s][~m[s]] = 0; return a, None, None


def hours(p):
    """How long she still burns, 14x64: a small candle with nine strokes, left: 0 to 1."""
    y = 60 - 46 * p['left']; o = [('rectangle', (1, 60, 13, 63), '1c1428'), ('rectangle', (2, y - 1, 12, 61), '1c1428'), ('rectangle', (3, y, 11, 60), 'fcecc8'), *[('rectangle', (3, q, 11, q + 2.2), 'f0b448') for q in np.arange(56, y, -6)], ('ellipse', (4, y - 10, 10, y - 2), 'f89c34'), ('ellipse', (5, y - 8, 9, y - 3), 'fff0a0')]
    return art(14, 64, o), None, None


ALL = [('shoeseat', shoeseat, dict(idle=[dict(i=i) for i in range(6)]), 150, 150, 60, 15), ('hours', hours, dict(idle=[dict(left=1 - i / 9) for i in range(10)]), 14, 64, 7, 1)]
