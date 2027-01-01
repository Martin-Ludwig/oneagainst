"""What the last minute of Thursday needs on the way and on the screen: the little Hopper on the hour hand, pictures for a line and for three moments, small doors, and what is kept in the galley."""
import raster
import numpy as np
from lampbits import art
from boardbits import hopper_at

D_ = '1c2434'


def bar(x0, y0, x1, y1, w, c): d = np.hypot(x1 - x0, y1 - y0) or 1; a, b = (y1 - y0) / d * w / 2, -(x1 - x0) / d * w / 2; return ('polygon', (x0 + a, y0 + b, x1 + a, y1 + b, x1 - a, y1 - b, x0 - a, y0 - b), c)
def framed(ops, on=True): return [('ellipse', (0, 0, 28, 28), D_), ('ellipse', (1.6, 1.6, 26.4, 26.4), 'fff8e0' if on else '94a0b4')] + ops


def handseat(p):
    """He sits on the hour hand and is the first for whom it is Friday. The fat end of the hand hides his feet."""
    W, H = 150, 148; a = hopper_at(W, H, 78, 120, p['i'], 88); a[110 * raster.FINE:] = 0; b = art(W, H, [('polygon', (8, 118, 40, 94, 40, 106, 146, 106, 146, 130, 40, 130, 40, 142), D_), ('polygon', (13, 118, 37, 99, 37, 109, 143, 109, 143, 127, 37, 127, 37, 137), '4c5484'), ('polygon', (13, 118, 37, 99, 37, 109, 143, 109, 143, 114, 37, 114, 30, 118), '8c94c8'), ('ellipse', (118, 108, 138, 128), D_), ('ellipse', (121, 111, 135, 125), 'fcd468')]); g = b[..., 3] > 0; a[g] = b[g]; return a, None, None


def turn(p):
    """One picture of the line above The Pile, 28x28: 0 a strike, 1 the big move, 2 a rest. stumble: two alike."""
    k = p['k']; o = [[bar(7, 21, 19, 9, 5, D_), bar(7, 21, 19, 9, 2.6, '78b4e0'), bar(6, 15, 13, 22, 4, D_), bar(6, 15, 13, 22, 1.8, 'fcd468')], [('polygon', tuple(v for i in range(16) for v in (14 + (11 if i % 2 == 0 else 5.4) * np.sin(i * .3927), 14 - (11 if i % 2 == 0 else 5.4) * np.cos(i * .3927))), 'c8641c'), ('ellipse', (8.6, 8.6, 19.4, 19.4), 'fcd468')], [bar(10.4, 7, 10.4, 21, 5, '4c70a8'), bar(17.6, 7, 17.6, 21, 5, '4c70a8')]][k]; return art(28, 28, framed(o) if not p.get('x') else [('ellipse', (0, 0, 28, 28), 'c8641c'), ('ellipse', (2.4, 2.4, 25.6, 25.6), 'fff8e0')] + o), None, None


def moment(p):
    """One of the three moments of the finale, 28x28: 0 breakfast, 1 rain, 2 landing. gone: somebody has fetched it."""
    on = not p.get('gone'); c = lambda a: a if on else '5c6880'
    o = [[('ellipse', (4, 13, 21, 24), D_), ('ellipse', (18, 13, 25, 21), D_), ('ellipse', (19.6, 14.6, 23, 19), 'fff8e0' if on else '94a0b4'), ('ellipse', (5.6, 13.4, 19.4, 22.4), c('e08c4c')), ('ellipse', (5.6, 13, 19.4, 17), c('7c4c2c')), bar(10, 11, 11, 5, 1.8, c('94a0b4')), bar(15, 11, 16, 5, 1.8, c('94a0b4'))],
         [('ellipse', (5, 5, 16, 15), D_), ('ellipse', (11, 4, 23, 15), D_), ('ellipse', (6.4, 6.4, 15, 13.6), c('94b4dc')), ('ellipse', (12.4, 5.4, 21.6, 13.6), c('b4ccec')), *[bar(x, 17, x - 2, 23, 2.2, c('3c80c0')) for x in (9, 14.6, 20)]],
         [('polygon', (4, 8, 13, 9, 21, 15, 22, 19, 14, 18, 7, 14), D_), ('polygon', (6, 9.6, 12.6, 10.6, 19.4, 15.6, 20, 17.4, 14.4, 16.4, 8, 13), c('e0a040')), ('ellipse', (14, 12, 17.4, 15.4), c('a0d8f0')), bar(4, 23, 24, 23, 2.4, c('5c8c4c')), bar(3, 5, 7, 7, 1.8, c('94a0b4')), bar(9, 4, 13, 7, 1.8, c('94a0b4'))]][p['k']]; return art(28, 28, framed(o, on)), None, None


