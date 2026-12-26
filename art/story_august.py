"""Key scenes of Whitecap, painted by art/concept/august.py and meant as drafts for its stills.

Outside everything is blue and white. Whatever is warm comes out of the crate, until it has a house of its own."""
import numpy as np
import hero, lifeguard, nanaflake, partner, postsnail, snowfolk, summerbox, visitor
from clock import drum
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
    motes(s, x, y - 60, 30); dark(s, 352, 394, .14); return s


def waving():
    """Twenty of them, one for every house. They have not had a visitor for years."""
    s = soften(place('doors', rays=.8, show=lambda x, k: k < .5), 2)
    spots = [(206 + 46 * i, 330 + 5 * (i % 2)) for i in range(10)] + [(226 + 44 * i, 384 + 5 * (i % 3)) for i in range(10)]
    for i, (x, y) in enumerate(spots): big(s, folk((i * 5 + i // 10 * 2) % 12, (.86, .66, .76, .58)[(i * 3) % 4] - .10 * (i < 10), .5 + .5 * ((i * 3) % 4) / 3), x, y, 2, bool(i % 3 == 1))
    c = Canvas(40, 40, 20, 8, yaw=0, pitch=16); c.blob((0, 6, 0), (8, 6, 7.4), 'sun'); c.blob((0, 10, 0), (7, 1.6, 6.4), 'carrot'); [c.tube([(x, 13, 0), (x + 1.6, 18, 0), (x - 1, 23, 0)], [1.1, .5], 'white') for x in (-3, 3)]; s.sprite(*done(c), 196, 372, 2)
    big(s, tau('raise', 1), 52, 392, 3); big(s, riva('thumb', 1), 130, 394, 3); dark(s, 330, 372, .16); return s


def nose():
    """Only a finger wide."""
    s = promenade(4); warmth(s, 236, 380, 1.); s.sprite(*summerbox.draw(None, .16), 220, 384, 3); big(s, tau('raise', 1), 84, 392, 3); yy, xx = grid()
    for j in range(5):                                                                                     # one gust, and it smells of sun cream
        t = np.clip((xx - 300) / 330, 0, 1); q = np.abs(yy - (236 + 22 * j) - 16 * np.sin(xx / 34 + j * 1.3) * t); m = (q < 2.2) & (xx > 306 + 20 * (j % 2)) & (xx < 480 + 30 * (j % 3)); s.a[m] = s.a[m] * .3 + hx('fff0b0') * .7
    s.a = s.a.astype(np.float32); big(s, folk(1, .72, .5, nose=False, sad=True, thaw=True), 512, 392, 4, True); c = Canvas(50, 26, 25, 9, yaw=24, pitch=14); carrot(c, (-10, 2.4, 0), (11, 1.4, 2), 3.6, False); s.sprite(*done(c), 430, 402, 3); motes(s, 300, 270, 18, 5); dark(s, 352, 394, .14); return s


def stamps():
    """Three stamps, and he sticks every one of them on himself. In the drawer of the crate somebody holds his breath."""
    s = promenade(3); warmth(s, 196, 384, .9); s.sprite(*summerbox.draw(3, 0.), 196, 390, 4); big(s, snail('lick'), 476, 390, 2, False); big(s, tau(), 60, 392, 3)
    yy, xx = grid(); m = (np.abs(yy - 392 - 3 * np.sin(xx / 20)) < 5) & (xx > 520); s.a[m] = hx('e8f4ff'); s.a = s.a.astype(np.float32); dark(s, 352, 394, .14); return s


def glass(him=tau, her=riva):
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
    s.sprite(*done(c), cx, y1 - 4, 2); big(s, figure('hopper', 'idle', 0), 262, y1 - 6, 1); big(s, him('rest'), 408, y1 + 2, 2); big(s, her('rest'), 470, y1 + 2, 2, True)
    out = ~inside; s.a[out & (yy < y1 + 12)] = np.where((yy < y1 + 12)[..., None], keep, s.a)[out & (yy < y1 + 12)]
    rim = inside & ~(((xx - cx) / (w - 7)) ** 2 + ((yy - y0) / 105) ** 2 < 1) & (yy <= y0) | (np.abs(np.abs(xx - cx) - w + 3) < 5) & (yy > y0) & (yy < y1); bars = inside & ((np.abs((np.abs(xx - cx) + 28) % 56 - 28) < 2) | (np.abs(yy - y0) < 3) | (np.abs(yy - 262) < 2)); s.a[bars] = s.a[bars] * .25 + hx('f0fff8') * .75; s.a[rim] = hx('f4fffc')
    sheen = inside & (np.abs((xx + yy * .8) % 210 - 20) < 9); s.a[sheen] = s.a[sheen] * .82 + .18; rect(s, cx - w - 14, y1 - 4, cx + w + 14, y1 + 10, '8ca4cc'); rect(s, cx - w - 14, y1 - 4, cx + w + 14, y1, 'f4faff'); s.a = s.a.astype(np.float32)
    for x, y, a in ((cx, 60, 60), (cx - w - 4, y1 + 2, 44), (cx + w + 6, y1 + 2, 52)): d = ((xx - x) / a) ** 2 + ((yy - y) / (a * .30)) ** 2 < 1; s.a[d & (yy < y + 5)] = hx('f0f6ff'); s.a[d & (yy >= y) & (yy < y + 5)] = hx('a4bce4')
    rect(s, 76, 292, 124, 326, '3c2c40'); rect(s, 78, 294, 122, 324, 'fff4dc'); rect(s, 98, 326, 102, 364, '4c3448'); [rect(s, 84, 300 + 7 * i, 114 - 8 * (i % 2), 302 + 7 * i, '504878') for i in range(3)]                             # its opening hours
    for _ in range(240): x, y = r.uniform(0, 640), r.uniform(0, 400); k = 2 * r.integers(1, 3); i, j = int(min(y, 479)), int(min(x, 639)); (not inside[i, j] or r.random() < .10) and rect(s, x, y, x + k, y + k, 'f4f8ff')
    cold = np.array([.72, .80, 1.0]); big(s, nana('idle', 0, needles=0, knit=0), 588, 380, 1, tint=cold)                         # whoever is made of snow looks in from outside
    for x, y, w, k in ((548, 386, 2, .5), (622, 384, 5, .44), (52, 380, 4, .6), (30, 386, 1, .44)): big(s, folk(w, k, .7 * (w % 2)), x, y, 1 + (x < 100), x < 100, tint=cold)
    dark(s, 352, 394, .16); return s


def lid():
    """She has changed sides. All three push, and the summer pushes back."""
    s = soften(place('thaw', rays=1.), 2); s.glow(330, 160, 620, 520, 'ffd860', .55); yy, xx = grid(); a = np.arctan2(yy - 250, xx - 320); ray = (np.sin(a * 13) > .35) & (yy < 268); s.a[ray] = np.minimum(s.a[ray] * .8 + hx('fff0b0') * .28, 1); s.a = s.a.astype(np.float32)
    for x, w, k in ((36, 2, 2), (92, 5, 2), (556, 7, 2), (606, 4, 2), (510, 1, 1), (140, 3, 1)): big(s, folk(w, .66, 0., sad=True, thaw=True), x, 336, k, x > 300)
    big(s, nana('idle', 0, needles=0, knit=0, lean=6, look=-34, mouth=.7, handN=(30, 30, 30), handF=(34, 30, -20)), 316, 368, 3)
    push = dict(handR=(23, 36, 9), handL=(24, 36, -3), lean=24, twist=0, pelvis=(-2, 20, 0), footR=(-13, 0, 4.5), footL=(5, 0, -4), elbowR=(-.4, .8, .6), elbowL=(-.4, .8, -.4), nod=-6, eyes='fierce')
    big(s, tau('fist', 1, **push), 184, 396, 3); big(s, riva('fist', 1, **push, worn=True), 456, 396, 3, True)
    c = Canvas(200, 120, 100, 12, yaw=0, pitch=18); c.world = np.eye(3) * .78; c.stretched = True; summerbox.box(c, 0, .07); M = WINTER | {'skin': hero.PATCH['skin'], 'cuff': hero.PATCH['shirt'], 'fist': partner.MATS['fist'], 'teal': partner.MATS['teal'], 'iron': partner.MATS['iron']}
    for x, a in ((-9, -13), (10, 13)):                                                                               # her arms come over the back edge, and both hands lie flat on the lid
        p = np.array([x, 44.6, 2]); c.tube([p + (a, 22, -30), p + (a * .8, 17, -24)], [12.4], 'shawl'); c.tube([p + (a * .8, 17, -24), p + (0, 1.6, -4)], [10.4, 8], 'snow'); c.blob(p + (0, 0, 3), (8.4, 4.4, 7.4), 'snow', new=False); [c.tube([p + (u, 0, 8), p + (u * 1.2, -1.4, 15)], [2.5, 2.1], 'snow', new=True) for u in (-5.7, -1.9, 1.9, 5.7)]
    for x, d, skin, cuff in ((-31, 1, 'skin', 'cuff'), (32, -1, 'fist', 'teal')):                                       # his and hers beside them, from both ends
        p = np.array([x, 45.4, 12]); w = 1 if d > 0 else 1.3; c.tube([p + (-7 * d, 4, 0), p + (-4 * d, 2.4, 0)], [4 * w], cuff); c.blob(p, (4.6 * w, 2.8 * w, 5 * w), skin); [c.tube([p + (3 * d, .4, z * w), p + (9 * d * w, -.6, z * 1.2 * w)], [1.5 * w, 1.2 * w], skin, new=True) for z in (-4, -1.4, 1.3, 4)]
    s.sprite(c.finish(M, front=1)[0], c.ox, c.h - c.oy, 320, 394, 3); motes(s, 320, 290, 60, 7, 220); dark(s, 352, 394, .14); return s


def mittens():
    """He asks first. Two red mittens lie in her hand, and they are a pair."""
    s = soften(place('thaw', rays=1.), 6); s.glow(320, 200, 640, 480, 'ffe8b0', .30); c = Canvas(200, 130, 100, 40, yaw=0, pitch=10)
    c.tube([(96, 6, -8), (58, 2, -4), (30, 0, 0)], [27, 24, 21], 'snow'); c.blob((8, -2, 0), (31, 15, 20), 'snow', new=False); c.tube([(92, 6, -8), (112, 10, -8)], [31, 32], 'shawl')
    for x, a, y in ((-10, 9, 25), (18, -11, 26)): T = rot('z', a) @ rot('y', -78); mitten(c, (x, y, 4), T, 3.6)
    for i, x in enumerate((-18, -4, 10, 24)): c.tube([(x + 3, -6, 15), (x - 1, 4, 21), (x - 2, 11 - abs(i - 1.5), 19)], [6.4, 6, 5], 'snow')
    c.blob((-24, 6, 6), (8, 11, 9), 'snow')
    s.sprite(*done(c), 372, 330, 3); c = Canvas(110, 80, 60, 30, yaw=0, pitch=8); H_ = hero.PATCH                                               # his hand has just let go
    MATS = WINTER | {'skin': H_['skin'], 'sleeve': H_['coat'], 'cuff': H_['shirt']}; c.tube([(-60, 28, 0), (-26, 16, 0)], [12, 10], 'sleeve'); c.tube([(-27, 16, 0), (-21, 14, 0)], [10.6], 'cuff'); c.blob((-10, 11, 0), (12, 8, 9), 'skin'); [c.tube([(-4, 15 - 3.6 * i, 3), (8, 16 - 5 * i, 4), (17 - 1.5 * abs(i - 1), 15 - 6.4 * i, 3)], [3, 2.7, 2.2], 'skin', new=True) for i in range(4)]; c.tube([(-14, 5, 6), (-8, -4, 8), (-1, -9, 7)], [3.2, 2.5], 'skin')
    s.sprite(c.finish(MATS, front=1)[0], c.ox, c.h - c.oy, 158, 196, 3); motes(s, 320, 260, 14, 3, 200); dark(s, 352, 394, .16); return s


def visitors():
    """They have all come back, now that it is warm. In front a woman holds out a bare hand, and only the cord of a mitten hangs from her sleeve."""
    s = place('thaw', rays=1., show=lambda x, k: k < .5 and x < 420); s.glow(330, 200, 700, 500, 'ffd890', .22)
    for i, (x, y) in enumerate(((458, 306), (508, 304), (566, 306), (622, 312))): s.sprite(*visitor.draw(i + 5, ('wave', 'card', 'ring', 'wave')[i]), x, y, 1, i % 2 == 0, shadow=.25)
    for x, y, who, does in ((536, 340, 3, 'wave'), (596, 350, 1, 'ring'), (478, 330, 2, 'card')): s.sprite(*visitor.draw(who, does), x, y, 2, True, shadow=.25)
    big(s, nana('idle', 0, needles=0, knit=0, handN=(36, 40, 24), handF=(42, 44, -12)), 140, 394, 3, True); s.sprite(*visitor.draw(0, 'reach'), 420, 394, 3, True, shadow=.3)
    big(s, folk(4, .5, 1.), 34, 400, 2); big(s, folk(2, .44, .8), 316, 404, 2); dark(s, 352, 394, .14); return s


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
    s.a = s.a.astype(np.float32); s.vignette(); dark(s, 352, 394, .16); return s


def thaw(blur=2):
    """The market with the crate on it. Everything drips."""
    return soften(place('thaw', rays=1.), blur)


def dealt(s, x, y, w, h, tilt=0):
    """A sheet of paper with a shadow, and a stripe of darker paper at its foot."""
    rect(s, x + 6, y + 8, x + w + 6, y + h + 8, '4c4468'); rect(s, x, y, x + w, y + h, 'fcf4dc'); rect(s, x, y + h - 4, x + w, y + h, 'd4c4a4'); s.a = s.a.astype(np.float32)


def doorsteps():
    """The road goes through all of these doors, and somebody small explains it."""
    s = soften(place('doors', rays=.8), 1); big(s, tau('rest', 1), 92, 394, 3); big(s, riva('rest', 1), 200, 396, 3); big(s, folk(3, .78, .8), 470, 392, 4, True); big(s, folk(6, .5, .3), 580, 396, 3, True); dark(s, 352, 394, .14); return s


def carrots():
    """Whoever wants a nose comes here."""
    s = soften(place('market', rays=.7), 1); c = Canvas(150, 90, 75, 10, yaw=-16, pitch=16); r = np.random.default_rng(8)
    c.hull((0, 9, 0), slab(44, 9, 16, 1), 'crate'); [c.hull((x, 9, 16), slab(2, 9, 1, .3), 'edge') for x in (-42, 0, 42)]; c.hull((0, 18.6, 0), slab(46, 1.4, 18, .5), 'edge')
    for i in range(16): x, z = -36 + 4.8 * i, r.uniform(-8, 8); carrot(c, (x, 22 + 4 * (i % 3), z - 6), (x + r.uniform(-4, 4), 22 + 4 * (i % 3), z + 10), 3.4, i % 2 == 0)
    s.sprite(*done(c), 352, 390, 3, shadow=.3); big(s, riva('rest', 1), 128, 394, 3); big(s, tau('rest', 1), 46, 396, 3); big(s, folk(5, .76, .7), 566, 394, 3, True); big(s, folk(8, .5, .6, nose=False), 236, 402, 2); dark(s, 352, 394, .14); return s


def beach():
    """It has been July here for years, although it snows. Behind it one house is green."""
    s = place('july', rays=.7, show=lambda x, k: k < .5); big(s, folk(5, .8, .9), 448, 392, 4, True); big(s, riva('rest', 1), 200, 394, 3); big(s, tau('raise', 1), 96, 394, 3); big(s, folk(1, .5, .6), 574, 398, 2, True); dark(s, 352, 394, .14); return s


def shelf_emil():
    """Every box that was ever taken, and the only one who knows where each of them stands."""
    import emil
    from story_depot import mist, shelf
    s = mist(); hues = (('8c5c94', 'd094b4', 'ffd8b0'), ('4c64a8', '7c98dc', 'c8dcff'), ('8c6434', 'd8a450', 'ffe8a0'), ('3c7c50', '74b46c', 'd0f0a0'))
    for j, (y, h, cell, haze) in enumerate(((210, 84, 26, .5), (324, 190, 52, .10))): shelf(s, -10, y - h, 650, y, cell, int(cell * 1.15), 31 + j, haze, hues)
    m = grid()[0] > 324; s.a[m] = hx('8c98ac'); s.a = s.a.astype(np.float32); s.glow(330, 210, 560, 420, 'ffe8c0', .30); F = emil.frames()
    s.sprite(*summerbox.draw(None, 0.), 404, 390, 2, shadow=.25); big(s, (emil.draw(F['card'][0])[0], emil.OX, emil.H - emil.OY), 262, 392, 4); big(s, tau('rest', 1), 90, 394, 3); big(s, riva('away'), 556, 394, 3, True); dark(s, 352, 394, .14); return s


def calendar():
    """Eleven months with snow on them, and one that is missing."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(np.clip(np.hypot((xx - 320) / 1.3, yy - 190) / 380, 0, 1), [(0, '8c9cd0'), (.6, '4c5890'), (1, '242850')]); s.a = s.a.astype(np.float32)
    dealt(s, 116, 30, 408, 316); rect(s, 116, 30, 524, 62, '4c64a8'); s.text('Whitecap', 320, 38, 'ffffff', 2, None, True); r = np.random.default_rng(2)
    for i, name in enumerate(('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')):
        x, y = 128 + 98 * (i % 4), 74 + 88 * (i // 3 // 4 * 0 + i // 4)
        if i == 7:                                                                                         # torn out, and light comes through
            rect(s, x, y, x + 88, y + 78, '8c5c34'); rect(s, x + 4, y + 4, x + 84, y + 74, 'ffd870'); rect(s, x + 4, y + 4, x + 84, y + 12, 'c88c40')
            for k in range(11): rect(s, x + 4 + 8 * k, y + 70 - 4 * (k * 7 % 3), x + 10 + 8 * k, y + 78, 'fcf4dc')
            continue
        rect(s, x, y, x + 88, y + 78, 'c8d4ec'); rect(s, x, y, x + 88, y + 18, '8ca4d4'); s.text(name, x + 44, y + 2, 'ffffff', 2, None, True)
        cx, cy = x + 44, y + 48
        for a in np.arange(6) * np.pi / 3:                                                                 # one flake a month
            for q in range(2, 22, 4): rect(s, cx + q * np.cos(a), cy + q * np.sin(a), cx + q * np.cos(a) + 4, cy + q * np.sin(a) + 4, 'ffffff')
            for t in (-.5, .5): rect(s, cx + 16 * np.cos(a + t), cy + 16 * np.sin(a + t), cx + 16 * np.cos(a + t) + 4, cy + 16 * np.sin(a + t) + 4, 'ecf4ff')
    s.a = s.a.astype(np.float32); s.glow(466, 206, 230, 210, 'ffd870', .6); motes(s, 466, 240, 16, 4, 70); dark(s, 352, 394, .14); return s


def drawer(s, x, y, gap, k=3):
    """The chest that came on board with somebody. One drawer is not quite shut, and it is dark inside."""
    c = Canvas(80, 80, 40, 8, yaw=-20, pitch=14); c.hull((0, 24, 0), slab(20, 24, 13, 1), 'edge'); c.hull((0, 49, 0), slab(22, 1.6, 15, .5), 'crate')
    for i, h in enumerate((10, 25, 40)):
        z = 3.4 if i == gap else 0
        if z: c.hull((0, h + 6.6, 14), slab(17, .8, 2.4, .1), 'void')
        c.hull((0, h - (.8 if z else 0), 13.4 + z), slab(17.4, 6.4, 1.6, .4), 'crate'); c.blob((0, h, 16 + z), 1.8, 'brass')
    s.sprite(*done(c), x, y, k, shadow=.3)


def post_bell():
    """The bell rings, and the post is there. One drawer is not quite shut."""
    s = promenade(3); warmth(s, 330, 392, .7); s.sprite(*summerbox.draw(None, 0.), 316, 392, 3); drawer(s, 74, 392, 1); big(s, snail(), 510, 392, 2); big(s, tau('rest', 1), 188, 396, 3)
    c = Canvas(40, 40, 20, 8, yaw=-20, pitch=10); c.hull((0, 9, 0), drum(9, 8, 14, 5), 'brass'); c.hull((0, 2, 0), drum(1.4, 10.4, 14), 'brass'); c.blob((0, 20, 0), 2.4, 'edge'); s.sprite(*done(c), 420, 210, 3)
    for sx in (-1, 1):
        for q in (38, 52): [rect(s, 420 + sx * (q + 4 * abs(np.cos(a))) , 170 + 30 * np.sin(a), 424 + sx * (q + 4 * abs(np.cos(a))), 174 + 30 * np.sin(a), 'fff0b0') for a in np.linspace(-.6, .6, 9)]
    dark(s, 352, 394, .14); return s


def closeup(n, lid=0., fallen=None, light=0.):
    """The front of the crate from close by. The stamp that let go last lies in the snow before it."""
    s = promenade(5); warmth(s, 320, 372, 1.3)
    if lid: s.glow(320, 60, 620, 380, 'ffe080', .7)
    c = Canvas(110, 130, 55, 12, yaw=0, pitch=10); summerbox.box(c, n, lid); s.sprite(c.finish(WINTER, front=1, ember=summerbox.hexc('4c2c10'))[0], c.ox, c.h - c.oy, 320, 398, 6)
    if fallen is not None:
        c = Canvas(40, 40, 20, 10, yaw=0, pitch=0); summerbox.holds(c, 0, 0, 0, rot('z', -28), True); s.sprite(*done(c), fallen, 366, 5)
    motes(s, 320, 250, 16 + 60 * bool(lid), 7, 150); dark(s, 352, 394, .16); return s


def drop():
    """They were made for the cold. The glue already runs."""
    s = closeup(3)
    for x, y, n in ((206, 236, 7), (290, 232, 11), (368, 234, 5)):
        for j in range(n): rect(s, x + 2 * np.sin(j), y + 4 * j, x + 6 + 2 * np.sin(j), y + 4 * j + 4, 'e8f4ff' if j < n - 2 else 'a8d8f0')
        rect(s, x - 2, y + 4 * n, x + 8, y + 4 * n + 8, 'c0e4f8')
    s.a = s.a.astype(np.float32); return s


def stamp1(): return closeup(2, 0., 574)
def stamp2(): return closeup(1, .02, 66)


def stamp3():
    """The last one is off, and what was held down for so long comes up."""
    s = closeup(0, .16, 574)
    for a in (-200, -110, 0, 110, 200):
        for j in range(7): q = 320 + a * (1 + j * .07) + 5 * np.sin(j * 1.4 + a); rect(s, q, 150 - j * 16, q + 6, 160 - j * 16, 'fff0b0')
    s.a = s.a.astype(np.float32); return s


def board():
    """The board where everything hangs that nobody has fetched. One parcel is for the two of them."""
    s = promenade(3); c = Canvas(190, 130, 95, 8, yaw=0, pitch=6)
    for x in (-62, 62): c.hull((x, 50, 0), slab(3, 50, 3, 1), 'edge')
    c.hull((0, 70, 2), slab(66, 30, 2, 1), 'crate'); [c.hull((0, y, 4), slab(68, 2, 1.4, .5), 'edge') for y in (40, 100)]; c.hull((0, 105, 2), slab(70, 3.4, 5, 2), 'snow'); c.hull((0, 24, 4), slab(56, 2, 10, .5), 'edge')
    c.hull((30, 34, 6), slab(13, 8, 8, .6), 'cream'); c.hull((30, 34, 6), slab(1.6, 8.3, 8.3, .2), 'aqua'); c.hull((30, 34, 6), slab(13.3, 1.6, 8.3, .2), 'aqua')
    s.sprite(*done(c), 372, 392, 3, shadow=.3); r = np.random.default_rng(9)
    for i, (x, y, w, h) in enumerate(((206, 112, 74, 54), (300, 104, 58, 70), (378, 118, 86, 50), (486, 108, 56, 62), (222, 190, 64, 52), (312, 196, 92, 48))):
        rect(s, x + 3, y + 4, x + w + 3, y + h + 4, '7c4c30'); rect(s, x, y, x + w, y + h, ('fcf4dc', 'dce8fc', 'fce8c0')[i % 3]); rect(s, x + w / 2 - 3, y - 2, x + w / 2 + 3, y + 6, '4c8cb0'); [rect(s, x + 8, y + 14 + 10 * j, x + w - 8 - int(r.integers(0, 20)), y + 18 + 10 * j, '8c84a4') for j in range(int((h - 18) // 10))]
    dealt(s, 424, 184, 104, 56); s.text('1 parcel', 476, 192, '3c3058', 2, None, True); s.text('Tau, Riva', 476, 214, '3c3058', 2, None, True)
    big(s, tau('raise', 1), 116, 396, 3); big(s, riva('away'), 44, 396, 3); dark(s, 352, 394, .14); return s


def wet():
    """She has two of them by the hand, and it already drips from their hats."""
    s = thaw(); s.sprite(*summerbox.draw(0, .04), 236, 390, 3, shadow=.2); big(s, tau('rest', 1), 122, 396, 3); big(s, riva('rest', 1), 36, 396, 3); big(s, nana('idle', 0, needles=0, knit=0), 470, 392, 3); r = np.random.default_rng(5)
    for x, w in ((372, 6), (596, 3)):
        big(s, folk(w, .62, 0., sad=True, thaw=True), x, 398, 3, x < 400)
        for _ in range(7): a, b = x + r.uniform(-26, 26), r.uniform(290, 390); rect(s, a, b, a + 4, b + 8, '9cd4f4')
    s.a = s.a.astype(np.float32); s.glow(236, 280, 260, 180, 'ffd870', .35); dark(s, 352, 394, .14); return s


def ask():
    """He holds out something small and red."""
    s = thaw(4); big(s, nana('idle', 0, needles=0, knit=0), 470, 392, 4); big(s, tau('fist', 1, eyes='open'), 170, 394, 4); c = Canvas(60, 60, 30, 20, yaw=0, pitch=8); mitten(c, (0, 8, 0), rot('y', -78), 1.5)
    s.sprite(*done(c), 276, 262, 4); s.glow(276, 226, 120, 120, 'fff0c0', .35); dark(s, 330, 372, .14); return s


def letters():
    """One card for everybody who ever promised to come back when it is warm."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(np.clip(yy / 480 + (noise(480, 640, 60, 3, 5) - .5) * .2, 0, 1), [(0, '9c6848'), (.6, '7c4c3c'), (1, '3c2438')])
    for y in range(40, 480, 74): rect(s, 0, y, 640, y + 2, '5c3834'); rect(s, 0, y + 2, 640, y + 4, 'b47c54')
    for i, (x, y) in enumerate(((34, 40), (470, 26), (244, 22), (28, 210), (486, 208), (60, 122), (430, 118))):       # their old cards
        rect(s, x + 5, y + 7, x + 145, y + 105, '3c2438'); rect(s, x, y, x + 140, y + 98, 'f4e8cc'); rect(s, x + 6, y + 6, x + 134, y + 92, ('8cc8e8', 'a8b8e8', '9cd8d8')[i % 3]); rect(s, x + 6, y + 58, x + 134, y + 92, 'f0f6ff')
        for j in range(3): X = x + 22 + 38 * j; rect(s, X, y + 40 - 6 * (j % 2), X + 24, y + 70, ('dc9c5c', '74b0a0', 'b088c8')[(i + j) % 3]); rect(s, X - 4, y + 34 - 6 * (j % 2), X + 28, y + 42 - 6 * (j % 2), 'ffffff'); rect(s, X + 8, y + 52, X + 16, y + 70, '5c3848')
    dealt(s, 176, 112, 288, 196); rect(s, 326, 128, 328, 292, 'c8b898'); s.text('It is warm', 188, 140, '4c4070', 2, None); s.text('now, please', 188, 166, '4c4070', 2, None); s.text('come back', 188, 192, '4c4070', 2, None)
    [rect(s, 344, y, 448, y + 2, 'a898a8') for y in (222, 246, 270)]; rect(s, 404, 126, 450, 178, '4c8cb0'); rect(s, 408, 130, 446, 174, 'ffe49c'); d = np.hypot(xx - 427, yy - 152); s.a[d < 11] = hx('f49c3c')
    s.a = s.a.astype(np.float32); s.glow(320, 200, 560, 400, 'ffd890', .25); s.vignette(); dark(s, 352, 394, .16); return s


def form(s, x, y, ticks=()):
    """The form of the post with its two boxes, and neither of them fits."""
    dealt(s, x, y, 232, 172); s.text('Parcel 101', x + 116, y + 12, '3c3058', 2, None, True); rect(s, x + 14, y + 38, x + 218, y + 40, '8c84a4')
    for i, t in enumerate(('Delivered', 'Not delivered')): rect(s, x + 18, y + 58 + 40 * i, x + 40, y + 80 + 40 * i, '3c3058'); rect(s, x + 21, y + 61 + 40 * i, x + 37, y + 77 + 40 * i, 'ffffff'); s.text(t, x + 52, y + 60 + 40 * i, '3c3058', 2, None)
    s.a = s.a.astype(np.float32)


def snail_note():
    """He looks at his form, and Tau points at the others."""
    s = place('july', rays=.8, show=lambda x, k: k < .4); s.glow(560, 210, 240, 200, 'd8ff90', .35)
    for i, (x, y) in enumerate(((40, 326), (104, 320), (258, 318), (322, 326))): s.sprite(*visitor.draw(i + 1, ('wave', 'ring', 'card', 'wave')[i]), x, y, 1, i > 1, shadow=.25); big(s, folk(i + 2, .5, .9), x + 28, y + 8, 1, i > 1)
    big(s, tau('raise', 1), 176, 394, 3); big(s, snail(), 480, 392, 3); dark(s, 352, 394, .14); return s


def snail_leaves():
    """The form has no box for that, so he goes."""
    s = soften(place('july', rays=.4, show=lambda x, k: k < .4), 3); form(s, 60, 90); big(s, snail(), 530, 390, 2, True); yy, xx = grid(); m = (np.abs(yy - 392 - 3 * np.sin(xx / 20)) < 5) & (xx < 480); s.a[m] = hx('e8f4ff'); s.a = s.a.astype(np.float32); dark(s, 352, 394, .14); return s


def case101():
    """The first one that was given back."""
    from story_case import seal
    s = soften(glass(), 4); dealt(s, 168, 60, 304, 262); s.text('Case 101', 320, 80, '3c3058', 3, None, True); rect(s, 192, 118, 448, 120, '8c84a4'); s.text('One August', 320, 140, '3c3058', 2, None, True)
    c = Canvas(60, 60, 30, 6, yaw=0, pitch=6); c.hull((0, 4, 0), drum(4, 12, 16), 'edge'); [c.tube([(0, 8, 0), (x, 16 + abs(x) * .3, 0), (x * 1.5, 13, 0)], [1.4, .6], 'green') for x in (-7, -3, 3, 7)]; c.tube([(0, 8, 0), (0, 20, 0)], [1.4], 'wood'); s.sprite(*done(c), 246, 300, 3)
    s.a = s.a.astype(np.float32); seal(s, 382, 236, 'Returned', 2, 62); s.a = s.a.astype(np.float32); dark(s, 352, 394, .14); return s


def hatchlight():
    """Supper with the third one at the table. Outside the round window it snows."""
    import emil
    from galley import kitchen
    from story_home import board as table, bowl_, pot, seat, steam
    back = place('doors', sky=(.44, .48, .80), land=(.5, .54, .86), rays=0.); r = np.random.default_rng(3)
    for _ in range(420): x, y = r.uniform(0, 640), r.uniform(0, 480); rect(back, x, y, x + 4, y + 4, 'e8f0ff')
    s = kitchen(back.a, .42); F = emil.frames()
    def things(c): bowl_(c, -25, crack=True); bowl_(c, 25); pot(c, 6)
    big(s, (emil.draw(F['idle'][0])[0], emil.OX, emil.H - emil.OY), 262, 322, 3); seat(s, tau('sit', 0), 104, False); seat(s, (partner.draw_vest(PF['sit'] if isinstance(PF['sit'], dict) else PF['sit'][0])[0], partner.OX, partner.H - partner.OY), 540, True)
    table(s, things); steam(s, (338, 178)); s.glow(322, 210, 420, 260, 'ffc080', .2); dark(s, 344, 392, .1); return s


def town_promenade():
    """Where the ship has landed. They sweep the snow and put it back later."""
    s = promenade()
    for x, y, w, k in ((330, 330, 1, 2), (420, 344, 4, 2), (520, 330, 7, 2), (596, 350, 9, 2)): big(s, folk(w, .72, .3 * (w % 3), ), x, y, k, x > 400, )
    c = Canvas(50, 60, 25, 6, yaw=0, pitch=6); c.tube([(-8, 6, 0), (9, 46, 0)], [1.4], 'wood'); [c.tube([(-8, 7, z), (-15 - abs(z) * .2, .6, z * 1.6)], [1.2, .7], 'sun') for z in (-4, -2, 0, 2, 4)]; s.sprite(*done(c), 380, 348, 2)
    for x, w, h in ((466, 40, 14), (478, 24, 24)): d = ((grid()[1] - x) / w) ** 2 + ((grid()[0] - 346) / h) ** 2 < 1; s.a[d & (grid()[0] < 348)] = hx('f0f6ff')
    s.a = s.a.astype(np.float32); big(s, tau('rest', 1), 120, 344, 2); big(s, riva('rest', 1), 176, 346, 2); dark(s, 352, 396, .14); return s


ALL = ('crate', 'waving', 'nose', 'stamps', 'glass', 'mittens', 'visitors', 'patch', 'doorsteps', 'carrots', 'beach', 'shelf_emil', 'calendar', 'post_bell', 'drop', 'stamp1', 'stamp2', 'stamp3',
       'board', 'wet', 'ask', 'letters', 'snail_note', 'snail_leaves', 'case101', 'hatchlight')
