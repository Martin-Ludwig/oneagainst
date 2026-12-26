"""Skies, meadows, trees and the last touch of the large pictures."""
import numpy as np
import cv2
from trace import Scene, hx, screen, shoot
from model import V, rot, unit, grid_mesh, smooth_path

lerp = lambda a, b, t: a + (b - a) * t


def ramp(t, stops):
    x = [s[0] for s in stops]; c = np.array([hx(s[1]) for s in stops]); t = np.clip(t, x[0], x[-1]); return np.stack([np.interp(t, x, c[:, k]) for k in range(3)], -1).astype(np.float32)


def noise(h, w, cell, octaves=4, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); a = 1.; tot = 0.
    for _ in range(octaves): g = r.random((int(h / cell) + 3, int(w / cell) + 3)).astype(np.float32); out += a * cv2.resize(g, (int(g.shape[1] * cell), int(g.shape[0] * cell)), interpolation=cv2.INTER_CUBIC)[:h, :w]; tot += a; a *= .5; cell = max(cell / 2, 2)
    return out / tot


class Sky:
    """The painted background. All places are given as parts of the width, from the upper left corner."""

    def __init__(s, W, H, stops): s.W, s.H = W, H; s.y, s.x = np.mgrid[0:H, 0:W].astype(np.float32) / W; s.a = ramp(s.y / (H / W), stops)

    def glow(s, x, y, r, color, k=1., flat=1.):
        d = np.hypot(s.x - x, (s.y - y) * flat) / r; s.a += (np.exp(-d * d) * k)[..., None] * hx(color).astype(np.float32) * (1.1 - np.clip(s.a, 0, 1)); return s

    def disc(s, x, y, r, color):
        d = np.hypot(s.x - x, s.y - y); m = np.clip((r - d) * s.W / 1.5, 0, 1)[..., None]; s.a = s.a * (1 - m) + hx(color).astype(np.float32) * m; return s

    def moon(s, x, y, r, color='e8ecff', dark='a8b4dc'):
        s.glow(x, y, r * 3.4, '8ca0e8', .5); s.disc(x, y, r, color); g = np.random.default_rng(2); d = np.hypot(s.x - x, s.y - y)
        for _ in range(9): a, q, R = g.uniform(0, 6.3), g.uniform(0, .75) * r, g.uniform(.08, .24) * r; m = (np.clip((R - np.hypot(s.x - x - q * np.cos(a), s.y - y - q * np.sin(a))) * s.W / 2, 0, 1) * (d < r) * .5)[..., None]; s.a = s.a * (1 - m) + hx(dark).astype(np.float32) * m
        return s

    def stars(s, n, low, seed=1, k=1.):
        g = np.random.default_rng(seed); layer = np.zeros_like(s.a)
        for _ in range(n):
            x, y = g.uniform(0, s.W), g.uniform(0, 1) ** 1.3 * low * s.W; b = g.uniform(.2, 1) ** 2 * (1 - y / (low * s.W)) ** .5 * k; r = max(s.W / 2560 * (1 + 2.2 * (g.random() < .06)), .6); cv2.circle(layer, (int(x * 8), int(y * 8)), int(r * 8 * (1 + b)), [float(q) * b for q in hx(g.choice(['ffffff', 'cfe0ff', 'ffe8cc']))], -1, cv2.LINE_AA, 3)
        s.a = np.maximum(s.a, s.a + layer); return s

    def cloud(s, x, y, w, h, light, mid, dark, sun=(0, -1), seed=0, n=90, soft=1.):
        """A heap of round puffs with a flat foot. light falls from the direction sun."""
        g = np.random.default_rng(seed); W = s.W; sun = np.array(sun, float) / np.hypot(*sun); L, M, D = (hx(c).astype(np.float32) for c in (light, mid, dark)); puffs = []
        for i in range(n): u = g.uniform(-1, 1); top = (1 - abs(u) ** 1.7) * (.62 + .38 * np.sin(u * 7 + seed) ** 2); v = g.uniform(0, 1) * top; r = h * g.uniform(.16, .34) * (1.1 - .55 * abs(u)); puffs.append((v, x + u * w / 2, y - v * h, r))
        x0, x1 = int(max((x - w * .75) * W, 0)), int(min((x + w * .75) * W, W)); y0, y1 = int(max((y - h * 1.7) * W, 0)), int(min((y + h * .6) * W, s.H))
        if x1 <= x0 or y1 <= y0: return s
        X, Y = s.x[y0:y1, x0:x1], s.y[y0:y1, x0:x1]; col = np.zeros((*X.shape, 3), np.float32); al = np.zeros(X.shape, np.float32); wob = (noise(*X.shape, max(h * W * .10, 4), 3, seed + 9) - .5) * h * .22
        for v, px, py, r in sorted(puffs, key=lambda p: -p[0]):
            dx, dy = X - px, Y - py; d = np.hypot(dx, dy) + wob; m = np.clip((r - d) / (r * .16 * soft), 0, 1); t = np.clip(.46 + .62 * (dx * sun[0] + dy * sun[1]) / r + .30 * (v - .25), 0, 1)[..., None]; c = np.where(t < .5, D + (M - D) * t * 2, M + (L - M) * (t * 2 - 1)); col = col * (1 - m[..., None]) + c * m[..., None]; al = al * (1 - m) + m
        foot = np.clip((y + h * .10 - Y + wob) / (h * .22), 0, 1); al = al * foot; s.a[y0:y1, x0:x1] = s.a[y0:y1, x0:x1] * (1 - al[..., None]) + col * foot[..., None]; return s

    def wisps(s, color, k, cell=(.5, .05), seed=4, y0=0., y1=1., cut=.52):
        n = cv2.resize(noise(int(s.H / (cell[1] / cell[0])), s.W, cell[0] * s.W, 5, seed), (s.W, s.H), interpolation=cv2.INTER_LINEAR); m = np.clip((n - cut) * 5, 0, 1) * k * np.clip((s.y - y0) / .04, 0, 1) * np.clip((y1 - s.y) / .06, 0, 1); s.a = s.a * (1 - m[..., None]) + hx(color).astype(np.float32) * m[..., None]; return s

    def range(s, y, high, color, seed=0, cell=.12, haze=None, spiky=0.):
        """Far hills, or the tops of far trees when spiky."""
        n = noise(4, s.W, cell * s.W, 5, seed)[1]; top = y - (n - .35) * high * 2
        if spiky: top = top - spiky * np.abs(np.sin(np.arange(s.W) / s.W * 190 + 6 * noise(4, s.W, s.W * .03, 2, seed + 1)[1]))
        m = np.clip((s.y - top) * s.W / 1.5, 0, 1)[..., None]; c = hx(color).astype(np.float32); f = c if haze is None else c + (hx(haze).astype(np.float32) - c) * np.clip((s.y - y + high) / (high * 2.5), 0, 1)[..., None]; s.a = s.a * (1 - m) + f * m; return s


