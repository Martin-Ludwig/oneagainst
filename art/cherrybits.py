"""What the first morning needs on the way and on the screen: the little Hopper on the cake, stars for what is still new, the two fists of the shared move and its sparks, two heads for two bars."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at


def star(x, y, r, c, r2=None): return ('polygon', tuple(v for i in range(10) for v in (x + (r if i % 2 == 0 else (r2 or r * .46)) * np.sin(i * .6283), y - (r if i % 2 == 0 else (r2 or r * .46)) * np.cos(i * .6283))), c)


def cakeseat(p):
    """He sits on the cake and is the only one who eats of it. His feet are in the cream."""
    W, H = 150, 160; a = hopper_at(W, H, 74, 124, p['i'], 88); a[88 * raster.FINE:] = 0; o = [('ellipse', (14, 138, 136, 156), '1c2434'), ('ellipse', (17, 140, 133, 153), 'dce8f0'), ('rectangle', (30, 96, 120, 146), '1c2434'), ('rectangle', (32, 98, 118, 144), 'f4d0a0'), ('rectangle', (32, 98, 40, 144), 'fce4bc'), ('rectangle', (32, 118, 118, 126), 'f0a058'), ('ellipse', (27, 82, 123, 108), '1c2434'), ('ellipse', (29, 84, 121, 105), 'fffaf4')]
    o += [('ellipse', (28 + 13 * i, 96, 42 + 13 * i, 111 + 4 * (i % 2)), 'fffaf4') for i in range(7)] + [('ellipse', (x - 6, 80, x + 6, 92), '1c2434') for x in (38, 112)] + [('ellipse', (x - 4.4, 81.6, x + 4.4, 90.4), 'f090ac') for x in (38, 112)] + [('polygon', (96, 97, 121, 97, 121, 128, 104, 120), 'ecc088')]
    b = art(W, H, o); m = b[..., 3] > 0; back = b.copy(); g = a[..., 3] > 0; back[g] = a[g]; return back, None, None


def fresh(p):
    """The star on a skill, 18x18. Used up it is only an outline."""
    return art(18, 18, [star(9, 9.6, 8.8, '1c2434', 4.8), star(9, 9.6, 7, 'fcd468' if p['new'] else '4c5870', 3.6)] + ([star(8.2, 8.4, 3.4, 'fffbe0', 1.8)] if p['new'] else [star(9, 9.6, 4.6, '2c3448', 2.4)])), None, None


def rowsign(p):
    """Whether a row is wet or dry, 20x20."""
    return (art(20, 20, [('polygon', (10, 1, 16.4, 11, 3.6, 11), '141c3c'), ('ellipse', (3, 6, 17, 19), '141c3c'), ('polygon', (10, 4, 14.8, 12, 5.2, 12), '4ca0d0'), ('ellipse', (4.8, 7.8, 15.2, 17.4), '4ca0d0'), ('ellipse', (6.6, 11, 9, 14.6), 'e0f8ff')]) if p['wet'] else art(20, 20, [('rectangle', (2, 2, 18, 18), '141c3c'), ('rectangle', (4, 4, 16, 16), 'fff8e0'), *[('rectangle', (6, y, 14 - 2 * (y > 10), y + 1.4), '2c3c70') for y in (6.4, 9.4, 12.4)]])), None, None


def fists(p):
    """The shared move, 62x40: his fist and hers. on: the spark between them."""
    o = []; on = p['on']; T = lambda x: x if p['side'] else 62 - x
    for d, (dk, md, lt, sl) in ((1, ('3c2018', '8c5838', 'c08458', 'fffaf0')), (-1, ('141c30', '8ca0b8', 'e0ecf4', '58687c'))):
        X = lambda *q: tuple(v if i % 2 else (v if d > 0 else 62 - v) for i, v in enumerate(q)); R = lambda a, b, c_, e: (min(a, c_), b, max(a, c_), e)
        if not on: md, lt, sl = '4c5870', '78849c', '64708c'; dk = '1c2434'
        o += [('polygon', X(0, 21, 12, 14, 17, 29, 0, 38), dk), ('polygon', X(0, 23, 11, 17, 15, 27, 0, 36), sl)]; q = X(10, 9, 30, 32); o += [('ellipse', R(*q), dk)]; q = X(12, 11, 28, 30); o += [('ellipse', R(*q), md)]
        for i in range(4): q = X(21, 9.4 + 5.2 * i, 30.4, 15.4 + 5.2 * i); o += [('ellipse', R(*q), dk)]; q = X(22, 10.6 + 5.2 * i, 29.4, 14.4 + 5.2 * i); o += [('ellipse', R(*q), lt)]
        o += [('polygon', X(13, 19, 22, 27, 20, 31, 11, 23), dk), ('polygon', X(14, 20.6, 20.4, 26.6, 19.4, 28.8, 13, 23), md)]
    if on: o += [star(31, 7, 7, '1c2434', 3.4), star(31, 7, 5.6, 'fcd468', 2.4), star(31, 7, 2.6, 'fffbe0', 1.3), ('polygon', (20, 4, 23, 7, 22, 8), 'fce498'), ('polygon', (42, 4, 39, 7, 40, 8), 'fce498')]
    return art(62, 40, o), None, None


def spark(p):
    """One of the fifteen, 10x10."""
    return art(10, 10, [star(5, 5.2, 5, '1c2434', 3), star(5, 5.2, 3.8, 'fcd468' if p['on'] else '4c5870', 2)] + ([('ellipse', (3.8, 3.8, 6, 6), 'fffbe0')] if p['on'] else [])), None, None


def head(p):
    """The head in front of a bar, 40x40: his or hers, as they look on Thursday."""
    import hero, partner
    m, d = (partner, partner.draw_thursday) if p['hers'] else (hero, hero.draw_thursday); a = np.asarray(d(m.frames()['idle'][0])[0]); y, x = np.nonzero(a[..., 3]); F = raster.FINE; t = y.min(); c = int(np.median(x[y < t + 24 * F])); a = a[t:t + (40 if p['hers'] else 38) * F, max(0, c - 20 * F):c + 20 * F]; o = raster.empty(40, 40); o[40 * F - a.shape[0]:, :a.shape[1]] = a; return o, None, None


ALL = [('cakeseat', cakeseat, dict(idle=[dict(i=i) for i in range(6)]), 150, 160, 75, 4), ('fresh', fresh, dict(idle=[dict(new=1)], used=[dict(new=0)]), 18, 18, 9, 9), ('rowsign', rowsign, dict(idle=[dict(wet=1)], dry=[dict(wet=0)]), 20, 20, 10, 10), ('fists', fists, dict(idle=[dict(on=0, side=1)], ready=[dict(on=1, side=1)]), 62, 40, 31, 20), ('spark', spark, dict(idle=[dict(on=0)], lit=[dict(on=1)]), 10, 10, 5, 5), ('barhead', head, dict(idle=[dict(hers=0)], hers=[dict(hers=1)]), 40, 40, 20, 0)]
