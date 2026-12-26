"""Key scenes of Whitecap, painted by art/concept/august.py and meant as drafts for its stills.

Outside everything is blue and white. Whatever is warm comes out of the crate, until it has a house of its own."""
import numpy as np
import hero, lifeguard, nanaflake, partner, postsnail, snowfolk, summerbox
from raster import Canvas, bezier, rot, slab
from scene import noise, ramp
from snow import WINTER, carrot, mitten
from stage import *
from story import big, dark, place
from story_low import grid, soften, stand

HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
BARE = dict(sheathed=True, bare=True)


def of(F, k, i): return F[k] if isinstance(F[k], dict) else F[k][i]
def tau(pose='rest', i=1, draw=hero.draw_spade, **kw): return draw(of(HF, pose, i) | BARE | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, **kw): return partner.draw_vest(of(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def nana(an='idle', i=0, **kw): return nanaflake.draw(nanaflake.frames()[an][i] | kw)[0], nanaflake.OX, nanaflake.H - nanaflake.OY
def folk(who, k=.8, wave=0., **kw): return snowfolk.draw(snowfolk.frames(who, k)['idle'][0] | dict(wave=wave) | kw)[0], snowfolk.OX, snowfolk.H - snowfolk.OY
def snail(an='idle'): return postsnail.draw(postsnail.frames()[an][0])[0], postsnail.OX, postsnail.H - postsnail.OY
def rect(s, x0, y0, x1, y1, c): s.a[max(int(y0), 0) // 2 * 2:max(int(y1), 0) // 2 * 2, max(int(x0), 0) // 2 * 2:max(int(x1), 0) // 2 * 2] = hx(c)
def done(c): return c.finish(WINTER, front=1)[0], c.ox, c.h - c.oy


def ship_wall(s, x1=206):
    """The side of the ship with its open hatch, warm light in it. The crate stands right in front."""
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); s.sprite(img, 150, 162, x1 - 210, 300, 2)


def promenade(blur=0.):
    s = place('july', rays=.5, show=lambda x, k: k < .5); ship_wall(s); r = np.random.default_rng(3)
    if blur: soften(s, blur)
    return s


def warmth(s, x, y, k=1.):
    """What comes out of the crate: light, a wet patch with grass around it, and drops that rise."""
    yy, xx = grid(); n = noise(480, 640, 30, 3, 5); d = ((xx - x) / (170 * k)) ** 2 + ((yy - y - 6) / (30 * k)) ** 2 + (n - .5) * .7; m = (d < 1) & (yy > 280); s.a[m] = ramp(np.clip(1 - d, 0, 1), [(0, 'c8b088'), (.3, '7cac58'), (1, 'b8d868')])[m]; s.a[(d >= 1) & (d < 1.10) & (yy > 280)] = hx('f8ffff'); s.a = s.a.astype(np.float32); s.glow(x, y - 90, 460 * k, 340 * k, 'ffc860', .42)


def motes(s, x, y, n=26, seed=2, spread=120):
    r = np.random.default_rng(seed)
    for _ in range(n): a, b = x + r.normal(0, spread * .6), y - r.uniform(0, 170); q = 2 * r.integers(1, 3); rect(s, a, b, a + q, b + q, ('fff0b0', 'ffd070', 'ffffff')[int(r.integers(3))])


# ---------------------------------------------------------------- the scenes

def crate():
    """The picture of the act: somebody sits on the summer."""
    s = promenade(); warmth(s, 330, 366, 1.1); x, y = 330, 380
    im = summerbox.draw(None, .05); s.sprite(*im, x, y, 3, shadow=.2); big(s, tau('sit', 0), x - 10, y - 112, 3); big(s, riva('away'), 548, 384, 3, True)
    big(s, folk(1, .8, .2, nose=False), 124, 392, 2, True); c = Canvas(40, 20, 20, 8, yaw=20, pitch=14); carrot(c, (-8, 2, 0), (9, 1.4, 2), 3, False); s.sprite(*done(c), 178, 398, 2)
    for a in (-70, -24, 28, 74):                                                                          # it wants to get out
        for j in range(5): q = x + a * (1 + j * .10) + 4 * np.sin(j * 1.4 + a); rect(s, q, y - 122 - j * 11, q + 4, y - 114 - j * 11, 'ffe8a0')
    motes(s, x, y - 60, 30); dark(s, 386, 412, .14); return s


def waving():
    """Twenty of them, one for every house. They have not had a visitor for years."""
    s = soften(place('doors', rays=.8, show=lambda x, k: k < .5), 2)
    spots = [(206 + 46 * i, 330 + 5 * (i % 2)) for i in range(10)] + [(226 + 44 * i, 384 + 5 * (i % 3)) for i in range(10)]
    for i, (x, y) in enumerate(spots): big(s, folk((i * 5 + i // 10 * 2) % 12, (.86, .66, .76, .58)[(i * 3) % 4] - .10 * (i < 10), .5 + .5 * ((i * 3) % 4) / 3), x, y, 2, bool(i % 3 == 1))
    c = Canvas(40, 40, 20, 8, yaw=0, pitch=16); c.blob((0, 6, 0), (8, 6, 7.4), 'sun'); c.blob((0, 10, 0), (7, 1.6, 6.4), 'carrot'); [c.tube([(x, 13, 0), (x + 1.6, 18, 0), (x - 1, 23, 0)], [1.1, .5], 'white') for x in (-3, 3)]; s.sprite(*done(c), 196, 372, 2)
    big(s, tau('raise', 1), 52, 392, 3); big(s, riva('thumb', 1), 130, 394, 3); dark(s, 396, 420, .16); return s


def nose():
    """Only a finger wide."""
    s = promenade(4); warmth(s, 236, 380, 1.); s.sprite(*summerbox.draw(None, .16), 220, 384, 3); big(s, tau('raise', 1), 84, 392, 3); yy, xx = grid()
    for j in range(5):                                                                                     # one gust, and it smells of sun cream
        t = np.clip((xx - 300) / 330, 0, 1); q = np.abs(yy - (236 + 22 * j) - 16 * np.sin(xx / 34 + j * 1.3) * t); m = (q < 2.2) & (xx > 306 + 20 * (j % 2)) & (xx < 480 + 30 * (j % 3)); s.a[m] = s.a[m] * .3 + hx('fff0b0') * .7
    s.a = s.a.astype(np.float32); big(s, folk(1, .72, .5, nose=False, sad=True, thaw=True), 512, 392, 4, True); c = Canvas(50, 26, 25, 9, yaw=24, pitch=14); carrot(c, (-10, 2.4, 0), (11, 1.4, 2), 3.6, False); s.sprite(*done(c), 430, 402, 3); motes(s, 300, 270, 18, 5); dark(s, 390, 414, .14); return s


def stamps():
    """Three stamps, and he sticks every one of them on himself. In the drawer of the crate somebody holds his breath."""
    s = promenade(3); warmth(s, 196, 384, .9); s.sprite(*summerbox.draw(3, 0.), 196, 390, 4); big(s, snail('lick'), 476, 390, 2, False); big(s, tau(), 60, 392, 3)
    yy, xx = grid(); m = (np.abs(yy - 392 - 3 * np.sin(xx / 20)) < 5) & (xx > 520); s.a[m] = hx('e8f4ff'); s.a = s.a.astype(np.float32); dark(s, 392, 416, .14); return s


def glass():
    """Outside it snows against the panes, and inside it is the first of August."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(yy / 330, [(0, '0c1434'), (.55, '24346c'), (1, '5470ac')]); r = np.random.default_rng(4)
    for _ in range(80): x, y = r.uniform(0, 640), r.uniform(0, 210); rect(s, x, y, x + 2, y + 2, 'c8d8ff')
    n = noise(480, 640, 90, 3, 6); hill = 292 + 26 * (n[200:201] - .5) * 2; m = yy > hill; s.a[m] = ramp(np.clip((yy - 280) / 130 + (n - .5) * .5, 0, 1), [(0, '6c8cc8'), (1, '2c4484')])[m]
    cx, y0, y1, w = 330, 170, 356, 196; e = np.hypot((xx - cx) / (w + 60), (yy - y1 - 4) / 46); m = (e < 1) & (yy > y1 - 30); s.a[m] = ramp(1 - e, [(0, '4c6c5c'), (.4, '5c9c50'), (1, 'a8d468')])[m]; s.a = s.a.astype(np.float32)          # light falls out onto the snow, and it is green there
    s.glow(cx, 250, 860, 560, 'd8ff90', .34); dome = ((xx - cx) / w) ** 2 + ((yy - y0) / 112) ** 2 < 1; inside = dome & (yy <= y0) | (np.abs(xx - cx) < w) & (yy > y0) & (yy < y1); g = ramp(np.clip((yy - 58) / 290, 0, 1), [(0, '8cd8f0'), (.4, 'd4f4d0'), (.7, 'fff4b0'), (1, 'a8d060')]); s.a[inside] = g[inside]; keep = s.a.copy()
    sun = np.hypot(xx - 430, yy - 118); m = inside & (sun < 26); s.a[m] = hx('fffce0'); s.a = s.a.astype(np.float32); s.glow(430, 118, 220, 220, 'fff0a0', .5)
    c = Canvas(210, 150, 105, 8, yaw=0, pitch=6); q = np.random.default_rng(6)
    for i in range(46): x = q.uniform(-92, 92); c.blob((x, q.uniform(2, 14 + abs(x) * .28), q.uniform(-20, -4)), (q.uniform(6, 11), q.uniform(6, 10), 6), 'green')
    c.tube(bezier([(-6, 0, 0), (-2, 34, 0), (-8, 62, 0), (0, 88, 0)], 13), [5, 4, 3.4], 'wood')
    for i in range(12): c.tube([(-5 + 3 * np.sin(i), 6 + 7 * i, 3.4), (1 + 3 * np.sin(i), 7 + 7 * i, 3.4)], [.8], 'edge')
    for a in np.linspace(-.4, 3.54, 9): d = np.array([np.cos(a), np.sin(a), 0]); tip = np.array([0, 88, 0]) + d * (46, 26, 0) - (0, 15, 0); mid_ = np.array([0, 88, 0]) + d * (26, 24, 0) + (0, 5, 0); c.tube(bezier([(0, 88, 0), mid_, tip], 11), [2, 1.4, .5], 'green'); [c.tube([p, p + np.array([4 * np.cos(a), -9, 2 * j])], [1.7, .5], 'green', new=k % 3 == 0) for k, p in enumerate(bezier([(0, 88, 0), mid_, tip], 11)[2:]) for j in (-1, 1)]
    for i in range(24): x = q.uniform(-92, 92); y = q.uniform(4, 26); c.blob((x, y, 6), 2.2, ('candy', 'sun', 'white', 'carrot')[i % 4])
    s.sprite(*done(c), cx, y1 - 4, 2); big(s, figure('hopper', 'idle', 0), 262, y1 - 6, 1); big(s, tau('rest'), 408, y1 + 2, 2); big(s, riva('rest'), 470, y1 + 2, 2, True)
    out = ~inside; s.a[out & (yy < y1 + 12)] = np.where((yy < y1 + 12)[..., None], keep, s.a)[out & (yy < y1 + 12)]
    rim = inside & ~(((xx - cx) / (w - 7)) ** 2 + ((yy - y0) / 105) ** 2 < 1) & (yy <= y0) | (np.abs(np.abs(xx - cx) - w + 3) < 5) & (yy > y0) & (yy < y1); bars = inside & ((np.abs((np.abs(xx - cx) + 28) % 56 - 28) < 2) | (np.abs(yy - y0) < 3) | (np.abs(yy - 262) < 2)); s.a[bars] = s.a[bars] * .25 + hx('f0fff8') * .75; s.a[rim] = hx('f4fffc')
    sheen = inside & (np.abs((xx + yy * .8) % 210 - 20) < 9); s.a[sheen] = s.a[sheen] * .82 + .18; rect(s, cx - w - 14, y1 - 4, cx + w + 14, y1 + 10, '8ca4cc'); rect(s, cx - w - 14, y1 - 4, cx + w + 14, y1, 'f4faff'); s.a = s.a.astype(np.float32)
    for x, y, a in ((cx, 60, 60), (cx - w - 4, y1 + 2, 44), (cx + w + 6, y1 + 2, 52)): d = ((xx - x) / a) ** 2 + ((yy - y) / (a * .30)) ** 2 < 1; s.a[d & (yy < y + 5)] = hx('f0f6ff'); s.a[d & (yy >= y) & (yy < y + 5)] = hx('a4bce4')
    rect(s, 76, 292, 124, 326, '3c2c40'); rect(s, 78, 294, 122, 324, 'fff4dc'); rect(s, 98, 326, 102, 364, '4c3448'); [rect(s, 84, 300 + 7 * i, 114 - 8 * (i % 2), 302 + 7 * i, '504878') for i in range(3)]                             # its opening hours
    for _ in range(240): x, y = r.uniform(0, 640), r.uniform(0, 400); k = 2 * r.integers(1, 3); i, j = int(min(y, 479)), int(min(x, 639)); (not inside[i, j] or r.random() < .10) and rect(s, x, y, x + k, y + k, 'f4f8ff')
    cold = np.array([.72, .80, 1.0]); big(s, nana('idle', 0, needles=0, knit=0), 588, 380, 1, tint=cold)                         # whoever is made of snow looks in from outside
    for x, y, w, k in ((548, 386, 2, .5), (622, 384, 5, .44), (52, 380, 4, .6), (30, 386, 1, .44)): big(s, folk(w, k, .7 * (w % 2)), x, y, 1 + (x < 100), x < 100, tint=cold)
    dark(s, 390, 414, .16); return s


def lid():
    """She has changed sides. All three push, and the summer pushes back."""
    s = soften(place('thaw', rays=1.), 2); s.glow(330, 160, 620, 520, 'ffd860', .55); yy, xx = grid(); a = np.arctan2(yy - 250, xx - 320); ray = (np.sin(a * 13) > .35) & (yy < 268); s.a[ray] = np.minimum(s.a[ray] * .8 + hx('fff0b0') * .28, 1); s.a = s.a.astype(np.float32)
    for x, w, k in ((36, 2, 2), (92, 5, 2), (556, 7, 2), (606, 4, 2), (510, 1, 1), (140, 3, 1)): big(s, folk(w, .66, 0., sad=True, thaw=True), x, 336, k, x > 300)
    big(s, nana('push', 1), 474, 394, 3); s.sprite(*summerbox.draw(0, .26), 330, 392, 3); push = dict(handR=(25, 34, 9), handL=(27, 32, -8), lean=16, pelvis=(-3, 17, 0), footR=(-13, 0, 4.5), footL=(8, 0, -4), eyes='fierce', elbowR=(0, -1, .4), elbowL=(0, -1, -.4))
    big(s, riva('fist', 1, **push, worn=True), 112, 392, 3); big(s, tau('fist', 1, **push), 190, 396, 3); motes(s, 320, 250, 60, 7, 220); dark(s, 388, 414, .14); return s


def mittens():
    """He asks first. Two red mittens lie in her hand, and they are a pair."""
    s = soften(place('thaw', rays=1.), 6); s.glow(320, 200, 640, 480, 'ffe8b0', .30); c = Canvas(200, 130, 100, 40, yaw=0, pitch=10)
    c.tube([(96, 6, -8), (58, 2, -4), (30, 0, 0)], [27, 24, 21], 'snow'); c.blob((8, -2, 0), (31, 15, 20), 'snow', new=False); c.tube([(92, 6, -8), (112, 10, -8)], [31, 32], 'shawl')
    for x, a, y in ((-10, 9, 25), (18, -11, 26)): T = rot('z', a) @ rot('y', -78); mitten(c, (x, y, 4), T, 3.6)
    for i, x in enumerate((-18, -4, 10, 24)): c.tube([(x + 3, -6, 15), (x - 1, 4, 21), (x - 2, 11 - abs(i - 1.5), 19)], [6.4, 6, 5], 'snow')
    c.blob((-24, 6, 6), (8, 11, 9), 'snow')
    s.sprite(*done(c), 372, 330, 3); c = Canvas(110, 80, 60, 30, yaw=0, pitch=8); H_ = hero.PATCH                                               # his hand has just let go
    MATS = WINTER | {'skin': H_['skin'], 'sleeve': H_['coat'], 'cuff': H_['shirt']}; c.tube([(-60, 28, 0), (-26, 16, 0)], [12, 10], 'sleeve'); c.tube([(-27, 16, 0), (-21, 14, 0)], [10.6], 'cuff'); c.blob((-10, 11, 0), (12, 8, 9), 'skin'); [c.tube([(-4, 15 - 3.6 * i, 3), (8, 16 - 5 * i, 4), (17 - 1.5 * abs(i - 1), 15 - 6.4 * i, 3)], [3, 2.7, 2.2], 'skin', new=True) for i in range(4)]; c.tube([(-14, 5, 6), (-8, -4, 8), (-1, -9, 7)], [3.2, 2.5], 'skin')
    s.sprite(c.finish(MATS, front=1)[0], c.ox, c.h - c.oy, 158, 196, 3); motes(s, 320, 260, 14, 3, 200); dark(s, 372, 410, .16); return s


def visitor(c, seed, k=1., hand=False):
    """Grown up long ago, with swimming trunks under the coat."""
    r = np.random.default_rng(seed); skin = ('lining', 'fur', 'wood', 'cream')[seed % 4]; coat = ('coat', 'wool', 'walnut', 'shawl')[seed % 4]; trunk = ('sun', 'candy', 'aqua', 'carrot')[seed % 4]
    for x in (-5, 5): c.tube([(x, 3, 0), (x, 24, 0)], [3.6, 4], skin); c.blob((x, 2.4, 3), (4.4, 2.6, 6.4), 'soot')
    c.hull((0, 27, 0), slab(9.4, 6, 6, 2), trunk); [c.tube([(-8 + 5 * i, 22, 6.4), (-8 + 5 * i, 32, 6.4)], [1], 'cream') for i in range(4)]; c.blob((0, 42, 0), (9.4, 13, 7), skin)
    for s in (-1, 1): c.poly([(5 * s, 56, 7), (13 * s, 55, 3), (18 * s, 14, 3), (9 * s, 14, 8)], coat, normal=(.4 * s, .2, 1)); c.poly([(13 * s, 55, 3), (13 * s, 55, -6), (18 * s, 14, -7), (18 * s, 14, 3)], coat, normal=(s, .2, .2)); c.tube([(5 * s, 56, 7.4), (9 * s, 14, 8.4)], [1.4], 'lining')
    c.tube([(0, 56, 0), (0, 58, 0)], [10, 7], coat); c.tube([(11, 53, 0), (17, 40, 3), (15, 30, 8)], [4.4, 4], coat); c.blob((15, 28, 9), 3.6, skin)
    if hand: c.tube([(-11, 53, 0), (-20, 46, 6), (-32, 48, 9)], [4.4, 4], coat); c.blob((-35, 48.6, 9), 3.8, skin); [c.tube([(-36, 48.6 + j, 10), (-41, 49.6 + 1.6 * j, 10)], [1.2], skin) for j in (-1.4, 0, 1.4)]
    else: c.tube([(-11, 53, 0), (-17, 40, 3), (-15, 30, 8)], [4.4, 4], coat); c.blob((-15, 28, 9), 3.6, skin)
    c.blob((0, 68, 0), (10, 10.6, 9.6), skin); c.blob((0, 74.4, -3), (11, 7, 9.6), ('walnut', 'soot', 'post', 'snow')[(seed + 1) % 4])
    for x in (-3.6, 3.6): c.blob((x, 66.6, 9.4), (1.2, 2, 1), 'soot')
    c.tube([(-3, 62.4, 9), (0, 61.2, 9.4), (3, 62.4, 9)], [.7], 'soot')
    if seed % 3 == 0: c.hull((0, 76, 0), slab(14, .8, 12, 5), 'post'); c.hull((0, 80, 0), slab(8, 4, 7, 3), 'post')
    if seed % 3 == 1: [c.tube([(13 * np.cos(a), 30 + 13 * np.sin(a), 10) for a in np.linspace(i * .785, i * .785 + .8, 5)], [4], 'aqua' if i % 2 else 'cream', new=True) for i in range(8)]


def visitors():
    """They have all come back, now that it is warm. One of them holds out a hand, and a mitten is missing on it."""
    s = place('thaw', rays=1., show=lambda x, k: k < .5 and x < 420); s.glow(330, 200, 700, 500, 'ffd890', .22)
    for x, y, k, sd in ((336, 318, 1, 3), (300, 322, 1, 6), (374, 322, 1, 5), (576, 344, 2, 9), (520, 336, 2, 4)): c = Canvas(110, 104, 55, 8, yaw=0, pitch=7); visitor(c, sd); s.sprite(*done(c), x, y, k, shadow=.25)
    c = Canvas(110, 104, 60, 8, yaw=26, pitch=7); visitor(c, 7, hand=True); s.sprite(*done(c), 438, 392, 3); big(s, nana('idle', 0, needles=0, knit=0, handN=(42, 50, 22), handF=(46, 46, -10)), 172, 394, 3, True)
    big(s, folk(4, .5, 1.), 40, 398, 2); big(s, folk(2, .44, .8), 330, 402, 2); dark(s, 390, 414, .14); return s


def patch():
    """Knitted, white, and with one red stitch, for somebody who asked first."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 6, 2, 4); c0 = hero.PATCH['coat'][0]; s.a[:] = np.array(c0[2], float) / 255; weave = ((xx // 4 + yy // 4) % 2) * .05 + (n - .5) * .10 + (noise(480, 640, 160, 3, 8) - .5) * .5; s.a = np.clip(s.a * (1 + weave)[..., None], 0, 1).astype(np.float32)
    for x0, y0, x1, y1, col in ((-20, 40, 150, 250, '74b450'), (500, -10, 660, 190, 'a078d0'), (520, 270, 660, 420, 'f4cc50'), (-20, 300, 110, 440, 'b07890')): m = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1); s.a[m] = (hx(col) * (1 + weave * .8)[..., None])[m]; e = m & ((xx < x0 + 5) | (xx > x1 - 7) | (yy < y0 + 5) | (yy > y1 - 7)); s.a[e] *= .72
    X0, Y0, X1, Y1 = 184, 50, 456, 338; s.a[Y0 + 10:Y1 + 12, X0 + 8:X1 + 12] *= .55; rect(s, X0, Y0, X1, Y1, '98a8cc'); w, h = 32, 32
    for j in range(9):                                                                                     # stitch by stitch
        for i in range(8):
            x, y = X0 + 8 + i * w, Y0 + 2 + j * h; red = (i, j) == (5, 3); cs = ('8c1a34', 'dc3c3c', 'ff8c6c') if red else ('b8c4e0', 'f0f4fc', 'ffffff')
            for q in range(0, 16, 2):
                for d in (-1, 1): a = x + 16 + d * (15 - q) - (6 if d > 0 else 0) - (d < 0) * 2; b = y + q * 1.15; rect(s, a, b, a + 8, b + 16, cs[1]); rect(s, a, b + 14, a + 8, b + 18, cs[0]); rect(s, a + 2, b, a + 6, b + 4, cs[2])
    for i in range(13):                                                                                    # sewn on with her thread, crookedly
        t = X0 + 6 + 21 * i; [rect(s, t + k * 2 * (-1) ** i, y - 10 + 4 * k, t + k * 2 * (-1) ** i + 5, y - 6 + 4 * k, c) for y in (Y0 + 2, Y1) for k, c in enumerate(('90ecd4', '34b0a8', '34b0a8', '18747c'))]; u = Y0 + 8 + 22 * i; [rect(s, x - 10 + 4 * k, u + k * (-1) ** i, x - 6 + 4 * k, u + 5 + k * (-1) ** i, c) for x in (X0 + 2, X1) for k, c in enumerate(('90ecd4', '34b0a8', '34b0a8', '18747c'))]
    s.a = s.a.astype(np.float32); s.vignette(); dark(s, 362, 404, .16); return s


ALL = ('crate', 'waving', 'nose', 'stamps', 'glass', 'lid', 'mittens', 'visitors', 'patch')
