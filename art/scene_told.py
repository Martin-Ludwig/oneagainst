"""Paints the place of the thirty-ninth act, with coloured pencils: python3 art/scene_told.py [layer]

toldplan   the house as the Baron imagines it. Behind the fights it changes as he is asked: _asleep_far has a second guard who snores, _nobells_far no bells any more, _nochair_far a chair that has been crossed out. _bare_far is for the stills in which he stands in front himself"""
import os, shutil, sys
import numpy as np
import pencil, scene_low as low
from raster import slab
from clock import drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R
from scene_low import H, XX, YY, finish

low.SCRIPT = 'scene_told.py'
low.SEA = low.SEA | {'cakep': (R('a86c50', 'e8b078', 'fce4b4', 'fffaf0'), .05, .04), 'icep': (R('8c60a4', 'c49cd8', 'ecd0f4', 'ffffff'), .05, .03), 'doorp': (R('2c6470', '4c9ca0', '8cd0c8', 'd4f4e8'), .05, .04), 'yelp': (R('b08028', 'ecc050', 'fce894', 'fffcd8'), .05, .03)}
INKB, r_ = '3c4c80', np.random.default_rng(3)


def pen(img, pts, w=1.3, c=INKB, shake=1.1):
    """A line that was drawn without a ruler."""
    pts = [np.array(p, float) for p in pts]
    for p, q in zip(pts, pts[1:]):
        n = max(int(np.hypot(*(q - p)) / 14), 1); K = [p + (q - p) * t + r_.normal(0, shake, 2) * (0 < t < 1) for t in np.linspace(0, 1, n + 1)]
        for a, b in zip(K, K[1:]): d = b - a; t = clamp(((XX - a[0]) * d[0] + (YY - a[1]) * d[1]) / max(d @ d, 1e-6)); img[np.hypot(XX - a[0] - t * d[0], YY - a[1] - t * d[1]) < w] = C(c)


def hatch(img, m, c, step=6., a=.8, gap=.72):
    """Color in slanting strokes. The hand was in a hurry, so some paper stays."""
    s = ((XX * .8 + YY + 3 * np.sin(YY * .16) + 2 * np.sin(XX * .09)) / step) % 1 < gap; q = m & s; img[q] = img[q] * (1 - a) + C(c) * a


ring = lambda x, y, a, b, n=16, t0=0., t1=6.4: [(x + a * np.cos(t), y + b * np.sin(t)) for t in np.linspace(t0, t1, n)]


def himself(img):
    """He, three times as large as everybody else."""
    x, y = 616, 206; body = np.hypot((XX - x) / 42, (YY - y + 58) / 50) < 1; hatch(img, body, 'a070c8', 6, .9, .8); pen(img, ring(x, y - 58, 42, 50, 26), 1.9, '5c2c8c'); hatch(img, np.hypot((XX - x + 12) / 22, (YY - y + 50) / 34) < 1, 'f4f0ff', 6, .9, .8); hd = np.hypot(XX - x + 6, YY - y + 126) < 27; hatch(img, hd, '8458b4', 6, .9, .8); pen(img, ring(x - 6, y - 126, 27, 27, 20), 1.9, '5c2c8c'); pen(img, [(x - 28, y - 134), (x - 60, y - 120), (x - 30, y - 114)], 1.9, 'd08c20'); hatch(img, (XX > x - 56) & (XX < x - 28) & (np.abs(YY - y + 123) < (XX - x + 60) * .3), 'f8d060', 5, .95, .85); img[np.hypot(XX - x + 14, YY - y + 131) < 6.4] = C('fffaec'); pen(img, ring(x - 14, y - 131, 6.4, 6.4, 12), 1.2); img[np.hypot(XX - x + 16, YY - y + 131) < 2.6] = C(INKB)
    [pen(img, [(x - 6 + d, y - 152), (x - 6 + 1.7 * d, y - 174)], 1.9, '5c2c8c') for d in (-9, 0, 9)]; [pen(img, [(x + d, y - 10), (x + d, y + 1), (x + d - 9, y + 2)], 1.8, 'd08c20') for d in (-12, 12)]; pen(img, [(x - 40, y - 74), (x - 66, y - 92), (x - 74, y - 106)], 2.2, '5c2c8c'); [pen(img, ring(x - 12, y - q_, 2.4, 2.4, 8), 1.2, 'd08c20') for q_ in (66, 50, 34)]


