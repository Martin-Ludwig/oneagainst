"""The stills of the thirty-eighth act: a harbour that lacks its pier, and a captain who has no idea where it could be.

A bill is what one pays and what a bird has. This one is so large that a brass band plays in it."""
from story_jail import *
from story_bill import _I, _curve
from story_yesterday import GLYPHS
import buoy, captainbill, deckhand, fishcrate, penguin, minihopper, scene_beak as SB, story_low

story_evenfield.MATS |= {k: v for k, v in SB.low.SEA.items() if k not in story_evenfield.MATS}
GLYPHS.setdefault('K', (1., [[(0, 1.75), (.02, 0)], [(.9, 1.72), (.06, .84), (.96, 0)]]))
NIGHTT = np.array([.80, .84, 1.06], np.float32)
def quay(kind='', show=NONE): return f32(place('pier', rays=0 if kind == 'night' else .4, far=f'pier_{kind}_far' if kind else 'pier_far', show=show))
def bill(an='idle', i=0, **kw): return foe(captainbill, an, i, **kw)
def hand(an='idle', i=0, **kw): return foe(deckhand, an, i, **kw)


def tuba_():
    def paint(c): c.tube([(10, 30, 0), (13, 14, 0), (6, 4, 0), (-6, 4, 0), (-10, 14, 0), (-8, 24, 0)], [3.4], 'goldn'); c.hull((-10, 32, 0), drum(9, 5, 24, 13), 'goldn'); c.hull((-10, 41, 0), drum(1.2, 14, 26), 'goldn'); [c.hull((x, 18, 3), drum(6, 1.8, 12), 'silvern') for x in (-3, 2)]; c.tube([(10, 30, 0), (17, 33, 0)], [1.6], 'goldn')
    return made(56, 60, paint, 0, 12, 8)


def kiosk_():
    def paint(c): c.hull((0, 14, 0), slab(26, 14, 14, 1), 'tealp'); c.hull((0, 30, 0), slab(29, 2, 17, 1), 'papern'); [c.hull((x, 44, z), slab(1.6, 14, 1.6, .4), 'dockp') for x in (-24, 24) for z in (-12, 12)]; [c.hull((-24 + 8 * i, 62, 2), slab(4, 5, 20, 1), ('papern', 'tealp')[i % 2], R=rot('x', 12)) for i in range(7)]; [c.hull((x, 37, 6), drum(5, 3, 14), m) for x, m in ((-10, 'goldn'), (0, 'tealp'), (10, 'ironp'))]
    return made(84, 92, paint, -14, 12, 16)


