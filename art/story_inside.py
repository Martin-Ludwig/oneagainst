"""The stills of the twenty-ninth act: a soup for two, a house that everybody is in, and a door that stays open a little.

She does not lock anybody up, she tucks them in. So everything here is soft and warm, and only the gap in the door is cold and bright."""
from story_giant import *
from story_peak import dark_lighthouse, _folk, outside, hook_, hut_room
from story_yard import smith
from story_after import CLOTHES, on_the_line
from story_carriage import paper_
from story_moor import small_table
import armchair, bedding, emil, fenna, hush, nightmayor, sausage, scene_inside as SI, scene_yard, tailorsdoll, village, waterbottle

story_evenfield.MATS |= {k: v for m in (SI.HOUSE, scene_yard.YARD) for k, v in m.items() if k not in story_evenfield.MATS}
WARMTH, COOL, DIM_ = np.array([1.06, .96, .88], np.float32), np.array([.80, .90, 1.08], np.float32), np.array([.62, .60, .78], np.float32)


def dog(an='front', i=0, **kw): return foe(sausage, an, i, **kw)
def fen(an='idle', i=0, **kw): return foe(fenna, an, i, **kw)
def trader(): return village.someone('green', 'linen', 'ginger', 'ginger', 'cloth')
def lookout(look='calm'): return _folk(coat='navy', hat='navy', build='tall', hair='silver', look=look)
def anvil_(): return prop(scene_yard.anvil, 1)
def under(n): return foe(bedding, ('one', 'two', 'three')[n - 1])
def room(name='carpet', show=None, **kw): return f32(place(name, rays=.3, show=show or NONE, **kw))


def sprite_of(fn, *a, k=1, box=None):
    """What a place paints into its far picture, cut out so that it can stand in a still. box: which part of it."""
    A, B_ = np.zeros((SI.H, SI.W, 3), np.float32), np.ones((SI.H, SI.W, 3), np.float32); fn(A, *a); fn(B_, *a); al = 1 - np.abs(B_ - A).mean(-1); im = np.dstack([np.clip(A / np.maximum(al, .01)[..., None], 0, 1) * 255, np.where(al > .9, 255, 0)]).astype(np.uint8)
    x0, y0, x1, y1 = box; return im[y0:y1, x0:x1], (x1 - x0) // 2, y1 - y0


def tram_(): return sprite_of(SI.tram, 300, 230, 1.2, box=(210, 60, 420, 236))


def steam(s, x, y, n, k=4):
    """Steam in soft curls. n: how much is left of it, from 0 to 3."""
    yy, xx = grid(); X, Y = xx // k * k, yy // k * k
    for i in range(int(n)): h = 34 + 12 * n; t = clip((y - Y) / h); m = (np.abs(X - x - (i - (n - 1) / 2) * 16 - 6 * np.sin(Y / 9 + i * 2)) < 5.4 * (1 - t) + 1) & (Y < y) & (Y > y - h); s.a[m] = s.a[m] * .45 + hx('fff4e0') * .55
    return f32(s)


def pot(s, x, y, n=0, k=1.):
    """Her pot. y is the plate of the stove."""
    yy, xx = grid(); X, Y = xx // 4 * 4 + 2, yy // 4 * 4 + 2; w, h = 34 * k, 34 * k; m = (np.abs(X - x) < w + 4) & (Y > y - h - 4) & (Y < y + 2); s.a[m] = hx('241c34'); m = (np.abs(X - x) < w) & (Y > y - h) & (Y < y); s.a[m] = ramp(clip(.75 - (X - x + w) / (2.4 * w)), [(0, '6c3428'), (.6, 'b4643c'), (1, 'f0a868')])[m]
    rect(s, x - w - 4, y - h - 4, x + w + 4, y - h + 4, 'f4c088'); [rect(s, x + d * (w + 8) - 4, y - h * .7, x + d * (w + 8) + 4, y - h * .4, '241c34') for d in (-1, 1)]; f32(s); return steam(s, x, y - h - 6, n)


def bowl(s, x, y, k=1., col='34a49c', full=True, plate=False, down=False):
    """A bowl from the side. down: washed, and it stands on its rim to dry."""
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; v = (y - Y) / (26 * k); v = 1 - v if down else v; w = 30 * k * np.sqrt(clip(.18 + .82 * v)); m = (np.abs(X - x) < w + 3) & (Y > y - 26 * k - 3) & (Y < y + 3); s.a[m] = hx('241c34'); m = (np.abs(X - x) < w) & (v > 0) & (v < 1); s.a[m] = (hx(col) * (1.24 - .5 * clip((X - x) / (60 * k) + .5))[..., None])[m]; q = m & (np.abs(v - .74) < .09); s.a[q] = hx('fff4dc')
    if not down: q = (np.hypot((X - x) / (30 * k), (Y - y + 26 * k) / (7 * k)) < 1); s.a[q] = hx('d8803c' if full else '1c5c60'); e = q & (np.hypot((X - x) / (26 * k), (Y - y + 26 * k) / (5 * k)) > 1); s.a[e] = hx('fff4dc')
    if plate: q = np.hypot((X - x) / (38 * k), (Y - y + 28 * k) / (8 * k)); s.a[q < 1.12] = hx('241c34'); s.a[q < 1] = hx('ece4ec'); s.a[(q < .66)] = hx('c8bcd0'); s.a[(q < .60) & (Y < y - 27 * k)] = hx('fffaf8')
    return f32(s)


def table_edge(s, y=286, col=('5c3430', 'b0744c', 'e0ac74')):
    """The table from quite near, as wide as the picture."""
    yy, xx = grid(); n = noise(480, 640, 30, 3, 5) - .5; m = yy > y; s.a[m] = ramp(clip(.86 - (yy - y) / 130 + .14 * n + .08 * np.sin(xx / 60 + 7 * np.floor((yy - y) / 26))), [(0, col[0]), (.5, col[1]), (1, col[2])])[m]; s.a[m & ((yy - y) % 26 < 2)] *= .7; rect(s, 0, y, 640, y + 4, 'f4cc94'); return f32(s)


def flipped(s): s.a = s.a[:, ::-1].copy(); return s


def glimpse(s, x, y, n, r=48):
    """The kitchen through a round window: nobody is at the stove, and there is less steam every time."""
    yy, xx = grid(); X, Y = xx // 4 * 4 + 2, yy // 4 * 4 + 2; d = np.hypot(X - x, Y - y); s.a[d < r + 14] = hx('241c34'); m = d < r + 10; s.a[m] = ramp(clip(.7 - (Y - y) / r * .4), [(0, '8c5820'), (1, 'fcdc80')])[m]; t = Stage(); f32(t); t.a[:] = ramp(clip(.5 + .3 * (Y - y) / r), [(0, '6c4444'), (1, 'd08c5c')]); f32(t); rect(t, x - 60, y + r * .62, x + 60, y + 100, 'dcd4dc'); pot(t, x, int(y + r * .62), n, .74); m = d < r; s.a[m] = t.a[m]; f32(s); s.glow(x, y, 170, 170, 'ffb860', .22); return f32(s)


