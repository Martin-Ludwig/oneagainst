"""What lies between the two ships: tarred rope, brass and steel, toast and tea. Nothing here is red, for the red belongs to the cloth."""
from sugarloaf import *

GANG = SUGAR | {
    'hemp':   (R('2c1c1c', '5c4028', '94703c', 'c8a05c', 'f0d898'), .1, .04),
    'hemp2':  (R('241828', '44302c', '745438', 'a88050', 'd8b878'), .1, .03),       # the same rope where it has been wound round itself
    'brass':  (R('4c2c14', '8c5c1c', 'c8902c', 'f0c858', 'fff4b8'), 1., .03),
    'glass':  (R('1c3c5c', '2c6484', '5ca4b8', 'b0e0e4', 'ffffff'), 1.1, .02),
    'crustt': (R('381808', '6c3414', 'a45c20', 'd48c34', 'f8c870'), .1, .02),
    'crumbt': (R('8c5428', 'c88c44', 'ecc070', 'fce8a8', 'fffce0'), .05, .08),
    'brew':   (R('2c1410', '5c2c18', '94501c', 'c8842c', 'f4c868'), .6, .04),
    'twine':  (R('6c5038', 'b09468', 'dcc494', 'f0dcb0', 'fcf0cc'), .1, .06),
    'leaft':  (R('1c2c1c', '34502c', '587c3c', '8cac58', 'c8dc90'), .1, .04),
}


def rope(c, pts, r, mat='hemp', new=True, lay=4.2):
    """A rope: three strands that run round each other. lay: how far it is from one furrow to the next."""
    pts = [np.array(p, float) for p in pts]; c.tube(pts, [r] if np.isscalar(r) else list(r), mat, new=new); F = facing(c); X, Y, Z = F[:, 0], F[:, 1], F[:, 2]; L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])]); at = lambda s: np.array([np.interp(s, L, [q[k] for q in pts]) for k in range(3)])
    q = r if np.isscalar(r) else r[0]
    for s in np.arange(lay / 2, L[-1], lay):
        d = at(min(s + 1, L[-1])) - at(max(s - 1, 0)); d = d / (np.linalg.norm(d) + 1e-6); n = np.array([-(d @ Y), d @ X]); n = X * n[0] + Y * n[1]; n = n / (np.linalg.norm(n) + 1e-6)
        for u in np.arange(-1, 1.01, .4 / q): p = at(np.clip(s + u * q * .8, 0, L[-1])) + n * u * q + Z * q * np.sqrt(max(0, 1 - u * u)); c.mark(p, -1.4, 1.6)


def face(c, F, gap, kind, mouth=0., k=1.):
    """Two eyes and a small mouth. F(x, y) is a place on the skin."""
    eyes(c, F, gap, kind, k)
    if kind == 'fierce' or mouth > .3: [c.mark(F(x, -5.6 - u), INK, 9) for x in np.arange(-2, 2.1, .5) for u in ((0, 1, 2) if mouth > .3 and abs(x) < 1.6 else (0,))]
    else: s = {'glad': -1, 'shut': 0}.get(kind, 0); [c.mark(F(x, -5.4 + (abs(x) > 1.5) * -s), INK, 9) for x in np.arange(-2, 2.1, .5)]
