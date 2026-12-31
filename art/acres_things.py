"""What stands on Unsold Acres: trees, houses, chimneys and graves as pictures of their own, so that the heroes can walk behind them. art/acres.py puts them on its ground.

All of them are seen from the same height and lit by the same sun, in the pixels of the heroes.
"""
import functools
import numpy as np
import raster
from clock import drum
from PIL import Image
from raster import crag, hexc, slab
from scipy import ndimage

R = lambda *c: [hexc(x) for x in c]
G, N, C, M = range(4)                              # the areas, as in acres.py
MATS = {'bark': (R('2c2030', '4c3440', '785444', 'a87c54', 'd8b078'), .1), 'stone': (R('343450', '585a7c', '8488a4', 'b0b4c8', 'e0e4ec'), .1), 'grave': (R('28283c', '46465e', '6c6c88', '9494b0', 'c4c4dc'), .1),
        'leaf': (R('143c34', '1e5440', '2f7446', '4f9648', '84ba50', 'c8dc70'), .1), 'rust': (R('2c1a20', '46262a', '683a2e', '905236', 'bc7c44', 'e4b06c'), .1), 'dusk': (R('16182c', '242840', '363c58', '505874', '74809a', 'a4b0c0'), .1), 'plum': (R('1c1638', '2c2450', '42386e', '5e5490', '8478b4', 'b4a8dc'), .1),
        'wall': (R('16142c', '24214a', '363464', '4c4c84', '7078ac'), .2), 'top': (R('241c44', '3a3064', '564a88', '7a6cac', 'a89cd4'), .2), 'brick': (R('30202c', '543440', '80504c', 'ac7058', 'd89c74'), .1), 'iron': (R('201828', '382c40', '58485c', '80707c', 'b0a0a4'), .2),
        'lamp': (R('ffc058', 'ffe08c', 'fff4c0'), 'glow'), 'cyan': (R('30b8d0', '6ce4f4', 'd0fcff'), 'glow'), 'pink': (R('d83088', 'f07cd0', 'ffd0f0'), 'glow'), 'ember': (R('e05c28', 'ff9838', 'ffd070'), 'glow')}
LEAVES = {G: 'dusk', C: 'rust', M: 'leaf', N: 'plum'}


def canvas(w, h, yaw=20): return raster.Canvas(w, h, w / 2, 8, yaw=yaw, pitch=24)
def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def tree(seed, leaf, q=1., tall=1.):
    r = np.random.default_rng(seed); c = canvas(int(68 * q), int(90 * q * max(tall, 1))); c.world = np.eye(3) * q; c.stretched = True; c.tube([(0, 0, 0), (0, 26 * tall, 0)], [4.2, 3], 'bark')
    for b in (.5, 2.6, 4.4): c.tube([(0, 3, 0), (6 * np.cos(b), 0, 6 * np.sin(b))], [2.2, .8], 'bark', new=False)
    mid = np.array([0, 42 * tall, 0.]); c.blob(mid, (18, 16 * tall, 18), leaf)
    for i in range(16):
        b = i * 2.4; v = 1 - 2 * (i + .5) / 16; e = np.sqrt(1 - v * v); c.blob(mid + np.array([np.cos(b) * e * 16, v * 14 * tall, np.sin(b) * e * 16]), r.uniform(6.5, 9.5), leaf, new=i % 3 == 0)
    round_(c, mid, leaf, 25 * q, 24 * q * tall); return done(c)


def round_(c, mid, leaf, wide, high):
    """The crown takes the light as one large ball, so it looks dense."""
    m = c.m == c.names.index(leaf); v = c.view(mid); J, I = np.nonzero(m); n = np.stack([((I + .5) / raster.SS - c.ox - v[0]) / wide, (c.h - (J + .5) / raster.SS - c.oy - v[1]) / high, np.zeros(len(I))], -1)
    n[:, 2] = np.sqrt(np.maximum(1 - (n[:, :2] ** 2).sum(-1), .02)); n /= np.linalg.norm(n, axis=-1, keepdims=True); k = .55 * n + .45 * c.n[m]; c.n[m] = k / np.linalg.norm(k, axis=-1, keepdims=True)


def bush(seed, leaf, q=1.):
    r = np.random.default_rng(seed); c = canvas(46, 36); c.world = np.eye(3) * q; c.stretched = True
    for i in range(6): b = i * 1.05; c.blob((8 * np.cos(b) * (i > 0), 6 + 3 * (i == 0), 7 * np.sin(b) * (i > 0)), r.uniform(6, 8), leaf)
    return done(c)


def stone(seed, q=1., mat='stone'): c = canvas(50, 44); c.world = np.eye(3) * q; c.hull((0, 6, 0), crag(seed, 12, 9, 10), mat); return done(c)


