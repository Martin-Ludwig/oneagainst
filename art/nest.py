"""What the figures of Nestborough have in common: brass that somebody polishes, paper full of numbers, grey cloth, feathers. No red anywhere, a price turns pink when it blushes."""
from whiteside import *

NEST = QUIET | {
    'goldn':  (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), 1.1, .03),
    'golds':  (R('4c2c14', '7c5020', 'b08030', 'd8b058', 'f4dc9c'), .5, .02),
    'silvern': (R('343c58', '64708c', 'a4b0c8', 'dce4f0', 'ffffff'), 1.3, .03),
    'flannel': (R('24283c', '3c4258', '5c647c', '848ca4', 'b4bccc'), .08, .04),
    'flannell': (R('3c4258', '5c647c', '848ca4', 'acb4c8', 'd8dce8'), .08, .04),
    'papern': (R('a08c74', 'd0bc98', 'f0e0bc', 'fcf6e0', 'ffffff'), .05, .06),
    'sackn':  (R('4c3828', '7c6044', 'a88860', 'd0b488', 'f0dcb4'), .02, .08),
    'heronb': (R('2c3c5c', '4c6488', '7494b4', 'a4c4d8', 'dcf0f8'), .12, .05),
    'heronw': (R('8c98b8', 'c4cce0', 'e8ecf6', 'ffffff'), .08, .08),
    'heronk': (R('10142c', '1c2444', '303c64', '505c88'), .3, .02),
    'billn':  (R('6c4418', 'a8742c', 'e0ac48', 'f8d888', 'fff4cc'), .5, .04),
    'gem':    (R('28508c', '4484c0', '70b8e0', 'a8e0f4', 'f4ffff'), 1.5, -.10),
    'gemd':   (R('3c4458', '5c6478', '7c8494', 'a0a8b4', 'c4ccd0'), .05, .02),
    'blush':  (R('b0587c', 'dc84a0', 'f4b0c0', 'fcd8dc'), .3, .06),
    'gunp':   (R('6c4818', 'b07c20', 'ecb838', 'fce07c', 'fff8cc'), .6, .04),
    'gunk':   (R('1c2038', '30385c', '50608c', '8494b8', 'c0ccdc'), .7, .03),
    'inkn':   (R('14142c', '24284c', '3c4474', '6470a0'), .3, .02),
    'hairn':  (R('0c0c18', '181824', '2c2c40', '505068'), .5, .02),
    'skinn':  (R('6c3c34', 'a86c50', 'dca078', 'f4c8a0', 'fce4c8'), .15, .06),
}


def look(c, h, p, x=0, y=0, w=2.4, gap=6., worry=0.):
    """The two eyes and a mouth, for all of them the same small ones. h(x, y): a place on the front."""
    e = p['eyes']; mini(c, h, x, y, e if e != 'wide' else 'open', worry if e not in ('fierce', 'glad') else 0, w if e != 'wide' else w * 1.3, gap)


def lips(c, h, p, x=0, y=-7, w=3., up=.06):
    """A mouth: a short line, and it opens with p['mouth']."""
    n = p['mouth']; [c.mark(h(x + u, y + up * u * u - v), INK, 12) for u in np.arange(-w - n, w + .1 + n, .5) for v in np.arange(0, .8 + 4.4 * n * max(0, 1 - (u / (w + 1.5)) ** 2), .5)]


def leg(c, a, b, r, m, foot=(6, 3, 4.4), mf=None):
    """A thin leg from a to b and a foot that points to the left."""
    c.tube([a, lerp(a, b, .5) + np.array([-1.5, 0, 1]), b], [r, r * .9, r * .8], m); c.blob(b + np.array([-2.4, -1, 1]), foot, mf or m)


def ends(c, a, b, m, r=(3.6, 3., 2.8), hand=None, rh=4.2, bend=(0, -7, 4)):
    """An arm from a to b, and at its end a hand."""
    w = lerp(a, b, .5) + np.array(bend, float); c.tube(bezier([a, w, b], 8), list(r), m); c.blob(b, (rh, rh * .92, rh * .92), hand or m)
