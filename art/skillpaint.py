"""Small painter for the 48x48 skill icons.

Shapes are drawn as masks at eight times the size. Every layer is then lit as if
it was a rounded (or cut) relief with the light from the upper right, reduced to
native pixels and mapped to a hand-picked colour ramp, with a dark outline. So
all icons share one light, one line and one pixel size.

Coordinates are native pixels, x to the right and y down, 0..48. `at` moves,
turns and scales everything drawn inside it. With FINE=2 in the environment every
native pixel becomes two by two of its own, for the buttons of the fight.
"""
from contextlib import contextmanager
import math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

N, SS = 48, 8
W = N * SS
F = int(os.environ.get('FINE', 1)); M, CELL = N * F, SS // F          # pixels of the finished picture, and how much of a mask one of them covers
LIGHT = np.array([.52, -.62, .58]); LIGHT /= np.linalg.norm(LIGHT)
INK = (15, 10, 22)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .47


def hx(s):
    if not isinstance(s, str): return tuple(s)
    s = s.lstrip('#')
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def ramp(s):
    """Colours from dark to light, written as 'aabbcc ddeeff ...'."""
    return [hx(c) for c in s.split()]


def mix(a, b, t):
    a, b = hx(a), hx(b)
    return tuple(int(round(p + (q - p) * t)) for p, q in zip(a, b))


# --- transform -------------------------------------------------------------

_M = [np.eye(3)]


@contextmanager
def at(x=0, y=0, rot=0, s=1, sx=1, sy=1):
    a = math.radians(rot); c, n = math.cos(a), math.sin(a)
    m = np.array([[c * s * sx, -n * s * sy, x], [n * s * sx, c * s * sy, y], [0, 0, 1.]])
    _M.append(_M[-1] @ m)
    try: yield
    finally: _M.pop()


def tr(pts):
    p = np.atleast_2d(np.asarray(pts, float))
    return p @ _M[-1][:2, :2].T + _M[-1][:2, 2]


def unit():
    return math.sqrt(abs(np.linalg.det(_M[-1][:2, :2])))


# --- shapes: every function returns a mask of W x W ------------------------

def smooth(pts, closed=False, n=10):
    """Catmull-Rom curve through the points."""
    p = [np.array(q, float) for q in pts]
    if len(p) < 3 and not closed: return np.array(p)
    k = len(p); out = []
    for i in range(k if closed else k - 1):
        if closed: a, b, c, d = p[i - 1], p[i], p[(i + 1) % k], p[(i + 2) % k]
        else: a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, k - 1)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: out.append(p[-1])
    return np.array(out)


def _fill(p):
    im = Image.new('L', (W, W), 0)
    ImageDraw.Draw(im).polygon([(float(x) * SS - .5, float(y) * SS - .5) for x, y in p], fill=1)
    return np.asarray(im).astype(bool)


def poly(*pts): return _fill(tr(pts))
def blob(*pts): return _fill(tr(smooth(pts, True)))


def ell(cx, cy, rx, ry=None, rot=0):
    ry = rx if ry is None else ry
    a = np.linspace(0, 2 * np.pi, 72, endpoint=False); r = math.radians(rot)
    x, y = rx * np.cos(a), ry * np.sin(a)
    return _fill(tr(np.stack([cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)], 1)))


def rect(x0, y0, x1, y1, r=0):
    if r <= 0: return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))
    r = min(r, abs(x1 - x0) / 2, abs(y1 - y0) / 2); p = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for a in np.radians(np.linspace(a0, a0 + 90, 8)): p.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly(*p)


def line(pts, w, curve=True):
    """Stroke with round ends; w is one width or widths spread along the path."""
    p = tr(smooth(pts, n=12) if curve else pts)
    ws = np.atleast_1d(np.asarray(w, float)) * unit()
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    n = max(2, int(L[-1] * SS / 2.5) + 1); s = np.linspace(0, L[-1], n)
    x, y = np.interp(s, L, p[:, 0]) * SS, np.interp(s, L, p[:, 1]) * SS
    r = np.interp(s, np.linspace(0, L[-1], len(ws)), ws) * SS / 2
    im = Image.new('L', (W, W), 0); d = ImageDraw.Draw(im)
    for a, b, q in zip(x, y, r):
        if q > .3: d.ellipse((a - q - .5, b - q - .5, a + q - .5, b + q - .5), fill=1)
    return np.asarray(im).astype(bool)


def arcpts(cx, cy, r, a0, a1, ry=None, n=24):
    ry = r if ry is None else ry
    return [(cx + r * math.cos(a), cy + ry * math.sin(a)) for a in np.radians(np.linspace(a0, a1, n))]


def arc(cx, cy, r, a0, a1, w, ry=None): return line(arcpts(cx, cy, r, a0, a1, ry), w, False)
def ring(cx, cy, r, w, ry=None):
    ry = r if ry is None else ry
    return ell(cx, cy, r + w / 2, ry + w / 2) & ~ell(cx, cy, r - w / 2, ry - w / 2)


