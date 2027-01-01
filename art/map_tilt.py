"""The first maps seen from a slant: art/map.py paints the flat land, this file lays it down and stands everything on it.

tilted(paint, open_way) lets paint draw its map as ever, but writes down what is put on it instead of stamping it. The ground is then projected: what is far away gets smaller,
paler and a little out of focus, and beyond the coast there are the sea and the sky. Everything that stands is drawn again from its model in the size it has at its distance,
in the pixels of the screen. shown(x, y) says where a point of the flat map is seen; greenSpots in core/content.go and the lights in map.go come from it (python3 art/map_tilt.py).
"""
import contextlib, functools, importlib.util, os, sys
from types import SimpleNamespace as View
import numpy as np
from PIL import Image
from scipy.ndimage import binary_closing, gaussian_filter
import map as flat, map_things, raster, ship, xbr
from scene import noise

rgb = lambda c: flat.rgb(c) / 255
W, H, FINE, PITCH = 640, 392, 2, 27                # of the screen, how many of its pixels lie in one of the flat map, and how steep one looks down on things
FAR, NEAR, BACK, FRONT = .82, 1.04, 46, 396        # the scale at the upper and the lower edge of the flat map, and the rows of the screen where they are
DEEP = (FRONT - BACK) / (NEAR - FAR); SKYLINE = BACK - FAR * DEEP; C = flat.LAND / (1 / FAR - 1 / NEAR)
MATS = dict(flat.MATS)                 # before other maps add theirs under the same names
LONG = .95                                         # how far a shadow reaches, for the height of what throws it
HIDING = (('tree', 0, 103, 183), ('house', None, 145, 183), ('tree', 3, 204, 185), ('pine', 1, 77, 139), ('tree', 1, 66, 124), ('tree', 2, 133, 121), ('pine', 3, 181, 141), ('tree', 0, 176, 138), ('tree', 1, 126, 76), ('pine', 0, 134, 77), ('tree', 3, 198, 76))
STOPS = ((348, 326), (372, 253), (239, 214), (251, 140), (402, 153))                                            # where the two halt besides PLACES, as in greenSpots
WAY_ = np.concatenate([flat.way()] + [flat.curve([flat.PLACES.get(q, q) if isinstance(q, str) else q for q in p]) for p in flat.PATHS])
MAKERS = ('tree', 'palm', 'bare', 'tomb', 'pine', 'mountain', 'rock', 'house', 'windmill', 'works', 'treehouse', 'chapel', 'block', 'tower', 'wreck')


def shown(x, y):
    """Where a point of the flat map is on the screen, and its scale."""
    k = 1 / (1 / NEAR + (flat.LAND - y) / C); return 320 + (x - 160) * FINE * k, SKYLINE + DEEP * k, k


def axle(foot=None, high=33):
    """The middle of what turns, in pixels of the flat map: high above its foot."""
    X, Y, k = shown(*(foot or flat.MILL)); return round(X / FINE), round((Y - high * k) / FINE)


def colors(name):
    """The materials of a map as they were meant: other maps use the same names for something else."""
    kept = dict(flat.MATS); flat.MATS.clear(); flat.MATS.update(MATS)
    try: spec = importlib.util.spec_from_file_location('only_' + name, f'{flat.ART}/{name}.py'); spec.loader.exec_module(importlib.util.module_from_spec(spec)); return dict(flat.MATS)
    finally: flat.MATS.clear(); flat.MATS.update(kept)


def dusk_wild(x, y, r):
    """What grows beyond the edges of Long Dusk: stones in the desert, trees like cushions, ice."""
    import map_dusk as m
    if x < 52: return Thing('rock', flat.rock, (int(r.integers(4)), 'sand', 1.1), {})
    if x > 272: return Thing('crystal', m.crystal, (int(r.integers(4)), 1.), {})
    return Thing('puff', m.puff, (int(r.integers(5)), ('plum', 'dusk', 'velvet')[int(r.integers(3))]), {})


