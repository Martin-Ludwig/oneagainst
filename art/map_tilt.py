"""The first map seen from a slant: art/map.py paints the flat land, this file lays it down and stands everything on it.

tilted(paint, open_way) lets paint draw its map as ever, but writes down what is put on it instead of stamping it. The ground is then projected: what is far away gets smaller,
paler and a little out of focus, and beyond the coast there are the sea and the sky. Everything that stands is drawn again from its model in the size it has at its distance,
in the pixels of the screen. shown(x, y) says where a point of the flat map is seen; greenSpots in core/content.go and the lights in map.go come from it (python3 art/map_tilt.py).
"""
import contextlib, functools, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import binary_closing, gaussian_filter
import map as flat, raster, ship, xbr
from scene import noise

rgb = lambda c: flat.rgb(c) / 255
W, H, FINE, PITCH = 640, 392, 2, 20                # of the screen, how many of its pixels lie in one of the flat map, and how steep one looks down on things
FAR, NEAR, BACK, FRONT = .82, 1.04, 46, 396        # the scale at the upper and the lower edge of the flat map, and the rows of the screen where they are
DEEP = (FRONT - BACK) / (NEAR - FAR); SKYLINE = BACK - FAR * DEEP; C = flat.LAND / (1 / FAR - 1 / NEAR)
HAZE = rgb('f4dcc0'); MATS = dict(flat.MATS)                 # before other maps add theirs under the same names
MAKERS = ('tree', 'palm', 'bare', 'tomb', 'pine', 'mountain', 'rock', 'house', 'windmill', 'works', 'treehouse', 'chapel', 'block', 'tower', 'wreck')


def shown(x, y):
    """Where a point of the flat map is on the screen, and its scale."""
    k = 1 / (1 / NEAR + (flat.LAND - y) / C); return 320 + (x - 160) * FINE * k, SKYLINE + DEEP * k, k


def axle():
    """The middle of what turns, in pixels of the flat map."""
    X, Y, k = shown(*flat.MILL); return round(X / FINE), round((Y - 33 * k) / FINE)


class Thing:
    """What stands on the map and how to draw it in any size."""
    def __init__(s, name, make, args, kw): s.name, s.make, s.args, s.kw = name, make, args, kw


def sized(k): return lambda w, h, yaw=24: grown(raster.Canvas(int(w * k) + 4, int(h * k * 1.35) + 6, w * k / 2 + 2, 6 * k + 2, yaw=yaw, pitch=PITCH), k)
def grown(c, k): c.world = np.eye(3) * k; c.stretched = True; return c


def wreck(k):
    img = ship.finish(ship.ship((), turn=ship.TURN, legs=False, words=False)); s = k / 5; a = np.array(Image.fromarray(img).resize((round(img.shape[1] * s), round(img.shape[0] * s)), Image.BOX)); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return a, 150 * s, ship.ROW * s


@contextlib.contextmanager
def replaced(module, **new):
    old = {n: getattr(module, n) for n in new}; [setattr(module, n, f) for n, f in new.items()]
    try: yield
    finally: [setattr(module, n, f) for n, f in old.items()]


def surveyed(paint, open_way):
    """The bare land of a map and what stands on it: [thing, x, y]."""
    import map_peak                                                                                        # it needs art/map.py itself
    things = []; note = lambda n: lambda *a, **kw: Thing(n, makers(n), a, kw); makers = ({n: getattr(flat, n) for n in MAKERS} | dict(snowed_in=map_peak.snowed_in)).get
    with replaced(flat, **{n: note(n) for n in MAKERS}), replaced(map_peak, snowed_in=note('snowed_in')), replaced(flat.Map, put=lambda s, t, x, y, shade=.45: things.append((t, x, y)), glow=lambda *a: None): land = paint(open_way)
    return land, things


@functools.lru_cache(None)
def drawn(name, make, args, kw, k):
    args = list(args)
    if name == 'block': args[1] = round(args[1] * 1.8)                                                     # the town stands out
    if name == 'wreck': return wreck(k)
    module = sys.modules[make.__module__]
    with replaced(flat, canvas=sized(k), **({} if name == 'snowed_in' else dict(MATS=MATS))), replaced(module, canvas=sized(k)): return make(*args, **dict(kw))