def far_toldplan(step=0):
    global r_; r_ = np.random.default_rng(3); n, f = noise(H, W, 90, 3, 5) - .5, noise(H, W, 4, 2, 8) - .5; img = ramp(clamp(.72 + .24 * n + .10 * f), [(0, 'e8d8b4'), (1, 'fffaec')])
    m = (YY > 34) & (YY < 208) & (XX > 56) & (XX < 664); hatch(img, m, 'f8e0a0', 9, .55, .6); hatch(img, YY >= 208, 'b8dca0', 8, .7)
    pen(img, [(56, 208), (56, 34), (664, 34), (664, 208)], 1.8); pen(img, [(4, 208), (716, 208)], 1.8); pen(img, [(40, 40), (360, 2), (680, 40)], 1.8); hatch(img, (YY < 34) & (YY > 40 - (320 - np.abs(XX - 360)) * .118), 'e8a070', 7, .75)                                                    # the house and its roof
    for x in (120, 214): pen(img, ring(x, 88, 24, 26), 1.4); hatch(img, np.hypot((XX - x) / 22, (YY - 88) / 24) < 1, 'a4d4ec', 6, .7); pen(img, [(x, 62), (x, 114)], 1.1); pen(img, [(x - 24, 88), (x + 24, 88)], 1.1)
    # the stairs, so easy that nobody needs to hold on
    P = [(436, 208)]; [P.extend([(P[-1][0], P[-1][1] - 15), (P[-1][0] + 17, P[-1][1] - 15)]) for _ in range(7)]; pen(img, P, 1.5); q = np.zeros_like(XX, bool)
    for i in range(7): q |= (XX > 436 + 17 * i) & (XX < 556) & (YY > 193 - 15 * i) & (YY < 208)
    hatch(img, q, 'd8b4e4', 7, .65)
    if step < 4: himself(img)
    # what somebody asks about
    if step < 2:
        for b in (286, 372): pen(img, [(b, 34), (b, 46)], 1.3); q = (np.abs(XX - b) < 4 + (YY - 46) * .55) & (YY > 46) & (YY < 64); hatch(img, q, 'f8c840', 5, .95, .85); pen(img, [(b - 14, 64), (b - 9, 50), (b, 45), (b + 9, 50), (b + 14, 64), (b - 14, 64)], 1.5, 'b07818'); pen(img, ring(b, 67, 2.6, 2.6, 8), 1.4, 'b07818')
    else:
        for b in (286, 372): [pen(img, [(b + 8 * np.cos(t), 54 + 8 * np.sin(t)), (b + 16 * np.cos(t), 54 + 14 * np.sin(t))], 1.3, 'e0a030') for t in np.arange(8) * .785]                  # plop
    c = 390; q = ((np.abs(XX - c) < 17) & (YY > 160) & (YY < 200)) | ((np.abs(XX - c) < 25) & (YY > 180) & (YY < 200)); hatch(img, q, '6cbcb0', 6, .8); pen(img, [(c - 17, 180), (c - 17, 160), (c + 17, 160), (c + 17, 180), (c + 25, 180), (c + 25, 202), (c - 25, 202), (c - 25, 180), (c - 17, 180)], 1.5, '2c7470'); [pen(img, [(c + d, 202), (c + d, 208)], 1.5, '2c7470') for d in (-20, 20)]
    if step > 2: [pen(img, [(c - 32, 152 + a), (c + 32, 206 - a)], 2.6, '7c3c9c', 1.6) for a in (0, 54)]
    if step > 0:                                                    # the second one is asleep
        g = 300; hatch(img, (np.abs(XX - g) < 11) & (YY > 176) & (YY < 207), '6484c4', 6, .85); pen(img, [(g - 11, 207), (g - 11, 178), (g + 11, 178), (g + 11, 207), (g - 11, 207)], 1.4); hatch(img, np.hypot(XX - g + 5, YY - 168) < 10, 'c0c4d0', 5, .85); pen(img, ring(g - 5, 168, 10, 10, 14), 1.4); pen(img, [(g - 11, 168), (g - 6, 170)], 1.1); pen(img, [(g - 16, 160), (g + 6, 156)], 2.2); [pen(img, [(g + 10 + 9 * i, 154 - 11 * i), (g + 17 + 10 * i, 154 - 11 * i), (g + 10 + 9 * i, 162 - 12 * i), (g + 18 + 10 * i, 162 - 12 * i)], 1.2, '5c70b0', .3) for i in range(3)]
    finish(img, 'toldplan', .15, .02)


