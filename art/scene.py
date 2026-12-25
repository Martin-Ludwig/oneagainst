"""What the scripts of all sceneries share, and the lights of the diorama. The Green Meadow
itself is painted by scene_meadow.py, only its near layer and its rays come from here.

What is out of focus is painted sharp, blurred here and stored small: enlarging
it with a linear filter costs the game nothing and looks like lens blur.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy.cluster.vq import kmeans2
from scipy.ndimage import gaussian_filter as gf, zoom
from scipy.spatial import cKDTree

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)
C = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
clamp = lambda a: np.clip(a, 0, 1)


def noise(h, w, scale, oct=4, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((h, w)); amp = 1; tot = 0
    for o in range(oct):
        s = max(scale / 2 ** o, 1)
        g = r.random((int(h / s) + 4, int(w / s) + 4))
        out += amp * zoom(g, s, order=1)[:h, :w]; tot += amp; amp *= .5
    return out / tot


def ramp(v, stops):
    """Colour for v in 0..1 from [(position, colour)]."""
    xs = [s[0] for s in stops]; cs = np.array([C(s[1]) for s in stops])
    return np.stack([np.interp(v, xs, cs[:, k]) for k in range(3)], -1)


def blur(img, s):
    return np.stack([gf(img[..., k], s, mode='nearest') for k in range(img.shape[-1])], -1)


def over(dst, src, a):
    return dst * (1 - a[..., None]) + src * a[..., None]


def save(name, rgb, a=None, scale=1, quant=None, colours=0):
    im = rgb if a is None else np.dstack([rgb, a])
    if scale != 1:  # average down
        h, w = im.shape[0] // scale * scale, im.shape[1] // scale * scale
        im = im[:h, :w].reshape(h // scale, scale, w // scale, scale, -1).mean((1, 3))
    d = np.random.default_rng(1).random(im.shape[:2])[..., None] - .5  # fine noise against banding
    q = quant or 1
    u = np.clip(np.round((im * 255 + d * q) / q) * q, 0, 255).astype(np.uint8)
    if colours:  # a palette of its own saves half of the space
        flat = u.reshape(-1, u.shape[-1]).astype(float); pal, _ = kmeans2(flat[::5], colours, 12, minit='++', seed=1)
        im = Image.fromarray(cKDTree(pal).query(flat)[1].reshape(u.shape[:2]).astype(np.uint8), 'P'); pal = np.clip(np.round(pal), 0, 255).astype(np.uint8)
        im.putpalette(pal[:, :3].tobytes()); im.save(f'{OUT}/{name}.png', optimize=True, transparency=pal[:, 3].tobytes())
    else: Image.fromarray(u, 'RGB' if a is None else 'RGBA').save(f'{OUT}/{name}.png', optimize=True)
    print(name, u.shape, os.path.getsize(f'{OUT}/{name}.png') // 1024, 'KB')


W = 720                     # 40 px more than the screen on each side, for the parallax
X0 = 40


def crown(img, alpha, cx, cy, rx, ry, dark, mid, light, n, leaf, seed):
    """A tree crown out of leaf clusters, lit from the upper right."""
    r = np.random.default_rng(seed); h, w = alpha.shape
    yy, xx = np.mgrid[0:h, 0:w]
    pts = []
    for _ in range(n):
        a, q = r.random() * 2 * np.pi, np.sqrt(r.random())
        pts.append((cx + rx * q * np.cos(a), cy + ry * q * np.sin(a), leaf * (.6 + .8 * r.random())))
    pts.sort(key=lambda p: (p[0] - cx) / rx - (p[1] - cy) / ry * 1.1)
    for px, py, s in pts:
        x0, x1, y0, y1 = int(max(px - s, 0)), int(min(px + s + 1, w)), int(max(py - s, 0)), int(min(py + s + 1, h))
        if x1 <= x0 or y1 <= y0: continue
        dx, dy = (xx[y0:y1, x0:x1] - px) / s, (yy[y0:y1, x0:x1] - py) / s
        m = dx * dx + dy * dy < 1
        glob = .5 + .30 * (px - cx) / rx - .42 * (py - cy) / ry
        v = clamp(glob + .30 * (dx * .6 - dy * .75))
        col = np.where(v[..., None] < .5, dark + (mid - dark) * (v[..., None] * 2), mid + (light - mid) * (v[..., None] * 2 - 1))
        img[y0:y1, x0:x1][m] = col[m]; alpha[y0:y1, x0:x1][m] = 1


G0 = 226                    # screen y of the top of the ground layer in the other areas
GH = 254


# ---------------------------------------------------------------- near: dark blurred grass and a twig in front of the lens
def near():
    H = 200
    img = np.zeros((H, W, 3)); al = np.zeros((H, W)); r = np.random.default_rng(12)
    for i in range(420):
        x = r.random() * W; e = abs(x - W / 2) / (W / 2)
        if r.random() > .25 + .9 * e ** 2: continue
        L = 26 + 70 * e ** 2.2 + 26 * r.random(); lean = r.normal(0, 14) + (W / 2 - x) * .05; wd = 1.8 + 2.2 * r.random()
        c = C(r.choice(['0a2426', '0d2c2a', '123a30', '1c4c34'])) * (.8 + .4 * r.random())
        for t in np.linspace(0, 1, int(L)):
            px, py, q = x + lean * t * t, H - L * t, wd * (1 - t) + .3
            x0, x1 = int(max(px - q, 0)), int(min(px + q + 1, W)); y = int(py)
            if x1 > x0 and 0 <= y < H: img[y, x0:x1] = c * (1 + .7 * t); al[y, x0:x1] = 1
    for x, y, s, c in ((52, 92, 9, 'd8c060'), (86, 118, 7, 'c8a850'), (672, 96, 9, 'b08cd0'), (640, 126, 7, '9a7ac0'), (24, 120, 8, 'c8a850'), (704, 128, 8, '9a7ac0')):
        yy, xx = np.mgrid[0:H, 0:W]; m = np.hypot(xx - x, yy - y) < s; img[m] = C(c) * .75; al[m] = 1
    a = gf(al, 4.2); img = clamp(blur(img * al[..., None], 4.2) / np.maximum(a, .02)[..., None])
    save('meadow_near', img, clamp(a * 1.05), scale=4)


# ---------------------------------------------------------------- light: rays, glow, vignette, shadow (all tiny)
def light():
    h, w = 90, 180
    yy, xx = np.mgrid[0:h, 0:w].astype(float); sx, sy = 172, -22
    ang = np.degrees(np.arctan2(yy - sy, sx - xx)); dist = np.hypot(xx - sx, yy - sy)
    v = np.zeros((h, w))
    for a0, wd, p in ((22, 2.0, .7), (28, 3.2, .95), (36, 2.0, .6), (43, 3.8, 1), (52, 2.4, .7), (60, 4, .8), (72, 3, .5)):
        v += p * np.exp(-((ang - a0) / wd) ** 2)
    v *= np.exp(-dist / 120) * clamp((h - yy) / 34)
    v = gf(v, 1.0)
    save('meadow_rays', np.broadcast_to(C('ffe6a0'), (h, w, 3)) * 1.0, clamp(v * .55))
    s = 64; yy, xx = np.mgrid[0:s, 0:s] - (s - 1) / 2.; d = np.hypot(xx, yy) / (s / 2)
    save('glow', np.ones((s, s, 3)), clamp(1 - d) ** 2.2)
    save('shadow', np.zeros((s, s, 3)), clamp(1 - d) ** 1.1)
    # a ring of light, brighter on its outer edge
    save('ring', np.ones((128, 128, 3)), (lambda q: clamp(np.exp(-((q - .88) / .045) ** 2) + .30 * np.exp(-((q - .80) / .10) ** 2)) * (q < 1))(np.hypot(*(np.mgrid[0:128, 0:128] - 63.5)) / 64))
    # star for the moment of the early finish
    st = clamp(np.exp(-np.abs(xx) / 1.5) * np.exp(-np.abs(yy) / 9) + np.exp(-np.abs(yy) / 1.5) * np.exp(-np.abs(xx) / 9) + np.exp(-(d / .16) ** 2)) * clamp((1 - d) * 3)
    save('star', np.ones((s, s, 3)), st)
    # crescent of a blade, drawn in fat pixels like the sprites
    s = 72; yy, xx = np.mgrid[0:s, 0:s] - (s - 1) / 2.
    r1 = np.hypot(xx, yy) / 34; r2 = np.hypot(xx + 11, yy - 3) / 33; an = np.arctan2(yy, xx)
    v = clamp((1 - r1) * 12) * clamp((r2 - .93) * 6)
    v = np.ceil(clamp(v) * 4) / 4 * (r1 < 1)
    save('slash', np.ones((s, s, 3)), v)
    # burst: uneven spikes of light
    s = 128; yy, xx = np.mgrid[0:s, 0:s] - (s - 1) / 2.; an = np.arctan2(yy, xx); d = np.hypot(xx, yy) / 64
    r = np.random.default_rng(4); v = np.zeros((s, s))
    for i in range(15):
        a0 = i / 15 * 2 * np.pi + r.normal(0, .1); L = .5 + .5 * r.random(); da = np.abs(np.angle(np.exp(1j * (an - a0))))
        v = np.maximum(v, clamp(1 - da * 64 * d / (5.5 * clamp(1 - d / L) + .01)) * (d < L))
    save('burst', np.ones((s, s, 3)), clamp(gf(v, .7) + np.exp(-(d / .22) ** 2)))
    h, w = 60, 80; yy, xx = np.mgrid[0:h, 0:w].astype(float)
    q = ((xx - 39.5) / 46) ** 2 + ((yy - 30) / 40) ** 2
    k = clamp(1 - .62 * clamp(q - .30) ** 1.15)[..., None]
    save('vignette', clamp(np.array([1., 1., 1.]) * k + (1 - k) * C('2a2050') * .55))


if __name__ == '__main__':
    todo = sys.argv[1:] or ['near', 'light']
    for t in todo: globals()[t]()
