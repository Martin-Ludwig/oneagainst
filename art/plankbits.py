"""Small things of the day when the harbour was full: the sign of the tide, a crossed-out move, the dot that is passed on, buckets, and who sits in the first row."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at


def tide(p):
    """A round sign, 30x30: high water, or low water with a bit of sand and a post."""
    o = [('ellipse', (1, 1, 29, 29), '14243c'), ('ellipse', (3, 3, 27, 27), 'f8ecc8')]; a = np.linspace(0, 6.283, 49); y0 = 11 if p['high'] else 20
    wave = [(x, y0 + 1.6 * np.sin((x + 3 * p['i']) * .9)) for x in np.linspace(3, 27, 25)]; P = [(15 + 12 * np.cos(t), 15 + 12 * np.sin(t)) for t in a]; low = [(x, y) for x, y in P if y > y0 + .5 and x >= 15][::1]
    inside = [q for x, y in wave if (x - 15) ** 2 + (y - 15) ** 2 < 144 for q in (x, y)]; bow = [q for t in np.linspace(np.arcsin((y0 - 15) / 12), np.pi - np.arcsin((y0 - 15) / 12), 33) for q in (15 + 12 * np.cos(t), 15 + 12 * np.sin(t))]
    o += [('polygon', (*inside, *bow), '3c94c0')]; up = p['high']; c = '14243c' if not up else 'ffffff'; m = 21 if up else 11
    o += [('polygon', (15, m - 5, 19.6, m + 1, 16.6, m + 1, 16.6, m + 4.6, 13.4, m + 4.6, 13.4, m + 1, 10.4, m + 1) if up else (15, m + 5, 19.6, m - 1, 16.6, m - 1, 16.6, m - 4.6, 13.4, m - 4.6, 13.4, m - 1, 10.4, m - 1), c)]
    return art(30, 30, o), None, None


def crossed(p):
    """Two strokes of a pen through a word, 64x16. n: how many of them."""
    o = []
    for i, (a, b) in enumerate((((2, 5), (62, 12)), ((2, 12), (62, 4)))[:p['n']]): P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 1.2 * np.sin(9 * t + i)) for t in np.linspace(0, 1, 13)]; o += [('polygon', [q for x, y in P for q in (x, y - g)] + [q for x, y in P[::-1] for q in (x, y + g)], c) for g, c in ((2.6, '3c1410'), (1.4, 'e87030'))]
    return art(64, 16, o or [('line', (0, 0, 0, 0), '00000000')]), None, None


def dot(p):
    r = 6 + p['big']; return art(18, 18, [('ellipse', (9 - r - 1.6, 9 - r - 1.6, 9 + r + 1.6, 9 + r + 1.6), '3c1410'), ('ellipse', (9 - r, 9 - r, 9 + r, 9 + r), 'f8a03c'), ('ellipse', (9 - r * .6, 9 - r * .7, 9 + r * .2, 9), 'fff0b0')]), None, None


def pail(p):
    """A bucket, 26x28: full of water or empty."""
    P = [(13 + 10 * np.cos(t), 11 - 9 * np.sin(t)) for t in np.linspace(0, np.pi, 17)]; o = [('polygon', [q for x, y in P for q in (x, y)] + [q for x, y in P[::-1] for q in (13 + (x - 13) * .8, 11 + (y - 11) * .78)], '14243c')] + [('polygon', (1, 9, 25, 9, 21.6, 27, 4.4, 27), '14243c'), ('polygon', (3, 11, 23, 11, 20, 25.4, 6, 25.4), '8c9cbc'), ('polygon', (4, 12, 8, 12, 9.4, 25, 7, 25), 'dce8f8')]
    return art(26, 28, o + ([('ellipse', (3, 7, 23, 13), '2c84b8'), ('ellipse', (6, 8, 16, 11), 'a4e4f4')] if p['full'] else [('ellipse', (3, 7, 23, 13), '28304c'), ('line', (9, 17, 17, 17), 'c8d4e8')])), None, None


def hatseat(p):
    """The little Hopper in the first row, with a hat that is much too large. The chair is in front of everything below."""
    W, H = 150, 150; a = hopper_at(W, H, 60, 128, p['i'], 104); hx, hy = 60 + p['dx'], 44
    b = art(W, H, [('ellipse', (hx - 25, hy + 3, hx + 25, hy + 15), '3c2418'), ('ellipse', (hx - 23, hy + 4.6, hx + 23, hy + 13), 'f0d48c'), ('polygon', (hx - 15, hy + 9, hx - 12, hy - 8, hx + 12, hy - 8, hx + 15, hy + 9), '3c2418'), ('polygon', (hx - 13, hy + 8, hx - 10.4, hy - 6.4, hx + 10.4, hy - 6.4, hx + 13, hy + 8), 'fce8b0'), ('polygon', (hx - 14, hy + 8, hx - 13, hy + 2, hx + 13, hy + 2, hx + 14, hy + 8), 'e08c34'),
        ('rectangle', (34, 98, 98, 122), '1c2434'), ('rectangle', (36, 100, 96, 120), '4c94bc'), ('rectangle', (36, 107, 96, 113), 'fff8ec'), ('rectangle', (37, 94, 42, 146), '1c2434'), ('rectangle', (90, 94, 95, 146), '1c2434')]); m = b[..., 3] > 0; a[m] = b[m]; a[90 * raster.FINE:, 98 * raster.FINE:] = 0; return a, None, None


# name, draw, frames, W, H, OX, OY: where it is held
ALL = [('tide_sign', tide, dict(high=[dict(high=True, i=i) for i in range(4)], low=[dict(high=False, i=i) for i in range(4)]), 30, 30, 15, 15), ('crossed_out', crossed, dict(idle=[dict(n=1), dict(n=2)]), 64, 16, 32, 8), ('pass_dot', dot, dict(idle=[dict(big=0.), dict(big=1.)]), 18, 18, 9, 9), ('pail', pail, dict(full=[dict(full=True)], empty=[dict(full=False)]), 26, 28, 13, 1), ('hatseat', hatseat, dict(idle=[dict(i=i, dx=0) for i in range(6)]), 150, 150, 66, 4)]
