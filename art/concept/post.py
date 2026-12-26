"""Concept drawings of the thirteenth act (SPOILER for Martin): python3 art/concept/post.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import her, hero_, line_up
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/post'
BACK = 'dce0ec'


def of(name, an='idle', i=1, **kw):
    m = __import__(name); return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY


def line(name, rows, **kw): line_up(f'{OUT}/{name}.png', rows, back=BACK, **kw)
def mail(): line('night-mail', [[(t, of('nightmail', *q)) for t, *q in r] for r in ((('Slow', 'slow', 1), ('Fast', 'fast', 2), ('Before the curve', 'brake', 2)), (('Curve', 'curve', 1), ('Off the rails', 'off', 1), ('Handcar', 'final', 1)))])

def string(): line('the-string', [[(t, of('thestring', *q)) for t, *q in r] for r in ((('Both wait', 'idle', 1), ('Quick End draws back', 'quick', 1), ('Flick', 'slash', 0), ('Slow End draws back', 'slow', 1), ('Whip', 'final', 1)), (('Quick End empty', 'slow_alone', 1), ('Slow End empty', 'quick_alone', 1), ('Beaten', 'down', 1), ('Undone', 'loose', 1)))], width=1600)

def foes(): line('gegner', [[('Paper Plane', of('paperplane')), ('Strikes', of('paperplane', 'slash', 0)), ('Hit', of('paperplane', 'hurt', 0)), ('Longest Flight', of('paperplane', big=1.))], [('Glue Bug', of('gluebug')), ('Holds on', of('gluebug', 'hold', 0)), ('Strikes', of('gluebug', 'slash', 0)), ('Stickiest Bug', of('gluebug', big=1.))],
    [('Fragile', of('fragile')), ('Behind its lid', of('fragile', 'guard', 1)), ('Hit', of('fragile', 'hurt', 0)), ('Most Fragile', of('fragile', big=1.))]], width=1400)



def shapes():
    """Black outlines: who is new, and who stands beside them."""
    B = lambda q: (np.where(q[0][..., 3:] > 0, 255, 0).astype(np.uint8) * np.ones(4, np.uint8), *q[1:])
    line('silhouetten', [[(t, B(of(*q))) for t, *q in r] for r in ((('Paper Plane', 'paperplane'), ('Glue Bug', 'gluebug'), ('Fragile', 'fragile'), ('Letterbox', 'letterbox'), ('Ticket Man', 'ticketman'), ('Paper Stack', 'paperstack'), ('Understudy', 'understudy')),
        (('Night Mail', 'nightmail'), ('Fast', 'nightmail', 'fast', 2), ('Curve', 'nightmail', 'curve', 1), ('Off the rails', 'nightmail', 'off', 1), ('Glimmer', 'glimmer')),
        (('Both wait', 'thestring'), ('Quick End draws back', 'thestring', 'quick'), ('Slow End draws back', 'thestring', 'slow'), ('Quick End empty', 'thestring', 'slow_alone'), ('Slow End empty', 'thestring', 'quick_alone')))], black=True, width=1500)


# ---------------------------------------------------------------- signs in the fight

def ringed(s, x, y, hp, share=.6, col='ffa437', r=88):
    yy, xx = np.mgrid[0:240, 0:320] * 2.; d = np.hypot(xx - x, yy - y); an = (np.degrees(np.arctan2(xx - x, y - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0
    s.a[up(np.abs(d - r) < 5.6)] = hx('181122'); s.a[up((np.abs(d - r) < 3) & (an < share))] = hx(col); s.a[up((np.abs(d - r) < 1.2) & (an >= share))] = hx('8c84a0')


def bar(s, x, y, w, share, col='78d488', h=6, rim=True):
    x, y, w = int(x), int(y), int(w)
    if rim: s.a[y - 2:y + h + 2, x - 2:x + w + 2] = hx('181122')
    s.a[y:y + h, x:x + w] = hx('4a3a4e'); s.a[y:y + h, x:x + int(w * share) // 2 * 2] = hx(col)


def track(state, bend=False, lit=False):
    """One piece of rail with its sleepers, 26 by 22 pixels. state: done, now or next. The fifth is bent, and its rim is torn."""
    a = np.zeros((22, 26, 4), np.uint8); col = dict(done=('5c6480', '3c3450'), now=('ffffff', 'ffc850'), next=('a8b0c8', '6c5c70'))[state]; yy, xx = np.mgrid[0:22, 0:26].astype(float); ink = np.zeros((22, 26), bool)
    if bend: r = np.hypot(xx - 1, yy - 27); an = np.degrees(np.arctan2(27 - yy, xx - 1)); rails = (np.abs(r - 22.5) < 1.1) | (np.abs(r - 13.5) < 1.1); ties = (r > 10.6) & (r < 25.6) & (np.abs((an - 10) % 17 - 8) < 2.6) & (an > 4) & (yy < 21) & (xx > 0)
    else: rails = (np.abs(yy - 6.5) < 1.1) | (np.abs(yy - 15.5) < 1.1); rails &= (xx > 1) & (xx < 24); ties = (yy > 3) & (yy < 19) & (np.abs((xx - 1) % 8 - 4) < 1.6) & (xx > 1) & (xx < 24)
    rails &= (xx > 0) & (xx < 25) & (yy < 21); m = rails | ties; e = m.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): e |= np.roll(m, (dy, dx), (0, 1))
    a[e] = (24, 17, 34, 255); a[ties] = (*(hx(col[1]) * 255).astype(int), 255); a[rails] = (*(hx(col[0]) * 255).astype(int), 255)
    if state == 'now': a[~e & (np.hypot(xx - 12.5, yy - 11) < 13)] = (255, 220, 120, 60)
    return a


def rails(s, x, y, now, k=2):
    """Five pieces, one for each move: what is behind it is dark, the one it is on shines."""
    for i in range(5): im = track('done' if i < now else 'now' if i == now else 'next', i == 4).astype(np.float32) / 255; s.paint(np.kron(im, np.ones((k, k, 1), np.float32)), int(x + (i - 2.5) * 26 * k * .98), y)


def cord(s, x0, x1, y, k=1.):
    """The string between the two bars, with a knot in the middle."""
    for x in range(int(x0), int(x1), 2): t = (x - x0) / (x1 - x0); q = 2 * int((y + 6 * k * np.sin(t * np.pi)) // 2); s.a[q - 2:q + 6, x:x + 2] = hx('181122'); s.a[q:q + 4, x:x + 2] = hx('f8ecc8' if (x // 4) % 3 else 'b49c78')
    m = int((x0 + x1) / 2); q = int(y + 6 * k); s.a[q - 6:q + 10, m - 8:m + 8] = hx('181122'); s.a[q - 4:q + 8, m - 6:m + 6] = hx('e4d4a8'); s.a[q:q + 2, m - 6:m + 6] = hx('a48c64'); s.a[q - 4:q + 8, m - 1:m + 1] = hx('a48c64')


TUFT = ['w w w w ', ' w w w w', '  wwww  ', '  wwww  ', '   ww   ', '   ww   ', '   w    ']
KNOT = ['   ww   ', '  wwww  ', ' wwwwww ', 'ww ww ww', ' wwwwww ', 'ww ww ww', ' wwwwww ', '  wwww  ']
SLACK = ['        ', '        ', '        ', ' www    ', 'w   w  w', '     ww ']


def tiny(s, rows, x, y, col, k=2):
    """One color, one letter each, with a dark rim."""
    for c, d in (('181122', 1), (col, 0)):
        for j, row in enumerate(rows):
            for i, q in enumerate(row):
                if q == 'w': s.a[y + (j - d) * k:y + (j + 1 + d) * k, x + (i - d) * k:x + (i + 1 + d) * k] = hx(c)


def two_bars(s, x, y, a, b, who):
    """a, b: how much is left at each end. who: 0 the quick one draws back, 1 the slow one, None neither. Whom the next blow hits is bright and stands higher."""
    for i, (v, w, sign) in enumerate(((a, 74, TUFT), (b, 74, KNOT))):
        on = who == i; X = x - 96 if i == 0 else x + 22; Y = y - (6 if on else 0); bar(s, X, Y, w, v, ('9cf0a4' if on else '4c7c64') if v else '4a3a4e', 10 if on else 6)
        if on: s.a[Y - 4:Y - 2, X - 4:X + w + 4] = s.a[Y + 12:Y + 14, X - 4:X + w + 4] = hx('ffffff'); s.a[Y - 4:Y + 14, X - 4:X - 2] = s.a[Y - 4:Y + 14, X + w + 2:X + w + 4] = hx('ffffff')
        tiny(s, sign if v else SLACK, X + w // 2 - 8, Y + (20 if on else 14), 'ffffff' if on else '9088a0')
    cord(s, x - 22, x + 22, y)


def hasty(s, q, x, y, on=True):
    """Strokes behind somebody who has Haste. They lie still in one line each and only their length changes."""
    if on:
        for X, Y, l in ((-52, 26, 30), (-60, 52, 42), (-54, 78, 26), (-46, 104, 34)):
            for i in range(0, l, 2): s.a[y - Y:y - Y + 4, x + X - i:x + X - i + 2] = s.a[y - Y:y - Y + 4, x + X - i:x + X - i + 2] * (.1 + .9 * i / l) + hx('ffe07a') * (.9 - .9 * i / l)
    s.a = s.a.astype(np.float32); s.sprite(*q, x, y, 2, shadow=.3)


def signs(who):
    import skillstatus; return np.asarray(skillstatus.status(who)).astype(np.float32) / 255


def scene(place):
    import story; s = story.place(place, rays=.3); s.a = s.a.astype(np.float32); return s


def fight():
    """Four moments: the third move and the curve, then either end of the string."""
    a = []
    for i, (foe, title) in enumerate(((of('nightmail', 'fast', 2), 'Express'), (of('nightmail', 'curve', 1), 'Curve'), (of('thestring', 'quick', 1), 'Flick'), (of('thestring', 'slow', 1), 'Whip'))):
        s = scene('hall' if i < 2 else 'wait')
        hasty(s, her(), 112, 282, i in (0, 3)); s.sprite(*hero_(), 194, 290, 2, shadow=.3); s.sprite(*foe, 456, 290, 2, shadow=.3); ringed(s, 455, 200, 1, .55 if i % 2 else .8, 'ffa437' if i % 2 == 0 else 'ff7a50', 100); s.a[336:] *= .25; s.text(title, 455, 32, 'ffd08a', 3, middle=True)
        bar(s, 135, 304, 100, .8); s.text('98', 185, 318, middle=True)
        if i in (0, 3): im = signs('haste'); s.paint(np.kron(im, np.ones((2, 2, 1), np.float32)), 60, 292)
        if i == 2: im = signs('slow'); s.paint(np.kron(im, np.ones((2, 2, 1), np.float32)), 60, 292)
        if i < 2: bar(s, 405, 304, 100, .7 - .3 * i); s.text(str((217, 124)[i]), 455, 316, middle=True); rails(s, 455, 334, (2, 4)[i])
        else: two_bars(s, 455, 306, (.5, .5)[i - 2], (.4, .3)[i - 2], i - 2)
        for x in (20, 156, 384, 526): s.a[384:470, x:x + 94] = hx('2c2440')
        a.append(s.a)
    g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(1280, 1920); s.a = np.concatenate([np.concatenate([a[i], g(a[i])], 1) for i in range(4)], 0).astype(np.float32); s.save(f'{OUT}/anzeigen-kampf.png', 1)


def dials():
    """The same signs alone and large, in color and in grey."""
    s = Stage(1280, 900); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True)
    for i, now in enumerate((0, 2, 4)): rails(s, 220 + 420 * i, 40, now, 3); cap(('first move', 'third move', 'the curve')[i], 220 + 420 * i, 120)
    for i, (a, b, w) in enumerate(((1, 1, 0), (.8, .4, 1), (.6, 0, 0))): two_bars(s, 220 + 420 * i, 200, a, b, w)
    for i, k in enumerate(('haste', 'slow')): im = signs(k); [s.paint(np.kron(im, np.ones((q, q, 1), np.float32)), x + 640 * i, 280) for q, x in ((8, 120), (4, 300), (2, 390), (1, 450))]; cap(('Haste', 'Slow')[i], 280 + 640 * i, 410)
    s.a[450:900] = np.repeat((s.a[:450] @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s.a = s.a.astype(np.float32); s.save(f'{OUT}/anzeigen.png', 1)



def place_(place, foe, title):
    s = scene(place); [s.sprite(*q, x, y, 2, shadow=.3) for q, x, y in ((her(), 112, 282), (hero_(), 194, 290), (foe, 456, 290))]; s.text(title, 455, 32, 'ffd08a', 3, middle=True); s.vignette(); return s.a


def places(name, rows):
    a = [place_(*q) for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0).astype(np.float32); s.save(f'{OUT}/{name}.png', 1)


def hall(): places('ort-sorting-hall', (('hall', of('nightmail'), 'Express'), ('hall', of('gluebug'), 'Brush'), ('slide', of('paperplane'), 'Dive')))
def wait(): places('ort-waiting-room', (('wait', of('thestring', 'quick'), 'Flick'), ('wait', of('fragile'), 'Careful'), ('queue', of('understudy'), 'Stage Fright')))


def world():
    """The map with the queue and after the parcel was opened, and the planet between two that are known."""
    import chart, map_post as m
    a = []
    for shared in (False, True):
        q = m.paint(True, shared); w = m.vane(30 if shared else -20); x, y = m.AXLE[0] - 14, m.AXLE[1] - 14; k = w[..., 3] > 0; q[y:y + 28, x:x + 28][k] = w[..., :3][k] / 255; a.append(np.kron(q, np.ones((2, 2, 1))))
    s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)
    t = Stage(800, 300); t.a[:] = hx('14142c'); t.a = t.a.astype(np.float32)
    for n, x, name in (('rounds', 140, 'The Rounds'), ('post', 400, 'The Post Office'), ('guffaw', 660, 'Guffaw')): p = chart.PLANETS[n](); t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, x, 146, 3); t.text(name, x, 268, 'f0dcc8', 2, None, True)
    t.save(f'{OUT}/planet.png', 2)


def clothes():
    """Brown paper with a knot. His coat and her vest are full, so it went around Riva's machine arm."""
    import partner; H = partner.frames() | partner.stills(); t = lambda f, an, i, **k: (f((H[an] if isinstance(H[an], dict) else H[an][i]) | k)[0], partner.OX, partner.H - partner.OY)
    line_up(f'{OUT}/kleidung.png', [[('before', t(partner.draw_hills, 'idle', 1)), ('brown paper', t(partner.draw_parcel, 'idle', 1)), ('in a run', t(partner.draw_parcel, 'slash', 1)), ('at rest', t(partner.draw_parcel, 'rest', 1, tool=False)), ('sits', t(partner.draw_parcel, 'sit', 1))]], k=4, back='a8b8d0', width=1900)


