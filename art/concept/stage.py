"""Puts layers and figures together the way the game does, so that a concept picture shows what the screen would show."""
import os, re, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from ship import glyphs
import xbr

ASSETS = os.path.join(HERE, '../../assets')
hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
_atlas = open(os.path.join(HERE, '../../atlas.go')).read()


def picture(name, folder=ASSETS): return np.asarray(Image.open(f'{folder}/{name}.png').convert('RGBA')).astype(np.float32) / 255


_cast = {}


def figure(name, anim, i=0):
    """A frame of the game and where its feet are, in units. It is painted anew, as fine as raster.FINE asks."""
    import build, raster
    if not _cast: _cast.update((f[0], f[1:]) for f in build.figures())
    if name not in _cast:                                                            # a thing that was set by hand
        b = _atlas[_atlas.index(f'"{name}": {{'):]; b = b[b.index(f'"{anim}": {{'):]
        f = [float(v) for v in re.findall(r'\{([-\d., ]+)\},', b)[i].split(',')]; F = int(f[12]); x, y, w, h = [int(v * F) for v in f[:4]]
        return raster.painted((picture(name)[y:y + h, x:x + w] * 255).round().astype(np.uint8), F), -f[4], -f[5]
    frames, draw, ox, oy, h = _cast[name]; im = draw(frames[anim][i])[0]; F = getattr(im, 'F', 1); b = build.even(build.crop(im), F)
    return im[b[1]:b[3], b[0]:b[2]], ox - b[0] // F, h - oy - b[1] // F


def scaled(p, q):
    """The picture p, 0 to 1, in another size."""
    h, w = int(round(p.shape[0] * q)), int(round(p.shape[1] * q)); a = p[..., 3:]; m = lambda c: np.asarray(Image.fromarray(c).resize((w, h), Image.BOX if q < 1 else Image.BILINEAR))
    o = np.stack([m(c) for c in np.moveaxis(np.concatenate([p[..., :3] * a, a], -1), -1, 0)], -1); return np.concatenate([o[..., :3] / np.maximum(o[..., 3:], 1e-4), o[..., 3:]], -1)


class Casting:
    """A still is painted several times: once to hear how large its figures stand in it, once for every size with
    figures that are as fine as that, and at the end with all of them in their places. So nothing is enlarged."""
    def __init__(s): s.sizes, s.plain, s.images, s.at, s.take, s.last = [], [], {}, 0, None, False

    def begin(s, take, last=False): s.at, s.take, s.last = 0, take, last

    def call(s, img, k):
        import raster
        i, s.at = s.at, s.at + 1
        if s.last: return s.images.get(i, img)
        if s.take is None: s.sizes.append(k); s.plain.append([n / getattr(img, 'F', 1) for n in img.shape[:2]])
        elif s.sizes[i] == s.take:
            F = getattr(img, 'F', 1); k = s.take                                      # turning a picture loses its fineness
            if F == 1 and k > 1 and all(abs(n - k * m) <= k + 1 for n, m in zip(img.shape, s.plain[i])): F = k
            s.images[i] = np.array(img).view(raster.Picture); s.images[i].F = F
        return img


casting = None


def finely(paint):
    """What paint() gives back, with every figure in the pixels of the screen."""
    global casting
    import raster
    def forget():
        for m in list(sys.modules.values()):
            if 'art' in (getattr(m, '__file__', None) or ''):
                for f in list(vars(m).values()): hasattr(f, 'cache_clear') and f.cache_clear()
    casting = c = Casting()
    try:
        forget(); c.begin(None); paint()
        for k in sorted(set(c.sizes) - {1}):
            forget(); c.begin(k)
            with raster.fine(k): paint()
        forget(); c.begin(None, True); return paint()
    finally: casting = None; forget()