# ---- the ground and what grows on it

GRASS = [('18402c', '2c6a3c', '5c9c3c', 'a8cc4c', 'e8f088'), ('163a34', '27603c', '4c8c40', '90bc4c', 'd4e47c'), ('28442c', '4c7434', '84a83c', 'c8d058', 'fcf09c')]
SOIL = ('2c1c2c', '503038', '7c5044', 'a87c58', 'd8b480')


def ground(sc, height, x=(-900, 900), z=(-1200, 260), n=(220, 220), mat=None, grain=.3, power=1.):
    """A surface over x and z. height(x, z) works on arrays."""
    X, Z = np.meshgrid(np.linspace(*x, n[0]), z[1] - (z[1] - z[0]) * np.linspace(0, 1, n[1]) ** power); P = np.stack([X, height(X, Z), Z], -1); v, nn = grid_mesh(P); nn = np.where(nn[..., 1:2] < 0, -nn, nn); sc.triangles(v, nn, sc.material('ground' + str(mat), mat or GRASS[0], 0, 0, grain=grain), ink=0)


def blades(sc, height, spots, tall=8., wide=1.0, mats=GRASS, seed=0, bend=(1.5, 0), bias=0., up=.8):
    """Grass: three triangles for each blade. spots: (n, 2) places in x and z, tall may be an array."""
    g = np.random.default_rng(seed); n = len(spots); x, z = spots[:, 0], spots[:, 1]; y = height(x, z); h = tall * g.uniform(.55, 1.25, n); a = g.uniform(0, np.pi, n); w = wide * g.uniform(.6, 1.2, n); d = np.stack([np.cos(a) * w, 0 * a, np.sin(a) * w * .5], 1) / 2; l = np.stack([bend[0] * h / 8 + g.normal(0, 1.5, n) * h / 8, 0 * h, bend[1] * h / 8 + g.normal(0, 1.2, n) * h / 8], 1)
    b = np.stack([x, y - .3, z], 1); m = b + np.stack([0 * h, h * .55, 0 * h], 1) + l * .35; t = b + np.stack([0 * h, h, 0 * h], 1) + l; v = np.concatenate([np.stack([b - d, b + d, m + d * .7], 1), np.stack([b - d, m + d * .7, m - d * .7], 1), np.stack([m - d * .7, m + d * .7, t], 1)])
    N = unit(np.stack([g.normal(0, .5, n), np.full(n, up), g.normal(.25, .4, n)], 1)); N = np.tile(N, (3, 1))[:, None].repeat(3, 1); ids = np.array([sc.material('blade%d%s' % (i, c[1]), c, 0, bias) for i, c in enumerate(mats)]); sc.triangles(v, N, np.tile(ids[g.integers(0, len(mats), n)], 3), ink=0)