def low_wild(x, y, r): return Thing('pine', flat.pine, (int(r.integers(4)),), {}) if r.random() < .3 else Thing('tree', flat.tree, (int(r.integers(4)), 'leaf', .9), {})
def green_wild(x, y, r): return Thing('pine', flat.pine, (int(r.integers(4)),), {}) if r.random() < .35 else Thing('tree', flat.tree, (int(r.integers(4)),), {})


def view_of(world):
    """What the camera has to know about a world: its places and its way, where the two halt besides, what hides them on the way, what grows there and the color of its air."""
    if world == 'green': return View(name=world, module=flat, mats=None, places=flat.PLACES, way=WAY_, stops=STOPS, hiding=HIDING, wild=green_wild, woods=('tree', 'pine', 'palm'), haze='f4dcc0', lamps=('block', 'tower', 'works', 'chapel'), sky=('6fa6c4', 'ffe2ae', 'fbe6cc'), sun=('ffb060', 'ffe0a8'))
    if world == 'dusk':
        import map_dusk as m
        return View(name=world, module=m, mats=colors('map_dusk'), places=m.PLACES, way=m.way(), stops=((284, 261), (302, 173), (268, 117), (483, 168)), wild=dusk_wild, woods=('puff',), haze='e0a0b4', sky=('5c4484', 'ffb890', 'f4b8b0'), sun=('ff9050', 'ffb8a0'), rich=.22, air=lambda x: 1.14 + np.clip(1 - x / 200, 0, 1) * np.array([.12, 0, -.1]) + np.clip((x - 150) / 170, 0, 1) * np.array([-.2, -.02, .08]),
                    lamps=('chimneys', 'soft', 'opera', 'lantern', 'tent', 'belfry', 'bed', 'mirror', 'neon_houses'), hiding=(('puff', 1, 118, 161), ('puff', 2, 150, 143), ('puff', 0, 168, 131), ('puff', 3, 122, 92), ('puff', 1, 140, 88), ('puff', 2, 154, 58), ('puff', 0, 196, 56), ('soft', None, 139, 146)))
    import map_low as m
    return View(name=world, module=m, mats=colors('map_low'), places=m.PLACES | dict(shelf=m.SHELF), way=m.way(), stops=((244, 192), (360, 130), (505, 154), (515, 290), (93, 244)), wild=low_wild, woods=('tree', 'weed', 'coral'), haze='f0e0c4', sky=('6fb0c4', 'fff0c0', 'fbecd0'), sun=('ffc070', 'ffe8b0'), rich=.10, air=lambda x: 1.08 + np.clip(1 - x / 240, 0, 1) * np.array([.1, .02, -.08]) + np.clip((x - 170) / 150, 0, 1) * np.array([-.1, -.02, .06]),
                lamps=('lighthouse', 'boat', 'bolt', 'dinghy', 'snowed_in'), hiding=(('tree', 1, 132, 98), ('tree', 2, 165, 74), ('boat', None, 196, 66), ('tree', 0, 246, 74), ('tree', 3, 272, 93), ('boat', None, 262, 134), ('tree', 1, 240, 157)))


class Thing:
    """What stands on the map and how to draw it in any size."""
    def __init__(s, name, make, args, kw): s.name, s.make, s.args, s.kw = name, make, args, kw


def sized(k): return lambda w, h, yaw=24: grown(raster.Canvas(int(w * k * 1.15) + 4, int(h * k * 1.35) + 6, w * k * 1.15 / 2 + 2, 9 * k + 2, yaw=yaw, pitch=PITCH), k)
def grown(c, k): c.world = np.eye(3) * k; c.stretched = True; return c


def wreck(k):
    img = ship.finish(ship.ship((), turn=ship.TURN, legs=False, words=False)); s = k / 5; a = np.array(Image.fromarray(img).resize((round(img.shape[1] * s), round(img.shape[0] * s)), Image.BOX)); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return a, 150 * s, ship.ROW * s


