"""Paints the Green Meadow with real depth.

Everything that stands in it is built and lit by the renderer of the figures, so
both share light, outline and pixel size. Each thing is painted for its own
distance, given by its scale: 1 on the line of the fight, 0 on the horizon.

Behind the fighters, the ring and the numbers it has to stay calm: details belong to the
edges and into the distance, the strongest colours and the black outlines to the fighters.

Writes meadow_far, meadow_ground and meadow_mid, the sheet of all that stands, to assets,
and where they stand to stands.go.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
from build import HERE, crop, pack, save as save_sprite
from raster import Canvas, crag, hexc
from scene import C, W, blur, clamp, noise, over, ramp, save

HORIZON, LINE = 212, 290
HAZE = C('f0dc98')
MIST = C('6a9486'), C('b2c49a')                          # near and far: cooler and darker than the fighters, so that they and the numbers stand out
LEAF = [hexc(c) for c in ('143c40', '1e5648', '37784a', '689a48', 'a8bc50', 'ece27c')]
BARK = [hexc(c) for c in ('241c2c', '40303a', '684a3e', '98704a', 'd8a868')]
STONE = [hexc(c) for c in ('2c3444', '4a5460', '74807c', 'a4a890', 'dcd4a4')]
MOSS = [hexc(c) for c in ('1c4438', '3c6c40', '6c9444', 'b0b858')]
MATS = {'leaf': (LEAF, .2), 'bark': (BARK, .3), 'stone': (STONE, .3), 'moss': (MOSS, .1)}

# what stands where: kind, x on the screen, scale, seed
TREES = [(34, .80, 1), (622, .76, 2), (142, .55, 3), (566, .52, 4), (212, .38, 5), (502, .37, 6), (254, .27, 7), (446, .265, 8), (282, .19, 9), (408, .19, 10), (76, .33, 11), (596, .31, 12), (8, .24, 13), (660, .22, 14)]
ROCKS = [(306, .50, 21, 10, 8), (324, .46, 22, 5, 4), (20, .66, 23, 15, 13), (652, .62, 24, 13, 11), (590, .86, 25, 12, 9), (84, .84, 26, 9, 7)]     # none behind a fighter
FENCE = [.70, .55, .45, .38, .325, .285, .25, .222, .20]     # posts with the same distance between them
TREE = 330                   # height of a tree on the line of the fight


def path(k):
    """Middle of the path on the screen, at scale k. It winds away to the horizon."""
    z = 1 / np.maximum(k, .02) - 1
    return 320 + k * np.sin(z * .95) * 62 + 26 * (1 - k)


def misty(img, k):
    """The air between: what is far takes on the colour of the light and loses its contrast, what is
    close to the viewer stands in the shade. The fighters in between keep the strongest colours."""
    c = img[..., :3] / 255.; t = .90 * clamp(1 - k / .90) ** .48; near = clamp((k - .58) / .2); mist = MIST[1] + (MIST[0] - MIST[1]) * clamp((k - .2) / .3)
    c = np.maximum(c, C('16343c') * (1 - .3 * near))                                   # no black lines but those of the fighters
    c = c * (1 - near * (1 - C('c0d8cc')))
    grey = .18 * (1 - near); c = c.mean(-1, keepdims=True) * grey + c * (1 - grey)
    out = img.copy(); out[..., :3] = np.clip((c * (1 - t) + mist * t) * 255, 0, 255) * (img[..., 3:] > 0); return out


def leafy(c, seed, rough=1.5):
    """Roughens the round shapes, so that they read as leaves."""
    H, W_ = c.m.shape; m = c.m == c.names.index('leaf')
    for i in range(3): c.n[..., i][m] += rough * (noise(H, W_, 9, 2, seed * 7 + i) - .5)[m]
    c.n /= np.linalg.norm(c.n, axis=-1, keepdims=True) + 1e-9
    edge = gf((c.m >= 0) * 1., 5); c.m[m & (edge < .40 + .42 * noise(H, W_, 9, 2, seed + 90))] = -1


def tree(args):
    """Three pictures: the back of the crown, the trunk and the front of the crown."""
    x, k, seed = args; r = np.random.default_rng(seed); S = TREE * k / 2; out = []
    w, h = int(S * .95), int(S * 1.12); lean = r.normal(0, .05) * S
    blobs = []
    for i in range(26):
        a, q = i * 2.4, np.sqrt((i + .5) / 26)
        blobs.append((lean + np.cos(a) * q * S * .30, S * .70 + np.sin(a) * q * S * .22, r.uniform(-1, 1) * S * .14 * np.sqrt(1 - q * q) + r.normal(0, .02) * S, S * (.105 + .045 * r.random())))
    for part in ('back', 'trunk', 'front'):
        c = Canvas(w, h, w / 2, 3, yaw=0, pitch=6)
        if part == 'trunk':
            t = S * .042
            c.tube([(0, 0, 0), (lean * .3, S * .3, 0), (lean, S * .66, 0)], [t * 1.35, t * .95, t * .85, t * .6], 'bark')
            for d in (-1, .2, 1): c.tube([(0, t * 1.6, 0), (d * t * 1.6, t * .5, t * .7), (d * t * 2.7, -t * .3, t)], [t * .8, t * .55, t * .25], 'bark', new=False)
            for d in (-1, 1): c.tube([(lean * .5, S * (.40 + .04 * d), 0), (lean + d * S * .10, S * .53, 0), (lean + d * S * .19, S * .66, 0)], [t * .5, t * .3], 'bark')
            c.blob((-t * .5, t * 1.0, t * .7), (t * .8, t * .9, t * .6), 'moss')
            c.cut(h - 2)
        else:
            for x_, y, z, q in sorted(blobs, key=lambda b: b[2]):
                if (z > 0) == (part == 'front'): c.blob((x_, y, z), (q * 1.12, q * .92, q), 'leaf')
            leafy(c, seed + (part == 'front') * 40, 1.5 if k > .7 else .8)
        mats = dict(MATS)
        if part == 'back': mats['leaf'] = (LEAF, .1, -.24)
        img = c.finish(mats, front=1)[0]; out.append((x, k * {'back': .955, 'trunk': 1, 'front': 1.05}[part], k, part != 'trunk', misty(img, k), w / 2, h - 3))
    return out


def rock(args):
    x, k, seed, wide, tall = args; c = Canvas(wide * 3, tall * 3, wide * 1.5, 2, yaw=20, pitch=12)
    c.hull((0, tall * .5, 0), crag(seed, wide, tall, wide * .8, 14, .2), 'stone')
    for i in range(3): c.blob((wide * (-.6 + .5 * i), 1 + tall * .1 * i, wide * .7), (wide * .35, tall * .22, 2), 'moss')
    c.cut(tall * 3 - 2)
    return [(x, k, k, False, misty(c.finish(MATS, front=1)[0], k), wide * 1.5, tall * 3 - 2)]


def fence(i):
    """One post on the left of the path and the rails to the next one, which is further away."""
    a, b = FENCE[i], FENCE[i + 1] if i + 1 < len(FENCE) else None; at = lambda k: path(k) - 128 * k
    H, HW = 80, 90; img = np.zeros((H, HW * 2, 4), np.uint8)
    def line(x0, y0, x1, y1, w0, w1):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 2
        for t in np.linspace(0, 1, n):
            x, y, w = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, max(1, round(w0 + (w1 - w0) * t))
            for j in range(w): img[int(round(y)) + j, int(round(x))] = (*BARK[3 if j == 0 else 1 if j == w - 1 and w > 1 else 2], 255)
    base, tall = H - 4, 31 * a
    if b:
        dx, dy = (at(b) - at(a)) / 2, (b - a) * 78 / 2
        for f in (.45, .82): line(HW, base - tall * f, HW + dx, base + dy - 31 * b * f, 3.4 * a, 3.4 * b)
    w = max(2, round(6 * a))
    for y in range(int(base - tall), base):
        for j in range(w): img[y, HW - w // 2 + j] = (*BARK[1 if j == 0 else 4 if j == w - 1 else 2 + (y % 5 == 0 and w > 2)], 255)
    img[int(base - tall), HW - w // 2:HW - w // 2 + w] = (*BARK[4], 255)
    return [(at(a), a, a, False, misty(img, a), HW, base)]


def stands(ex):
    jobs = [ex.submit(tree, t) for t in TREES] + [ex.submit(rock, t) for t in ROCKS]
    items = [s for j in jobs for s in j.result()] + [s for i in range(len(FENCE)) for s in fence(i)]
    items.sort(key=lambda s: s[1])
    boxes = [crop(s[4]) for s in items]; at, H = pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], 512)
    sheet = np.zeros((H, 512, 4), np.uint8); rows = []
    for (x, k, foot, sways, img, ox, oy), b, (u, v) in zip(items, boxes, at):
        w, h = b[2] - b[0], b[3] - b[1]; sheet[v:v + h, u:u + w] = img[b[1]:b[3], b[0]:b[2]]
        rows.append(f'\t{{{u}, {v}, {w}, {h}, {round(b[0] - ox)}, {b[1] - oy}, {x:.0f}, {k:.3f}, {foot:.3f}, {str(sways).lower()}}},')
    pal = Image.fromarray(sheet[..., :3]).quantize(250, dither=Image.Dither.NONE)
    sheet[..., :3] = np.array(pal.convert('RGB')) * (sheet[..., 3:] > 0)
    save_sprite(sheet, 'meadow_mid')
    with open(os.path.join(HERE, '..', 'stands.go'), 'w') as f:
        f.write('package main\n\n// Written by art/scene_meadow.py.\n\nvar meadowStands = []stand{\n' + '\n'.join(rows) + '\n}\n')


def far():
    """Sky, hills and the edge of the forest, in the same pixels as all the rest."""
    H = 320; h, w = H // 2, W // 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); Y, X = yy * 2 - 30 + 1, xx * 2   # Y on the screen, X with the margin
    img = ramp((Y + 30) / 260, [(0, '3f86a4'), (.3, '74b4b8'), (.58, 'b8d4b0'), (.84, 'f4e0a0'), (1, 'fae8b0')])
    img = clamp(img + np.exp(-(((X - 560) / 200) ** 2 + ((Y - 80) / 120) ** 2))[..., None] * C('ffc870') * .30)
    for cx, cy, s, sd in ((210, 70, 1.0, 1), (430, 44, .8, 2), (330, 118, .62, 3), (600, 128, .55, 4), (90, 126, .55, 5)):     # clouds with a flat foot and a lit head
        r = np.random.default_rng(sd); top = np.full((h, w), 0.); m = np.zeros((h, w), bool)
        for i in range(9):
            q = (i - 4) / 4; rx = 24 * s * (1.2 - .5 * abs(q)); bx, by = cx + q * 74 * s, cy - (1 - q * q) * 20 * s * r.uniform(.5, 1.2)
            d = ((X - bx) / rx) ** 2 + ((Y - by) / (rx * .72)) ** 2; k = (d < 1) & (Y < cy + 5 * s); v = .55 + .32 * (X - bx) / rx - .42 * (Y - by) / rx; top = np.where(k, np.maximum(top, v), top); m |= k
        v = np.round(clamp(top) * 3) / 3; img = over(img, ramp(v, [(0, 'a8ccc0'), (.5, 'e4e8c8'), (1, 'fffbe0')]), m * .85)
    for base, amp, cs, sd, mist in ((186, 30, ('7cb4b0', '94c4ac', 'b4d4a8'), 11, .30), (200, 22, ('5c9c90', '74ac88', 'a0c484'), 12, .22), (212, 15, ('4c8c74', '6ca06c', 'a4bc6c'), 15, .20)):
        ridge = base - amp * (noise(1, w, 90, 3, sd)[0] - .5) * 3; d = Y - ridge; slope = np.gradient(ridge)
        v = clamp(.62 + .25 * slope * 1.4 - d / 70 + .5 * (noise(h, w, 9, 3, sd + 3) - .5)); cols = np.array([C(c) for c in cs])
        img = np.where((d > 0)[..., None], over(cols[np.clip((v * 3).astype(int), 0, 2)], np.broadcast_to(HAZE, img.shape), np.full((h, w), mist)), img)
    r = np.random.default_rng(5)                       # the forest at the far end
    for x in range(-6, W + 10, 9):
        x += r.integers(-3, 4); gap = np.exp(-((x - 386) / 46) ** 2); t = (13 + 9 * r.random()) * (1 - .8 * gap); d = ((X - x) / (6.5 + 2 * r.random())) ** 2 + ((Y - 219 + t * .6) / (t * .62)) ** 2; m = (d < 1) | ((abs(X - x) < 1.1) & (Y > 214) & (Y < 221))
        v = .5 + .3 * (X - x) / 8 - .4 * (Y - 219 + t * .6) / t; cols = np.array([C(c) for c in ('5c9478', '7cac74', 'b4c478')]); img[m] = over(cols[np.clip((v * 3).astype(int), 0, 2)], np.broadcast_to(HAZE, img.shape), np.full((h, w), .22))[m]
    img = over(img, np.broadcast_to(HAZE, img.shape), .5 * np.exp(-((Y - 220) / 12) ** 2)); img[Y > 220] = over(img, np.broadcast_to(C('b8c878'), img.shape), np.full((h, w), 1.))[Y > 220]
    save('meadow_far', clamp(img), np.ones((h, w)), colours=128)


G0, GH = 216, 270


def ground():
    w, h = W // 2, GH // 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); Y, X = yy * 2 + G0 + 1, xx * 2 - 40 + 1
    k = (Y - HORIZON) / (LINE - HORIZON); z = 1 / k; u = (X - 320) / k                       # place on the meadow
    ui, vi = np.clip((u * .8 + 1500).astype(int), 0, 2999), np.clip((z * 60).astype(int), 0, 1199)
    n, fine = noise(1200, 3000, 60, 4, 21)[vi, ui], noise(1200, 3000, 12, 3, 22)[vi, ui]; line = (LINE - G0) / 2; r = np.random.default_rng(3)
    grass = np.array([C(c) for c in ('143a3a', '1f5440', '347044', '5a9040', '8fb044', 'cfd068')]); earth = np.array([C(c) for c in ('3c3230', '5c4436', '84603e', 'b0844e', 'd8b06c', 'f4d898')])
    # shade under the trees, thrown in the direction of the shadows of the fighters
    shade = np.zeros((h, w))
    for x, s, sd in TREES:
        for q, o in ((0, 1.), (.5, .75)):              # height of the crown: its middle and its lower edge
            up = TREE * s * (.70 - .2 * q); kx, ky = x - .62 * up, HORIZON + 78 * s + .24 * up; ks = (ky - HORIZON) / 78
            shade = np.maximum(shade, clamp(1.35 - np.hypot((X - kx) / (TREE * .33 * ks), (Y - ky) / (TREE * .33 * ks * .24))) * o)
        shade = np.maximum(shade, clamp(1.6 - np.hypot((X - x) / (30 * s), (Y - HORIZON - 78 * s) / (7 * s))))
    for x, s, _, wide, tall in ROCKS: shade = np.maximum(shade, clamp(1.9 - np.hypot((X - x + 1.0 * tall) / (wide * 2.4), (Y - HORIZON - 78 * s - 1) / (tall * .55))))
    shade = clamp(shade * 2.2 - 1.5 * clamp(noise(h, w, 9, 3, 77) - .42)) 
    half = 40 * k * (1 + .35 * (fine - .5)); mid = path(k) + 14 * k * (n - .5); lane = clamp(1.35 - np.abs(X - mid) / half)
    wob = 6 * (noise(1, w, 50, 3, 5)[0] - .5) * 2; fight = np.exp(-np.abs((yy - line - .5 - wob * .8) / 6.4) ** 3) * clamp(1.15 - ((xx - w / 2) / (w * .47)) ** 6) * clamp(-.10 + 1.75 * noise(h, w, 16, 3, 8))
    lane = np.maximum(np.where(Y < LINE + 3, lane, 0), fight * 1.25)
    t = clamp(.56 + .8 * (n - .5) + .30 * (fine - .5) - .30 * shade); img = grass[np.clip((t * 6).astype(int), 0, 5)]
    for y in range(3, h):                                                              # blades grow with the distance they are seen from
        size = 5.2 * k[y, 0]
        for _ in range(int(w * .36)):
            x = r.integers(0, w)
            if r.random() < lane[y, x] * 1.4: continue
            g = int(np.clip(t[y, x] * 6 + r.normal(.35, .8), 0, 5)); L = int(size * (.7 + .8 * r.random()) + .4); s = r.choice([-1, 0, 0, 1])
            for j in range(L):
                a, b = x + (s if j > L * .5 else 0), y - j
                if 0 <= a < w and 0 <= b: img[b, a] = grass[min(g + (j >= L - 1), 5)] * (.80 + .20 * j / max(L - 1, 1))
    et = clamp(.66 + .5 * (fine - .5) - .28 * shade - .16 * clamp(1 - lane)); ei = earth[np.clip((et * 6 + (r.random((h, w)) < .05) - (r.random((h, w)) < .05)).astype(int), 0, 5)]
    m = lane > .42 + .20 * r.random((h, w)) * clamp(k * 1.5); img[m] = ei[m]
    rim = m & ~np.roll(m, 1, 0); img[rim] = img[rim] * .72                              # the path lies a little lower
    for _ in range(90):
        x, y = r.integers(4, w - 4), int(r.integers(6, line + 8))
        if m[y, x]: L = max(1, int(3 * k[y, x])); img[y, x:x + L] = earth[5]; img[y + 1, x:x + L] = earth[1]
    img = np.kron(img, np.ones((2, 2, 1))); H = GH; yy = np.mgrid[0:H, 0:W][0].astype(float) + G0; k = (yy - HORIZON) / 78
    dark = np.interp(yy, [216, 300, 326, 350, 480], [1, 1, .70, .36, .13])[..., None]
    img = clamp(img * np.array([1.04, 1, .92]) * (dark + (1 - dark) * C('0c2030') * .55) + (1 - dark) * C('10242e') * .22)
    img = over(img, np.broadcast_to(HAZE, img.shape), .62 * clamp(1 - k / .8) ** 1.3)
    soft = np.interp(yy, [216, 278, 296], [.62, .55, 0])[..., None]; calm = np.kron(blur(img[::2, ::2], 1.6), np.ones((2, 2, 1))); img = img * (1 - soft) + calm * soft     # quiet grass behind the fighters
    lv = [img] + [blur(img, s) for s in (1.2, 2.6, 5)]; b = np.interp(yy, [216, 312, 330, 350, 480], [0, 0, .8, 2, 3])
    out = sum(l * clamp(1 - np.abs(b - i))[..., None] for i, l in enumerate(lv))
    save('meadow_ground', clamp(out), clamp((yy - G0 + 1) / 6), quant=6, colours=200)


if __name__ == '__main__':
    with ProcessPoolExecutor() as ex:
        todo = sys.argv[1:] or ['far', 'ground', 'stands']; jobs = [ex.submit(globals()[t]) for t in todo if t != 'stands']
        if 'stands' in todo: stands(ex)
        for j in jobs: j.result()
