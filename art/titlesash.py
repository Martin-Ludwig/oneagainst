"""The titles of the court: a small sash that hangs below a name. unmoved: a rock, served: two plates, punctual: a clock, wellfed: a biscuit with a bite."""
import raster
import numpy as np
from raster import hexc

W, H, OX, OY = 45, 17, 22, 0


def draw(p):
    a = raster.empty(H, W); Y, X = raster.units(H, W); X = X - 22.; m, l, d = dict(unmoved=('5c307c', '8c58b0', '34184c'), served=('24848c', '4cb8b4', '145058'), punctual=('3c4c8c', '6c80bc', '242c60'), wellfed=('9c7424', 'd4a83c', '5c3c14'))[p['title']]
    y0 = 3 + 2.6 * (X / 20) ** 2 * -1 + 3.4; put = lambda q, c: a.__setitem__(q, (*[int(c[i:i + 2], 16) for i in (0, 2, 4)], 255)); body = lambda g: (np.abs(X) < 21 + g) & (Y > y0 - 1 - g) & (Y < y0 + 6 + g) & ~((np.abs(X) > 17 - g) & (np.abs(Y - y0 - 2.5) < (np.abs(X) - 17 - g)))
    put(body(1), '1c1430'); put(body(0), m); put(body(0) & (Y < y0 + .6), l); put(body(0) & (Y > y0 + 4.4), d); r = np.hypot(X, Y - 8); put(r < 8.2, '1c1430'); put(r < 7.2, 'f4cc50'); put(r < 6, 'fff4dc'); t, k = p['title'], '3c2c50'
    if t == 'unmoved': put((Y < 12) & (Y > 4 + np.abs(X + .6) * 1.1) & (r < 6), '6c7898'); put((Y < 12) & (Y > 4 + np.abs(X + .6) * 1.1) & (r < 6) & (X < -.5), 'a8b4cc'); put((np.abs(Y - 12) < .6) & (np.abs(X) < 4), k)
    if t == 'served': [put(np.hypot((X - x) / 3.4, (Y - y) / 2.2) < 1, c) for x, y, c in ((0, 10.4, '3c5898'), (0, 9.8, 'a8c4ec'), (0, 6.6, '3c5898'), (0, 6, 'a8c4ec'))]
    if t == 'punctual': put((np.abs(r - 4.6) < .6), k); put((np.abs(X) < .6) & (Y > 4) & (Y < 8.6), k); put((np.abs(Y - 8) < .6) & (X > -.5) & (X < 3), k)
    if t == 'wellfed': put(r < 4.8, 'a86c2c'); put(r < 4, 'e4b46c'); [put((np.floor(X) == x) & (np.floor(Y) == y), '7c4818') for x, y in ((-2, 7), (0, 9), (-1, 11), (1, 6))]; put(np.hypot(X - 4, Y - 5) < 3, 'fff4dc')
    return a, None, None


def frames(): return {t: [dict(title=t)] for t in ('unmoved', 'served', 'punctual', 'wellfed')}
