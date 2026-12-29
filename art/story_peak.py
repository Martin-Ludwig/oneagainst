"""The stills of the twenty-fourth act: three hats, a mountain that listens, and somebody who has gone again.

What counts lies above y 335, for below it stands what is said. One sees the scout only from far away and from behind. Nobody here is evil, and Aunt Winter
least of all: her brows are always worried. Red is the cloth of the two and nothing else."""
import functools
import numpy as np
from PIL import Image
import auntwinter, bellringer, hero, latch, letterbox, ringmaster, scene_low as L, scene_peak as P, story_yard as Y, story_shelf, townsfolk
from clock import drum
from mountain import HUSH
from raster import Canvas, bezier, crag, hexc, rot, slab
from scene import blur, noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_evenfield import made
from story_low import grid
from story_moor import NONE, foe, mouse, shell
from story_passage import HF, PF, done, low, of, seg
from story_post import f32
from story_yesterday import GLYPHS, arc, clip, paper, planks, wide, write
from story_dusk import half
from story_yard import little, smith
import partner, story_evenfield

story_evenfield.MATS |= {k: v for k, v in HUSH.items() if k not in story_evenfield.MATS} | townsfolk.MATS | {'bluep': HUSH['enamel'], 'steelp': HUSH['metalp']}
GLYPHS |= dict(F=(.95, [[(.94, 1.75), (.04, 1.72), (.02, 0)], [(.04, .92), (.7, .95)]]), H=(1.1, [[(0, 1.75), (.02, 0)], [(1.02, 1.75), (1., 0)], [(.02, .92), (1., .94)]]))
CALM = dict(sheathed=True, bare=True); NIGHT = np.array([.62, .70, .98], np.float32); DUSK = np.array([.80, .78, .96], np.float32)
def tau(pose='rest', i=1, tied=False, **kw): return (hero.draw_tied if tied else hero.draw_snow)(of(HF, pose, i, hero.stills()) | CALM | dict(axe=False) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, **kw): return partner.draw_snow(of(PF, pose, i, partner.stills()) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def ringer(an='idle', i=1, **kw): return foe(bellringer, an, i, **kw)
def aunt(an='idle', i=0, **kw): return foe(auntwinter, an, i, **kw)
def lock(an='idle', i=0, **kw): return foe(latch, an, i, **kw)


# ---------------------------------------------------------------- what comes again and again

def green_hat():
    """Of felt, with a feather. It is folded in the middle."""
    def paint(c): c.hull((0, 3, 0), drum(1.4, 21, 30), 'firm', R=rot('z', 3)); c.hull((0, 9.6, 0), drum(6, 13, 26, 10.6), 'firm'); c.hull((0, 16.4, 0), drum(1.6, 10.6, 22, 7), 'firm', new=False); c.tube([(-9, 17.4, 2), (0, 15.4, 4), (9, 17.4, 2)], [1.3], 'navyh'); c.hull((0, 6, 0), drum(1.7, 13.6, 26), 'mustard'); c.tube([(11, 7, 9), (17, 17, 9), (17, 30, 7), (12, 38, 6)], [1.2, 3.2, 2.8, .7], 'creamw')
    return made(62, 56, paint, -12, 20, 8)


def post_hat():
    """The blue one, with a small horn of brass."""
    def paint(c): c.hull((0, 6, 0), drum(4, 13.6, 26, 14), 'bluep'); c.hull((0, 11.6, -1), drum(2.6, 14, 26, 18), 'bluep'); c.hull((0, 14.8, -1), drum(1.4, 18, 26, 15), 'bluep', new=False); c.hull((0, 3.6, 0), drum(1.8, 14.2, 26), 'navyh'); c.blob((0, 2.6, 13), (11.6, 1.7, 7.4), 'navyh'); c.tube([(8 * np.cos(a) * .55, 9 + 3.4 * np.sin(a), 15.6) for a in np.linspace(-.4, 5, 13)], [1.2], 'gold'); c.hull((5.6, 11.4, 15.4), drum(1.4, 1, 10, 2.8), 'gold')
    return made(56, 44, paint, -14, 20, 8)


def wool_hat():
    """A knitted one with a bobble. It is the one that has been worn most."""
    def paint(c):
        c.blob((0, 9, 0), (14, 12, 12.6), 'plum'); c.hull((0, 4.4, 0), drum(3.8, 14.6, 28), 'creamw'); c.blob((1, 23, 0), (5.6, 5.4, 5.4), 'creamw')
        for y in (12, 13.4): [c.mark((13.4 * np.sin(a) * np.sqrt(1 - ((y - 9) / 12) ** 2), y + 1.2 * abs(np.sin(a * 6)), 12.8 * np.cos(a) * np.sqrt(1 - ((y - 9) / 12) ** 2)), hexc('f0c860'), 3) for a in np.linspace(-1.5, 1.5, 90)]
        for a in np.linspace(-1.4, 1.4, 11): [c.mark((14.7 * np.sin(a), y, 14.7 * np.cos(a)), hexc('bca49c'), 2) for y in np.arange(1.4, 7.6, .5)]
    return made(50, 46, paint, -10, 18, 8)


HATS = green_hat, post_hat, wool_hat


def tin_(open_=False):
    """The lunch tin of the scouts, shut and ready to go."""
    def paint(c): c.hull((0, 6, 0), slab(17, 6, 8, 2), 'bluep'); c.hull((0, 13, 0), slab(18, 1.8, 9, 2), 'steelp'); c.tube([(-6, 15, 0), (-5, 19, 0), (5, 19, 0), (6, 15, 0)], [1.1], 'steelp'); c.hull((-4, 6, 8.4), slab(6, 3.6, .4, .8), 'creamw')
    return made(52, 38, paint, -16, 16, 8)


def snowy(s, y0, pal=('6c84c4', 'b4c8ec', 'f4f8ff'), amp=8, seed=3):
    """Snow in front, from y0 down to the lower edge."""
    yy, xx = grid(); n, f = noise(480, 640, 90, 3, seed), noise(480, 640, 6, 2, 8) - .5; top = y0 + amp * np.sin(xx / 74 + seed) + amp * .5 * np.sin(xx / 29 + 2 * seed); m = yy > top; s.a[m] = ramp(clip(.92 - (yy - top) / 260 + .30 * (n - .5) + .05 * f), [(0, pal[0]), (.55, pal[1]), (1, pal[2])])[m]; e = m & (yy < top + 5); s.a[e] = hx(pal[2]); return f32(s)


def step(s, x, y, k=1., turn=0., col='7c90cc'):
    """The print of one boot in the snow."""
    yy, xx = grid(); a = np.radians(turn); u, v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a), -(xx - x) * np.sin(a) + (yy - y) * np.cos(a)
    for cx, cy, rx, ry in ((0, -4, 7, 7), (0, 7, 5.4, 4)): m = ((u - cx * k) / (rx * k)) ** 2 + ((v * 1.7 - cy * k) / (ry * k)) ** 2 < 1; s.a[m] = hx(col); l = m & (v * 1.7 > cy * k + ry * k * .35); s.a[l] = clip(s.a[l] * 1.18)


def trail(s, pts, k0=1.4, k1=.4, n=14, col='7c90cc'):
    q = np.array(bezier([(*p, 0) for p in pts], n))[:, :2]
    for i, (x, y) in enumerate(q): d = q[min(i + 1, n - 1)] - q[max(i - 1, 0)]; d = d / (np.linalg.norm(d) + 1e-6); k = k0 + (k1 - k0) * i / (n - 1); step(s, x + (-1) ** i * -d[1] * 9 * k, y + (-1) ** i * d[0] * 5 * k, k, np.degrees(np.arctan2(d[1], d[0])) * .5 + (45 if d[0] < 0 else -45) * 0, col)
    return f32(s)