def cupboard(p):
    """A door on the stairs. ajar: a meadow in the rain, a small roof far away and somebody who waves. after: a broom cupboard."""
    W, H = 92, 118; o = [('rectangle', (8, 4, 84, 116), D_), ('rectangle', (11, 7, 81, 116), 'a8784c'), ('rectangle', (17, 13, 75, 116), D_)]
    if p['after']: o += [('rectangle', (19, 15, 73, 114), '3c3048'), bar(34, 24, 38, 88, 4, 'dca868'), ('polygon', (30, 86, 46, 86, 50, 108, 28, 108), 'e0b858'), ('rectangle', (30, 86, 46, 90), '4c8c88'), bar(58, 30, 56, 92, 3.6, 'a87448'), ('polygon', (48, 92, 64, 92, 66, 108, 46, 108), '94a8c8'), ('rectangle', (19, 32, 73, 35), '7c5c4c'), ('ellipse', (60, 20, 70, 32), '5c9c94')]
    else:
        o += [('rectangle', (19, 15, 73, 72), '94b0c8'), ('polygon', (19, 64, 46, 58, 73, 64, 73, 114, 19, 114), '7cb068'), ('polygon', (19, 88, 73, 80, 73, 114, 19, 114), '94c47c'), ('rectangle', (43, 55, 55, 65), 'f0e4d0'), ('polygon', (40, 56, 49, 47, 58, 56), 'c03838'), ('rectangle', (47.4, 59, 50.6, 65), '6c4838'), ('ellipse', (33, 60, 36.4, 63.4), 'd8a478'), ('rectangle', (32.6, 63, 36.8, 70), '5c7cb0'), bar(36, 64, 39.6 + p['w'], 59 - p['w'] * .4, 1.8, '5c7cb0')]
        o += [bar(22 + (i * 17) % 50, 18 + (i * 23 + 6 * p['w']) % 88, 20 + (i * 17) % 50, 25 + (i * 23 + 6 * p['w']) % 88, 1.2, 'dcf0fc') for i in range(16)]
        o += [('polygon', (19, 15, 30, 21, 30, 116, 19, 114), D_), ('polygon', (17, 13, 28.4, 22, 28.4, 116, 17, 116), '64708c'), ('ellipse', (23.6, 66, 27.4, 70), 'fcd468')]
    return art(W, H, o), None, None


def tea(p):
    """A cup of tea that has been hot since Thursday."""
    o = [('ellipse', (6, 40, 58, 52), D_), ('ellipse', (8, 41, 56, 50), 'dce8f0'), ('ellipse', (42, 22, 60, 40), D_), ('ellipse', (46, 26, 56, 36), 'dce8f0'), ('polygon', (12, 20, 50, 20, 44, 46, 18, 46), D_), ('polygon', (14, 22, 48, 22, 42.6, 44, 19.4, 44), '68b8b0'), ('polygon', (14, 22, 22, 22, 24, 44, 19.4, 44), 'a4e0d4'), ('ellipse', (12, 15, 50, 26), D_), ('ellipse', (14, 16.6, 48, 24.4), 'ecf8f4')]
    o += [('ellipse', (17, 18, 45, 23.6), 'c87c3c')] + [bar(24 + 7 * i + 2 * np.sin(p['i'] * 1.6 + i), 14, 26 + 7 * i - 2 * np.sin(p['i'] * 1.6 + i), 5, 2.4, 'e4ecf8') for i in range(3)] if not p['empty'] else [('ellipse', (18, 18, 44, 23.6), 'b4d8d0'), ('polygon', (27, 21, 33, 20, 35, 22, 29, 23), 'a86c3c')]
    return art(66, 56, o), None, None


def eyes(p):
    """The small door behind the big clock with two eyes behind it."""
    o = [('rectangle', (0, 0, 40, 48), D_), ('rectangle', (3, 3, 37, 48), 'a86c3c'), ('rectangle', (7, 7, 33, 48), '141028')]
    if not p['shut']: o += [('ellipse', (10, 18, 19, 29), 'fff8e0'), ('ellipse', (21, 18, 30, 29), 'fff8e0'), ('ellipse', (13, 21, 17.6, 27), D_), ('ellipse', (24, 21, 28.6, 27), D_)]
    return art(40, 48, o), None, None


def oldsalt(p):
    """The salt beside the pot."""
    return art(26, 36, [('polygon', (4, 12, 22, 12, 24, 35, 2, 35), D_), ('polygon', (6, 13, 20, 13, 21.6, 33, 4.4, 33), 'f8fcff'), ('polygon', (15, 13, 20, 13, 21.6, 33, 16, 33), 'b4c8dc'), ('ellipse', (3, 2, 23, 16), D_), ('ellipse', (5, 3.6, 21, 14), '94a8c0'), *[('ellipse', (x, y, x + 2, y + 2), D_) for x, y in ((9, 6), (12.4, 5), (15.6, 6))], ('rectangle', (8, 20, 14, 28), '6c98d8')]), None, None