def tilted(paint, open_way):
    """The map on the screen, 0 to 1."""
    land, things = surveyed(paint, open_way); L, w = land.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(float); k = np.maximum((yy - SKYLINE) / DEEP, .3); wx = 160 + (xx - 320) / FINE / k; wy = L - (1 / k - 1 / NEAR) * C       # every pixel looks up its place on the land
    big = xbr.double(xbr.double(land)); fold = lambda v, n: np.where(v < 0, -v, np.where(v > n - 1, 2 * (n - 1) - v, v))
    a = big[np.clip((fold(wy, L) * 4 + 2).astype(int), 0, L * 4 - 1), np.clip((fold(wx, w) * 4 + 2).astype(int), 0, w * 4 - 1)].astype(float)
    rough = lambda size, seed: gaussian_filter(noise(420, 480, size, 3, seed), .7)[np.clip((wy + 110).round().astype(int), 0, 419), np.clip((wx + 80).round().astype(int), 0, 479)]
    coast = np.minimum(np.minimum(wx + 26, 345 - wx), np.minimum(wy + 24, 260 - wy)) - rough(46, 5) * 46 + 4; sea = coast < 0                      # the land goes on a little beyond the old edge
    pal = np.array([rgb(c) for c in ('74c8bc', '48a0b0', '2c7898', '20588c')]); a[sea] = pal[np.clip(((np.clip(-coast / 26, 0, 1) + (rough(9, 9) - .5) * .3) * 4).astype(int), 0, 3)][sea]
    blue = (a[..., 2] > a[..., 0] * 1.35) & (a[..., 1] > a[..., 0] * 1.1) & (a[..., 2] > .5); a[(coast >= 0) & (coast < 2.2) & ~blue] = rgb('ecdca4'); a[(coast < 0) & (coast > -1.4)] = rgb('d8f4ec')
    r = np.random.default_rng(3)
    for _ in range(420):                                                                                   # glints on the water
        y, x = int(r.integers(30, H)), int(r.integers(0, W - 12)); n = int(4 + 8 * y / H)
        if blue[y, x:x + n].all(): a[y, x:x + n] = a[y, x:x + n] * .5 + rgb('d8f4ec') * .5
    r = np.random.default_rng(11); spots = [(x, y) for _, x, y in things]                                  # woods on the new land
    for _ in range(1400):
        x, y = r.uniform(-24, 344), r.uniform(-18, 205)
        if 4 < x < 316 and 14 < y < 192: continue
        X, Y, _q = shown(x, y); i, j = int(X), int(Y)
        if not (0 <= i < W and 0 <= j < H) or coast[j, i] < 6 or blue[j, i] or a[j, i, 0] > .6 or min(np.hypot(x - u, y - v) for u, v in spots) < 11: continue
        spots.append((x, y)); things.append((Thing('pine', flat.pine, (int(r.integers(4)),), {}) if r.random() < .35 else Thing('tree', flat.tree, (int(r.integers(4)),), {}), x, y))
    veil = lambda y: .36 * np.clip(1 - y / 190, 0, 1.2) ** 1.6; stands = []
    for t, x, y in things:
        X, Y, q = shown(x, y)
        if isinstance(t, Thing): img, ox, oy = drawn(t.name, t.make, tuple(t.args), tuple(t.kw.items()), round(q * FINE * dict(mountain=1.2, tower=1.04).get(t.name, 1.1 if t.name in ('tree', 'palm', 'pine', 'bare') else 1.) / .05) * .05)
        else: im, ox, oy = t; s = 2 * FINE // 2; img = np.repeat(np.repeat(im, s, 0), s, 1); ox *= s; oy *= s
        stands.append((Y, X, img, ox, oy, y, getattr(t, 'name', '')))
    dark = np.zeros((H, W), bool)                                                                          # one sun on the right: every shadow falls to the left
    for Y, X, img, ox, oy, y, name in stands:
        ys, xs = np.nonzero(img[..., 3]); up = oy - ys; ok = up >= 0; px, py = (X - ox + xs - up * .6)[ok].round().astype(int), (Y - up * .16)[ok].round().astype(int); g = (px >= 0) & (px < W) & (py >= 0) & (py < H); dark[py[g], px[g]] = True
        wide = max(np.ptp(xs) / 2.4, 3) if len(xs) else 3; dark[((xx - X) / wide) ** 2 + ((yy - Y) / (wide * .4)) ** 2 < 1] = True
    dark = gaussian_filter(binary_closing(dark, iterations=2).astype(float), .8)[..., None]; a *= 1 - dark * np.array([.46, .40, .26])
    a *= 1 - np.clip((noise(H, W, 180, 2, 31) - .53) * 7, 0, 1)[..., None] * .14                           # shadows of clouds
    f = veil(wy)[..., None]; a = a * (1 - f) + HAZE * f; glow = np.zeros((H, W, 3))
    for Y, X, img, ox, oy, y, name in sorted(stands, key=lambda s: s[0]):
        x0, y0 = int(round(X - ox)), int(round(Y - oy)); h, n = img.shape[:2]; X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + n, W), min(y0 + h, H)
        if X1 <= X0 or Y1 <= Y0: continue
        im = img[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0].astype(float); m = im[..., 3] > 0; c = im[..., :3] / 255
        lit = m & (c.max(-1) > .88) & (np.ptp(c, axis=-1) > .23) if name in ('block', 'tower', 'works', 'chapel') else np.zeros(m.shape, bool)
        foot = 1 - .30 * np.clip(1 - (Y - np.arange(Y0, Y1)) / (h * .45), 0, 1)[:, None, None]; c = np.where(lit[..., None], c, c * foot); f = veil(y); c = c * (1 - f) + HAZE * f       # darker towards the ground
        a[Y0:Y1, X0:X1][m] = c[m]; glow[Y0:Y1, X0:X1][m] = 0; glow[Y0:Y1, X0:X1][lit] = im[..., :3][lit] / 255
    night = np.clip(np.exp(-((wx - 268) ** 2 + ((wy - 88) * 1.1) ** 2) / 60 ** 2) * 1.6, 0, 1)[..., None]; a = a * (1 - night * np.array([.42, .36, .10])) + glow * night * .45
    X, Y, q = shown(169, 106); X, Y = int(X), int(Y); a[Y - 30:Y, X - 4:X + 4] = rgb('a8e8e8'); a[Y - 30:Y:5, X - 2:X + 1] = 1; a[Y - 28:Y:7, X + 2] = 1; a[Y - 2:Y + 2, X - 10:X + 10] = rgb('e8fcf8')           # the waterfall
    a += np.clip((xx - 120) / 520, 0, 1)[..., None] * np.clip(1 - yy / 330, 0, 1)[..., None] * rgb('ffb060') * .16 + gaussian_filter(glow, (4, 4, 0)) * 1.2 + gaussian_filter(glow, (18, 18, 0)) * 2.2                # low warm light, and the lamps
    for o, n, s in ((250, 34, .09), (370, 60, .07), (500, 40, .09), (130, 46, .05)): a += (np.exp(-((xx - o + yy * .75 - 160) / n) ** 2) * np.clip(1 - yy / 330, 0, 1) * s)[..., None] * rgb('ffe0a8')
    k = np.clip(yy / 44, 0, 1)[..., None]; sky = rgb('6fa6c4') * (1 - k) + rgb('ffe2ae') * k; k = np.clip((40 - yy) / 16, 0, 1)[..., None]; a = a * (1 - k) + sky * k
    k = (np.exp(-((yy - 42) / 15.) ** 2) * (.35 + .5 * noise(H, W, 120, 3, 8)))[..., None]; a = a * (1 - k) + rgb('fbe6cc') * k                                                                                   # mist where the world ends
    soft, k = gaussian_filter(a, (1.7, 1.7, 0)), np.clip(np.maximum((84 - yy) / 40, (yy - 374) / 20), 0, 1)[..., None]; a = a * (1 - k) + soft * k                                                              # out of focus far away and close by
    return np.clip(a * (1 - np.clip(((xx - 320) / 420) ** 2 + ((yy - 205) / 270) ** 2 - .5, 0, 1)[..., None] * .4), 0, 1)


