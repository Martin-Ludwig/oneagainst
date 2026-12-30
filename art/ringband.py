"""A rubber band at the edge of the ring, between two pins. calm, tight (a costly blow has stretched it), trembles, snaps."""
import numpy as np

W, H, OX, OY = 68, 40, 34, 6


def draw(p):
    a = np.zeros((H, W, 4), np.uint8); Y, X = np.mgrid[0:H, 0:W].astype(float); X -= 34; put = lambda q, c: a.__setitem__(q, (*[int(c[i:i + 2], 16) for i in (0, 2, 4)], 255)); d, w = p['pull'], p['shake']
    y = 16 + d * np.clip(1 - np.abs(X) / 24, 0, 1) ** (.9 if abs(d) > 6 else 2) + w * np.sin(X * .7); m = np.abs(X) < 24; t = 1.4 if abs(d) > 9 else 2.
    put(m & (np.abs(Y - y) < t + 1.1), '3c1810'); put(m & (np.abs(Y - y) < t), 'f49c44' if d < 14 else 'fcc070'); put(m & (np.abs(Y - y + .6) < .7), 'fce0a8')
    for x in (-25, 25): put((np.abs(X - x) < 2.4) & (Y > 11) & (Y < 34), '141c38'); put((np.abs(X - x) < 1.4) & (Y > 11) & (Y < 33), 'a8b8d8'); put((np.abs(X - x + .5) < .6) & (Y > 11) & (Y < 33), 'f4f8ff'); put(np.hypot(X - x, Y - 9) < 5.4, '141c38'); put(np.hypot(X - x, Y - 9) < 4.3, '34a498'); put(np.hypot(X - x + 1.4, Y - 7.6) < 1.5, 'c8f8e8')
    if p['snap']: [put((np.abs(X - x - s * (Y - 2)) < .8) & (Y < 8), 'fff4c0') for x, s in ((-10, -.5), (0, 0), (10, .5))]
    return a, None, None


def frames():
    f = lambda d, w=0., s=False: dict(pull=d, shake=w, snap=s); return dict(calm=[f(3)], tight=[f(9), f(18)], trembles=[f(18, 1.4), f(18, -1.4)], snaps=[f(-12, 0, True), f(-7, 1.2, True), f(5), f(0)])