def gems_():
    """Malachite with the rings of a tree, and jade that many hands have polished: no edge on it is sharp."""
    import gear
    from gear import ramp
    gear.MATS |= {'malachite': (ramp('0c3c34', '146450', '2c9c74', '70d0a0', 'd8fce4'), .5), 'jade': (ramp('34604c', '5c9474', '88bc90', 'b4dcac', 'e8fcdc'), .30)}; out = []
    for g in ('malachite', 'jade'):
        for im in (gear.cut(g).copy(), gear.raw(g).copy()):
            yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]; m = (im[..., 3] > 0) & (im[..., :3].sum(-1) > 150)
            if g == 'malachite': r = np.hypot(xx - 14.5, (yy - 15) * 1.15); q = m & (np.floor(r * .72) % 2 == 0); im[q, :3] = (im[q, :3] * .45 + np.array([10, 60, 52]) * .55).astype(np.uint8)
            else: a = im[..., :3].astype(float); b = sum(np.roll(a, d, x) for d in (-1, 1) for x in (0, 1)) / 4; im[m, :3] = (a * .4 + b * .6)[m].astype(np.uint8)
            out.append(im.astype(np.float32) / 255)
    return out


def small():
    """What one finds, and what the logbook says."""
    import scene_post as sp, tin
    from PIL import Image, ImageDraw, ImageFont
    from clock import drum
    from raster import Canvas, hexc, slab
    s = Stage(1380, 900); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); big_ = lambda im, x, y, k: s.paint(np.kron(im, np.ones((k, k, 1), np.float32)), x, y)
    for n, x, t in (('post', 20, 'the tin of the Sorting Hall'), ('waiting', 660, 'the tin of the Waiting Room')): big_(tin.lid(n).astype(np.float32) / 255, x, 20, 2); cap(t, x + 300, 300)
    for i, (n, (a, b)) in enumerate(zip(('Malachite', 'Jade'), (gems_()[:2], gems_()[2:]))): x = 40 + 330 * i; big_(a, x, 340, 8); big_(b, x + 200, 340, 3); big_(a, x + 200, 430, 2); big_(a, x + 262, 440, 1); cap(n, x + 100, 550)
    c = Canvas(110, 60, 55, 30, yaw=0, pitch=10); c.tube([(-30 + 9 * np.cos(a), 9 * np.sin(a), 0) for a in np.linspace(0, 6.3, 25)], [2.4], 'post'); c.tube([(-21, 0, 0), (26, 0, 0)], [2.2], 'post'); [c.hull((x, -6, 0), slab(2, h, 1.6, .3), 'post') for x, h in ((24, 5), (17, 3.6))]; c.hull((-19, 0, 0), drum(1.6, 3.6, 14, 3.6), 'iron', R=np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1.]]))
    P = [(-37, -5, 2), (-42, -14, 3), (-34, -19, 3)]; c.tube(P, [.8], 'white'); c.hull((-30, -20, 3), slab(7, 4.6, .6, .2), 'cream'); [c.mark((-34.4 + x, -20, 4), hexc('4c3460'), 3) for x in np.arange(0, 9, .5) if int(x) % 3 != 2]
    big_(c.finish(sp.low.SEA, front=1)[0].astype(np.float32) / 255, 690, 330, 5); cap('Small key', 980, 610)
    q = np.zeros((66, 50, 4), np.float32); r = np.random.default_rng(3); q[2:64, 3:47] = (*hx('fff6dc'), 1); q[2:64, 3:5, :3] = hx('e0c89c'); q[60:64, 3:47, :3] = hx('e8d4a8')
    for x in range(3, 47): q[64 - r.integers(0, 2):, x] = 0; q[:2 + (x // 2) % 2, x] = 0                                                          # torn off above and below
    for i, d in enumerate('400'):
        for j, v in enumerate(sp.DIGITS[d]): v == '1' and q.__setitem__((slice(20 + 4 * (j // 3), 24 + 4 * (j // 3)), slice(8 + 13 * i + 3 * (j % 3), 11 + 13 * i + 3 * (j % 3)), slice(0, 3)), hx('34406c'))
    q[10:12, 14:36, :3] = q[48:50, 10:40, :3] = q[53:55, 16:34, :3] = hx('b8a48c'); big_(q, 90, 590, 4); cap('No. 400', 190, 870)
    s.a[670:852, 400:1340] = hx('f0e4cc'); s.a[670:674, 400:1340] = hx('a89478'); f = ImageFont.truetype(f'{HERE}/../fonts/eb-garamond-bold.ttf', 26)
    for i, (t, col) in enumerate((('No case, one apology.', '4c3460'), ('Delivered to everybody.', '8c5c50'))): p = Image.new('L', (460, 44)); ImageDraw.Draw(p).text((2, 2), t, 255, f); m = np.kron(np.asarray(p) > 110, np.ones((2, 2))) > 0; y = 676 + 82 * i; s.a[y:y + 88, 420:420 + m.shape[1]][m] = hx(col)
    cap('the logbook', 870, 866); s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


JOBS = dict(clothes=clothes, small=small, world=world, hall=hall, wait=wait, mail=mail, string=string, foes=foes, shapes=shapes, fight=fight, dials=dials)
SCENES = ('shelf', 'hands', 'snailhouse', 'slide', 'five', 'three', 'full', 'closer', 'undone', 'note', 'silent', 'again', 'wall_', 'three_parcels', 'door')


def picture_(n):
    import story_post; getattr(story_post, n)().save(f'{OUT}/szene-{n.strip("_")}.png', 2)


def run(n): picture_(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
