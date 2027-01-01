"""Doubles a picture in large pixels and smooths the stairs at its edges, after the rules of the xBR filter by Hyllian. smooth.go does the same in the game."""
import numpy as np


def double(a):
    """a: rows of colors from 0 to 1, with a fourth value where there may be holes. Twice as wide and high."""
    a = a.astype(np.float32); holes = a.shape[-1] == 4
    if holes: a[..., :3] *= a[..., 3:]                                                        # a hole has no color
    out = np.repeat(np.repeat(a, 2, 0), 2, 1); c = a[..., :3]; yuv = np.stack([c @ (.299, .587, .114), c @ (-.169, -.331, .5), c @ (.5, -.419, -.081)] + ([a[..., 3]] if holes else []), -1) * 255
    H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; at = lambda q, x, y: q[np.clip(yy + y, 0, H - 1), np.clip(xx + x, 0, W - 1)]
    for rx, ry, dx, dy in ((1, 0, 0, 1), (0, 1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0)):                    # for each corner: which way is right, and down
        go = lambda q, r, d: at(q, r * rx + d * dx, r * ry + d * dy); t = lambda r, d: go(yuv, r, d); far = lambda p, q: np.abs(p - q).sum(-1)
        E, B, C, D, F, G, H_, I = t(0, 0), t(0, -1), t(1, -1), t(-1, 0), t(1, 0), t(-1, 1), t(0, 1), t(1, 1); F4, H5, I4, I5 = t(2, 0), t(0, 2), t(2, 1), t(1, 2)
        along = far(E, C) + far(E, G) + far(I, H5) + far(I, F4) + 4 * far(H_, F); across = far(H_, D) + far(H_, I5) + far(F, I4) + far(F, B) + 4 * far(E, I); same = lambda p, q: far(p, q) < 40
        edge = (far(E, F) > 0) & (far(E, H_) > 0) & (along < across) & (~same(F, B) & ~same(H_, D) | same(E, I) & ~same(F, I4) & ~same(H_, I5) | same(E, G) | same(E, C))
        fg, hc = far(F, G), far(H_, C); flat = edge & (2 * fg <= hc) & (far(E, G) > 0) & (far(D, G) > 0); steep = edge & (fg >= 2 * hc) & (far(E, C) > 0) & (far(B, C) > 0)
        px = np.where((far(E, F) <= far(E, H_))[..., None], go(a, 1, 0), go(a, 0, 1)); corner = np.select([flat & steep, flat | steep, edge], [.875, .75, .5], 0.)
        for r, d, k in ((1, 1, corner), (-1, 1, flat * .25), (1, -1, steep * .25)):
            y, x = 2 * yy + (1 + r * ry + d * dy) // 2, 2 * xx + (1 + r * rx + d * dx) // 2; out[y, x] += (px - out[y, x]) * k[..., None]
    if holes: out[..., :3] /= np.maximum(out[..., 3:], 1e-3)
    return out
