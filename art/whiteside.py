"""What the figures of The Quiet Side have in common: icing, sponge, lace, soft fur. Almost everything is pale, so the few dark places count. Nothing here is red, jam is a berry."""
from inside import *

QUIET = HOUSE | {
    'icing_': (R('8c84b4', 'bcb4d8', 'e4e0f4', 'fcfaff', 'ffffff'), .5, .03),
    'spongec': (R('8c5c28', 'c08c40', 'e8bc68', 'f8dc98', 'fff4cc'), .05, .08),
    'berryc': (R('3c1c48', '682c70', '9c4c98', 'cc80c4', 'f0b8e4'), .9, .04),
    'mintc':  (R('2c6458', '4c9c84', '84d0b0', 'bcf0d4', 'f0fff4'), .5, .04),
    'forkm':  (R('343c5c', '64708c', 'a0acc4', 'd8e0ec', 'ffffff'), 1.4, .03),
    'lace':   (R('847ca8', 'b4acd0', 'dcd8f0', 'f8f6ff', 'ffffff'), .1, .02),
    'laceh':  (R('5c5484', '6c6494', '7c74a4'), .0, .02),
    'coon':   (R('34344c', '5c6078', '8c90a4', 'bcc0cc', 'e8ecf0'), .05, .10),
    'coond':  (R('14141f', '242434', '3c3c50', '5c5c70'), .1, .06),
    'coonl':  (R('8c8490', 'c4bcc0', 'ece4e0', 'ffffff'), .05, .06),
    'dishc':  (R('34588c', '5c88bc', '9cc0e0', 'd8ecf8', 'ffffff'), .1, .04),
}


def mini(c, h, x, y, kind='open', worry=0., w=1.8, gap=3.2):
    """A small face of two dots and two brows, for things that have little room. h(x, y): a place on the front."""
    F = facing(c); F = F / max(1e-6, np.linalg.norm(c.V @ c.world @ F[:, 0]))
    for s in (-1, 1):
        q = h(x + gap * s, y)
        if kind in ('shut', 'glad'): [c.mark(q + F @ np.array([u, (1 - abs(u) * .6) * (1 if kind == 'glad' else -1), 0.]), INK, 12) for u in np.arange(-2, 2.1, .5)]
        else: [c.mark(q + F @ np.array([u, v, 0.]), INK, 12) for u in np.arange(-w, w + .1, .5) for v in np.arange(-w * 1.5, w * 1.5 + .1, .5) if np.hypot(u / w, v / w / 1.5) <= 1.05]; [c.mark(q + F @ np.array([-.5 + i, 1 + j, 0.]), WHITE, 14) for i in (0, .6) for j in (0, .6)]
        [c.mark(q + F @ np.array([u, w * 1.5 + 2.2 - u * s * .45 * (worry if kind != 'fierce' else -1.2) + j, 0.]), INK, 12) for u in np.arange(-2.4, 2.5, .5) for j in (0, .6)] if worry or kind == 'fierce' else None
