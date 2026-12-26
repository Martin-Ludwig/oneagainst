"""Concept drawings of the twelfth act (SPOILER for Martin): python3 art/concept/view.py <folder> [picture ...]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import her, hero_, line_up
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/view'
BACK = 'd8e4e8'
TILT, SWING = 4., 15.                                       # degrees: the room, and how far its lamp and its frames hang out of line with the wall
HANG = dict(parlour=(('lamp', 320, -6), ('hills', 256, 74), ('tea', 590, 56)), back=(('bulb', 320, -6),), ridge=())


def of(name, an='idle', i=1, **kw):
    m = __import__(name); return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY


GLASS = ['kkkkkkkkkkkkkk    ', 'kwwwwwwwwwwwwk    ', 'kg..........gkkkk ', 'kg..........gk  kk', 'kg..........gk   k', 'kg..........gk   k', ' kg........gk   kk', ' kg........gkkkkk ', '  kg......gk      ', '   kggggggk       ', ' kkkkkkkkkkkkkk   ', ' kmmmmmmmmmmmmk   ', '  kkkkkkkkkkkk    ']


def cup(n):
    """A cup of glass, 24 by 22 pixels, so that one sees from the side how high the tea stands. n: 0 empty, 3 up to the rim."""
    col = dict(k='241c38', w='ffffff', g='b8e4dc', m='58a8a0', t='a0602c', T='d8944c', s='f4f0f8'); a = np.zeros((22, 24, 4), np.uint8); put = lambda y, x, k: a.__setitem__((y, x), (*(hx(col[k]) * 255).astype(int), 255)); level = (99, 7, 4, 1)[n]
    for y, row in enumerate(GLASS):
        for x, k in enumerate(row):
            if k == ' ': continue
            if k in '.wg' and y >= level and 0 < x < 13 and y < 9: k = 'T' if y == level or x == 3 else 't'
            elif k == '.': k = 'g' if x != 3 else 'w'
            put(y + 8, x + 2, k)
    if n == 3: [put(7, x, 'T') for x in range(5, 14)]; [put(y, 1, 't') for y in (10, 11, 14)]                              # it stands higher than the rim, and the first drop is out
    if n: [put(y, x, 's') for y, x in ((1, 7), (2, 8), (3, 8), (4, 7), (2, 12), (3, 11), (4, 11), (5, 12))[:8 if n > 1 else 4]]
    return a


def tilted(a, deg, x0=320, y0=290):
    """Turns a picture by moving whole columns and rows, so that every pixel stays a pixel. deg > 0: the left side goes down."""
    if not deg: return a
    t = np.tan(np.radians(deg)); h, w = a.shape[:2]; k = 2; out = a.copy()
    for x in range(0, w, k): out[:, x:x + k] = np.roll(out[:, x:x + k], int(round((x0 - x) * t / k)) * k, 0)
    for y in range(0, h, k): out[y:y + k] = np.roll(out[y:y + k], int(round((y - y0) * t / k)) * k, 1)
    return out


def room(place, lean=0, hang=None):
    """lean: 1 forward, that is towards the heroes, -1 backward, 0 straight."""
    import story, scene_house as sh
    big = Stage(760, 560); keep = story.Stage; story.Stage = lambda *a: Shifted(big); story.place(place, rays=.3); story.Stage = keep; a = tilted(big.a, TILT * lean, 380, 330); s = Stage(); s.a = a[40:520, 60:700].copy()
    t = np.radians(TILT * lean); swing = SWING * lean
    for kind, x, y in HANG[place] if hang is None else hang:                                      # the nail goes with the wall, what hangs on it does not
        X, Y = 320 + (x - 320) * np.cos(t) + (y - 290) * np.sin(t), 290 - (x - 320) * np.sin(t) + (y - 290) * np.cos(t); im, ox, oy = sh.lamp(swing, bare=kind == 'bulb') if kind in ('lamp', 'bulb') else sh.frame(kind, swing)
        if kind in ('lamp', 'bulb'): L = np.radians(swing); s.glow(X - 78 * np.sin(L), Y + 86, 300, 190, 'ffc870', .20)
        s.sprite(im, ox, oy, int(X) // 2 * 2, int(Y) // 2 * 2, 2)
    return s


class Shifted:
    """A stage with a rim, so that the tilted room has no empty corners."""
    def __init__(s, big): s.big = big; s.a = big.a
    def paint(s, img, x, y, **kw):
        if img.shape[1] >= 700: img = np.concatenate([img[:, 40:0:-1], img, img[:, -2:-42:-1]], 1); x -= 40
        if y >= 216: img = np.concatenate([img, img[-2:-42:-1]], 0)
        if y <= -10 and img.shape[0] < 330: img = np.concatenate([img[12:0:-1], img], 0); y -= 12
        s.big.paint(img, x + 60, y + 40, **kw)
    def layer(s, name, y, h, **kw): im = Image.open(f'{ASSETS}/{name}.png').convert('RGBA').resize((720, h), Image.BILINEAR); s.paint(np.asarray(im).astype(np.float32) / 255, -40, y, **kw)


def fight(place, foe, lean=0, names=(), near=False, x=456):
    s = room(place, lean)
    for q, X, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, x, 290)): s.sprite(*q, X, y, 2, shadow=.30)
    if near: s.layer(place + '_near', 330, 200, tint=np.ones(3, np.float32))
    for t, X in zip(names, (185, 455)): s.text(t, X, 40, 'ffd08a' if X > 300 else 'fff4dc', 3, middle=True)
    s.vignette(); return s


grey = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1)


def rooms():
    a = [fight('parlour', of('number44', n), l, ('Backhand', 'Front Door')).a for n, l in (('forward', 1), ('straight', 0), ('backward', -1))]; s = Stage(1920, 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([grey(q) for q in a], 1)], 0); s.save(f'{OUT}/raum-neigung.png', 1)


def cups():
    """The tea at the life bar of the boss: it rises with every hit, and at the rim the house falls."""
    a = []
    for n in range(4):
        s = fight('parlour', of('number44', 'forward' if n < 3 else 'edge'), 1); yy, xx = np.mgrid[0:240, 0:320] * 2.; d = np.hypot(xx - 455, yy - 205); an = (np.degrees(np.arctan2(xx - 455, 205 - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0; hp = (105, 96, 88, 80)[n]
        s.a[up(np.abs(d - 88) < 5.6)] = hx('181122'); s.a[up((np.abs(d - 88) < 3) & (an < .6))] = hx('ffa437'); s.a[up((np.abs(d - 88) < 1.2) & (an >= .6))] = hx('8c84a0'); s.a[336:] *= .25; s.text('Front Door', 455, 40, 'ffd08a', 3, middle=True); s.text('98', 185, 314, middle=True)
        for x, w in ((135, .9), (405, hp / 105)): s.a[302:308, x:x + 100] = hx('4a3a4e'); s.a[302:308, x:x + int(100 * w)] = hx('78d488')
        s.text(str(hp), 455, 314, middle=True); s.paint(np.kron(cup(n).astype(np.float32) / 255, np.ones((2, 2, 1), np.float32)), 346, 276); [s.a.__setitem__((slice(338, 438), slice(x, x + 100)), hx('2c2440')) for x in (20, 156, 384, 526)]; a.append(s.a)
    s = Stage(1280, 1130); s.a[:] = hx(BACK); s.a[:960] = np.concatenate([np.concatenate(a[:2], 1), np.concatenate(a[2:], 1)], 0)
    for n in range(4): q = np.kron(cup(n).astype(np.float32) / 255, np.ones((6, 6, 1), np.float32)); s.paint(q, 100 + 310 * n, 970)
    s.save(f'{OUT}/tasse.png', 1)


def line(name, rows, **kw): line_up(f'{OUT}/{name}.png', rows, back=BACK, **kw)
def house(): line('number44', [[(t, of('number44', *q)) for t, *q in r] for r in ((('Straight', 'straight', 1), ('Forward', 'forward', 1), ('Backward', 'backward', 1), ('On the edge', 'edge', 1)), (('Caught', 'caught', 1), ('Spilled', 'spilled', 1), ('Front Door', 'slash', 0), ('Loose Tile', 'final', 1)))])
def foes(): line('gegner', [[('Doormat', of('doormat')), ('It means it', of('doormat', 'hug', 1)), ('Hit', of('doormat', 'hurt', 0)), ('Most Welcome Mat', of('doormat', big=1.))], [('Sleepwalker', of('sleepwalker', 'idle', 2)), ('Strikes', of('sleepwalker', 'slash', 0)), ('Hit', of('sleepwalker', 'hurt', 0)), ('Deepest Sleeper', of('sleepwalker', big=1.))]])
def shapes():
    line('silhouetten', [[(t, (np.where(q[0][..., 3:] > 0, 255, 0).astype(np.uint8) * np.ones(4, np.uint8), *q[1:])) for t, q in r] for r in [[('Doormat', of('doormat')), ('Sleepwalker', of('sleepwalker', 'idle', 2)), ('Phantom', of('phantom')), ('Cuckoo Bird', of('cuckoo'))], [(t, of('number44', a)) for t, a in (('Forward', 'forward'), ('Backward', 'backward'), ('On the edge', 'edge'), ('Straight', 'straight'))], [('Night Mayor', of('nightmayor')), ('Old Oven', of('oven')), ('Caught', of('number44', 'caught')), ('Spilled', of('number44', 'spilled'))]]], black=True)


JOBS = dict(rooms=rooms, cups=cups, house=house, foes=foes, shapes=shapes)
SCENES = ()


def scene(n):
    import story_view; getattr(story_view, n)().save(f'{OUT}/szene-{n}.png', 2)


def run(n): scene(n) if n in SCENES else JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(run, sys.argv[2:] or [*JOBS, *SCENES]))
