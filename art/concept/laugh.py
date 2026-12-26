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


def fight(place, foe, hard=False, near=True, cloud=False):
    import story
    s = story.place(place, rays=.3)
    if cloud: im, ox, oy = of('oldlaugh', 'cloud', 1); s.sprite(im, ox, oy, 330, 200, 2, tint=hx('f4ecff'), alpha=.94)
    if hard and place == 'hats': s.layer('hats_drift', 0, 160)
    for q, x, y in ((her(), 118, 282), (hero_(), 200, 290), (foe, 456, 290)): s.sprite(*q, x, y, 2, shadow=.30)
    if hard and place == 'serious': s.layer('serious_drift', 268, 212)
    if near: s.layer(place + '_near', 330, 200, tint=np.ones(3, np.float32))
    s.vignette(); return s


def area(name, rows):
    a = [fight(*q[:2], **(q[2] if len(q) > 2 else {})).a for q in rows]; g = lambda q: np.repeat((q @ np.array([.3, .59, .11], np.float32))[..., None], 3, -1); s = Stage(640 * len(a), 960); s.a = np.concatenate([np.concatenate(a, 1), np.concatenate([g(q) for q in a], 1)], 0); s.save(f'{OUT}/ort-{name}.png', 1)


def fair(): area('serious-fair', [('serious', of('squib', 'calm')), ('serious', of('custardpie', 'glad', 2), dict(hard=True)), ('serious', of('straightman'))])
def lanes(): area('echo', [('hats', of('oldjoke', 'calm'), dict(cloud=True)), ('hats', of('squib', 'sour'), dict(hard=True)), ('hats', of('oldlaugh', 'glad'))])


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
    line_up(f'{OUT}/gegner.png', [[(f'Custard Pie {t}' if i == 0 else t, of('custardpie', a, j)) for i, (t, a, j) in enumerate(A)], [('Highest Pie', of('custardpie', 'calm', big=1.)), ('Oldest Joke', of('oldjoke', 'calm', big=1.)), ('shield', of('oldjoke', 'guard', 2))], [(f'Old Joke {t}' if i == 0 else t, of('oldjoke', a, j)) for i, (t, a, j) in enumerate(A)]], back=BACK, width=2100)


def shapes(): line_up(f'{OUT}/silhouetten.png', [[('the old penguin', of('penguin')), ('Straight Man', of('straightman')), ('Old Laugh', of('oldlaugh')), ('Squib', of('squib')), ('Custard Pie', of('custardpie')), ('Old Joke', of('oldjoke'))], [(t, of(n, m, 2)) for n in ('squib', 'custardpie') for m, t in (('calm', 'calm'), ('glad', 'cheerful'), ('sour', 'annoyed'))]], back=BACK, black=True, width=1900)


JOBS = dict(fair=fair, lanes=lanes, shown=shown, moods=moods, straight=straight, old=old, squibs=squibs, foes=foes, shapes=shapes)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); names = sys.argv[2:] or list(JOBS)
    with ProcessPoolExecutor(3) as ex: [j.result() for j in [ex.submit(JOBS[n]) for n in names]]