def flakes_(s, n=70, seed=2, box=(0, 0, 640, 330)):
    r = np.random.default_rng(seed)
    for _ in range(n): x, y, q = r.integers(box[0], box[2]) // 2 * 2, r.integers(box[1], box[3]) // 2 * 2, 2 if r.random() < .7 else 4; s.a[y:y + q, x:x + q] = hx('f4f8ff')
    return f32(s)


@functools.cache
def night_far(light=True):
    """The mountain, blue and steep, and one light high up on it."""
    img = L.sky((0, '101848'), (.35, '20306c'), (.7, '40589c'), (1, '6c84bc')); L.stars(img, 60, 150, 5); P.mount(img, 640, 120, 230, '6c84c0', '34488c', 12, haze='5068a8'); P.mount(img, 90, 140, 220, '6c84c0', '34488c', 5, haze='5068a8'); P.mount(img, 372, 4, 270, 'a8bce8', '3c5098', 9, foot=300, haze='6078b4')
    a = np.dstack([np.concatenate([img, np.repeat(img[-1:], 40, 0)])[:320], np.ones((320, 720))]); return np.kron(clip(a[::2, ::2]), np.ones((2, 2, 1))).astype(np.float32)


def outside(kind=0., glow=0., up=0, light='night'):
    """The hatch of our ship from outside, with snow on the step. up: how far the picture is moved up."""
    s = shell(Stage(), kind, glow); s.a = np.roll(s.a, -up, 0); f32(s)
    if light == 'morning': s.a = s.a * np.array([.92, .98, 1.10], np.float32)
    if light == 'night': s.a = s.a * np.array([.46, .52, .80], np.float32)
    return f32(s)


