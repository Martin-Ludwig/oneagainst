"""What the figures of the Dusk Rooftops have in common: night in pieces, soft wool and a cap to sleep in."""
import numpy as np
from clock import METAL, R, axes, disc, drum, pose, sheet
from raster import bezier, hexc, rot

GLOW = hexc('8c6cd8')   # what is left of the evening

SOFT = METAL | {
    'night':  (R('0c1030', '182050', '283878', '4458ac', '8c9cec'), .2, .04),
    'star':   (R('8cb4f0', 'd8ecff', 'ffffff'), 'glow'),
    'cap':    (R('3c1c5c', '64308c', '9450bc', 'c484e0', 'f0c8f8'), .2, .06),
    'fluff':  (R('9088b0', 'c4c0d8', 'ece8f0', 'ffffff', 'ffffff'), .1, .1),
    'white':  (R('6c6494', 'a8a4c8', 'dcdcec', 'f8f8fc', 'ffffff'), .2, .08),
    'gold':   (R('4c2834', '8c4c30', 'd09038', 'f8cc58', 'fff8c0'), .7),
}
INK, SHINE = hexc('1c1230'), hexc('ffffff')


def nightcap(c, top, T, r, droop, mat='cap', size=1.):
    """A long cap with a tassel. top: where it sits, T: how the head is turned, droop: 0 stands up, 1 hangs."""
    f = lambda v: np.array(top, float) + T @ (np.array(v, float) * size)
    c.hull(f((0, .6, 0)), drum(1.8 * size, r * 1.02, 16), 'fluff', R=T)
    pts = bezier([f((0, 1, 0)), f((-1, 11 - 2 * droop, 0)), f((-9, 14 - 8 * droop, 1)), f((-15 - 2 * droop, 9 - 16 * droop, 3))], 9)
    c.tube(pts, [r * .92, r * .74, r * .46, r * .22], mat); c.blob(pts[-1], 3.2 * size, 'fluff')


def eye(c, at, kind, w=3, h=5, iris=INK):
    """An eye as a few pixels: open, fierce, shut or tired."""
    if kind == 'shut':
        c.dot(at, w + 2, 1, INK, dy=1); c.dot(at, 1, 1, INK, dx=-(w // 2) - 1); c.dot(at, 1, 1, INK, dx=w // 2 + 1); return
    c.dot(at, w, h, iris); c.dot(at, 1, 2, SHINE, dx=-1, dy=-1)
    if kind == 'fierce': c.dot(at, w + 2, 1, INK, dy=-h // 2)
    if kind == 'tired': c.dot(at, w + 2, 2, INK, dy=-h // 2 + 1)


def sleepy(c, at, n, mat='star'):
    """Small Z that rise from someone asleep; n says how far they are."""
    up = c.toward(4)
    for i in range(3):
        t = (n + i * .34) % 1; s = 1.6 + 2.4 * t; p = np.array(at, float) + up
        X, Y = (np.linalg.inv(c.V @ c.world) @ np.array(v, float) for v in ((1, 0, 0), (0, 1, 0)))
        o = p + Y * (4 + 20 * t) + X * (3 + 9 * t + 2 * np.sin(6 * t))
        for a, b in (((-1, 1), (1, 1)), ((1, 1), (-1, -1)), ((-1, -1), (1, -1))): c.tube([o + (X * a[0] + Y * a[1]) * s, o + (X * b[0] + Y * b[1]) * s], [.7], mat)