def bare(seed):
    r = np.random.default_rng(seed); c = canvas(64, 80); c.tube([(0, 0, 0), (1, 22, 0)], [3, 2], 'iron')
    def limb(p, a, t, n, w):
        if n < 5: return
        q = p + n * np.array([np.cos(a) * np.cos(t), np.sin(t), np.sin(a) * np.cos(t)]); c.tube([p, q], [w, w * .6], 'iron', new=False); [limb(q, a + s * r.uniform(.6, 1.4), t + r.uniform(-.4, .2), n * .68, w * .6) for s in (-1, 1)]
    for i in range(4): limb(np.array([1, 14 + 2.6 * i, 0]), i * 1.7 + seed, .7, 15, 1.7)
    return done(c)


def grave(seed):
    c = canvas(34, 40, (18, -12, 26)[seed % 3])
    if seed % 3 == 2: c.hull((0, 11, 0), slab(1.8, 11, 1.6), 'grave'); c.hull((0, 15, 0), slab(6.4, 1.8, 1.5), 'grave')
    else: c.hull((0, 8, 0), slab(6.4, 9, 2.2, 3.4), 'grave'); c.hull((0, 11, 2.4), slab(3.4, .5, .3), 'iron'); c.hull((0, 8.4, 2.4), slab(2.6, .5, .3), 'iron')
    c.hull((0, 1, 3), slab(8, 1.2, 4.4), 'grave'); return done(c)


def house(seed):
    """A house of Neon Alley that nobody has bought: some windows are lit, a few have a sign."""
    r = np.random.default_rng(seed); w, h, d = 13 + seed % 3 * 3, (17, 25, 33, 21)[seed % 4], 10; c = canvas(74, h * 2 + 44, 22); c.hull((0, h, 0), slab(w, h, d), 'wall'); c.hull((0, 2 * h + 1.4, 0), slab(w + 1.2, 1.4, d + 1.2), 'top')
    if seed % 2: c.hull((-3, 2 * h + 6, -1), slab(5, 4, 4), 'top')
    else: c.tube([(5, 2 * h, 0), (5, 2 * h + 13, 0)], [.7], 'iron'); c.blob((5, 2 * h + 13, 0), 1.6, 'pink')
    for y in np.arange(7, 2 * h - 4, 8):
        for x in np.arange(-w + 4, w - 2, 6):
            on = r.random(); c.hull((x, y, d), slab(1.5, 2.2, .3), 'lamp' if on < .34 else 'cyan' if on < .44 else 'pink' if on < .5 else 'top')
    if seed % 3 == 0: c.hull((w + 1.4, h * 1.2, d - 2), slab(1.4, h * .5, 3), ('pink', 'cyan')[seed % 2])
    c.hull((-w + 6, 4, d + .4), slab(3, 4.4, .5), 'iron'); return done(c)


def chimney(seed):
    c = canvas(60, 118); h = 38 + 6 * (seed % 2); ring = lambda y, r, m: c.hull((0, y, 0), drum(1.8, r, 14), m)
    c.hull((0, h, 0), drum(h, 9.4, 14, 2.6), 'brick'); ring(1.8, 11, 'iron'); ring(h, 9.2, 'iron'); ring(2 * h - 10, 8.2, 'iron'); ring(2 * h, 8, 'iron'); c.hull((0, 2 * h + 2, 0), drum(.5, 5.8, 12), 'ember'); return done(c)


@functools.lru_cache(None)
def models():
    """Every picture by its name."""
    out = {}
    for z, tall in ((M, 1.), (C, .92), (G, 1.22)):
        for i, q in enumerate((1., 1.12, .9, 1.04, .96)): out[f'tree{z}{i}'] = tree(i + 7 * z, LEAVES[z], q, tall)
    for z in range(4):
        for i, q in enumerate((1., .8, 1.1)): out[f'bush{z}{i}'] = bush(i, LEAVES[z], q)
    out |= {f'stone{i}': stone(s, q) for i, (s, q) in enumerate(((3, .9), (5, .65)))} | {f'slag{i}': stone(s, q, 'iron') for i, (s, q) in enumerate(((4, 1.), (8, .7)))}
    return out | {f'bare{i}': bare(i) for i in range(2)} | {f'grave{i}': grave(i) for i in range(4)} | {f'house{i}': house(i) for i in range(6)} | {f'chimney{i}': chimney(i) for i in range(2)}