def hut_room(night=False, window=(454, 56, 574, 156), seed=1):
    """A hut from inside. It is as large as a cupboard: three steps from wall to wall."""
    s = Stage(); yy, xx = grid(); f, n = noise(480, 640, 5, 2, 6) - .5, noise(480, 640, 60, 3, seed + 4) - .5; b = np.floor(yy / 44); s.a[:] = ramp(clip(.60 + .08 * np.sin(b * 7) + .10 * n + .10 * f + .05 * np.sin(xx / 17 + 3 * np.sin(yy / 5 + b))), [(0, '542c30'), (.5, '9c6448'), (1, 'd49c6c')]); m = yy % 44 < 3; s.a[m] *= .58; m = (yy % 44 >= 3) & (yy % 44 < 5); s.a[m] = clip(s.a[m] * 1.2)
    rect(s, 0, 288, 640, 296, '5c3434'); m = yy >= 296; s.a[m] = ramp(clip(.62 - (yy - 296) / 240 + .10 * f + .10 * n), [(0, '3c2430'), (.5, '7c4c40'), (1, 'b88460')])[m]; [s.a.__setitem__(m & (np.abs(xx - 320 - (x - 320) * (1 + (yy - 296) / 150)) < 1.6), hx('4c2c30')) for x in range(20, 640, 74)]
    if window:
        x0, y0, x1, y1 = window; rect(s, x0 - 10, y0 - 10, x1 + 10, y1 + 10, '4c2c30'); rect(s, x0 - 8, y0 - 8, x1 + 8, y1 + 8, 'dcb080'); pane = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); s.a[pane] = ramp(clip((yy - y0) / (y1 - y0)), [(0, '1c2c68' if night else '6c94cc'), (1, '6078b4' if night else 'd4e4f8')])[pane]
        hill = pane & (yy > y1 - 30 + 12 * np.sin(xx / 23)); s.a[hill] = hx('94acdc' if night else 'f0f6fc'); rect(s, (x0 + x1) // 2 - 3, y0, (x0 + x1) // 2 + 3, y1, 'dcb080'); rect(s, x0, (y0 + y1) // 2 - 3, x1, (y0 + y1) // 2 + 3, 'dcb080'); m = (xx > x0 - 14) & (xx < x1 + 14) & (np.abs(yy - y1 - 10 + 4 * np.sin(xx / 11)) < 7); s.a[m] = hx('f4f8ff')
    return f32(s)


def hook_(s, x, y, k=1., worn=0.):
    """One hook of brass on its plate. worn: the paint of the wall below it is rubbed off."""
    yy, xx = grid()
    if worn: m = np.hypot((xx - x) / 34, (yy - y - 62) / 46) + .16 * (noise(480, 640, 12, 3, 5) - .5) * 2 < 1; s.a[m] = s.a[m] * .35 + hx('ecc894') * .65 * worn
    rect(s, x - 12 * k, y - 8 * k, x + 12 * k, y + 18 * k, '2c1828'); rect(s, x - 10 * k, y - 6 * k, x + 10 * k, y + 16 * k, 'b87828'); rect(s, x - 10 * k, y - 6 * k, x + 10 * k, y - 2 * k, 'f0c050')
    p = [(x, y + 6 * k), (x, y + 26 * k), (x + 8 * k, y + 34 * k), (x + 18 * k, y + 32 * k), (x + 21 * k, y + 22 * k)]
    for w, c in ((9 * k, '2c1828'), (5.4 * k, 'e4ac40')): s.a[np.minimum.reduce([seg(xx, yy, a, b) for a, b in zip(p, p[1:])]) < w / 2 + 1] = hx(c)
    return f32(s)


# ---------------------------------------------------------------- arrival

def three():
    """Three hats in the snow before the hatch. Each lies for itself, so that one can tap it."""
    s = outside(0., 1., 30, 'morning'); snowy(s, 262); trail(s, [(320, 420), (316, 380), (322, 340), (320, 308)], 1.5, 1., 6)
    yy, xx = grid()
    for x in (122, 320, 518): m = np.hypot((xx - x) / 78, (yy - 318) / 15) < 1; s.a[m] = s.a[m] * .72 + hx('5c74bc') * .22
    f32(s); [big(s, h(), x, 322, 3) for h, x in zip(HATS, (122, 320, 518))]; return done(flakes_(s, 34, 4))


def on_the_table():
    """All three on the table. Beside them the snow has melted around the shape of a full rucksack."""
    from story_yesterday import galley
    s = f32(galley()); s.a = blur(s.a, 1.6) * .80; f32(s); yy, xx = grid(); f = noise(480, 640, 5, 2, 6) - .5; g = np.sin(yy / (3.4 + (yy - 196) / 60) + 1.4 * np.sin(xx / 90)); m = yy > 196; s.a[m] = ramp(clip(.72 - (yy - 196) / 330 + .06 * g + .10 * f), [(0, '5c3434'), (.5, 'a86c48'), (1, 'e4b07c')])[m]; rect(s, 0, 194, 640, 200, 'fcd8a4'); f32(s)
    X, Y = 540, 270; u, v = (xx - X) / 62, (yy - Y) / 44; box = lambda cx, cy, w, h, r=.2: np.hypot(np.maximum(np.abs(u - cx) - w + r, 0), np.maximum(np.abs(v - cy) - h + r, 0)) - r
    bag = np.minimum.reduce([box(0, .12, .62, .80, .3), box(0, -.86, .84, .20, .2), box(-.80, .36, .22, .42), box(.80, .36, .22, .42)]); n = noise(480, 640, 9, 3, 5) - .5
    s.a[bag < 0] = s.a[bag < 0] * .62; rim = (bag < .12 + .20 * n) & (bag >= 0); s.a[rim] = hx('f0f6fc'); r = (bag >= .12) & (bag < .42) & (noise(480, 640, 3, 2, 9) > .70); s.a[r] = hx('dce8f8'); m = (np.abs(box(0, .12, .62, .80, .3) + .16) < .03) & (v > .1); s.a[m] *= .75; f32(s)                       # the bag, its two pockets and the blanket on top
    for (h, x, y) in zip(HATS, (206, 310, 406), (300, 300, 300)): m = np.hypot((xx - x) / 52, (yy - y + 4) / 10) < 1; s.a[m] *= .66; big(s, h(), x, y, 2 if h is not green_hat else 2)
    f32(s); big(s, mouse('idle', 0), 92, 326, 4); return done(f32(s), (320, 120, 560, 320, 'ffd890', .16))


def three_tracks():
    """The hatch from outside. The tracks begin on its step, and then they part."""
    s = outside(0., 1., 148, 'morning'); snowy(s, 172, amp=5)
    for P_ in ([(312, 186), (300, 230), (210, 270), (60, 340)], [(320, 188), (322, 236), (324, 290), (330, 400)], [(328, 186), (344, 230), (440, 262), (596, 330)]): trail(s, P_, .5, 1.9, 13)
    return done(flakes_(s, 40, 6))


def coat(kind):
    """One coat as it hangs from its hook: tau, emil, long, short."""
    m, w, h = dict(tau=('bluep', 15, 34), emil=('teal', 7, 15), long=('mustard', 13, 40), short=('plum', 16, 26))[kind]
    def paint(c):
        c.new(); [c.blob((0, 56 - i * h / 9, 0), (w * (.62 + .42 * i / 9), h / 9 + 2.4, 6), m, new=False) for i in range(10)]; [c.tube([(s * w * .55, 54, 2), (s * w * 1.02, 48 - h * .2, 4), (s * w * 1.05, 52 - h * .62, 5)], [w * .27, w * .24], m) for s in (-1, 1)]
        c.tube([(0, 54, 6), (0, 56 - h, 7)], [.6], 'nose'); [c.blob((2.6, 50 - i * h / 5, 7.4), 1.2, 'gold') for i in range(1, 5)]; c.tube([(-5 * w / 15, 58, 2), (0, 54.6, 6), (5 * w / 15, 58, 2)], [2.2], 'creamw' if kind != 'long' else 'planks')
    return made(48, 72, paint, -10, 6, 6)


def hooks():
    """The wall beside the hatch: over every hook stands a name, and under every one hangs a coat. She has no hook, for her cape never hangs anywhere. Nobody says it."""
    s = planks(Stage()); s.a = s.a * np.array([.70, .62, .66], np.float32); f32(s); Y.board(s, 24, 470, 92, 34, ('8c5840', 'c08858', '5c3434'))
    for i, (name, kind) in enumerate((('Tau', 'tau'), ('Emil', 'emil'), ('guest', 'long'), ('guest', 'short'))):
        x = 84 + 110 * i; paper(s, x - 42, 42, x + 42, 78, 'fbf0d4', (), 3 + i); write(s, name.replace('Emil', 'Emil'), x - wide(name, 13) / 2 + 2, 68, 13, '3c4c80', 4 + i, 2.6); big(s, coat(kind), x + 6, 312 if kind != 'emil' else 318, 3); f32(s); hook_(s, x, 100, .8)
    f32(s); big(s, riva('rest', 1, nod=8), 556, 336, 5, True); f32(s); big(s, wool_hat(), 478, 240, 2); return done(f32(s), (300, 150, 560, 340, 'ffd8a0', .14))


def mountain():
    """Blue and steep, and a single light. The Bell Ringer greets with the brows."""
    s = Stage(); s.a[:] = 0; a = night_far(); s.a[:320] = a[:320, 40:680, :3]; f32(s); yy, xx = grid(); x, y = 330, 118; rect(s, x - 10, y - 4, x + 12, y + 10, '1c2450'); rect(s, x - 14, y - 10, x + 16, y - 4, 'dce8fc'); rect(s, x - 2, y, x + 6, y + 8, 'fff0a0'); f32(s); s.glow(x + 2, y + 4, 190, 150, 'ffc860', .62); f32(s)
    snowy(s, 272, ('24346c', '5068a8', 'a8bce8'), 10, 6); [big(s, f(), X, Y_, k) for f, X, Y_, k in ((fir_, 40, 300, 3), (fir_, 610, 296, 3), (fir_, 540, 284, 2))]; f32(s); big(s, ringer('hush', 0), 168, 338, 3, tint=DUSK); big(s, riva('rest', 1), 516, 338, 3, True, tint=DUSK); big(s, tau('rest', 1, nod=-10), 432, 338, 3, True, tint=DUSK); return done(flakes_(f32(s), 40, 9))


def prop(fn, *a, yaw=0, pitch=8):
    """A thing of the places, in the size of a still."""
    w, h, y, p, paint, _ = fn(*a); return made(w + 16, h + 20, paint, y if yaw is None else yaw, pitch)


def fir_(): return prop(P.fir, 1)


def buried_bell():
    """The snow has come down from the roof, and where the bell stood there is a heap."""
    s = f32(place('slope', rays=.35, show=lambda x, k: k > .9 or k < .4)); s.glow(320, 160, 640, 420, 'e8f4ff', .12); f32(s)
    def frame(c):
        for x in (-26, 26): c.hull((x, 32, 0), slab(2.8, 32, 2.8, .5), 'planks')
        c.hull((0, 60, 0), slab(31, 2.4, 3, .4), 'planks2')
        for q in (-1, 1): c.hull((q * 17, 74, 0), slab(23, 1.8, 14, .4), 'planks2', R=rot('z', -34 * q))
        c.blob((21, 76, 0), (12, 3, 13), 'snowm', R=rot('z', -34)); c.tube([(0, 58, 0), (0, 40, 0)], [1.1], 'steelp')
        c.blob((0, 2, 4), (40, 15, 18), 'snowm'); c.blob((-12, 14, 5), (21, 14, 14), 'snowm', new=False); c.blob((14, 11, 6), (19, 13, 13), 'snowm', new=False); c.hull((2, 30, 4), drum(5, 9, 22, 6.4), 'gold'); c.hull((2, 36, 4), drum(1.6, 6.4, 20, 3), 'gold'); c.blob((0, 23, 9), (15, 6, 10), 'snowm')
        g = np.random.default_rng(3); [c.blob((g.uniform(-34, 34), g.uniform(26, 66), g.uniform(6, 16)), g.uniform(1.2, 3), 'snowm') for _ in range(16)]
    big(s, made(120, 108, frame, -12, 8, 14), 366, 330, 3); f32(s); big(s, ringer('ears', 0), 118, 336, 3); return done(f32(s))


# ---------------------------------------------------------------- on the way

def tie_the_knot():
    """In the cabin above the abyss: the end of his scarf and the end of her cape."""
    s = f32(place('cable', rays=.35, show=lambda x, k: x < 60 or x > 660)); big(s, riva('rest', 1), 196, 336, 5); big(s, tau('rest', 1, tied=True), 452, 336, 5, True); f32(s); yy, xx = grid(); X, Y_ = xx // 2 * 2 + 1., yy // 2 * 2 + 1.
    def cloth(pts, pal, w0=9., w1=17., fringe=0):
        """A flat strip with folds along it. It is narrow at the neck and wide at its end."""
        q = np.array(bezier([(*p, 0) for p in pts], 61))[:, :2]; D = np.stack([np.hypot(X - a, Y_ - b) for a, b in q[::1]]); i = D.argmin(0); d = np.diff(q, axis=0, append=q[-1:] * 2 - q[-2:-1]); d /= np.linalg.norm(d, axis=1)[:, None]; u, v = X - q[i, 0], Y_ - q[i, 1]; off = u * -d[i, 1] + v * d[i, 0]; w = w0 + (w1 - w0) * (i / 60) ** .7; end = (i >= 60) & (u * d[60, 0] + v * d[60, 1] > 0)
        s.a[(np.abs(off) < w + 3) & ~end & (D.min(0) < w + 6)] = hx('241424'); m = (np.abs(off) < w) & ~end & (D.min(0) < w + 4); t = off / w; s.a[m] = ramp(clip(.56 - .30 * t + .20 * np.sin(t * 5.2 + i * .05)), pal)[m]
        for j in np.linspace(-.85, .85, 6): p = q[-1] + np.array([-d[60, 1], d[60, 0]]) * w1 * j; e = p + d[60] * 11 + (0, 3); m = seg(X, Y_, p, e); s.a[m < 3.6] = hx('241424'); s.a[m < 1.6] = hx('ffb070')
        f32(s)
    HIS, HERS = [(0, '6c1830'), (.45, 'c02c38'), (.8, 'e85040'), (1, 'ff9668')], [(0, '581434'), (.45, 'a42444'), (.8, 'd04450'), (1, 'f08070')]
    cloth([(224, 212), (262, 226), (300, 262), (372, 246)], HERS); cloth([(424, 206), (384, 214), (352, 258), (276, 258)], HIS)
    return done(f32(s), (320, 230, 300, 220, 'ffe0c0', .14))


def first_hut():
    """One hook, one chair, and a tin that is ready to go."""
    s = hut_room(); hook_(s, 128, 96, 1.6)
    def chair(c): c.hull((0, 17, 0), slab(11, 1.6, 10, .5), 'planks'); [c.tube([(x, 16, z), (x * 1.1, 0, z * 1.1)], [1.7], 'planks2') for x in (-9, 9) for z in (-8, 8)]; [c.tube([(x, 17, -9), (x, 40, -11)], [1.7], 'planks2') for x in (-9, 9)]; [c.hull((0, y, -10.4), slab(10, 2.4, .8, .5), 'planks') for y in (28, 36)]
    def table(c): c.hull((0, 25, 0), slab(24, 1.8, 13, .5), 'planks'); [c.tube([(x, 24, z), (x, 0, z)], [1.9], 'planks2') for x in (-20, 20) for z in (-9, 9)]
    big(s, made(44, 58, chair, 24, 12, 8), 232, 326, 4); big(s, made(66, 46, table, -10, 12, 8), 452, 332, 4); f32(s); big(s, tin_(), 456, 238, 3); return done(f32(s), (500, 110, 380, 300, 'dcecff', .24))


def same_boots():
    """The second hut. The same chair and the same tin, and before the door the same pair of boots: the left one has a hole."""
    s = hut_room(window=(40, 50, 150, 150), seed=3); rect(s, 402, 40, 588, 292, '3c2030'); rect(s, 406, 44, 584, 292, '7c4834'); [rect(s, x, 48, x + 3, 292, '54302c') for x in (450, 494, 538)]; rect(s, 414, 90, 576, 104, '54302c'); rect(s, 414, 220, 576, 234, '54302c'); rect(s, 416, 92, 574, 96, 'a8705c'); f32(s)
    def boots(c):
        for x, hole in ((-15, 1), (15, 0)):
            c.hull((x, 22, -3), drum(15, 7.6, 18, 8.4), 'leather'); c.blob((x, 6, 5), (8.6, 7, 14), 'leather'); c.hull((x, 1.4, 4), slab(8.8, 1.6, 14.6, 4), 'nose'); c.hull((x, 37, -3), drum(2, 9.4, 18), 'creamw'); [c.tube([(x - 4, 12 + 5 * i, 6.4 - .5 * i), (x + 4, 14 + 5 * i, 6.4 - .5 * i)], [.8], 'creamw') for i in range(4)]
            if hole: [c.mark((x - 1 + u, 7.6 + v, 20), hexc('2c1828' if np.hypot(u / 4.6, v / 3.8) < .8 else 'f0c894'), 9) for u in np.arange(-5, 5.1, .5) for v in np.arange(-4.4, 4.5, .5) if np.hypot(u / 4.6, v / 3.8) < 1 + .12 * np.sin(5 * np.arctan2(v, u))]
    big(s, made(80, 60, boots, -14, 20, 10), 494, 322, 4); f32(s); big(s, riva('rest', 1, nod=8), 118, 336, 4); big(s, tau('rest', 1, nod=8, tied=True), 234, 336, 4); return done(f32(s), (470, 230, 340, 260, 'ffe4b8', .22))


def warm_stool():
    """A single stool, and her real hand on it. Somebody has just stood up."""
    s = hut_room(window=(470, 40, 600, 146), night=True, seed=2); s.a = s.a * np.array([.72, .68, .80], np.float32); f32(s); s.glow(310, 210, 440, 300, 'ff9c50', .44); f32(s)
    def stool(c): c.hull((0, 25, 0), drum(2.6, 23, 34), 'planks'); [c.tube([(15 * np.cos(a), 24, 13 * np.sin(a)), (20 * np.cos(a), 0, 18 * np.sin(a))], [2.6], 'planks2') for a in (.5, 2.6, 4.7)]; c.tube([(17 * np.cos(.5), 11, 15 * np.sin(.5)), (17 * np.cos(2.6), 11, 15 * np.sin(2.6))], [1.6], 'planks2')
    big(s, made(66, 52, stool, 0, 24, 14), 330, 330, 6); f32(s); yy, xx = grid(); X, Y_ = xx // 4 * 4 + 2., yy // 4 * 4 + 2.
    def part(d, pal, t): s.a[d < 4] = hx('241424'); m = d < 0; s.a[m] = ramp(clip(t), pal)[m]
    SLEEVE, SKIN = [(0, '144850'), (.5, '2c8480'), (1, '84d0c0')], [(0, 'b4684c'), (.5, 'f0b88c'), (1, 'ffe4c0')]
    d = seg(X, Y_, (40, 30), (212, 130)); w = 40.; part(d - w, SLEEVE, .72 - (Y_ - 30 - (X - 40) * .58) / 90); d = seg(X, Y_, (196, 118), (222, 134)); part(d - 44, [(0, 'a8949c'), (.5, 'e8dcd0'), (1, 'ffffff')], .8 - (Y_ - 126) / 100 + .10 * np.sin(X / 7 + Y_ / 5))      # a cuff of fur
    fingers = [((286, 164), (356, 170)), ((290, 174), (376, 184)), ((284, 184), (374, 198)), ((272, 190), (350, 208))]; palm = np.minimum(seg(X, Y_, (232, 142), (288, 176)) - 27, 99)
    for a, b in fingers: part(seg(X, Y_, a, b) - 10, SKIN, .66 - (Y_ - a[1] - (X - a[0]) * .16) / 34)
    part(palm, SKIN, .78 - (Y_ - 140 - (X - 232) * .5) / 80); part(seg(X, Y_, (262, 178), (296, 206)) - 10, SKIN, .60 - (Y_ - 190) / 50)
    m = (np.hypot((xx - 320) / 100, (yy - 210) / 14) < 1) & (yy > 208) & (s.a[..., 0] > .7) & (s.a[..., 2] < .5); f32(s)
    for x in (412, 442, 470): p = np.abs(xx - x - 7 * np.sin(yy / 13 + x)) < 2.6; q = p & (yy > 96) & (yy < 180); s.a[q] = s.a[q] * .55 + hx('ffe4b8') * .45
    return done(f32(s))


LIST = (('Tau', 'soup', 'c44c3c'), ('Emil', 'nuts', 'b07c40'), ('Smith', 'stew', '94603c'), ('Nana Flake', 'pie', 'b4d0e8'), ('Hopper', 'jam', '7c4c9c'), ('Bell Ringer', 'oats', 'd8b888'))


def the_list():
    """A long list on the wall: everybody that he has ever visited, and what they like to eat."""
    s = hut_room(window=None, seed=5); s.a = s.a * .74; f32(s); paper(s, 178, 12, 560, 352, 'fbf0d4', (.34, .67), 4); yy, xx = grid()
    for i, (who, what, col) in enumerate(LIST):
        y = 60 + 48 * i; write(s, who, 210, y, 14.5, '3c4c80', 3 + i, 2.8); write(s, what, 398, y, 13, 'a0583c', 9 + i, 2.6)
        x = 522; m = (np.hypot((xx - x) / 20, (yy - y + 6) / 13) < 1) & (yy > y - 8); s.a[m] = hx('5c6ca0'); m = np.hypot((xx - x) / 20, (yy - y + 8) / 5) < 1; s.a[m] = hx(col); rect(s, 204, y + 18, 536, y + 20, 'dcc8b0')
    f32(s); [s.a.__setitem__(np.hypot(xx - x, yy - 22) < 5, hx('d8a040')) for x in (196, 542)]; big(s, riva('rest', 1, nod=-8), 60, 336, 3); big(s, tau('rest', 1, nod=-12, tied=True), 132, 336, 3); return done(f32(s), (380, 170, 520, 380, 'ffe8c0', .18))


def sock_bell(a='teal', b='creamw'):
    """By the wayside: a bell that wears a sock."""
    def paint(c): c.hull((0, 5, 0), slab(12, 5, 8, 1.4), 'planks2'); P.drift(c, 0, 9, 4, 14, 3, 8, 2); P.sock(c, 0, 30, 0, 1.1, a, b)
    return made(56, 62, paint, 0, 10, 8)


def striped_bell(): return sock_bell('mustard', 'plum')


def two_dents():
    """A seat with two dents. The one is from him, and the other, with corners, from his rucksack."""
    def paint(c):
        c.hull((0, 15, 0), slab(34, 5, 13, 2), 'teal'); c.hull((0, 38, -11), slab(34, 17, 3, 2), 'teal'); [c.hull((x, 5, 0), slab(2.4, 5, 10, .4), 'planks2') for x in (-28, 28)]; c.tube([(-34, 56, -11), (34, 56, -11)], [1.5], 'brass'); dark, light = hexc('185c64'), hexc('60bcb0')
        for u in np.arange(-34, 34, .5):
            for v in np.arange(-13, 13, .5):
                e = np.hypot((u + 15) / 11, v / 8.6); q = max(abs(u - 15) / 10, abs(v) / 8.4)
                for w in (e, q): w < 1 and c.mark((u, 20, v), dark if w < .84 else hexc('0c3440') if v < 0 else light, 3)
    return made(84, 72, paint, -10, 26, 12)


def three_hooks(after=False):
    """A wall with three hooks. The paint is worn below only one of them. after: somebody has swept the floor."""
    s = hut_room(window=None, seed=9); yy, xx = grid(); m = yy < 288; s.a[m] = s.a[m] * .45 + hx('6ca49c') * .42; f32(s); [hook_(s, x, 104, 1.1, 1. if x == 320 else 0.) for x in (216, 320, 424)]
    if after:
        s.a[yy > 296] = clip(s.a[yy > 296] * 1.16); f32(s); big(s, made(24, 66, lambda c: (c.tube([(0, 14, 0), (4, 60, -4)], [1.4], 'planks'), c.hull((0, 9, 0), slab(6, 6, 2.6, 1), 'mustard'), c.hull((0, 14, 0), slab(6.4, 1.2, 3, .5), 'plum')), 0, 8, 6), 456, 322, 3)
    else:
        r = np.random.default_rng(4)
        for _ in range(60): x, y = r.integers(160, 480), r.integers(300, 326); rect(s, x, y, x + r.integers(2, 9), y + 2, ('4c2c30', 'e0ecfc', 'c89868')[r.integers(3)])
    return f32(s)


# ---------------------------------------------------------------- on the ridge

def ridge(bright=1., show=None, tint=NIGHT, far=None):
    """The ridge at night. show: which of its things stand there."""
    s = f32(place('ridge', rays=.3, show=show or NONE)) if far is None else f32(place('ridge', rays=.3, show=show or NONE, far=far)); s.a = s.a * bright; return f32(s)


def lantern_(k=1.): return made(int(26 * k) + 4, int(36 * k) + 6, lambda c: P.lamp(c, 0, 0, 0, k), 0, 10, 6)


def scout(wind=0.):
    """A thin figure in a long coat, from behind: a full rucksack, a bedroll on it, and no hat. The hair stands up as it does when one has worn a hat all day."""
    def paint(c):
        for s in (-1, 1): c.tube([(3.4 * s, 16, 0), (3.6 * s, 3, 0)], [2.4, 2.1], 'planks2'); c.blob((3.8 * s, 2, 1), (2.8, 2.2, 3.8), 'leather')
        c.new(); [c.blob((0, y, 0), (8.4 - .10 * (y - 14), 4, 6), 'firm', new=False) for y in range(14, 40, 3)]; [c.tube([(7 * s, 38, 0), (10 * s, 29, 1), (8.6 * s, 21, 2)], [2.8, 2.2], 'firm') for s in (-1, 1)]; [c.blob((8.6 * s, 20, 2), 2.2, 'creamw') for s in (-1, 1)]
        c.hull((0, 30, 7), slab(8, 9.6, 4.6, 2), 'planks'); c.hull((0, 36, 11), slab(7, 4, 1.4, 1), 'planks2'); c.hull((0, 24, 12), slab(4.4, 3.6, 1.4, 1), 'planks2'); c.tube([(-9, 42.6, 7), (9, 42.6, 7)], [3.4], 'teal'); [c.tube([(x, 39, 10), (x, 46.4, 8)], [.7], 'nose') for x in (-5, 5)]
        c.blob((0, 50, 0), (5.6, 6, 5.6), 'dogw'); c.blob((0, 52, 1), (6.4, 5.4, 6), 'planks2'); [c.tube([(x, 55, 0), (x * 1.5 + 2 * wind, 60 - abs(x) * .3, 0)], [1.6, .5], 'planks2') for x in (-4, -1.4, 1.4, 4)]
    return made(44, 78, paint, 14, 6, 8)


def rim_light(im, col, dx=1):
    """Only a dark outline against the sky, with one light edge."""
    a, ox, oy = im; a = a.copy(); on = a[..., 3] > 0; a[on, :3] = (a[on, :3] * .34 + np.array([26, 30, 74]) * .5).astype(np.uint8); e = on & ~np.roll(on, -dx, 1); a[e, :3] = (hx(col) * 255).astype(np.uint8); return a, ox, oy


def on_the_ridge():
    """Far away on the edge stands somebody thin, and without a hat."""
    s = ridge(.92); yy, xx = grid(); top = 214 - 40 * np.exp(-((xx - 420) / 150) ** 2) + 5 * np.sin(xx / 41); m = (yy > top) & (yy < 300); s.glow(430, 150, 360, 260, 'a8c0f8', .34); f32(s); s.a[m] = ramp(clip(1 - (yy - top) / 110 + .12 * (noise(480, 640, 60, 3, 4) - .5)), [(0, '4458a0'), (.6, '7890d0'), (1, 'd4e4fc')])[m]; f32(s)
    big(s, rim_light(scout(1.), 'd8e8ff'), 424, 178, 2); snowy(s, 268, ('24346c', '5068a8', 'a4b8e8'), 8, 6); trail(s, [(210, 330), (290, 300), (360, 262), (418, 186)], 1.3, .4, 12, '5468ac'); big(s, riva('rest', 1), 74, 338, 4, tint=DUSK); big(s, tau('rest', 1, nod=-6, tied=True), 168, 338, 4, tint=DUSK); return done(flakes_(f32(s), 60, 3))


def master(call=False):
    """The Ringmaster from Long Dusk. He has a trumpet along, and he has been waiting for years that somebody asks him to use it."""
    return foe(ringmaster, 'idle', 1, tune=1., lean=-4 if call else 3, nod=-16 if call else 6, handN=(33, 58 if call else 44, 18), handF=(27, 54 if call else 40, -6), eyes='shut' if call else 'open')


def friends(call=False):
    """Who has come along, from the left to the right: figure, x, y, size, turned round. Every one of them has brought a lantern."""
    F = lambda **kw: _folk(**(kw | dict(look='sing' if call else 'calm')))
    return [(F(coat='mint', hat='mustard', hair='gold', build='tall', prop='lamp'), 34, 300, 2, False), (F(coat='plum', hat='cream', prop='lamp'), 100, 314, 2, False), (smith(), 168, 304, 2, False), (master(call), 566, 310, 2, False), (ringer('ears' if call else 'ask', 0), 462, 318, 2, True), (F(coat='mustard', hat='navy', build='tall', hair='silver', prop='lamp'), 616, 300, 2, True)]


@functools.cache
def _folk(**q):
    c = townsfolk.folk(**q); M = story_evenfield.MATS | townsfolk.MATS; return c.finish(M | {'red': M['plum']}, front=1)[0], c.ox, c.h - c.oy


def crowd(call=False, tint=DUSK):
    s = ridge(.95); [s.glow(x, 250, 170, 150, 'ffc060', .34) for x in (90, 250, 420, 560)]; f32(s)
    for im, x, y, k, fl in sorted(friends(call), key=lambda f: f[2]): big(s, im, x, y, k, fl, tint=tint * (1.12, 1.0, .86)); f32(s)
    big(s, prop(P.skied, 1, yaw=0, pitch=14), 320, 326, 3); f32(s); big(s, mouse('idle', 1), 286, 234, 2, tint=DUSK * (1.12, 1., .86)); i, ox, oy = little(); big(s, (half(i), ox // 2, oy // 2), 378, 236, 2, tint=DUSK * (1.12, 1., .86)); f32(s)
    for x, y, k in ((66, 326, 2), (138, 332, 2), (508, 332, 2), (578, 326, 2)): big(s, lantern_(), x, y, k); s.glow(x, y - 20, 120, 100, 'ffc060', .40); f32(s)
    return s


def table_on_skis():
    """The round table on its skis, and all of them with lanterns."""
    return done(crowd(), (320, 230, 420, 260, 'ffc870', .18))


def trumpet():
    """All of them call at once, the Ringmaster has a trumpet, the Bell Ringer holds both ears, and above them the snow comes loose."""
    s = crowd(True); yy, xx = grid(); n = noise(480, 640, 40, 3, 4)
    low_ = 78 + 22 * np.sin(xx / 58 + 1) + 10 * np.sin(xx / 21) + 30 * (n - .5); m = yy < low_; s.a[m & (yy > low_ - 6)] = hx('5468ac'); q = m & (yy <= low_ - 6); s.a[q] = ramp(clip(.35 + (yy + 10) / 120 + .3 * (n - .5)), [(0, '7c94d4'), (.5, 'bcd0f4'), (1, 'f8fcff')])[q]
    c = q & (np.abs(yy - low_ * .52 - 6 * np.sin(xx / 13)) < 2.4); s.a[c] = hx('3c5098'); f32(s); r = np.random.default_rng(4)
    for _ in range(26): x, y, z = r.integers(10, 630), r.integers(86, 132), r.integers(3, 8); d = np.hypot(xx - x, yy - y); s.a[d < z + 2] = hx('3c5098'); s.a[d < z] = hx('dce8fc'); s.a[(d < z) & (yy < y)] = hx('ffffff')
    for x, y, f in ((112, 176, 1), (164, 196, 1), (478, 128, -1), (486, 160, -1)):
        for a in (-.5, 0, .5): p = (x + f * 14 * np.cos(a), y + 14 * np.sin(a)); s.a[seg(xx, yy, p, (p[0] + f * 11 * np.cos(a), p[1] + 11 * np.sin(a))) < 1.7] = hx('fff0c0')
    return done(f32(s))


def white():
    """It is white, and then it is quiet. One track goes on over the edge."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 120, 3, 6) - .5; s.a[:] = ramp(clip(.95 - yy / 1500 + .12 * n), [(0, 'a4b8e4'), (.6, 'dce8f8'), (1, 'fcfeff')]); top = 118 + 12 * np.sin(xx / 120 + 1); m = yy < top; s.a[m] = ramp(clip(yy / 130), [(0, 'c8d8f4'), (1, 'eef4fc')])[m]; f32(s); return trail(s, [(200, 470), (300, 350), (260, 240), (392, 128)], 2.4, .45, 17, 'a0b4e4')


def lanterns_on():
    """One after the other the lanterns go on again. They stick in the snow, and so do their friends. All of them are fine."""
    s = ridge(.80); yy, xx = grid(); heads = [(0, 60, 292), (1, 158, 306), (2, 250, 300), (3, 392, 304), (4, 486, 308), (5, 580, 296)]; L_ = friends()
    big(s, prop(P.skied, 1, yaw=0, pitch=14), 320, 322, 3, tint=NIGHT); f32(s); s.glow(326, 212, 210, 170, 'ffc060', .62); f32(s)
    for i, x, y in heads:
        s.glow(x, y - 40, 170, 140, 'ffc060', .30); f32(s); im, ox, oy = L_[i][0]; h = {2: 34, 3: 48}.get(i, 40); im = im[:int(np.nonzero(im[..., 3].any(1))[0][0]) + h]; big(s, (im, ox, im.shape[0]), x, y, 2, L_[i][4], tint=DUSK)
        d = np.hypot((xx - x) / 54, (yy - y - 12) / 22); d2 = np.hypot((xx - x - 5) / 26, (yy - y + im.shape[0] * 2 - 2) / 9); s.a[d < 1.06] = hx('4c60a8'); s.a[d < 1] = ramp(clip(1 - (yy - y + 8) / 34), [(0, '7c94d4'), (1, 'ecf4ff')])[d < 1]; f32(s)
    for x, y in ((108, 318), (208, 326), (438, 326), (536, 318), (320, 334)): big(s, lantern_(), x, y, 2); s.glow(x, y - 20, 150, 120, 'ffc060', .46); f32(s)
    return done(flakes_(s, 50, 5))


def in_the_hatch():
    """A large white somebody leans in the hatch, as warm as a kitchen."""
    s = outside(1., 0, 6); s.glow(330, 200, 460, 420, 'ffb860', .40); f32(s); big(s, aunt('idle', 0, tilt=-10, lean=-7), 326, 330, 2); snowy(s, 318, ('24346c', '5068a8', 'a4b8e8'), 6, 5); s.glow(330, 334, 420, 60, 'ffb860', .4); return done(flakes_(f32(s), 60, 7))


def black_tip():
    """Beside her stands something thin with a black tip, and keys."""
    s = outside(1., 0, 6); s.glow(320, 200, 460, 420, 'ffb860', .34); f32(s); big(s, aunt('idle', 0, tilt=8), 210, 332, 2); snowy(s, 316, ('24346c', '5068a8', 'a4b8e8'), 5, 5); f32(s); big(s, lock('idle', 0), 452, 334, 4); return done(flakes_(f32(s), 50, 8))


# ---------------------------------------------------------------- the end

def shaken_off():
    """She shakes the snow out of her fur. It was a lovely evening."""
    s = ridge(1., lambda x, k: k > .85 or k < .4); s.glow(330, 200, 520, 360, 'b8c8ff', .16); f32(s); big(s, aunt('shake', 2), 326, 338, 2); yy, xx = grid(); r = np.random.default_rng(6)
    for _ in range(46): a, d = r.uniform(-.2, 3.3), r.uniform(120, 250); x, y, z = 326 + d * np.cos(a), 200 - d * .62 * np.sin(a), r.integers(2, 8); m = np.hypot(xx - x, yy - y); s.a[m < z + 1] = hx('4c60a8'); s.a[m < z] = hx('f0f6ff')
    return done(f32(s))


def two_rattles():
    """She follows the track, slowly. He rattles a door in passing, and then once more."""
    s = ridge(1.); s.glow(180, 200, 380, 300, 'ffc070', .16); f32(s); big(s, prop(P.hut, 1, 0, yaw=-14), 486, 330, 3, tint=DUSK); f32(s); trail(s, [(610, 330), (420, 322), (260, 306), (160, 270)], 1.1, .5, 15, '5468ac'); i, ox, oy = aunt('idle', 1); big(s, (half(i), ox // 2, oy // 2), 150, 268, 2, tint=DUSK); f32(s); big(s, lock('lock', 1), 408 + 112, 334, 2, tint=DUSK)
    yy, xx = grid()
    for x, y, d in ((462, 224, -1), (462, 262, -1)): [s.a.__setitem__(seg(xx, yy, (x + d * (6 + 5 * i), y - 8), (x + d * (9 + 5 * i), y + 8)) < 1.8, hx('fff0c0')) for i in (0, 1)]
    return done(flakes_(f32(s), 50, 9))


def dark_lighthouse():
    """Far below lies the coast. Every town has a light, only the one with the lighthouse has none any more, and snow lies on it like a cap."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 90, 4, 6) - .5, noise(480, 640, 6, 2, 3) - .5; s.a[:] = ramp(clip(yy / 150), [(0, '0c1440'), (.6, '24346c'), (1, '40548c')]); r = np.random.default_rng(2)
    for _ in range(60): x, y = r.integers(0, 320) * 2, r.integers(0, 50) * 2; s.a[y:y + 2, x:x + 2] = hx('c8d4f8')
    sea = yy > 128; s.a[sea] = ramp(clip(.30 + .5 * (yy - 128) / 200 + .16 * np.sin(yy / 4 + 5 * n) * (yy - 128) / 200), [(0, '34488c'), (1, '182860')])[sea]
    coast = 176 + 34 * np.sin(xx / 96 + .6) + 14 * np.sin(xx / 33) + 22 * n; land = yy > coast; s.a[land] = ramp(clip(.72 - (yy - coast) / 220 + .5 * n + .12 * f), [(0, '1c2450'), (.5, '34447c'), (1, '6c80b8')])[land]; e = land & (yy < coast + 4); s.a[e] = hx('90a4d8'); f32(s)
    for x, y, k in ((70, 262, 5), (128, 300, 4), (560, 236, 5), (596, 286, 4), (480, 306, 4), (222, 316, 3)):
        s.glow(x, y, 120, 90, 'ffb850', .42); f32(s)
        for i in range(k): a, b = x + 20 * i - 10 * k, y + 5 * (i % 2); rect(s, a, b - 12, a + 14, b + 4, '141c40'); s.a[(np.abs(xx - a - 7) < 10 - (yy - b + 24) * -.8) & (yy > b - 24) & (yy <= b - 12) & (np.abs(xx - a - 7) < (yy - b + 24) * .8)] = hx('c4d4f4'); rect(s, a + 4, b - 8, a + 10, b - 2, 'ffe090')
    f32(s); X, Y = 330, 250
    for x, y in ((250, 262), (282, 256), (376, 256), (408, 266), (302, 270), (358, 272)): rect(s, x - 10, y - 14, x + 10, y + 4, '10183c'); m = (np.abs(xx - x) < (yy - y + 28) * .9) & (yy > y - 28) & (yy <= y - 14); s.a[m] = hx('e0ecfc'); rect(s, x - 3, y - 8, x + 3, y - 2, '24305c')
    w = 13 + (yy - 150) * .07; m = (np.abs(xx - X) < w) & (yy > 150) & (yy < Y + 6); s.a[m] = hx('28346c'); q = m & (xx > X + 2); s.a[q] = hx('3c4c88'); [s.a.__setitem__(m & (np.abs(yy - y) < 9), hx('54649c')) for y in (180, 218)]; rect(s, X - 18, 146, X + 18, 152, '10183c'); rect(s, X - 11, 126, X + 11, 146, '10183c'); rect(s, X - 8, 130, X + 8, 144, '242e58')
    d = np.hypot((xx - X) / 24, (yy - 128) / 20); m = (d < 1.12) & (yy < 134); s.a[m] = hx('4c60a8'); m = (d < 1) & (yy < 132); s.a[m] = ramp(clip((xx - X) / 60 + .6), [(0, 'b4c8f0'), (1, 'ffffff')])[m]; f32(s)
    snowy(s, 318, ('24346c', '5068a8', 'a4b8e8'), 8, 9); return done(f32(s))


def at_the_telescope():
    """Both of them at the telescope, and between them the knot."""
    s = ridge(1.); s.glow(320, 240, 420, 260, 'ffc070', .16); f32(s); big(s, prop(P.telescope), 330, 330, 3, tint=DUSK); f32(s); big(s, riva('rest', 1, nod=10), 512, 338, 4, True, tint=DUSK); big(s, tau('rest', 1, nod=12, tied=True), 124, 338, 4, tint=DUSK); f32(s)
    yy, xx = grid(); X, Y_ = xx // 2 * 2 + 1., yy // 2 * 2 + 1.; q = np.array(bezier([(160, 236, 0), (240, 326, 0), (400, 326, 0), (484, 246, 0)], 41))[:, :2]; D = np.stack([np.hypot(X - a, Y_ - b) for a, b in q]); d, i = D.min(0), D.argmin(0); s.a[d < 11] = hx('1c1430'); m = d < 8; s.a[m] = ramp(clip(.58 - (Y_ - q[i, 1]) / 20 + .16 * (np.abs(Y_ - q[i, 1] + 2) < 1.6)), [(0, '6c1830'), (.5, 'c43440'), (1, 'f07858')])[m]
    for x, y, rx, ry in ((304, 300, 15, 11), (338, 300, 15, 11)): e = np.hypot((X - x) / rx, (Y_ - y) / ry); s.a[e < 1.3] = hx('1c1430'); s.a[(e < 1.1)] = hx('d84048'); s.a[(e < 1.1) & (Y_ < y - 3)] = hx('f07858'); s.a[e < .42] = hx('1c1430')
    e = np.hypot((X - 321) / 11, (Y_ - 302) / 12); s.a[e < 1.3] = hx('1c1430'); s.a[e < 1.] = hx('c43440'); s.a[(e < 1.) & (Y_ < 299)] = hx('f07858'); return done(flakes_(f32(s), 40, 4))


def piece_of_track():
    """On deck: a map, and on it a piece of a footprint in frozen snow. One corner is held by a lantern."""
    s = planks(Stage()); s.a = s.a * np.array([.46, .46, .62], np.float32); f32(s); s.glow(520, 120, 640, 460, 'ffb860', .42); f32(s); paper(s, 64, 20, 566, 338, 'e8d8b0', (.33, .66), 6); yy, xx = grid(); n = noise(480, 640, 70, 3, 4) - .5
    pen = lambda pts, c='8c7458', w=1.7: [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]
    for k in (0, 1, 2): pen([(330 + (64 + 40 * k) * np.cos(t) * 1.3, 128 + (34 + 22 * k) * np.sin(t) + 8 * np.sin(3 * t + k)) for t in np.linspace(0, 6.3, 45)], 'b89c74', 1.3)
    pen([(300, 140), (330, 84), (346, 106), (362, 92), (392, 140)], '6c5848', 2.); pen([(318, 106), (328, 112), (338, 104)], '6c5848', 1.6)
    for i in range(12): x, y = 392 + 13 * i, 160 + 40 * np.sin(i / 3.4) + 5 * i; pen([(x, y), (x + 7, y + 3 * np.cos(i / 3.4))], 'a0583c', 2.)
    f32(s); X, Y = 212, 206; a = .3; u, v = (xx - X) * np.cos(a) + (yy - Y) * np.sin(a), -(xx - X) * np.sin(a) + (yy - Y) * np.cos(a); edge = np.maximum(np.abs(u) / 88, np.abs(v) / 116) + .07 * np.sin(5 * np.arctan2(v, u) + 1) + .7 * n; s.a[np.roll(edge < 1, (8, 8), (0, 1)) & (edge >= 1)] *= .62; m = edge < 1; s.a[m] = ramp(clip(.70 + .5 * n - (yy - Y) / 500), [(0, '94b0e0'), (.6, 'dce8f8'), (1, 'ffffff')])[m]; s.a[m & (edge > .95)] = hx('7c98d0')
    sole = (np.hypot(u / 44, (v + 34) / 58) < 1) & (v < 30); heel = np.hypot(u / 36, (v - 72) / 32) < 1; t = (sole | heel) & m; s.a[t] = hx('8ca4d8'); s.a[t & ~np.roll(t, (6, 5), (0, 1))] = hx('5c74b4'); ribs = t & (np.abs((v + 6 * np.abs(u) / 20) % 20 - 10) < 3); s.a[ribs] = hx('b8ccf0'); hole = np.hypot((u - 6) / 15, (v + 52) / 13) < 1; s.a[hole & m] = hx('f4f8ff'); s.a[hole & m & (np.hypot((u - 6) / 15, (v + 52) / 13) > .8)] = hx('6c84c4'); f32(s)
    s.glow(520, 200, 330, 300, 'ffc870', .34); f32(s); big(s, lantern_(1.3), 524, 316, 4); return done(f32(s))


def logbook():
    """The page of this day, with three hats and one pair of boots."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, l in enumerate(('One scout,', 'three hats.', 'He was', 'not lost.')): write(s, l, 346, 98 + 34 * j + 34 * (j > 1), 13.4, '3c4c80', 3 + j, k=2.6)
    pen = lambda pts, c='3c4c80', w=1.7: [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; b = np.linspace(0, 6.3, 25)
    X = 142; pen([(X + 34 * np.cos(t), 122 + 6 * np.sin(t)) for t in b]); pen([(X - 19, 118), (X - 15, 98), (X, 102), (X + 15, 98), (X + 19, 118)]); pen([(X + 14, 114), (X + 26, 96), (X + 22, 72), (X + 16, 90), (X + 14, 114)], 'a87848')
    X = 252; pen([(X - 24, 122), (X - 24, 104), (X + 24, 104), (X + 24, 122), (X - 24, 122)]); pen([(X - 24, 104), (X - 32, 92), (X, 84), (X + 32, 92), (X + 24, 104)]); pen([(X - 26, 124), (X - 34, 132), (X - 4, 130), (X, 122)]); pen([(X + 5 * np.cos(t), 112 + 5 * np.sin(t)) for t in b], 'a87848')
    X = 196; pen([(X + 26 * np.cos(t), 186 - 34 * np.sin(t)) for t in np.linspace(0, np.pi, 15)]); pen([(X - 29, 186), (X + 29, 186), (X + 29, 200), (X - 29, 200), (X - 29, 186)]); pen([(X + 8 * np.cos(t), 144 + 8 * np.sin(t)) for t in b]); pen([(X - 24, 170), (X - 12, 164), (X, 171), (X + 12, 164), (X + 24, 170)], 'a87848')
    for X in (166, 222): pen([(X - 10, 236), (X - 10, 278), (X - 26, 284), (X - 26, 294), (X + 10, 294), (X + 10, 236), (X - 10, 236)]); pen([(X - 10, 246), (X + 10, 246)])
    pen([(150 + 4 * np.cos(t), 287 + 4 * np.sin(t)) for t in b], 'a87848'); f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


def ready_cup():
    """Night, and a door from inside. There is an empty chair, and a cup that still steams. She puts the cup straight."""
    s = hut_room(night=True, window=None, seed=7); s.a = s.a * np.array([.46, .44, .68], np.float32); f32(s); yy, xx = grid(); rect(s, 58, 26, 226, 292, '181428'); rect(s, 64, 32, 220, 292, '4c3444'); [rect(s, x, 36, x + 3, 292, '30202c') for x in (102, 142, 182)]; [rect(s, 70, y, 214, y + 12, '30202c') for y in (74, 224)]; rect(s, 104, 104, 182, 172, '181428'); rect(s, 108, 108, 178, 168, '34488c'); rect(s, 108, 150, 178, 168, 'a4b8e8'); rect(s, 141, 104, 145, 172, '181428'); rect(s, 196, 178, 208, 190, 'c89838'); f32(s)
    s.glow(420, 190, 480, 380, 'ff9c48', .46); f32(s)
    def chair(c): c.hull((0, 17, 0), slab(12, 1.8, 11, .5), 'planks'); c.hull((0, 20, 0), slab(10.6, 1.8, 9.6, 1), 'plum'); [c.tube([(x, 16, z), (x * 1.1, 0, z * 1.1)], [1.8], 'planks2') for x in (-10, 10) for z in (-9, 9)]; [c.tube([(x, 17, -10), (x, 44, -12)], [1.8], 'planks2') for x in (-10, 10)]; [c.hull((0, y, -11.4), slab(11, 2.8, .8, .5), 'planks') for y in (29, 39)]
    def table(c): c.hull((0, 25, 0), drum(1.8, 27, 34), 'planks'); c.hull((0, 14, 0), drum(11, 3, 14), 'planks2'); c.hull((0, 2, 0), drum(2, 12, 20, 6), 'planks2')
    def cup(c): c.hull((0, 7, 0), drum(6, 6.4, 22, 8.4), 'creamw'); c.hull((0, 13.2, 0), drum(.4, 7.4, 20), 'planks2'); c.tube([(8, 11, 0), (13, 10, 0), (12.4, 4.6, 0), (7, 4, 0)], [1.5], 'creamw'); c.hull((0, .8, 0), drum(.9, 11, 24), 'teal')
    big(s, made(50, 64, chair, 26, 12, 8), 292, 334, 4); f32(s); big(s, made(70, 50, table, 0, 14, 8), 452, 336, 4); f32(s)
    a, ox, oy = aunt('idle', 0); Y0 = 214; X, Q = xx // 2 * 2 + 1., yy // 2 * 2 + 1.
    d = seg(X, Q, (660, 96), (556, 182)) - 40; s.a[d < 4] = hx('181428'); m = d < 0; s.a[m] = ramp(clip(.66 - (Q - 96 - (X - 660) * -.82) / 130), [(0, '0c3440'), (.5, '2c8c8c'), (1, '84d4c4')])[m]; d = seg(X, Q, (552, 184), (528, 200)) - 34; n = 3 * np.sin(8 * np.arctan2(Q - 192, X - 540)); s.a[d + n < 4] = hx('181428'); m = d + n < 0; s.a[m] = ramp(clip(.52 - (Q - 190) / 74), [(0, '8078a8'), (.5, 'dcdcec'), (1, 'ffffff')])[m]; f32(s)
    big(s, made(34, 26, cup, -14, 18, 6), 446, 234, 4); f32(s)
    for x, y in ((496, 188), (490, 204), (494, 220)): d = seg(X, Q, (x + 26, y - 2), (x, y)) - 9; s.a[d < 4] = hx('181428'); m = d < 0; s.a[m] = ramp(clip(.60 - (Q - y) / 22), [(0, '8078a8'), (.5, 'dcdcec'), (1, 'ffffff')])[m]; s.a[np.hypot(X - x + 6, Q - y) < 4] = hx('3c3040')
    f32(s); [pen_steam(s, x, 170) for x in (424, 456)]; return done(f32(s))


def pen_steam(s, x, y): yy, xx = grid(); m = (np.abs(xx - x - 9 * np.sin(yy / 14)) < 3) & (yy > y - 86) & (yy < y); s.a[m] = s.a[m] * .5 + hx('ffe8d0') * .5; f32(s)


SCENES = dict(three='drei-huete', on_the_table='auf-dem-tisch', three_tracks='drei-spuren', hooks='die-haken', mountain='der-berg', buried_bell='begrabene-glocke', tie_the_knot='den-knoten-binden', first_hut='erste-huette', same_boots='dieselben-stiefel', warm_stool='noch-warm', the_list='die-liste', on_the_ridge='auf-dem-grat', table_on_skis='tisch-auf-skiern',
              trumpet='alle-rufen', white='nur-weiss', lanterns_on='laternen-wieder-an', in_the_hatch='in-der-luke', black_tip='schwarze-spitze', shaken_off='schnee-aus-dem-fell', two_rattles='zweimal-ruetteln', dark_lighthouse='dunkler-leuchtturm', at_the_telescope='am-fernrohr', piece_of_track='stueck-fussspur', logbook='logbuch', ready_cup='die-tasse')
NAMES = {'hats_' + dict(lanterns_on='lanterns').get(n, n): n for n in SCENES}                # what the game calls them
ALL = tuple(NAMES)                                                           # the pictures that the game asks for, see story.py
