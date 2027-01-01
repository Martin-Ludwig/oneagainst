"""Everything as the Baron draws it: with coloured pencils, on paper, and no line is quite straight."""
from functools import partial
import raster
import numpy as np

PAPER, LINE = np.array([250., 243, 222]), np.array([62., 70, 124])


def wobble(h, w, seed, much=.9):
    """Where every pixel is fetched from: a slow shiver along both axes."""
    F = raster.FINE; y, x = np.mgrid[0:h, 0:w]; r = np.random.default_rng(seed); a, b = r.uniform(0, 6.28, 2); u, v = y / F, x / F; dx = np.round(F * much * (np.sin(u * .47 + a) + .5 * np.sin(u * .19 + b))).astype(int); dy = np.round(F * much * .8 * (np.sin(v * .41 + b) + .5 * np.sin(v * .17 + a))).astype(int); return np.clip(y + dy, 0, h - 1), np.clip(x + dx, 0, w - 1)


def strokes(rgb, seed=1, step=5, paper=.34):
    """Flat color laid down in slanting strokes, with the paper showing between them. rgb: 0 to 255."""
    h, w = rgb.shape[:2]; y, x = np.mgrid[0:h, 0:w]; lum = rgb @ np.array([.3, .59, .11]) / 255; f = np.random.default_rng(seed).random((h, w)); c = rgb + (rgb - rgb.mean(-1, keepdims=True)) * .35; c = np.clip(np.round(c / 42) * 42, 0, 255)
    k = .4 * paper + paper * (((x + y + (3 * np.sin(y * .3)).astype(int)) % step) < step * .3 + 1.1 * lum) + .10 * (f - .5); return np.clip(c * (1 - k[..., None]) + PAPER * k[..., None], 0, 255)


def draw(im, seed=1, much=.62):
    """A finished figure, drawn again. Its outline becomes blue pencil."""
    a = np.array(im.convert('RGBA') if hasattr(im, 'convert') else im); h, w = a.shape[:2]; a = a[wobble(h, w, seed, much)]; on = a[..., 3] > 90; q = strokes(a[..., :3].astype(float), seed, paper=.20); lum = a[..., :3].astype(float) @ np.array([.3, .59, .11])
    p = np.pad(on, 1); edge = on & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); q[edge | (on & (lum < 34))] = LINE; out = np.zeros_like(a); out[..., :3] = np.where(on[..., None], q, 0).astype(np.uint8); out[..., 3] = np.where(on, 255, 0); return out


def drawn(fn, seed=0):
    """A painter of figures, but with pencils. The lines shiver from frame to frame.
    A partial and no closure, so that build.py can hand it to its other processes."""
    return partial(_paint, fn, seed)


def _paint(fn, seed, p):
    from PIL import Image
    out = fn(p); s = seed + int(round(sum(abs(v) for v in p.values() if isinstance(v, (int, float))) * 7)) % 3; im = draw(out[0], s); return (Image.fromarray(im) if hasattr(out[0], 'convert') else im, *out[1:])


def asset(name):
    """The same for a picture of a place that is already there."""
    import os
    from PIL import Image
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', name + '.png'); a = np.array(Image.open(f).convert('RGBA')); h, w = a.shape[:2]; b = a[wobble(h, w, 4, .7)].astype(float); b[..., :3] = strokes(b[..., :3], 2, 6); Image.fromarray(b.astype(np.uint8)).quantize(128, method=Image.Quantize.FASTOCTREE).save(f, optimize=True)
