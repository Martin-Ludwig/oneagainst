"""Small things of the acts behind the scenery: the clock over the ring, notches, the back door on the map, and who sits behind the sun."""
import numpy as np
from lampbits import art


def clock(p):
    """The clock with one hand, 46x46: ten strokes, one for every second. at: where the hand points, 0 to 10. jumps: it flies back."""
    o = [('ellipse', (1, 1, 45, 45), '1c1420'), ('ellipse', (3, 3, 43, 43), 'd8a848'), ('ellipse', (6, 6, 40, 40), 'fff6e0')]; f = lambda t, r: (23 + r * np.sin(t * .6283), 23 - r * np.cos(t * .6283))
    if p['jumps']: p['at'] and o.append(('polygon', (23, 23, *[q for t in np.linspace(0, p['at'], 24) for q in f(t, 16)]), 'fce08c'))
    o += [('line', (*f(i, 13), *f(i, 16)), '54404c') for i in range(10)] + [('line', (*f(i + d / 9, 13.4), *f(i + d / 9, 16)), '54404c') for i in range(10) for d in (.3, .6)]; a, b, c, d = f(p['at'], 14), f(p['at'] - 1.2, 5), f(p['at'] + 1.2, 5), f(p['at'] + 5, 4)
    return art(46, 46, o + [('polygon', (*a, *b, *d, *c), '1c1420'), ('polygon', (*f(p['at'], 12.6), *f(p['at'] - 1., 4.4), *f(p['at'] + 1., 4.4)), 'e08830' if p['jumps'] else '2c7480'), ('ellipse', (20.6, 20.6, 25.4, 25.4), '1c1420')]), None, None


def notches(p):
    """How fast he turns, 60x14: five notches, n of them are full."""
    o = [('rectangle', (0, 1, 60, 13), '1c1420'), ('rectangle', (1.4, 2.4, 58.6, 11.6), '8c7c88')]
    for i in range(5): x = 4 + 11 * i; o += [('polygon', (x, 4, x + 8, 4, x + 4, 11), '3c3448' if i >= p['n'] else ('fcd860', 'fcd860', 'fcb848', 'f89830', 'f07820')[i])]
    return art(60, 14, o), None, None


def back(p):
    """A back door on the map, 18x24: shut, or open a little with light behind it."""
    o = [('rectangle', (1, 1, 17, 23), '1c1420'), ('rectangle', (2, 2, 16, 22), 'd8a868'), ('rectangle', (4, 4, 14, 22), 'fff0b0' if p['open'] else '3c7464')]
    return art(18, 24, o + ([('polygon', (4, 4, 9, 6, 9, 23.4, 4, 22), '1c1420'), ('polygon', (4, 5, 8, 6.6, 8, 22, 4, 21), '4c9484')] if p['open'] else [('rectangle', (4, 10, 14, 11), '285048'), ('rectangle', (4, 16, 14, 17), '285048'), ('ellipse', (11, 12.4, 13.4, 14.8), 'fcd870')])), None, None


def sunseat(p):
    """The little Hopper sits behind the painted sun and holds its rope. One of the feet is behind the sun."""
    import bighopper as B
    im = B.draw(B.frames()['idle'][p['i']])[0]; h = im.shape[0] - B.OY; W, H = 150, 150; a = np.zeros((H, W, 4), np.uint8); x0, y0 = 64 - B.OX, 118 - h; ys, xs = np.nonzero(im[..., 3]); k = (ys + y0 >= 0) & (ys + y0 < H) & (xs + x0 >= 0) & (xs + x0 < W); a[ys[k] + y0, xs[k] + x0] = im[ys[k], xs[k]]
    o = [('line', (118, 0, 118, 96), '1c1420'), ('rectangle', (117, 0, 119.4, 96), 'e0c088')]; f = lambda t, r: (75 + r * np.cos(t), 106 + r * np.sin(t))
    for t in np.arange(.2, 6.4, .5236): o += [('polygon', (*f(t - .16, 30), *f(t + .16, 30), *f(t + .06, 43), *f(t - .06, 43)), '1c1420'), ('polygon', (*f(t - .12, 30), *f(t + .12, 30), *f(t + .03, 41), *f(t - .03, 41)), 'f0c850')]
    o += [('ellipse', (42, 73, 108, 139), '1c1420'), ('ellipse', (44, 75, 106, 137), 'f0c850'), ('ellipse', (49, 80, 101, 132), 'b88850')] + [('polygon', (*f(t - .10, 31), *f(t + .10, 31), *f(t + 3.0416, 31), *f(t + 3.2416, 31)), c) for t in (.785, 2.356) for c in ('e0b478',)]
    b = art(W, H, o); m = b[..., 3] > 0; a[m] = b[m]; return a, None, None


def hopper_at(W, H, x, y, i, keep=None):
    """The little Hopper on an empty picture, feet at (x, y). keep: rows that are seen."""
    import bighopper as B
    im = B.draw(B.frames()['idle'][i])[0]; h = im.shape[0] - B.OY; a = np.zeros((H, W, 4), np.uint8); ys, xs = np.nonzero(im[..., 3]); Y, X = ys + y - h, xs + x - B.OX; k = (Y >= 0) & (Y < (keep or H)) & (X >= 0) & (X < W); a[Y[k], X[k]] = im[ys[k], xs[k]]; return a


def mouldseat(p):
    """He already sits in the cake tin, and moves over a little. His feet are inside."""
    W, H = 150, 150; a = hopper_at(W, H, 75 + p['x'], 128, p['i'], 120); t = np.linspace(0, 6.283, 97); f = lambda g: [q for u in t for q in (75 + (40 + g) * np.cos(u) * (1 + .04 * np.cos(16 * u)), 112 + (26 + g) * np.sin(u) * (1 + .05 * np.cos(16 * u)))]
    b = art(W, H, [('polygon', f(0), '1c1c30'), ('polygon', f(-2), 'c4d4e4'), ('polygon', f(-8), '8c9cb8'), ('polygon', f(-10), 'dce8f4'), ('ellipse', (68, 105, 82, 119), '8c9cb8'), ('ellipse', (71, 108, 79, 116), 'f8fcff')]); m = b[..., 3] > 0; a[m] = b[m]; return a, None, None


# name, draw, frames, W, H, OX, OY: where it is held
ALL = [('jump_clock', clock, dict(idle=[dict(at=float(i), jumps=False) for i in range(10)], jumps=[dict(at=a, jumps=True) for a in (10., 7., 3., 0.)]), 46, 46, 23, 23), ('notches', notches, dict(idle=[dict(n=n) for n in range(6)]), 60, 14, 30, 7), ('back_door', back, dict(idle=[dict(open=False)], open=[dict(open=True)]), 18, 24, 9, 1), ('sunseat', sunseat, dict(idle=[dict(i=i) for i in range(6)]), 150, 150, 75, 12), ('mouldseat', mouldseat, dict(idle=[dict(i=i, x=-14) for i in range(6)], moves=[dict(i=0, x=x) for x in (-4, -8, -11, -14)]), 150, 150, 75, 12)]
