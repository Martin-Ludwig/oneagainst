"""What hangs and glows in the last act of the saga: the lamp over the ring with its light, small lamps on the edge of the ring, and eyes that glow in the dark. Plain flat pictures."""
import raster
import numpy as np
from PIL import Image, ImageDraw


def art(w, h, ops, k=4):
    """ops: shapes on a picture k times as large, made small without soft edges."""
    F = raster.FINE; im = Image.new('RGBA', (w * k * F, h * k * F)); d = ImageDraw.Draw(im); K = k; k *= F
    for f, P, c in ops: q = [x * k for x in P]; c = tuple(int(c[i:i + 2], 16) for i in range(0, len(c), 2)); getattr(d, f)(q, fill=c if len(c) == 4 else (*c, 255))
    return raster.painted(np.array(im)[K // 2::K, K // 2::K], F)


def lamp(p):
    """The lamp that swings: an open tin shade on a chain. side: -1 over the heroes, 1 over the foe. (120x84, the chain begins at the middle of the top.)"""
    a = np.radians(24 * p['side']); u, v = np.sin(a), np.cos(a); q = lambda x, y: (60 + u * y + v * x, v * y - u * x); P = lambda *z: [t for x, y in z for t in q(x, y)]; ops = []
    for y in range(0, 40, 5): ops += [('polygon', P((-1.8, y), (1.8, y), (1.8, y + 3.6), (-1.8, y + 3.6)), '10122a'), ('polygon', P((-.8, y), (.8, y), (.8, y + 3.6), (-.8, y + 3.6)), 'a8b4d0')]
    ops += [('polygon', P((-6, 38), (6, 38), (21, 58), (-21, 58)), '10122a'), ('polygon', P((-5, 40), (5, 40), (18, 56.6), (-18, 56.6)), '247c80'), ('polygon', P((-5, 40), (-1, 40), (-7, 56.6), (-18, 56.6)), '6cc8c0'), ('polygon', P((-20, 57), (20, 57), (20, 60.4), (-20, 60.4)), 'e0b044')]
    x, y = q(0, 64); ops += [('ellipse', (x - 8.6, y - 6, x + 8.6, y + 8.4), '10122a'), ('ellipse', (x - 7, y - 4.6, x + 7, y + 7), 'ffd868'), ('ellipse', (x - 4, y - 2.6, x + 3, y + 4), 'fffbe0')]; return art(120, 84, ops), None, None


def cone(p):
    """Its light, 160x150, to be drawn with half of its strength below the lamp: wide at the bottom, an oval on the ground."""
    Y, X = raster.units(150, 160); X = X - 80.; a = raster.empty(150, 160)
    for w, al in ((1., 46), (.72, 66)): m = ((np.abs(X) < (13 + (Y / 132) * 60) * w) & (Y < 132)) | (np.hypot(X / (73 * w), (Y - 132) / (15 * w)) < 1); a[m] = (255, 232, 156, al)
    return a, None, None


def small(p):
    """A lamp on the edge of the ring, 24x30: out or on."""
    on = p['on']; o = [('polygon', (6, 10, 18, 10, 20, 26, 4, 26), '10122a'), ('polygon', (7.4, 11, 16.6, 11, 18.4, 24.6, 5.6, 24.6), 'ffd060' if on else '3c4468'), ('polygon', (9, 12, 13, 12, 13, 23, 8, 23), 'fffbe0' if on else '5c6890'), ('rectangle', (4, 7, 20, 10.4), '10122a'), ('rectangle', (5.4, 7.6, 18.6, 9.4), 'e0b044'), ('rectangle', (3, 25, 21, 29), '10122a'), ('rectangle', (4.4, 26, 19.6, 28), 'e0b044'), ('ellipse', (8, .6, 16, 8), '10122a'), ('ellipse', (10, 2.6, 14, 6.6), 'e0b044')]; return art(24, 30, o), None, None


def eyes(p):
    """Two eyes in the dark, 44x20, over the eyes of whoever stands there. n: 1 awake, 2 a big one comes, 3 just before."""
    n = p['n']; r = (4.4, 5.6, 7)[n - 1]; o = []
    for x in (11, 33): o += [('ellipse', (x - r - 2.4, 10 - r - 2.4, x + r + 2.4, 10 + r + 2.4), ('ffb04048', 'ff983070', 'ff7c2090')[n - 1]), ('ellipse', (x - r, 10 - r, x + r, 10 + r), ('f8c858', 'fcb040', 'fc9430')[n - 1]), ('ellipse', (x - r * .56, 10 - r * .56, x + r * .56, 10 + r * .56), 'fffbd8')]
    return art(44, 20, o), None, None


# name, draw, frames, W, H, OX, OY: where it is held
ALL = [('swing_lamp', lamp, dict(idle=[dict(side=s) for s in (-1., -.6, 0., .6, 1., .6, 0., -.6)], heroes=[dict(side=-1.)], foe=[dict(side=1.)]), 120, 84, 60, 84), ('lamp_cone', cone, dict(idle=[{}]), 160, 150, 80, 18), ('ring_lamp', small, dict(idle=[dict(on=True)], out=[dict(on=False)]), 24, 30, 12, 1), ('glow_eyes', eyes, dict(idle=[dict(n=1)], glows=[dict(n=2)], bright=[dict(n=3), dict(n=2)]), 44, 20, 22, 10)]


def door(p):
    """The second door in the galley, 48x50. what: shut, or who is behind it today: cake, dance, lamps, or the little Hopper, who looks out at last."""
    from smalls import draw, frames as F, OX as X0, OY as Y0, H as H0
    w = p['what']; o = [('rectangle', (3, 2, 33, 47), '10122a'), ('rectangle', (5, 4, 31, 46), '7c5038' if w == 'shut' else 'ffe49c')]
    if w == 'shut': o += [('rectangle', (5, 4, 7, 46), 'b47c50'), ('rectangle', (9, 8, 27, 23), '4c2c24'), ('rectangle', (10, 9, 27, 23), '94643f'), ('rectangle', (9, 27, 27, 43), '4c2c24'), ('rectangle', (10, 28, 27, 43), '94643f'), ('ellipse', (25, 24, 29, 28), 'fcd870')]
    else: o += [('rectangle', (5, 4, 31, 20), 'fff4c8'), ('polygon', (33, 2, 45, 5, 45, 50, 33, 47), '10122a'), ('polygon', (34, 4, 43, 7, 43, 48, 34, 45), 'a87048'), ('ellipse', (39, 26, 42, 29), 'fcd870')]
    if w in ('cake', 'dance', 'lamps'): o += [('line', (5, 7, 18, 11), 'c87c30'), ('line', (18, 11, 31, 7), 'c87c30')] + [('polygon', (x, y, x + 4, y, x + 2, y + 4), c) for x, y, c in ((7, 8, '34a0a0'), (13, 10, 'e8a030'), (20, 10, '8c58b0'), (26, 8, '54985c'))]
    a = art(48, 50, o)

    def put(im, ox, oy, x, y, k):
        q = Image.fromarray(np.asarray(im).astype(np.uint8)); F = raster.FINE; q = np.array(q.resize((int(q.width * k), int(q.height * k)), 0)); X, Y = int((x - ox * k) * F), int((y - oy * k) * F)
        for j in range(q.shape[0]):
            for i in range(q.shape[1]):
                if q[j, i, 3] > 128 and 5 * F <= X + i < 32 * F and 4 * F <= Y + j < 47 * F: a[Y + j, X + i] = q[j, i]
    who = dict(cake=(('a', 11), ('child', 25)), dance=(('farmer', 11), ('e', 25)), lamps=(('b', 18),)).get(w, ()); i = p.get('i', 0)
    for n, (s, x) in enumerate(who): put(draw(F(s)['glad' if w != 'lamps' else 'waves'][(i + n) % 2])[0], X0, H0 - Y0, x, 46 - (2 * ((i + n) % 2) if w == 'dance' else 0), .30)
    if w == 'cake': b = art(48, 50, [('rectangle', (12, 37, 23.9, 45.9), '4c1c3c'), ('rectangle', (13, 41, 22.9, 44.9), 'd4a060'), ('rectangle', (13, 38, 22.9, 40.9), 'fce8f0')] + [('rectangle', (x, 36 - i, x + .9, 36.9 - i), 'f89830') for x in (15, 18, 21)]); m = b[..., 3] > 0; a[m] = b[m]
    if w == 'lamps': b = art(48, 50, [q for x in (6, 25) for q in (('rectangle', (x, 38, x + 5.9, 45.9), '10122a'), ('rectangle', (x + 1, 39, x + 4.9, 44.9), 'ffd060'))]); m = b[..., 3] > 0; a[m] = b[m]
    if w == 'hopper': import bighopper as b; put(b.draw(b.frames()['nods'][i % 2])[0], b.OX, b.H - b.OY, 23, 66, .52)
    return a, None, None


ALL += [('second_door', door, {w: [dict(what=w, i=i) for i in ((0,) if w == 'shut' else (0, 1))] for w in ('shut', 'cake', 'dance', 'lamps', 'hopper')}, 48, 50, 18, 3)]
