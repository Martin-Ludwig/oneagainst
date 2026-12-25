"""Puts layers and figures together the way the game does, so that a concept picture shows what the screen would show."""
import os, re, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from ship import glyphs

ASSETS = os.path.join(HERE, '../../assets')
hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
_atlas = open(os.path.join(HERE, '../../atlas.go')).read()


def picture(name, folder=ASSETS): return np.asarray(Image.open(f'{folder}/{name}.png').convert('RGBA')).astype(np.float32) / 255


def figure(name, anim, i=0):
    """A frame of the game and where its feet are."""
    b = _atlas[_atlas.index(f'"{name}": {{'):]; b = b[b.index(f'"{anim}": {{'):]
    f = re.findall(r'\{([-\d., ]+)\},', b)[i].split(','); x, y, w, h, ox, oy = [int(float(v)) for v in f[:6]]
    return (picture(name)[y:y + h, x:x + w] * 255).round().astype(np.uint8), -ox, -oy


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
        p = img.astype(np.float32) / 255
        if flip: p = p[:, ::-1]; ox = p.shape[1] - ox
        p = np.kron(p, np.ones((k, k, 1), np.float32)); ox, oy = ox * k, oy * k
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
        for a, b in px: m[int(y) + b * k:int(y) + b * k + k, x + a * k:x + a * k + k] = 1
        if ink:
            o = m.copy()
            for dx in (-k, 0, k):
                for dy in (-k, 0, k): o |= np.roll(m, (dy, dx), (0, 1))
            s.a[o] = hx(ink)
        s.a[m] = hx(color)

    def save(s, path, k=2, crop=None):
        a = s.a if crop is None else s.a[crop[1]:crop[3], crop[0]:crop[2]]
        im = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8)); im.resize((im.width * k, im.height * k), 0).save(path); print(path, im.size)
