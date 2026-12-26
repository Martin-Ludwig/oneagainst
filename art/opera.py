"""What the figures of the Mute Opera have in common: plush, gold, and speech bubbles with nothing in them."""
import numpy as np
from dusk import GLOW, INK, R, SHINE, SOFT, axes, disc, drum, pose, sheet, sleepy
from raster import bezier, hexc, rot

STAGE = SOFT | {
    'plush':  (R('4c1034', '841c44', 'c0304c', 'ec6460', 'ffb494'), .1, .04),
    'violet': (R('301458', '542484', '8440bc', 'b874e8', 'ecc0ff'), .3, .04),
    'cream':  (R('8c6c84', 'c8a8a8', 'f0dcc0', 'fff8e4', 'ffffff'), .2, .08),
    'skin':   (R('84445c', 'c47c74', 'f0b494', 'ffdcbc', 'fff8e8'), .1, .06),
    'boa':    (R('a03c84', 'd868ac', 'ff9cd4', 'ffd0ec', 'ffffff'), .1, .12),
    'boot':   (R('140c28', '281844', '443068', '6c549c', 'a494d8'), .5),
    'wood':   (R('4c2834', '845040', 'c08858', 'e8c08c', 'fff0c8'), .1),
    'bubble': (R('c0b4d8', 'e4dcf0', 'fcf8ff', 'ffffff'), .1, .2),
    'dark':   (R('100820', '20102f', '38204c'), .1),
    'lamp':   (R('ffd060', 'fff0a8', 'ffffff'), 'glow'),
}


def bubble(c, at, r, tail=(-1, -1)):
    """A speech bubble that faces the viewer. Nothing is in it, because nothing can be heard."""
    if r < .8: return
    F = np.linalg.inv(c.V @ c.world); g = lambda x, y, z=0.: np.array(at, float) + F @ np.array([x, y, z], float)
    c.blob(g(0, 0), (r * 1.4, r, 1.6), 'bubble', R=F); c.tube([g(tail[0] * r * .7, tail[1] * r * .6), g(tail[0] * r * 1.3, tail[1] * r * 1.35)], [r * .3, .6], 'bubble', new=False)


def lash(c, hand, a, k, mat, end, size=1., long=36.):
    """A soft whip in a hand. a: where it points, k: 0 hangs in loops, 1 is stretched."""
    D = rot('z', a); g = lambda v: hand + D @ np.array(v, float); n = 24
    line = [g((4 + long * t * (.5 + .5 * k), (1 - k) * (8 * np.sin(t * 8.4) - 6 * t) - 3 * k * np.sin(3.1 * t), (1 - k) * 7 * np.cos(t * 8.4))) for t in np.linspace(0, 1, n)]
    for i in range(0, n - 1, 3): c.tube(line[i:i + 4], [2.5 * size], mat, new=i % 6 == 0)
    c.blob(line[-1], (3.2 + k) * size, end); return line[-1]