# ---------------------------------------------------------------- what stands there

def cake(seed=1):
    """There was no reason for a cake. It is there all the same."""
    def paint(c): c.hull((0, 3, 0), drum(1.6, 26, 26), 'doorp'); c.hull((0, 13, 0), drum(9, 21, 26), 'cakep'); c.hull((0, 22, 0), drum(2.4, 22, 26), 'icep'); c.hull((0, 31, 0), drum(8, 14, 24), 'cakep'); c.hull((0, 39, 0), drum(2.2, 15, 24), 'icep'); c.blob((0, 45, 0), 4.6, 'yelp')
    return 60, 64, 16, 16, paint, None


def door(seed=1):
    """A door that is already open."""
    def paint(c): [c.hull((x, 34, 0), slab(3, 34, 3, 1), 'yelp') for x in (-19, 19)]; c.hull((0, 69, 0), slab(23, 3, 4, 1), 'yelp'); c.hull((27, 33, 12), slab(3, 32, 15, 1), 'doorp'); c.blob((23, 32, 22), 2.6, 'yelp')
    return 84, 86, 18, 10, paint, None


low.PLACES |= {'toldplan': ('f0e4c4', 'fff8e4', '4c5c8c', '8c94b4', [(cake, 252, .40), (cake, 660, .62), (door, 712, 1.1)])}


def sheet(g):
    """Paper, green strokes for the ground, and the pencil has been sharpened in between."""
    xx, yy = g['xx'], g['yy']; img = g['pick'](.55 + .24 * (g['mid_'] - .5) + .16 * (g['fine'] - .5) + .1 * g['pool'], 'e4d4b0', 'f4e8c8', 'fcf4dc', 'fffaec'); s = ((xx * .5 + yy * 1.4 + 5 * np.sin(xx * .05)) / 9) % 1; k = (yy < g['line'] + 14) | (g['mid_'] > .54); q = (s < .5) & k; img[q] = img[q] * .45 + C('a4d090') * .55; q = (s < .12) & k; img[q] = C('78b070'); return img


low.FLOORS |= dict(toldplan=sheet); low.FRONTS |= dict(toldplan=lambda s, r, a, b: [s.heap(x, 212, 104, 38, [(0, 'c8a878'), (.55, 'ecd8a8'), (1, 'fff8e0')], int(x)) for x in (0, 720)]); low.NEAR |= dict(toldplan=('c8a878', 'ecd8a8')); low.RAYS |= dict(toldplan=('fffce8', 90, 4, 74, 6)); SHADE = '6470a0'; MORE = ('', 'asleep', 'nobells', 'nochair', 'bare')


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    for i in (1, 2, 3, 4): far_toldplan(i); shutil.move(f'{here}/toldplan_far.png', f'{here}/toldplan_{MORE[i]}_far.png')
    far_toldplan()


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE, *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('toldplan') if t == 'far' else ground('toldplan') if t == 'ground' else getattr(low, t)('toldplan'); t == 'mid' and pencil.asset('toldplan_mid')
