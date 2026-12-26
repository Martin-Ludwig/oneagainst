"""Key scenes of The Rounds, painted by art/concept/rounds.py and meant as drafts for its stills.

It is evening everywhere. Warm light belongs to those who are at home, blue rain and violet stone to those who are not yet."""
import numpy as np
import hero, neighbor, oven, partner, story_dusk, story_home, story_low
import echo as echo_
from cavern import CAVE, crystal
from raster import Canvas, crag, hexc, rot, slab
from rig import V
from scene import noise, ramp
from snow import WINTER
from stage import *
from story import big, dark, place
from story_august import glass, folk, rect
from story_low import grid, soften

HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
MATS = WINTER | CAVE | neighbor.MATS


def of(F, k, i): return F[k] if isinstance(F[k], dict) else F[k][i]
def tau(pose='rest', i=1, draw=hero.draw_knit, **kw): return draw(of(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, draw=partner.draw_vest, **kw): return draw(of(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def stove(an='idle', i=0, heat=0., **kw): return oven.draw(oven.frames(heat)[an][i] | kw)[0], oven.OX, oven.H - oven.OY
def sound(an='idle', i=0, **kw): return echo_.draw(echo_.frames()[an][i] | kw)[0], echo_.OX, echo_.H - echo_.OY
def done(c, mats=MATS): return c.finish(mats, front=1)[0], c.ox, c.h - c.oy


def rain(s, n=170, seed=2, k=.5, top=0, bottom=400):
    r = np.random.default_rng(seed)
    for _ in range(n):
        x, y, l = r.uniform(0, 680), r.uniform(top, bottom), int(r.integers(5, 13))
        for j in range(l): X, Y = int(x - j) // 2 * 2, int(y + 4 * j) // 2 * 2; s.a[Y:Y + 4, max(X, 0):max(X + 2, 0)] = s.a[Y:Y + 4, max(X, 0):max(X + 2, 0)] * (1 - k) + hx('b8d0f8') * k
    s.a = s.a.astype(np.float32)


def ripple(s, x, y, rs, flat=1., col='a8fcec', k=.7, a0=-3.15, a1=3.15, w=2., thin=.40):
    """Rings of sound round x, y, in dots of dust. a0 to a1: the part of them that is seen."""
    yy, xx = grid(); d, an = np.hypot(xx - x, (yy - y) / flat), np.arctan2((yy - y) / flat, xx - x); g = noise(480, 640, 5, 2, 9)
    for i, r in enumerate(rs): m = (np.abs(d - r) < w) & (an > a0) & (an < a1) & (g > thin); q = k * (1 - .6 * i / max(len(rs), 1)); s.a[m] = s.a[m] * (1 - q) + hx(col) * q
    s.a = s.a.astype(np.float32)


def bricks(s, x0, y0, x1, y1, col, seed=1):
    """Plaster that has come off here and there, with the stones under it."""
    yy, xx = grid(); n, f = noise(480, 640, 70, 3, seed), noise(480, 640, 6, 2, seed + 1); m = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1); s.a[m] = (hx(col) * (.80 + .26 * n + .10 * f)[..., None])[m]; row = yy // 14
    open_ = m & (n > .63); q = (yy % 14 < 2) | ((xx + 18 * (row % 2)) % 36 < 2); s.a[open_] = (hx('946870') * (.74 + .16 * ((xx + 18 * (row % 2)) // 36 % 3) + .1 * f)[..., None])[open_]; s.a[open_ & q] = hx('5c4058'); s.a = s.a.astype(np.float32)


def lamp_light(s, x, y, w, h, k=.5): s.glow(x, y, w, h, 'ffb868', k)


# ---------------------------------------------------------------- the scenes

def bakers():
    """Two doors, two signs, and both of them in the same door. The other one stands open and nobody needs it."""
    s = Stage(); yy, xx = grid(); bricks(s, 0, 0, 640, 392, 'a08898', 5); rect(s, 0, 0, 640, 26, '4c3c60'); rect(s, 0, 26, 640, 32, '2c2040')
    for y in (300, 344): rect(s, 0, y, 640, y + 3, '5c4c68')
    for x0, x1, col, dark_ in ((196, 392, '3ca098', '1c5c64'), (500, 612, 'd88ca0', '8c4c6c')):
        rect(s, x0 - 14, 84, x1 + 14, 394, '3c2c48'); rect(s, x0 - 10, 88, x1 + 10, 394, dark_); rect(s, x0 - 10, 88, x1 + 10, 94, col); rect(s, x0, 98, x1, 394, 'fcc878'); m = (xx >= x0) & (xx < x1) & (yy >= 98) & (yy < 394); s.a[m] = ramp(np.clip((yy - 98) / 290, 0, 1), [(0, 'c87c54'), (.35, 'f4b468'), (1, 'ffe8b0')])[m]
        for j, y in enumerate((150, 200, 250)):                                                # shelves behind them, everything on them twice
            rect(s, x0, y, x1, y + 5, '8c5440'); r = np.random.default_rng(j)
            for x in range(int(x0) + 8, int(x1) - 20, 26): h = int(r.integers(10, 20)); c = ('b86c3c', 'dc9c50', 'c4b0a8', '7ca8a4')[int(r.integers(4))]; rect(s, x, y - h, x + 18, y, c); rect(s, x + 2, y - h, x + 14, y - h + 3, 'fce0a0')
        for i in range(round((x1 - x0 + 44) / 22)):                                                              # an awning in stripes
            a = x0 - 22 + 22 * i; rect(s, a, 62, a + 22, 100 + 6 * (i % 2), ('f4ecdc', col)[i % 2]); rect(s, a, 96 + 6 * (i % 2), a + 22, 100 + 6 * (i % 2), 'b0a0b0' if i % 2 == 0 else dark_)
        rect(s, x0 - 24, 58, x1 + 24, 64, '3c2c48')
    rect(s, 26, 120, 170, 160, '3c2c48'); rect(s, 30, 124, 166, 156, 'fcf0d0'); s.text('Best bread', 98, 128, '1c5c64', 1, None, True); s.text('in town', 98, 142, '1c5c64', 1, None, True); [rect(s, a, 100, a + 4, 122, '3c2c48') for a in (46, 146)]; rect(s, 170, 134, 196, 140, '3c2c48')
    rect(s, 408, 128, 482, 176, '3c2c48'); rect(s, 412, 132, 478, 172, 'fcf0d0'); [s.text(t, 446, y, '8c4c6c', 1, None, True) for t, y in (('Also the', 134), ('best bread', 146), ('in town', 158))]
    lamp_light(s, 294, 280, 460, 420, .22); m = (yy > 392); s.a[m] = hx('6c6484') * .9; s.a = s.a.astype(np.float32); big(s, neighbor.draw('her', 'cross', nod=-9), 336, 390, 4); big(s, neighbor.draw('him', 'show', nod=-2), 250, 394, 4, True)                           # back to back, and nobody makes room
    rain(s, 60, 3, .30); dark(s, 390, 420, .16); return s


def bow(c):
    c.hull((0, 14, 0), [((0, 1, 0), 2), ((0, -1, 0), 2)] + [((np.cos(a), 0, np.sin(a)), 7.4) for a in np.arange(14) * 6.283 / 14], 'aqua'); [c.tube([(0, 14, 7.6), (6 * k, 20, 8), (12 * k, 18, 8), (11 * k, 12.4, 8), (0, 14, 7.6)], [1.7], 'aqua') for k in (-1, 1)]; [c.tube([(0, 14, 8), (5 * k, 8, 8.6), (7 * k, 1, 8)], [1.8, 1.4], 'aqua') for k in (-1, 1)]; c.blob((0, 14, 8.4), 2.8, 'aqua')


def courtyard():
    """He has looked forward to home for 399 cases. Inside somebody praises the new one."""
    s = Stage(); yy, xx = grid(); bricks(s, 0, 0, 640, 330, '6c7098', 8); s.a[:330] *= np.interp(np.arange(330), [0, 330], [.62, .95])[:, None, None]; X0, X1 = 330, 590
    rect(s, X0 - 14, 74, X1 + 14, 252, '2c2440'); rect(s, X0, 88, X1, 238, 'fcc070'); m = (xx >= X0) & (xx < X1) & (yy >= 88) & (yy < 238); s.a[m] = ramp((yy - 88) / 150, [(0, 'e09450'), (1, 'ffe4a4')])[m]; s.a = s.a.astype(np.float32)
    keep = s.a.copy(); c = Canvas(60, 60, 30, 4, yaw=-24, pitch=8); c.hull((0, 18, 0), slab(17, 18, 12), 'white'); c.hull((0, 37, 0), slab(18.6, 1.6, 13.4), 'air'); c.hull((0, 14, 12.4), slab(12, 8, .8), 'shawl'); [c.blob((x, 29.6, 13), 1.8, 'sun') for x in (-10, -4, 2, 8)]; c.tube([(0, 38, 0), (0, 54, 0)], [4], 'white'); big(s, done(c), 462, 246, 3)                          # new, white and spotless
    big(s, neighbor.draw('him', 'show'), 376, 304, 3); big(s, neighbor.draw('her', 'show'), 552, 304, 3, True)
    m = ~((xx >= X0) & (xx < X1) & (yy >= 88) & (yy < 238)); s.a[m] = keep[m]
    for x in (460,): rect(s, x - 3, 88, x + 3, 238, '4c3454')
    rect(s, X0, 158, X1, 163, '4c3454'); rect(s, X0 - 24, 238, X1 + 24, 252, '8c88b0'); rect(s, X0 - 24, 238, X1 + 24, 242, 'b8b8dc'); m = (xx >= X0) & (xx < X1) & (yy >= 88) & (yy < 238) & (np.abs((xx + yy) % 170 - 20) < 9); s.a[m] = s.a[m] * .8 + .2
    n, f = noise(480, 640, 40, 3, 6), noise(480, 640, 5, 2, 7); v = np.clip((yy - 326) / 90, 0, 1); g = yy >= 326; stones = ((yy - 326) // 16 % 2 * 26 + xx) % 52 < 3; s.a[g] = (ramp(v, [(0, '6c74a4'), (1, '3c4474')]) * (.82 + .3 * f)[..., None])[g]; s.a[g & (stones | ((yy - 326) % 16 < 2))] *= .78; wet = g & (n > .56); s.a[wet] = s.a[wet] * .35 + hx('8ca4dc') * .5
    s.a = s.a.astype(np.float32); s.glow(470, 372, 380, 90, 'ffb050', .34); lamp_light(s, 460, 200, 560, 420, .14)
    big(s, stove('idle', 1), 178, 392, 3)
    c = Canvas(80, 100, 40, 6, yaw=0, pitch=8); bow(c); big(s, done(c), 160, 142, 3)                              # somebody tied it with great care, a long time ago
    rain(s, 210, 4, .5); r = np.random.default_rng(8)
    for _ in range(40): x, y = r.uniform(0, 640), r.uniform(340, 400); ripple(s, x, y, (6,), .35, 'c4d8ff', .6, w=1.4)
    dark(s, 392, 418, .16); return s


def whitecap():
    """Beside the house of glass he may warm others, and they stand very close to him."""
    s = glass(); s.glow(116, 330, 330, 260, 'ffa850', .60)
    big(s, stove('open', 2, .30, eyes='shut'), 112, 394, 2)
    for x, y, w, k in ((30, 396, 1, .5), (62, 402, 3, .40), (182, 398, 6, .5), (212, 402, 9, .40)): big(s, folk(w, k, .4, thaw=False), x, y, 2, x > 112)
    s.glow(120, 350, 190, 120, 'ffc870', .35); return s


def bridge():
    """She hears herself. The rings from the cave carry the girl she was, in the same dress, and the bucket falls."""
    s = Stage(); yy, xx = grid(); n, f, big_ = noise(480, 640, 70, 3, 3), noise(480, 640, 7, 2, 4), noise(480, 640, 160, 3, 5)
    s.a[:] = ramp(np.clip(yy / 270 + (big_ - .5) * .2, 0, 1), [(0, '3c3c74'), (.4, '8c6c9c'), (.75, 'e8a088'), (1, 'fcd0a0')])
    for base, amp, col, sd in ((206, 40, '8c6c98', 2), (244, 34, '5c5080', 7)): top = base - amp * (noise(480, 640, 130, 3, sd)[100:101] - .3) * 2; m = yy > top; s.a[m] = (hx(col) * (.9 + .2 * n)[..., None])[m]
    hill = 262 - 150 * np.exp(-((xx - 90) / 170) ** 2) + 8 * (n - .5); m = yy > hill; s.a[m] = (ramp(np.clip((yy - hill) / 170, 0, 1), [(0, '9488b8'), (.16, '6c6094'), (1, '342c5c')]) * (.86 + .26 * f)[..., None])[m]; e = np.abs(((xx * .6 + yy) + 34 * n) % 46) < 2; s.a[m & e] *= .72          # the hill with the cave
    mouth = ((xx - 108) / 74) ** 2 + ((yy - 292) / 92) ** 2 < 1 + .18 * (f - .5); d = np.clip(1 - np.hypot((xx - 108) / 74, (yy - 292) / 92), 0, 1); s.a[mouth] = ramp(d, [(0, '2c2458'), (.3, '1c2c60'), (1, '3c94a0')])[mouth]; s.a = s.a.astype(np.float32)
    for x, l in ((58, 40), (80, 26), (104, 34), (128, 22), (150, 38)): m = (np.abs(xx - x) < 8 * (1 - (yy - 200) / l)) & (yy > 194) & (yy < 200 + l); s.a[m] = hx('5c5088')
    water = yy > 306; w = np.sin(yy / 3. + 3 * np.sin(xx / 60) + 6 * n); s.a[water] = (ramp(np.clip((yy - 306) / 110, 0, 1), [(0, 'd8989c'), (.3, '7c78ac'), (1, '2c3870')]) * (.94 + .08 * w)[..., None])[water]; m = water & (w > .86) & (f > .5); s.a[m] = s.a[m] * .6 + hx('ffe0c0') * .4; s.a = s.a.astype(np.float32)
    c = Canvas(240, 80, 40, 8, yaw=0, pitch=12); pts = [(x, 28 - .0022 * (x - 100) ** 2, 0) for x in range(-34, 200, 7)]
    for x, y, _ in pts: c.hull((x, y, 0), slab(3.2, 1.6, 13), 'wood')
    for x, y, _ in pts[1::5]: c.tube([(x, -8, 11), (x, y, 11)], [2.4], 'wood'); c.tube([(x, y, -12), (x, y + 21, -12)], [1.7], 'edge')
    c.tube([(x, y + 21, -12) for x, y, _ in pts], [1.6], 'edge'); s.sprite(*done(c), 264, 420, 2); keep = s.a.copy()
    ripple(s, 122, 262, (70, 112, 156, 202, 250), .8, 'b0fff0', .85, -1.25, 1.0, 3., .30)
    im, ox, oy = neighbor.draw('girl', 'call'); im = im.copy(); q = im[..., 3] > 0; l = im[..., :3].astype(float).mean(-1) / 255; pal = np.array([hx(v) for v in ('2c6c94', '4cb4bc', '98f0e0', 'e8fff8')]) * 255; im[q, :3] = pal[np.clip((l * 4.4).astype(int), 0, 3)][q]; g = np.random.default_rng(3).random(q.shape); lo = np.arange(q.shape[0])[:, None] > oy - 16; im[q & lo & (g < (np.arange(q.shape[0])[:, None] - oy + 18) / 18), 3] = 0          # made of sound, and she has no feet
    s.glow(262, 262, 260, 300, '80ffe8', .34); s.sprite(im, ox, oy, 252, 352, 4, alpha=.86)
    big(s, neighbor.draw('woman', 'drop', handR=(6, 34, 8), handL=(17, 30, -4), lean=-6), 490, 372, 4, True)
    c = Canvas(40, 44, 20, 8, yaw=0, pitch=20); K = rot('z', -52); c.hull((0, 10, 0), [(K @ V(*u), w_) for u, w_ in [((0, 1, 0), 7), ((0, -1, 0), 7)] + [((np.cos(a) * .98, -.2, np.sin(a) * .98), 6.6) for a in np.arange(12) * 6.283 / 12]], 'wood'); [c.tube([V(0, 10, 0) + K @ V(8.0 * np.cos(a) * r, y, 8.0 * np.sin(a) * r) for a in np.linspace(0, 6.283, 21)], [.8], 'air') for y, r in ((3.6, .94), (-4, .82))]; c.blob(V(0, 10, 0) + K @ V(0, 6.8, 0), (6, 1, 6), 'throat', R=K); big(s, done(c), 408, 392, 3)
    for x, y, q in ((432, 384, 8), (446, 370, 6), (424, 398, 6), (456, 388, 6), (440, 402, 8), (462, 404, 4)): rect(s, x, y, x + q, y + q, 'c0e8fc'); rect(s, x, y, x + 2, y + 2, 'ffffff')
    s.vignette(); dark(s, 398, 424, .16); return s


def hills(lit=True):
    """Two hills, and all the years between them. One small lantern goes on."""
    s = Stage(); yy, xx = grid(); n, f, b = noise(480, 640, 70, 3, 13), noise(480, 640, 6, 2, 14), noise(480, 640, 200, 3, 15); s.a[:] = ramp(np.clip(yy / 330 + (b - .5) * .16, 0, 1), [(0, '1c1c50'), (.35, '4c4080'), (.62, 'a8688c'), (.82, 'f09878'), (1, 'fcd098')]); r = np.random.default_rng(5)
    for _ in range(70): x, y = r.uniform(0, 640), r.uniform(0, 150); rect(s, x, y, x + 2, y + 2, ('c8c8f8', 'fff4d0')[int(r.integers(2))])
    for y, x0, x1 in ((150, 210, 420), (172, 300, 560), (126, 60, 190), (194, 120, 330)): m = (np.abs(yy - y - 5 * np.sin(xx / 40)) < 5 * np.sqrt(np.clip(1 - ((xx - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2, 0, 1))); s.a[m] = s.a[m] * .5 + hx('f8a088') * .5
    layer = lambda base, amp, w, col, sd: (base - amp * (noise(480, 640, w, 3, sd)[200:201] - .3) * 2, col)
    for top, col in (layer(262, 30, 90, '8c5c88', 21), layer(286, 26, 110, '6c4c80', 22), layer(312, 22, 130, '4c3c70', 23)): m = yy > top; s.a[m] = (hx(col) * (.94 + .12 * n)[..., None])[m]
    r = np.random.default_rng(6)
    for i in range(46): x, y = r.uniform(150, 500), r.uniform(318, 340); m = ((xx - x) / 9) ** 2 + ((yy - y) / 12) ** 2 < 1; s.a[m] = hx(('3c3464', '443c6c', '342c5c')[i % 3])                                 # a wood in the valley
    mist = np.exp(-((yy - 326) / 26) ** 2) * .45; s.a = s.a * (1 - mist[..., None]) + hx('c08cac') * mist[..., None]
    C = Canvas(190, 90, 95, 8, yaw=0, pitch=8); [C.hull((x, y, z), crag(sd, r_, r_ * .8, r_ * .6, 24, .12), 'rock') for x, y, z, r_, sd in ((0, 14, -14, 34, 2), (-34, 6, -8, 24, 4), (36, 8, -9, 25, 6), (-66, 0, -10, 18, 3), (68, 0, -10, 17, 8))]; big(s, done(C), 330, 352, 1); m = ((xx - 330) / 15) ** 2 + ((yy - 352) / 25) ** 2 < 1; s.a[m & (yy < 353)] = hx('6ce4d4'); s.a = s.a.astype(np.float32); s.glow(330, 344, 120, 80, '70f8e4', .3); g = (yy > 350 + 5 * np.sin(xx / 60)); s.a[g] = (ramp(np.clip((yy - 350) / 60, 0, 1), [(0, '7c8088'), (.2, '4c6470'), (1, '24304c')]) * (.86 + .28 * f)[..., None])[g]; m = g & (np.abs(xx - 330 - 10 * np.sin(yy / 9)) < 5 + (yy - 350) * .2); s.a[m] = hx('a08c94') * .9; s.a = s.a.astype(np.float32)
    for x, y, w, h, c in ((326, 332, 8, 6, 'f4f0f4'), (324, 334, 4, 4, 'ccc8d4'), (326, 338, 8, 8, '5c74a8'), (322, 336, 4, 4, '5c74a8'), (324, 346, 12, 6, '34406c'), (326, 338, 8, 2, 'cc9ccc')): rect(s, x, y, x + w, y + h, c)                       # there she stands and calls
    A = 214 + 400 / (1 + np.exp(-(xx - 190) / 38)); B = 236 + 400 / (1 + np.exp((xx - 496) / 36))
    for top, sd in ((A, 3), (B, 4)):
        g = noise(480, 640, 9, 2, sd); t = top + 3 * (g - .5); m = yy > t; e = noise(480, 640, 60, 3, sd + 9); s.a[m] = (ramp(np.clip((yy - t) / 170 + (e - .5) * .16, 0, 1), [(0, 'c89080'), (.05, '6c7074'), (.3, '3c5060'), (1, '1c2444')]) * (.84 + .3 * g)[..., None])[m]
        for i in range(150): x = r.uniform(0, 640); y = float(top[0, int(x)]); (y < 380) and rect(s, x, y - r.integers(3, 9), x + 2, y + 2, ('8c8c78', 'b08c7c', '54685c')[i % 3])
        for i in range(60): x = r.uniform(0, 640); y = float(top[0, int(x)]) + r.uniform(14, 130); (y < 400) and [rect(s, x - 5 + 2 * j, y - 2 * j, x + 5 - 2 * j, y - 2 * j + 2, ('44584c', '586c5c')[i % 2]) for j in range(3)]
    s.a = s.a.astype(np.float32); ripple(s, 330, 330, (58, 100, 146, 194, 244), .56, 'b0fff0', .55, -3.0, -.14); r = np.random.default_rng(8)
    s.sprite(*done_house(), 600, 256, 2); s.glow(600, 240, 60, 50, 'ffc060', .4)
    c = Canvas(60, 46, 30, 6, yaw=0, pitch=8); c.hull((0, 9, 0), slab(14, 1.2, 4), 'wood'); c.hull((0, 17, -4), slab(14, 2.6, .8), 'wood'); [c.hull((x, 4, z), slab(1.2, 5, 1.2), 'wood') for x in (-11, 11) for z in (-3, 3)]; big(s, done(c), 40, 220, 1); big(s, neighbor.draw('man', 'stick', lean=2), 92, 226, 1)                  # small, and on the bench is room for two
    c = Canvas(30, 60, 15, 6, yaw=20, pitch=8); c.tube([(0, 0, 0), (0, 40, 0), (-4, 44, 0), (-8, 42, 0)], [1.4], 'soot'); c.hull((-8, 35, 0), slab(3.4, 4.4, 3.4), 'air' if lit else 'soot'); c.hull((-8, 40.4, 0), slab(4.4, 1, 4.4), 'soot'); big(s, done(c), 66, 218, 1)
    if lit: s.glow(59, 184, 220, 200, 'ffc060', .62); s.glow(59, 184, 40, 40, 'fff4c0', .7)
    s.vignette(); dark(s, 384, 424, .2); return s


def done_house():
    """Her house on the other hill, far away and with a light in it."""
    import map_rounds; return map_rounds.house('plaster', 'tiles', 24)


def ask():
    """For once somebody asks the Echo. It thinks about it for a long time."""
    inside = soften(place('caves', rays=.9), 1.2); inside.glow(420, 230, 380, 360, '70f0e0', .35); s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 90, 3, 31), noise(480, 640, 6, 2, 32); big(inside, sound('idle', 1, ears=.35, open=.3), 430, 372, 2)
    s.a[:] = ramp(np.clip(yy / 300, 0, 1), [(0, '1c1c50'), (.6, '5c4888'), (1, 'c87c90')]); r = np.random.default_rng(9)
    for _ in range(40): x, y = r.uniform(0, 260), r.uniform(0, 180); rect(s, x, y, x + 2, y + 2, 'd8d4f8')
    hole = np.hypot((xx - 424) / 164, (yy - 330) / 236); rock = hole < 1.3; s.a[rock] = (hx('3c3468') * (.7 + .5 * n)[..., None])[rock]; m = hole < 1.0; s.a[m] = inside.a[m]; s.a = s.a.astype(np.float32); c = Canvas(210, 176, 105, 8, yaw=0, pitch=6); r = np.random.default_rng(12)
    for ring_, k_, z in ((1.42, 13, -16), (1.14, 14, 0)):                                                                                       # an arch of single rocks, the front ones closer
        for i, a in enumerate(np.linspace(-.10, 3.24, k_)): w = r.uniform(11, 15) * (1.5 if z else 1); c.hull((3 + 54 * ring_ * np.cos(a), 18 + 74 * ring_ * np.sin(a) * .98, z + r.uniform(-3, 3)), crag(int(r.integers(1, 60)), w, w * r.uniform(.8, 1.1), 9, 20, .12), 'rock')
    for x, l in ((-30, 20), (-14, 12), (2, 24), (17, 14), (32, 18)): y = 18 + 72 * np.sqrt(1 - (x / 58) ** 2); c.tube([(3 + x, y + 5, 3), (3 + x, y - l, 3)], [4.6, .9], 'rock')                 # stone that drips
    s.sprite(*done(c), 416, 392, 3)
    g = yy > 378 + 6 * f; s.a[g] = (ramp(np.clip((yy - 372) / 40, 0, 1), [(0, '9488a8'), (.2, '5c6474'), (1, '2c3454')]) * (.84 + .3 * f)[..., None])[g]; s.a = s.a.astype(np.float32); s.glow(400, 380, 420, 90, '70f0e0', .3)
    c = Canvas(120, 60, 60, 6, yaw=10, pitch=8)
    for x, a, l, w in ((-10, 10, 40, 5), (-22, 26, 26, 4), (4, -14, 24, 4)): crystal(c, (x, 0, 0), rot('z', a), l, w, 'crystal')
    big(s, done(c), 606, 396, 3); big(s, tau('raise', 1, draw=hero.draw_holder, handL=(6, 20, -8), handR=(22, 33, 8), elbowR=(0, -1, .4)), 124, 392, 4); s.vignette(); dark(s, 390, 418, .16); return s


def parcel(c, x=0, y=30, tilt=48, label=True):
    """One board of a wall, wrapped in paper. Under the paper sits a small round bump, where the cork is."""
    K = rot('x', tilt); o = V(x, y, 0); at = lambda *v: o + K @ V(*v); c.hull(at(0, 0, 0), slab(27, 1.7, 9.4), 'paper', R=K)
    for z in (-19, 17): c.hull(at(z, 0, 0), slab(1, 2.2, 9.9), 'cream', R=K)
    c.hull(at(0, 0, .8), slab(27.5, 2.2, .9), 'cream', R=K); [c.tube([at(17, 2.4, .8), at(17 + 3 * k, 5, 3), at(17 + 6 * k, 3.6, 2), at(17, 2.4, .8)], [.9], 'cream') for k in (-1, 1)]; c.blob(at(-9, 1.7, -4.6), (3, 1.6, 3), 'paper', R=K, new=True)
    if label: c.hull(at(5, 2, 5.4), slab(7.2, .5, 2.9), 'flour', R=K); [c.hull(at(5 - (i * .8), 2.7, 4.2 + 2.2 * i), slab(5.2 - i, .2, .45), 'trousers', R=K) for i in range(2)]


def table():
    """It has lain under her bunk for weeks, and now it lies between the two bowls. Her hand is still on it."""
    s = story_dusk.kitchen(story_low.sky(rays=0).a * np.array([.45, .42, .78]), .3); M = story_home.MATS | {k: MATS[k] for k in ('cream', 'flour', 'trousers')} | {'paper': ([hexc(x) for x in ('4c3028', '74482c', '98683c', 'b48450', 'cc9c64')], .1)}
    def things(c): story_home.bowl_(c, -36, 0); story_home.bowl_(c, 36, 0); parcel(c, 0, 31)
    story_home.seat(s, tau('sit', draw=hero.draw_holder, nod=-4), 100, False); story_home.seat(s, riva('sit', draw=partner.draw_cave, nod=-10, handR=(17, 27, 9)), 548, True)
    half = 42; c = Canvas(2 * half + 12, 66, half + 6, 4, yaw=0, pitch=8); c.hull((0, 21, 0), slab(half, 1.8, 11), 'plank'); [c.hull(((half - 6) * k, 9, 0), slab(2, 10, 7), 'bark') for k in (-1, 1)]; things(c); big(s, done(c, M), 322, 392, 4)
    s.glow(322, 230, 460, 280, 'ffc080', .24); dark(s, 344, 394, .12); return s


ALL = ('bakers', 'courtyard', 'whitecap', 'bridge', 'hills', 'ask', 'table')
