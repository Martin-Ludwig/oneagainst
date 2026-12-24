"""What the figures of the Jungle have in common: fur, tufts, moss and lianas."""
import copy
import numpy as np
from raster import bezier, hexc, lerp

R = lambda *c: [hexc(x) for x in c]
PLANT = {
    'moss':  (R('14301e', '24542c', '3f8034', '7cae3e', 'd0e070'), .1),
    'liana': (R('1c2c1c', '365226', '628034', 'a0b04a', 'e6e48c'), .3),
    'wood':  (R('24161c', '46302a', '74503a', 'a87c50', 'e0bc80'), .2),
    'cap':   (R('5c1024', 'a01c2c', 'dc3c34', 'fc7c4c', 'ffc890'), .5),
    'cream': (R('6c5650', 'a48c74', 'd8c49c', 'f4e8c4', 'fffcec'), .2),
    'tooth': (R('6a5a58', 'a89c88', 'e0d4b4', 'fcf4d8', 'ffffff'), .4),
    'gum':   (R('2c0a18', '581428', '92283a', 'c84c50', 'f08c78'), .2),
    'dark':  (R('0c0812', '140e1a', '201626', '302234', '443048'), .1),
}


def pose(base, **kw):
    p = copy.deepcopy(base); p.update(kw); return p


def sphere(n, seed=1, shake=.12):
    """n directions, spread evenly and then shaken: always the same for a seed."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        h = 1 - 2 * (i + .5) / n; a = i * 2.399963
        v = np.array([np.sqrt(1 - h * h) * np.cos(a), h, np.sqrt(1 - h * h) * np.sin(a)]) + r.normal(0, shake, 3)
        out.append(v / np.linalg.norm(v))
    return out


def fur(c, at, r, mat, D, dirs, length, width, comb=(0, 0, 0), where=None):
    """Tufts of hair on an ellipsoid at at with radii r, turned by D. They belong
    to the part drawn before. comb bends them, where picks directions."""
    comb = np.array(comb, float); r = np.array([r] * 3 if np.isscalar(r) else r, float)
    for i, d in enumerate(dirs):
        if where is not None and not where(d): continue
        foot = at + D @ (d * r * .90); out = D @ (d / r); out /= np.linalg.norm(out)
        ln = length * (.75 + .5 * ((i * .618) % 1))
        tip = foot + out * ln * .8 + comb * ln
        c.tube([foot, lerp(foot, tip, .55) + out * ln * .12, tip], [width, width * .75, .3], mat, new=False, step=.8)


def leaf(c, foot, tip, width, mat, up=(0, 1, 0), sag=.2, rib=None, n=6):
    """A long leaf that arches from foot to tip, out of flat pieces."""
    foot, tip, up = (np.array(v, float) for v in (foot, tip, up)); L = np.linalg.norm(tip - foot)
    mid = lerp(foot, tip, .5) + up * L * sag
    P = bezier([foot, mid, tip], n + 1); side = np.cross(tip - foot, up); side /= np.linalg.norm(side) + 1e-6
    w = [width * np.sin(np.pi * min((i / n) ** .8 * .94 + .06, 1)) for i in range(n + 1)]
    c.new()
    for i in range(n):
        for s, k in ((1, .5), (-1, -.35)):
            c.poly([P[i], P[i + 1], P[i + 1] + side * s * w[i + 1], P[i] + side * s * w[i]], mat, normal=side * k + up + np.array([.2, 0, .3]), new=False)
    if rib: c.tube([p + up * .4 for p in P], [.8, .4], rib)


def calm(img, passes=2):
    """The light twin without stray pixels: light flows better over fur, and it takes less room."""
    v = (img.astype(np.int64) * (1, 256, 65536, 16777216)).sum(-1); solid = img[..., 3] > 0
    for _ in range(passes):
        n = np.stack([np.roll(v, d, (0, 1)) for d in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1))])
        count = (n[:, None] == n[None]).sum(0); own = (n == v).sum(0); best = count.argmax(0); w = np.take_along_axis(n, best[None], 0)[0]
        m = solid & (own <= 2) & (count.max(0) >= 4) & (w >> 24 > 0); v = np.where(m, w, v)
    return np.stack([v >> k & 255 for k in (0, 8, 16, 24)], -1).astype(np.uint8)
