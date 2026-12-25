"""Concept pictures for Arc 1 of the story: python3 concept/arc1.py <folder> [picture ...]

Everything is put together from the figures and layers of the game, in its resolution, so a picture shows what the
screen could show. In every place a very small Hopper has arrived before the hero (seed 5 of the story).
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from stage import *
import another, hero, ship
from scene import noise, ramp

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
ROOF = os.path.join(OUT, 'dach-ebenen')
AF, HF = another.frames(), hero.frames()
AX, AY = another.W - another.OX, another.H - another.OY
masked = lambda a, i=0: (another.draw(AF[a][i])[0], AX, AY)
champion = lambda a, i=0: (hero.draw(HF[a][i])[0], hero.OX, hero.H - hero.OY)
DUSK = dict(sky=(.93, .60, .52), land=(.82, .62, .66)); NIGHT = dict(sky=(.20, .24, .46), land=(.22, .26, .46), rays=.12); DAWN = dict(sky=(1, .82, .80), land=(.96, .84, .84), rays=.9)


def little(s, x, y, flip=False, **kw):
    img, ox, oy = figure('hopper', 'idle', 1); im = Image.fromarray(img); im = im.resize((im.width // 2, im.height // 2), Image.BOX); a = np.asarray(im).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    s.sprite(a, ox // 2, oy // 2, x, y, 1, flip, shadow=.3, **kw)


def grass(s, spots, tint=(1, 1, 1)):
    """Tufts of the meadow in front of something."""
    p = _props()
    for i, (x, y) in enumerate(spots): t = p[i % len(p)]; s.sprite(t, t.shape[1] // 2, t.shape[0], x, y, 2, i % 2 == 1, tint=np.array(tint))


def _props():
    src = open(os.path.join(HERE, '../../atlas.go')).read(); b = src[src.index('var props'):]; b = b[b.index('"grass"'):]; sheet = picture('props'); out = []
    for f in re.findall(r'\{X: (\d+), Y: (\d+), W: (\d+), H: (\d+)\}', b)[:4]: x, y, w, h = map(int, f); out.append((sheet[y:y + h, x:x + w] * 255).round().astype(np.uint8))
    return out


def paper(s, x, y, w=20, h=26, lines=5, skew=0):
    for j in range(0, h, 2):
        o = int(skew * j / h); s.a[y + j:y + j + 2, x + o:x + o + w] = hx('f8f0dc' if j < h - 4 else 'd8ccb8')
        if 4 <= j < h - 6 and j // 2 % 2 == 0: s.a[y + j:y + j + 2, x + o + 4:x + o + w - 4 - (j * 7 % 5)] = hx('58486c')


# ---- the pictures

def figur():
    s = Stage(760, 560); yy, xx = np.mgrid[0:560, 0:760]
    s.a[:] = ramp(np.clip(yy / 560 + .06 * (noise(560, 760, 90, 3, 2) - .5), 0, 1), [(0, '4c4260'), (.7, '6c5872'), (1, '4a3c58')])
    s.glow(170, 280, 460, 460, 'ffb080', .30)
    s.text('Another', 28, 24, k=4); s.text('The same coat.', 28, 64, 'c8b8c8'); s.text('The same moves.', 28, 84, 'c8b8c8'); s.text('Always masked.', 28, 104, 'c8b8c8')
    i, ox, oy = masked('idle', 1); s.sprite(i, ox, oy, 178, 440, 5, shadow=.4)
    s.text('Only Another', 384, 26, 'f0b878'); x0 = 450
    for k, (a, n, t) in enumerate((('wait', 1, 'waits'), ('lower', 2, 'lowers the blade'), ('leap', 1, 'leaps off the roof'))):
        i, ox, oy = masked(a, n); s.sprite(i, ox, oy, x0 + 114 * k, 182 - (8 if a == 'leap' else 0), 2, shadow=.35); s.text(t.split(' ')[0] if k != 1 else 'gives up', x0 + 114 * k, 196, 'c8b8c8', middle=True)
    s.text('The hero, move for move', 384, 234, 'f0b878')
    for k, (a, n) in enumerate((('raise', 3), ('stab', 0), ('cast', 0))):
        x = 446 + 122 * k; i, ox, oy = champion(a, n); s.sprite(i, ox, oy, x - (18 if a == 'stab' else 0), 402, 2, shadow=.35); i, ox, oy = masked(a, n); s.sprite(i, ox, oy, x + (18 if a == 'stab' else 0), 538, 2, shadow=.35)
    for k, (c, t) in enumerate((('1c7478', 'hood'), ('fbf4e4', 'mask'), ('54506e', 'coat'), ('94a8b4', 'silver'), ('774436', 'boots'))):
        s.a[484:508, 28 + 58 * k:72 + 58 * k] = hx(c); s.text(t, 28 + 58 * k, 516, 'c8b8c8', k=1)
    s.save(f'{OUT}/01-another.png')


def finale():
    s = Stage(); s.area('roof', ROOF); little(s, 334, 262)
    i, ox, oy = champion('idle', 1); s.sprite(i, ox, oy, 185, 290, shadow=.5)
    i, ox, oy = masked('wait', 2); s.sprite(i, ox, oy, 455, 290, shadow=.5)
    s.layer('roof_near', 292, 200, ROOF); s.vignette(); s.save(f'{OUT}/02-finale-first-light.png')
    s = Stage(); s.area('roof', ROOF, rays=1.3); little(s, 334, 262)
    i, ox, oy = masked('leap', 1); s.glow(560, 160, 300, 240, 'ffb060', .35); s.sprite(i, ox, oy, 548, 218, tint=np.array([.74, .60, .70]))
    i, ox, oy = champion('final', 1); s.sprite(i, ox, oy, 300, 290, shadow=.5)
    paper(s, 424, 262, skew=-6); s.glow(432, 272, 90, 70, 'fff0c0', .35)
    for x, y in ((470, 226), (492, 208), (508, 196)): s.a[y:y + 2, x:x + 4] = hx('9cecd0')
    s.layer('roof_near', 292, 200, ROOF); s.vignette(); s.save(f'{OUT}/03-finale-der-zettel.png')


def schiff():
    s = Stage(); s.area('meadow', **DUSK); little(s, 58, 272, tint=np.array([.9, .7, .72]))
    c = ship.ship((), turn=-3.5, legs=False); c.cut(158); img = ship.finish(c)
    yy, xx = np.mgrid[0:480, 0:640]; ditch = np.exp(-(((xx - 260) / 330.) ** 2 + ((yy - 306) / 15.) ** 2) * 2); s.a = s.a * (1 - .62 * ditch[..., None]) + ditch[..., None] * .62 * hx('38242c')
    s.sprite(img, 150, 158, 288, 308, tint=np.array([1.0, .86, .86])); s.glow(388, 230, 150, 170, 'ffb060', .30)
    r = np.random.default_rng(4)
    for _ in range(170):                                             # earth it pushed up
        x = int(r.uniform(20, 560)) // 2 * 2; y = int(306 + r.normal(0, 4) + 5 * np.sin(x / 40)) // 2 * 2; q = int(r.choice([2, 4, 6])); s.a[y:y + q, x:x + q * 2] = hx(r.choice(['4a2c34', '6c4038', '8c5a44', '34202c']))
    grass(s, [(24, 318), (66, 322), (118, 316), (166, 322), (222, 318), (276, 322), (330, 320), (520, 320), (566, 316), (618, 322)], (.80, .60, .62))
    for k in range(13): s.a[322:326, 414 + 10 * k:418 + 10 * k] = hx('d6e8ec'); s.a[326:332, 415 + 10 * k:417 + 10 * k] = hx('64789a')    # the bolts, sorted and laid in a row
    i, ox, oy = champion('idle', 1); s.sprite(i, ox, oy, 470, 306, flip=True, shadow=.4, tint=np.array([1, .88, .86]))
    s.layer('meadow_near', 300, 180, tint=np.array([.7, .55, .6])); s.vignette(); s.save(f'{OUT}/04-schiff-in-der-wiese.png')


def light_ring(s, x, y, w, h, k=1., cut=None):
    """The ring the ship draws on the ground, with a low wall of light."""
    yy, xx = np.mgrid[0:s.h, 0:s.w].astype(np.float32); d = np.hypot((xx - x) / (w / 2), (yy - y) / (h / 2)); an = np.degrees(np.arctan2(yy - y, xx - x))
    v = np.exp(-((d - 1) / .035) ** 2) + .35 * np.exp(-((d - 1) / .13) ** 2); wall = np.zeros_like(v)
    for j in range(0, 46, 2): dd = np.hypot((xx - x) / (w / 2), (yy + j - y) / (h / 2)); wall = np.maximum(wall, np.exp(-((dd - 1) / .03) ** 2) * (1 - j / 46) * .34)
    v = v if cut else v + wall + .10 * (d < 1)
    if cut: v = v * (np.abs((an + 180) % (360 / cut) - 180 / cut) > 360 / cut * .13)
    s.a = np.minimum(s.a + np.clip(v * k, 0, 1)[..., None] * hx('ffd070').astype(np.float32), 1)


def auftakt():
    have = ('hatch', 'engine', 'scanner', 'core')
    whole = ship.finish(ship.ship(have, legs=False, words=False)); dark = ship.finish(ship.ship((), legs=False, words=False))    # nobody may read the whole motto yet
    def base():
        s = Stage(); s.area('meadow', **NIGHT); r = np.random.default_rng(3)
        for _ in range(110): x, y = int(r.uniform(0, 640)), int(r.uniform(0, 130)); s.a[y:y + 2, x:x + 2] = hx('dce8ff') * r.uniform(.5, 1)
        return s
    s = base(); yy, xx = np.mgrid[0:480, 0:640].astype(np.float32); t = np.clip((yy - 128) / 166, 0, 1)
    cone = (np.clip(1 - np.abs(xx - 320) / (60 + 196 * t), 0, 1) ** .6) * (yy > 128) * (yy < 300) * (.32 - .18 * t); s.a = np.minimum(s.a + cone[..., None] * hx('ffd890').astype(np.float32), 1)
    s.sprite(whole, 150, 162, 312, 146, 1, tint=np.array([.72, .74, .92])); s.glow(320, 132, 260, 60, 'ffd890', .5); s.glow(178, 100, 110, 110, '54b8f4', .5)
    light_ring(s, 320, 290, 500, 72)
    i, ox, oy = champion('wind', 3); s.sprite(i, ox, oy, 185, 290, shadow=.3, tint=np.array([.95, .88, .86])); i, ox, oy = masked('lower', 2); s.sprite(i, ox, oy, 455, 290, shadow=.3, tint=np.array([.95, .88, .86]))
    s.vignette(); s.save(f'{OUT}/05-auftakt-fall-400.png')
    s = base(); s.sprite(dark, 150, 162, 312, 146, 1, tint=np.array([.42, .44, .64])); light_ring(s, 320, 290, 500, 72, .55, cut=13)
    for k in range(13):                                             # thirteen strokes, thirteen parts, each as far from the next
        u = (k - 6) / 6; x0, y0, x1, y1 = 318 + 60 * u, 84, 320 + 292 * u, 152 + 62 * u * u; bright = .45 + .55 * k / 12
        for q in np.linspace(.3, 1, 90):
            x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q ** 1.7; w = 2 if q < .8 else 4
            if 0 <= y < 474 and 0 <= x < 636: X, Y = int(x) // 2 * 2, int(y) // 2 * 2; s.a[Y:Y + w, X:X + w] = np.minimum(s.a[Y:Y + w, X:X + w] + hx('ffd078') * ((q - .3) / .7) ** 2 * bright, 1)
        s.glow(x, y, 46, 46, 'ffc060', .9 * bright)
    i, ox, oy = champion('idle', 1); s.sprite(i, ox, oy, 185, 290, shadow=.3, tint=np.array([.72, .70, .84])); i, ox, oy = masked('lower', 3); s.sprite(i, ox, oy, 455, 290, shadow=.3, tint=np.array([.72, .70, .84]))
    s.vignette(); s.save(f'{OUT}/06-auftakt-dreizehn-schlaege.png')


PLACES = (('hatch', 'meadow', 'locust', 'Hatch', 'unlocked from inside', {}), ('hearth', 'cinder', 'mother', 'Hearth', 'two bowls, both used', {}), ('scanner', 'jungle', 'mantis', 'Scanner', 'a second trail', {}),
          ('bunks', 'graveyard', 'lich', 'Bunks', 'who slept in the other one?', {}), ('engine', 'tower', 'keeper', 'Engine', 'thirteen even strokes', {}), ('core', 'neon', 'mainframe', 'Core', 'someone carried it here', {}))


def teile():
    pw, ph = 420, 320; big = Stage(pw * 3 + 24, ph * 2 + 20); big.a[:] = hx('181122')
    for n, (part, place, boss, name, hint, kw) in enumerate(PLACES):
        s = Stage(); s.area(place, **kw)
        if os.path.exists(f'{ASSETS}/{place}_lava.png'): s.layer(place + '_lava', 226, 260, add=True, alpha=.8)
        i, ox, oy = figure(boss, 'idle'); s.sprite(i, ox, oy, 446, 284, tint=np.array([.74, .72, .80]), shadow=.35)
        img = ship.finish(ship.PARTS[part]()); s.glow(236, 230, 300, 240, 'ffd890', .22); s.sprite(img, img.shape[1] // 2, img.shape[0] - 8, 240, 296, shadow=.4)
        s.vignette(); a = s.a[14:14 + ph, 124:124 + pw].copy(); q = Stage(pw, ph); q.a[:] = a
        q.a[ph - 46:] *= .42; q.text(name, 14, ph - 38, 'ffc868'); q.text(hint, 14, ph - 18)
        x, y = 6 + (n % 3) * (pw + 6), 6 + (n // 3) * (ph + 8); big.a[y:y + ph, x:x + pw] = q.a
    big.save(f'{OUT}/07-sechs-teile.png')


def aufnahme():
    s = Stage(); s.area('neon'); s.layer('neon_lava', 226, 260, add=True, alpha=.9)
    i, ox, oy = masked('carry'); s.sprite(i, ox, oy, 330, 290, shadow=.4)
    img = ship.finish(ship.core()); im = Image.fromarray(img); im = im.resize((im.width // 2, im.height // 2), Image.NEAREST); s.glow(292, 226, 220, 220, 'ff5cb8', .5); s.sprite(np.asarray(im), im.width // 2, im.height - 4, 292, 262)
    i, ox, oy = masked('carry'); hand = i.copy(); hand[:AY - 32] = 0; hand[AY - 18:] = 0; hand[:, AX - 9:] = 0; s.sprite(hand, ox, oy, 330, 290)
    r = np.random.default_rng(1)
    for _ in range(260): x, y = int(r.uniform(0, 636)) // 2 * 2, int(r.uniform(0, 440)); s.a[y:y + int(r.uniform(8, 26)), x:x + 2] = np.minimum(s.a[y:y + 1, x:x + 2] * 1 + .22, 1)
    g = s.a @ np.array([.35, .5, .15], np.float32); s.a = (g[..., None] * hx('8cffd8') * .62 + s.a * .42).astype(np.float32); s.a[::4] *= .80; s.a[1::4] *= .80      # what Mainframe sees
    s.a[204:206] = np.minimum(s.a[204:206] + .25, 1); s.vignette()
    for sx, x in ((1, 26), (-1, 612)):
        for sy, y in ((1, 26), (-1, 452)): s.a[y:y + 2, min(x, x + 34 * sx):max(x, x + 34 * sx)] = hx('dcfff0'); s.a[min(y, y + 34 * sy):max(y, y + 34 * sy), x:x + 2] = hx('dcfff0')
    s.a[44:54, 44:54] = hx('ff4060'); s.text('Rec', 62, 42, 'dcfff0'); s.text('Cam 09  23:59', 44, 424, 'dcfff0'); s.save(f'{OUT}/08-aufnahme-mainframe.png')


def abflug():
    s = Stage(); s.area('meadow', **DAWN)
    c = ship.ship(('engine', 'scanner', 'core'), legs=False, turn=5); img = ship.finish(c); s.glow(150, 150, 330, 190, '54b8f4', .55); s.sprite(img, 150, 162, 318, 178, 1)
    i, ox, oy = figure('locust', 'idle'); im = Image.fromarray(i); im = im.resize((im.width // 2, im.height // 2), Image.BOX); b = np.asarray(im).copy(); b[..., 3] = np.where(b[..., 3] > 110, 255, 0); s.sprite(b, ox // 2, oy // 2, 372, 146, 1, flip=True)
    s.glow(30, 172, 150, 60, 'a4ecff', .5)
    for name, anim, x, y, fl in (('mother', 'idle', 90, 292, True), ('mantis', 'idle', 214, 284, True), ('lich', 'idle', 318, 294, True), ('keeper', 'idle', 432, 288, False), ('mainframe', 'idle', 556, 292, False)): i, ox, oy = figure(name, anim); s.sprite(i, ox, oy, x, y, 1, fl, shadow=.4)
    for x, y, n in ((24, 306, 0), (142, 308, 2), (166, 300, 1)): i, ox, oy = figure('wick', 'idle', n); s.sprite(i, ox, oy, x, y, 1, True, shadow=.4)
    grass(s, [(16, 326), (90, 330), (260, 326), (380, 332), (500, 326), (604, 330)], DAWN['land']); s.layer('meadow_near', 300, 180); s.vignette(); s.save(f'{OUT}/09-abflug.png')


def mahnung():
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); s.a[:] = ramp(yy / 480, [(0, '3c6cb0'), (.6, '9cc8dc'), (1, 'f4e4c0')]); n = noise(480, 640, 120, 5, 4); s.a = s.a * (1 - np.clip((n - .5) * 5, 0, .8)[..., None]) + np.clip((n - .5) * 5, 0, .8)[..., None]
    def panel(x0, y0, x1, y1, col, cut=0, v=.0):
        a = np.minimum(np.minimum(xx - x0, x1 - 1 - xx), np.minimum(yy - y0, y1 - 1 - yy)); e = np.minimum(xx - x0, x1 - 1 - xx) + np.minimum(yy - y0, y1 - 1 - yy); m = (a >= 0) & (e >= cut); base = hx(col) * (1 + v + .10 * ((xx - x0) / (x1 - x0) - .5) + .05 * (noise(480, 640, 40, 3, int(x0) + 7) - .5))[..., None]
        s.a[m] = np.clip(base, 0, 1)[m]; hi = m & ((x1 - 1 - xx < 4) | (yy - y0 < 4)); lo = m & ((xx - x0 < 4) | (y1 - 1 - yy < 4)); s.a[lo] *= .72; s.a[hi] = np.minimum(s.a[hi] * 1.16, 1); return m
    panel(60, -10, 660, 500, '8c98b0'); panel(60, 40, 660, 62, 'd05848')
    for x in (108, 520): panel(x, -10, x + 4, 500, '50547a')
    panel(180, 78, 476, 500, 'c88c40', 26); panel(196, 94, 460, 500, 'a4b0c4', 20); m = panel(258, 112, 398, 228, '50547a', 16); g = (xx >= 268) & (xx < 388) & (yy >= 122) & (yy < 218); s.a[g] = (hx('f0b468') * (1 - .25 * (yy - 122) / 96)[..., None])[g]
    keep = s.a.copy(); i, ox, oy = champion('idle', 1); s.sprite(i, ox, oy, 318, 338, 4); s.a = np.where(g[..., None], s.a, keep); shine = g & (np.abs(xx + yy - 480) < 9); s.a[shine] = np.minimum(s.a[shine] + .22, 1)
    for x in (206, 446):
        for y in (150, 300, 450): panel(x, y, x + 8, y + 8, '6a7294')
    s.a[258:452, 238:430] *= .70; s.a[250:444, 230:422] = hx('f8f0dc'); s.a[440:444, 230:422] = hx('d0c4b0'); s.a[266:268, 246:406] = hx('58486c')
    s.text('Notice 1 of 3', 326, 280, '3a2a4c', 2, None, True); s.a[302:304, 246:406] = hx('58486c')
    for j, t in enumerate(('Case 400', 'remains open.', 'Please appear.')): s.text(t, 326, 318 + 20 * j, '3a2a4c', 2, None, True)
    d = np.hypot(xx - 384, yy - 408); st = (abs(d - 24) < 2) | (abs(d - 17) < 1.2); s.a[st] = hx('c83848'); s.text('400', 385, 405, 'c83848', 1, None, True)
    for j in range(2): s.a[396 + 14 * j:398 + 14 * j, 246:344 - 20 * j] = hx('a898a0')
    s.a[244:262, 314:338] = hx('e8dca0'); s.vignette(); s.save(f'{OUT}/10-mahnung-an-der-luke.png')


ALL = ('figur', 'finale', 'schiff', 'auftakt', 'teile', 'aufnahme', 'abflug', 'mahnung')


def one(n): globals()[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if not os.path.exists(ROOF): import subprocess; subprocess.run([sys.executable, os.path.join(HERE, 'roof.py'), ROOF], check=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, sys.argv[2:] or ALL))