class Stage:
    def __init__(s, w=640, h=480): s.w, s.h = w, h; s.a = np.zeros((h, w, 3), np.float32)

    def box(s, x, y, w, h):
        x, y = int(round(x)), int(round(y)); X0, Y0, X1, Y1 = max(x, 0), max(y, 0), min(x + w, s.w), min(y + h, s.h)
        return (slice(Y0, max(Y1, Y0)), slice(X0, max(X1, X0))), (slice(Y0 - y, max(Y1, Y0) - y), slice(X0 - x, max(X1, X0) - x))

    def paint(s, img, x, y, alpha=1., add=False, tint=None):
        d, q = s.box(x, y, img.shape[1], img.shape[0]); p = img[q]
        c = p[..., :3] if tint is None else p[..., :3] * tint
        a = p[..., 3:] * alpha
        s.a[d] = np.minimum(s.a[d] + c * a, 1) if add else s.a[d] * (1 - a) + c * a

    def layer(s, name, y, h, folder=ASSETS, x=-40, w=720, **kw):
        im = Image.open(f'{folder}/{name}.png').convert('RGBA').resize((w, h), Image.BILINEAR); s.paint(np.asarray(im).astype(np.float32) / 255, x, y, **kw)

    def area(s, name, folder=ASSETS, sky=(1, 1, 1), land=(1, 1, 1), rays=1., dy=0):
        s.layer(name + '_far', dy - 10, 310, folder, tint=np.array(sky)); s.layer(name + '_rays', dy - 10, 340, folder, add=True, alpha=rays)
        s.layer(name + '_mid', dy - 6, 300, folder, tint=np.array(land)); s.layer(name + '_ground', dy + 226, 260, folder, tint=np.array(land))

    def sprite(s, img, ox, oy, x, y, k=2, flip=False, tint=None, alpha=1., shadow=0., lean=.55):
        """img: pixels 0..255. ox, oy: its feet. k: screen pixels for one of its own. shadow falls away from the sun."""
        if casting: img = casting.call(img, k)
        F = getattr(img, 'F', 1); p = np.asarray(img).astype(np.float32) / 255
        if flip: p = p[:, ::-1]; ox = p.shape[1] / F - ox
        if F == k: pass
        elif k < F: p = scaled(p, k / F)
        else:                                                                         # set by hand, so its steps are made round
            q = F
            while q < k: p = xbr.double(p); p[..., 3] = np.where(p[..., 3] > .5, p[..., 3] if (img[..., 3] % 255).any() else 1, 0); q *= 2
            if q > k: p = scaled(p, k / q)
        ox, oy = int(round(ox * k)), int(round(oy * k))
        if shadow:
            m = np.zeros((s.h, s.w), np.float32); ys, xs = np.nonzero(p[..., 3] > .5); up = oy - ys
            X = (x + xs - ox - up * lean).astype(int); Y = (y + up * .22 * -1 * np.sign(-1) * 1).astype(int); ok = (X >= 0) & (X < s.w) & (Y >= 0) & (Y < s.h); m[Y[ok], X[ok]] = 1
            m = gf(m, 1.6); s.a *= 1 - shadow * m[..., None]
        s.paint(p, x - ox, y - oy, alpha, tint=tint)

    def glow(s, x, y, w, h, color, k=1.):
        yy, xx = np.ogrid[0:s.h, 0:s.w]; d = np.sqrt(((xx - x) / (w / 2)) ** 2 + ((yy - y) / (h / 2)) ** 2)
        s.a = np.minimum(s.a + (np.clip(1 - d, 0, 1) ** 2.2 * k)[..., None].astype(np.float32) * hx(color).astype(np.float32), 1)

    def grade(s, color): s.a *= hx(color).astype(np.float32)

    def vignette(s): s.a *= np.asarray(Image.open(f'{ASSETS}/vignette.png').convert('RGB').resize((s.w, s.h), Image.BILINEAR)).astype(np.float32) / 255

    def text(s, line, x, y, color='fff4dc', k=2, ink='181122', middle=False):
        px, w = glyphs(line); x = int(x - (w * k / 2 if middle else 0)) // k * k; m = np.zeros((s.h, s.w), bool)
        if not px: return
        small = np.zeros((9, max(w, 1) + 2, 4), np.float32)
        for a, b in px: small[b + 1, a + 1] = 1
        big = small                                                                   # round strokes instead of steps
        while big.shape[0] < 9 * k: big = xbr.double(big)
        big = np.asarray(Image.fromarray(big[..., 3]).resize((small.shape[1] * k, 9 * k), Image.BOX)) > .5
        d, q = s.box(x - k, int(y) - k, big.shape[1], big.shape[0]); m[d] = big[q]
        if ink:
            o = m.copy()
            for dx in (-k, 0, k):
                for dy in (-k, 0, k): o |= np.roll(m, (dy, dx), (0, 1))
            s.a[o] = hx(ink)
        s.a[m] = hx(color)

    def save(s, path, k=2, crop=None):
        a = s.a if crop is None else s.a[crop[1]:crop[3], crop[0]:crop[2]]
        im = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8)); im.resize((im.width * k, im.height * k), 0).save(path); print(path, im.size)
