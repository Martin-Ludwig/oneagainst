"""What the figures of Hush Mountain have in common: snow with a blue shade, ice, fur and wool. Nothing here is red, for the red belongs to the cloth."""
from yard import *

HUSH = YARD | {
    'snowm':  (R('6078b0', '94aed8', 'ccdcf0', 'f0f6fc', 'ffffff'), .1, .07),
    'icem':   (R('1c4c84', '3c84b8', '74bce0', 'b8e8f8', 'ffffff'), 1.1, .05),
    'icedp':  (R('183c70', '2c6498', '509cc8', '90d0ec', 'dcf8ff'), .9, .04),
    'dome':   (R('0c1440', '142458', '1c3068', '284078', '3c5890'), .1, .03),     # the night in a globe
    'plinth': (R('3c1c28', '6c3834', 'a05c40', 'cc8c54', 'f0c884'), .5, .05),
    'plum':   (R('28143c', '4c2860', '784488', 'a870b0', 'dcb0dc'), .2, .05),
    'teal':   (R('0c3440', '185c64', '2c8c8c', '60bcb0', 'b4ecd8'), .15, .05),
    'mustard': (R('5c380c', '98641c', 'd09830', 'f0c860', 'fff0b0'), .1, .06),
    'creamw': (R('8c7480', 'bca49c', 'e4d4bc', 'fcf4dc', 'ffffff'), .05, .08),
    'planks': (R('3c2028', '6c4038', 'a06c4c', 'cc9c68', 'f0d09c'), .15, .05),
    'planks2': (R('30181c', '583030', '845440', 'b08058', 'd8b080'), .1, .04),
    'enamel': (R('102850', '1c4880', '3470b0', '6ca4d8', 'c8e8fc'), .8, .05),
    'metalp': (R('282c44', '50586c', '8890a4', 'c0c8d4', 'f8fcff'), .9, .05),
    'bearf':  (R('8078a8', 'b0acd0', 'dcdcec', 'f8f6fc', 'ffffff'), .05, .09),     # warm where the light falls, lilac in the shade
    'stoat':  (R('7080b0', 'a4b4d4', 'd8e0f0', 'f8fafe', 'ffffff'), .1, .09),
    'dogw':   (R('786470', 'b09c94', 'dccebc', 'f8f0dc', 'ffffff'), .05, .07),
    'dogb':   (R('341c20', '643830', '98583c', 'c48854', 'e8bc84'), .1, .05),
    'marm':   (R('382420', '64443c', '946c50', 'c09870', 'e4c8a0'), .1, .06),
    'belly':  (R('6c4c3c', 'a07c58', 'd4b080', 'f0d8a8', 'fff4d4'), .05, .06),
    'nose':   (R('14101c', '241c2c', '3c3040', '64546c', 'b0a0b8'), .9, .03),
    'navyh':  (R('101838', '1c2c58', '304880', '5474ac', '9cbce0'), .2, .05),
    'firm':   (R('14304c', '1c4c5c', '2c6c68', '4c9080', '8cbca0'), .1, .05),
    'keyb':   (R('5c380c', 'a87418', 'e8b434', 'fce474', 'fffcd0'), 1., .04),
}
SNOW = [hexc(x) for x in ('94aed8', 'ccdcf0', 'f0f6fc', 'ffffff')]


def cap(c, at, T, r, seed=3, mat='snowm', new=True):
    """A cap of snow: a soft heap with a few lumps at its rim."""
    c.blob(at, r, mat, R=T, new=new); g = np.random.default_rng(seed)
    for a in np.linspace(-2.9, .1, 6): c.blob(at + T @ np.array([r[0] * .8 * np.cos(a + 1.4), -r[1] * .35 - g.uniform(0, 1.2), r[2] * .62]), (r[0] * .27, r[1] * g.uniform(.4, .75), r[2] * .3), mat, R=T, new=False)


def shag(c, at, T, r, mat, n=16, seed=1, long=6., spread=(-2.8, -.35), w=2.6):
    """Tufts of fur that hang from the lower rim of an ellipsoid."""
    g = np.random.default_rng(seed)
    for a in np.linspace(*spread, n): w_ = w; d = np.array([np.cos(a), np.sin(a), 0]); p = at + T @ (d * np.array(r) * .9 + (0, 0, r[2] * .35)); c.tube([p, p + T @ (d * long * .5 + (0, -long * .2, 0)), p + T @ (d * long * .7 + (g.uniform(-1, 1), -long * g.uniform(.5, .8), 0))], [w, w * .75, .6], mat, new=False)


def look(c, h, gap, kind='open', r=(2.4, 3.2), brow=0., worry=0., lid=0.):
    """Larger eyes for larger figures. h(x, y): a place on the face, in steps of about a pixel. worry: the brows go up in the middle."""
    F = facing(c); F = F / max(1e-6, np.linalg.norm(c.V @ c.world @ F[:, 0]))
    for s in (-1, 1):
        q = h(gap * s, 0); m = lambda x, y, t: c.mark(q + F @ np.array([x, y, 0.]), t, 10); X = np.arange(-4, 4.1, .5)
        if kind in ('shut', 'glad'): [m(x, (1 - abs(x) * .5) * (1 if kind == 'glad' else -1) - u, INK) for x in X[2:-2] for u in (0, .7)]
        else:
            k = 1.25 if kind == 'wide' else 1.
            for x in X:
                for y in np.arange(-5, 5.1, .5): e = np.hypot(x / r[0] / k, y / r[1] / k); e <= 1 and y < r[1] * (1 - 1.1 * lid) and m(x, y, INK)
            [m(-.9 + i, 1.2 + j, WHITE) for i in (0, .6) for j in (0, .7, 1.2)]
        t = 1 if kind == 'fierce' else -worry
        if kind == 'fierce' or worry or brow: [m(x * 1.1, r[1] + 2.2 + brow + x * s * .42 * t + u, INK) for x in X for u in (0, .7)]


def snout(c, h, mouth=0., w=3., smile=1.):
    """The line below a nose, with a mouth that can open. h(x, y): a place on the muzzle."""
    [c.mark(h(0, -y), INK, 10) for y in np.arange(0, 2.1, .5)]
    if mouth > .3: [c.mark(h(x, -2 - y), INK, 10) for x in np.arange(-w * .7, w * .71, .5) for y in np.arange(0, 1 + 4 * mouth, .5) if (x / (w * .75)) ** 2 + ((y - 2 * mouth) / (2.4 * mouth + .6)) ** 2 <= 1.1]
    else: [c.mark(h(x, -2 + (abs(x) - w * .5) ** 2 * .22 * smile - .8), INK, 10) for x in np.arange(-w, w + .1, .5)]


def flakes(c, g, n, spread, t, seed=2, r=1.6, mat='snowm'):
    """Snow that flies off somebody. t: 0 has just left, 1 is gone."""
    q = np.random.default_rng(seed)
    for i in range(n): a = q.uniform(.1, 3.0); d = spread * (.45 + .6 * t) * q.uniform(.8, 1.15); c.blob(g(d * np.cos(a), 10 + d * np.sin(a) * .8 - 14 * t * t, q.uniform(4, 16)), r * q.uniform(.6, 1.3) * (1.1 - .5 * t), mat)
