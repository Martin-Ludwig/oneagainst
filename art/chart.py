"""The star chart: python3 art/chart.py [<file.png> to look at it]

A world is a small round planet, and what stands on its map stands upright on it, all around. The things come from the
painters of the maps (map.py, map_dusk.py, map_low.py); they are painted anew here, smaller and turned the way they stand.
A planet that nobody knows yet is only a dark ball of VEILS, so that nothing gives it away.

A new planet is a line in PLANETS and a function that says what grows and stands there. Its place on the chart is in
Regions (core/content.go).

Writes assets/chart.png and chartart.go. Like on the maps a pixel is two of the screen.
"""
import os, sys
import numpy as np
from PIL import Image
import acts, build, map as green, map_august as august, map_bay as bay_map, map_depot as depot, map_even as evenly, map_dusk as dusk, map_guffaw as fair, map_inside as indoors, map_low as low, map_peak as peak, map_tracks as tracks, map_post as office, map_rounds as rounds, map_smooth as smooth, map_yard as casting, map_yesterday as cards, ship
from raster import SUN, Canvas, crag, hexc, rot
from scene import noise

HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 320, 196
rgb = lambda c: np.array(hexc(c), float)
NIGHT = rgb('2a2460') / 255                                                   # the color of every shadow out there


# ---- things that stand on a ball

def mill():
    """The windmill, and here its sails belong to it."""
    c = green.canvas(24, 36); c.hull((0, 8, 0), green.drum(8, 5, 12, 3.4), 'wall'); c.hull((0, 18.4, 0), green.drum(2.6, 4.4, 12, .6), 'roof')
    for i in range(4):
        a = np.radians(28 + 90 * i); d, q = np.array([np.cos(a), np.sin(a), 0]), np.array([-np.sin(a), np.cos(a), 0]); at = np.array([0, 17, 6]); c.tube([at, at + d * 13], [.8], 'bark'); c.poly([at + d * 3, at + d * 13, at + d * 13 + q * 4.4, at + d * 3 + q * 4.4], 'enamel', normal=(.3, .4, .8))
    return green.done(c)


def stand(module, make, n, s):
    """Paints a thing of a map with its foot at n on the ball and s times as large: the picture and where its foot is in it."""
    n = np.array(n, float); n /= np.linalg.norm(n); v = np.array([0, -.35, 1.]); f = v - (v @ n) * n; f /= np.linalg.norm(f); R = np.stack([np.cross(n, f), n, f], 1)

    def canvas(w, h, yaw=24):
        q = int(max(w, h) * 2.1 * s) + 10; c = Canvas(q, q, q / 2, q / 2, yaw=0, pitch=0); c.world = R @ rot('y', yaw * .7) * s; c.stretched = True; return c
    kept = module.canvas, module.Canvas
    module.canvas, module.Canvas = canvas, lambda w, h, ox, oy, yaw=0, pitch=0: canvas(w, h, yaw)
    try: out = make()
    finally: module.canvas, module.Canvas = kept
    if isinstance(out, tuple): return out
    return out, out.shape[1] / 2, out.shape[0] / 2


def grain(p, size, seed):
    """Smooth noise in space, 0 to 1, at the points p."""
    r = np.random.default_rng(seed); g = r.random((24, 24, 24)); out = 0; total = 0
    for k, a in ((1, 1), (2.1, .5), (4.3, .25)):
        q = p * k / size + 9; i = np.floor(q).astype(int); t = q - i; t = t * t * (3 - 2 * t); v = 0
        for c in np.ndindex(2, 2, 2):
            w = np.prod([t[..., d] if c[d] else 1 - t[..., d] for d in range(3)], axis=0); v = v + w * g[tuple((i[..., d] + c[d]) % 24 for d in range(3))]
        out = out + a * v; total += a
    return out / total