def minute(p):
    """The minute that Tau and Riva would take twice, a small picture for the galley, 58x46: 0 the landing, 1 the first breakfast, 2 the feast."""
    o = [('rectangle', (0, 0, 58, 46), D_), ('rectangle', (2, 2, 56, 44), 'c08850'), ('rectangle', (2, 2, 56, 4), 'f0c080'), ('rectangle', (5, 5, 53, 41), D_)]
    if p['k'] == 0: o += [('rectangle', (6, 6, 52, 40), '94c8e0'), ('polygon', (6, 32, 28, 28, 52, 33, 52, 40, 6, 40), '78a858'), ('polygon', (17, 13, 31, 13, 42, 23, 42, 30, 27, 29, 18, 22), D_), ('polygon', (18.6, 14.6, 30.4, 14.6, 40.4, 24, 40.4, 28.4, 27.6, 27.4, 19.6, 21), 'dcb488'), ('ellipse', (31, 18, 37, 24), 'ecfcff'), bar(10, 9, 17, 14, 2, 'ffffff'), bar(9, 16, 17, 20, 2, 'ffffff'), ('polygon', (30, 30, 45, 31, 49, 35, 27, 34), 'a87c50')]
    elif p['k'] == 1: o += [('rectangle', (6, 6, 52, 40), 'fce0a8'), ('rectangle', (6, 31, 52, 40), 'a86c44'), ('rectangle', (6, 31, 52, 33), 'e0a878'), ('rectangle', (22, 9, 36, 20), D_), ('rectangle', (23.4, 10.4, 34.6, 18.6), 'a4d8f0'), *[q for x in (17, 41) for q in (('polygon', (x - 8, 25, x + 8, 25, x + 5, 33, x - 5, 33), D_), ('polygon', (x - 6.4, 26, x + 6.4, 26, x + 4, 31.8, x - 4, 31.8), '68b8b0' if x < 20 else 'f0a058'), bar(x, 23, x + 1, 19, 1.6, 'ffffff'))]]
    else: o += [('rectangle', (6, 6, 52, 40), '2c3468'), *[('ellipse', (7 + 9 * i, 9 + (i % 2) * 2, 13 + 9 * i, 15 + (i % 2) * 2), ('fcd468', 'f0a0b8', '8ce0c8')[i % 3]) for i in range(5)], ('polygon', (6, 30, 52, 30, 52, 40, 6, 40), 'c88c54'), ('rectangle', (6, 30, 52, 32), 'f0c48c'), *[('ellipse', (9 + 9 * i, 25, 16 + 9 * i, 30.6), 'fffaf0') for i in range(5)], *[('ellipse', (9 + 9 * i, 18, 16 + 9 * i, 25), ('d8a478', '8c5838', 'f0ccac', 'b8cce0', 'fcd468')[i]) for i in range(5)]]
    return art(58, 46, o), None, None


ALL = [('handseat', handseat, dict(idle=[dict(i=i) for i in range(6)]), 150, 148, 75, 4), ('turn', turn, dict(idle=[dict(k=0)], big=[dict(k=1)], rest=[dict(k=2)], idle_x=[dict(k=0, x=1)], big_x=[dict(k=1, x=1)], rest_x=[dict(k=2, x=1)]), 28, 28, 14, 14), ('moment', moment, dict(idle=[dict(k=0)], rain=[dict(k=1)], landing=[dict(k=2)], idle_gone=[dict(k=0, gone=1)], rain_gone=[dict(k=1, gone=1)], landing_gone=[dict(k=2, gone=1)]), 28, 28, 14, 14), ('weddingdoor', cupboard, dict(idle=[dict(after=0, w=w) for w in (0, 1, 2, 1)], after=[dict(after=1, w=0)]), 92, 118, 46, 2), ('hottea', tea, dict(idle=[dict(empty=0, i=i) for i in range(4)], after=[dict(empty=1, i=0)]), 66, 56, 33, 4), ('clockeyes', eyes, dict(idle=[dict(shut=0), dict(shut=0), dict(shut=0), dict(shut=1)]), 40, 48, 20, 0), ('oldsalt', oldsalt, dict(idle=[dict()]), 26, 36, 13, 1), ('minutetwice', minute, dict(idle=[dict(k=0)], breakfast=[dict(k=1)], feast=[dict(k=2)]), 58, 46, 29, 0)]
