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
import another, hero, ship
from scene import noise, ramp

AF, HF = another.frames(), hero.frames()
masked = lambda a, i=0: (another.draw(AF[a][i])[0], another.W - another.OX, another.H - another.OY)
champion = lambda a, i=0: (hero.draw(HF[a][i])[0], hero.OX, hero.H - hero.OY)
half = lambda img: solid(np.asarray(Image.fromarray(img).resize((img.shape[1] // 2, img.shape[0] // 2), Image.BOX)).copy())
NIGHT = dict(sky=(.24, .28, .52), land=(.24, .28, .48)); DUSK = dict(sky=(.96, .64, .56), land=(.86, .66, .70)); DAWN = dict(sky=(1, .86, .82), land=(.98, .86, .84), rays=.6)


def solid(a): a[..., 3] = np.where(a[..., 3] > 110, 255, 0); return a


def place(name, sky=(1, 1, 1), land=(1, 1, 1), rays=0., show=lambda x, k: True):
    """A scenery whose things stand at their own distance, as depth.go shows it while nothing moves."""
    s = Stage(); s.a[:] = 0; far = Image.open(f'{ASSETS}/{name}_far.png').convert('RGBA'); s.paint(np.kron(np.asarray(far).astype(np.float32) / 255, np.ones((2, 2, 1), np.float32)), -40, -30, tint=np.array(sky, np.float32))
    s.layer(name + '_ground', 216, 270, tint=np.array(land, np.float32)); sheet = picture(name + '_mid'); lit = False
    for row in re.findall(r'^\t\{(.*)\},$', open(f'{ART}/../stands_{name}.go').read(), re.M):
        u, v, w, h, left, top, x, k, foot = [float(q) for q in row.split(',')[:9]]
        if k >= .45 and not lit: s.layer(name + '_rays', -10, 340, add=True, alpha=rays); lit = True
        if not show(x, k): continue
        img = np.kron(sheet[int(v):int(v + h), int(u):int(u + w)], np.ones((2, 2, 1), np.float32)); s.paint(img, 2 * round((x + left * 2) / 2), 2 * round((212 + 78 * foot + top * 2) / 2), tint=np.array(land, np.float32))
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


def gong():
    s = night((), (.46, .48, .70)); ring(s, .55, 13)
    for k in range(13):                                                # thirteen strokes, thirteen parts, each as far from the next
        u = (k - 6) / 6; x0, y0, x1, y1 = 318 + 60 * u, 88, 320 + 292 * u, 152 + 58 * u * u; bright = .45 + .55 * k / 12
        for q in np.linspace(.3, 1, 90):
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q ** 1.7; w = 2 if q < .8 else 4; X, Y = int(x) // 2 * 2, int(y) // 2 * 2
            if 0 <= y < 474 and 0 <= x < 636: s.a[Y:Y + w, X:X + w] = np.minimum(s.a[Y:Y + w, X:X + w] + hx('ffd078') * ((q - .3) / .7) ** 2 * bright, 1)
        s.glow(x, y, 46, 46, 'ffc060', .9 * bright)
    cool = np.array([.80, .78, .92]); s.sprite(*champion('idle', 1), 186, 290, shadow=.3, tint=cool); s.sprite(*masked('lower', 3), 454, 290, shadow=.3, tint=cool); dark(s); return s


def landing():
    s = place('meadow', **DUSK, rays=.6); c = ship.ship((), turn=ship.TURN, legs=False, words=False); c.cut(ship.ROW); tint = np.array([1, .88, .88])
    s.sprite(ship.finish(c), 150, ship.ROW, 300, 286, tint=tint); s.sprite(ship.earth(), 150, 10, 300, 286, tint=tint); s.glow(396, 214, 120, 150, 'ffb060', .3)
    s.sprite(*champion('idle', 1), 500, 296, flip=True, shadow=.4, tint=np.array([1, .92, .90])); dark(s); return s


def note():
    s = place('roof', rays=.8); s.glow(560, 150, 260, 220, 'ffb060', .3); s.sprite(*masked('leap', 1), 560, 186, tint=np.array([.86, .76, .84])); s.sprite(*champion('idle', 1), 92, 290, shadow=.5); dark(s)
    x0, y0, x1, y1 = 150, 196, 510, 350; s.glow(330, 272, 520, 330, 'fff0c0', .38)
    s.a[y0 - 2:y1 + 6, x0 - 2:x1 + 6] *= .35; s.a[y0:y1, x0:x1] = hx('fff8e6'); s.a[y1 - 4:y1, x0:x1] = hx('d8ccb8')
    for j, line in enumerate(('When it flies,', 'they will know', 'where to write.')):
        y = y0 + 20 + 42 * j; s.text(line, 330, y, '3a2a4c', 4, None, True); s.a[y + 34:y + 36, x0 + 16:x1 - 16] = hx('d4c8d8')
    return s


def takeoff():
    s = place('meadow', **DAWN); c = ship.ship([p for p in ship.ORDER if p != 'hatch'], legs=False, turn=5); s.glow(150, 160, 330, 190, '54b8f4', .5); s.sprite(ship.finish(c), 150, 162, 318, 186, 1)
    i, ox, oy = figure('locust', 'idle'); s.sprite(half(i), ox // 2, oy // 2, 370, 158, 1, flip=True)
    s.glow(36, 180, 150, 60, 'a4ecff', .5)
    for name, x, y, flip in (('mother', 90, 312, True), ('mantis', 214, 304, True), ('lich', 318, 314, True), ('keeper', 432, 308, False), ('mainframe', 556, 312, False)): s.sprite(*figure(name, 'idle'), x, y, 1, flip, shadow=.4)
    for x, y, n in ((24, 326, 0), (142, 328, 2), (166, 320, 1)): s.sprite(*figure('wick', 'idle', n), x, y, 1, True, shadow=.4)
    dark(s, 350, 470, .3); return s


def notice():
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; s.a[:] = ramp(yy / 480, [(0, '3c6cb0'), (.6, '9cc8dc'), (1, 'f4e4c0')]); n = np.clip((noise(480, 640, 120, 5, 4) - .5) * 5, 0, .8)[..., None]; s.a = s.a * (1 - n) + n
    def panel(x0, y0, x1, y1, col, cut=0):
        a = np.minimum(np.minimum(xx - x0, x1 - 2 - xx), np.minimum(yy - y0, y1 - 2 - yy)); e = np.minimum(xx - x0, x1 - 2 - xx) + np.minimum(yy - y0, y1 - 2 - yy); m = (a >= 0) & (e >= cut); s.a[m] = np.clip(hx(col) * (1 + .10 * ((xx - x0) / (x1 - x0) - .5))[..., None], 0, 1)[m]
        s.a[m & ((xx - x0 < 4) | (y1 - 2 - yy < 4))] *= .72; hi = m & ((x1 - 2 - xx < 4) | (yy - y0 < 4)); s.a[hi] = np.minimum(s.a[hi] * 1.16, 1)
    panel(60, -10, 660, 500, '7c88a4'); panel(60, 0, 660, 14, 'd05848')      # above the word Skip
    for x in (108, 540): panel(x, -10, x + 4, 500, '50547a')
    panel(172, 60, 484, 500, 'c88c40', 26); panel(188, 76, 468, 500, '94a0b8', 20); panel(262, 88, 394, 188, '50547a', 16); g = (xx >= 272) & (xx < 384) & (yy >= 98) & (yy < 178); s.a[g] = (hx('f0b468') * (1 - .25 * (yy - 98) / 80)[..., None])[g]
    keep = s.a.copy(); s.sprite(*champion('idle', 1), 318, 306, 4); s.a = np.where(g[..., None], s.a, keep); shine = g & (np.abs(xx + yy - 450) < 9); s.a[shine] = np.minimum(s.a[shine] + .22, 1)
    for x in (198, 450):
        for y in (150, 290, 430): panel(x, y, x + 8, y + 8, '6a7294')
    x0, y0, x1, y1 = 216, 202, 440, 462; s.a[y0 + 8:y1 + 8, x0 + 8:x1 + 8] *= .65; s.a[y0:y1, x0:x1] = hx('f8f0dc'); s.a[y1 - 4:y1, x0:x1] = hx('d0c4b0'); ink = '3a2a4c'
    s.text('Notice 1 of 3', 328, y0 + 24, ink, 2, None, True)
    for y in (y0 + 14, y0 + 48): s.a[y:y + 2, x0 + 16:x1 - 16] = hx('58486c')
    for j, t in enumerate(('Case 400', 'remains open.', 'Please appear.')): s.text(t, 328, y0 + 66 + 24 * j, ink, 2, None, True)
    s.a[y0 + 150:y0 + 152, x0 + 16:x1 - 16] = hx('a898a0'); s.text('Issued', x0 + 20, y0 + 172, ink, 2, None); s.text('23:59', x0 + 20, y0 + 196, ink, 2, None)
    d = np.hypot(xx - 396, yy - 408); s.a[(abs(d - 36) < 2.4) | (abs(d - 28) < 1.4)] = hx('c83848'); s.text('400', 396, 402, 'c83848', 2, None, True); s.a[190:212, 314:342] = hx('e8dca0'); return s


SIZES = dict(takeoff=1)                                                 # the others are half as large
ALL = ('case', 'gong', 'landing', 'note', 'takeoff', 'notice')


def one(n):
    im = Image.fromarray((np.clip(globals()[n]().a, 0, 1) * 255).round().astype(np.uint8))
    if n not in SIZES: im = im.resize((320, 240), Image.BOX)
    im.quantize(128, dither=Image.Dither.NONE).save(f'{ART}/../assets/story_{n}.png', optimize=True); return n, os.path.getsize(f'{ART}/../assets/story_{n}.png') // 1024


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex:
        for n, kb in ex.map(one, sys.argv[1:] or ALL): print(n, kb, 'KB')
