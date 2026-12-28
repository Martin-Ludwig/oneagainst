"""The Actually from outside: the third ship, narrow and pointed, a needle with portholes. python3 art/needle.py <file.png> shows her beside her sisters.

She is longer than both of them and as thin as a pencil. Not one scratch, every window the same distance from the next, and at the very front stands the figurehead with her finger."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clock import drum
from raster import Canvas, hexc, rot, slab
from threeships import R, SHIPS, coin

MATS = SHIPS | {'yellow': (R('e8a858', 'f8c878', 'ffe4a0', 'fff4cc'), 'glow')}
SIZE = W, H, OX, OY = 440, 190, 206, 14
KEY = np.array([[-196, 2, 2, 74], [-186, 9, 6, 72], [-160, 17, 14, 70], [-120, 22, 19, 68], [-40, 24, 21, 67], [40, 23, 20, 68], [100, 18, 16, 70], [150, 11, 10, 73], [190, 5, 5, 77], [214, 1, 1, 79]], float)          # x, how high, how deep, its middle
at = lambda x, k: float(np.interp(x, KEY[:, 0], KEY[:, k]))
HATCHES = tuple(range(-150, 150, 20))
LAMP = 117


def rib(x, n=20): h, d, m = (at(x, k) for k in (1, 2, 3)); return [(x, m + h * np.sin(a), d * np.cos(a)) for a in np.linspace(0, 6.2832, n + 1)]


def needle(lit=(), wind=0., legs=False, lady=True, letters=True):
    """lit: which of her windows are bright, counted from the left. wind: how far the pennants fly. legs: she stands on three struts."""
    c = Canvas(W, H, OX, OY, yaw=-9, pitch=7); xs = np.concatenate([np.arange(-196, 200, 9), [206, 214]]); R = [rib(x) for x in xs]
    if legs:
        for x in (-110, 0, 96): [c.tube([(x + 5 * s, 50, 9 * s), (x + 13 * s, 3, 17 * s)], [2.2], 'cover') for s in (-1, 1)]; [c.hull((x + 13 * s, 2, 17 * s), slab(7, 2, 5, .6), 'ink') for s in (-1, 1)]
    c.new()
    for i in range(len(xs) - 1):
        for j in range(20):
            a = (j + .5) / 20 * 6.2832; low = np.sin(a) < -.52; stripe = .02 < np.sin(a) < .30 and np.cos(a) > 0
            c.poly([R[i][j], R[i + 1][j], R[i + 1][j + 1], R[i][j + 1]], 'cover' if low else 'lacquer', normal=(0 if abs(xs[i]) < 100 else .3 * np.sign(xs[i]), np.sin(a), np.cos(a)), new=False)
    for y, col in ((-.52, 'ecbc48'), (.62, '609cc0')):                                                               # two lines from her tail to her nose, drawn with a ruler
        for x in np.arange(-188, 204, .5): h, d, m = (at(x, k) for k in (1, 2, 3)); c.mark((x, m + h * y, d * np.sqrt(1 - y * y) + .4), hexc(col), 2)
    for i, x in enumerate(HATCHES):                                                                                  # fifteen windows
        z = at(x, 2) * .985; o = np.array([x, at(x, 3) + 3, z]); on = i in lit
        c.hull(o, coin(.6, 5.4, 16), 'wine'); c.hull(o + (0, 0, .8), coin(.4, 3.9, 14), 'yellow' if on else 'cover'); on or [c.mark(o + (-1.6 + q, 1 + q, 2), hexc('a0cce8'), 6) for q in (0, .5, 1)]
    for x in np.arange(-150, 150, 20): [c.mark((x + 10, at(x, 3) + at(x, 1) * u, at(x, 2) * np.sqrt(1 - u * u) + .3), -.8, 2) for u in np.arange(-.5, .9, .03)]
    # a narrow house in three steps, each exactly half as long as the one below, and one straight mast
    for x, y, a, b in ((-26, 95, 84, 7), (-40, 108, 42, 6), (-50, 119, 21, 5)):
        c.hull((x, y, 0), slab(a, b, 11 - a * .02, 2), 'lacquer'); c.hull((x, y + b, 0), slab(a + 2, 1, 12.6, .4), 'cover')
        for u in np.arange(-a + 8, a - 5, 10): c.hull((x + u, y, 11 - a * .02), slab(3, 2.6, .6, .4), 'sea')
    c.hull((-62, 130, 0), drum(9, 6, 18), 'sea'); c.hull((-62, 138, 0), drum(2, 6.6, 18), 'cover'); c.tube([(-38, 122, 0), (-38, 168, 0)], [1.4, .8], 'wine'); c.blob((-38, 169, 0), 2, 'wine')
    for x0, y0 in ((-38, 163),): P = [(x0 - 26 * t - 6 * wind * t, y0 - 5 + 2 * np.sin(6 * t + 1) * (.5 + wind), 0) for t in np.linspace(0, 1, 9)]; c.new(); [c.poly([np.add(p, (0, 4.6 * (1 - i / 9), 0)), np.add(q, (0, 4.6 * (1 - (i + 1) / 9), 0)), np.add(q, (0, -4.6 * (1 - (i + 1) / 9), 0)), np.add(p, (0, -4.6 * (1 - i / 9), 0))], 'pencil', normal=(.2, .2, 1), new=False) for i, (p, q) in enumerate(zip(P, P[1:]))]
    for x in np.arange(-158, 176, 11): y = at(x, 3) + at(x, 1); -112 < x < 60 or (c.tube([(x, y - 1, 6), (x, y + 8, 6)], [.5], 'wine'), None)      # a rail
    for a, b in ((-158, -112), (62, 172)): c.tube([(x, at(x, 3) + at(x, 1) + 8, 6) for x in np.linspace(a, b, 9)], [.6], 'wine')
    for x, s in ((-178, 1), (-184, -1)): c.poly([(x + 20, at(x, 3) + 6 * s, 0), (x - 12, at(x, 3) + 34 * s, 0), (x - 16, at(x, 3) + 34 * s, 0), (x - 8, at(x, 3), 0)], 'cover', normal=(0, .3, 1))                                          # fins like the feathers of a pen
    if lady:
        o = np.array([186, 86, 0.]); c.hull(o + (0, -2, 0), slab(6, 2, 5, 1), 'wine'); c.tube([o, o + (1, 13, 0)], [4.4, 2.6], 'lacquer'); c.blob(o + (2, 18, 0), 4.2, 'lacquer'); c.tube([o + (1, 21, 0), o + (-5, 24, 0), o + (-15, 24, 0)], [4, 4, .8], 'cover'); c.tube([o + (1, 11, 3), o + (8, 14, 3), o + (9, 26, 3)], [1.5, 1.3, 1.8], 'maple'); c.dot(o + (4.4, 18, 4), 1, 2, hexc('140f28'))
    return c


def finish(c): return c.finish(MATS, front=1)[0]
def picture(**kw): return finish(needle(**kw)), OX, H - OY


if __name__ == '__main__':
    from PIL import Image
    a = np.concatenate([picture()[0], picture(lit=(7,), wind=1., legs=True)[0]], 0); b = np.zeros_like(a) + np.array([124, 164, 200, 255], np.uint8); b[a[..., 3] > 0] = a[a[..., 3] > 0]; Image.fromarray(b).resize((b.shape[1] * 3, b.shape[0] * 3), 0).save(sys.argv[1])