@contextlib.contextmanager
def replaced(module, **new):
    old = {n: getattr(module, n) for n in new}; [setattr(module, n, f) for n, f in new.items()]
    try: yield
    finally: [setattr(module, n, f) for n, f in old.items()]


def vessel(k):
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); s = k / 5; a = np.array(Image.fromarray(img).resize((round(img.shape[1] * s), round(img.shape[0] * s)), Image.BOX)); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return a, 150 * s, 162 * s


def surveyed(paint, open_way, view):
    """The bare land of a map and what stands on it: [thing, x, y]."""
    import map_peak, map_tracks                                                                            # they need art/map.py itself
    things = []; note = lambda n, f: lambda *a, **kw: Thing(n, f, a, kw); m = view.module; own = {} if m is flat else {n: f for n, f in vars(m).items() if callable(f) and (n in MAKERS or getattr(f, '__module__', '') == m.__name__ and n not in ('way', 'wheel', 'paint', 'R'))}
    with replaced(flat, **{n: note(n, getattr(flat, n)) for n in MAKERS}), replaced(m, **{n: note(n, f) for n, f in own.items()}), replaced(map_peak, snowed_in=note('snowed_in', map_peak.snowed_in)), replaced(map_tracks, neon_houses=note('neon_houses', map_tracks.neon_houses)), replaced(flat.Map, put=lambda s, t, x, y, shade=.45: things.append((t, x, y)), glow=lambda *a: None): land = paint(open_way)
    if m is not flat: things = [(t if isinstance(t, Thing) else Thing('vessel', vessel, (), {}), x, y) for t, x, y in things]
    return land, things


@functools.lru_cache(None)
def drawn(name, make, args, kw, k, world='green'):
    args = list(args)
    if name == 'block': args[1] = round(args[1] * 1.8)                                                     # the town stands out
    if name == 'wreck': return wreck(k)
    if name == 'vessel': return vessel(k)
    if world != 'green': return drawn_in(view_of_(world), name, make, args, kw, k)
    if hasattr(map_things, name):
        with replaced(flat, canvas=sized(k)): return getattr(map_things, name)(*args, **dict(kw))
    module = sys.modules[make.__module__]
    with replaced(flat, canvas=sized(k), **({} if name == 'snowed_in' else dict(MATS=MATS))), replaced(module, canvas=sized(k)): return make(*args, **dict(kw))


view_of_ = functools.lru_cache(None)(view_of)


def puff(seed, mat='plum', s=1.):
    """A tree like a cushion, with a crown of many parts."""
    c = map_things.canvas(28, 32); map_things.trunk(c, 7 * s, 1.1); map_things.crown(c, (0, 11.6 * s, 0), 7.2 * s, 5.6 * s, mat, seed, 12); return map_things.done(c)


def berg(seed, s=1.):
    """A mountain of ice with sharp ridges."""
    r = np.random.default_rng(seed); c = map_things.canvas(60, 62)
    for x, z, h, w in ((0, -2, 30, 12), (-9, 2, 18, 8), (9, 1, 22, 9), (2, 7, 11, 7)):
        cone = [(np.array([np.cos(a) * h, w * q, np.sin(a) * h]) * s / np.hypot(h * s, w * q * s), h * w * q * s / np.hypot(h, w * q)) for a, q in ((a + r.uniform(-.2, .2), r.uniform(.85, 1.15)) for a in np.arange(6) * np.pi / 3)]
        c.hull((x * s, 0, z * s), cone + [((0, -1, 0), 0)], 'ice')
    return map_things.done(c)


BETTER = dict(puff=puff, berg=berg)                          # drawn anew for the slant