# ---------------------------------------------------------------- soup for two

def inside_locked_village():
    """The platform in the crowns under snow, and in front of it a door with a lock. The anvil came along, and his hat did not."""
    s = f32(village.highbough()); yy, xx = grid(); s.a = s.a * np.array((.52, .62, .92), np.float32); r = np.random.default_rng(4)
    for x0, x1, y in ((2, 208, 150), (232, 380, 142), (388, 462, 124), (516, 640, 186), (556, 602, 54)): t = y - 7 * np.sin((xx - x0) / (x1 - x0) * np.pi) - 3 * np.sin(xx / 13); m = (xx >= x0) & (xx < x1) & (yy > t - 5) & (yy < y + 5 + 3 * np.sin(xx / 9)); s.a[m] = hx('c8d8f8'); s.a[m & (yy < t - 1)] = hx('f4f8ff')
    f32(s)
    def gate(c):
        c.hull((0, 50, 0), slab(40, 50, 4, 1), 'planks'); [c.hull((x, 50, 4), slab(.9, 49, .6), 'planks2') for x in (-24, -8, 8, 24)]; [c.hull((0, y, 5), slab(41, 5, 1.4), 'castm') for y in (22, 80)]; [c.hull((s_ * 46, 54, 0), slab(6, 56, 6, 1), 'planks2') for s_ in (-1, 1)]; c.hull((0, 112, 0), slab(56, 5, 8, 1), 'planks2'); c.tube([(x, 119 + 2 * np.cos(x / 9), 2) for x in range(-54, 55, 2)], [5], 'snowm')
        c.hull((0, 49, 9), slab(13, 11, 4, 2), 'gold'); c.tube([(-8, 60, 9), (-8, 70, 9), (0, 75, 9), (8, 70, 9), (8, 60, 9)], [2.6], 'silver'); c.blob((0, 51, 13.4), (2.8, 2.8, 1), 'nose'); c.hull((0, 45.4, 13.4), slab(1.2, 4, .6), 'nose')
    big(s, made(130, 140, gate, -6, 8, 8), 306, 336, 2, tint=COOL); snowy(s, 326, ('6c84c4', 'b4c8ec', 'f4f8ff'), 5, 4); f32(s); big(s, dog('front', 0, eyes='shut'), 500, 342, 2, tint=COOL); big(s, smith(), 62, 342, 3, tint=COOL); f32(s); big(s, anvil_(), 156, 344, 2, tint=COOL); return done(flakes_(f32(s), 60, 5))


def warm_spot(s, x=408, y=344):
    """The one warm place: a cushion and a folded blanket before the fire."""
    def paint(c): c.hull((0, 5, 0), slab(33, 5, 14, 5), 'velvet'); [c.hull((x_, 11 + 4 * i, -1), slab(12, 2, 9, 1.6), m) for i, m in enumerate(('mustard', 'uphol', 'mustard')) for x_ in (19,)]; c.tube([(x_, 9.6 + .8 * np.cos(x_ / 5), 13) for x_ in range(-31, 5, 2)], [.7], 'gold')
    s.glow(x, y - 20, 210, 100, 'ff9c48', .42); f32(s); big(s, made(80, 34, paint, 0, 16, 8), x, y, 2, tint=WARMTH); return f32(s)


def inside_warm_place():
    """There is only one warm place, and three who would fit into it."""
    s = f32(kitchen(None, .34)); warm_spot(s); big(s, smith(), 92, 340, 3); big(s, trader(), 216, 340, 3); f32(s); big(s, anvil_(), 556, 342, 2, tint=WARMTH); return done(f32(s))


def inside_three_favours():
    """On the left she cooks for two. On the right three ask at once, and he nods."""
    s = flipped(f32(kitchen(None, .34))); pot(s, 214, 236, 3);
    big(s, riva('rest', 1, nod=-6), 86, 340, 3); rect(s, 278, 252, 380, 260, 'dcb080'); rect(s, 278, 260, 380, 264, '6c4438'); [rect(s, x, 264, x + 6, 338, '6c4438') for x in (284, 368)]; bowl(s, 306, 252, .66, '34a49c', False); bowl(s, 352, 252, .66, 'c04c58', False)
    rect(s, 478, 74, 640, 340, '2c2438'); rect(s, 486, 82, 640, 340, 'b07c44'); rect(s, 494, 90, 640, 340, '48588c'); f32(s); [big(s, i, x, y, k, True, tint=COOL) for i, x, y, k in ((lookout('sing'), 612, 326, 2), (trader(), 556, 332, 2), (smith(), 600, 344, 2))]; f32(s); big(s, tau('rest', 1, nod=-6), 466, 342, 3); return done(f32(s))


