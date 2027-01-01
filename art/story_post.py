"""Key scenes of The Post Office, painted by art/concept/post.py and meant as drafts for its stills."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import beige, emil, inspector, magpie, map_post, nightmail, paperplane, quarryking, scrapcat, scene_post as sp, thestring
from clock import drum
from guffaw import facing, hexc
from raster import Canvas, bezier, rot, slab
from scene import noise, ramp
from stage import *
from story import ART, big, dark, place
from story_august import rect
from story_guffaw import deck, dust, prop
from story_low import grid, soften
from story_view import of, riva as _riva, tau as _tau
import hero, partner

MATS = sp.low.SEA | thestring.MATS
tau = lambda pose='rest', i=1, **kw: _tau(pose, i, draw=hero.draw_tent, **kw)                    # with the piece of circus tent
riva = lambda pose='rest', i=1, **kw: _riva(pose, i, draw=partner.draw_hills, **kw)              # with the piece of a view
EF = emil.frames()


def emil_(anim='stand', i=0, **kw): return emil.draw(EF[anim][i] | kw)[0], emil.OX, emil.H - emil.OY


def made(w, h, paint, yaw=0, pitch=10, oy=8): c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def f32(s): s.a = np.clip(s.a, 0, 1).astype(np.float32); return s


def parcel(c, o=(0, 0, 0), k=1., T=np.eye(3), wrap='kraft', knot=True, leaf_=True):
    """The parcel, as small as it was before anybody fought over it."""
    g = lambda *v: np.array(o, float) + T @ (np.array(v, float) * k); X, Y, Z = 11, 7, 9; c.hull(g(0, Y, 0), slab(X * k, Y * k, Z * k, .8 * k), wrap, R=T)
    if not knot: return
    for q in ([(0, 0, Z), (0, 2 * Y, Z), (0, 2 * Y, -Z), (0, 0, -Z)], [(X, 0, 1), (X, 2 * Y, 1), (-X, 2 * Y, 1), (-X, 0, 1)]): c.tube([g(a * 1.05, b * 1.03, d * 1.06) for a, b, d in q], [.8 * k], 'twine', step=.6)
    t = g(0, 2 * Y + 1.2, 1); leaf_ and thestring.leaf(c, t + (0, -.4, 2), t + T @ np.array([-7, 0, 5]) * k, 1.4 * k, 'bay', side=np.array([.25, 1, 0])); c.blob(t, 2 * k, 'twine')
    for s in (-1, 1): c.tube([t, t + T @ np.array([3.4 * s, 2.4, 1]) * k, t + T @ np.array([5 * s, .2, 2]) * k, t + T @ np.array([1 * s, .2, 1]) * k], [.7 * k], 'twine')


def desk(s, y=300, wood='a87450', lite='e4b47c', deep='5c3840'):
    """The top of a counter that many elbows have polished."""
    yy, xx = grid(); f, n = noise(480, 640, 4, 2, 6), noise(480, 640, 60, 3, 7); v = np.clip((yy - y) / 180, 0, 1); grain = np.sin(yy / (2 + 5 * v) + 5 * noise(480, 640, 90, 2, 5) * 6) * .5 + .5; m = yy >= y; s.a[m] = (hx(wood) * (1.10 - .42 * v + .10 * (f - .5) + .10 * (grain - .5) + .2 * (n - .5))[..., None])[m]
    s.a[(yy >= y) & (yy < y + 4)] = hx(lite); s.a[(yy >= y - 4) & (yy < y)] = hx(deep); return f32(s)


def noise_box(s, x0, y0, x1, y1, seed, full, tidy=False):
    """One pigeonhole from close by: a deep box, and letters that lean on each other."""
    r = np.random.default_rng(seed); yy, xx = grid(); m = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); d = np.minimum(np.minimum(xx - x0, x1 - xx) / 26, np.minimum(yy - y0, (y1 - yy) * 1.) / 26); k = np.clip(d, 0, 1)
    s.a[m] = (hx('74503c') * (1 - .62 * k)[..., None])[m]; low = m & ((y1 - yy) < 22) & ((xx - x0) > (y1 - yy) * .9) & ((x1 - xx) > (y1 - yy) * .9); s.a[low] = hx('a87850') if tidy else hx('80583f')
    if not full: return
    x = x0 + 8
    while x < x1 - 14:
        w = 2 * int(r.integers(3, 8)); h = (y1 - y0) * r.uniform(.45, .84); a = r.uniform(-.10, .16); c = ('f4ead4', 'e8d4a8', 'c8b08c', 'b8d0d8', 'd8c4dc', 'ecc878', 'fcfcf4')[r.integers(7)]
        for y in range(int(y1 - h), int(y1) - 4, 2): X = x + (y1 - y) * a; X = np.clip(X, x0 + 2, x1 - w - 2); rect(s, X, y, X + w, y + 2, c); rect(s, X + w - 2, y, X + w, y + 2, '8c7468')
        x += w + 2 * int(r.integers(0, 3))


# ---------------------------------------------------------------- arrival

def shelf():
    """At the very back of a shelf on board, behind everything that has got a name."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 50, 3, 3); cx, cy = 330, 206; q = np.maximum(np.abs(xx - cx) / 300, np.abs(yy - cy) / 190); z = np.clip(q, .24, 1.4); s.a[:] = hx('8c6048') * (.12 + .95 * z ** 1.4)[..., None] * (.86 + .28 * n)[..., None]
    side = np.abs(xx - cx) / 300 > np.abs(yy - cy) / 190; s.a[side] *= .82; plank = np.floor(np.where(side, (yy - cy) / z / 26, (xx - cx) / z / 34)); s.a *= (1 - .07 * (plank % 2))[..., None]; e = np.abs(np.where(side, (yy - cy) / z / 26, (xx - cx) / z / 34) % 1) < .05; s.a[e & (q > .24)] *= .72; m = q < .24; s.a[m] = hx('4c3444'); f32(s)
    s.glow(332, 246, 170, 130, 'ffd890', .55); T = lambda a: rot('y', a)
    def stuff(c, seed, d):
        r = np.random.default_rng(seed)
        for i in range(3): w, h = r.uniform(10, 15), r.uniform(8, 14); y = [0, 0, 24][i]; c.hull((d * (i % 2) * 24 + r.uniform(-3, 3), y + h, -4 * i), slab(w, h, 10, 1), ('kraft', 'mint', 'cream')[(i + seed) % 3], R=T(r.uniform(-14, 14))); c.hull((d * (i % 2) * 24, y + h, 10 - 4 * i), slab(5, 3.4, .6), 'white')
        c.hull((d * 6, 32, 6), drum(8, 6, 14), 'glass'); c.hull((d * 6, 41, 6), drum(1.4, 7, 14, 7), 'mustard')
    big(s, made(40, 34, lambda c: parcel(c, leaf_=True), -18, 14), 332, 262, 2); s.glow(332, 240, 80, 60, 'fff0c0', .30)
    big(s, made(110, 80, lambda c: stuff(c, 3, -1), 14, 12), 214, 318, 3, tint=np.array([.72, .66, .76], np.float32)); big(s, made(110, 80, lambda c: stuff(c, 8, 1), -14, 12), 474, 326, 3, tint=np.array([.72, .66, .76], np.float32))
    rect(s, 0, 386, 640, 394, 'dca470'); rect(s, 0, 394, 640, 480, '6c4438'); f32(s); im, ox, oy = emil_('stand', 0, nod=-4, turn=30, handN=(15, 16, 6)); s.glow(120, 330, 260, 200, 'ffe0a8', .3); big(s, (im, ox, oy), 118, 392, 4, True)
    s.vignette(); dark(s, 408, 440, .2); return s


