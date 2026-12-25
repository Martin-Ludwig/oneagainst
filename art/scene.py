"""Paints the layers of the Green Meadow diorama into assets.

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


# ---------------------------------------------------------------- far: sky, hills, forest edge
def far():
    H = 300
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    img = ramp(yy / H, [(0, '2f6c90'), (.26, '5fa3ae'), (.5, 'bccfa0'), (.72, 'f6d890'), (1, 'f8dc98')])
    sun = np.exp(-(((xx - 560) / 190) ** 2 + ((yy - 95) / 120) ** 2))
    img = img + sun[..., None] * C('ffc870') * .34
    cl = noise(H, W, 110, 5, 3); cl = clamp((cl - .50) * 5) * clamp(1.15 - yy / 190)
    img = over(img, ramp(clamp(.25 + noise(H, W, 40, 3, 4)), [(0, 'c9d8d0'), (1, 'fff6dc')]), cl * .75)
    for i, (base, amp, c0, c1, sd) in enumerate(((176, 34, '8fc0b0', 'cfe0ae', 11), (196, 30, '5d9f8c', 'a9cc86', 12))):
        ridge = base - amp * (noise(1, W, 160, 3, sd)[0] - .5) * 3
        m = clamp((yy - ridge) / 2)
        img = over(img, ramp(clamp((yy - ridge) / 60), [(0, c0), (1, c1)]), m)
    al = np.zeros((H, W)); t = img.copy()
    r = np.random.default_rng(5)
    for i in range(26):
        x = i * 30 + r.integers(-12, 12); s = 26 + r.random() * 22
        gap = np.exp(-((x - 420) / 120) ** 2)      # a clearing where the light comes in
        crown(t, al, x, 206 - s * .75 * (1 - .55 * gap), s, s * (1.0 - .35 * gap), C('2c6a64'), C('5fa070'), C('d8dc84'), 60, 8, 20 + i)
    al[222:] = 0
    img = over(img, t, al)
    haze = np.exp(-((yy - 214) / 26) ** 2)
    img = over(img, np.broadcast_to(C('f0d890'), img.shape), haze * .40)
    al = np.zeros((H, W)); t = img.copy()        # a nearer, darker row that opens towards the light
    for i in range(30):
        x = i * 26 + r.integers(-10, 10); gap = np.exp(-((x - 385) / 105) ** 2)
        s = (34 + r.random() * 26) * (1 - .62 * gap)
        crown(t, al, x, 214 - s * .8, s, s, C('173f4a'), C('2f6e5c'), C('a8bc5c'), 70, 8, 70 + i)
        tr = (np.abs(xx - x - 3) < 3) & (yy > 214 - s * .4) & (yy < 232); t[tr] = C('1c3440'); al[tr] = 1
    img = over(img, t, al)
    haze = np.exp(-((yy - 226) / 18) ** 2) + .5 * np.exp(-(((xx - 405) / 150) ** 2 + ((yy - 205) / 40) ** 2))
    img = over(img, np.broadcast_to(C('f8dc8c'), img.shape), clamp(haze * .55))
    img = blur(img, 4.2)
    save('meadow_far', clamp(img), scale=4)


# ---------------------------------------------------------------- mid: framing trees, bushes, bokeh
def mid():
    H = 300
    img = np.zeros((H, W, 3)); al = np.zeros((H, W)); yy, xx = np.mgrid[0:H, 0:W].astype(float)
    r = np.random.default_rng(9)
    def trunk(x, w, top, lean):
        c = x + lean * (H - yy) / H + 5 * np.sin(yy / 31 + x)
        ww = w * (1 + .9 * clamp((yy - 215) / 50) ** 2) * (1 - .25 * (250 - yy) / 250)
        d = (xx - c) / ww; m = (abs(d) < 1) & (yy > top) & (yy < 262)
        v = clamp(.32 + .42 * d + .22 * (noise(H, W, 9, 2, int(x)) - .5))
        img[m] = ramp(v, [(0, '1c2a34'), (.45, '4a4444'), (.8, '9a7650'), (1, 'f0c878')])[m]; al[m] = 1
    trunk(58, 17, 0, 26); trunk(152, 9, 20, -18); trunk(664, 19, 0, -30); trunk(566, 8, 30, 16)
    pal = (C('123c42'), C('2f7050'), C('c4d060'))
    for i, (x, y, rx, ry, n, lf) in enumerate(((40, 30, 120, 62, 330, 13), (160, 18, 96, 40, 200, 12), (690, 26, 120, 66, 330, 13), (570, 10, 100, 36, 180, 12),
                                               (30, 236, 60, 30, 130, 10), (130, 244, 46, 20, 90, 9), (690, 236, 66, 32, 140, 10), (596, 246, 44, 18, 80, 9),
                                               (250, 250, 40, 11, 60, 7), (470, 251, 48, 11, 70, 7), (360, 254, 60, 8, 60, 6))):
        crown(img, al, x, y, rx, ry, *pal, n, lf, 40 + i)
    for i in range(70):
        left = r.random() < .5
        x = r.uniform(-10, 235) if left else r.uniform(495, 730); e = clamp(1 - (x / 235 if left else (730 - x) / 235)); y = 52 + 44 * e + r.normal(0, 8)
        crown(img, al, x, y, 7 + 9 * r.random(), 9 + 10 * r.random(), *pal, 9, 6, 200 + i)
    a = gf(al, 2.6); pre = blur(img * al[..., None], 2.6) / np.maximum(a, .02)[..., None]
    img = clamp(pre)
    # bokeh discs where the sun breaks through the leaves
    for i in range(46):
        side = r.random() < .55
        x = r.normal(660, 60) if side else r.normal(90, 70); y = abs(r.normal(38, 34)); s = 3 + 6 * r.random()
        d = np.hypot(xx - x, yy - y); disc = clamp((s - d) + .5) * (.55 + .45 * clamp((d / s) ** 3)) * (.18 + .4 * r.random()) * clamp(a * 1.4)
        img = clamp(img + disc[..., None] * C('ffe69a') * .9)
    fade = clamp((262 - yy) / 14)
    save('meadow_mid', img, clamp(a) * fade, scale=2, quant=4)


# ---------------------------------------------------------------- ground: drawn as pixel art, then focused at the line of the fight
G0 = 226                    # screen y of the top of this layer
GH = 254


def ground():
    w, h = W // 2, GH // 2      # two screen pixels each
    yh = (212 - G0) / 2
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    d = 40 / (yy - yh + 1e-3)                                   # distance
    u, v = (xx - w / 2) * d, d
    n = noise(400, 1200, 60, 4, 21); n2 = noise(400, 1200, 14, 3, 22)
    ui, vi = np.clip((u * 3.2 + 600).astype(int), 0, 1199), np.clip((v * 38).astype(int), 0, 399)
    base = n[vi, ui]; fine = n2[vi, ui]
    line = (290 - G0) / 2
    # trodden earth where they fight
    wob = 5.5 * (noise(1, w, 50, 3, 5)[0] - .5) * 2
    lane = np.exp(-np.abs((yy - line - .5 - wob * .8) / 6.4) ** 3) * clamp(1.15 - ((xx - w / 2) / (w * .47)) ** 6)
    lane *= clamp(-.10 + 1.75 * noise(h, w, 16, 3, 8))
    t = clamp(.46 + .9 * (base - .5) + .35 * (fine - .5))
    grass = ['143a3a', '1f5440', '347044', '5a9040', '8fb044', 'cfd068']
    earth = ['3c3230', '5c4436', '84603e', 'b0844e', 'd8b06c', 'f4d898']
    G = np.array([C(c) for c in grass]); E = np.array([C(c) for c in earth])
    sunlit = np.exp(-(((xx - 215) / 100) ** 2 + ((yy - line + 5) / 24) ** 2))
    dap = clamp((noise(h, w, 26, 2, 31) - .52) * 5) * .16
    t = clamp(t + .26 * sunlit + dap - .10)
    img = G[np.clip((t * 6).astype(int), 0, 5)]
    # blades, row by row from back to front
    r = np.random.default_rng(3)
    for y in range(3, h):
        size = 1 + (y - yh) / 17
        for _ in range(int(w * .34)):
            x = r.integers(0, w)
            if r.random() < lane[y, x] * 1.5: continue
            k = int(np.clip(t[y, x] * 6 + r.normal(.35, .9), 0, 5)); L = int(size * (.7 + .8 * r.random()) + .5); s = r.choice([-1, 0, 0, 1])
            for j in range(L):
                X, Y = x + (s if j > L * .5 else 0), y - j
                if 0 <= X < w and 0 <= Y: img[Y, X] = G[min(k + (1 if j >= L - 1 else 0), 5)] * (.78 + .22 * j / max(L - 1, 1))
    et = clamp(.52 + .5 * (fine - .5) + .30 * sunlit + dap * 1.5)
    ei = E[np.clip((et * 6 + (r.random((h, w)) < .05) * 1 - (r.random((h, w)) < .05) * 1).astype(int), 0, 5)]
    m = lane > .42 + .22 * r.random((h, w))
    img[m] = ei[m]
    for _ in range(26):                                          # pebbles
        x, y = r.integers(4, w - 4), int(r.normal(line, 4.5))
        if lane[y, x] > .35: img[y, x:x + 2] = E[4]; img[y + 1, x:x + 2] = E[1]
    img = np.kron(img, np.ones((2, 2, 1)))
    H = GH; yy, xx = np.mgrid[0:H, 0:W].astype(float); yy += G0
    # light: warm in the middle, the foreground falls into shade and leaves room for controls
    img = img * (1 + .10 * np.exp(-(((xx - 430) / 210) ** 2 + ((yy - 280) / 34) ** 2)))[..., None] * np.array([1.04, 1, .92])
    shade = np.interp(yy, [226, 300, 326, 350, 480], [1, 1, .70, .36, .13])
    tint = C('ffffff') * shade[..., None] + (1 - shade[..., None]) * C('0c2030') * .55
    img = clamp(img * tint + (1 - shade[..., None]) * C('10242e') * .22)
    haze = np.interp(yy, [226, 256], [.42, 0]); img = over(img, np.broadcast_to(C('ecd088'), img.shape), haze)
    # tilt-shift
    lv = [img] + [blur(img, s) for s in (1.2, 2.6, 5, 9)]
    b = np.interp(yy, [226, 246, 264, 276, 308, 322, 345, 380, 480], [2.2, 1.4, .5, 0, 0, .7, 2, 3.2, 4])
    out = np.zeros_like(img)
    for i in range(5): out += lv[i] * clamp(1 - np.abs(b - i))[..., None]
    a = clamp((yy - 226) / 16)
    save('meadow_ground', clamp(out), a, quant=6)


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
    todo = sys.argv[1:] or ['near', 'light']     # far, mid and ground come from scene_vale.py while its depth is tried out
    for t in todo: globals()[t]()