def scatter(n, x, z, seed=0, power=1.6, keep=None):
    """Places that get rarer with the distance."""
    g = np.random.default_rng(seed); p = np.stack([g.uniform(*x, n), z[1] - (z[1] - z[0]) * g.uniform(0, 1, n) ** power], 1); return p if keep is None else p[keep(p[:, 0], p[:, 1])]


def flowers(sc, height, spots, colors=('f8f0e0', 'f8c848', 'c890e0', 'f08c98'), seed=0, k=1., tall=6.):
    g = np.random.default_rng(seed); st = sc.material('stem', ('1c4c30', '3c7c3c', '7cac48'), 0)
    for i, (x, z) in enumerate(spots):
        y = height(np.array([x]), np.array([z]))[0]; h = tall * g.uniform(.7, 1.3) * k; q = V(x + g.normal(0, .8), y + h, z); b = V(x, y, z); sc.triangles([[b - (.25, 0, 0), b + (.25, 0, 0), q]], [[[0, 1, .3]] * 3], st, ink=0); c = g.choice(colors); col = hx(c); m = sc.material('petal' + c, [tuple(np.clip(col * f + o, 0, 1) * 255) for f, o in ((.45, .05), (.75, .04), (1, 0), (1, .12))], 0, .1); e = rot('x', g.uniform(20, 60)) @ rot('z', g.uniform(-25, 25)); r = g.uniform(1.1, 1.6) * k
        sc.ellipsoids([q + e @ V(np.cos(a) * r, 0, np.sin(a) * r) for a in np.arange(5) * 1.2566], [e @ rot('y', -np.degrees(a)) @ np.diag([r * .85, .25 * k, r * .6]) for a in np.arange(5) * 1.2566], m, ink=0); sc.ellipsoids([q + e @ V(0, .2 * k, 0)], [np.eye(3) * r * .5], sc.material('eye', ('a85c20', 'f8b840', 'ffe890'), 0, .1), ink=0)


