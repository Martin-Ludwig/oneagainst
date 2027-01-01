"""Draws the stills of the story: python3 art/story.py [name ...]  writes assets/story_<name>.png

They are put together from the figures and layers of the game. Those of the prologue and of the
finale are half as large as the screen, one of their pixels is one of a figure; the takeoff has
smaller figures and needs all of it. Below y = 384 it stays dark for the words.
"""
import os, re, sys
from concurrent.futures import ProcessPoolExecutor
ART = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ART, 'concept'))
import stage
from stage import *
import another, hero, magpie, partner, raster, rig, scene_roof, ship
from scene import noise, ramp

AF, HF = another.frames(), hero.frames()
masked = lambda a, i=0: (another.draw(AF[a][i])[0], another.W - another.OX, another.H - another.OY)
champion = lambda a, i=0: (hero.draw(HF[a][i])[0], hero.OX, hero.H - hero.OY)
AS, MS, RS = another.stills(), magpie.stills(), partner.stills()
riva = lambda a: (partner.draw(RS[a])[0], partner.OX, partner.H - partner.OY)                         # looks to the right like him
friend = lambda a: (another.draw(AS[a])[0], another.W - another.OX, another.H - another.OY)
baron = lambda a: (magpie.draw(MS[a])[0], magpie.OX, magpie.H - magpie.OY)
NIGHT = dict(sky=(.24, .28, .52), land=(.24, .28, .48)); DUSK = dict(sky=(.96, .64, .56), land=(.86, .66, .70)); DAWN = dict(sky=(1, .86, .82), land=(.98, .86, .84), rays=.6)


