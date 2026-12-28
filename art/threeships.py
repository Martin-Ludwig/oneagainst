"""What the people on the three ships have in common: white lacquer and ink on the Actually, linen in the corridor, silver and porcelain in Concord. Only the ink of the teacher is red, and it leans towards pink so that nobody takes it for the cloth."""
from sugarloaf import *
from raster import mix

SHIPS = SUGAR | {
    'ink':    (R('140f28', '28244c', '444478', '7078a8', 'b0bce0'), .5, .04),
    'pencil': (R('5c1434', 'a02c48', 'e05060', 'fc8c88', 'ffd4c8'), .3, .06),
    'lacquer':(R('7484a4', 'b4c4d8', 'e8f0f4', 'ffffff', 'ffffff'), .6, .08),
    'sea':    (R('1c3c60', '34648c', '609cc0', '98cce0', 'e0f8fc'), .3, .04),
    'cork':   (R('4c2c20', '845434', 'b88450', 'dcb478', 'f8e0ac'), .05, .04),
    'line':   (R('5c4c50', '988470', 'ccb890', 'f0e0b8', 'fff8e0'), .1, .05),
    'board':  (R('0c241c', '1c4434', '34705c', '5c9c80', 'a4d4b8'), .1, .02),
    'chalky': (R('8890a4', 'c4ccd4', 'f0f4f0', 'ffffff', 'ffffff'), .05, .10),
    'cover':  (R('101c3c', '1c3460', '305488', '5484b4', 'a0cce8'), .3, .03),
    'page':   (R('a08c78', 'd4c4a0', 'f8f0d8', 'fffcf0', 'ffffff'), .05, .10),
    'maple':  (R('4c2414', '8c4c20', 'c88438', 'ecb864', 'ffe8ac'), .5, .05),
    'glassy': (R('5c8cb0', '98c4dc', 'd0ecf4', 'f4ffff', 'ffffff'), .9, .10),
    'plaid':  (R('0c3c40', '186864', '34a098', '78d0c0', 'ccf8e8'), .1, .04),
    'fleece': (R('8c7480', 'c8b4ac', 'f0e4d0', 'fffaec', 'ffffff'), .05, .10),
    'dusty':  (R('444058', '706c84', 'a09cac', 'ccc8cc', 'f0ece8'), .05, .05),
    'wind':   (R('5c78b0', '8cacd8', 'bcd8f0', 'e8f8ff', 'ffffff'), .5, .10),
    'linen':  (R('8c84a4', 'c4bccc', 'ece4e4', 'fffcf4', 'ffffff'), .05, .10),
    'silver': (R('3c4464', '707c9c', 'acb8cc', 'e4ecf4', 'ffffff'), 1., .05),
    'china':  (R('7c80a0', 'b8bccc', 'ecece8', 'ffffff', 'ffffff'), .8, .10),
    'swan':   (R('747ca4', 'b0bcd4', 'e4ecf0', 'ffffff', 'ffffff'), .1, .08),
    'tails':  (R('141428', '28284c', '484878', '7c80ac', 'b8c0dc'), .3, .05),
    'wine':   (R('6c4418', 'b47c28', 'ecbc48', 'fce48c', 'fffcd8'), .9, .08),
    'crystal':(R('4c74a0', '88b4d0', 'c4e4f0', 'f0fcff', 'ffffff'), 1.1, .08),
    'gown':   (R('8c7c94', 'c0b0b4', 'ecdcd0', 'fff6e8', 'ffffff'), .3, .08),
    'cushion':(R('2c6470', '509c9c', '84c8bc', 'bce8d8', 'f0fff8'), .3, .04),
}
FAINT = {}


def write_lines(c, at, rows, tone=-1.6, near=3):
    """Lines of print that nobody can read: rows of (y, from, to)."""
    for y, a, b in rows:
        for i, x in enumerate(np.arange(a, b, .7)):
            if (i * 7 + int(y * 3)) % 11 > 1: c.mark(at(x, y), tone, near)


def specs(c, m, F, r, gap, wire=1., mat='gold', glass=True):
    """Round glasses. m: the middle between them."""
    for s in (-1, 1):
        o = m + F @ np.array([gap * s, 0, 0.]); ring(c, o, F[:, 0], F[:, 1], r, wire, mat, 25)
        if glass: [c.mark(o + F @ np.array([-r * .45 + q, r * .1 + q, 0]), WHITE, 9) for q in np.arange(0, r * .4, .5)]
    c.tube([m + F @ np.array([-gap + r, 0, 0.]), m + F @ np.array([0, r * .2, .6]), m + F @ np.array([gap - r, 0, 0.])], [wire], mat)


def smile(c, m, v, wide=3, glum=False, col=INK):
    """A mouth of single pixels, open when v is large."""
    [c.mark(m(x, (abs(x) > wide * .6) * (-1 if glum else 1) - k), col, 9) for x in np.arange(-wide, wide + .1, .5) for k in ((0, 1, 2) if v > .3 and abs(x) < wide * .7 else (0,))]


def solve(T, o, q): return tuple(np.linalg.solve(T, q - o))


def guarded(F, rest, g, h=None):
    """Adds guard and shield: how somebody gets behind their shield, and how they stand there."""
    first = F['idle'][0]; a = rest | g; F['guard'] = [mix(first, a, k) | {q: v for q, v in g.items() if isinstance(v, str)} for k in (.5, 1)] + [a, a | (h or {})]; F['shield'] = [a, a | (h or {})]; return F


def coin(half, r, n=26):
    """A flat round thing that shows its face to whoever looks along z."""
    return [((0, 0, s), half) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), r) for a in np.arange(n) * 6.2832 / n]
