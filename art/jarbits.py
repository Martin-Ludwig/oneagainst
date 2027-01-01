"""What lies on the shelves of the cuckoo house: the borrowed minutes over the buttons, the little Hopper in a jar, a jar with no sound in it."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at


def jar_(x, y, w, h, lid='c06898', l2='f0b0d0', lift=0, fill='a4d4dc'):
    """The outline of a jar and its lid. The lid may stand off."""
    o = [('rounded_rectangle', (x - w / 2 - 2, y - h - 2, x + w / 2 + 2, y + 2), 5, '1c2434'), ('rounded_rectangle', (x - w / 2, y - h, x + w / 2, y), 4, fill)]
    return o + [('rectangle', (x - w * .44 - 2, y - h - 9 - lift, x + w * .44 + 2, y - h + 1 - lift), '1c2434'), ('rectangle', (x - w * .44, y - h - 7 - lift, x + w * .44, y - h - 1 - lift), lid), ('rectangle', (x - w * .44, y - h - 7 - lift, x + w * .44, y - h - 5 - lift), l2)]


def line(P, c, w=2):
    x0, y0, x1, y1 = P; d = max(1e-6, np.hypot(x1 - x0, y1 - y0)); u, v = -(y1 - y0) / d * w / 2, (x1 - x0) / d * w / 2; return ('polygon', (x0 + u, y0 + v, x1 + u, y1 + v, x1 - u, y1 - v, x0 - u, y0 - v), c)


def plain(o): return [('rectangle', q[1], q[-1]) if q[0] == 'rounded_rectangle' else q for q in o]


def borrowed(p):
    """The third costly move is borrowed, 60x30. n: how many strokes there are, on: the glass glows."""
    o = []
    for i in range(2): x = 6 + 12 * i; o += [('rectangle', (x - 2, 6, x + 6, 27), '1c2434'), ('rectangle', (x, 8, x + 4, 25), 'fce08c' if p['n'] > i else '4c5870')]
    o += plain(jar_(45, 27, 16, 15, 'd09848', 'fce0a0', 0, 'fff0a0' if p['on'] else '5c7c90'))
    if p['on']: o += [('rectangle', (40, 15, 50, 25), 'ffffff'), *[line(q, 'fce08c') for q in ((32, 10, 29, 7), (57, 10, 59, 7), (31, 20, 28, 20), (57, 20, 59, 20))]]
    else: o += [('rectangle', (39, 14, 41, 24), 'a4c8d4')]
    return art(60, 30, o), None, None


def jarseat(p):
    """He unscrews the lid from the inside. What is below the label nobody sees."""
    W, H = 110, 140; a = hopper_at(W, H, 55, 118, p['i'], 86); o = [('rectangle', (12, 26, 14, 122), '1c2434'), ('rectangle', (14, 26, 17, 122), 'c4ecf0'), ('rectangle', (96, 26, 98, 122), '1c2434'), ('rectangle', (93, 26, 96, 122), 'c4ecf0'), ('rectangle', (12, 122, 98, 126), '1c2434'), ('rectangle', (17, 77, 93, 122), '7cc0d4'), ('rectangle', (24, 90, 86, 116), '8c6848'), ('rectangle', (26, 92, 84, 114), 'fff4d8'), ('rectangle', (32, 98, 76, 100), 'a49484'), ('rectangle', (32, 106, 64, 108), 'a49484')]
    l = p['lift']; a[:24 - l] = 0; o += [('rectangle', (14, 8 - l, 96, 24 - l), '1c2434'), ('rectangle', (16, 10 - l, 94, 22 - l), 'c06898'), ('rectangle', (16, 10 - l, 94, 13 - l), 'f0b0d0'), *[('rectangle', (x + 3 * p['i'] % 8, 14 - l, x + 1 + 3 * p['i'] % 8, 21 - l), '8c3c68') for x in range(20, 86, 8)]]
    b = art(W, H, o); m = b[..., 3] > 0; back = np.zeros_like(a); back[slice(26 * raster.FINE, 122 * raster.FINE), slice(14 * raster.FINE, 96 * raster.FINE)] = (124, 192, 212, 90) if a.dtype == np.uint8 else (.49, .75, .83, .35); g = a[..., 3] > 0; back[g] = a[g]; back[m] = b[m]; return back, None, None


def hushjar(p):
    """A jar with no sound in it, 40x48. gone: only a note is left."""
    if p['gone']: return art(40, 48, [('polygon', (6, 30, 32, 26, 35, 44, 9, 47), '1c2434'), ('polygon', (8, 32, 31, 28, 33, 42, 11, 45), 'fff4d8'), line((13, 35, 27, 33), '7c74b4'), line((14, 40, 24, 38), '7c74b4')]), None, None
    return art(40, 48, plain(jar_(20, 45, 28, 32, '5c4c8c', 'a894d8', 0, 'c4d4e4')) + [('rectangle', (8, 16, 10, 40), 'ffffff'), ('rectangle', (11, 28, 29, 40), '8c6848'), ('rectangle', (12, 29, 28, 39), 'fff4d8'), line((15, 34, 25, 34), '5c4c8c')]), None, None


ALL = [('borrowed', borrowed, dict(idle=[dict(n=n, on=0) for n in range(3)] + [dict(n=2, on=1)]), 60, 30, 30, 15), ('jarseat', jarseat, dict(idle=[dict(i=i, lift=l) for i, l in enumerate((0, 1, 2, 4, 2, 1))]), 110, 140, 55, 14), ('hushjar', hushjar, dict(idle=[dict(gone=0)], gone=[dict(gone=1)]), 40, 48, 20, 1)]
