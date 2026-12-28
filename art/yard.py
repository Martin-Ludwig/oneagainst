"""What lies about in the Casting Yard: iron, slag, clay, sand and patterns of wood. What glows here is warm and never red, for the red belongs to the cloth."""
from gangway import *

YARD = GANG | {
    'slag':   (R('1c1424', '3c2c3c', '644c58', '94787c', 'd0b4a8'), .15, .05),
    'slag2':  (R('140e1c', '2c2030', '4c3844', '745860', 'a88c8c'), .1, .03),
    'hot':    (R('d86018', 'fc9c30', 'ffcc58', 'fff0a0'), 'glow'),
    'castm':  (R('242840', '484e68', '788098', 'acb4c4', 'eceff4'), .7, .05),     # iron that has just come out of the sand
    'bell':   (R('5c300c', 'a4641c', 'dc9c38', 'fcd070', 'fffce0'), 1.4, .08),
    'plan':   (R('142c6c', '2450a0', '3c78cc', '68a4e8', 'b0d8fc'), .1, .06),
    'plan2':  (R('102458', '1c4088', '3064b4', '5490d8', '98c4f4'), .1, .03),
    'sackc':  (R('503828', '8c6844', 'c09c68', 'e4c894', 'fcecc8'), .1, .06),
    'sackc2': (R('443024', '745438', 'a48050', 'c8a870', 'ecd4a4'), .1, .04),
    'pine':   (R('5c3820', '9c6834', 'd49c54', 'f0c884', 'fff0c4'), .15, .06),
    'shave':  (R('946030', 'd4a058', 'f8d08c', 'fff0c0', 'ffffff'), .1, .10),
    'nightb': (R('141c40', '2c3c6c', '4c6498', '7c98c4', 'c0d8ec'), .3, .05),
    'lampy':  (R('fcb840', 'ffdc78', 'fff4bc', 'ffffff'), 'glow'),
    'leather': (R('3c2018', '6c3c28', '9c6038', 'c88c54', 'ecc088'), .2, .05),
    'clay':   (R('5c3428', '945c44', 'c48c68', 'e4b894', 'fce0c0'), .1, .06),
}
PALE = hexc('f4faff')


def spike(c, a, b, r, mat, new=True): a, b = np.array(a, float), np.array(b, float); c.tube([a, lerp(a, b, .45), b], [r, r * .72, .5], mat, new=new)
def boot(c, p, T, mat='steel', k=1.): c.blob(p + T @ np.array([-1.2, 0, 1.]), (4.8 * k, 2.6 * k, 4.4 * k), mat, R=T)


def curl(c, o, D, r, turns=1.5, mat='shave', a0=0., w=1.5, side=1):
    """A shaving of wood that has rolled itself up."""
    P = [o + D @ np.array([side * (r - r * (1 - t * .72) * np.cos(a0 + t * turns * 6.283)), r * (1 - t * .72) * np.sin(a0 + t * turns * 6.283), 1.2 * t]) for t in np.linspace(0, 1, 17)]; c.tube(P, [w, w, w * .7], mat)
