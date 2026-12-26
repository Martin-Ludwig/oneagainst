"""Concept drawings of the eleventh act (SPOILER for Martin): python3 art/concept/laugh.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import her, hero_, line_up
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/laugh'
BACK = 'e8e4d4'


def of(name, an='idle', i=1, **kw):
    m = __import__(name); return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY


def drift(s, x=322, y=128):
    """The laugh while it is still a cloud. It belongs to the sky: pale, without a line around it, and small."""
    im, ox, oy = of('oldlaugh', 'cloud', 1); q = im.astype(np.float32) / 255; a = q[..., 3] > .5; l = q[..., :3] @ np.array([.3, .59, .11], np.float32); e = a & (l < .42); col = q[..., :3] * .45 + hx('f0e4fc') * .55; m = gf((a & ~e).astype(np.float32), 1.2)[..., None]; near_ = gf(col * (a & ~e)[..., None], (1.2, 1.2, 0)) / (m + 1e-3); col[e] = (near_ * .86)[e]
    out = np.dstack([col, a * .80]).astype(np.float32); ys, xs = np.nonzero(a); s.paint(out[ys.min():ys.max() + 1, xs.min():xs.max() + 1], int(x - np.ptp(xs) / 2), int(y - np.ptp(ys) / 2))


def fight(place, foe, hard=False, near=True, cloud=False, names=()):
    import story
    s = story.place(place, rays=.3)
    if cloud: drift(s)
    if hard and place == 'hats': s.layer('hats_drift', 0, 160)
    for q, x, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, 456, 290)): s.sprite(*q, x, y, 2, shadow=.30)
    if hard and place == 'serious': s.layer('serious_drift', 268, 212)
    if near: s.layer(place + '_near', 330, 200, tint=np.ones(3, np.float32))
    for t, x in zip(names, (185, 455)): s.text(t, x, 40, 'ffd08a' if x > 300 else 'fff4dc', 3, middle=True)
    s.vignette(); return s


def area(name, rows):
    a = [fight(*q[:2], **(q[2] if len(q) > 2 else {})).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def fair(): area('serious-fair', [('serious', of('squib', 'calm')), ('serious', of('custardpie', 'glad', 2), dict(hard=True)), ('serious', of('straightman'))])
def lanes(): two = ('Backhand', 'Old Joke'); area('echo', [('hats', of('oldjoke', 'calm'), dict(cloud=True, names=two)), ('hats', of('squib', 'sour'), dict(hard=True, names=('Backhand', 'Pop'))), ('hats', of('oldlaugh', 'glad'), dict(names=('Backhand', 'Old Punchline')))])


def shown():
    """A fight with everything that the game writes over it, and the face of the mood beside the HP."""
    import mood
    a = []; rows = [('serious', of('squib', 'calm'), 'calm', '105', 'Jab'), ('serious', of('squib', 'half'), 'half', '101', 'Jab'), ('serious', of('squib', 'glad', 2), 'glad', '52', 'Kick'), ('serious', of('squib', 'sour'), 'sour', '38', 'Jab')]
    for place, foe, m, hp, move in rows:
        s = fight(place, foe, near=False); yy, xx = np.mgrid[0:240, 0:320] * 2.; d = np.hypot(xx - 455, yy - 205); an = (np.degrees(np.arctan2(xx - 455, 205 - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0
        s.a[up(np.abs(d - 88) < 5.6)] = hx('181122'); s.a[up((np.abs(d - 88) < 3) & (an < .6))] = hx('ffa437'); s.a[up((np.abs(d - 88) < 1.2) & (an >= .6))] = hx('8c84a0'); s.a[336:] *= .25; s.text(move, 455, 40, 'ffd08a', 3, middle=True); s.text('98', 185, 314, middle=True)
        for x, w in ((135, .9), (405, int(hp) / 105)): s.a[302:308, x:x + 100] = hx('4a3a4e'); s.a[302:308, x:x + int(100 * w)] = hx('78d488')
        s.text(hp, 455, 314, middle=True); im = mood.face(m).astype(np.float32) / 255; s.paint(np.kron(im, np.ones((2, 2, 1), np.float32)), 350, 288); [s.a.__setitem__((slice(338, 438), slice(x, x + 100)), hx('2c2440')) for x in (20, 156, 384, 526)]; a.append(s.a)
    s = Stage(1280, 960); s.a = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)], 0); s.save(f'{OUT}/ort-launen.png', 1)


def moods():
    """The faces in their real size, larger, and without colour. Below them everybody who is new, in all three moods."""
    import mood
    s = Stage(1600, 420); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); s.a[:, 1200:] = hx('d8d0c0'); g = lambda q: np.dstack([np.repeat((q[..., :3] @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1), q[..., 3:]])
    for i, (m, t) in enumerate((('calm', 'calm'), ('half', 'one more hit'), ('glad', 'cheerful'), ('sour', 'annoyed'))):
        im = mood.face(m).astype(np.float32) / 255; big = lambda q, k: np.kron(q, np.ones((k, k, 1), np.float32)); s.paint(big(im, 8), 40 + 290 * i, 40); s.text(t, 136 + 290 * i, 246, 'f0dcc8', 2, None, True); s.paint(im, 60 + 290 * i, 300); s.paint(big(im, 2), 110 + 290 * i, 288); s.paint(g(im), 60 + 290 * i, 360); s.paint(big(g(im), 2), 110 + 290 * i, 348); s.paint(im, 1240 + 80 * i, 60); s.paint(big(im, 2), 1230 + 80 * i, 110); q = im.copy(); q[..., :3] = .1; s.paint(big(q, 2), 1230 + 80 * i, 200)
    s.text('on light ground', 1400, 246, '302848', 2, None, True); s.save('/tmp/laugh-a.png', 1)
    k = lambda n: [(t, of(n, m, 2)) for m, t in (('calm', 'calm'), ('half', 'one more hit'), ('glad', 'cheerful'), ('sour', 'annoyed'))]; line_up('/tmp/laugh-b.png', [k(n) for n in ('squib', 'custardpie', 'oldjoke', 'oldlaugh')], back=BACK, k=3, width=1600)
    a, b = Image.open('/tmp/laugh-a.png'), Image.open('/tmp/laugh-b.png'); c = Image.new('RGB', (1600, a.height + b.height)); c.paste(a, (0, 0)); c.paste(b, (0, a.height)); c.save(f'{OUT}/launen.png'); print('launen.png')


def straight(): line_up(f'{OUT}/straight-man.png', [[('Riva', her()), ('Tau', hero_()), ('the old penguin', of('penguin')), ('stands', of('straightman')), ('Dry Line', of('straightman', 'slash', 0)), ('takes a breath', of('straightman', 'raise', 3)), ('Deep Bow', of('straightman', 'final', 1))],
    [('asks', of('straightman', 'ask', 1)), ('waits', of('straightman', 'wait', 1)), ('falters', of('straightman', 'stall', 1)), ('tips', of('straightman', 'fallen', 0)), ('has fallen', of('straightman', 'fallen', 3)), ('tells it alone', of('straightman', 'tell', 0))]], back=BACK, width=1900)


def old(): line_up(f'{OUT}/old-laugh.png', [[('Tau', hero_()), ('calm', of('oldlaugh', 'calm')), ('cheerful', of('oldlaugh', 'glad')), ('annoyed', of('oldlaugh', 'sour')), ('laughs in the wrong place', of('oldlaugh', 'fake'))], [('Ha', of('oldlaugh', 'cast', 0)), ('before Old Punchline', of('oldlaugh', 'raise', 3)), ('Old Punchline', of('oldlaugh', 'final', 1)), ('done', of('oldlaugh', 'down', 3)), ('as a cloud', of('oldlaugh', 'cloud'))]], back=BACK, width=1900)


def squibs(): line_up(f'{OUT}/squib.png', [[('calm', of('squib', 'calm')), ('wind', of('squib', 'wind', 3)), ('Jab', of('squib', 'slash', 0)), ('Kick', of('squib', 'stab', 0)), ('hurt', of('squib', 'hurt', 0)), ('done', of('squib', 'down', 3))], [('at last', of('squib', 'lit', 1)), ('goes off', of('squib', 'bang', 0)), ('and off', of('squib', 'bang', 1)), ('Was that me?', of('squib', 'bang', 2))]], back=BACK, k=3, width=1700)


def foes():
    A = [('stands', 'calm', 1), ('wind', 'wind', 3), ('blow', 'slash', 0), ('other hand', 'stab', 0), ('raise', 'raise', 3), ('hurt', 'hurt', 0), ('done', 'down', 3)]
    line_up(f'{OUT}/gegner.png', [[(f'Custard Pie {t}' if i == 0 else t, of('custardpie', a, j)) for i, (t, a, j) in enumerate(A)], [('Highest Pie', of('custardpie', 'calm', big=1.)), ('Oldest Joke', of('oldjoke', 'calm', big=1.)), ('shield', of('oldjoke', 'calm', 2, roll=1.))], [(f'Old Joke {t}' if i == 0 else t, of('oldjoke', a, j)) for i, (t, a, j) in enumerate(A)]], back=BACK, width=2100)


def people():
    """Who else speaks: the Clown at the counter, and the one with the second half of the joke."""
    c, g, m = (lambda *a, **k: of('clown', *a, **k)), (lambda *a, **k: of('giggles', *a, **k)), of('straightman')
    line_up(f'{OUT}/nebenfiguren.png', [[('Riva', her()), ('Tau', hero_()), ('Clown', c()), ('please, but quietly', c('show', 0)), ('laughs', c('laugh', 1))], [('Straight Man', m), ('Giggles', g()), ('knows how it ends', g('answer', 0)), ('laughs', g('laugh', 1)), ('on the ball', g('ball', 0))]], back=BACK, width=1700)


def shapes(): line_up(f'{OUT}/silhouetten.png', [[('the old penguin', of('penguin')), ('Straight Man', of('straightman')), ('Old Laugh', of('oldlaugh')), ('Squib', of('squib')), ('Custard Pie', of('custardpie')), ('Old Joke', of('oldjoke'))], [(t, of(n, m, 2)) for n in ('squib', 'custardpie') for m, t in (('calm', 'calm'), ('glad', 'cheerful'), ('sour', 'annoyed'))]], back=BACK, black=True, width=1900)


def poster(k=1.):
    """The last evening before the case: he stands on the left, and beside him there is only a line where somebody was cut out. Who has met her knows the outline."""
    from scipy.ndimage import binary_dilation, binary_erosion
    s = Stage(300, 420); yy, xx = np.mgrid[0:420, 0:300].astype(float); a = np.degrees(np.arctan2(yy - 250, xx - 150)); s.a[:] = np.where(((a // 12) % 2 == 0)[..., None], hx('f4d484'), hx('ecc46c')); n = np.kron(np.random.default_rng(3).random((210, 150)), np.ones((2, 2))); s.a *= (.96 + .05 * n)[..., None]
    s.a[(xx < 14) | (xx > 285) | (yy < 14) | (yy > 405)] = hx('24505c'); s.a[((xx < 18) | (xx > 281) | (yy < 18) | (yy > 401)) & ~((xx < 14) | (xx > 285) | (yy < 14) | (yy > 405))] = hx('fff4d8'); s.a[304:308, 18:282] = hx('24505c'); s.a = s.a.astype(np.float32)
    im, ox, oy = of('straightman', 'idle', 1); s.sprite(im, ox, oy, 96, 304, 2, True)
    im, ox, oy = of('giggles', 'ball', 1); m = np.zeros((420, 300), bool); p = np.kron(im[..., 3] > 0, np.ones((2, 2))) > 0; x, y = 210 - 2 * ox, 304 - 2 * oy; h, w = p.shape; Y0, X0 = max(y, 0), max(x, 0); q = p[Y0 - y:420 - y, X0 - x:300 - x]; m[Y0:Y0 + q.shape[0], X0:X0 + q.shape[1]] = q; m[302:] = False
    m = binary_dilation(m)
    ring = m & ~binary_erosion(m, iterations=2); s.a[m] = hx('fff8e4'); g = np.degrees(np.arctan2(yy - 230, xx - 210)); s.a[ring & (np.floor((xx + yy) / 5) % 2 == 0)] = hx('5c4c60')
    s.text('The Straight Man', 150, 30, '24264a', 2, None, True); s.text('and', 150, 54, '5c4c60', 2, None, True); s.a[62:64, 196:270] = hx('5c4c60'); s.text('Last show', 150, 320, '24264a', 3, None, True); s.text('one joke, both halves', 150, 354, '24505c', 2, None, True); s.text('laughing allowed', 150, 378, '24505c', 2, None, True)
    for x, y, r in ((262, 26, 5), (36, 390, 5)): s.a[np.hypot(xx - x, yy - y) < r] = hx('8c94b0')
    for u in np.arange(0, 60, 2): s.a[int(404 - u):, int(240 + u):int(242 + u)] = s.a[int(404 - u):, int(240 + u):int(242 + u)] * .0 + (hx('3c3454'))                                        # one corner has come off
    return np.dstack([s.a, np.ones((420, 300))]).astype(np.float32)


def gem_(name, raw=False):
    """Both stones as the smith has them: 24 pixels. The Rose Quartz blushes, the Jasper has a face."""
    import gear
    from gear import ramp
    gear.MATS |= {'rose quartz': (ramp('6c3c5c', 'b87494', 'f0b0c0', 'ffdce0', 'ffffff'), .7), 'jasper': (ramp('381c18', '703820', 'ac6830', 'dca45c', 'f8dca0'), .4)}; im = (gear.raw if raw else gear.cut)(name).copy()
    if name == 'rose quartz' and not raw: [im.__setitem__((y, x), (240, 124, 148, 255)) for x, y in ((6, 13), (7, 13), (6, 14), (7, 14), (8, 14), (16, 13), (17, 13), (15, 14), (16, 14), (17, 14))]
    if name == 'jasper' and not raw:
        for y, t in ((6, 'f8dca0'), (17, '703820'), (18, '4c2418')): [im.__setitem__((y + (x // 5) % 2, x), (*[int(t[i:i + 2], 16) for i in (0, 2, 4)], 255)) for x in range(5, 19) if im[y + (x // 5) % 2, x, 3]]
        [im.__setitem__((y, x), (56, 28, 24, 255)) for x, y in ((9, 9), (9, 10), (14, 9), (14, 10), (9, 14), (10, 14), (11, 14), (12, 14), (13, 14), (14, 13))]
    return im


def small():
    """What one finds, and what comes home."""
    import tin
    from PIL import Image, ImageDraw, ImageFont
    s = Stage(1500, 1010); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True)
    for i, (n, t) in enumerate((('fair', 'the tin of The Serious Fair'), ('jokes', 'the tin of The Echo of a Laugh'))): lid = tin.lid(n).astype(np.float32) / 255; s.paint(np.kron(lid, np.ones((2, 2, 1), np.float32)), 20 + 610 * i, 20); cap(t, 320 + 610 * i, 290)
    p = poster(); s.paint(np.kron(p, np.ones((1, 1, 1), np.float32)), 60, 350); cap('the poster in his tent', 210, 790)
    for i, (n, t) in enumerate((('rose quartz', 'Rose Quartz blushes'), ('jasper', 'Jasper has a face'))):
        x, y = 470 + 380 * i, 370; a, b = (gem_(n, r).astype(np.float32) / 255 for r in (False, True)); s.paint(np.kron(a, np.ones((8, 8, 1), np.float32)), x, y); s.paint(np.kron(a, np.ones((2, 2, 1), np.float32)), x + 214, y + 24); s.paint(a, x + 280, y + 36); s.paint(np.kron(b, np.ones((2, 2, 1), np.float32)), x + 214, y + 100); cap(t, x + 96, y + 212)
    s.a[630:810, 470:1090] = hx('f0e4cc'); s.a[630:634, 470:1090] = hx('a89478'); f = ImageFont.truetype(f'{HERE}/../fonts/eb-garamond-bold.ttf', 26)      # the logbook in the font of the game
    for x, w, c in ((14, 'Case 351, one laugh.', '4c3460'), (14, 'Returned, slightly used.', '8c5c50')): im = Image.new('L', (400, 44)); ImageDraw.Draw(im).text((2, 2), w, 255, f); m = np.kron(np.asarray(im) > 110, np.ones((2, 2))) > 0; y = 636 + 82 * (w[0] == 'R'); m = m[:, :590]; s.a[y:y + 88, 470 + 2 * x:470 + 2 * x + m.shape[1]][m] = hx(c)
    cap('the logbook', 780, 822); s.a = s.a[:850].astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


def clothes():
    """A piece of the circus tent on the tail of the coat. All older patches stay where they are."""
    import hero; H = hero.frames() | hero.stills(); t = lambda f, an, i, **k: (f((H[an][i] if not isinstance(H[an], dict) else H[an]) | k)[0], hero.OX, hero.H - hero.OY)
    line_up(f'{OUT}/kleidung.png', [[('before', t(hero.draw_picnic, 'idle', 1)), ('circus tent', t(hero.draw_tent, 'idle', 1)), ('in a run', t(hero.draw_tent, 'slash', 1)), ('at rest', t(hero.draw_tent, 'rest', 1, sheathed=True, bare=True)), ('sits', t(hero.draw_tent, 'sit', 1))]], k=4, back='a8b8d0', width=1900)


def world():
    """The map before and afterwards, with the big wheel in it, and the planet on the star chart."""
    import chart, map_guffaw as m
    a = []
    for glad in (False, True):
        q = m.paint(True, glad); w = m.wheel(-40 if glad else 0); x, y = m.AXLE[0] - 14, m.AXLE[1] - 14; k = w[..., 3] > 0; q[y:y + 28, x:x + 28][k] = w[..., :3][k] / 255; a.append(np.kron(q, np.ones((2, 2, 1))))
    s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)
    t = Stage(800, 300); t.a[:] = hx('14142c'); t.a = t.a.astype(np.float32)
    for i, (n, x) in enumerate((('rounds', 140), ('guffaw', 400))): p = chart.PLANETS[n](); t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, x, 146, 3); t.text(('The Rounds', 'Guffaw')[i], x, 268, 'f0dcc8', 2, None, True)
    p = chart.veil(*chart.VEILS['small']); t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, 650, 146, 3); t.text('before the first flight', 650, 268, 'f0dcc8', 2, None, True); t.save(f'{OUT}/planet.png', 2)


JOBS = dict(small=small, clothes=clothes, world=world, people=people, fair=fair, lanes=lanes, shown=shown, moods=moods, straight=straight, old=old, squibs=squibs, foes=foes, shapes=shapes)
SCENES = ('giggle', 'straight', 'escapes', 'hatcloud', 'tent', 'waits', 'bang', 'everybody', 'firstrow', 'door', 'cork')


def scene(n):
    import story_guffaw; getattr(story_guffaw, n)().save(f'{OUT}/szene-{n}.png', 2)


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