LEAF = ('123430', '1f5440', '3c7c42', '7cac48', 'd0d864')
BARK = ('20141f', '40282c', '6a463a', '94694a', 'c89c6c')


def tube(sc, pts, radii, mat, sides=12, ink=0, grain=0.):
    from model import Model
    m = Model(); m.mats['m'] = (mat, .05, 0, grain); m.tube(pts, radii, 'm', curve=len(pts) > 2, sides=sides); m.put(sc, ink=ink)


def tree(sc, at, tall=230., wide=150., seed=0, leaf=LEAF, bark=BARK, leaves=9000, size=5., crown=.42, puffs=16, lean=0., bias=0.):
    """A trunk with roots, and round heaps of leaves that catch the light as one."""
    g = np.random.default_rng(seed); at = V(*at); r = tall * .042; top = at + V(lean * tall, tall * .62, 0); mid = lerp(at, top, .5) + V(g.normal(0, 1) * r, 0, g.normal(0, 1) * r)
    tube(sc, [at + V(0, -4, 0), lerp(at, mid, .4), mid, top], [r * 1.7, r * 1.05, r * .85, r * .55], bark, grain=.35)
    for a in np.arange(6) * 1.05 + g.uniform(0, 1): tube(sc, [at + V(0, r * 1.8, 0), at + V(np.cos(a) * r * 1.6, r * .5, np.sin(a) * r * 1.6), at + V(np.cos(a) * r * 3.2, -r * .4, np.sin(a) * r * 3.2)], [r * .7, r * .55, r * .2], bark, 8, grain=.3)
    c = at + V(lean * tall * 1.2, tall * .74, 0); balls = [(c, wide * .33)]
    for i in range(puffs): a, y = g.uniform(0, 6.283), g.uniform(-.55, .85); q = np.sqrt(max(1 - y * y, .1)); balls.append((c + V(np.cos(a) * q * wide * .40, y * tall * .26, np.sin(a) * q * wide * .36), wide * g.uniform(.15, .25)))
    for b, _ in balls[1:7]: tube(sc, [lerp(mid, top, g.uniform(.2, .8)), lerp(top, b, .5) + V(0, -6, 0), b], [r * .42, r * .3, r * .15], bark, 8)
    m = sc.material('leaf%s%.2f' % (leaf[1], bias), leaf, 0, bias); dark = sc.material('inner' + leaf[0], leaf[:3], 0, -.08); sc.ellipsoids([b for b, _ in balls], [np.diag([q * .86, q * .74, q * .86]) for _, q in balls], dark, ink=0)
    w = np.array([q * q for _, q in balls]); k = g.choice(len(balls), leaves, p=w / w.sum()); d = unit(g.normal(0, 1, (leaves, 3))); B = np.array([b for b, _ in balls])[k]; q = np.array([q for _, q in balls])[k, None]; p = B + d * q * V(1, .88, 1) * g.uniform(.84, 1.06, (leaves, 1)); n = unit(d + (p - c) / wide * .7 + V(0, .25, 0)); e = unit(np.cross(d, unit(g.normal(0, 1, (leaves, 3))))); f = np.cross(d, e); e = unit(e + d * g.uniform(-.7, .7, (leaves, 1))); s = size * g.uniform(.6, 1.3, (leaves, 1))
    v = np.concatenate([np.stack([p - e * s, p + f * s * .55, p + e * s], 1), np.stack([p - e * s, p - f * s * .55, p + e * s], 1)]); sc.triangles(v, np.tile(n[:, None], (2, 3, 1)), m, ink=0)