def inside_anvil_bath():
    """The anvil sits in the tub with foam up to its horn, and he scrubs. In the window there is still a lot of steam."""
    s = f32(hut_room(True, None, 3)); s.a = s.a * np.array((.72, .80, 1.02), np.float32); glimpse(s, 540, 100, 3)
    def tub(c):
        c.hull((0, 24, 0), drum(20, 44, 30, 50), 'creamw'); c.hull((0, 43, 0), drum(2.4, 52, 30), 'gold'); [c.tube([(x, 7, 26), (x * 1.16, 1, 30)], [4, 3], 'gold') for x in (-26, 26)]; c.tube([(48, 42, 0), (52, 62, 0), (44, 66, 0), (40, 60, 0)], [2.6], 'copper')
        c.hull((0, 56, 0), slab(24, 7, 9, 1), 'castm'); c.tube([(-20, 58, 0), (-43, 62, 0)], [7, 1.6], 'castm'); r = np.random.default_rng(3); [c.blob((x, 46 + 4 * r.random(), 18 * r.uniform(-1, 1) + 12), r.uniform(6, 10), 'creamw') for x in np.linspace(-44, 42, 17)]; [c.blob((x, 66, z), q, 'creamw') for x, z, q in ((-4, 3, 6), (7, 5, 7.6), (15, 2, 5))]
    big(s, made(140, 90, tub, -8, 14, 8), 330, 338, 3); f32(s); big(s, tau('fist', 1, nod=-6), 108, 342, 3); big(s, smith(), 560, 342, 3, True); yy, xx = grid()
    for x, y, q in ((226, 120, 13), (262, 78, 8), (420, 92, 10), (380, 52, 7), (196, 70, 6)): d = np.hypot(xx // 2 * 2 - x, yy // 2 * 2 - y); s.a[np.abs(d - q) < 1.6] = hx('e4f4ff'); s.a[np.hypot(xx - x + q * .4, yy - y + q * .4) < 2.4] = 1
    return done(f32(s))


def inside_spoons():
    """A mountain of spoons, and one of them is missing. In the window there is less steam than before."""
    s = f32(hut_room(True, None, 6)); s.a = s.a * np.array((.80, .74, .90), np.float32); glimpse(s, 108, 98, 2)
    def heap(c):
        r = np.random.default_rng(7); c.hull((0, 8, 0), drum(8, 58, 26, 46), 'castm'); c.hull((0, 24, 0), drum(9, 46, 26, 26), 'castm', new=False); c.hull((0, 40, 0), drum(8, 26, 22, 8), 'castm', new=False)
        for i in range(210):
            t = r.uniform(0, 1) ** 1.2; a = r.uniform(-1.6, 1.6); R_ = 62 * (1 - t) + 5; p = np.array((R_ * np.sin(a), 48 * t + 5, R_ * np.cos(a) + 1)); b = r.uniform(-.9, .9) + (np.pi if r.random() < .5 else 0); d = np.array((np.cos(b), np.sin(b) * .55, .1)); m = ('silver', 'silver', 'gold', 'copper')[i % 4]; c.tube([p, p + d * 17], [1.5, 1.2], m); c.blob(p + d * 21, (5.4, 4.2, 2.2), m)
    big(s, made(150, 84, heap, 0, 14, 8), 336, 338, 3); f32(s); big(s, trader(), 560, 342, 3, True); big(s, tau('sit', 0, nod=-6), 96, 342, 3); return done(f32(s))


def inside_on_the_mast():
    """Two on the mast, and each has a blanket. Below in the round window there is almost no steam left."""
    s = f32(night(300, 5, False)); s.a = s.a * .9; yy, xx = grid(); r = np.random.default_rng(8); [s.a.__setitem__(np.abs(xx // 2 * 2 - x) + np.abs(yy // 2 * 2 - y) < q, hx('f4f0ff')) for x, y, q in zip(r.uniform(0, 640, 60), r.uniform(0, 230, 60), r.uniform(2, 4.4, 60))]; f32(s); s.glow(476, 70, 200, 200, 'c8d8ff', .30); m = np.hypot(xx // 2 * 2 - 476, yy // 2 * 2 - 70) < 25; s.a[m] = hx('fff8e0'); f32(s)
    top = 286 + .0010 * (xx - 330) ** 2; m = yy > top; s.a[m] = ramp(clip(.6 - (yy - top) / 90), [(0, '2c2c50'), (1, '6c7ca8')])[m]; s.a[m & ((yy - top) < 5)] = hx('c8643c'); s.a[m & ((xx + 20) % 90 < 3)] *= .7; f32(s); glimpse(s, 132, 316, 1, 34)
    rect(s, 336, 196, 356, 300, '4c3040'); rect(s, 336, 196, 343, 300, '9c6c54'); rect(s, 340, 0, 352, 60, '4c3040')
    big(s, tau('sit', 0, nod=-14), 292, 214, 3, tint=COOL); f32(s); big(s, under(1), 294, 214, 3, tint=COOL); f32(s); big(s, lookout(), 400, 214, 2, True, tint=COOL); f32(s); big(s, under(2), 400, 210, 2, tint=COOL); f32(s)
    def nest(c): c.hull((0, 10, 0), drum(10, 40, 26, 46), 'planks'); [c.tube([(q_ * np.sin(a), y, q_ * np.cos(a)) for a in np.linspace(0, 6.283, 33)], [1.8], 'castm') for y, q_ in ((3, 42), (18, 46))]
    big(s, made(110, 36, nest, 0, 8, 6), 346, 236, 3, tint=COOL); return done(f32(s))


def inside_one_plate():
    """One bowl is washed. The other one has a plate on it, so that it stays warm."""
    s = f32(kitchen(None, .20)); s.a = s.a * np.array((.70, .66, .84), np.float32); f32(s); big(s, riva('rest', 1, nod=8), 98, 340, 4, tint=WARMTH * .92); big(s, tau('rest', 1, nod=10), 566, 342, 4, True, tint=WARMTH * .92); f32(s); table_edge(s, 262); s.glow(330, 240, 330, 150, 'ffc070', .38); f32(s)
    bowl(s, 236, 304, 1.5, 'c04c58', False, down=True); bowl(s, 392, 304, 1.7, '34a49c', True, plate=True); yy, xx = grid(); [s.a.__setitem__(np.hypot((xx - x) / 5, (yy - y) / 3) < 1, hx('d8ecfc')) for x, y in ((186, 312), (200, 320), (284, 316))]; return done(f32(s))


def inside_still_warm():
    """He is alone. He takes the plate off, and the soup is still warm."""
    s = f32(kitchen(None, .16)); s.a = s.a * np.array((.52, .54, .80), np.float32); f32(s); s.glow(408, 280, 240, 180, 'ff9040', .36); f32(s); big(s, tau('sit', 0, nod=12), 206, 330, 4, tint=WARMTH * .88); f32(s); table_edge(s, 276, ('4c3034', '906048', 'd09c70')); bowl(s, 398, 318, 1.8, '34a49c'); steam(s, 398, 262, 3)
    yy, xx = grid(); q = np.hypot((xx // 2 * 2 - 536) / 62, (yy // 2 * 2 - 316) / 12); s.a[q < 1.08] = hx('241c34'); s.a[q < 1] = hx('ece4ec'); s.a[q < .64] = hx('c8bcd0'); f32(s); s.glow(398, 240, 260, 220, 'ffc878', .42); return done(f32(s))


def morning(s): s.a = s.a * np.array((1.08, 1.06, 1.06), np.float32); f32(s); s.glow(252, 152, 360, 280, 'd8e8ff', .34); return f32(s)


def hatchway(s, x0=470, x1=640, open_=1., light='cfe4fc'):
    """Our hatch from inside: behind it the sky, or what has come instead."""
    yy, xx = grid(); rect(s, x0 - 14, 20, x1, 340, '241c34'); rect(s, x0 - 10, 24, x1, 340, '9c94ac'); rect(s, x0 - 10, 24, x0 - 5, 340, 'e0d8e8'); rect(s, x0, 34, x1, 340, '241c34'); m = (xx >= x0) & (xx < x1) & (yy >= 34) & (yy < 340); s.a[m] = ramp(clip((yy - 34) / 300), [(0, '8cb4e4'), (1, 'f0f6ff')])[m]; return f32(s)


def inside_it_knocks():
    """In the morning it knocks, and the door is full of her."""
    s = morning(f32(kitchen(None, .24))); hatchway(s, 418, 640); f32(s); s.glow(530, 170, 260, 340, 'e8f4ff', .4); f32(s); big(s, aunt('kind', 0), 536, 344, 2, tint=np.array([1., 1.02, 1.06], np.float32)); f32(s); flakes_(s, 22, 6, (420, 40, 640, 330)); big(s, riva('rest', 1), 74, 340, 3); big(s, tau('rest', 1, nod=-6), 178, 342, 3); return done(f32(s))


def inside_shut_behind():
    """She draws the hatch shut behind her. Only a narrow strip of the sky is left."""
    s = f32(kitchen(None, .40)); s.a = s.a * .92; yy, xx = grid(); hatchway(s, 470, 640); rect(s, 498, 34, 640, 340, '241c34'); m = (xx >= 502) & (yy >= 38) & (yy < 336); s.a[m] = ramp(clip(.7 - (xx - 502) / 220), [(0, '5c5878'), (1, 'b4acc4')])[m]; [rect(s, 502, y, 640, y + 4, '4c4868') for y in (110, 230)]; d = np.hypot(xx // 4 * 4 - 584, yy // 4 * 4 - 172); s.a[d < 36] = hx('5c3818'); s.a[d < 32] = hx('d0a040'); s.a[d < 25] = hx('4c4868'); m = (d < 28) & ((np.abs(xx - 584) < 4) | (np.abs(yy - 172) < 4)); s.a[m] = hx('d0a040'); f32(s); s.glow(484, 180, 90, 320, 'e4f0ff', .7); f32(s)
    big(s, aunt('hold', 0, bare=0), 400, 344, 2, True); big(s, tau('rest', 1, nod=-8), 160, 342, 3); big(s, riva('rest', 1), 58, 340, 3); return done(f32(s))


def inside_guest_room():
    """Where the sky was there is a corridor with a carpet. The ship stands in it like a guest, with a doily on its chimney."""
    s = room('carpet'); yy, xx = grid(); i, ox, oy = story_evenfield.tie(); big(s, (i, ox, oy), 330, 330, 2, tint=WARMTH); f32(s); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; u = (X - 393) / 21; top = 64 + 9 * u * u; low_ = 86 + 7 * u * u + 3 * np.abs(np.sin(u * 7)); m = (np.abs(u) < 1.16) & (Y > top - 2) & (Y < low_ + 2); s.a[m] = hx('4c3c5c'); m = (np.abs(u) < 1.08) & (Y > top) & (Y < low_); s.a[m] = hx('fffaf0'); q = m & (((X // 2 + Y // 2) % 4 == 0) & (Y > top + 6)); s.a[q] = hx('b4a4bc'); q = m & (np.abs(Y - low_ + 7) < 1.4); s.a[q] = hx('e8a0b4'); return done(f32(s))


def inside_one_missing():
    """She counts on her paws, and she runs out of friends before she runs out of claws."""
    s = room('carpet'); s.a = s.a * .92; f32(s); s.glow(330, 160, 340, 320, 'ffd8a0', .2); f32(s); big(s, aunt('idle', 1, la=(-22, 70), lb=(20, 74), rug=0., worry=.7, tilt=-8), 326, 396, 3, tint=WARMTH); return done(f32(s))


# ---------------------------------------------------------------- the warm corridor

def inside_carpet_tram():
    """The last tram of Neon Alley drives round the carpet, and she has not lost her good temper, only her tracks."""
    s = room('carpet'); big(s, tram_(), 470, 330, 2, tint=WARMTH); f32(s); s.glow(336, 254, 110, 90, 'fff0a0', .4); f32(s); big(s, fen('talk', 1), 330, 340, 3); big(s, riva('rest', 1), 70, 338, 3); big(s, tau('rest', 1), 164, 340, 3); return done(f32(s))


def tucked(s, who, n, x, y, k, flip=False, **kw): big(s, who, x, y, k, flip, **kw); f32(s); big(s, under(n), x + 2 * k * (-1 if flip else 1), y - 2, k, **kw); return f32(s)


def inside_like_wool():
    """He talks, and it does not get through the wool."""
    s = room('carpet'); tucked(s, riva('rest', 1), 1, 236, 338, 4); tucked(s, tau('rest', 1, nod=6), 3, 416, 342, 4, True); f32(s); big(s, foe(waterbottle, 'ovation', 1), 584, 336, 2); return done(f32(s))


def sign(s, x, y, text, w=70, size=9.):
    rect(s, x - w / 2 - 3, y - 15, x + w / 2 + 3, y + 15, '3c2430'); rect(s, x - w / 2, y - 12, x + w / 2, y + 12, 'fcecc8'); rect(s, x - w / 2, y + 9, x + w / 2, y + 12, 'd8bc94'); f32(s); text and write(s, text, x - w / 2 + 12, y + 5, size, '4c3458', 3, k=2.4); return f32(s)


def wallpaper(s, a=('4c3450', '8c6070', 'c89c84'), rail=250):
    """The wall of the corridor from quite near."""
    yy, xx = grid(); X, Y = xx // 2 * 2, yy // 2 * 2; n = noise(480, 640, 60, 3, 5) - .5; s.a[:] = ramp(clip(.62 + .16 * n + .10 * (X // 40 % 2) - .0006 * np.hypot(X - 320, Y - 120)), [(0, a[0]), (.5, a[1]), (1, a[2])])
    for i in range(-1, 9):
        for j in range(5): cx, cy = 80 * i + 60, 70 * j + 20 + 35 * (i % 2); m = (np.abs(X - cx) + np.abs(Y - cy) * .7 < 9); s.a[m] = clip(s.a[m] * 1.16)
    m = yy > rail; s.a[m] = ramp(clip(.66 + .1 * n - (yy - rail) / 260), [(0, '34243c'), (.5, '745050'), (1, 'b08468')])[m]; rect(s, 0, rail - 6, 640, rail + 4, 'e0b890'); rect(s, 0, rail + 4, 640, rail + 8, '4c3040'); [s.a.__setitem__((yy > rail + 8) & (np.abs(xx - x) < 1.6), hx('4c3040')) for x in range(40, 640, 80)]; return f32(s)


def inside_clean_hook():
    """All hooks carry something. Only the one below this name is empty, and it is the cleanest of them all."""
    s = wallpaper(Stage()); rect(s, 0, 92, 640, 112, '3c2430'); rect(s, 0, 94, 640, 110, 'a87050'); rect(s, 0, 94, 640, 99, 'dca878'); f32(s); [on_the_line(s, x, 136, *CLOTHES[i][:3], k) for x, i, k in ((64, 1, 1.1), (190, 3, 1.1), (578, 0, 1.15), (472, 4, 1.0))]
    for x in (64, 190, 472, 578): hook_(s, x, 104, 1.2); sign(s, x, 66, '', 62); rect(s, x - 20, 62, x + 16, 65, 'a8949c'); rect(s, x - 20, 69, x + 6, 72, 'a8949c')
    f32(s); s.glow(330, 130, 230, 230, 'ffe8b0', .5); f32(s); hook_(s, 326, 104, 2.); f32(s); sign(s, 326, 62, 'Wim', 92, 14.); yy, xx = grid(); q = np.minimum(np.abs(xx - 372) * 5 + np.abs(yy - 128), np.abs(xx - 372) + np.abs(yy - 128) * 5); s.a[q < 17] = 1; return done(f32(s))


def inside_two_blankets():
    """Two blankets at once. He goes on talking all the same, and one only hears a murmur."""
    s = room('costumes'); s.a = s.a * .94; f32(s); big(s, riva('rest', 1), 470, 338, 4, True); f32(s); tucked(s, tau('rest', 1, nod=-4), 2, 190, 342, 4); yy, xx = grid(); X, Y = xx // 4 * 4 + 2, yy // 4 * 4 + 2
    d = np.hypot((X - 322) / 1.5, Y - 92); s.a[(d < 46)] = hx('241c34'); s.a[d < 42] = hx('fff8ec'); m = (np.abs(X - 278) < 12 - (Y - 126) * .5) & (Y > 124) & (Y < 146); s.a[m] = hx('fff8ec')
    for i, y in enumerate((74, 92, 110)): w = (40, 48, 30)[i]; m = (np.abs(Y - y - 5 * np.sin(X / 7 + i)) < 3) & (np.abs(X - 322) < w); s.a[m] = hx(('b48c44', '408478', '9c749c')[i])
    return done(f32(s))


def inside_under_the_blanket():
    """She lifts the blanket, looks in, and lets it fall again."""
    s = room('costumes'); s.a = s.a * .82; f32(s); s.glow(380, 200, 300, 260, 'ffd8a0', .24); f32(s); big(s, tau('rest', 1, nod=2), 420, 392, 4, True); f32(s); big(s, foe(bedding, 'over', 0), 424, 250, 5, True); f32(s); big(s, riva('fist', 1, nod=-2), 214, 388, 4); return done(f32(s))


# ---------------------------------------------------------------- between the costumes

def rails(s, y=26, k=1.5, seed=0, dim=1.):
    yy, xx = grid(); [on_the_line(s, x, y + 14, *CLOTHES[(i * 2 + seed) % len(CLOTHES)][:3], k) for i, x in enumerate(range(-10, 700, int(74 * k)))]; f32(s); rect(s, 0, y - 6, 640, y + 6, '6c4418'); rect(s, 0, y - 4, 640, y + 2, 'e8bc50'); s.a = s.a * dim; return f32(s)


def nest_(light=.30, seed=0):
    """The floor between her old costumes. It is quiet there, because cloth takes every sound."""
    s = wallpaper(Stage(), ('241c38', '4c3858', '7c5c7c'), 236); rails(s, 20, 1.4, seed, .74); yy, xx = grid(); n = noise(480, 640, 40, 3, 7) - .5; m = yy > 286; s.a[m] = ramp(clip(.8 - (yy - 286) / 120 + .2 * n), [(0, '1c3c44'), (.5, '34706c'), (1, '6ca898')])[m]; s.a[(np.abs(yy - 288) < 2)] = hx('e8bc50'); f32(s); s.glow(320, 200, 420, 300, 'ffcc90', light); return f32(s)


def heap_(cols=('mauve', 'uphol', 'mustard'), seed=1):
    def paint(c):
        r = np.random.default_rng(seed)
        for i, m in enumerate(cols): x0 = -20 + 17 * i; c.new(); [c.blob((x0 + 4 * j + 2 * np.sin(j), 5 + 4 * np.sin(j * .5 + i) + 6 * (i == 1), 5 * np.sin(j + i)), (7, 5, 8), m, new=False) for j in range(-3, 5)]
    return made(110, 36, paint, 0, 12, 8)


def inside_among_costumes():
    """She sits on the floor between everything that she once was. He sits down beside her and asks for recipes."""
    s = nest_(); big(s, heap_(('livery', 'mauve', 'petrol'), 2), 76, 340, 3); big(s, heap_(('mauve', 'uphol', 'mustard'), 3), 566, 340, 3); f32(s); big(s, riva('sit', 0, nod=8), 262, 336, 4); big(s, tau('sit', 0), 432, 338, 4, True); return done(f32(s))


def inside_open_door():
    """Every night her door stood open a little. A strip of light lay on the floor, and nobody stepped into it."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; n = noise(480, 640, 60, 3, 5) - .5; s.a[:] = ramp(clip(.44 + .2 * n + .04 * np.sin(np.floor(X / 90) * 5) - .0008 * np.abs(X - 380)), [(0, '141838'), (.5, '2c3460'), (1, '5c6c9c')]); s.a[(X % 90 < 3) & (Y < 300)] *= .7; m = Y > 300; s.a[m] = ramp(clip(.5 - (Y - 300) / 160 + .2 * n), [(0, '141430'), (1, '4c4468')])[m]; rect(s, 0, 20, 640, 36, '4c5478'); f32(s)
    rect(s, 288, 52, 476, 306, '141430'); rect(s, 294, 58, 470, 306, '7c5c5c'); rect(s, 304, 68, 460, 306, 'ffd890'); m = (X > 304) & (X < 334) & (Y > 68) & (Y < 306); s.a[m] = ramp(clip((Y - 68) / 238), [(0, 'fff4c8'), (1, 'ffc060')])[m]; m = (X > 334) & (X < 460) & (Y > 68) & (Y < 306); s.a[m] = ramp(clip(.62 - (X - 334) / 300 + .1 * n), [(0, '34243c'), (.5, '6c4848'), (1, 'a07458')])[m]; rect(s, 334, 68, 339, 306, 'd09c70')
    for y0, y1 in ((84, 176), (190, 292)): rect(s, 356, y0, 446, y1, '4c3440'); rect(s, 360, y0 + 4, 446, y1, '7c5450')
    q = np.hypot(X - 350, Y - 192); s.a[q < 7] = hx('e8bc50'); q = np.hypot((X - 402) / 17, (Y - 128) / 21); s.a[q < 1.14] = hx('241c34'); s.a[q < 1] = hx('f8f4ec'); [s.a.__setitem__(np.hypot((X - 402 - d) / 3.6, (Y - 125) / 4.6) < 1, hx('241c34')) for d in (-7, 7)]; rect(s, 401, 96, 404, 110, 'c8b090')
    m = (Y > 306) & (X > 304 - (Y - 306) * 1.6) & (X < 334 + (Y - 306) * .1); s.a[m] = s.a[m] * .35 + hx('ffd080') * .65; f32(s); s.glow(318, 210, 170, 320, 'ffc870', .46); return done(f32(s))


def inside_two_bowls():
    """It was the same with these two."""
    s = f32(kitchen(None, .20)); s.a = blurred(s.a, 3) if False else s.a * np.array((.66, .58, .60), np.float32); f32(s); table_edge(s, 238); s.glow(320, 200, 520, 260, 'ffc070', .42); f32(s); bowl(s, 214, 318, 2.8, '34a49c'); bowl(s, 430, 318, 2.8, 'c04c58'); f32(s); steam(s, 214, 236, 3, 6); steam(s, 430, 236, 3, 6); return done(f32(s))


def inside_she_says_it():
    """She takes a breath, and then she says it."""
    s = nest_(.40, 2); f32(s); big(s, riva('sit', 0, nod=-2), 196, 384, 6); big(s, tau('sit', 0, nod=6), 472, 392, 6, True); return done(f32(s))


def inside_his_door():
    """The back of an old label, and on it a day."""
    s = nest_(.36, 1); s.a = s.a * .55; f32(s); s.glow(320, 170, 480, 340, 'ffd8a0', .30); f32(s); yy, xx = grid(); a = np.radians(-5); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; U = (X - 330) * np.cos(a) + (Y - 176) * np.sin(a); V = -(X - 330) * np.sin(a) + (Y - 176) * np.cos(a); shape = lambda e: (np.abs(V) < 82 + e) & (U < 206 + e) & (U > -206 - e + np.clip(np.abs(V) - 34, 0, 99) * 1.0)
    s.a[np.roll(shape(4), (9, 7), (0, 1))] *= .5; s.a[shape(5)] = hx('3c2430'); m = shape(0); n = noise(480, 640, 12, 3, 5) - .5; s.a[m] = ramp(clip(.72 + .3 * n - V / 600), [(0, 'c89c6c'), (1, 'fcecc4')])[m]; q = np.hypot(U + 176, V); s.a[q < 17] = hx('b4502c'); s.a[q < 10] = hx('241c34'); f32(s)
    d = np.minimum(seg(U, V, (-176, 0), (-236, -40)), seg(U, V, (-236, -40), (-300, -150))); s.a[d < 4] = hx('8c5c2c'); s.a[d < 2] = hx('e8c078'); f32(s); write(s, 'Thursday', 196, 208, 27, '4c4c60', 5, k=4.6, tilt=-.085)
    p, u = np.array((476., 250.)), np.array((.62, .78)); v = np.array((-u[1], u[0])); t = (X - p[0]) * u[0] + (Y - p[1]) * u[1]; w = np.abs((X - p[0]) * v[0] + (Y - p[1]) * v[1]); r_ = np.minimum(12, np.maximum(0, t) * .46)
    s.a[(t > -4) & (t < 170) & (w < r_ + 3)] = hx('241c34'); m = (t > 0) & (t < 170) & (w < r_); s.a[m] = hx('f0b840'); s.a[m & ((X - p[0]) * v[0] + (Y - p[1]) * v[1] > 3)] = hx('c88428'); s.a[m & (t < 26)] = hx('f4d8b0'); s.a[m & (t < 8)] = hx('3c3c50'); return done(f32(s))


# ---------------------------------------------------------------- half open

def inside_a_gap():
    """The door stays open, but only a gap. Some snow blows on the carpet, and nobody minds it."""
    s = room('halfopen', far='halfopen_2_far'); f32(s); big(s, aunt('idle', 0, tilt=-9, worry=.5, rug=0.), 490, 338, 2); big(s, riva('rest', 1), 66, 338, 3); big(s, tau('rest', 1), 160, 340, 3); f32(s); yy, xx = grid(); r = np.random.default_rng(3); [s.a.__setitem__(np.hypot((xx // 2 * 2 - x) / 3, (yy // 2 * 2 - y) / 1.6) < q, hx('eef4ff')) for x, y, q in zip(r.normal(290, 46, 34), r.uniform(290, 334, 34), r.uniform(1.5, 5, 34))]; return done(flakes_(f32(s), 26, 4, (210, 90, 380, 320)))


def bed(c):
    """A bed as she makes them: more blanket than bed."""
    c.hull((0, 13, 0), slab(56, 7, 20, 2), 'planks'); [c.hull((x, h_, 0), slab(4, h_, 21, 3), 'planks2') for x, h_ in ((-58, 27), (58, 19))]; c.hull((0, 23, 0), slab(54, 6, 19, 4), 'creamw')


def lying_(s, im, x, y, k, deg, rows=62):
    """Only the head of somebody, on its side on a pillow."""
    from PIL import Image as I_; t = np.flatnonzero(im[..., 3].any(1))[0]; q = im[t:t + rows].copy(); a = np.asarray(I_.fromarray(q).rotate(deg, I_.NEAREST, expand=True)); w = np.flatnonzero(a[..., 3].any(0)); h = np.flatnonzero(a[..., 3].any(1)); a = a[h[0]:h[-1] + 1, w[0]:w[-1] + 1]; big(s, (a, a.shape[1] // 2, a.shape[0] // 2), x, y, k)


def inside_eight_more():
    """He has slept for eight hours, for the first time in his life, and he would like eight more."""
    s = room('halfopen', far='halfopen_1_far'); s.a = s.a * .92; f32(s); big(s, made(130, 70, bed, 0, 12, 8), 420, 340, 3); f32(s); lying_(s, foe(nightmayor, 'nap', 1)[0], 312, 214, 2, 74); f32(s)
    def cover(c): c.new(); [c.blob((x, 9 + 7 * np.sin((x + 44) / 88 * 3.14) + 1.2 * np.sin(x * .6), 0), (6, 9, 17), 'mustard' if (j // 3) % 2 else 'uphol', new=j % 3 == 0) for j, x in enumerate(range(-40, 41, 3))]; c.tube([(-42, 16, z) for z in range(-14, 16, 3)], [4], 'creamw')
    big(s, made(110, 40, cover, 0, 12, 8), 452, 290, 3); f32(s); big(s, tau('rest', 1, nod=4), 128, 342, 3); f32(s); bowl(s, 206, 268, .8, '34a49c'); steam(s, 206, 242, 2); return done(f32(s))


def big_key(s, x, y, k, col, edge=None, fill=True):
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; ring = np.hypot(X - x, Y - y); m = ((ring < 30 * k) & (ring > 16 * k)) | ((np.abs(X - x) < 7 * k) & (Y > y + 26 * k) & (Y < y + 128 * k)) | ((X > x) & (X < x + 30 * k) & (np.abs(Y - y - 116 * k) < 8 * k)) | ((X > x) & (X < x + 22 * k) & (np.abs(Y - y - 94 * k) < 7 * k)); e = m & ~(np.roll(m, 3, 0) & np.roll(m, -3, 0) & np.roll(m, 3, 1) & np.roll(m, -3, 1))
    if fill: s.a[m] = hx(col)
    if edge: s.a[e] = hx(edge)
    return f32(s)


def inside_big_hook():
    """The board with the keys. Of the largest one only a pale place on the wood is left."""
    s = wallpaper(Stage()); rect(s, 116, 22, 566, 282, '2c1c30'); rect(s, 122, 28, 560, 276, '8c5844'); rect(s, 122, 28, 560, 36, 'd09c70'); yy, xx = grid(); n = noise(480, 640, 26, 3, 5) - .5; m = (xx > 126) & (xx < 556) & (yy > 40) & (yy < 272); s.a[m] = (hx('8c5844') * (1 + .3 * n + .06 * np.sin(yy / 5))[..., None])[m]; f32(s)
    for x, y in ((170, 70), (232, 70), (170, 176), (232, 176), (456, 70), (516, 70), (456, 176), (516, 176)): hook_(s, x, y, .8); big_key(s, x + 8, y + 34, .52, 'e8bc50', '4c3018')
    s.glow(344, 150, 190, 260, 'ffe0a8', .22); f32(s); big_key(s, 344, 104, 1.16, 'c8946c', 'e4bc94'); hook_(s, 338, 54, 1.7); f32(s); big(s, aunt('idle', 0, tilt=9, rug=0.), 604, 346, 2, True) if False else None; return done(f32(s))


def ladder_(s, a, b, w=11, col='b08858'):
    yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]])
    for q in (-w, w): e = seg(X, Y, a + v * q, b + v * q); s.a[e < 4.4] = hx('1c1838'); s.a[e < 2.6] = hx(col)
    for t in np.arange(12, np.linalg.norm(b - a), 18): p = a + u * t; e = seg(X, Y, p - v * w, p + v * w); s.a[e < 2.6] = hx('d8b078')
    return f32(s)


def inside_sky_is_closed():
    """At the top of the ladder he turns the big key. Beside him the stars go out one after the other."""
    s = Stage(); yy, xx = grid(); X, Y = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; s.a[:] = ramp(clip(Y / 330), [(0, '141c50'), (.6, '3c508c'), (1, 'a8a0c4')]); r = np.random.default_rng(6); shut = X > 344 + 30 * np.sin(Y / 50); s.a[shut] = s.a[shut] * .34 + hx('0c1028') * .3; [s.a.__setitem__(np.minimum(np.abs(X - x) * 3 + np.abs(Y - y), np.abs(X - x) + np.abs(Y - y) * 3) < q * 2.4, hx('fff8d8')) for x, y, q in zip(r.uniform(0, 320, 46), r.uniform(0, 260, 46), r.uniform(1.6, 5, 46))]
    for y in range(36, 330, 58): rect(s, 372, y, 640, y + 4, '24305c')
    for x in range(400, 640, 80): rect(s, x, 0, x + 4, 330, '24305c')
    f32(s); [s.a.__setitem__(np.hypot((X - x) / 1.7, Y - y) < q, hx('8c9ccc')) for x, y, q in ((60, 344, 46), (190, 350, 54), (330, 346, 42), (470, 352, 56), (600, 346, 48))]; f32(s); ladder_(s, (196, 340), (330, 150)); big(s, lock('lock', 1), 338, 218, 3, True, tint=np.array([.92, .94, 1.12], np.float32)); f32(s); s.glow(400, 130, 130, 130, 'ffe8a0', .4); return done(f32(s))


def inside_without_a_coat():
    """She runs out. The coat hangs on its hook, and she has not said goodbye."""
    s = room('halfopen', far='halfopen_4_far'); f32(s); s.glow(330, 180, 300, 320, 'e4f0ff', .30); f32(s); big(s, aunt('draw', 2, bare=1, rug=0., worry=1., lean=16, spread=0., fly=0., la=(-50, 66), lb=(44, 40)), 330, 326, 2, tint=np.array([.96, 1., 1.08], np.float32)); f32(s); yy, xx = grid(); rect(s, 490, 60, 610, 72, '6c4438'); on_the_line(s, 548, 96, 'coat', ('1c5c5c', '48a090', 'a0dcc4'), 'f0c050', 1.5); hook_(s, 548, 66, 1.2); return done(flakes_(f32(s), 50, 4, (200, 40, 460, 330)))


def inside_light_is_back():
    """Far below one light is burning again, and it turns. Two other places stay dark."""
    s = dark_lighthouse(); yy, xx = grid(); X, Y = 330, 250; f32(s); m = np.hypot((xx - X) / 27, (yy - 128) / 24) < 1; s.a[m & (yy < 136)] = hx('1c2858'); m = (np.abs(xx - X) < 17 - np.abs(yy - 108) * .0 - np.clip(120 - yy, 0, 30) * .9) & (yy > 104) & (yy < 126); s.a[m] = hx('c8643c'); rect(s, X - 11, 126, X + 11, 146, '241c34'); rect(s, X - 8, 128, X + 8, 145, 'fff8d0'); f32(s); a = np.abs(yy - 136 + (xx - X) * .10); m = (a < 5 + np.abs(xx - X) * .13) & (np.abs(xx - X) > 10); k = clip(1 - np.abs(xx - X) / 380) * .62; s.a[m] = (s.a * (1 - k[..., None]) + hx('ffecb0') * k[..., None])[m]; f32(s); s.glow(X, 136, 170, 150, 'ffe8a0', .8); return done(f32(s))


def inside_logbook():
    s, pen = page(('One house,', 'one gap.', '', 'Some went home,', 'and many', 'stayed.'), size=10.6, seed=6)
    pen([(112, 178), (112, 92), (200, 58), (288, 92), (288, 178), (112, 178)]); pen([(104, 96), (200, 56), (296, 96)], 'a87848'); pen([(178, 178), (178, 112), (222, 112), (222, 178)]); pen([(190, 178), (190, 118), (222, 112)], 'a87848'); pen(ring_(140, 122, 9)); pen(ring_(260, 122, 9)); pen([(184, 172), (170, 190), (150, 194)]); pen(ring_(200, 145, 2))
    pen([(110, 246), (110, 226), (150, 220), (158, 232), (292, 232), (300, 246), (300, 262), (110, 262), (110, 246)]); [pen([(x, 233), (x, 261)], 'a87848') for x in (184, 212, 240, 268)]; pen([(298, 240), (312, 224), (308, 212)]); pen(ring_(124, 238, 2)); pen(ring_(108, 246, 4)); pen([(144, 224), (150, 246), (138, 250)]); [pen([(x, 262), (x - 4, 274), (x - 12, 274)]) for x in (142, 156, 286, 296)]; return end_page(s)


# ---------------------------------------------------------------- the front half

def inside_dog_in_the_kitchen():
    """The head lies on her feet and the paws lie on his. The rest of him goes on through the door."""
    s = morning(f32(kitchen(None, .30))); big(s, riva('rest', 1, nod=10), 74, 338, 3); big(s, tau('rest', 1, nod=12), 176, 338, 3); f32(s); big(s, dog('front', 0), 330, 344, 3); return done(f32(s))


def inside_no_job():
    """He sleeps, and she tells it quietly. He can stay without a job."""
    s = f32(kitchen(None, .36)); f32(s); s.glow(390, 270, 280, 180, 'ff9c50', .30); f32(s); big(s, riva('sit', 0, nod=12), 116, 344, 4); f32(s); big(s, dog('frontasleep', 0), 420, 348, 4); return done(f32(s))


def inside_far_tail():
    """At the other end of the corridor, a good while later."""
    s = room('carpet'); s.a = s.a * .94; f32(s); s.glow(200, 250, 220, 180, 'ffe0a0', .3); f32(s); big(s, dog('back', 0), 350, 340, 3); f32(s); return done(f32(s))


def inside_back_half():
    """At night his other half lies on the step and wags. In the round window somebody looks out and sees only the step."""
    s = outside(0., 0, 0, 'night'); yy, xx = grid(); X, Y = xx // 2 * 2 + 1, yy // 2 * 2 + 1; d = np.hypot(X - 500, Y - 120); s.a[d < 56] = hx('141c40'); m = d < 52; s.a[m] = ramp(clip(.7 - (Y - 120) / 110), [(0, '5c4c5c'), (1, 'c4a468')])[m]; m = d < 42; s.a[m] = ramp(clip(.5 - (Y - 120) / 120), [(0, 'd08848'), (1, 'ffe0a0')])[m]; f32(s); t = Stage(); f32(t); t.a[:] = s.a; big(t, foe(emil, 'stand', 0), 500, 186, 2); f32(t); s.a[m] = t.a[m]; f32(s); s.glow(500, 130, 170, 160, 'ffc870', .5); f32(s)
    snowy(s, 312, ('24346c', '5068a8', 'a4b8e8'), 6, 5); f32(s); big(s, dog('back', 1), 300, 338, 3, tint=np.array([.74, .78, 1.02], np.float32)); return done(flakes_(f32(s), 60, 8))


# ---------------------------------------------------------------- the galley from now on

def galley_with(who):
    """Who has got the warm place lies there for the rest of the saga and snores, even the anvil."""
    s = f32(kitchen(None, .34)); warm_spot(s, 408, 344); f32(s)
    if who == 'dog': big(s, dog('frontasleep', 0), 424, 344, 2, tint=WARMTH)
    elif who == 'anvil': big(s, anvil_(), 398, 332, 2, tint=WARMTH)
    else: lying_(s, (smith() if who == 'smith' else trader())[0], 372, 306, 2, 78, 32)
    f32(s)
    if who in ('smith', 'trader'):
        def cover(c): c.new(); [c.blob((x, 7 + 5 * np.sin((x + 30) / 60 * 3.14), 0), (5, 7, 13), 'mustard' if (j // 3) % 2 else 'uphol', new=j % 3 == 0) for j, x in enumerate(range(-27, 28, 3))]
        big(s, made(76, 34, cover, 0, 14, 8), 446, 334, 2, tint=WARMTH); f32(s)
    if who == 'anvil':
        def cover(c): c.new(); [c.blob((x, 6 + 4 * np.sin((x + 24) / 48 * 3.14), 4), (5, 6, 12), 'mustard' if (j // 3) % 2 else 'uphol', new=j % 3 == 0) for j, x in enumerate(range(-24, 25, 3))]
        big(s, made(70, 30, cover, 0, 14, 8), 398, 338, 2, tint=WARMTH); f32(s)
    if who != 'dog': [s.text('z', x, y, 'fff4dc', k, None, True) for x, y, k in ((420, 262, 2), (438, 240, 3))]
    return f32(s)


SCENES = {n: i for n, i in zip(('inside_locked_village', 'inside_warm_place', 'inside_three_favours', 'inside_anvil_bath', 'inside_spoons', 'inside_on_the_mast', 'inside_one_plate', 'inside_still_warm', 'inside_it_knocks', 'inside_shut_behind', 'inside_guest_room', 'inside_one_missing', 'inside_carpet_tram', 'inside_like_wool', 'inside_clean_hook', 'inside_two_blankets', 'inside_under_the_blanket',
    'inside_among_costumes', 'inside_open_door', 'inside_two_bowls', 'inside_she_says_it', 'inside_his_door', 'inside_a_gap', 'inside_eight_more', 'inside_big_hook', 'inside_sky_is_closed', 'inside_without_a_coat', 'inside_light_is_back', 'inside_logbook', 'inside_dog_in_the_kitchen', 'inside_no_job', 'inside_far_tail', 'inside_back_half'),
    ('das-dorf-ist-zu', 'der-warme-platz', 'drei-bitten', 'der-amboss-badet', 'loeffel', 'auf-dem-mast', 'ein-teller', 'noch-warm', 'es-klopft', 'sie-macht-zu', 'das-gaestezimmer', 'einer-fehlt', 'die-strassenbahn', 'wie-wolle', 'der-saubere-haken', 'zwei-decken', 'unter-der-decke', 'zwischen-den-kostuemen', 'die-offene-tuer', 'zwei-schuesseln', 'sie-sagt-es', 'donnerstag', 'ein-spalt', 'acht-weitere', 'der-leere-haken', 'der-himmel-ist-zu', 'ohne-mantel', 'das-licht', 'logbuch', 'ein-hund-in-der-kueche', 'ohne-arbeit', 'das-andere-ende', 'die-hintere-haelfte'))}
def stove_smith(): return galley_with('smith')
def stove_trader(): return galley_with('trader')
def stove_anvil(): return galley_with('anvil')
def stove_dog(): return galley_with('dog')


ALL = (*SCENES, 'stove_smith', 'stove_trader', 'stove_anvil', 'stove_dog')          # what the game asks for, see story.py
NAMES = {n: n for n in ALL}
