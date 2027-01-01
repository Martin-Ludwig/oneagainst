"""What one meets in the corridor at night: the little Hopper in a slipper, a drawing on the wall, a sign for the windows, the jar with one night in it."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at


def slipperride(p):
    """He rides in a slipper as if it were a boat. Nobody sees his feet."""
    W, H = 150, 140; a = hopper_at(W, H, 66, 118, p['i'], 86); a[80 * raster.FINE:, 90 * raster.FINE:] = 0; y = p['up']; P = lambda *q: [v + (y if i % 2 else 0) for i, v in enumerate(q)]
    b = art(W, H, [('polygon', P(16, 104, 24, 88, 44, 80, 66, 84, 74, 92, 120, 92, 128, 84, 134, 92, 132, 116, 122, 124, 24, 124, 14, 118), '1c2434'), ('polygon', P(19, 105, 26, 91, 44, 83, 64, 87, 72, 95, 121, 95, 128, 89, 131, 94, 129, 112, 19, 112), '5c84b4'), ('polygon', P(26, 91, 44, 83, 64, 87, 58, 92, 42, 89, 28, 96), 'a4c8e4'), ('polygon', P(17, 113, 130, 113, 121, 121, 25, 121), 'e8d4b0'), ('ellipse', P(32, 92, 48, 106), 'fff4d8'), ('rectangle', P(72, 95, 122, 98), 'a4c8e4')]); m = b[..., 3] > 0; a[m] = b[m]; return a, None, None


def drawing(p):
    """In chalk on the wall: the ship with thirteen parts, and one of them is a teapot. 90x52."""
    c = 'dce4f4'; O = lambda x, y, a, b: [('ellipse', (x - a, y - b, x + a, y + b), c), ('ellipse', (x - a + 1.6, y - b + 1.6, x + a - 1.6, y + b - 1.6), '3c4870')]
    return art(90, 52, [('rectangle', (0, 0, 90, 52), '3c4870'), *O(44, 28, 32, 13), *O(76, 27, 7, 6), ('polygon', (12, 24, 4, 12, 7, 10, 18, 21), c), *O(40, 13, 10, 6), *O(28, 29, 4, 4), *O(41, 29, 4, 4), *O(54, 29, 4, 4), ('rectangle', (24, 40, 26, 47), c), ('rectangle', (60, 40, 62, 47), c), *O(64, 11, 8, 6), ('ellipse', (56, 6, 58, 8), c), ('polygon', (55, 12, 49, 6, 51, 5, 57, 10), 'fce08c'), ('rectangle', (62, 2, 66, 5), 'fce08c'), ('ellipse', (70, 8, 77, 14), 'fce08c'), ('ellipse', (71.6, 9.6, 75, 12.4), '3c4870')]), None, None


def windows(p):
    """How many windows are bright, 62x22."""
    o = []
    for i in range(3): x = 10 + 21 * i; on = p['n'] > i; o += [('ellipse', (x - 9, 2, x + 9, 20), '141828'), ('ellipse', (x - 7.6, 3.4, x + 7.6, 18.6), '8ca0c4'), ('ellipse', (x - 5.4, 5.6, x + 5.4, 16.4), 'ffe08c' if on else '26305c'), ('ellipse', (x - 2.4, 8, x + 2.4, 12.6), 'a85c34' if on else '141a3c'), ('rectangle', (x - 3.4, 12.6, x + 3.4, 15.4), 'a85c34' if on else '141a3c')]
    return art(62, 22, o), None, None


ALL = [('slipperride', slipperride, dict(idle=[dict(i=i, up=(0, 0, -1, -1, 0, 1)[i]) for i in range(6)]), 150, 140, 74, 16), ('drawing', drawing, dict(idle=[{}]), 90, 52, 45, 0), ('windows', windows, dict(idle=[dict(n=n) for n in range(4)]), 62, 22, 31, 11)]