class Ball:
    """A planet of radius r. a holds its picture, its middle is at m, m."""

    free = False                                                        # True: the line around the ball does not cross what stands on its rim

    def __init__(s, r, seed):
        s.r, s.m = r, r + 30; q = 2 * s.m; yy, xx = np.mgrid[0:q, 0:q] + .5; s.x, s.y = (xx - s.m) / r, -(yy - s.m) / r
        d = np.hypot(s.x, s.y); s.on = d < 1; s.d = d; z = np.sqrt(np.clip(1 - d * d, 0, 1)); s.n = np.stack([s.x, s.y, z], -1)
        s.a = np.zeros((q, q, 4)); s.high, s.fine = grain(s.n, .62, seed), grain(s.n, .13, seed + 1); s.things = []

    def near(s, x, y, w):
        """How close every point is to x, y on the front, 1 to 0."""
        p = np.array([x, y, np.sqrt(max(1 - x * x - y * y, 0))]); return np.exp(-((1 - s.n @ (p / np.linalg.norm(p))) * 2) / (w * w))

    def paint(s, where, pal):
        t = s.high * 3 + s.fine * 2.6 - 1.2; pal = np.array([hexc(c) for c in pal], float) / 255; m = where & s.on
        s.a[m, :3] = pal[np.clip(t.astype(int), 0, len(pal) - 1)][m]; s.a[m, 3] = 1

    def edge(s, where, c, down=1):
        """A line of color c along the lower edge of an area."""
        e = where & ~np.roll(where, -down, 0) & s.on; s.a[e, :3] = rgb(c) / 255

    def light(s, k=1.):
        """Day and night in steps, and air around it on the side of the sun."""
        d = s.n @ SUN + (s.fine - .5) * .10
        for lo, hi, day, mix in ((-2, -.30, .30, .55), (-.30, -.05, .46, .42), (-.05, .20, .68, .22), (.20, .72, .92, .0), (.72, 2, 1.10, .0)):
            m = s.on & (d >= lo) & (d < hi); s.a[m, :3] = np.clip(s.a[m, :3] * (day * (1 - mix)) + NIGHT * mix * (.5 + day * .5), 0, 1)
        rim = s.on & (s.d > 1 - 1.6 / s.r) & (s.n[..., :2] @ SUN[:2] > .25); s.a[rim, :3] = np.clip(s.a[rim, :3] * .6 + .42 * k, 0, 1)

    def air(s, c):
        out = ~s.on & (s.d < 1 + 1.2 / s.r) & ~(s.free & (s.a[..., 3] > 0)); s.a[out] = (*(rgb('120e24') / 255), 1)
        side = (s.x * SUN[0] + s.y * SUN[1]) / np.maximum(s.d, .1)
        for lo, hi, a in ((1.2, 2.6, .50), (2.6, 4.4, .24)):
            m = (s.a[..., 3] == 0) & (s.d < 1 + hi / s.r) & (s.d >= 1 + lo / s.r) & (side > .1); s.a[m] = (*(rgb(c) / 255), a)

    def put(s, module, make, x, y, k, behind=False):
        """Something at x, y as one sees the ball, k times as large as on its map. On the rim or behind it only its top looks out."""
        s.things.append((module, make, x, y, k, behind))

    def finish(s, c):
        todo = []
        for module, make, x, y, k, behind in s.things:
            q = np.hypot(x, y); z = np.sqrt(max(1 - q * q, 0)); n = (x / max(q, 1), y / max(q, 1), -.12 if behind else z); img, ox, oy = stand(module, make, n, k)
            foot = .94 if behind else 1.; todo.append((n[2], n, foot, img, ox, oy))
        ground = s.a; s.a = np.zeros_like(ground)
        for z, n, foot, img, ox, oy in sorted((t for t in todo if t[0] < 0), key=lambda t: t[0]): s._stamp(n, foot, img, ox, oy)
        over = ground[..., 3] > 0; s.a[over] = ground[over]
        for z, n, foot, img, ox, oy in sorted((t for t in todo if t[0] >= 0), key=lambda t: (t[0], -t[1][1])): s._stamp(n, foot, img, ox, oy)
        s.air(c); return (np.round(np.clip(s.a, 0, 1) * 255)).astype(np.uint8)

    def _stamp(s, n, foot, img, ox, oy):
        px, py = s.m + n[0] * s.r * foot, s.m - n[1] * s.r * foot; x0, y0 = int(round(px - ox)), int(round(py - oy)); h, w = img.shape[:2]
        X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, s.a.shape[1]), min(y0 + h, s.a.shape[0]); p = img[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; m = p[..., 3] > 0
        day = np.clip(.78 + .5 * (np.array(n) @ SUN), .42, 1.04); c = p[..., :3] / 255.; glow = (c.max(-1) > .93) & (c.min(-1) < .75)
        c = np.where(glow[..., None], c, np.clip(c * day + NIGHT * (1 - min(day, 1)) * .4, 0, 1)); s.a[Y0:Y1, X0:X1][m] = np.concatenate([c, np.ones(c.shape[:2] + (1,))], -1)[m]


# ---- the planets

def scatter(s, seed, n, gap, makers, free):
    """Small things all over, where free says so and nothing else stands."""
    r = np.random.default_rng(seed); taken = [(x, y, .30) for _, _, x, y, _, _ in s.things]
    for _ in range(4000):
        a, q = r.uniform(0, 6.3), np.sqrt(r.random()) * .97; x, y = q * np.cos(a), q * np.sin(a); i, j = int(s.m - y * s.r), int(s.m + x * s.r)
        kind = free(i, j, x, y)
        if kind is None or any(np.hypot(x - b, y - c) < max(g, gap) for b, c, g in taken): continue
        taken.append((x, y, gap)); module, make, k = makers[kind][int(r.integers(len(makers[kind])))]; s.put(module, make, x, y, k)
        if (n := n - 1) == 0: return


def green_world():
    """Meadows and a sea, the foundry on the left, the towers of Midnight on the night side."""
    s = Ball(44, 11); land = s.high + .10 * s.near(.1, .2, .9) + .16 * s.near(-.45, -.35, .45) + .2 * s.near(.55, -.3, .4); sea = land < .50
    s.paint(sea, ('20588c', '2c7898', '48a0b0', '74c8bc')); s.paint(~sea, ('58984c', '6cb050', '88c058', 'a8d068')); wood = (s.near(.05, .55, .36) > .5) & ~sea; s.paint(wood, ('2b6f4c', '3b8450', '529a55', '529a55'))
    ash = (s.near(-.72, .28, .34) > .5) & ~sea; s.paint(ash, ('604848', '785850', '946c58', 'b08864')); town = (s.near(.86, .16, .36) > .5) & ~sea; s.paint(town, ('242858', '2c3468', '384078', '484c88'))
    s.edge(~sea, 'ecdca4'); s.edge(~sea, 'd8f4e4', 2); s.light()
    s.put(green, green.works, -.80, .48, .62); s.put(green, lambda: green.treehouse(1.05), .02, 1, .72); s.put(green, green.tower, .90, .42, .6); s.put(green, mill, -.42, .92, .74); s.put(green, lambda: green.mountain(1, 1.), .52, .88, .52, True); s.put(green, lambda: green.mountain(2, .9), -.62, .82, .5, True)
    s.put(green, green.house, -.20, .98, .6); s.put(green, lambda: green.chapel(), .40, .93, .55); s.put(green, lambda: green.block(2, 11, 'slate', 'pink'), .99, .14, .62); s.put(green, lambda: green.block(3, 8, 'slate', 'teal'), .97, -.10, .62); s.put(green, lambda: green.block(4, 7), .76, .22, .5)
    s.put(green, lambda: green.mountain(5, .8), -.99, -.2, .5); s.put(green, lambda: green.house(yaw=-26, w=6), -.99, .08, .55)
    makers = [[(green, lambda i=i: green.tree(i), .5) for i in range(3)] + [(green, lambda: green.pine(1), .5)], [(green, lambda i=i: green.tree(i, 'deep'), .55) for i in range(3)] + [(green, lambda: green.palm(2), .6)], [(green, lambda: green.rock(3), .5)], [(green, lambda: green.block(21, 4), .5)]]
    def free(i, j, x, y):
        if sea[i, j] or sea[i + 3, j] or np.hypot(x + .36, y + .10) < .26 or np.hypot(x - .42, y + .10) < .26 or s.high[i, j] + .8 * s.fine[i, j] < .92 and not wood[i, j]: return None
        return 1 if wood[i, j] else 2 if ash[i, j] else 3 if town[i, j] else 0
    scatter(s, 4, 34, .125, makers, free); return s.finish('90e0f0')


def long_dusk():
    """The sun never quite sets here: a desert on the one side, ice on the other, and roofs in between."""
    s = Ball(32, 23); way = s.x + (s.high - .5) * .9 + s.y * .12; hot, cold = way > .42, way < -.46; mild = ~hot & ~cold; sea = (s.high + .12 * s.near(0, .5, .7) < .42) & mild
    s.paint(mild, ('5c4c84', '6c5890', '80689c', '9c80ac')); s.paint(hot, ('a04838', 'c46440', 'dc8448', 'f0a860')); s.paint(cold, ('8cb0d4', 'a4c8e4', 'bcdcf0', 'd8f0fc')); s.paint(sea, ('443874', '6c4c8c', 'a86898', 'd890a0'))
    s.edge(cold, '6c88bc'); s.edge(mild & ~sea, '3c2c5c'); s.light(.8)
    s.put(dusk, lambda: dusk.opera(), .06, 1, .62); s.put(dusk, dusk.bed, -.68, .73, .6); s.put(dusk, lambda: dusk.berg(1), -.98, .16, .5); s.put(dusk, lambda: dusk.berg(2, .8), -.92, .44, .5, True); s.put(dusk, lambda: dusk.crystal(1), -.96, -.26, .6)
    for i, (x, y, h) in enumerate(((-.36, .93, 7), (-.24, .97, 10), (.42, .91, 9), (.52, .85, 6))): s.put(dusk, lambda i=i, h=h: dusk.chimneys(i + 1, h), x, y, .56)
    s.put(dusk, dusk.tent, .93, .36, .62); s.put(dusk, lambda: dusk.wheel(12), .82, .82, .8, True); s.put(dusk, lambda: dusk.tent(.8, 'plum'), .99, .10, .6); s.put(dusk, dusk.belfry, -.12, -.99, .5); s.put(dusk, dusk.lantern, .30, -.96, .8)
    makers = [[(dusk, lambda i=i: dusk.puff(i), .5) for i in range(3)] + [(dusk, dusk.lantern, .7), (dusk, dusk.soft, .5)], [(dusk, lambda i=i: green.rock(i, 'brick'), .5) for i in range(2)], [(dusk, lambda i=i: dusk.crystal(i, .8), .5) for i in range(2)]]
    makers[1] = [(green, lambda i=i: green.rock(i, 'brick'), .5) for i in range(3)]
    def free(i, j, x, y):
        if sea[i, j] or sea[i + 3, j] or np.hypot(x, y + .12) < .34: return None
        return 1 if hot[i, j] else 2 if cold[i, j] else 0
    scatter(s, 7, 18, .22, makers, free); return s.finish('f0a0c0')


def low_tide():
    """A planet with an empty sea: the old shore stands high above it, and a last pool is left in the middle."""
    s = Ball(36, 37); deep = s.near(-.08, -.10, .80) + (s.high - .5) * .7; floor = deep > .60; step = (deep > .50) & ~floor; pool = s.near(-.02, -.46, .20) + (s.fine - .5) * .3 > .5
    s.paint(s.on, ('4c8058', '60985c', '80b064', 'a8c474')); s.paint(step, ('c89c7c', 'dcb48c', 'f0d0a0', 'fce4b8')); s.paint(floor, ('b0987c', 'c8b08c', 'dcc89c', 'ecdcb0'))
    ice = (s.near(.86, .10, .34) > .5); s.paint(ice, ('80a8d0', '9cc4e4', 'b8dcf0', 'd8f4fc')); ripple = floor & (np.abs(np.sin((s.y * 46 + 5 * np.sin(s.x * 6) + 20 * s.high) / 2.4)) < .20); s.a[ripple, :3] *= .87
    for m, c in ((floor | step, '7c5c58'), (floor, 'a88870')):                 # the edges of the steps, seen from below
        e = ~m & s.on & (np.roll(m, 1, 0) | np.roll(m, 2, 0)); q = m & (np.roll(~m, 1, 0) | np.roll(~m, 2, 0)) & s.on; s.a[q, :3] = rgb(c) / 255
    s.paint(pool, ('4498b4', '70bcd4', '78ccd4', 'b8f0ec')); s.light()
    s.put(low, low.lighthouse, -.62, .78, .70); s.put(low, low.turtle, -.06, 1, .60); s.put(low, lambda: low.crane(1.), .46, .89, .56); s.put(low, low.frozen, .95, .30, .52); s.put(low, lambda: low.boat('storm'), -.95, .30, .56); s.put(low, lambda: low.boat('hull', 1., 24), -.99, -.10, .56)
    s.put(low, lambda: low.boat('coral', .9, -20), -.44, .12, .52); s.put(low, lambda: low.basin(1), .34, .32, .5); s.put(low, low.tub, -.02, -.52, .46); s.put(low, low.anchor, .44, -.40, .8); s.put(low, lambda: low.mast(26), .96, -.28, .6); s.put(low, lambda: low.mast(20), .87, -.48, .6)
    for i, (x, y) in enumerate(((.99, -.12), (.93, -.36), (.80, -.60))): s.put(low, lambda i=i: low.cloud(i, .7), x, y, .55)
    makers = [[(green, lambda i=i: green.tree(i, 'deep'), .55) for i in range(3)] + [(green, lambda: green.pine(1), .55)], [(low, lambda i=i: low.stones(i), .6) for i in range(2)] + [(low, lambda i=i: low.weed(i), .6) for i in range(2)] + [(low, lambda i=i: low.coral(i), .6) for i in (1, 2)], [(low, lambda: low.floe(1), .6)]]
    def free(i, j, x, y):
        if step[i, j] or pool[i, j] or np.hypot(x - .02, y + .12) < .22: return None
        return 2 if ice[i, j] else 1 if floor[i, j] else 0
    scatter(s, 9, 26, .19, makers, free); return s.finish('a8f0e0')


def the_depot():
    """A planet full of shelves, tied up like a parcel, with a label on its string. The mist around it never lifts."""
    s = Ball(26, 51); up = np.arcsin(np.clip(s.y * .97 + s.n[..., 2] * .24, -1, 1)) * 6 + 20; row = np.floor(up); turn = np.arctan2(s.x, s.n[..., 2] * .97 - s.y * .24) * 5.2 + row * .37 + 40; col = np.floor(turn)
    luck = np.abs(np.sin(row * 12.9898 + col * 78.233) * 43758.5453) % 1; high, wide = up - row, turn - col; s.paint(s.on, ('7a859c', '909cb0', 'a8b4c4')); inside = s.on & (high > .20) & (wide > .16)
    s.a[inside, :3] = rgb('262c48') / 255                                                                      # shelves all the way round, and a crate in most of them
    for a, b, c in ((0, .34, 'b08c60'), (.34, .56, '8494b0'), (.56, .72, 'd8b47c'), (.72, .80, '58a8a8')): m = inside & (luck >= a) & (luck < b); s.a[m & (high < .72), :3] = rgb(c) / 255; s.a[m & (high >= .72) & (high < .84), :3] = np.clip(rgb(c) * 1.25, 0, 255) / 255
    way = s.on & (np.abs(s.y - .10 - .34 * np.sin(s.x * 3.4 + .4)) < .06); s.a[way, :3] = rgb('dc3c3c') / 255; s.a[np.roll(way, 1, 0) & ~way & s.on, :3] = rgb('7c2438') / 255
    s.light()
    s.put(depot, lambda: depot.parcel(False), .10, .99, .47); s.put(depot, depot.door, -.88, .52, .50); s.put(depot, lambda: depot.dreams(True), .90, .50, .45); s.put(depot, lambda: depot.barrel(False), .96, -.24, .45); s.put(depot, lambda: depot.last(False), -.62, -.99, .42)
    for i, (x, y) in enumerate(((-.42, .90), (.58, .82), (-.98, .02), (.99, .12), (-.80, -.60), (.74, -.68))): s.put(depot, lambda i=i: depot.row(i + 1, 2 + i % 2, 5.5 + i % 3), x, y, .44)
    return s.finish('d8e4f4')


def whitecap():
    """A summer resort that has been snowed in: the beach still looks out below, and one spot on it is green."""
    s = Ball(34, 83); sea = s.high < .47; s.paint(s.on, ('88a8dc', 'a8c4ec', 'c4dcf6', 'e0f0fe', 'f8fcff')); s.paint(sea & (s.y < .62), ('4c94bc', '64b0cc', '8cd0dc', 'b4e8ec')); s.edge(sea & (s.y < .62), 'f8ffff'); beach = ~sea & (s.high < .50) & (s.y < .62); s.paint(beach, ('d8b080', 'f0d09c', 'fce8bc'))
    m = s.near(.42, .30, .21) > .5; s.paint(m, ('2c6c48', '4c9c50', '90cc5c')); s.edge(m, '1c4c44')
    trail = s.on & (np.abs(s.y - .02 - .26 * np.sin(s.x * 3.1 + 2.2)) < .034); s.a[trail, :3] = rgb('ffffff') / 255; s.a[np.roll(trail, 1, 0) & ~trail & s.on, :3] = rgb('8098c4') / 255
    s.light(); a = august; s.put(a, lambda: a.glasshouse(True), .42, .30, .62); s.put(a, a.parlour, .02, .99, .64); s.put(a, lambda: a.shade('aqua', 1), -.34, -.40, .86); s.put(a, lambda: a.shade('candy', 2), .10, -.62, .82); s.put(a, a.slide, -.99, -.10, .62); s.put(a, lambda: a.stall('wool', 1), -.22, .34, .66)
    for i, (x, y, k) in enumerate(((-.84, .56, .74), (-.62, .80, .66), (-.38, .93, .58))): s.put(a, lambda i=i: a.door(('aqua', 'candy', 'post')[i], 1.), x, y, k)
    for i, (x, y) in enumerate(((.62, .80), (.86, .52), (.99, -.16), (-.66, .24), (.70, -.72), (-.72, -.70), (.26, .66))): s.put(a, lambda i=i: a.fir(i), x, y, .8)
    return s.finish('e8f4ff')


BOW = ('.ooo.....ooo.', 'olmmo...ommlo', 'omoomo.omoomo', 'omoommommoomo', 'ommmmolommmmo', '.ooomdmdmooo.', '...omoooomo..', '..odo...odmo.', '..oo.....ooo.')


def parcel():
    """A small world tied up like a parcel: its two roads cross, and where they meet there is a bow."""
    s = Ball(33, 91); s.free = True; s.paint(s.on, ('4c7058', '6c8c5c', '98a864', 'c4b870', 'e8d490')); w = s.on & (s.high < .36); s.paint(w, ('3c6c9c', '5890b4', '88bccc')); s.edge(w, '3c5048'); z = np.sqrt(np.clip(1 - s.d ** 2, 0, 1))
    for q in (np.abs(s.x - .10 - .30 * z), np.abs(s.y + .06 - .34 * z)):
        for r, c in ((.085, '4c3c48'), (.062, 'e0c094')): s.a[s.on & (q < r), :3] = rgb(c) / 255
        s.a[s.on & (q < .012) & (np.floor((s.x + s.y) * 12) % 2 == 0), :3] = rgb('8c6c5c') / 255
    s.light(); a = rounds; s.put(a, lambda: a.bakery(True), -.44, .20, .56); s.put(a, lambda: a.cave(True), .66, .02, .40); s.put(a, a.checkered, .05, .99, .52); s.put(a, a.number, -.40, -.46, .62); s.put(a, lambda: a.hill(True), .72, .66, .5)
    for i, (x, y) in enumerate(((-.90, .42), (-.97, -.10), (-.66, .74), (.02, -.80), (.52, -.66), (-.74, -.62))): s.put(a, lambda i=i: a.tree(i, ('grove', 'autumn')[i % 2]), x, y, .62)
    img = s.finish('ffe0b0'); y, x = s.m - 17, s.m + 5
    for j, row in enumerate(BOW):
        for i, q in enumerate(row):
            if q != '.': img[y + j, x + i] = (*rgb(dict(o='3c2434', d='b87420', m='f0b838', l='fff0a0')[q]), 255)
    return img


def two_skies():
    """A planet that nobody has finished. Half of it is still paper with a few lines of ink, the other half has got a color that is found nowhere else."""
    s = Ball(33, 97); s.free = True; e = s.x + .22 * np.sin(s.y * 5) + .10 * np.sin(s.y * 13 + 1) - .04; left = s.on & (e < 0); s.paint(s.on, ('58425a', '765f76', '92808e', 'a79fa0', 'b2bfa8')); keep = s.a.copy(); s.paint(s.on, ('dcd0c0', 'ece4d2', 'f6f0e2', 'fffcf4')); s.a[~left] = keep[~left]; s.a[s.on & (np.abs(e) < .035), :3] = rgb('40304a') / 255
    for y in np.arange(-.8, .95, .17): m = left & (np.abs(s.y - y - .035 * np.abs(np.sin(s.x * 15 + y * 9))) < .018) & (np.sin(s.x * 6 + y * 23) > -.1); s.a[m, :3] = rgb('6c6068') / 255
    s.light(); a = bay_map; s.put(a, lambda: a.lighthouse(1, None), -.42, .62, .62); s.put(a, a.boat, -.62, -.34, .62); s.put(a, lambda: a.flag(True), .50, .70, .56)
    for i, (x, y) in enumerate(((.92, .30), (.70, .22), (.44, .10), (.84, -.12), (.58, -.20), (.30, -.34), (.66, -.52))): s.put(a, lambda i=i: a.casita(4.4, 5 + i % 3, ('bay almost', 'bay pale', 'bay deep')[i % 3], ('bay deep', 'bay almost', 'bay pale')[i % 3], i), x, y, .74)
    return s.finish('e8e0f0')


def guffaw():
    """A planet striped like a circus ball, with a face: two round ponds, and a road for a mouth that does not know yet whether it may smile. The tent sits on it like a party hat."""
    s = Ball(33, 103); s.free = True; lon = np.arctan2(s.x, np.sqrt(np.clip(1 - s.d ** 2, 0, 1)) + 1e-6); up = np.clip((s.y + 1) / 2, 0, 1); k = np.floor((lon + .24 * (up - .5) + 3.1416) / .5236).astype(int)
    s.paint(s.on, ('58986c', '78b478', '9ccc80', 'c0e08c')); s.paint(s.on & (k % 2 == 0), ('c89838', 'e0b84c', 'f4d46c', 'fce89c'))
    for x in (-.34, .30): m = np.hypot(s.x - x, (s.y - .16) * .86) < .125; s.a[s.on & (np.hypot(s.x - x, (s.y - .16) * .86) < .165), :3] = rgb('f8f0d0') / 255; s.a[m, :3] = rgb('3c6c94') / 255; s.a[m & (s.y > .2) & (s.x < x), :3] = rgb('b4ecf0') / 255
    q = s.y + .30 - np.where(s.x > .1, .55 * (s.x - .1) ** 1.6 if False else .62 * np.clip(s.x - .1, 0, 1) ** 1.4, 0); m = np.abs(s.x + .02) < .44; s.a[s.on & m & (np.abs(q) < .062), :3] = rgb('5c4c60') / 255; s.a[s.on & m & (np.abs(q) < .034), :3] = rgb('fff4d0') / 255
    s.light(); a = fair; s.put(a, lambda: a.tent(1.), -.06, .99, .62); s.put(a, lambda: a.shop(0), .80, .60, .74); s.put(a, lambda: a.shop(3), .97, .22, .70); s.put(a, lambda: a.tent(.62, 'g mint'), -.74, .66, .72); s.put(a, lambda: a.stall('g plume'), -.97, .16, .8)
    for i, (x, y) in enumerate(((-.62, -.62), (.66, -.66), (.06, -.90), (-.86, -.34), (.88, -.30))): s.put(a, lambda i=i: a.tree(i), x, y, .62)
    return s.finish('fff0c0')


def envelope():
    """A planet folded like a letter: two flaps meet in its middle, there is a stamp on it, and on its top lies the shell in which all the mail is kept."""
    s = Ball(33, 109); s.free = True; s.paint(s.on, ('b89c78', 'd4bc90', 'ecd8b0', 'fcf0d0')); z = np.sqrt(np.clip(1 - s.d ** 2, 0, 1)); lon = np.arctan2(s.x, z + 1e-6) / 1.5708; lat = s.y + .10 * z
    flap = lat + .12 - .62 * np.abs(lon); s.a[s.on & (flap > 0), :3] *= np.array([.95, .98, 1.0]); s.a[s.on & (np.abs(flap) < .040), :3] = rgb('7c6470') / 255; s.a[s.on & (flap < -.04) & (flap > -.09), :3] = rgb('fff8e4') / 255
    m = s.on & (lat < -.2) & (np.abs(lat + .80 - .46 * (1 - np.abs(lon))) < .026) & (np.abs(lon) > .12); s.a[m, :3] = rgb('a88c84') / 255
    band = s.on & (s.y < -.70); s.a[band, :3] = rgb('4c74a8') / 255; s.a[band & (np.floor((lon * 9 + s.y * 5)) % 2 == 0), :3] = rgb('fff4d8') / 255; s.edge(band, '6c5470')
    p, q = np.abs(lon - .46) / .17, np.abs(s.y - .02 + .10) / .20; m = s.on & (np.maximum(p, q) < 1); s.a[m, :3] = rgb('fffcf0') / 255; s.a[m & (np.maximum(p, q) < .74), :3] = rgb('4c8c84') / 255; s.a[m & (np.hypot(p, q) < .42), :3] = rgb('f0c45c') / 255; s.edge(m, '6c5470')
    s.light(); a = office; s.put(a, lambda: a.shell(True), -.10, .99, .34); s.put(a, lambda: a.lounge(''), .74, .66, .36)
    for i, (x, y) in enumerate(((-.70, .74), (-.88, .46), (-.97, .10), (.96, .28), (-.50, .88))): s.put(a, lambda i=i: a.tree(i, ('p leaf', 'p deep')[i % 2]), x, y, .62)
    return s.finish('fff0d0')


def postcards(over=False):
    """A planet that somebody has stuck together from postcards. On each of them it is another hour, and a trail of silver ties them up like a parcel. over: it has rained."""
    s = Ball(33, 117); s.free = True; z = np.sqrt(np.clip(1 - s.d ** 2, 0, 1)); lon = np.arctan2(s.x, z + 1e-6) + .10 + .10 * s.y; lat = np.arcsin(np.clip(s.y, -1, 1)) - .10 + .06 * s.x
    for card, pal in ((( -1, 1), ('5c9c54', '80bc60', 'acd474', 'd8ec94')), ((1, 1), ('1458b8', '1c80dc', '34b0e8', '74dcec')), ((1, -1), ('443c74', '64508c', '8c6c98', 'b88ca0')), ((-1, -1), ('b87470', 'd8947c', 'f0b888', 'fcd8a4'))): m = (lon * card[0] >= 0) & (lat * card[1] >= 0); s.paint(s.on & m, pal)
    m = s.on & (lon > 0) & (lat > 0) & (lat < .30 + .10 * np.sin(lon * 5)); s.a[m, :3] = rgb('f8dca0') / 255; m = s.on & (lon < 0) & (lat > 0) & (np.abs(lon + .52 + .12 * np.sin(lat * 6)) < .10); s.a[m, :3] = rgb('f0d0a0') / 255
    m = s.on & (np.hypot(lon - .62, (lat + .50) * 1.2) < .30); s.a[m, :3] = rgb('d8a48c') / 255; m = s.on & (np.hypot(lon - .62, (lat + .50) * 1.2) < .14); s.a[m, :3] = rgb('fce8b8') / 255
    if over: t = np.clip((s.high - .48) * 7, 0, .85)[..., None]; s.a[s.on, :3] = (s.a[..., :3] * (1 - t) + rgb('f8f4e8') / 255 * t)[s.on]
    seam = np.minimum(np.abs(lon), np.abs(lat)); along = np.where(np.abs(lon) < np.abs(lat), lat, lon); m = s.on & (seam < .070 + .022 * np.sin(along * 34)); s.a[m, :3] = rgb('fffaec') / 255; m = s.on & (seam < .016); s.a[m, :3] = rgb('b8a4b4') / 255
    q = lat + .34 * np.sin(lon * 1.7 + .5) + .06; m = s.on & (np.abs(q) < .085); s.a[m, :3] = rgb('6c5c84') / 255; m = s.on & (np.abs(q) < .055); s.a[m, :3] = rgb('f0f4ff') / 255
    s.light(); a = cards; s.put(a, lambda: a.office(over), .04, .99, .54); s.put(bay_map, lambda: bay_map.lighthouse(-.9, None), .74, .66, .50); s.put(a, a.gate, -.72, .69, .56); s.put(a, lambda: a.hut('y navy'), .93, .34, .62)
    for i, (x, y) in enumerate(((-.94, .30), (-.99, .02))): s.put(green, lambda i=i: green.house(('y butter', 'y mint')[i], 'y tile'), x, y, .56)
    for i, (x, y) in enumerate(((.98, -.10), (.93, -.36))): s.put(green, lambda i=i: green.house(('y wall', 'y butter')[i], 'y teal'), x, y, .56)
    s.put(green, lambda: green.tree(1, 'y leaf'), -.86, .50, .56); return s.finish('fff0d8')


def halves(over=False):
    """A ball with a line exactly in its middle: a hedge from pole to pole, and both halves are the same one. Before somebody disagrees it is grey. over: afterwards."""
    s = Ball(34, 131); s.free = True; s.high, s.fine = (np.where(s.x < 0, q, q[:, ::-1]) for q in (s.high, s.fine)); u = np.abs(s.x); sea = (s.high < .36) & (u > .16); s.paint(s.on, ('5c9c68', '74b470', '94c878', 'b8dc8c')); s.paint(sea, ('4c90b0', '68acc4', '90ccd4', 'c0e8e4'))
    stripe = s.on & ~sea & (np.sin(s.y * 34) > .1); s.a[stripe, :3] = np.clip(s.a[stripe, :3] * 1.07, 0, 1); field = s.on & ~sea & (np.hypot(u - .52, (s.y + .28) * 1.5) < .22); s.paint(field, ('c8a850', 'e4c868', 'f8e48c')); s.edge(~sea, 'f4ecc8')
    m = s.on & (u < .085); s.a[m, :3] = rgb('28685c') / 255; m = s.on & (u < .058); s.paint(m, ('44946c', '5cac74', '7cc07c')); m = s.on & (u < .05) & (np.floor(s.y * 23) % 3 == 0) & (np.floor(s.x * 40) % 2 == 0); s.a[m, :3] = rgb('fcf4f4') / 255
    s.light(); e = evenly; s.put(e, e.hall, 0, 1, .52); s.put(e, e.gates, 0, -.30, .40)
    for x, y, make, k in ((.36, .92, e.cottage, .56), (.84, .52, e.cottage, .56), (.66, .75, e.round_tree, .56), (.94, -.28, e.round_tree, .56), (.48, .30, e.cottage, .5), (.36, .08, e.fountain, .5), (.70, -.02, e.round_tree, .5), (.32, -.72, e.round_tree, .5), (.60, -.60, e.cottage, .5)):
        for k_ in (1, -1): s.put(green if make in (e.cottage, e.round_tree) else e, lambda make=make, k_=k_: make(-k_), x * k_, y, k)
    a = s.finish('d8f0e0')
    if not over: q = a[..., :3] / 255.; g = q @ np.array([.34, .54, .12]); g = .22 + .62 * g; dark_ = q.max(-1) < .16; a[..., :3] = (np.where(dark_[..., None], q, np.stack([g * .98, g, g * 1.06], -1)) * 255).clip(0, 255).astype(np.uint8)
    return a


def road(over=False):
    """One road around the whole ball, with a line of people on it that ends at an open tunnel. It is grey until somebody goes first. over: afterwards."""
    s = Ball(34, 143); s.free = True; sea = s.high < .34; s.paint(s.on, ('6ca070', '88b87c', 'a8d08c', 'c8e4a4')); s.paint(sea, ('5c94bc', '7cb0d0', '9cc8dc', 'c0e0ec')); s.edge(~sea, 'f4ecc8')
    lane = s.y + .16 - .20 * np.sin(s.x * 2.6 + .4); m = s.on & (np.abs(lane) < .13); s.a[m, :3] = rgb('6c6458') / 255; m = s.on & (np.abs(lane) < .095); s.a[m, :3] = rgb('f4e4bc') / 255; at_ = lambda x: .20 * np.sin(x * 2.6 + .4) - .16
    s.light(); e = smooth; s.put(e, e.summit, .05, .94, .46); s.put(e, e.landing, .92, .40, .5)
    for i, x in enumerate((-.76, -.54, -.32, -.10) if not over else (.24, .46, .68)): s.put(e, lambda i=i: e.someone(('s lilac', 's gold', 's mint', 's tent')[i % 4], (None, 's wood')[i % 2]), x, at_(x) - .03, .95)
    for x, y, m_ in ((-.62, .34, 's mint'), (-.30, .40, 's tent'), (-.74, -.42, 's lilac')): s.put(e, lambda m_=m_: e.tent(m_), x, y, .6)
    for i, (x, y) in enumerate(((.42, .52), (.62, .30), (-.40, -.62), (.10, -.66), (.52, -.52))): s.put(green, lambda i=i: smooth.fir(i) if i < 2 else green.tree(i, 'leaf', .8), x, y, .56)
    a = s.finish('e4ecd8')
    if not over: q = a[..., :3] / 255.; g = q @ np.array([.34, .54, .12]); g = .22 + .62 * g; dark_ = q.max(-1) < .16; a[..., :3] = (np.where(dark_[..., None], q, np.stack([g * .98, g, g * 1.06], -1)) * 255).clip(0, 255).astype(np.uint8)
    return a


def hushed(over=False):
    """One mountain on a ball of snow, so steep that it looks over the rim, with a single light high up on it. over: afterwards there are lanterns all the way down."""
    s = Ball(34, 173); s.free = True; s.paint(s.on, ('98acdc', 'b4c8ec', 'd4e0f4', 'f0f6fc')); cliff = s.on & (np.abs(s.y - .30 - .10 * np.sin(s.x * 6) - .04 * np.sin(s.x * 21)) < .10 + .03 * np.sin(s.x * 11)); s.paint(cliff, ('34407c', '445498', '6c80bc')); s.edge(~cliff & s.on, 'fcfeff', -1)
    road = s.on & (np.abs(s.x - .34 * np.sin(s.y * 6.4 + .4) * np.clip(1.1 - s.y, 0, 1)) < .055) & ~cliff & (s.y < .8); s.a[road, :3] = rgb('8494cc') / 255; s.light(.6); e = peak
    if over:
        for i, y in enumerate(np.linspace(-.82, .72, 9)):
            x = .34 * np.sin(y * 6.4 + .4) * min(1.1 - y, 1) + (.10, -.10)[i % 2]; d = np.hypot(s.x - x, s.y - y); m = s.on & (d < .11); s.a[m, :3] = s.a[m, :3] * .5 + rgb('ffc050') / 255 * .5; m = s.on & (d < .045); s.a[m, :3] = rgb('fff4c0') / 255
    s.put(e, lambda: e.summit(over), .02, .96, .66); s.put(e, lambda: e.hut_(over), -.66, .72, .52); s.put(e, lambda: e.hut_(over, 20), .74, .64, .52); s.put(e, e.bells_, -.98, -.10, .52); s.put(e, e.small_bell, .97, -.12, .50)
    for i, (x, y) in enumerate(((-.92, .32), (.95, .24), (-.62, -.78), (.66, -.76), (-.88, -.46), (.90, -.44), (.04, -.99))): s.put(e, lambda i=i: e.fir(i, .8), x, y, .56)
    return s.finish('d8e4fc')


def snowfield(over=0):
    """A ball of snow, and one track of footprints goes round it as a long S. over: how far one has followed it, from 0 to 3."""
    s = Ball(34, 181); s.free = True; s.paint(s.on, ('a0b0e0', 'bcccec', 'dce6f8', 'f6faff')); ice = s.on & ((((s.x - .30) / .52) ** 2 + ((s.y - .30) / .17) ** 2) < 1); s.paint(ice, ('60a0cc', '8cc4e0', 'b8e0f0')); s.light(.6); e = tracks
    way = lambda y: .56 * np.sin(y * 3.7); band = s.on & (np.abs(s.x - way(s.y)) < .13) & (np.abs(s.y) < .93); s.a[band, :3] = s.a[band, :3] * .3 + rgb('fcfeff') / 255 * .7
    for i, y in enumerate(np.linspace(-.86, .82, 15)): m = s.on & (np.hypot(s.x - way(y) - (.055, -.055)[i % 2], s.y - y) < .046); s.a[m, :3] = rgb('4458a8') / 255
    s.put(e, e.bottle_, -.02, .98, .74); s.put(e, lambda: e.car(lit=over > 0), -.80, .58, .56); s.put(e, lambda: e.boat('t teal', over > 1, 24, 1.2), .52, .22, .5)
    for i, (x, y) in enumerate(((.60, .78), (.78, .58), (.92, .34))): s.put(e, lambda i=i: e.house((1, 2, 3)[i], 1.1, over > 2, i == 1), x, y, .56)
    for on, x, y, r in ((over > 1, .50, .34, .20), (over > 2, .70, .56, .24), (over > 0, -.72, .52, .20)):
        if on: d = np.hypot(s.x - x, s.y - y); k = np.clip(1 - d / r, 0, 1)[..., None] * .6 * s.on[..., None]; s.a[..., :3] = s.a[..., :3] * (1 - k) + rgb('ffc860') / 255 * k
    for i, (x, y) in enumerate(((-.97, .16), (-.94, -.24), (.95, -.14), (.66, -.74), (-.56, -.80), (.10, -.98))): s.put(peak, lambda i=i: peak.fir(i, .8), x, y, .56)
    return s.finish('dce4fc')


def indoor(over=False):
    """A ball that somebody has wrapped in a quilt, and on top of it a house. over: afterwards its door has a gap."""
    s = Ball(34, 191); s.free = True; u, v = np.arctan2(s.x, np.sqrt(np.clip(1 - s.x ** 2 - s.y ** 2, .01, 1))) * 3.4 + 40.5, np.arcsin(np.clip(s.y, -1, 1)) * 3.4 + 40.5; c = (np.floor(u).astype(int) + 2 * np.floor(v).astype(int)) % 4; a, b = np.abs(u % 1 - .5), np.abs(v % 1 - .5)
    for i, pal in enumerate((('8c6cb0', 'a484c4', 'bca0d4'), ('e0b050', 'f0c868', 'f8dc90'), ('48988c', '64b0a0', '88c8b4'), ('d49870', 'e4b08c', 'f0c8a8'))): s.paint(s.on & (c == i), pal)
    e = s.on & (np.maximum(a, b) > .43); s.a[e, :3] = rgb('fcf4dc') / 255; e = s.on & (np.abs(np.maximum(a, b) - .30) < .035) & (np.floor((u + v) * 9) % 2 == 0); s.a[e, :3] = np.clip(s.a[e, :3] * 1.25, 0, 1)
    snow = s.on & (s.y > .56 + .07 * np.sin(s.x * 9)); s.paint(snow, ('b8c8ec', 'd8e4f8', 'f8fcff')); s.light(.7); s.put(indoors, lambda: indoors.cottage(over), .0, .92, .66)
    for i, (x, y) in enumerate(((-.58, .80), (.60, .78), (.80, .60))): s.put(peak, lambda i=i: peak.fir(i, .8), x, y, .56)
    s.put(indoors, indoors.dog, .02, -.10, .8); return s.finish('ffe8c8')


def yard(over=False):
    """A round yard with a wall, a furnace that one sees from afar, and seven hollows in the sand. over: afterwards, with flowers in five of them."""
    s = Ball(34, 157); s.free = True; s.paint(s.on, ('8c7c7c', 'a4948c', 'bcac9c', 'd0c4ac') if not over else ('749468', '8cac74', 'accc88', 'ccdca0')); e = np.hypot(s.x / .88, (s.y - .16) / .72); m = s.on & (e < 1); s.paint(m, ('c4a484', 'd8bc98', 'ecd4b0', 'fce8cc')); m = s.on & (np.abs(e - 1) < .08); s.a[m, :3] = rgb('5c343c') / 255; m = s.on & (np.abs(e - 1.0) < .045); s.a[m, :3] = rgb('bc8064') / 255
    s.light()
    for i, a in enumerate(np.linspace(-2.9, -.24, 7)):
        x, y = .62 * np.cos(a), .22 + .52 * np.sin(a); d = np.hypot((s.x - x) / 1.4, s.y - y); full = over and i in (2, 4); s.a[s.on & (d < .070), :3] = rgb('6c4844' if not over or full else '5c9454') / 255; m = s.on & (d < .040); s.a[m, :3] = rgb('ffc060' if full else '483038' if not over else ('f8a8c4', 'fff0a8')[i % 2]) / 255
    s.put(casting, lambda: casting.furnace_(over), .03, .97, .50); s.put(casting, casting.loft, -.64, .76, .42); s.put(casting, casting.slagheap, -.95, .22, .42); s.put(casting, casting.crane_, .76, .62, .44)
    for i, (x, y) in enumerate(((-.90, -.36), (.95, -.16), (-.52, -.76), (.56, -.74), (.10, -.90))): s.put(green, lambda i=i: green.tree(i, 'y tree' if over else 'y deep', .8), x, y, .56)
    return s.finish('ffe0b8')


def flotilla(over=False):
    """Three ships that lie so close together that one takes them for a planet: below them only clouds, and a gangway from each to the next. over: they have got light in every window."""
    import agreeable, map_ships as m, needle
    s = Ball(33, 151); s.free = True; s.paint(s.on, ('5c94c4', '7cb4d8', 'a4d0e8', 'c8e4f0')); s.paint(s.on & (s.high > .5), ('b8cce4', 'dce8f0', 'f8f8f4', 'ffffff')); s.edge(s.on & (s.high > .5), '88a8cc'); s.light(); cut_ = lambda a, ox, oy, k: (lambda: m.shrunk(a, ox, oy, k))
    pics = ((cut_(needle.picture(lit=tuple(range(15)) if over else ())[0], needle.OX, needle.H - needle.OY, 6), -.02, .66), (cut_(ship.finish(ship.ship(ship.ALL, turn=0, words=False, legs=False)), 150, 162, 8), -.52, -.14), (cut_(agreeable.finish(agreeable.agreeable(lean=0., legs=False, open_=False)), agreeable.OX, agreeable.H - agreeable.OY, 9), .46, -.44))
    for make, x, y in pics:
        im, ox, oy = make(); s_put(s, im, ox, oy, x, y)
    for (x0, y0), (x1, y1) in (((-.44, .28), (-.34, .62)), ((-.18, -.02), (.18, -.16))):
        for t in np.linspace(0, 1, 40): d = np.hypot(s.x - x0 - (x1 - x0) * t, s.y - y0 - (y1 - y0) * t + .06 * np.sin(np.pi * t)); s.a[d < .032, :3] = rgb('d8a868') / 255
    return s.finish('e0f0ff')


def s_put(s, im, ox, oy, x, y):
    """A finished small picture on the ball, its foot at x, y."""
    h, w = im.shape[:2]; r = (s.on.any(0).sum()) / 2; X, Y = int(round(s.m + x * r - ox)), int(round(s.m - y * r - oy))
    for v, u in zip(*np.nonzero(im[..., 3])):
        if 0 <= Y + v < s.a.shape[0] and 0 <= X + u < s.a.shape[1]: s.a[Y + v, X + u] = (*(im[v, u, :3] / 255.), 1)


PLANETS = acts.merged('PLANETS') | dict(inside=indoor, inside_1=lambda: indoor(True), tracks=snowfield, **{f'tracks_{i}': (lambda i=i: snowfield(i)) for i in (1, 2, 3)}, hushmount=hushed, hushmount_1=lambda: hushed(True), yard=yard, yard_1=lambda: yard(True), ships=flotilla, ships_1=lambda: flotilla(True), smooth=road, smooth_1=lambda: road(True), evenfield=halves, evenfield_1=lambda: halves(True), yesterday=postcards, yesterday_1=lambda: postcards(True), post=envelope, guffaw=guffaw, bay=two_skies, august=whitecap, rounds=parcel, depot=the_depot, green=green_world, dusk=long_dusk, low=low_tide)


# ---- what nobody knows yet, and everything small

def veil(r, seed, extra):
    """A dark ball. The outline makes one curious and says nothing."""
    s = Ball(r, seed); s.paint(s.on, ('1c1a40', '222048', '282650', '2e2c5a'))
    for _ in range(3):                                                        # a few craters or spots
        g = np.random.default_rng(seed + _); m = s.near(g.uniform(-.6, .6), g.uniform(-.6, .6), g.uniform(.12, .24)) > .5; s.a[m & s.on, :3] *= .8; s.edge(m, '3a3868')
    d = s.n @ SUN; s.a[s.on & (d > .62), :3] *= 1.35; s.a[s.on & (d < .05), :3] *= .72; rim = s.on & (s.d > 1 - 1.6 / r) & (s.n[..., :2] @ SUN[:2] > .2); s.a[rim, :3] = rgb('6c6ca8') / 255
    if extra == 'moon': m = np.hypot(s.x + 1.18, s.y - .78) < .2; s.a[m] = (*(rgb('2e2c5a') / 255), 1); s.a[m & (np.hypot(s.x + 1.21, s.y - .75) > .2)] = (*(rgb('6c6ca8') / 255), 1)
    if extra == 'ring':
        u, v = s.x * .94 + s.y * .34, -s.x * .34 + s.y * .94; e = np.hypot(u, v * 4.2); m = (e > 1.28) & (e < 1.62) & ((v < 0) | ~s.on); s.a[m] = (*(rgb('3a3868') / 255), 1); s.a[m & (e > 1.52)] = (*(rgb('5c5c98') / 255), 1)
    s.air('6c6ca8'); s.a[(s.a[..., 3] > 0) & (s.a[..., 3] < 1)] = 0; return np.round(np.clip(s.a, 0, 1) * 255).astype(np.uint8)


VEILS = dict(plain=(32, 3, None), large=(36, 21, None), ring=(25, 5, 'ring'), moon=(25, 8, 'moon'), small=(19, 12, None))


def vessel():
    """The Tiebreaker in flight, all in one piece."""
    img = ship.finish(ship.ship(ship.ORDER, turn=0, legs=False, words=False)); b = build.crop(img); im = Image.fromarray(img[b[1]:b[3], b[0]:b[2]]); k = 44 / im.width
    a = np.array(im.resize((44, round(im.height * k)), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); a[..., :3] = np.clip((a[..., :3].astype(float) - 110) * 1.3 + 122, 0, 255); a = np.pad(a, ((1, 1), (1, 1), (0, 0))); m = a[..., 3] > 0
    out = ~m & (np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)); a[out] = (*hexc('181230'), 255); return a


def moon():
    """There were two of them until a bird sold one."""
    s = Ball(9, 6); s.paint(s.on, ('b0a8c8', 'ccc4d8', 'e8e0e4', 'fff8ec')); m = s.near(-.2, .2, .4) > .5; s.a[m & s.on, :3] *= .84; s.light(); s.air('ffffff'); s.a[s.a[..., 3] < 1] = 0; return np.round(s.a * 255).astype(np.uint8)


def sky():
    """A clear night. The stars are dense where the planets do not lie, and nothing hangs in between."""
    yy, xx = np.mgrid[0:H, 0:W].astype(float); n = noise(H, W, 90, 3, 5); t = np.clip((yy / H) * 1.6 + (n - .5) * 1.6 + .3, 0, 2.99)
    pal = np.array([hexc(c) for c in ('0c0a22', '100e2c', '151236')], float); a = pal[t.astype(int)]; r = np.random.default_rng(2)
    band = np.exp(-((yy - 40 - xx * .42 + (n - .5) * 60) / 26) ** 2)          # the milky way: only many small stars
    for _ in range(1500):
        x, y = int(r.integers(W)), int(r.integers(H))
        if r.random() < .16 + .84 * band[y, x]: a[y, x] = hexc(('3a3868', '4c4a80', '6462a0', '8884c0')[int(r.integers(4) * r.random() + r.random())])
    for _ in range(64):
        x, y = int(r.integers(2, W - 2)), int(r.integers(2, H - 2)); c = rgb(('fff4d0', 'd0e4ff', 'ffd0c0')[int(r.integers(3))]); a[y, x] = c
        if r.random() < .28: a[y - 1:y + 2, x] = c * .55; a[y, x - 1:x + 2] = c * .55; a[y, x] = 255
    for i, (x, y, q) in enumerate(((8, 190, 1.2), (24, 193, .7), (40, 186, .5), (306, 186, 1.3), (290, 192, .8), (274, 190, .5), (313, 168, .5), (196, 190, .6), (210, 193, .4))):   # broken stone along the edge
        c = Canvas(40, 40, 20, 20, yaw=20 + 40 * i, pitch=20); c.hull((0, 0, 0), crag(i + 3, 9 * q, 7 * q, 8 * q), 'slate'); img = c.finish(green.MATS, front=1)[0]; m = img[..., 3] > 0
        for v, u in zip(*np.nonzero(m)):
            if 0 <= y - 20 + v < H and 0 <= x - 20 + u < W: a[y - 20 + v, x - 20 + u] = img[v, u, :3] * .62
    return np.dstack([a, np.full((H, W), 255.)]).astype(np.uint8)


def main():
    known = acts.built(PLANETS); pics = [('planet', k, f()) for k, f in PLANETS.items() if k in known] + [('veil', k, veil(*v)) for k, v in VEILS.items()] + [('', 'chartShip', vessel()), ('', 'chartMoon', moon())]
    boxes = [build.crop(p) for _, _, p in pics]; at, high = build.pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], W); sheet = np.zeros((H + high, W, 4), np.uint8); sheet[:H] = sky(); rows = []
    for (kind, name, p), b, (x, y) in zip(pics, boxes, at):
        w, h = b[2] - b[0], b[3] - b[1]; sheet[H + y:H + y + h, x:x + w] = p[b[1]:b[3], b[0]:b[2]]; rows.append((kind, name, x, H + y, w, h, b[0] - p.shape[1] // 2, b[1] - p.shape[0] // 2))
    if len(sys.argv) > 1: Image.fromarray(sheet).resize((W * 3, (H + high) * 3), Image.NEAREST).save(sys.argv[1]); return
    build.save(sheet, 'chart')
    line = lambda r: '{X: %d, Y: %d, W: %d, H: %d, Left: %d, Top: %d}' % r[2:]
    go = ['// Code generated by art/chart.py. DO NOT EDIT.', '', 'package main', '', '// The sky of the star chart is painted half as large as it is shown. What moves in', '// front of it lies below it in the same file.', f'const chartSky = {H}', '',
          '// chartPlanets are the planets, measured from their middles.', 'var chartPlanets = map[string]frame{'] + [f'\t"{r[1]}": {line(r)},' for r in rows if r[0] == 'planet'] + ['}', '',
          '// chartVeils are the planets that nobody knows.', 'var chartVeils = map[string]frame{'] + [f'\t"{r[1]}": {line(r)},' for r in rows if r[0] == 'veil'] + ['}', ''] + [f'var {r[1]} = frame{line(r)}\n' for r in rows if not r[0]]
    open(f'{HERE}/../chartart.go', 'w').write('\n'.join(go))


if __name__ == '__main__': main()
