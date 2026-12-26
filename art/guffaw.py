"""What the people of Guffaw have in common: a fair in daylight, mustard and mint, and three moods that show in the face and in the whole body."""
import numpy as np
from clock import disc, drum
from picnic import PICNIC, facing
from raster import bezier, crag, hexc, ik, lerp, rot, slab
from snow import R
from tide import BASE, Figure, frames as moves, ring, sleepy

FAIR = PICNIC | {
    'mustard': (R('5c3a14', '9c6a20', 'd8a02c', 'f8cc58', 'fff4b8'), .2, .06),
    'mint':    (R('184a50', '34807c', '6cc0a8', 'b4ecd0', 'f4fff0'), .2, .06),
    'paper':   (R('144848', '2c7c6c', '58b48c', 'a4e0b0', 'ecffdc'), .15, .06),       # the wrapper of a firecracker
    'cream':   (R('88745c', 'c4a888', 'f0dcb4', 'fff6dc', 'ffffff'), .15, .09),
    'whip':    (R('8c84ac', 'c4bcd4', 'f0ecec', 'ffffff', 'ffffff'), .25, .1),
    'custard': (R('a47438', 'd8ac60', 'f4d890', 'fff0bc', 'fffcec'), .6, .08),
    'bake':    (R('4c2818', '80481c', 'b87830', 'e4b060', 'fce0a4'), .15, .05),
    'tin':     (R('343c58', '64708c', '9ca8bc', 'd4dce4', 'ffffff'), .9, .05),
    'black':   (R('0c0c20', '1c1c38', '343458', '5c6088', 'a8b0d0'), .5, .02),
    'suit':    (R('14142c', '24264a', '3c4270', '6870a0', 'b4bcdc'), .25, .04),
    'plume':   (R('10182c', '20304c', '385070', '6484a0', 'b0ccdc'), .5, .04),
    'dust':    (R('38305c', '645890', '9888bc', 'c8bce0', 'f4f0ff'), .05, .08),       # the old laugh, once it was a brighter colour
    'dust2':   (R('4c4068', '80709c', 'b4a4c8', 'dcd0e8', 'fffcff'), .05, .08),
    'brocade': (R('4c3010', '84581c', 'bc882c', 'e4b850', 'fce8a8'), .35, .05),
    'beard':   (R('5c5c7c', '9494ac', 'c8c8d0', 'eceae4', 'ffffff'), .1, .1),
    'faded':   (R('28203c', '443858', '685c78', '948aa0', 'd0c8d0'), .05, .05),
    'face':    (R('6c4038', 'a87054', 'dca47c', 'f8d4a8', 'fff4d8'), .15, .06),
    'gold':    (R('6c400c', 'b07818', 'f0b830', 'ffe470', 'fffcd0'), .9, .04),
    'steam':   (R('8c94b4', 'c4ccdc', 'f0f4f8', 'ffffff'), .1, .12),
}
INK, WHITE, BLUSH, DEEP = hexc('1c1230'), hexc('ffffff'), hexc('f4a878'), hexc('6c2c50')
TONES = {'#': INK, 'o': WHITE, '+': hexc('8c7ca0'), '~': DEEP, '*': hexc('e08898'), 'b': BLUSH, 't': hexc('90d8f0')}

EYES = dict(calm=['##', '##', '##', '##'], glad=[' ### ', '#   #', '#   #'], sour=['##   ', ' ### ', '  ## ', '  ## '], shut=['#   #', ' ### '], wide=[' oo ', 'o##o', 'o##o', ' oo '], half=['####', ' ## ', ' ## '])
MOUTHS = dict(calm=['######'], half=['     #', '##### '], glad=['########', '#~~~~~~#', ' #~**~# ', '  ####  '], sour=['  ##   ', '##  ## ', '      #'], shut=['####'], wide=[' ## ', '#~~#', '#~~#', ' ## '], tell=['######', '#~~~~#', '######'])


def stamp(c, p, rows, near=3., flip=False, tones=TONES):
    """Pixels on a surface, one letter each. p is their middle. What stands in front hides them."""
    P = np.linalg.inv(c.V @ c.world); h = len(rows); w = max(map(len, rows)); p = np.array(p, float)
    for j, row in enumerate(rows):
        for i, k in enumerate(row.ljust(w)[::-1] if flip else row.ljust(w)):
            if k != ' ': c.mark(p + P @ np.array([i - w / 2 + .5, h / 2 - j - .5, 0.]), tones[k], near)


def mien(c, left, right, mouth, mood='calm', eyes='', near=3., lips=None):
    """The face that everybody in Guffaw can make: straight, laughing with shut eyes, or crooked."""
    e = eyes or mood; stamp(c, left, EYES[e], near); stamp(c, right, EYES[e], near, flip=True); stamp(c, mouth, lips or MOUTHS[mood], near)


def puff(c, at, n=0., k=1.):
    """Steam: two clouds that leave at the top. Only somebody who is annoyed has them."""
    F = facing(c)
    for s, d in ((-1, 0.), (1, .4)):
        t = (n + d) % 1; q = np.array(at, float) + F[:, 0] * s * (6 + 6 * t) * k + (0, (4 + 9 * t) * k, 0); r = (2.2 + 1.8 * t) * k; c.new(); [c.blob(q + F @ np.array([x * r, y * r, 0]), r * u, 'steam', new=False) for x, y, u in ((0, 0, 1.), (.9 * s, .5, .8), (.1 * s, .9, .7))]


def haha(c, at, n=0., k=1., w=12.):
    """Short strokes beside a head that shakes with laughter."""
    F = facing(c); o = np.array(at, float)
    for s in (-1, 1):
        for a in (-24, 6, 36): v = F @ np.array([s * np.cos(np.radians(a)), np.sin(np.radians(a)), 0]); g = w * k * (1 + .12 * np.sin(6.283 * n + a)); c.tube([o + v * g, o + v * (g + 4.4 * k)], [.9 * k], 'spark')


MOODS = ('calm', 'glad', 'sour')


def in_moods(F, how):
    """Adds an idle movement for every mood. how(mood, t) says what the body does."""
    for m in MOODS: F[m] = [q | dict(mood=m, eyes='') | how(m, i / 6) for i, q in enumerate(F['idle'])]
    F['half'] = [F['calm'][i] | dict(mood='half', eyes='') for i in range(6)]; return F
