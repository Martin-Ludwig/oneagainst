"""Concept drawings of the tenth act (SPOILER for Martin): python3 art/concept/hill.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import noise
from scipy.ndimage import gaussian_filter as gf
from stage import *
from august import her, hero_, line_up
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/hill'
BACK = 'e8dce0'


def of(name, an='idle', i=1, F=None, **kw):
    m = __import__(name); return m.draw((F or m.frames())[an][i] | kw)[0], m.OX, m.H - m.OY


def king():
    k = lambda *a, **q: of('kingant', *a, **q)
    line_up(f'{OUT}/king-ant.png', [[('Riva', her()), ('Tau', hero_()), ('King Ant', k()), ('biscuit', k('biscuit')), ('jar', k('jar')), ('basket', k('basket'))],
        [('picks a crumb', k('wind', 3)), ('starts to lift', k('raise', 1)), ('stopped early', k('under_biscuit', 1)), ('stopped later', k('under_jar', 1)), ('stopped late', k('under_basket', 1)), ('is done', k('down', 1))]], back=BACK, width=1900)


FOES = [('Crumb Guard', 'crumbguard', {}), ('Heaviest Crumb', 'crumbguard', dict(big=1.)), ('Sugar Porter', 'sugarporter', {})]


def moves(): line_up(f'{OUT}/bewegungen.png', [[(f'{t} {a}', of(n, a, i, **kw)) for a, i in (('idle', 3), ('wind', 3), ('slash', 0), ('raise', 3), ('final', 1), ('hurt', 0), ('down', 3))] for t, n, kw in FOES], back=BACK, width=2300)


def fight(foe, hard=False, near=True):
    """A fight on the cloth, or in the tall grass at its edge."""
    import story
    keep = story.Stage.layer
    if hard: story.Stage.layer = lambda s, name, *a, **k: keep(s, 'hill_tall_ground' if name == 'hill_ground' else name, *a, **k)
    s = story.place('hill', rays=.3); story.Stage.layer = keep
    for q, x, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, 456, 290)): s.sprite(*q, x, y, 2, shadow=.30)
    if hard: s.layer('hill_drift', 232, 120)
    if near: s.layer('hill_near', 330, 200, tint=np.ones(3, np.float32))
    s.vignette(); return s


def area(name, rows):
    a = [fight(*q).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def hill(): area('huegel', [(of('crumbguard'),), (of('sugarporter'), True), (of('sugarporter'),), (of('crumbguard', 'guard', 2, big=1.),)])


def shapes(): k = lambda a: of('kingant', a); line_up(f'{OUT}/silhouetten.png', [[('biscuit', k('biscuit')), ('jar', k('jar')), ('basket', k('basket')), ('under the basket', of('kingant', 'under_basket', 1)), ('Crumb Guard', of('crumbguard')), ('Sugar Porter', of('sugarporter'))]], back=BACK, black=True, width=1900)
def loads(): area('lasten', [(of('kingant', a, i),) for a, i in (('biscuit', 1), ('jar', 1), ('basket', 1), ('under_basket', 1))])


def shown():
    """With what the game writes over a fight: the ring that fills while he lifts, with a mark where the load changes, the name of the move and both lives."""
    a = []
    for n, (an, t) in enumerate((('biscuit', .2), ('jar', .5), ('basket', .85))):
        s = fight(of('kingant', an), near=False); yy, xx = np.mgrid[0:240, 0:320] * 2.; d = np.hypot(xx - 455, yy - 205); an_ = (np.degrees(np.arctan2(xx - 455, 205 - yy)) + 360) % 360 / 360; up = lambda m: np.kron(m, np.ones((2, 2))) > 0
        s.a[up((np.abs(d - 88) < 5.6))] = hx('181122'); s.a[up((np.abs(d - 88) < 3) & (an_ < t))] = hx('ffa437'); m = up((np.abs(d - 88) < 1.2) & (an_ >= t)); s.a[m] = hx('8c84a0')
        for q in (1 / 3, 2 / 3): x, y = 455 + 88 * np.sin(q * 6.283), 205 - 88 * np.cos(q * 6.283); s.a[up(np.abs(xx - x) + np.abs(yy - y) < 11)] = hx('181122'); s.a[up(np.abs(xx - x) + np.abs(yy - y) < 8)] = hx('ffffff')
        s.a[336:] *= .25; s.text('Lift', 455, 40, 'ffd08a', 3, middle=True); s.text('91', 455, 314, middle=True); s.text('98', 185, 314, middle=True); [s.a.__setitem__((slice(338, 438), slice(x, x + 100)), hx('2c2440')) for x in (20, 156, 384, 526)]; a.append(s.a)
    s = Stage(1920, 480); s.a = np.concatenate(a, 1); s.save(f'{OUT}/ort-anzeige.png', 1)


def old():
    import oldking; k = lambda d, **q: oldking.draw(d, **q)
    line_up(f'{OUT}/alter-koenig.png', [[('Riva', her()), ('Tau', hero_()), ('waits', k('wait')), ('stands up', k('rise')), ('stands', k('stand'))], [('that is me', k('heart')), ('takes the view', k('view')), ('folds the cloth', k('fold')), ('reads the label', k('bow')), ('a king, too', of('kingant'))]], back=BACK, width=1700)


def gnomes(): line_up(f'{OUT}/gnom.png', [[('walks', of('gnome', 'idle', 0)), ('nobody looks', of('gnome', 'slash', 0)), ('somebody looks', of('gnome', 'frozen', 0)), ('still?', of('gnome', 'frozen', 2))]], back=BACK, width=1300)


def clothes():
    """The new patch sits on the shoulder. All older ones stay where they are."""
    import hero; H = hero.frames() | hero.stills(); t = lambda f, an, i, **k: (f((H[an][i] if not isinstance(H[an], dict) else H[an]) | k)[0], hero.OX, hero.H - hero.OY)
    line_up(f'{OUT}/kleidung.png', [[('before', t(hero.draw_skies, 'idle', 1)), ('jam stain', t(hero.draw_picnic, 'idle', 1)), ('in a run', t(hero.draw_picnic, 'slash', 1)), ('at rest', t(hero.draw_picnic, 'rest', 1, sheathed=True, bare=True)), ('sits', t(hero.draw_picnic, 'sit', 1))]], k=4, back='a8b8d0', width=1900)


def crumb_(big=1.):
    """The material as an icon: 24 pixels, like the other stones of the smith."""
    from picnic import PICNIC, starcrumb
    from raster import Canvas
    c = Canvas(24, 24, 12, 12, yaw=20, pitch=12); starcrumb(c, (0, -.4, 0), 1.18); im = c.finish(PICNIC, front=1)[0]
    for x, y in ((4, 5), (20, 7), (18, 20)): im[y, x] = (255, 244, 176, 255); [im.__setitem__((y + b, x + a), (248, 208, 96, 255)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if im[y + b, x + a, 3] < 9]
    return im


def frame(s, x, y, w, h, stage=1):
    """The frame of the first stage: blue grey iron, bevelled, and one rivet on its upper edge. Every later stage may add another one."""
    x, y = int(x), int(y); tones = ['10141f', '2c3858', '4c6484', '7c9cb8', 'b4ccdc', 'e8f4f8']; r = lambda a, b, c, d, t: s.a.__setitem__((slice(y + b, y + d), slice(x + a, x + c)), hx(tones[t]))
    for a, t in ((0, 0), (2, 4), (4, 3), (8, 2), (10, 0)):
        for q in ((a, a, w - a, a + 2), (a, a, a + 2, h - a)): r(*q, t)
        for q in ((a, h - a - 2, w - a, h - a), (w - a - 2, a, w - a, h - a)): r(*q, {4: 2, 3: 2, 2: 1, 0: 0}[t])
    for a in (6,): [r(*q, 3) for q in ((a, a, w - a, a + 2), (a, a, a + 2, h - a))]; [r(*q, 1 if False else 2) for q in ((a, h - a - 2, w - a, h - a), (w - a - 2, a, w - a, h - a))]
    for cx, cy in ((2, 2), (w - 14, 2), (2, h - 14), (w - 14, h - 14)): r(cx - 2, cy - 2, cx + 14, cy + 14, 0); r(cx, cy, cx + 12, cy + 12, 3); r(cx, cy, cx + 12, cy + 2, 4); r(cx, cy, cx + 2, cy + 12, 4)
    for i in range(stage):
        cx, cy = x + w // 2 + 26 * i - 13 * (stage - 1), y + 6; yy, xx = np.mgrid[-14:14:2, -14:14:2] + 1; d = np.hypot(xx, yy); l = (-xx - yy) / 14
        for t, m in ((0, d < 14), (2, d < 11), (3, (d < 11) & (l > -.3)), (4, (d < 9) & (l > .3)), (5, (d < 7) & (l > .7))): k = np.kron(m, np.ones((2, 2))) > 0; s.a[cy - 14:cy + 14, cx - 14:cx + 14][k] = hx(tones[t])


def small():
    """What lies along the way, and what one brings home."""
    import tin, scene_picnic
    from picnic import PICNIC
    from raster import Canvas, rot
    s = Stage(1500, 1240); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True)
    lid = tin.lid('picnic').astype(np.float32) / 255; s.paint(np.kron(lid, np.ones((2, 2, 1), np.float32)), 30, 30); cap('the lid of the tin', 330, 296)
    old = picture('tin')[:126, :300]; s.paint(old, 690, 90); cap('the first tin, for comparison', 840, 236)
    c = Canvas(90, 70, 45, 14, yaw=24, pitch=30)                                                                              # the crown that one finds: something is written inside
    for i in range(8):
        a, b = .7854 * i, .7854 * (i + 1); m = (a + b) / 2; q = lambda t, r, y: (r * np.cos(t), y, r * np.sin(t)); c.poly([q(a, 24, 0), q(b, 24, 0), q(b, 26, 14), q(m, 28, 29), q(a, 26, 14)], 'crown', normal=(np.cos(m), .3, np.sin(m)) if np.sin(m) > -.2 else (-np.cos(m), .5, -np.sin(m)), new=True)
    for i in range(3):
        for t in np.arange(4.05, 5.5, .034): (int(t * 61 + i * 7) % 5) and c.mark((23.6 * np.cos(t), 11 - 3.6 * i, 23.6 * np.sin(t)), -2.6, 3)
    im = c.finish(PICNIC, front=1)[0]; s.sprite(im, 45, 56, 1230, 236, 4); cap('paper crown: one size fits all kings', 1230, 296)
    w, h, yaw, pitch, paint, _ = scene_picnic.sign(1); c = Canvas(110, 80, 55, 8, yaw=0, pitch=8); c.world = np.eye(3) * 2.4; c.stretched = True; paint(c); c.marks.clear(); im = c.finish(PICNIC, front=1)[0]; s.sprite(im, 55, 72, 250, 620, 5); s.text('Main Street', 250, 388, '4c3460', 4, None, True); s.text('please do not sneeze', 250, 428, '6c4c80', 2, None, True); cap('a tiny sign in the crumbs', 250, 646)
    antmap(s, 560, 340, 400, 280); cap('the ant map, from the second run on', 760, 646)
    # the material, and the first stage of the smith
    x0 = 1060; stone = picture('gear')[84:108, :72]; ic = crumb_().astype(np.float32) / 255
    s.paint(np.kron(ic, np.ones((8, 8, 1), np.float32)), x0, 360); s.paint(np.kron(ic, np.ones((2, 2, 1), np.float32)), x0 + 230, 380); s.paint(ic, x0 + 300, 392); s.paint(np.kron(stone, np.ones((2, 2, 1), np.float32)), x0 + 230, 450); cap('Star Crumb', x0 + 96, 568); cap('at 48 and 24 px', x0 + 290, 568)
    piece = np.kron(picture('gear')[:84, :78], np.ones((2, 2, 1), np.float32)); bag = np.kron(picture('gear')[:84, 240:318], np.ones((2, 2, 1), np.float32))
    for i, (p, st, t) in enumerate(((piece, 0, 'Basic: no frame'), (piece, 1, 'Common: a frame and one rivet'), (bag, 1, 'the same on the armor'))):
        x, y = 110 + 330 * i, 730; s.a[y:y + 200, x:x + 190] = hx('241c38'); s.paint(p, x + 17, y + 18); st and frame(s, x, y, 190, 200, st); cap(t, x + 95, 950)
    for i, t in enumerate((.15, .5, 1.)):                                                                                       # the blow of the hammer: the frame grows from the rivet around the piece
        x, y = 1090 + 134 * i, 770; f = Stage(190, 200); f.a[:] = hx('241c38'); f.a = f.a.astype(np.float32); f.paint(piece, 17, 18); g = Stage(230, 240); g.a[20:220, 20:210] = f.a; g.a = g.a.astype(np.float32); frame(g, 20, 20, 190, 200, 1); g.a = g.a[20:220, 20:210]; Y, X = np.mgrid[0:200, 0:190]; run = np.where(Y < 14, np.abs(X - 95), 95 + np.minimum(Y, 200) + np.where(Y > 186, 95 - np.abs(X - 95), 0)); edge = (X < 14) | (X > 175) | (Y < 14) | (Y > 185); m = edge & (run < 400 * t); f.a[m] = g.a[m]; hot = edge & (np.abs(run - 400 * t) < 12) & (t < 1); f.a[hot] = hx('ffe8a0'); q = f.a[::2, ::2][:100, :95]; s.a[y:y + 100, x:x + 95] = q
    cap('it grows out of the rivet', 1270, 950)
    from PIL import Image, ImageDraw, ImageFont
    s.a[1000:1200, 110:1390] = hx('f0e4cc'); s.a[1000:1004, 110:1390] = hx('a89478'); f = ImageFont.truetype(f'{HERE}/../fonts/eb-garamond-bold.ttf', 26)      # the logbook in the font of the game
    for i, (t, note) in enumerate((('King, name to follow.', 'for years'), ('King, name To Follow.', 'and now'))):
        for x, w, c in ((85, t, '4c3460'), (460, note, 'a08c78')): im = Image.new('L', (400, 44)); ImageDraw.Draw(im).text((2, 2), w, 255, f); m = np.kron(np.asarray(im) > 110, np.ones((2, 2))) > 0; y = 1010 + 86 * i; s.a[y:y + 88, 2 * x:2 * x + 800][m[:, :1500 - 2 * x]] = hx(c)
    cap('the logbook: only letters grow', 750, 1212); s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


def antmap(s, x0, y0, w, h):
    """A map that ants have drawn: everything as large as it is important to them, and a new lake where somebody has stepped into the jam."""
    yy, xx = np.mgrid[0:h // 2, 0:w // 2].astype(float); n = noise(h // 2, w // 2, 30, 3, 4); a = hx('ecd8b0') * (.90 + .18 * n)[..., None]; e = np.minimum.reduce([xx, w / 2 - xx, yy, h / 2 - yy]) + 5 * (noise(h // 2, w // 2, 6, 2, 5) - .5); ink, soft_ = hx('6c4c40'), hx('b48c68')
    a[(xx // 20 + yy // 20) % 2 == 0] *= np.array([1.02, .955, .95])
    for pts in ([(8, 96), (50, 84), (96, 92), (140, 74), (194, 82)], [(96, 92), (92, 60), (100, 24)], [(96, 92), (104, 118), (98, 136)]):
        P = np.array([(np.interp(t, range(len(pts)), [p[0] for p in pts]), np.interp(t, range(len(pts)), [p[1] for p in pts])) for t in np.linspace(0, len(pts) - 1, 120)]); d = np.min([np.hypot(xx - q[0], yy - q[1]) for q in P], 0); a[(d < 3.6)] = ink; a[d < 2.6] = hx('fcf0d0'); m = (d < .8) & ((xx + yy) % 7 < 4); a[m] = soft_
    boot = ((xx > 138) & (xx < 156) & (yy > 98) & (yy < 126)) | ((xx > 138) & (xx < 180) & (yy > 114 + ((xx - 150) / 40).clip(0) ** 2 * 6) & (yy < 128)); heel = (xx > 150) & (xx < 156) & (yy > 125); boot &= ~heel; rim = gf(boot.astype(float), 1.3); a[rim > .16] = ink; a[rim > .5] = hx('8c5cac'); a[(rim > .8) & (np.sin(yy * 1.3 + np.sin(xx / 5)) > .6)] = hx('b48cd0')                                   # the lake
    def house(x, y, r): d = np.hypot(xx - x, (yy - y) * 1.1); a[(d < r + 1) & (yy < y + r * .7)] = ink; a[(d < r) & (yy < y + r * .7 - 1)] = hx('d8a868'); a[(np.abs(xx - x) < 1.4) & (yy > y - 1) & (yy < y + r * .7 - 1)] = ink
    for x, y, r in ((30, 66, 6), (54, 64, 5), (26, 112, 6), (62, 108, 7), (140, 56, 6), (166, 62, 5), (120, 34, 5), (72, 32, 6)): house(x, y, r)
    m = (yy > 40 + np.abs(xx - 100) * .32 - 8) & (yy < 58) & (np.abs(xx - 100) < 18); a[m] = ink; m = (yy > 42 + np.abs(xx - 100) * .32 - 8) & (yy < 57) & (np.abs(xx - 100) < 17); a[m] = hx('fccc4c'); [a.__setitem__(np.hypot(xx - x, yy - y) < r, ink) for x, y, r in ((92, 50, 2), (107, 46, 1.6), (112, 53, 1.4))]
    a[e < 1.6] = hx('a08060'); q = np.kron(a, np.ones((2, 2, 1))).astype(np.float32); keep = np.kron(e > .3, np.ones((2, 2))) > 0; s.a[y0:y0 + h, x0:x0 + w][keep] = q[keep]
    s.text('New lake', x0 + 312, y0 + 176, '643088', 2, None, True); s.text('Main Street', x0 + 64, y0 + 190, '6c4c40', 1, None, True); s.text('Town hall', x0 + 200, y0 + 118, '6c4c40', 1, None, True)


def world():
    """Checkered Hill on the map of The Rounds: shut, open, and with both kings on it."""
    import map_rounds
    a = [np.kron(map_rounds.paint(oven=True, echo=True, picnic=i), np.ones((2, 2, 1)))[:392, :640] for i in range(3)]; s = Stage(1920, 392); s.a = np.concatenate(a, 1); z = [np.kron(q[20:120, 270:430], np.ones((4, 4, 1))) for q in a]; t = Stage(1920, 792); t.a = np.concatenate([s.a, np.concatenate(z, 1)[:400]], 0); t.save(f'{OUT}/karte.png', 1)


JOBS = dict(shown=shown, clothes=clothes, small=small, world=world, old=old, gnomes=gnomes, king=king, moves=moves, shapes=shapes, hill=hill, loads=loads)
SCENES = ('wait', 'beside', 'tag', 'stain', 'town', 'kings', 'rises', 'halves', 'fold', 'gift')


def scene(n):
    import story_picnic; getattr(story_picnic, story_picnic.NAMES.get(n, n))().save(f'{OUT}/szene-{n}.png', 2)


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