def bush(sc, at, r=26., seed=0, leaf=LEAF, leaves=1600, size=3.6, bias=0.):
    g = np.random.default_rng(seed); at = V(*at); balls = [(at + V(g.normal(0, r * .6), r * g.uniform(.1, .5), g.normal(0, r * .4)), r * g.uniform(.4, .7)) for _ in range(6)]; m = sc.material('leaf%s%.2f' % (leaf[1], bias), leaf, 0, bias); dark = sc.material('inner' + leaf[0], leaf[:3], 0, -.08); sc.ellipsoids([b for b, _ in balls], [np.eye(3) * q * .85 for _, q in balls], dark, ink=0)
    k = g.integers(0, 6, leaves); d = unit(g.normal(0, 1, (leaves, 3))); p = np.array([b for b, _ in balls])[k] + d * np.array([q for _, q in balls])[k, None] * g.uniform(.86, 1.08, (leaves, 1)); e = unit(np.cross(d, unit(g.normal(0, 1, (leaves, 3))))); f = np.cross(d, e); s = size * g.uniform(.6, 1.3, (leaves, 1)); n = unit(d + V(0, .3, 0)); sc.triangles(np.concatenate([np.stack([p - e * s, p + f * s * .5, p + e * s], 1), np.stack([p - e * s, p - f * s * .5, p + e * s], 1)]), np.tile(n[:, None], (2, 3, 1)), m, ink=0)


def rock(sc, at, r, seed=0, mat=('241c34', '443a54', '6c6074', '9c8c90', 'd4c0ac'), ink=0):
    from model import Model
    from raster import crag
    m = Model(); m.mats['r'] = (mat, .05, 0, .3); m.hull(V(*at) + V(0, r * .3, 0), crag(seed, r, r * .7, r * .8, 22), 'r'); m.put(sc, ink=ink)