def planted(kind, zone, shut, free):
    """Where they stand: (name, x, y), from back to front. shut is ground on which something may stand, free is where one can go."""
    H, W = shut.shape; r = np.random.default_rng(5); far = ndimage.distance_transform_edt(shut); out = []; taken = np.zeros((H, W), bool)
    def room(x, y):                                                        # up to the next place where one can go: it must not be hidden
        up = free[max(y - 110, 0):y, max(x - 9, 0):x + 10].any(1)[::-1]; return int(up.argmax()) if up.any() else 999
    def put(name, x, y, wide): out.append((name, x, y)); taken[max(y - int(wide * .7), 0):y + int(wide * .7), max(x - wide, 0):x + wide] = True
    one = lambda name, n: f'{name}{int(r.integers(n))}'
    for step, wide in (((46, 58), 0), ((25, 33), 0), ((17, 24), 1)):
        for j, y0 in enumerate(range(8, H + 34, step[0])):
            for x0 in range(-8 + j % 2 * step[1] // 2, W + 12, step[1]):
                x, y = x0 + int(r.integers(-7, 8)), y0 + int(r.integers(-6, 7)); q, p = min(max(y, 0), H - 1), min(max(x, 0), W - 1)
                if not shut[q, p] or taken[q, p]: continue
                z, up, d, h = zone[q, p], room(p, y) if y < H else 999, far[q, p], r.random()
                if step[0] == 46:                                          # the large things first
                    if d > 22 and z == N and up > 46 and h < .8: put(one('house', 6), x, y, 30)
                    elif d > 16 and z == C and up > 74 and h < .3: put(one('chimney', 2), x, y, 20)
                elif wide == 0:
                    if d < 12 or z == N: continue
                    if z == G and h < .30: put(one('grave', 4), x, y, 13)
                    elif z == G and h < .42 and up > 34: put(one('bare', 2), x, y, 16)
                    elif up > 36: put(one(f'tree{z}', 5), x, y, 15)
                elif 6 < d and h < (.45 if z == N else .8): put(one({C: 'slag', M: 'stone', G: 'stone'}.get(z, f'bush{z}'), 2) if h < .16 and z != N else one(f'bush{z}', 3), x, y, 11)
    return sorted(out, key=lambda t: t[2])


def shaded(ground, things):
    """One sun for everything: the shadows lie to the left on the ground."""
    H, W = ground.shape[:2]; dark = np.zeros((H, W), bool)
    for name, x, y in things:
        img, ox, oy = models()[name]; J, I = np.nonzero(img[..., 3]); up = oy - J; ok = up >= 0; px, py = np.round(x - ox + I - up * .7)[ok].astype(int), np.round(y - up * .2)[ok].astype(int)
        g = (px >= 0) & (px < W) & (py >= 0) & (py < H); dark[py[g], px[g]] = True
        r = max((img[-16:, :, 3] > 0).any(0).sum() / 2, 5); y0, y1, x0, x1 = max(y - 14, 0), min(y + 14, H), max(int(x - r), 0), min(int(x + r) + 1, W)
        if y1 > y0 and x1 > x0: jj, ii = np.mgrid[y0:y1, x0:x1]; dark[y0:y1, x0:x1] |= ((ii - x) / r) ** 2 + ((jj - y) / (r * .42)) ** 2 < 1
    soft = ndimage.gaussian_filter(ndimage.binary_closing(dark, iterations=1).astype(np.float32), .8); return ground * (1 - soft[..., None] * np.array([.50, .43, .28], np.float32)), soft


def footed(img, oy):
    """Darker towards the ground."""
    out = img.astype(np.float32); out[..., :3] *= 1 - .34 * np.clip(1 - (oy - np.arange(img.shape[0])) / (img.shape[0] * .55), 0, 1)[:, None, None]; return np.clip(out, 0, 255).astype(np.uint8)


def sheet():
    """All pictures in one, and where each of them lies with its foot."""
    from build import pack
    names = list(models()); at, high = pack([(models()[n][0].shape[1], models()[n][0].shape[0]) for n in names], 512); out = np.zeros((high, 512, 4), np.uint8); lies = {}
    for n, (x, y) in zip(names, at): img, ox, oy = models()[n]; h, w = img.shape[:2]; out[y:y + h, x:x + w] = footed(img, oy); lies[n] = (x, y, w, h, round(ox), round(oy))
    return out, lies


def whole(ground, things):
    """The map with everything on it."""
    im = Image.fromarray(np.clip(ground, 0, 255).astype(np.uint8)).convert('RGBA'); pics = {n: Image.fromarray(footed(i, oy)) for n, (i, ox, oy) in models().items()}
    for n, x, y in things: _, ox, oy = models()[n]; im.paste(pics[n], (round(x - ox), round(y - oy)), pics[n])
    return im.convert('RGB')


def clouds(size=256):
    """Shadows that wander over the map, without a seam."""
    r = np.random.default_rng(18); a = sum(ndimage.zoom(np.pad(n := r.random((k, k)), ((0, 1), (0, 1)), mode='wrap'), (size + size // k) / (k + 1), order=1, grid_mode=False)[:size, :size] * w for k, w in ((4, 1.), (8, .5), (16, .2)))
    a = ndimage.gaussian_filter(a, 4, mode='wrap'); a = (a - a.mean()) / a.std(); out = np.zeros((size, size, 4), np.uint8); out[..., :3] = hexc('1a2450'); out[..., 3] = np.clip((a + .1) * 200, 0, 255); return out