def sheet(name, paint, turning, finds):
    """assets/map_<name>.png: as map.sheet writes it, but everything twice as large."""
    shut, free = (tilted(paint, o) for o in (False, True)); a = np.zeros(((flat.OPEN + flat.LAND) * FINE, W, 4), np.uint8); half = np.zeros((flat.OPEN + flat.LAND, flat.W, 4), np.uint8); none = np.zeros((flat.LAND, flat.W, 3))
    at = flat.way_of(half, none, none, flat.small(turning, finds)); half[:flat.LAND] = 0; a[:] = np.repeat(np.repeat(half, FINE, 0), FINE, 1); a[:H, :, :3], a[:H, :, 3] = (shut * 255).round(), 255
    pale = np.abs(shut - free).max(-1) > .02; a[flat.OPEN * FINE:][pale] = np.concatenate([(free[pale] * 255).round(), np.full((pale.sum(), 1), 255)], 1)
    im = Image.fromarray(a).quantize(256, dither=Image.Dither.NONE); path = f'{flat.ART}/../assets/map_{name}.png'; im.save(path, optimize=True); print(path, os.path.getsize(path) // 1024, 'KB'); return at


if __name__ == '__main__':
    for n in sys.argv[1:]: x, y = map(float, n.split(',')); X, Y, k = shown(x / 2, y / 2); print(n, '->', round(X), round(Y), round(k, 2))