def star(cx, cy, r, r2, n=5, rot=-90):
    return poly(*[(cx + (r if i % 2 == 0 else r2) * math.cos(a), cy + (r if i % 2 == 0 else r2) * math.sin(a))
                  for i, a in enumerate(np.radians(rot + np.arange(2 * n) * 180 / n))])


def grow(m, r):
    """The mask grown (r > 0) or shrunk by r native pixels."""
    if r >= 0: return nd.distance_transform_edt(~m) <= r * SS
    return nd.distance_transform_edt(m) > -r * SS


def low(a): return a.reshape(M, CELL, M, CELL).mean((1, 3))


def wider(m): return nd.binary_dilation(m, iterations=F)


def noise(seed, scale, sy=None):
    """Smooth noise in -1..1 at native size; scale is the grain in pixels."""
    r = np.random.default_rng(seed)
    a = nd.gaussian_filter(r.standard_normal((N, N)), (sy or scale, scale), mode='wrap')
    a = a / (np.abs(a).max() + 1e-9)
    return a if F == 1 else nd.zoom(a, F, order=2, mode='grid-wrap', grid_mode=True)


Y, X = (np.mgrid[0:M, 0:M] + .5) / F


class Icon:
    def __init__(self):
        self.a = np.zeros((M, M, 3)); self.fig = np.zeros((M, M), bool)

    # --- background --------------------------------------------------------
    def bg(self, cols, x=24, y=22, r=30, power=1., rays=0, tex=.10, seed=1, swirl=0, floor=None, turn=0, streak=None):
        """Radial light at x, y over the ramp cols (dark to light)."""
        cols = ramp(cols) if isinstance(cols, str) else cols
        d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x)
        v = np.clip(1 - d / r, 0, 1) ** 1.15 * power
        v = v + tex * .7 * noise(seed, 2.4, 1.1) + tex * noise(seed + 9, 5)
        if rays: v += .13 * power * np.sign(np.sin(an * rays + turn)) * np.clip(d / 12, 0, 1) * np.clip(1.5 - d / r, 0, 1)
        if swirl: v += .12 * np.sin(an * 3 + d * swirl)
        if streak: # painted streaks along one direction (degrees)
            t = math.radians(streak); v += .10 * np.sin((X * math.sin(t) - Y * math.cos(t)) * 1.3 + 3 * noise(seed + 3, 7))
        if floor is not None: v = np.where(Y > floor, v * .55, v)
        k = np.clip(v * (len(cols) - 1) + np.tile(BAYER, (M // 4, M // 4)) * .16 + .4, 0, len(cols) - 1).astype(int)
        self.a[:] = np.array(cols, float)[k]
        return self

    def glow(self, x, y, r, col, k=.8, steps=4):
        """Round light over everything so far, in clean steps."""
        d = np.clip(1 - np.hypot(X - x, Y - y) / r, 0, 1) ** 1.3 * k
        self._add(d, col, steps)

    def halo(self, mask, col, r=4, k=.8, steps=4):
        """Light around a shape."""
        d = low(nd.distance_transform_edt(~mask)) / SS
        self._add(np.clip(1 - d / r, 0, 1) ** 1.2 * k, col, steps)

    def _add(self, d, col, steps):
        d = np.floor(d * steps + np.tile(BAYER, (M // 4, M // 4)) * .22 + .5) / steps
        c = np.array(hx(col), float); d = np.clip(d, 0, 1)[..., None]
        self.a = self.a + (255 - self.a) * (c / 255) * d

    # --- layers ------------------------------------------------------------
    def put(self, mask, cols, bevel=3, out=INK, v=0., k=1., sharp=False, tex=0., seed=5, grain=(1.2, 1.2),
            grad=.10, th=.5, rim=None, gloss=0., clip=None, lines=True, soft=.7):
        """A lit layer. sharp: cut like a blade instead of rounded."""
        cols = ramp(cols) if isinstance(cols, str) else [hx(c) for c in cols]
        if clip is not None: mask = mask & clip
        cov = low(mask.astype(float)); m = cov >= th
        if not m.any(): return m
        d = nd.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1] / SS
        bevel = bevel * unit() if unit() < 1 else bevel
        t = np.clip(d / bevel, 0, 1)
        h = bevel * (t if sharp else np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)))
        h = nd.gaussian_filter(h, SS * (.25 if sharp else .7))
        gy, gx = np.gradient(h * SS)
        q = 1 / np.sqrt(gx * gx + gy * gy + 1)
        val = .10 + .78 * k * (-gx * LIGHT[0] - gy * LIGHT[1] + LIGHT[2]) * q + (1 - k) * .45
        val = low(val * mask) / np.maximum(cov, 1e-6)
        ys, xs = np.where(m); cx, cy = (xs.min() + xs.max()) / 2 / F, (ys.min() + ys.max()) / 2 / F
        size = max(np.ptp(xs) / F, np.ptp(ys) / F, 4)
        val += v + grad * ((X - cx) - (Y - cy)) / size
        if tex: val += tex * noise(seed, *grain)
        val += gloss * np.clip(val - .66, 0, 1) * 2
        L = np.clip(val * len(cols), 0, len(cols) - 1).astype(int)
        L = self._clean(L, m)
        if lines: self._outline(m, cols, out)
        self.a[m] = np.array(cols, float)[L][m]
        if rim is not None: # light from behind on the upper right edge
            up, ri = np.roll(m, F, 0), np.roll(m, -F, 1)
            self.a[m & (~up | ~ri) & ~(np.roll(self.fig, F, 0) & np.roll(self.fig, -F, 1))] = hx(rim)
        self.fig |= m
        return m

    def _outline(self, m, cols, out):
        if out is None: return
        o = wider(m) & ~m
        inner = o & self.fig
        self.a[o & ~self.fig] = hx(out)
        self.a[inner] = self.a[inner] * .30 + np.array(mix(cols[0], INK, .45)) * .70

    @staticmethod
    def _clean(L, m):
        """Single stray pixels look like noise: they take the level next to them."""
        for _ in range(2):
            o = L.copy()
            for y, x in zip(*np.where(m)):
                nb = [L[b, a] for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= a < M and 0 <= b < M and m[b, a]]
                if len(nb) >= 3 and L[y, x] not in nb: o[y, x] = max(set(nb), key=nb.count)
            L = o
        return L

    def flat(self, mask, col, th=.5, alpha=1., out=None):
        """One plain colour."""
        m = low(mask.astype(float)) >= th
        if out is not None: self._outline(m, [hx(col)], out)
        self.a[m] = self.a[m] * (1 - alpha) + np.array(hx(col), float) * alpha
        self.fig |= m & (alpha > .8)
        return m

    def fire(self, mask, cols, step=1.4, th=.42, up=0., out=None, tex=0., seed=3, halo=None, hr=4, hk=.6):
        """Light instead of matter: the colour follows the distance to the edge, cols run from the rim inwards.
        up > 0 makes the upper end cooler."""
        cols = ramp(cols) if isinstance(cols, str) else [hx(c) for c in cols]
        if halo: self.halo(mask, halo, hr, hk)
        cov = low(mask.astype(float)); m = cov >= th
        if not m.any(): return m
        d = low(nd.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1]) / SS
        ys = np.where(m)[0]; t = ((ys.max() + 1) / F - Y) / max(np.ptp(ys) / F, 1)
        q = d / step - up * t * len(cols) + (tex * noise(seed, 1.5) if tex else 0)
        L = self._clean(np.clip(q, 0, len(cols) - 1).astype(int), m)
        if out is not None: self._outline(m, cols, out)
        self.a[m] = np.array(cols, float)[L][m]
        self.fig |= m
        return m

    def dim(self, mask, f=.6, th=.5):
        """A shadow."""
        m = low(mask.astype(float)) >= th
        self.a[m] = self.a[m] * f + np.array(INK) * (1 - f) * .5

    def px(self, x, y, col):
        if 0 <= x < N and 0 <= y < N: y, x = int(y) * F, int(x) * F; self.a[y:y + F, x:x + F] = hx(col)

    def twinkle(self, x, y, r, col='ffffff', core='ffffff'):
        """Four-pointed star made of whole pixels."""
        x, y = int(x), int(y)
        if F > 1: # its arms run out to a point
            u, v = np.abs(X - x - .5), np.abs(Y - y - .5); d = np.maximum(u, v); m = np.sqrt(u) + np.sqrt(v) < math.sqrt(r + .9); t = np.clip(1 - d / (r * .6 + .1), 0, 1)[..., None]
            self.a[m] = (np.array(hx(col)) * (1 - t) + np.array(hx(core)) * t)[m]; return
        for i in range(1, r + 1):
            c = mix(col, core, max(0, 1 - i / (r * .6 + .1))) if i < r or r < 3 else col
            for a, b in ((i, 0), (-i, 0), (0, i), (0, -i)): self.px(x + a, y + b, c)
        if r > 3:
            for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1)): self.px(x + a, y + b, mix(col, core, .5))
        self.px(x, y, core)

    def motes(self, n, col, seed=1, box=(3, 3, 45, 45), big=.3, behind=True):
        """Loose sparks; behind: only where nothing is painted yet."""
        r = np.random.default_rng(seed); c = [hx(q) for q in (ramp(col) if isinstance(col, str) else col)]
        for _ in range(n):
            x, y = int(r.uniform(box[0], box[2])), int(r.uniform(box[1], box[3])); q = c[r.integers(len(c))]
            if F > 1:
                big_ = r.random() < big; m = np.hypot(X - x - (1 if big_ else .5), Y - y - (1 if big_ else .5)) < (1.15 if big_ else .55); self.a[m & ~self.fig if behind else m] = q; continue
            for a, b in [(0, 0)] + ([(1, 0), (0, 1), (1, 1)] if r.random() < big else []):
                if x + a < N and y + b < N and not (behind and self.fig[y + b, x + a]): self.px(x + a, y + b, q)

    def done(self):
        a = np.clip(self.a, 0, 255)
        edge = np.minimum.reduce([X, Y, N - X, N - Y])
        a = np.where((edge < 2)[..., None], a * .80, a)
        a[edge < 1] = (13, 9, 18)
        return Image.fromarray(a.round().astype(np.uint8), 'RGB')