def drawn_in(view, name, make, args, kw, k):
    """The same for a map with things and materials of its own."""
    module = sys.modules[make.__module__]; mats = {**flat.MATS, **view.mats}; size = sized(k)
    stretch = lambda w, h, ox, oy, yaw=28, pitch=10, mirror=False: grown(raster.Canvas(int(w * k), int(h * k), ox * k, oy * k, yaw=yaw, pitch=pitch, mirror=mirror), k)
    with replaced(flat, canvas=size, MATS=mats), replaced(map_things, MATS=mats | map_things.MATS | {n: m for n, m in view.mats.items() if n not in MATS or m is not MATS[n]}):
        if name in BETTER: return BETTER[name](*args, **dict(kw))
        if module is flat: return getattr(map_things, name, make)(*args, **dict(kw))
        with replaced(module, **{n: f for n, f in dict(canvas=size, Canvas=stretch, MATS=mats).items() if hasattr(module, n)}): return make(*args, **dict(kw))


def tilted(paint, open_way, world='green'):
    """The map on the screen, 0 to 1."""
    view = view_of_(world); green, haze = world == 'green', rgb(view.haze); land, things = surveyed(paint, open_way, view); L, w = land.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(float); k = np.maximum((yy - SKYLINE) / DEEP, .3); wx = 160 + (xx - 320) / FINE / k; wy = L - (1 / k - 1 / NEAR) * C       # every pixel looks up its place on the land
    big = xbr.double(xbr.double(land)); fold = lambda v, n: np.where(v < 0, -v, np.where(v > n - 1, 2 * (n - 1) - v, v))
    a = big[np.clip((fold(wy, L) * 4 + 2).astype(int), 0, L * 4 - 1), np.clip((fold(wx, w) * 4 + 2).astype(int), 0, w * 4 - 1)].astype(float)
    rough = lambda size, seed: gaussian_filter(noise(420, 480, size, 3, seed), .7)[np.clip((wy + 110).round().astype(int), 0, 419), np.clip((wx + 80).round().astype(int), 0, 479)]
    coast = np.minimum(np.minimum(wx + 26, 345 - wx), np.minimum(wy + 24, 260 - wy)) - rough(46, 5) * 46 + 4
    if not green: coast = np.full((H, W), 99.)
    sea = coast < 0                      # the land goes on a little beyond the old edge
    pal = np.array([rgb(c) for c in ('74c8bc', '48a0b0', '2c7898', '20588c')]); a[sea] = pal[np.clip(((np.clip(-coast / 26, 0, 1) + (rough(9, 9) - .5) * .3) * 4).astype(int), 0, 3)][sea]
    blue = (a[..., 2] > a[..., 0] * 1.35) & (a[..., 1] > a[..., 0] * 1.1) & (a[..., 2] > .5)
    if not green: water = np.nan_to_num(view.module.paint.water.astype(float)); blue = water[np.clip(fold(wy, L).astype(int), 0, L - 1), np.clip(fold(wx, w).astype(int), 0, w - 1)] > 0
    a[(coast >= 0) & (coast < 2.2) & ~blue] = rgb('ecdca4'); a[(coast < 0) & (coast > -1.4)] = rgb('d8f4ec')
    drop = np.zeros((H, W), bool); land_ = coast >= 0                                                      # the land is high: below its edge one sees the rock
    solid = land_ & ~blue; low = np.zeros((H, W))
    for d in range(1, 17): m = ~solid & np.roll(solid, d, 0) & (low == 0) & (yy > 60) & (d < 15 * k); low[m] = d
    if not green: low[:] = 0                                                                               # these maps have painted their cliffs themselves
    drop = low > 0; grain = rough(5, 14); rock_ = np.array([rgb(c) for c in ('b08c6c', '8c6a58', '6c4e50', '4c3a48')]); a[drop] = rock_[np.clip((low / (15 * k) * 3.4 + (grain - .5) * 2).astype(int), 0, 3)][drop]; foam = green & ~solid & ~drop & (np.roll(drop, 2, 0) | np.roll(drop, 1, 0)); a[foam] = rgb('d8f4ec'); blue &= ~drop & ~foam
    grass = solid & (a[..., 1] > a[..., 0] * 1.06) & (a[..., 1] > a[..., 2] * 1.15)
    if world == 'dusk': grass = solid & (a.max(-1) < .62) & (wx > 50) & (wx < 268)
    r = np.random.default_rng(8)                                  # blades and tufts
    for _ in range(5200):
        y, x = int(r.integers(70, H - 2)), int(r.integers(1, W - 2)); n = 2 + int(y > 200)
        if grass[max(y - n, 0):y + 1, x].all(): a[y - n:y, x] = np.clip(a[y - n:y, x] * (1.16 if r.random() < .6 else .84), 0, 1)
    r = np.random.default_rng(3)
    for _ in range(420):                                                                                   # glints on the water
        y, x = int(r.integers(30, H)), int(r.integers(0, W - 12)); n = int(4 + 8 * y / H)
        if blue[y, x:x + n].all(): a[y, x:x + n] = a[y, x:x + n] * .5 + rgb('d8f4ec') * .5
    r = np.random.default_rng(11); spots = [(x, y) for _, x, y in things]                                  # woods on the new land
    for _ in range(1400):
        x, y = r.uniform(-24, 344), r.uniform(-18, 205)
        if 4 < x < 316 and 14 < y < 192: continue
        X, Y, _q = shown(x, y); i, j = int(X), int(Y)
        if not (0 <= i < W and 0 <= j < H) or coast[j, i] < 6 or blue[j, i] or green and a[j, i, 0] > .6 or min(np.hypot(x - u, y - v) for u, v in spots) < 11: continue
        spots.append((x, y)); things.append((view.wild(x, y, r), x, y))
    near_way = lambda x, y: np.hypot(view.way[:, 0] - x, view.way[:, 1] - y).min(); ground = np.array([(x, y) for x, y in spots]); r = np.random.default_rng(21)   # more of them where trees stand, so that they become a wood
    for t, x, y in list(things):
        if not isinstance(t, Thing) or t.name not in view.woods: continue
        for _ in range(2):
            u, v = x + r.uniform(-11, 11), y + r.uniform(-6, 6); X, Y, _q = shown(u, v); i, j = int(X), int(Y)
            if not (0 <= i < W and 60 <= j < H) or coast[j, i] < 6 or (not grass[j, i] if green else blue[j, i]) or min(np.hypot(u - p, (v - q) * 1.4) for p, q in spots) < 6.4 or near_way(u, v) < 9 or any(near_way(u, v - q) < 6.5 for q in (8, 16, 24)) or any(np.hypot(u - p, v - 4 - q) < 19 for p, q in view.places.values()): continue
            spots.append((u, v)); things.append((Thing(t.name, t.make, (int(r.integers(4)),) + tuple(t.args[1:]), t.kw), u, v))
    for name, n, x, y in view.hiding: things.append((Thing(name, getattr(view.module, name), () if n is None else (n,), {}), x, y))         # they stand in front of the way
    veil = lambda y: .26 * np.clip(1 - y / 190, 0, 1.2) ** 1.6; stands = []
    for t, x, y in things:
        X, Y, q = shown(x, y)
        if isinstance(t, Thing): img, ox, oy = drawn(t.name, t.make, tuple(t.args), tuple(t.kw.items()), round(q * FINE * dict(mountain=1.1, tower=.94, block=.94, house=1.1).get(t.name, 1.) / .05) * .05, world)
        else: im, ox, oy = t; s = 2 * FINE // 2; img = np.repeat(np.repeat(im, s, 0), s, 1); ox *= s; oy *= s
        stands.append((Y, X, img, ox, oy, y, getattr(t, 'name', '')))
    halts = [shown(*p)[:2] for n, p in view.places.items()] + list(view.stops); flatly = set(); free_ = []      # nobody may be hidden where they halt: trees make room, and houses count as ground
    for s_ in stands:
        Y, X, img, ox, oy, y, name = s_; x0, y0 = int(round(X - ox)), int(round(Y - oy)); m = img[..., 3] > 0; n = 0
        for u, v in halts:
            if Y > v + 11: n = max(n, m[max(int(v) - 32 - y0, 0):max(int(v) + 12 - y0, 0), max(int(u) - 44 - x0, 0):max(int(u) + 18 - x0, 0)].sum())
        if n > 25 and name in ('tree', 'pine', 'palm', 'bare', 'tomb', 'rock', 'puff', 'lantern', 'crystal', 'weed', 'coral', 'stones', 'floe', 'cloud'): continue
        if n > 25: flatly.add(id(img))
        free_.append(s_)
    stands = free_; cast = np.zeros((H, W)); whose = np.full((H, W), -1); dark = np.zeros((H, W), bool)                    # one low sun on the right: every shadow falls to the left, over the ground and over what stands there
    for n, (Y, X, img, ox, oy, y, name) in enumerate(stands):
        m = img[..., 3] > 0; cols = np.nonzero(m.any(0))[0]; thick = max(int(np.ptp(cols) * .16), 1) if len(cols) else 1
        for u in cols:
            top = oy - m[:, u].argmax()
            for d in range(int(max(top, 0) * LONG)):
                px = int(X - ox + u - d); py = int(Y - d * .2); up = top - d / LONG
                if 0 <= px < W:
                    rows = slice(max(py - thick, 0), min(py + thick + 1, H)); w_ = up > cast[rows, px]; cast[rows, px][w_] = up; whose[rows, px][w_] = n
        xs = cols; wide = max(np.ptp(xs) / 2.4, 3) if len(xs) else 3; dark[((xx - X) / wide) ** 2 + ((yy - Y) / (wide * .4)) ** 2 < 1] = True
    dark = gaussian_filter((binary_closing(cast > 0, iterations=1) | dark) * (solid * 1.), .8)[..., None]; a *= 1 - dark * np.array([.50, .43, .28])
    a *= 1 - np.clip((noise(H, W, 180, 2, 31) - .53) * 7, 0, 1)[..., None] * .14                           # shadows of clouds
    f = veil(wy)[..., None]; a = a * (1 - f) + haze * f; glow = np.zeros((H, W, 3))
    feet = np.zeros((H, W), np.uint8)
    for me in sorted(range(len(stands)), key=lambda n: stands[n][0]):
        Y, X, img, ox, oy, y, name = stands[me]
        x0, y0 = int(round(X - ox)), int(round(Y - oy)); h, n = img.shape[:2]; X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + n, W), min(y0 + h, H)
        if X1 <= X0 or Y1 <= Y0: continue
        im = img[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0].astype(float); m = im[..., 3] > 0; c = im[..., :3] / 255
        lit = m & ((c[..., 0] > .88) | (c[..., 1] > .84)) & (np.ptp(c, axis=-1) > .23) if name in view.lamps else np.zeros(m.shape, bool)
        if not green: lit &= (c[..., 0] - c[..., 2] > .25) & (c[..., 1] > .72) | (c[..., 1] > .9) & (c[..., 2] - c[..., 0] > .2)
        rows, cols = np.mgrid[Y0:Y1, X0:X1]; foot_ = min(int(Y), H - 1); under = (cast[foot_, cols] > Y - rows) & (whose[foot_, cols] != me); c = np.where((m & under & ~lit)[..., None], c * (1 - np.array([.42, .36, .22])), c)
        if not green: c = np.clip((c + (c - c.mean(-1, keepdims=True)) * view.rich) * view.air(float(320 + (X - 320) * .9) / FINE), 0, 1)
        foot = 1 - (.30 if green else .18) * np.clip(1 - (Y - np.arange(Y0, Y1)) / (h * .45), 0, 1)[:, None, None]; c = np.where(lit[..., None], c, c * foot); f = veil(y); c = c * (1 - f) + haze * f       # darker towards the ground
        a[Y0:Y1, X0:X1][m] = c[m]; feet[Y0:Y1, X0:X1][m] = min(round(Y / 2), 255) if name and id(img) not in flatly else 0; glow[Y0:Y1, X0:X1][m] = 0; glow[Y0:Y1, X0:X1][lit] = im[..., :3][lit] / 255
    if green:
        night = np.clip(np.exp(-((wx - 268) ** 2 + ((wy - 88) * 1.1) ** 2) / 60 ** 2) * 1.6, 0, 1)[..., None]; a = a * (1 - night * np.array([.42, .36, .10])) + glow * night * .45
        X, Y, q = shown(169, 106); X, Y = int(X), int(Y); a[Y - 30:Y, X - 4:X + 4] = rgb('a8e8e8'); a[Y - 30:Y:5, X - 2:X + 1] = 1; a[Y - 28:Y:7, X + 2] = 1; a[Y - 2:Y + 2, X - 10:X + 10] = rgb('e8fcf8')           # the waterfall
    a += np.clip((xx - 120) / 520, 0, 1)[..., None] * np.clip(1 - yy / 330, 0, 1)[..., None] * rgb(view.sun[0]) * (.16 if green else .05) + gaussian_filter(glow, (3, 3, 0)) * .7 + gaussian_filter(glow, (16, 16, 0)) * 1.1                # low warm light, and the lamps
    for o, n, s in ((250, 34, .09), (370, 60, .07), (500, 40, .09), (130, 46, .05)): a += (np.exp(-((xx - o + yy * .75 - 160) / n) ** 2) * np.clip(1 - yy / 330, 0, 1) * s)[..., None] * rgb(view.sun[1])
    k = np.clip(yy / 44, 0, 1)[..., None]; sky = rgb(view.sky[0]) * (1 - k) + rgb(view.sky[1]) * k; k = np.clip((40 - yy) / 16, 0, 1)[..., None]; a = a * (1 - k) + sky * k
    k = (np.exp(-((yy - 42) / 15.) ** 2) * (.35 + .5 * noise(H, W, 120, 3, 8)))[..., None]; a = a * (1 - k) + rgb(view.sky[2]) * k                                                                                   # mist where the world ends
    soft, k = gaussian_filter(a, (1.7, 1.7, 0)), np.clip(np.maximum((84 - yy) / 40, (yy - 374) / 20), 0, 1)[..., None]; a = a * (1 - k) + soft * k                                                              # out of focus far away and close by
    tilted.feet = feet; return np.clip(a * (1 - np.clip(((xx - 320) / 420) ** 2 + ((yy - 205) / 270) ** 2 - .5, 0, 1)[..., None] * .4), 0, 1)