def beak_what_wrong():
    """On the way. He counts the money that nobody wants."""
    s = lawn(); s.a = blurred(s.a, 3); f32(s); pic(s, baron('watch'), 456, 346, 4); pic(s, tau('rest', 1), 210, 346, 3); pic(s, riva('rest', 1), 90, 344, 3); X, Y = XY()
    for i in range(9): x, y = 340 + 16 * (i % 5) + 8 * (i // 5), 336 - 11 * (i // 5); [s.a.__setitem__(np.hypot((X - x) / r, (Y - y + d) / (r * .6)) < 1, hx(c)) for r, d, c in ((12, 0, '5c3414'), (10, 1, 'c88c2c'), (9, 3, 'f0c050'), (4, 3, 'fce498'))]
    return done(f32(s))


def beak_no_pier():
    """A harbour in which the pier is missing."""
    s = quay(); pic(s, prop(SB.gap_sign), 398, 330, 3); pic(s, hand('idle', 0), 540, 346, 3); pic(s, tau('rest', 1), 214, 346, 3); pic(s, riva('rest', 1), 92, 344, 3); return done(f32(s))


def beak_hire_one():
    """He has three more of those."""
    s = quay(); s.a = blurred(s.a, 2); f32(s); pic(s, baron('call'), 470, 346, 4); pic(s, riva('rest', 1), 214, 346, 4); pic(s, tau('rest', 1), 78, 344, 3); return done(f32(s))


def sea(s, kind=''):
    """Only water and sky."""
    X, Y = XY(); n, f = noise(480, 640, 90, 3, 6) - .5, noise(480, 640, 9, 2, 7) - .5; s.a[:] = ramp(clip(Y / 210), [(0, '58a8d0'), (.6, 'a4dce4'), (1, 'fcecc8')]); w = Y > 206; k = clip((Y - 206) / 180); s.a[w] = ramp(k, [(0, 'a0dcd8'), (.5, '3c94ac'), (1, '1c4c74')])[w]; q = np.sin(X / (6 + (Y - 206) * .14) + 5 * np.sin(Y * .21) + Y * .9) + 2.2 * f > 1.25; s.a[w & q] = hx('d8f8f0'); m = ((X - 130) / 120) ** 2 + ((Y - 60) / 18) ** 2 + .8 * f < 1; s.a[m] = hx('fcfcf4'); return f32(s)


def beak_brass_band():
    """A huge beak on the water, and quiet brass music comes out of it."""
    s = sea(Stage()); pic(s, bill('idle', 0, full=1., eyes='wide'), 440, 448, 3); X, Y = XY(); w = Y > 300 + 3 * np.sin(X / 17); q = sea(Stage()).a; s.a[w] = q[w]; s.a[(np.abs(Y - 301 - 3 * np.sin(X / 17)) < 2.4) & (X > 250)] = hx('f4fffc')
    for x, y, k in ((62, 112, 1.), (116, 66, 1.2), (166, 122, .9), (40, 186, .8)): [s.a.__setitem__(m, hx('24406c')) for m in (np.hypot((X - x) / (9 * k), (Y - y) / (7 * k)) < 1, (np.abs(X - x - 8 * k) < 1.8) & (Y < y) & (Y > y - 34 * k), (np.abs(Y - y + 32 * k - (X - x - 8 * k) * .5) < 4 * k) & (X > x + 7 * k) & (X < x + 22 * k))]
    return done(f32(s))


def beak_inside():
    """Inside the beak: a bench, a kiosk, a brass band, and at the front of the queue a very small one."""
    s = Stage(); X, Y = XY(); n = noise(480, 640, 60, 3, 5) - .5; r = np.hypot((X - 320) / 360, (Y - 210) / 250); s.a[:] = ramp(clip(1.05 - r * .8 + .16 * n), [(0, '5c2c20'), (.4, 'b0683c'), (.75, 'f0ac68'), (1, 'fcd8a0')])
    for i in range(7): x = -40 + 120 * i; s.a[np.abs(X - x - 46 * np.sin(Y / 150 + 1) * (i - 3) * .5) < 3 + Y * .006] *= np.array([.86, .78, .74])
    m = Y < 46 + 20 * np.cos((X - 320) / 210); s.a[m] = hx('e8b040'); s.a[m & (Y > 38 + 20 * np.cos((X - 320) / 210))] = hx('8c4c14'); k = Y > 318 - 10 * np.cos((X - 320) / 180); s.a[k] = ramp(clip(.6 + .4 * n), [(0, 'a05c38'), (1, 'e4a070')])[k]; f32(s); s.glow(320, 60, 360, 150, 'fff4c8', .4); f32(s)
    pic(s, kiosk_(), 520, 338, 3); P = [('idle', 74, 0), ('idle', 150, 2)]; [pic(s, foe(penguin, a, i), x, 338, 2, True) for a, x, i in P]; pic(s, tuba_(), 60, 336, 2); pic(s, tuba_(), 196, 338, 1, True); pic(s, riva('rest', 1), 302, 344, 3); minihopper.small(s.a, X, Y, hx, 420, 338, 3.); return done(f32(s))


def beak_wet_hair():
    """She has swum home, in real water, and is very proud."""
    s = quay(); X, Y = XY(); d = np.hypot((X - 448) / 86, (Y - 344) / 12); s.a[d < 1] = hx('5ca8c0'); s.a[(d < .8) & (Y < 342)] = hx('a8e0e4'); pic(s, story_low.child('up'), 448, 346, 4); [s.a.__setitem__(np.hypot((X - x) / 4, (Y - y) / 6) < 1, hx(c)) for x, y, c in ((392, 210, 'a8e0e4'), (508, 196, 'a8e0e4'), (384, 262, '5cb4d0'), (520, 254, '5cb4d0'), (416, 150, 'd8f8f8'), (486, 144, 'd8f8f8'))]; pic(s, riva('rest', 1), 230, 346, 4); pic(s, tau('rest', 1), 92, 344, 3); return done(f32(s))


def beak_sneeze():
    """He sneezes, and half of the village stands there again, a little damp."""
    s = quay('back'); pic(s, bill('empty_glad', 0), 512, 346, 2); X, Y = XY(); pic(s, tuba_(), 330, 344, 2); pic(s, hand('idle', 0), 262, 346, 2, True); pic(s, foe(penguin, 'idle', 0), 372, 346, 1); pic(s, tau('rest', 1), 178, 346, 2); pic(s, riva('rest', 1), 96, 346, 2); r = np.random.default_rng(6)
    for x, y in zip(r.integers(20, 420, 34), r.integers(30, 300, 34)): m = np.hypot((X - x) / 2.6, (Y - y) / 4) < 1; s.a[m] = hx(('d8f8f8', '80c8d8')[(x + y) % 2])
    return done(f32(s))


def beak_for_friends():
    """The money lies under his foot. For friends he flies for free."""
    s = quay('back'); s.a = blurred(s.a, 2); f32(s); pic(s, bill('empty_glad', 0), 484, 348, 2); pic(s, baron('bow'), 262, 346, 3, True); pic(s, tau('rest', 1), 84, 344, 3); X, Y = XY(); [[s.a.__setitem__(np.hypot((X - x) / r, (Y - y + d) / (r * .6)) < 1, hx(c)) for r, d, c in ((11, 0, '5c3414'), (9, 1, 'c88c2c'), (8, 3, 'f0c050'))] for x, y in ((452, 350), (470, 354), (548, 353))]; return done(f32(s))


def beak_receipt():
    """On the back of the receipt."""
    s = Stage(); s = planks(s); s.a = s.a * .62; f32(s); slip(s, 3, True); X, Y = XY()
    for i, (l, x, y) in enumerate((('One very big mouth.', 146, 134), ('Knows how to', 148, 190), ('keep it shut.', 150, 228))): write(s, l, x, y, 11.6, '3c4c80', 81 + i, k=2.2)
    pen = lambda pts, w=1.6: [s.a.__setitem__(seg(X, Y, p, r) < w, hx('3c4c80')) for p, r in zip(pts, pts[1:])]; pen(ring_(476, 178, 15, 14)); pen(ring_(472, 174, 2, 2)); pen([(463, 184), (384, 194), (380, 200), (386, 200), (464, 190)]); pen(_curve([(386, 201), (400, 236), (444, 236), (466, 191)])); pen([(464, 164), (462, 154), (490, 154), (488, 166)]); f32(s); return end_page(s)


# ---------------------------------------------------------------- after the end

def beak_chalk():
    """Night at the pier. He has come back alone and writes something under the beak. One does not see what."""
    s = quay('night'); pic(s, bill('write', 0), 452, 346, 2, tint=NIGHTT); pic(s, foe(fishcrate, "idle", 0), 236, 352, 2, tint=NIGHTT); pic(s, baron("reach"), 236, 292, 2, True, tint=NIGHTT); X, Y = XY(); s.a[seg(X, Y, (306, 236), (314, 224)) < 3.4] = hx('fcfcff'); s.glow(310, 226, 34, 30, 'ffffff', .3); r = np.random.default_rng(2); [s.a.__setitem__(np.hypot(X - x, Y - y) < 1.6, hx('dce4fc')) for x, y in zip(r.integers(296, 330, 7), r.integers(240, 300, 7))]; return done(f32(s))


SCENES = dict(beak_what_wrong='was-mache-ich-falsch', beak_no_pier='kein-steg', beak_hire_one='wir-mieten-einen', beak_brass_band='die-blaskapelle', beak_wet_hair='nasse-haare', beak_inside='im-schnabel', beak_sneeze='er-niest', beak_for_friends='fuer-freunde', beak_receipt='die-quittung', beak_chalk='mit-kreide')
NAMES = {n: n for n in SCENES}