SLEEVE = ('mint', 'mustard', 'cream', 'navy', 'kraft', 'white', 'sack', 'glass')


def arm(seed):
    """An arm that goes up. No two of them are alike: hands, paws, a mitten, a wing, a claw."""
    kind = seed % 5
    def paint(c):
        r = np.random.default_rng(seed); lean = r.uniform(-7, 7); m = SLEEVE[(seed * 3) % 8]; top = np.array([lean, 46 + r.uniform(-4, 4), 0]); c.tube([(0, -6, 0), (lean * .3, 20, 0), top], [6.4, 5.6, 5], m); c.tube([top - (.6, 3, 0), top + (.2, 1, 0)], [6], 'white' if m != 'white' else 'mint'); fur = ('skin', 'kraft', 'black', 'cream', 'mustard')[kind]; h = top + (lean * .1, 7, 0)
        c.blob(h, (5.2, 5.6, 3.8), fur)
        for i, a in enumerate((-26, -9, 8, 25) if kind != 2 else (-20, 0, 20)): d = np.array([np.sin(np.radians(a - lean)), np.cos(np.radians(a)), 0]); c.tube([h + d * 3, h + d * (10.4 if kind != 1 else 7.6)], [1.9 if kind != 1 else 2.6, 1.6 if kind != 4 else .5], fur, new=i % 2 == 0)
        c.tube([h + (3, -1, 1), h + (9, 3, 2)], [2, 1.5], fur)
    return made(50, 84, paint, 0, 4, 12)


def hands():
    """He has only asked whom it belongs to."""
    s = place('meadow', rays=.5); f32(s); s.glow(320, 130, 360, 300, 'fff0c0', .34)
    def box(c): c.hull((0, 10, 0), slab(20, 10, 14, .8), 'kraft2'); [c.hull((0, y, 14.6), slab(20.4, 1.6, .6), 'kraft') for y in (3, 17)]
    big(s, made(60, 44, box, -14, 12), 320, 366, 3); big(s, tau('rest', 1, nod=-6, handR=(21, 41, 8), handL=(21, 41, -6), elbowR=(0, -1, .4)), 306, 306, 3); big(s, made(44, 40, parcel, -20, 8), 392, 196, 3); big(s, riva('rest', 1, nod=-8), 214, 372, 3)
    r = np.random.default_rng(12); A = [(38 + 62 * i + r.uniform(-8, 8), 400 + r.uniform(-14, 12), 2) for i in range(10)] + [(4 + 68 * i + r.uniform(-8, 8), 470 + r.uniform(-14, 10), 3) for i in range(10)]
    for i, (x, y, k) in enumerate(A): (k == 2 and 230 < x < 400) or big(s, arm(i + 1), x, y + (60 if k == 3 and 200 < x < 440 else 0), k, x > 320, tint=np.array([.9, .86, .94], np.float32) if k == 2 else None)
    s.vignette(); return s