def sheet(name, paint, turning, finds, world='green'):
    """assets/map_<name>.png: as map.sheet writes it, but everything twice as large."""
    shut, free = (tilted(paint, o, world) for o in (False, True)); a = np.zeros(((flat.OPEN + flat.LAND) * FINE, W, 4), np.uint8); half = np.zeros((flat.OPEN + flat.LAND, flat.W, 4), np.uint8); none = np.zeros((flat.LAND, flat.W, 3))
    at = flat.way_of(half, none, none, flat.small(turning, finds)); half[:flat.LAND] = 0; a[:] = (np.clip(xbr.double(half / 255), 0, 1) * 255).round(); a[:H, :, :3], a[:H, :, 3] = (shut * 255).round(), 255
    pale = np.abs(shut - free).max(-1) > .02; a[flat.OPEN * FINE:][pale] = np.concatenate([(free[pale] * 255).round(), np.full((pale.sum(), 1), 255)], 1)
    Image.fromarray(tilted.feet).save(f'{flat.ART}/../assets/map_{name}_feet.png', optimize=True)
    im = Image.fromarray(a).quantize(256, dither=Image.Dither.NONE); path = f'{flat.ART}/../assets/map_{name}.png'; im.save(path, optimize=True); print(path, os.path.getsize(path) // 1024, 'KB'); return at


if __name__ == '__main__':
    for n in sys.argv[1:]: x, y = map(float, n.split(',')); X, Y, k = shown(x / 2, y / 2); print(n, '->', round(X), round(Y), round(k, 2))