def half(img):
    """Somebody further away, half as large."""
    F = getattr(img, 'F', 1)
    return raster.painted(img.copy(), 2 * F) if F > 1 else solid(np.asarray(Image.fromarray(img).resize((img.shape[1] // 2, img.shape[0] // 2), Image.BOX)).copy())


def solid(a): a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a


def wide(im):
    """What is far away lies out of focus like in the game, so it has no grain when it is twice as large."""
    im = im if isinstance(im, Image.Image) else Image.fromarray((np.clip(im, 0, 1) * 255).round().astype(np.uint8)); return np.asarray(im.convert('RGBA').resize((im.width * 2, im.height * 2), Image.BICUBIC)).astype(np.float32) / 255


def place(name, sky=(1, 1, 1), land=(1, 1, 1), rays=0., show=lambda x, k: True, far=None):
    """A scenery whose things stand at their own distance, as depth.go shows it while nothing moves."""
    s = Stage(); s.a[:] = 0
    if far is None or isinstance(far, str): far = wide(Image.open(f'{ASSETS}/{far or name + "_far"}.png'))
    s.paint(far, -40, -30, tint=np.array(sky, np.float32))
    s.layer(name + '_ground', 216, 270, tint=np.array(land, np.float32)); sheet = picture(name + '_mid'); lit = False
    for row in re.findall(r'^\t\{(.*)\},$', open(next(f for f in (f'{ART}/../stands_{name}.go', f'{ART}/../stands_{name}_wall.go') if os.path.exists(f))).read(), re.M):
        u, v, w, h, left, top, x, k, foot = [float(q) for q in row.split(',')[:9]]
        if k >= .45 and not lit: s.layer(name + '_rays', -10, 340, add=True, alpha=rays); lit = True
        if not show(x, k): continue
        s.paint(sheet[int(v):int(v + h), int(u):int(u + w)], round(x + left), round(212 + 78 * foot + top), tint=np.array(land, np.float32))
    return s


def dark(s, y0=330, y1=390, floor=.16):
    s.a *= np.interp(np.arange(480), [y0, y1], [1, floor])[:, None, None].astype(np.float32)


def ring(s, k=1., cut=None):
    """The ring the ship draws on the ground, with a low wall of light."""
    x, y, w, h = 320, 290, 500, 72; yy, xx = np.mgrid[0:480, 0:640].astype(np.float32); d = np.hypot((xx - x) / (w / 2), (yy - y) / (h / 2)); an = np.degrees(np.arctan2(yy - y, xx - x))
    v = np.exp(-((d - 1) / .035) ** 2) + .35 * np.exp(-((d - 1) / .13) ** 2)
    if cut: v = v * (np.abs((an + 180) % (360 / cut) - 180 / cut) > 360 / cut * .13)
    else:
        wall = np.zeros_like(v)
        for j in range(0, 46, 2): wall = np.maximum(wall, np.exp(-((np.hypot((xx - x) / (w / 2), (yy + j - y) / (h / 2)) - 1) / .03) ** 2) * (1 - j / 46) * .34)
        v = v + wall + .10 * (d < 1)
    s.a = np.minimum(s.a + np.clip(v * k, 0, 1)[..., None] * hx('ffd070').astype(np.float32), 1)


def night(parts, tint):
    """The meadow at night with the ship above it. Nobody may read the words on it yet."""
    s = place('meadow', **NIGHT); r = np.random.default_rng(3)
    for _ in range(70): x, y = int(r.uniform(180, 460)) // 2 * 2, int(r.uniform(0, 110)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('dce8ff') * r.uniform(.5, 1)
    s.sprite(ship.finish(ship.ship(parts, legs=False, words=False)), 150, 162, 312, 150, 1, tint=np.array(tint)); return s


def case():
    s = night(ship.ORDER, (.72, .74, .92)); yy, xx = np.mgrid[0:480, 0:640].astype(np.float32); t = np.clip((yy - 132) / 162, 0, 1)
    cone = (np.clip(1 - np.abs(xx - 320) / (60 + 196 * t), 0, 1) ** .6) * (yy > 132) * (yy < 300) * (.30 - .17 * t); s.a = np.minimum(s.a + cone[..., None] * hx('ffd890').astype(np.float32), 1)
    s.glow(320, 136, 260, 60, 'ffd890', .5); s.glow(178, 104, 110, 110, '54b8f4', .5); ring(s); warm = np.array([1, .94, .90])
    s.sprite(*champion('wind', 3), 186, 290, shadow=.3, tint=warm); s.sprite(*masked('lower', 2), 454, 290, shadow=.3, tint=warm); dark(s); return s


def tiebreaker():
    """The ship stands in the meadow with the ring in front of it, and its champion is ready."""
    s = place('meadow', sky=(.62, .58, .86), land=(.60, .58, .80), rays=.3); c = ship.ship(ship.ORDER, turn=ship.TURN, legs=False, words=False); c.cut(ship.ROW); tint = np.array([.86, .84, .98])
    s.sprite(ship.finish(c), 150, ship.ROW, 330, 268, tint=tint); s.sprite(ship.earth(), 150, 10, 330, 268, tint=tint); s.glow(96, 190, 150, 170, '54b8f4', .4); ring(s, .8)
    s.sprite(*champion('wind', 3), 320, 306, shadow=.3, tint=np.array([1, .95, .92])); dark(s); return s


def gong():
    s = night((), (.46, .48, .70)); ring(s, .55, 13)
    for k in range(13):                                                # thirteen strokes, thirteen parts, each as far from the next
        u = (k - 6) / 6; x0, y0, x1, y1 = 318 + 60 * u, 88, 320 + 292 * u, 152 + 58 * u * u; bright = .45 + .55 * k / 12
        for q in np.linspace(.3, 1, 90):
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q ** 1.7; w = 2 if q < .8 else 4; X, Y = int(x) // 2 * 2, int(y) // 2 * 2
            if 0 <= y < 474 and 0 <= x < 636: s.a[Y:Y + w, X:X + w] = np.minimum(s.a[Y:Y + w, X:X + w] + hx('ffd078') * ((q - .3) / .7) ** 2 * bright, 1)
        s.glow(x, y, 46, 46, 'ffc060', .9 * bright)
    cool = np.array([.80, .78, .92]); s.sprite(*champion('rest', 1), 186, 290, shadow=.3, tint=cool); s.sprite(*masked('lower', 3), 454, 290, shadow=.3, tint=cool); dark(s); return s


def landing():
    s = place('meadow', **DUSK, rays=.6); c = ship.ship((), turn=ship.TURN, legs=False, words=False); c.cut(ship.ROW); tint = np.array([1, .88, .88])
    s.sprite(ship.finish(c), 150, ship.ROW, 300, 286, tint=tint); s.sprite(ship.earth(), 150, 10, 300, 286, tint=tint); s.glow(396, 214, 120, 150, 'ffb060', .3)
    s.sprite(*champion('rest', 1), 500, 296, flip=True, shadow=.4, tint=np.array([1, .92, .90])); dark(s); return s


def carried():
    """People found the parts and take them home, while he is still looking for the door."""
    s = place('meadow', **DUSK, rays=.6); tint = np.array([1, .90, .88])
    for part, x, y in (('hatch', 256, 238), ('scanner', 416, 238), ('hearth', 556, 268)):
        img = ship.one(part); v, u = np.where(img[..., 3] > 0); img = img[v.min():v.max() + 1, u.min():u.max() + 1]; s.sprite(img, img.shape[1] // 2, img.shape[0], x, y, 1, tint=tint)
    for name, x, y, n in (('locust', 268, 318, 0), ('mantis', 420, 316, 0), ('wick', 536, 324, 0), ('wick', 576, 324, 2)): s.sprite(*figure(name, 'idle', n), x, y, 1, True, shadow=.4, tint=tint)
    i, ox, oy = champion('rest', 1); s.sprite(i, ox, oy, 96, 330, 2, shadow=.4, tint=tint); dark(s, 340, 390); return s


def visit():
    """Somebody sits on the ship and takes its measure."""
    s = place('meadow', sky=(1, .93, .84), land=(1, .95, .88), rays=.7); c = ship.ship(ship.ORDER[:3], turn=ship.TURN, legs=False, words=False); c.cut(ship.ROW); tint = np.array([1, .95, .92])
    s.sprite(*baron('sit'), 306, 166, tint=tint)
    s.sprite(ship.finish(c), 150, ship.ROW, 300, 334, tint=tint); s.sprite(ship.earth(), 150, 10, 300, 334, tint=tint)
    for y in range(144, 310, 2):                                                          # his tape hangs down the hull
        x = 214 + int(round(3 * np.sin(y / 19))) // 2 * 2; s.a[y:y + 2, x - 2:x + 10] = hx('6c3c28'); s.a[y:y + 2, x:x + 8] = hx('f8d468' if y % 12 else '6c3c28')
        if y % 12 == 0: s.a[y:y + 2, x:x + 4] = hx('6c3c28')
    s.sprite(*champion('rest', 1), 520, 344, flip=True, shadow=.4); dark(s, 346, 394); return s


def disc(s, x, y, r, col, edge=0.):
    yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy, xx; d = np.hypot(xx - x, yy - y); m = (d <= r) & (d >= edge); s.a[m] = hx(col); return m


def shadow():
    """The clock tower at night. On its face is a shadow that does not belong to the clock."""
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy, xx; s.a[:] = ramp(yy / 400, [(0, '10143a'), (.55, '2a2a64'), (1, '54407c')]); r = np.random.default_rng(8)
    for _ in range(90): x, y = int(r.uniform(0, 639)) // 2 * 2, int(r.uniform(0, 250)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('dce8ff') * r.uniform(.4, 1)
    n = np.clip((noise(480, 640, 150, 5, 9) - .52) * 5, 0, .5)[..., None]; s.a = s.a * (1 - n) + hx('5c4c8c') * n
    def wall(m, col, seam=True):
        t = 1 + .16 * ((xx - 320) / 180); t = np.where((yy % 24 < 2) | ((xx + (yy // 24 % 2) * 22) % 44 < 2), t * .84, t) if seam else t; s.a[m] = np.clip(hx(col) * t[..., None], 0, 1)[m]
    wall((abs(xx - 320) < 168) & (yy > 30), '3a3462'); wall((abs(xx - 320) < 184) & (abs(yy - 30) < 10), '544a7c', False); wall((abs(xx - 320) < 184) & (abs(yy - 344) < 8), '544a7c', False); wall((abs(xx - 320) < (yy + 90) * 1.8) & (yy < 20), '2c5a5c', False)
    s.glow(320, 188, 560, 470, 'ffc870', .30); disc(s, 320, 188, 146, '241a3c'); disc(s, 320, 188, 140, 'b8783c'); disc(s, 320, 188, 130, 'ffe8a8'); s.glow(320, 188, 300, 300, 'fff4d0', .25)
    for k in range(12):
        a = k * np.pi / 6; L = 22 if k % 3 == 0 else 12
        for q in range(L): x, y = 320 + np.sin(a) * (122 - q), 188 - np.cos(a) * (122 - q); w = 3 if k % 3 == 0 else 2; s.a[int(y - w) // 2 * 2:int(y + w) // 2 * 2 + 2, int(x - w) // 2 * 2:int(x + w) // 2 * 2 + 2] = hx('7c4c34')
    face = np.hypot(xx - 320, yy - 188) < 130; img, ox, oy = baron('watch'); keep = s.a.copy()
    dusk = np.array([.30, .22, .42]); s.sprite(np.where(img[..., 3:] > 0, 255, 0).astype(np.uint8) * np.array([1, 1, 1, 1], np.uint8), ox, oy, 352, 296, 2, tint=dusk, alpha=.92); s.a = np.where(face[..., None], s.a, keep)
    for a, L, w in ((-.02, 104, 3), (-.35, 66, 4)):                                         # two minutes to midnight, as always
        for q in np.linspace(-14, L, 160): x, y = 320 + np.sin(a) * q, 188 - np.cos(a) * q; s.a[int(y - w) // 2 * 2:int(y + w) // 2 * 2, int(x - w) // 2 * 2:int(x + w) // 2 * 2] = hx('5c3428')
    disc(s, 320, 188, 8, 'f8d468'); r = np.random.default_rng(4)
    for i in range(15):                                                                    # the roofs below
        x = i * 48 - 12; top = 318 + r.integers(-10, 22) - 26 * (abs(i - 6.5) > 4); w = 28; m = ((abs(xx - x) < w) & (yy > top)) | ((abs(xx - x) < (yy - top + 24) * w / 24) & (yy > top - 24) & (yy <= top)); s.a[m] = hx('1c1838' if i % 2 else '231d44')
        if r.random() < .6 and 150 > 0: s.a[top + 14:top + 24, x - 4:x + 4] = hx('ffc870')
    m = yy > 372; s.a[m] = hx('181430'); s.sprite(*champion('rest', 1), 92, 372, tint=np.array([.86, .82, .98])); dark(s, 346, 400, .2); return s


BARE = lambda x, k: x not in (612, 338) and k not in (.7, .58)                               # the roof without what belongs to the auction


def seats(s, y, xs, k=2, tint=.62):
    """A row of empty chairs close to the viewer."""
    x0, _, _, _, img, ox, oy = scene_roof.chair((0, .9))
    for x in xs: s.sprite(img, ox, oy, x, y, k, tint=np.array([tint, tint * .96, tint * 1.08]))


def desk(s, x, y, k=2):
    _, _, _, _, img, ox, oy = scene_roof.case((0, .95)); s.sprite(img, ox, oy, x, y, k)


def chairs():
    """He bows to rows of chairs, and nobody sits on them."""
    s = place('roof', rays=.8, show=BARE)
    s.sprite(*baron('bow'), 440, 286, shadow=.4); desk(s, 356, 304); s.sprite(*champion('rest', 1), 76, 290, shadow=.4)
    seats(s, 316, range(150, 330, 46), tint=.80); seats(s, 354, range(120, 640, 52), tint=.62); seats(s, 402, range(86, 700, 58), tint=.40); dark(s, 336, 392, .14); return s


def near(blur=5, shift=0):
    """The roof far behind somebody close to the viewer."""
    s = place('roof', rays=.9, show=BARE); a = np.stack([gf(s.a[..., i], blur) for i in range(3)], -1); n = abs(shift); s.a = np.pad(a, ((0, 0), (n, n), (0, 0)), 'reflect')[:, n - shift:n - shift + 640]; s.a = (np.round(s.a * 26) / 26).astype(np.float32); s.a[330:] *= .7; return s


def big(s, what, x, y, k, flip=False, tint=None): s.sprite(*what, x, y, k, flip, tint=tint)


def friend_():
    """Lot 13 sits on a chair of its own and waves as well as it can."""
    s = near(4, -60); _, _, _, _, img, ox, oy = scene_roof.chair((0, 1.05)); warm = np.array([1, .95, .94])
    big(s, baron('call'), 470, 372, 4, tint=warm); big(s, (img, ox, oy), 196, 372, 4, True); big(s, friend('tied_sit'), 190, 372, 4)
    x0, y0 = 132, 262; s.a[y0 - 4:y0 + 38, x0 - 4:x0 + 88] = hx('3a2230'); s.a[y0:y0 + 34, x0:x0 + 84] = hx('fcecc0'); s.text('Lot 13', x0 + 42, y0 + 10, '4c3068', 2, None, True); dark(s, 352, 392, .12); return s


def scarf():
    """His eye has fallen on the red cloth."""
    s = near(4, 0); s.glow(262, 222, 170, 150, 'ffd890', .3); big(s, baron('reach'), 496, 372, 4); big(s, champion('rest', 1), 204, 372, 4); dark(s, 352, 392, .12); return s


def tear(img):
    """The red cloth has a tear now. Nothing of it is missing: its two edges still lie side by side."""
    img = img.copy(); on = img[..., 3] > 0; x0 = np.nonzero(on)[1].min() + 7; y0 = np.nonzero(on[:, x0])[0].min()
    deep = min(int(on[y0:y0 + 14, x0 + 3].sum() * .62), 8)
    for j in range(deep):                                                                   # from the upper edge inwards, never through
        x, w = x0 + 1 + j // 2, 3 - j // 3
        if j < deep - 1: img[y0 + j, x:x + w] = 0
        for q in (x - 1, x + w): img[y0 + j, q, :3] = (46, 10, 28)
        if j == deep - 1: img[y0 + j, x:x + w, :3] = (46, 10, 28)
    return img


def ticket(s, x, y, a, k, dim=1.):
    """A price tag in the air, turned by a."""
    yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy - y, xx - x; u, v = xx * np.cos(a) + yy * np.sin(a), -xx * np.sin(a) + yy * np.cos(a); w, h = 7 * k, 12 * k
    shape = lambda g: (abs(u) < w + g) & (abs(v) < h + g) & (abs(u) - v * 0 + -v < w + h * .55 + g); s.a[shape(2)] = hx('3a2440') * dim; s.a[shape(0)] = hx('fcecc0') * dim
    s.a[np.hypot(u, v + h * .62) < 1.6 * k] = hx('6c4438') * dim; s.a[(abs(u) < w * .55) & ((abs(v - h * .15) < .9 * k) | (abs(v - h * .55) < .9 * k))] = hx('a884b0') * dim


def escape():
    """He is off, and it rains price tags over Midnight."""
    s = place('roof', rays=1., show=BARE); r = np.random.default_rng(12)
    for _ in range(46): ticket(s, r.uniform(10, 630), r.uniform(6, 250), r.uniform(-1.4, 1.4), r.uniform(.35, .6), .84)
    s.sprite(*baron('fly'), 446, 196, 2); img, ox, oy = champion('rest', 3); s.sprite(tear(img), ox, oy, 170, 330, 4)
    for x, y, a, k in ((330, 250, .5, 1.3), (598, 236, -.7, 1.5), (386, 306, 1.1, 1.6), (520, 320, -.3, 1.8), (36, 150, .4, 1.4), (292, 70, -.5, 1.1), (262, 170, .9, 1.)): ticket(s, x, y, a, k)
    dark(s, 338, 392, .12); return s


def mask():
    """The costume was only light. It goes out from one side, and there she is."""
    s = near(3, 20); _, _, _, _, img, ox, oy = scene_roof.chair((0, 1.05)); big(s, (img, ox, oy), 466, 372, 4, True); i, ox, oy = champion('rest', 1); big(s, (tear(i), ox, oy), 176, 372, 4)
    keep = s.a.copy(); big(s, riva('sit'), 460, 372, 4, True); hers = s.a.copy(); s.a = keep.copy(); big(s, friend('sit'), 460, 372, 4); light = s.a.copy()
    yy, xx = np.mgrid[0:480, 0:640]; yy, xx = yy // 4 * 4, xx // 4 * 4; r = np.random.default_rng(7); edge = 462 + (r.integers(-3, 4, 120) * 4)[yy // 4] + 12 * np.sin(yy / 31.)      # torn line by line, like a bad picture
    m = xx < edge; drawn = (light != keep).any(-1); flick = drawn & (yy % 28 == 0); light[flick] = np.minimum(light[flick] * .8 + hx('3cb0a4') * .35, 1); s.a = np.where(m[..., None], light, hers)
    s.a[drawn & (np.abs(xx - edge) < 5) & (yy < 372)] = hx('9cecd0')
    for _ in range(34):                                                    # what is left of the light flies off
        x, y = int(edge[200, 0] + r.uniform(4, 130)) // 4 * 4, int(r.uniform(120, 350)) // 4 * 4; s.a[y:y + 4, x:x + 4] = hx(('3cb0a4', '9cecd0', '1c7478')[int(r.integers(3))])
    s.glow(440, 250, 120, 300, '3cb0a4', .22); rope(s); dark(s, 372, 396, .12); return s


def rope(s):
    """The golden cord on the floor."""
    for a in np.linspace(0, 2 * np.pi, 240): x, y = 330 + 44 * np.cos(a * 2.0) * (1 - .16 * a / 6), 366 + 9 * np.sin(a * 2.0) + a; s.a[int(y) // 4 * 4:int(y) // 4 * 4 + 4, int(x) // 4 * 4:int(x) // 4 * 4 + 4] = hx('e8bc60' if int(a * 12) % 2 else 'a06c34')


def duo():
    """Side by side for the first time, and below them whose piece is whose."""
    s = place('meadow', sky=(1, .97, .92), rays=.8); s.a = (np.round(np.stack([gf(s.a[..., i], 3) for i in range(3)], -1) * 26) / 26).astype(np.float32)
    i, ox, oy = champion('idle', 1); s.sprite(i, ox, oy, 200, 262, 3, flip=True, shadow=.3); s.sprite(partner.draw(partner.IDLE)[0], partner.OX, partner.H - partner.OY, 440, 262, 3, shadow=.3)
    sheet = np.asarray(Image.open(f'{ASSETS}/gear.png').convert('RGBA'))
    for slot, x, col in ((0, 116, '3478c8'), (2, 240, '3478c8'), (1, 400, '8474bc'), (3, 524, '8474bc')):
        s.a[276:368, x - 46:x + 46] = hx(col); s.a[280:364, x - 42:x + 42] = hx('2a2238'); s.sprite(sheet[:84, slot * 80:slot * 80 + 78], 39, 42, x, 322, 1)
    dark(s, 370, 392, .1); return s


def bowl():
    """The auction is over. One of the chairs is taken after all."""
    s = near(3, 20); _, _, _, _, img, ox, oy = scene_roof.chair((0, 1.05)); big(s, (img, ox, oy), 466, 372, 4, True); big(s, riva('bowl'), 460, 372, 4, True); i, ox, oy = champion('rest', 1); big(s, (tear(i), ox, oy), 176, 372, 4)
    rope(s)
    dark(s, 372, 396, .12); return s


def takeoff():
    """The ship is high over the furrow of its landing, and both stand on the roof."""
    s = place('meadow', **DAWN); e = ship.earth()[:, :176]; s.sprite(e, 88, 10, 300, 318, 2); c = ship.ship(ship.ORDER, legs=False, turn=6)
    s.glow(320, 160, 330, 190, '54b8f4', .4); s.sprite(ship.finish(c), 150, 162, 330, 226, 1)
    s.sprite(*figure('partner', 'idle'), 292, 104, 1); s.sprite(*champion('rest', 1), 392, 119, 1)
    dark(s, 350, 470, .3); return s


def notice():
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy, xx; s.a[:] = ramp(yy / 480, [(0, '3c6cb0'), (.6, '9cc8dc'), (1, 'f4e4c0')]); n = np.clip((noise(480, 640, 120, 5, 4) - .5) * 5, 0, .8)[..., None]; s.a = s.a * (1 - n) + n
    def panel(x0, y0, x1, y1, col, cut=0):
        a = np.minimum(np.minimum(xx - x0, x1 - 2 - xx), np.minimum(yy - y0, y1 - 2 - yy)); e = np.minimum(xx - x0, x1 - 2 - xx) + np.minimum(yy - y0, y1 - 2 - yy); m = (a >= 0) & (e >= cut); s.a[m] = np.clip(hx(col) * (1 + .10 * ((xx - x0) / (x1 - x0) - .5))[..., None], 0, 1)[m]
        s.a[m & ((xx - x0 < 4) | (y1 - 2 - yy < 4))] *= .72; hi = m & ((x1 - 2 - xx < 4) | (yy - y0 < 4)); s.a[hi] = np.minimum(s.a[hi] * 1.16, 1)
    panel(60, -10, 660, 500, '7c88a4'); panel(60, 0, 660, 14, 'd05848')      # above the word Skip
    for x in (108, 540): panel(x, -10, x + 4, 500, '50547a')
    panel(172, 60, 484, 500, 'c88c40', 26); panel(188, 76, 468, 500, '94a0b8', 20); panel(262, 88, 394, 188, '50547a', 16); g = (xx >= 272) & (xx < 384) & (yy >= 98) & (yy < 178); s.a[g] = (hx('f0b468') * (1 - .25 * (yy - 98) / 80)[..., None])[g]
    keep = s.a.copy(); s.sprite(*champion('rest', 1), 318, 306, 4); s.a = np.where(g[..., None], s.a, keep); shine = g & (np.abs(xx + yy - 450) < 9); s.a[shine] = np.minimum(s.a[shine] + .22, 1)
    for x in (198, 450):
        for y in (150, 290, 430): panel(x, y, x + 8, y + 8, '6a7294')
    x0, y0, x1, y1 = 216, 202, 440, 462; s.a[y0 + 8:y1 + 8, x0 + 8:x1 + 8] *= .65; s.a[y0:y1, x0:x1] = hx('f8f0dc'); s.a[y1 - 4:y1, x0:x1] = hx('d0c4b0'); ink = '3a2a4c'
    s.text('Notice 1 of 3', 328, y0 + 24, ink, 2, None, True)
    for y in (y0 + 14, y0 + 48): s.a[y:y + 2, x0 + 16:x1 - 16] = hx('58486c')
    for j, t in enumerate(('Case 400', 'remains open.', 'Please appear.')): s.text(t, 328, y0 + 66 + 24 * j, ink, 2, None, True)
    s.a[y0 + 150:y0 + 152, x0 + 16:x1 - 16] = hx('a898a0'); s.text('Issued', x0 + 20, y0 + 172, ink, 2, None); s.text('23:59', x0 + 20, y0 + 196, ink, 2, None)
    d = np.hypot(xx - 396, yy - 408); s.a[(abs(d - 36) < 2.4) | (abs(d - 28) < 1.4)] = hx('c83848'); s.text('400', 396, 402, 'c83848', 2, None, True); s.a[190:212, 314:342] = hx('e8dca0'); return s


NAMES = dict(friend='friend_', bell='bell_', moth='moth_', beam='beam_')                              # the figure or the thing has the name already
ALL = ('case', 'tiebreaker', 'gong', 'landing', 'carried', 'visit', 'shadow', 'chairs', 'friend', 'scarf', 'escape', 'mask', 'duo', 'bowl', 'takeoff', 'notice')


# Where Tau and Riva sit down and the picture has no chair for them, they bring their stools.
STOOLS = set('''alone_why_doesnt_he bill_head_in_the_basket bill_rolls_out bill_we_won chair_four_on_a_bench chair_knock chair_shares_his_bread even_soup
    giant_table_on_his_hand gong_first_chair inside_no_job inside_she_says_it inside_spoons inside_still_warm lamps_in_the_snow lamps_morning lamps_two_sugars
    mended notes past_beside sitdown slice_one_paw_down table_two_chairs cabinet_two_dented_spoons crank_lift rusk_nobody_wanted_to_start
    sale_quite_short spoon_six_in_the_morning title_fewer_pins told_new_dents told_the_heap'''.split())


def one(n, keep=True):
    import acts, story_after, story_august, story_bay, story_case, story_dusk, story_evenfield, story_guffaw, story_home, story_low, story_passage, story_picnic, story_post, story_refund, story_rounds, story_shelf, story_verdict, story_view, story_yesterday
    paint = next((getattr(m, getattr(m, 'NAMES', NAMES).get(n, n)) for m in (story_after, story_dusk, story_low, story_home, story_case, story_verdict, story_refund, story_august, story_rounds, story_bay, story_picnic, story_guffaw, story_view, story_post, story_yesterday, story_shelf, story_evenfield, story_passage, *acts.all_of('STILLS')) if n in m.ALL), None) or globals()[NAMES.get(n, n)]
    rig.stools = n in STOOLS
    if not keep: paint(); return                                                    # only to see what is on it, see looks.py
    a = stage.finely(paint).a
    im = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8))
    im.quantize(256, method=1, kmeans=4, dither=Image.Dither.NONE).save(f'{ART}/../assets/story_{n}.png', optimize=True); return n, os.path.getsize(f'{ART}/../assets/story_{n}.png') // 1024


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit('which ones? "all" paints every picture anew and changes those of other acts')
    import acts, story_after, story_august, story_bay, story_case, story_dusk, story_evenfield, story_guffaw, story_home, story_low, story_passage, story_picnic, story_post, story_refund, story_rounds, story_shelf, story_verdict, story_view, story_yesterday
    with ProcessPoolExecutor(4) as ex:
        for n, kb in ex.map(one, (sys.argv[1:] if sys.argv[1] != 'all' else None) or ALL + story_dusk.ALL + story_low.ALL + story_home.ALL + story_case.ALL + story_verdict.ALL + story_refund.ALL + story_august.ALL + story_rounds.ALL + story_bay.ALL + story_picnic.ALL + story_guffaw.ALL + story_view.ALL + story_post.ALL + story_yesterday.ALL + story_shelf.ALL + story_evenfield.ALL + story_passage.ALL + story_after.ALL + tuple(n for m in acts.all_of("STILLS") for n in m.ALL)): print(n, kb, 'KB')