def shell_(k, plain=False):
    """The snail house as large as a house."""
    keep = map_post.canvas; made_ = []

    def canvas(w, h, yaw=0): c = Canvas(int(w * k) + 20, int(h * k) + 10, int(w * k) // 2 + 10, 12, yaw=0, pitch=9); c.world = np.eye(3) * k; c.stretched = True; made_.append(c); return c
    map_post.canvas = canvas
    try: return map_post.shell(plain, dot=3)
    finally: map_post.canvas = keep


def meadow_letters(s, y0):
    """Fields that are folded like letters, seen from the ground."""
    yy, xx = grid(); f, n = noise(480, 640, 5, 2, 9), noise(480, 640, 70, 3, 8); v = (yy - y0) / (480 - y0); z = 1 / np.clip(v + .10, .1, 2); X, Z = (xx - 320) * z / 120 + 40, z * 1.3; i, j = np.floor(X), np.floor(Z); a, b = X - i, Z - j; k = ((i * 7 + j * 5) % 4).astype(int); pal = np.array([hx(c) for c in ('7cb074', 'b8c47c', 'e0cc8c', '90bc94')]); m = yy >= y0; s.a[m] = (pal[k] * (.94 + .16 * (f - .5) + .16 * (n - .5) - .18 * v)[..., None])[m]
    e = m & ((np.minimum(a, 1 - a) < .03) | (np.minimum(b, 1 - b) < .05)); s.a[e] = (hx('4c7c58') * (.9 + .2 * f)[..., None])[e]; e = m & (np.abs(b - 1.1 * np.minimum(a, 1 - a)) < .035); s.a[e] *= .84; return f32(s)


def snailhouse():
    """It was a house that somebody carried. Now it stays, and the mail comes to it."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 80, 4, 12), noise(480, 640, 6, 2, 5); s.a[:] = ramp(np.clip(yy / 310, 0, 1), [(0, '6ca4d8'), (.6, 'b8dcec'), (1, 'fce8cc')])
    for j, (y0, h) in enumerate(((90, 60), (170, 60), (250, 60))): t = y0 - (noise(480, 640, 90 + 30 * j, 4, 41 + j)[60:61] - .46).clip(0) * h * 4; m = (yy > t) & (yy < y0 + 30 + 12 * (f - .5)); s.a[m] = s.a[m] * .3 + hx('fffcf4') * .7
    for j, (y0, h, c) in enumerate(((286, 22, '94c0ac'), (300, 14, '7cb084'))): m = yy > y0 - h * np.sin(xx / 110 + 2 * j) * .5; s.a[m] = (hx(c) * (.94 + .12 * f)[..., None])[m]
    meadow_letters(s, 308); m = (np.abs(xx - 330 + (yy - 330) * .4) < 26 + (yy - 330) * .6) & (yy > 330); s.a[m] = (hx('f0dcb4') * (.9 + .16 * f)[..., None])[m]; f32(s)
    big(s, shell_(1.75), 410, 366, 2); s.glow(356, 320, 90, 90, 'ffe0a0', .4)
    for i, (x, y, a) in enumerate(((96, 66, .3), (170, 120, -.2), (560, 60, .2), (600, 140, -.3), (238, 48, -.4))):
        for u in range(-9, 10, 2): [rect(s, x + u, y + a * u + w, x + u + 2, y + a * u + w + 2, 'ffffff' if abs(abs(u) * .6 - w - 6) > 1.4 else 'a4b4cc') for w in range(-6, 7, 2)]
    f32(s); s.sprite(*of(paperplane, 'idle', 1), 316, 170, 1, shadow=0)
    def counter(c):
        c.hull((0, 10, 0), slab(24, 10, 7, .8), 'kraft2'); [c.hull((x, 10, 7.4), slab(9, 7, .5), 'kraft') for x in (-12, 12)]; c.hull((0, 21, 0), slab(27, 1.6, 9, .6), 'cream'); c.hull((9, 23.4, 3), drum(.9, 4, 16), 'navy'); c.blob((9, 24.6, 3), (3.6, 3, 3.6), 'post'); c.blob((9, 28, 3), .9, 'post'); c.hull((-13, 24.6, 1), slab(5, 2.2, 4, .4), 'kraft'); c.hull((-13, 27.4, 0), slab(4, .9, 3.2, .3), 'mint')
        for x in (-23, 23): c.tube([(x, 21, -6), (x, 45, -6)], [1.1], 'kraft2')
        for i in range(8): x = -28 + 7 * i; c.poly([(x, 50, -9), (x + 7, 50, -9), (x + 7, 42, 9), (x, 42, 9)], 'glass' if i % 2 else 'white', normal=(0, .9, .4)); c.poly([(x, 42, 9), (x + 7, 42, 9), (x + 3.5, 38, 9.4)], 'glass' if i % 2 else 'white', normal=(0, .2, 1), new=False)
    big(s, made(90, 76, counter, 10, 10), 542, 402, 3); big(s, riva('rest', 1, nod=-4, handR=(20, 27, 6)), 286, 410, 3); big(s, tau('rest', 1, nod=-6), 194, 408, 3)
    im, ox, oy = emil_('stand', 1, nod=2); big(s, (im, ox, oy), 84, 404, 3, False)
    def whisk(c): c.tube([(0, 0, 0), (0, 13, 0)], [1.], 'kraft2'); [c.tube([(0, 12, 0), (4 * np.sin(a), 19, 2 * np.cos(a)), (6 * np.sin(a), 25, 3 * np.cos(a))], [1.7, 2.6, 1.6], 'mint', new=i % 3 == 0) for i, a in enumerate(np.linspace(0, 6, 9))]
    big(s, made(26, 36, whisk, 0, 6, 4), 118, 368, 3); s.vignette(); dark(s, 412, 440, .2); return s


def slide():
    """The quickest way past a thousand shelves is through the middle."""
    s = place('slide', rays=.4); f32(s); yy, xx = grid(); k = np.array([.94, .92, 1.0], np.float32)
    for i in range(46): r = np.random.default_rng(i); x, y = r.uniform(0, 640), r.uniform(230, 420); a = np.arctan2(y - 70, x - 260); L = int(r.uniform(14, 60)); [rect(s, x + q * np.cos(a), y + q * np.sin(a), x + q * np.cos(a) + 4, y + q * np.sin(a) + 2, 'e8f0ff') for q in range(0, L, 2)]
    f32(s); T = [(148, 252, 14), (520, 246, -20), (588, 350, 24), (90, 380, -16)]
    for i, (x, y, a) in enumerate(T): big(s, made(40, 40, lambda c: parcel(c, wrap=('kraft', 'mint', 'cream', 'kraft2')[i], T=rot('z', a), leaf_=False), 20 * (-1) ** i, 14, 12), x, y, 2 if i < 2 else 3)
    sled = lambda c: c.hull((0, 2, 0), slab(38, 2, 11, 1), 'cream', R=rot('z', -7))
    big(s, made(100, 34, sled, 14, 14, 12), 296, 388, 4); big(s, riva('sit', 0, lean=-10, pelvis=(-3, 6.5, 0), footR=(13, 2.5, 5), footL=(12, 2.5, -5), handR=(12, 42, 8), handL=(6, 44, -8)), 232, 372, 4); big(s, tau('sit', lean=8, pelvis=(-3, 6.5, 0), footR=(13, 2.5, 5), footL=(12, 2.5, -5), nod=-8, handR=(20, 22, 9)), 344, 386, 4); big(s, of(paperplane, 'idle', 2), 510, 214, 2)
    r = np.random.default_rng(4)
    for i in range(16): x, y = r.uniform(20, 620), r.uniform(60, 330); w = int(4 + y / 40); rect(s, x - w, y - w * .6, x + w, y + w * .6, 'f4ecdc'); rect(s, x - w * .5, y - 2, x + w * .5, y, 'b09c9c')
    f32(s); s.vignette(); return s


# ---------------------------------------------------------------- by the way

def five():
    """One pigeonhole is empty, and it is the only one that somebody dusts."""
    s = Stage(); s.a[:] = hx('8c5c40'); yy, xx = grid(); f = noise(480, 640, 5, 2, 3); s.a *= (.9 + .2 * f)[..., None]; f32(s); w, h = 164, 134
    for j in range(-1, 4):
        for i in range(-1, 5):
            x, y = -8 + i * (w + 10) - 90 * 0, -16 + j * (h + 26); mid = (i, j) == (1, 1); noise_box(s, x, y, x + w, y + h, 31 + i * 7 + j, not mid, mid); rect(s, x - 10, y + h, x + w, y + h + 4, 'dca870'); rect(s, x - 10, y + h + 4, x + w, y + h + 24, 'a87048'); rect(s, x - 10, y + h + 24, x + w, y + h + 26, '5c3838'); rect(s, x + w, y, x + w + 2, y + h, 'd09c68'); rect(s, x + w + 2, y, x + w + 10, y + h, '986444'); f32(s)
            r = np.random.default_rng(90 + i + 7 * j)
            if mid: continue
            rect(s, x + 48, y + h + 7, x + 116, y + h + 21, '8c7458'); [rect(s, x + 54 + 8 * q, y + h + 12, x + 58 + 8 * q, y + h + 16, '54404c') for q in range(7) if r.random() > .25]
            for q in range(26): a = x + r.uniform(-8, w); rect(s, a, y + h - 2 * r.integers(0, 3), a + 2 * r.integers(2, 9), y + h + 2, 'b8a49c')                # dust, everywhere but there
            for q in range(5): u = q * 3; rect(s, x, y + 2 * u, x + 26 - 2 * u, y + 2 * u + 2, 'a09098') if (i + j) % 3 == 0 else None
    f32(s); x, y = -8 + w + 10, -16 + h + 26; rect(s, x + 24, y + h + 3, x + 140, y + h + 25, '6c4430'); rect(s, x + 26, y + h + 4, x + 138, y + h + 24, 'f4cc68'); rect(s, x + 26, y + h + 4, x + 138, y + h + 6, 'fff0b0'); f32(s); s.text('FIVE TO SIX', x + 82, y + h + 9, '4c2c34', 1, None, True); s.glow(x + 82, y + 60, 210, 190, 'ffe4b0', .34); f32(s)
    big(s, riva('rest', 1, nod=-18, handR=(18, 38, 8)), 470, 446, 4, True); s.vignette(); return s


def three():
    """Whoever wants to know what an empty parcel lacks needs only look at the corner on the left."""
    s = soften(place('hall', rays=.4), 3); s.a *= np.array([.84, .80, .86], np.float32); desk(s, 292); s.glow(320, 250, 460, 260, 'ffe4b0', .30)
    def box(c):
        X, Z = 30, 20; c.hull((0, 1, 0), slab(X, 1, Z), 'kraft2'); [c.hull((x, 11, 0), slab(.9, 11, Z), 'kraft') for x in (-X, X)]; c.hull((0, 11, -Z), slab(X, 11, .9), 'kraft2'); c.hull((0, 11, Z), slab(X, 11, .9), 'kraft')
        for s_ in (-1, 1): c.poly([(s_ * X, 22, -Z), (s_ * X, 22, Z), (s_ * (X + 15), 17, Z - 2), (s_ * (X + 15), 17, -Z + 2)], 'kraft', normal=(.2 * s_, 1, .2)); c.poly([(-X, 22, s_ * Z), (X, 22, s_ * Z), (X - 3, 22 + (12 if s_ < 0 else -9), s_ * (Z + 8)), (3 - X, 22 + (12 if s_ < 0 else -9), s_ * (Z + 8))], 'kraft', normal=(0, .8, .6))
        c.hull((-17, 6.4, Z + 1.2), slab(8, 4, .4), 'cream')
    big(s, made(110, 74, box, -16, 24, 12), 320, 322, 4)
    def tag(k):
        def paint(c):
            c.hull((0, 12, 0), slab(17, 11, .7, .3), 'cream'); c.hull((0, 12, .6), slab(15.4, 9.4, .4, .2), 'white'); c.tube([(0, 23, 0), (4, 27, 0), (0, 30, 0), (-4, 27, 0), (0, 23, 0)], [.6], 'twine')
            if k == 0: c.blob((0, 15, 1.4), (3.6, 3.8, .8), 'navy'); c.hull((0, 7.4, 1.4), drum(3.6, 6.4, 14, 3.4), 'navy')
            if k == 1:
                for x, m in ((-6.4, 'mint'), (6.4, 'mustard')): c.hull((x, 8.4, 1.4), slab(4, 4, .6), m); c.poly([(x - 5.4, 12.4, 2), (x + 5.4, 12.4, 2), (x, 17.6, 2)], 'kraft2', normal=(0, 0, 1)); c.hull((x, 7, 2.2), slab(1.2, 2.4, .4), 'navy')
                [c.mark((x, 6 + .4 * np.sin(x), 2.4), hexc('4c3460'), 3) for x in np.arange(-2, 2, .5)]
            if k == 2: c.blob((0, 11.4, 1.6), (10, 4.2, .9), 'glass'); [c.blob((x, 11.8, 2.6), (1.3, 1.3, .5), 'post') for x in (-5, 0, 5)]; c.poly([(-8, 13, 2), (-13, 19, 2), (-10, 10, 2)], 'mint', normal=(0, 0, 1)); c.poly([(-8, 10, 2), (-13, 5, 2), (-5, 8, 2)], 'mint', normal=(0, 0, 1))
        return made(50, 40, paint, 0, 0, 4)
    for k, x in enumerate((112, 320, 528)): d = np.hypot((grid()[1] - x) / 70, (grid()[0] - 450) / 10); s.a[d < 1] *= .7; f32(s); big(s, tag(k), x, 460 - 4 * (k == 1), 3)
    s.vignette(); return s


# ---------------------------------------------------------------- the waiting room

def waiting(): s = place('wait', rays=.4, show=lambda x, k_: k_ < .9 and x > 200, far='lone_far'); f32(s); return s


def bench_(w): return made(int(2 * w) + 30, 60, lambda c: ([c.hull((0, y, -9 - .2 * y), slab(w, 2, 1.1), 'kraft2') for y in (22, 28, 34)], c.hull((0, 14, 0), slab(w + 1, 1.6, 10, .6), 'kraft'), [c.hull((x, 7, z), slab(1.4, 7, 1.4), 'kraft2') for x in (-w + 5, 0, w - 5) for z in (-7, 7)]), 0, 14, 12)


def full():
    """They have been waiting for so long that they know each other's sandwiches."""
    s = waiting(); s.glow(320, 200, 560, 320, 'ffe0b0', .18); big(s, bench_(158), 408, 344, 2)
    for m, x, fl in ((quarryking, 266, 0), (scrapcat, 366, 1), (beige, 462, 0), (magpie, 566, 0)): big(s, of(m, 'idle', 1), x, 352, 2, bool(fl))
    big(s, riva('rest', 1), 156, 430, 3); big(s, tau('rest', 1), 62, 430, 3); s.vignette(); dark(s, 430, 458, .3); return s


def closer(open_=False):
    """There is room for a parcel in the middle, and for everybody around it."""
    s = waiting(); s.a *= np.array([.90, .86, .90], np.float32); f32(s); s.glow(324, 330, 420 if open_ else 300, 280 if open_ else 200, 'ffe8b0', .62 if open_ else .34); lean = dict(nod=16)
    for m, x, y in ((quarryking, 216, 346), (beige, 300, 330), (magpie, 420, 334), (scrapcat, 556, 352)): big(s, of(m, 'idle', 1 + (x > 300)), x, y, 2, x < 320)
    im, ox, oy = of(thestring, 'loose', 0) if open_ else of(thestring, 'limp_a', 1, limpB=1.); big(s, (im, ox, oy), 396, 430, 3)
    if open_:
        s.glow(396, 330, 190, 130, 'fff4d0', .62); r = np.random.default_rng(3)
        for _ in range(26): x, y = 396 + 66 * r.normal(), 330 - abs(80 * r.normal()); q = 2 * int(r.integers(1, 3)); rect(s, x, y, x + q, y + q, 'fff8dc')
        f32(s); big(s, made(28, 30, sheet, 0, 0, 4), 392, 316, 2)
    big(s, tau('rest', 1, **lean), 62, 426, 3); big(s, riva('rest', 1, nod=14, handR=(22, 20, 6)), 156, 432, 3)
    f32(s); s.vignette(); dark(s, 428, 456, .3); return s


def undone(f=closer): return f(True)


def hand(text, size, slant=.24):
    """A line in a hand that somebody has practised for a very long time: even, upright on its line, thin and thick."""
    f = ImageFont.truetype(f'{ART}/fonts/eb-garamond-bold.ttf', size * 4); l, t, r, b = f.getbbox(text, anchor='ls'); pad = 20; im = Image.new('L', (r + 2 * pad + size * 2, size * 6), 0); ImageDraw.Draw(im).text((pad, size * 4), text, 255, f, anchor='ls'); im = im.transform(im.size, Image.AFFINE, (1, slant, -slant * size * 4, 0, 1, 0), Image.BILINEAR); return np.asarray(im.resize((im.width // 4, im.height // 4), Image.BOX)).astype(np.float32) / 255, pad // 4, size


def note_(s, x0, y0, x1, y1, lines, size, gap, first, ink='6c4c3c'):
    """A sheet that has been folded twice and lay in the dark for many years. Below the last line there is room for a name."""
    yy, xx = grid(); n, f = noise(480, 640, 70, 4, 21), noise(480, 640, 5, 2, 4); e = 3 * (noise(480, 640, 9, 2, 6) - .5); m = (xx > x0 + e) & (xx < x1 + e) & (yy > y0 + e) & (yy < y1 + e); sh = np.roll(m, (8, 8), (0, 1)) & ~m; s.a[sh] *= .55; d = np.minimum(np.minimum(xx - x0, x1 - xx), np.minimum(yy - y0, y1 - yy)); s.a[m] = (hx('f4e4c0') * (.95 + .08 * (f - .5) + .14 * (n - .5) - .16 * np.exp(-np.clip(d, 0, 99) / 14))[..., None])[m]
    for q in (1, 2): y = y0 + (y1 - y0) * q / 3; g = m & (np.abs(yy - y) < 1.5); s.a[g] *= .86; g = m & (np.abs(yy - y - 3) < 1.5); s.a[g] = np.clip(s.a[g] * 1.05, 0, 1)
    g = m & (np.abs(xx - (x0 + x1) / 2) < 1.5); s.a[g] *= .90; r = np.random.default_rng(5)
    for _ in range(5): X, Y, R = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(6, 14); g = m & (np.hypot(xx - X, yy - Y) < R); s.a[g] *= np.array([.985, .96, .92])
    for i in range(len(lines) + 1): y = first + gap * i + 4; g = m & (yy // 2 == y // 2) & (xx > x0 + 24) & (xx < x1 - 24) & (xx % 6 < 4); s.a[g] = s.a[g] * .82                                    # lines drawn with a pencil and a ruler
    f32(s)
    for i, t in enumerate(lines):
        a, px, base = hand(t, size); a = np.clip((a - .30) * 2.6, 0, 1); a = np.kron(np.round(a * 3) / 3, np.ones((2, 2), np.float32)); X, Y = (x0 + 34) // 2 * 2 - 2 * px, (first + gap * i) // 2 * 2 - 2 * base; h, w = a.shape; w = min(w, 640 - X); s.a[Y:Y + h, X:X + w] = s.a[Y:Y + h, X:X + w] * (1 - a[:, :w, None]) + hx(ink) * a[:, :w, None]
    return f32(s)


def note():
    """What was in the parcel. There is room for a name, and nobody has written it."""
    s = Stage(); s.a[:] = 0; desk(s, 0, '7c5444', '7c5444', '7c5444'); yy, xx = grid(); f, n = noise(480, 640, 6, 2, 3), noise(480, 640, 40, 3, 5); q = np.abs((xx - 320) * .9 + (yy - 240) * .16) / 300 + 0; w = np.maximum(np.abs((xx - 320) + (yy - 240) * .10) / 292, np.abs((yy - 240) - (xx - 320) * .08) / 222) + .03 * (noise(480, 640, 14, 2, 8) - .5); m = w < 1; s.a[np.roll(m, (10, 10), (0, 1)) & ~m] *= .6; fold = np.abs(np.sin(((xx - 320) + .3 * (yy - 240)) / 97)) < .03; s.a[m] = (hx('c4925c') * (.94 + .16 * (f - .5) + .3 * (n - .5))[..., None])[m]; s.a[m & fold] = hx('946440'); s.a[m & np.roll(fold, 4, 1) & ~fold] = hx('e4bc84'); f32(s)
    note_(s, 96, 74, 544, 404, ('I am sorry,', 'I should have', 'moved over.'), 25, 72, 154); c = [(566, 60), (600, 140), (572, 230), (606, 330), (560, 420), (450, 446), (330, 436)]; P = bezier(np.array([(x, y, 0) for x, y in c], float), 260)
    for i, p in enumerate(P): x, y = p[0] + 7 * np.sin(i / 17), p[1] + 6 * np.cos(i / 23); rect(s, x - 2, y - 2, x + 4, y + 4, '6c5848')
    for i, p in enumerate(P): x, y = p[0] + 7 * np.sin(i / 17), p[1] + 6 * np.cos(i / 23); rect(s, x - 2, y - 2, x + 2, y + 2, 'f4e8c4' if i % 5 else 'b4a48c')
    f32(s); lf = made(34, 26, lambda c: thestring.leaf(c, np.array([-12., 4, 0]), np.array([12., 9, 0]), 4., 'bay', side=np.array([0, 1., 0])), 0, 40, 8); big(s, lf, 596, 446, 2); s.glow(320, 220, 560, 420, 'ffe8b8', .14); s.vignette(); return s


def sheet(c):
    """The note, from so far away that one cannot read it."""
    T = rot('z', -6); c.hull((0, 9, 0), slab(8, 9.6, .5, .1), 'cream', R=T); [c.mark(T @ np.array([x, 6.4 - 3.6 * k, 1.]) + (0, 9, 0), hexc('8c6c5c'), 4) for k in range(3) for x in np.arange(-6, 5 - 2 * (k == 2), .4) if int(x * 2.4) % 4]


def silent():
    """Nobody says anything for a while, and that has not happened in here before."""
    s = waiting(); s.a *= np.array([.84, .82, .92], np.float32); f32(s); s.glow(330, 250, 520, 330, 'ffdca8', .24); big(s, bench_(118), 356, 372, 2)
    big(s, of(quarryking, 'idle', 1, eyes='shut', nod=14, handN=(30, 74, 16), handF=(30, 72, -4)), 280, 366, 2, True)
    def hanky(c): c.blob((0, 9, 0), (9, 7, 4), 'white'); c.poly([(-7, 8, 3), (0, -7, 5), (3, 8, 4)], 'white', normal=(-.3, 0, 1)); c.poly([(1, 8, 3), (8, -6, 4), (9, 9, 3)], 'cream', normal=(.4, 0, 1)); [c.mark((x, 6 + .3 * x, 5), hexc('84a4c0'), 4) for x in np.arange(-6, 6, .6)]
    big(s, made(34, 34, hanky, 0, 6, 14), 316, 226, 2); big(s, of(beige, 'idle', 1, eyes='shut'), 398, 366, 2); big(s, of(scrapcat, 'idle', 1), 494, 364, 2); big(s, of(magpie, 'idle', 2, eyes='shut'), 588, 366, 2)
    big(s, tau('rest', 1, nod=14), 52, 440, 3); big(s, riva('away'), 134, 442, 3); s.vignette(); dark(s, 440, 464, .3); return s


def again():
    """She reads it a second time. It has not become longer."""
    s = soften(waiting(), 4); s.a *= np.array([.78, .74, .84], np.float32); f32(s); s.glow(330, 210, 420, 360, 'ffe4b0', .42); big(s, tau('rest', 1, nod=8), 200, 438, 5); big(s, riva('rest', 1, nod=14, handR=(18, 30, 6), handL=(18, 30, -6), elbowR=(0, -1, .4)), 420, 442, 5, True)
    big(s, made(28, 30, sheet, 0, 0, 4), 318, 326, 4); s.glow(318, 280, 110, 110, 'fff4d0', .3); s.vignette(); dark(s, 440, 466, .3); return s


def back():
    """Emil from behind, his head between his shoulders."""
    c = Canvas(96, 92, 48, 12, yaw=0, pitch=8); c.dot = c.mark = lambda *a, **k: None; p = EF['stand'][0] | dict(nod=16, eyes='shut', turn=0, lean=0, phase=.75, handN=(8, 3, 4), handF=(8, 3, -4)); body = emil.body; body(c, (0, 5.4, 0), rot('y', 100), p)
    return c.finish(emil.MATS, front=1)[0], 48, 80


def wall_():
    """The note hangs on the wall now, where everybody can read it. Somebody has been standing before it for a while."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5), noise(480, 640, 5, 2, 9); bend = 1 + .30 * (yy / 330) ** 1.3; q = ((xx - 320) / bend / 118) % 1; s.a[:] = hx('dcac80') * (.84 + .28 * np.sin(np.pi * q) + .12 * (n - .5) + .05 * (f - .5))[..., None]; s.a[(q < .025) | (q > .975)] = hx('a87460'); s.a[(q > .025) & (q < .045)] = hx('f4d0a0')
    m = (yy > 300) & (yy < 390); u = (xx % 92) / 92; s.a[m] = (hx('94604c') * (1.04 - .1 * ((yy - 300) / 90) + .08 * (f - .5))[..., None])[m]; g = m & (u > .12) & (u < .88) & (yy > 322) & (yy < 380); s.a[g] *= .88; s.a[g & ((yy < 326) | (u < .14))] *= .74; m = (yy >= 300) & (yy < 308); s.a[m] = hx('d8a47c'); m = (yy >= 308) & (yy < 312); s.a[m] = hx('5c3840')
    m = yy >= 390; k = np.floor((xx - 320) / (1 + (yy - 390) / 130) / 54) + np.floor(np.log(1 + (yy - 390) / 26) * 2.2); s.a[m] = np.where((k % 2 == 0)[..., None], hx('b47c64'), hx('94604f'))[m] * (.95 + .1 * f)[m][..., None]; f32(s); s.a *= np.array([.80, .74, .86], np.float32); s.glow(330, 180, 330, 330, 'ffdc9c', .62)
    note_(s, 268, 92, 398, 206, ('I am sorry,', 'I should have', 'moved over.'), 8, 28, 124)
    for x in (276, 388): rect(s, x - 4, 96, x + 4, 104, 'a87434'); rect(s, x - 2, 96, x + 2, 100, 'fcdc7c')
    f32(s); d = np.hypot((xx - 318) / 62, (yy - 424) / 10); s.a[d < 1] *= .6; f32(s); big(s, back(), 324, 428, 3); s.vignette(); dark(s, 440, 466, .3); return s


def three_parcels():
    """A soft one, a rattling one, and one that smells of cinnamon."""
    s = soften(place('hall', rays=.4), 3); s.a *= np.array([.84, .80, .86], np.float32); desk(s, 300); s.glow(320, 270, 560, 260, 'ffe4b0', .30); yy, xx = grid()
    def soft(c):
        c.blob((0, 13, 0), (23, 13, 15), 'cream'); c.blob((-13, 11, 4), (12, 10, 12), 'cream', new=False); c.blob((14, 12, 3), (12, 11, 12), 'cream', new=False); c.tube([(24 * np.cos(a) * .1, 13 + 14 * np.sin(a), 15.6 * np.cos(a)) for a in np.linspace(-1.5, 3.4, 22)], [1.2], 'glass'); c.blob((0, 27.6, 1), 2.6, 'glass')
        for d in (-1, 1): c.tube([(0, 27.6, 1), (8 * d, 30.4, 3), (12 * d, 25.6, 6), (1 * d, 27, 2)], [1.1], 'glass')
        for x, y in ((-16, 16), (13, 17), (-9, 7), (9, 6)): c.tube([(x - 3, y + 1, 15.4), (x + 3, y - 1, 15.6)], [.5], 'kraft', new=False)
    def rattle(c):
        T = rot('z', 5); g = lambda *v: np.array([0, 1.4, 0]) + T @ np.array(v, float); c.hull(g(0, 15, 0), slab(17, 15, 14, .8), 'kraft', R=T); [c.hull(g(x, 15, 0), slab(1.2, 15.5, 14.5), 'mint', R=T) for x in (-7, 7)]; c.hull(g(0, 15, 14.6), slab(17.4, 1.6, .5), 'mustard', R=T); c.poly([g(9, 26, 14.8), g(16, 26, 14.8), g(12.5, 20, 14.8)], 'cream', normal=(0, 0, 1))
    def cinnamon(c):
        c.hull((0, 11, 0), drum(11, 17, 26, 17), 'kraft2'); c.hull((0, 23.4, 0), drum(2, 18, 26, 18), 'kraft'); c.tube([(17.6 * np.cos(a), 11, 17.6 * np.sin(a)) for a in np.linspace(0, 6.3, 40)], [1.2], 'twine'); [c.tube([(-9 + 5 * i, 27 + 1.6 * (i % 2), 6 - 6 * i), (9 + 3 * i, 27.6 + i, -2 - 2 * i)], [1.9], 'kraft2') for i in range(3)]; c.tube([(0, 26, 9), (0, 31, 2), (1, 28, -7)], [.9], 'twine')
    for p, x, yaw in ((soft, 124, -10), (rattle, 320, -20), (cinnamon, 516, 0)): d = np.hypot((xx - x) / 88, (yy - 396) / 14); s.a[d < 1] *= .66; f32(s); big(s, made(74, 64, p, yaw, 16, 10), x, 396, 4)
    for d in (-1, 1): [[rect(s, 320 + d * (92 + 12 * k) + d * 4 * np.sin(a), 300 + 26 * a, 324 + d * (92 + 12 * k) + d * 4 * np.sin(a), 304 + 26 * a, 'fff0c8') for a in np.arange(-.7 + .2 * k, .7 - .2 * k, .06)] for k in range(2)]
    for k in range(3): [rect(s, 486 + 30 * k + 9 * np.sin(q / 13 + k), 262 - q, 490 + 30 * k + 9 * np.sin(q / 13 + k), 264 - q, 'f4c890') for q in range(0, 70 - 14 * abs(k - 1), 2) if q % 24 < 18]
    f32(s); s.vignette(); return s


def door():
    """Counter 1. He has taken off everything but the hat, and holds a door open that leads from the meadow to the meadow."""
    s = Stage(); yy, xx = grid(); f = noise(480, 640, 6, 2, 5); s.a[:] = ramp(np.clip(yy / 310, 0, 1), [(0, '6ca4d8'), (.6, 'b8dcec'), (1, 'fce8cc')])
    for j, (y0, h) in enumerate(((100, 60), (190, 60))): t = y0 - (noise(480, 640, 100 + 30 * j, 4, 51 + j)[60:61] - .46).clip(0) * h * 4; m = (yy > t) & (yy < y0 + 30 + 12 * (f - .5)); s.a[m] = s.a[m] * .3 + hx('fffcf4') * .7
    f32(s); big(s, shell_(.8, True), 566, 316, 2, tint=np.array([.94, .94, 1.], np.float32)); m = (yy > 300 - 8 * np.sin(xx / 100)) & (yy < 316); s.a[m] = hx('8cb890'); meadow_letters(s, 312)
    def frame(c):
        for x in (-19, 19): c.hull((x, 38, 0), slab(2.4, 38, 3.4, .5), 'kraft2')
        c.hull((0, 78, 0), slab(23, 2.8, 4.2, .6), 'kraft2'); c.hull((0, 1, 0), slab(20, 1, 5), 'cream'); T = rot('y', -66); o = np.array([17, 38, 3.]); c.hull(o + T @ np.array([-16.4, 0, 0]), slab(16.4, 36, 1.6, .5), 'glass', R=T)
        for y in (20, -16): c.hull(o + T @ np.array([-16.4, y, 1.6]), slab(11, 12, .6, .4), 'navy', R=T)
        c.blob(o + T @ np.array([-29, 0, 3.4]), 2, 'post'); c.hull((0, 86, 0), slab(11, 5, 1.2, .5), 'cream'); [c.mark((x, 86 + y, 2), hexc('4c3460'), 3) for x, y in [(0, q) for q in np.arange(-3, 3.2, .5)] + [(-1, 2), (-1.6, 1.4)] + [(q, -3) for q in np.arange(-2, 2.2, .5)]]
    big(s, made(100, 116, frame, 14, 8), 250, 400, 3); big(s, of(inspector, 'idle', 1, plain=1, handN=(33, 50, 22), handF=(24, 34, -18), aimN=0.), 424, 408, 3); big(s, tau('rest', 1, nod=-6), 72, 410, 3); s.vignette(); dark(s, 412, 440, .2); return s


def logbook():
    """The page of the log book that has no case. Nobody has signed the note on it."""
    from story_rounds import page
    return page(soften(place('wait', rays=.4, far='lone_far'), 5), 'No case', 'One apology', lambda s: note_(s, 196, 146, 326, 260, ('I am sorry,', 'I should have', 'moved over.'), 8, 28, 178), 'Delivered')


def lifted(still, by, top, bottom):
    """The same higher, because words and buttons lie below it."""
    def paint():
        s = still(); s.a = np.concatenate([s.a[by:], np.repeat(s.a[-8:], by // 8 + 1, 0)[:by]]).astype(np.float32); dark(s, top, bottom, .14); return s
    return paint


three = lifted(three, 120, 340, 392); three_parcels = lifted(three_parcels, 88, 336, 392); closer_, undone_ = closer, undone; closer = lifted(closer_, 72, 372, 408); undone = lifted(undone_, 72, 372, 408)
for n in ('shelf', 'hands', 'snailhouse', 'slide', 'five', 'full', 'silent', 'again'): globals()[n] = lifted(globals()[n], 36, 366, 400)      # two lines are said here


# The stills carry the keys of their slides.
NAMES = dict(post_shelf='shelf', post_hands='hands', post_house='snailhouse', post_slide='slide', post_five='five', post_three='three', post_full='full', post_closer='closer', post_undone='undone', post_note='note',
             post_silent='silent', post_again='again', post_wall='wall_', post_parcels='three_parcels', post_logbook='logbook')
ALL = tuple(NAMES)