def ring(sc, at=(0, .6, 0), r=120., color=('ffb840', 'ffe07c', 'fff6c8', 'ffffff'), w=1.6, cut=None, height=None, flat=.5):
    """The ring of light that the ship draws on the ground."""
    m = sc.material('ring' + color[0], color, 0, 0, 1.2); a = np.linspace(0, 2 * np.pi, 241); tri = []
    for i in range(240):
        if cut and (i % (240 // cut)) > 240 // cut * .72: continue
        for r0, r1 in ((r - w, r + w), (r * .955 - w * .3, r * .955 + w * .3)):
            q = [V(at[0] + k * np.cos(b), 0, at[2] + k * np.sin(b)) for b in a[i:i + 2] for k in (r0, r1)]
            for p in q: p[1] = at[1] + (height(np.array([p[0]]), np.array([p[2]]))[0] if height else 0)
            tri += [(q[0], q[1], q[2]), (q[1], q[3], q[2])]
    sc.triangles(tri, np.tile([0, 1., 0], (len(tri), 3, 1)), m, ink=0)


def steam(img, x, y, h, color='ffffff', k=.35, seed=0):
    """Two or three soft threads that rise from a place in the picture, given in pixels."""
    H, W = img.shape[:2]; l = np.zeros((H, W), np.float32); g = np.random.default_rng(seed)
    for j in range(3):
        ph = g.uniform(0, 6); x0 = x + (j - 1) * h * .13; t = np.linspace(0, 1, 60); X = x0 + np.sin(t * 6 + ph) * h * .055 * (.3 + t); Y = y - t * h * g.uniform(.75, 1.1)
        for a in range(59): cv2.line(l, (int(X[a]), int(Y[a])), (int(X[a + 1]), int(Y[a + 1])), float(np.sin(np.pi * t[a]) ** .7), max(int(h * .05 * (.5 + t[a])), 1), cv2.LINE_AA)
    l = cv2.GaussianBlur(l, (0, 0), h * .022) * k; return img * (1 - l[..., None]) + hx(color).astype(np.float32) * l[..., None]


def finish(img, far, shine, bloom=.55, rays=None, tone=1.08, sat=1.08, vig=.35, warm=None, denoise=True, lift='1a1030'):
    """Bloom, beams of the sun and a soft dark edge. rays: (x, y, power, colour), the place in pixels."""
    H, W = img.shape[:2]; k = W / 2560.; img = img.astype(np.float32)
    if denoise: img = cv2.bilateralFilter(np.clip(img, 0, 1.6), 0, .055, 2.6 * k); img = cv2.bilateralFilter(img, 0, .04, 1.8 * k)
    small = lambda a, f=4: cv2.resize(a, (W // f, H // f), interpolation=cv2.INTER_AREA); big = lambda a: cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR); hot = small(shine * .9 + np.clip(img - .82, 0, 1) * 1.0); b = sum(cv2.GaussianBlur(hot, (0, 0), s * k) * w for s, w in ((5, .5), (18, .4), (60, .35)))
    img = img + big(b) * bloom * (1.15 - np.clip(img, 0, 1))
    if rays:
        x, y, p, c = rays; f = 4; src = small((np.clip(img.mean(-1) - .55, 0, 1) * (far > 5e4)).astype(np.float32), f); yy, xx = np.mgrid[0:H // f, 0:W // f].astype(np.float32); acc = np.zeros_like(src); n = 60
        for i in range(n): t = 1 - i / n * .92; acc += cv2.remap(src, x / f + (xx - x / f) * t, y / f + (yy - y / f) * t, cv2.INTER_LINEAR) * (1 - i / n)
        acc = cv2.GaussianBlur(acc / n * 2, (0, 0), 3); img = img + big(acc)[..., None] * p * hx(c).astype(np.float32) * (1.1 - np.clip(img, 0, 1))
    g = img.mean(-1, keepdims=True); img = g + (img - g) * sat; img = np.clip(img * tone, 0, None); img = np.where(img > .8, .8 + .2 * np.tanh((img - .8) / .2), img); img = img + hx(lift).astype(np.float32) * .10 * (1 - np.clip(img * 2, 0, 1))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .72)); img *= (1 - vig * np.clip(d - .45, 0, 1) ** 1.6)[..., None]
    if warm: img = img * (hx(warm).astype(np.float32) * .3 + .7)
    img += np.random.default_rng(1).normal(0, .008, (H, W, 1)).astype(np.float32); return np.clip(img, 0, 1)


def beam(img, top, foot, w0, w1, color, k):
    """A cone of light from top to foot, both in pixels."""
    H, W = img.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip((yy - top[1]) / (foot[1] - top[1]), 0, 1); x = top[0] + (foot[0] - top[0]) * t; w = w0 + (w1 - w0) * t; a = np.clip(1 - np.abs(xx - x) / w, 0, 1) ** .7 * (yy > top[1]) * np.clip((foot[1] - yy) / (w1 * .16) + 1, 0, 1) * (1 - .55 * t) * k; a = cv2.GaussianBlur(a, (0, 0), W / 500); return img + a[..., None] * hx(color).astype(np.float32) * (1.1 - np.clip(img, 0, 1))


def specks(img, n, area, color, size=(1.5, 5), seed=0, k=.8, drift=(0, 0)):
    """Fireflies, dust in the light or sparks."""
    g = np.random.default_rng(seed); H, W = img.shape[:2]; l = np.zeros_like(img); s = W / 2560
    for _ in range(n): x, y, r = g.uniform(area[0], area[2]) * W, g.uniform(area[1], area[3]) * H, g.uniform(*size) * s; c = [float(q) * g.uniform(.3, 1) for q in hx(color)]; cv2.line(l, (int(x * 8), int(y * 8)), (int((x + drift[0] * r) * 8), int((y + drift[1] * r) * 8)), c, max(int(r), 1), cv2.LINE_AA, 3)
    return img + (cv2.GaussianBlur(l, (0, 0), 1.2 * s) + cv2.GaussianBlur(l, (0, 0), 9 * s) * 1.4) * k * (1.1 - np.clip(img, 0, 1))
