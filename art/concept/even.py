"""Concept drawings of the sixteenth act (SPOILER for Martin): python3 art/concept/even.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
import hero, partner
from shelf import grey
from yesterday import INK, bar, finish, ringed, tiny
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/evenfield'
BACK = '9cbcb4'


def of(name, an='idle', i=0, **kw): m = __import__(name); p = m.frames()[an]; return m.draw(p[min(i, len(p) - 1)] | kw)[0], m.OX, m.H - m.OY


def tau(an='idle', i=1, look='sail', **kw):
    p = dict(hero.stills(), **{k: v[min(i, len(v) - 1)] for k, v in hero.frames().items()})[an]; return getattr(hero, 'draw_' + look)(p | kw)[0], hero.OX, hero.H - hero.OY


def riva(an='idle', i=1, look='molted', **kw):
    p = dict(partner.stills(), **{k: v[min(i, len(v) - 1)] for k, v in partner.frames().items()})[an]; return getattr(partner, 'draw_' + look)(p | kw)[0], partner.OX, partner.H - partner.OY


def ships():
    """Both beside each other, on one lawn and in the sky."""
    import agreeable as A; A.beside(2).save(f'{OUT}/beide-schiffe.png')


def topiary():
    T = functools.partial(of, 'topiary')
    line_up(f'{OUT}/the-topiary.png', [[('peacock', T()), ('Fan, start', T('wind', 2)), ('Fan', T('slash')), ('hit', T('hurt'))], [('turns', T('turn', 0)), ('from the edge', T('turn', 2)), ('almost', T('turn', 4)), ('stuck: both', T('stuck'))],
        [('teapot', T('tea')), ('Pour, start', T('raise', 3)), ('Pour', T('final', 1)), ('hit', T('teahurt'))], [('Standing Ovation', T('ovation', 0)), ('claps', T('ovation', 1)), ('Standing Ovation', T('ovation', 2)), ('claps', T('ovation', 3))],
        [('beaten', T('down', 2)), ('better so', T('down', 3)), ('later', T('urchin'))]], k=3, back=BACK, width=2700)


def twins():
    T = functools.partial(of, 'twins')
    line_up(f'{OUT}/the-twins.png', [[('at rest', T()), ('Tug, start', T('wind', 2)), ('Tug', T('slash')), ('Long Sleeve, start', T('raise', 3)), ('Long Sleeve', T('final', 1))], [('sleeve around both', T('wrapped', 0)), ('it ladders', T('wrapped', 1)), ('almost gone', T('wrapped', 2)), ('below half', T('torn')), ('hit', T('hurt'))],
        [('Standing Ovation', T('ovation', 0)), ('claps', T('ovation', 1)), ('beaten', T('down', 2)), ('they laugh', T('down', 3)), ('later', T('two'))]], k=3, back=BACK, width=3500)


def speaker():
    T = functools.partial(of, 'speaker')
    line_up(f'{OUT}/madam-speaker.png', [[('at rest', T()), ('Little Bell, start', T('wind', 2)), ('Little Bell', T('slash')), ('Motion Carried, start', T('raise', 3)), ('Motion Carried', T('final', 1))], [('speechless with joy', T('joy', 0)), ('hit', T('hurt')), ('Standing Ovation', T('ovation', 0)), ('claps', T('ovation', 1)), ('beaten', T('down', 3))]], k=3, back=BACK, width=3100)


def nod():
    T = functools.partial(of, 'thenod')
    line_up(f'{OUT}/the-nod.png', [[('at rest', T('idle', 4)), ('nods', T('idle', 1)), ('Bob, start', T('wind', 2)), ('Bob', T('slash')), ('Agreement, start', T('raise', 3)), ('Full Agreement', T('final', 1))], [('nods fast', T('fast', 1)), ('nods fast', T('fast', 2)), ('crooked, once', T('crook1')), ('crooked, twice', T('crook2')), ('three times', T('crook3')), ('hit', T('hurt'))],
        [('Standing Ovation', T('ovation', 0)), ('claps', T('ovation', 1)), ('beaten', T('down', 2)), ('asleep', T('down', 3))]], k=3, back=BACK, width=3900)


FOES = (('Hedge Clipper', 'clipper', 'Evenest Clipper'), ('Turnip', 'turnip', 'Oldest Turnip'), ('Yes-Bird', 'yesbird', 'Politest Yes-Bird'), ('Doorbell', 'ringer', 'Loudest Doorbell'), ('Raised Hand', 'raisedhand', 'Highest Hand'))


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('Ovation', 'ovation', 0), ('claps', 'ovation', 1), ('beaten', 'down', 3))
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(lead, of(m, 'idle', 0, big=1.))] for n, m, lead in FOES], k=3, back=BACK, width=3900)


def old(name, an='idle', i=0):
    if name != 'hopper': return of(name, an, i)
    import hopper; k, q = hopper.frames('hopper')[an][i]; _, _, ox, oy = hopper.KINDS['hopper']['size']; im = hopper.draw((k, q))[0]; return im, ox, im.shape[0] - oy


OLD = (('Hopper', 'hopper'), ('Garden Gnome', 'gnome'), ('Mirror Monkey', 'monkey'), ('Paper Stack', 'paperstack'))


def known():
    """The four who come back clap as well."""
    line_up(f'{OUT}/alte-gegner-klatschen.png', [[q for n, m in OLD[j:j + 2] for q in ((n, old(m)), ('Ovation', old(m, 'ovation', 0)), ('claps', old(m, 'ovation', 1)))] for j in (0, 2)], k=3, back=BACK, width=2700)


def shapes():
    """Only the outlines: the new ones beside those who come back."""
    def black(q): im = np.array(q[0]); im[..., :3] = (24, 28, 52); return im, *q[1:]
    line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES], [(n, black(old(m))) for n, m in OLD], [('Topiary', black(of('topiary'))), ('Topiary', black(of('topiary', 'tea'))), ('The Twins', black(of('twins'))), ('Madam Speaker', black(of('speaker'))), ('The Nod', black(of('thenod', 'idle', 4)))]], k=3, back='c4dcd0', width=2700)


# ---------------------------------------------------------------- the signs of the fight

def hands(big=True, apart=0.):
    """Two hands that clap, with short strokes above. A picture of letters for tiny: w one hand, d the other one, o the line between, s the strokes. apart: how far they stand open."""
    w, h, k = (21, 17, 1.) if big else (15, 11, .62); a = np.full((h, w), ' '); m = (w - 1) / 2; yy, xx = np.mgrid[0:h, 0:w].astype(float); X, Y = (xx - m) / k, (h - 1 - yy) / k

    def one(sx):
        q = np.full((h, w), 99.); x = X * sx - apart; cap = lambda x0, y0, x1, y1, r: np.hypot(x - x0 - np.clip(((x - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (Y * 0 + y1 - y0) ** 2), 0, 1) * (x1 - x0), Y - y0 - np.clip(((x - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1) * (y1 - y0)) - r
        for c in ((5.6, 4.2, 3.4, 8.6, 2.5), (2.8, 8, 1.4, 12.6, 1.15), (4.8, 8, 4.4, 12.4, 1.1), (6.6, 7, 7.4, 10.6, 1.)): q = np.minimum(q, cap(*c))
        return q <= 0, cap(7.4, .6, 6.8, 1.6, 2.1) <= 0
    for sx, l, cuff in ((1, 'd', 'e'), (-1, 'w', 'c')): q, u = one(sx); a[u] = cuff; a[q] = l
    if apart < .5:
        for x, y in (((0, 15.4), (0, 14.6), (-4.4, 15.2), (-5, 15.8), (4.4, 15.2), (5, 15.8)) if big else ()): j, i = int(round(h - 1 - y * k)), int(round(m + x * k)); 0 <= j < h and (a.__setitem__((j, i), 's'))
    return [''.join(r) for r in a]


TONE = dict(w='fff8e0', d='f0c878', c='6cc0b0', e='a890d8', s='fffce8')


def clap(s, x, y, n, big=True, phase=0, k=2, shake=False):
    """n pairs of hands in a row, x is their middle. Every pair claps a little later than the one before, and three on a button shake."""
    step = 46 if big else 30; h = 17 if big else 11
    for i in range(n):
        rows = hands(big, (0., 1. if big else 1.613)[(i + phase) % 2]); dx = (2 if (i + phase) % 2 else -2) if shake else 0; X = int(x + (i - (n - 1) / 2) * step - len(rows[0]) * k / 2) // 2 * 2 + dx; Y = int(y - h * k / 2) // 2 * 2
        for dx_, dy in ((-k, 0), (k, 0), (0, -k), (0, k)): put(s, rows, X + dx_, Y + dy, k, True)
        put(s, rows, X, Y, k)


def put(s, rows, x, y, k, ink=False):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != ' ' and y + j * k >= 0: s.a[y + j * k:y + j * k + k, x + i * k:x + i * k + k] = hx(INK if ink else TONE[ch])


STAND = 'evenplot'


# One hand for every nod, as it stands on a button: raised and with its fingers apart, so that three of them are three at a glance.
HAND = ('  w w w ', '  w w ww', 'w w w ww', 'w wwwwww', 'wwwwwwww', ' wwwwww ', ' wwwwww ', '  cccc  ', '  cccc  ')


def one_hand(s, x, y, i, phase=0, shake=False):
    """The hand with number i, its middle at x, y. They swing one after the other, three shake."""
    up = (i + phase) % 2; rows = [r[::-1] for r in HAND] if up else list(HAND); rows = [r.replace('w', 'wd'[i % 2]).replace('c', 'ce'[i % 2]) for r in rows]; X, Y = int(x - 8) // 2 * 2 + (2 * (1 - 2 * up) if shake else 0), int(y - 9) // 2 * 2 - 2 * up
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)): put(s, rows, X + dx, Y + dy, 2, True)
    put(s, rows, X, Y, 2)


SKILLS = (('basic_blade', 0, False, '64b4ff', 'Blade'), ('picnic_sandwich', 2, True, '78d488', 'Sandwich'), ('picnic_basket', 5, False, 'ffb84c', 'Basket'), ('kitchen_lid', 2, True, 'b48cf0', 'Pot Lid'))
CENTERS = (70, 207, 433, 570)


@functools.cache
def sheet(name): return picture(name)


def cut(name, x, y, w, h): return sheet(name)[y:y + h, x:x + w]


def diamond(s, x, y, r, col): yy, xx = np.mgrid[0:s.h, 0:s.w]; s.a[np.abs(xx - x) + np.abs(yy - y) <= r] = hx(col)


def button(s, i, n=0, phase=0, key='', used=0., x=None, y=388):
    """A real button of the game: picture, cost, key and the head of whoever does it, at the places of fight.go. n: how many hands. used: the share that is still cooling down."""
    import re; name, cost, hers, col, label = SKILLS[i]; x = CENTERS[i] if x is None else x; u, v = map(int, re.search(rf'"{name}": +{{{{(\d+), (\d+)}}', open(os.path.join(os.path.dirname(ASSETS), 'icons.go')).read()).groups()); L, T = x - 48, y - 48
    s.a[T - 5:T + 101, L - 5:L + 101] = hx(INK); s.a[T - 3:T + 99, L - 3:L + 99] = hx('5c5670' if used else col); p = np.kron(cut('skills', u, v, 48, 48), np.ones((2, 2, 1), np.float32)); s.a[T:T + 96, L:L + 96] = hx('2c2440'); s.paint(p, L, T, tint=np.array(hx('686276') if used else (1, 1, 1)))
    if cost and not used: diamond(s, L + 13, T + 13, 21, INK); diamond(s, L + 13, T + 13, 18, '3c8cf0'); s.text(str(cost), L + 14, T + 3, 'ffffff', 3, middle=True)
    if key: s.a[T - 2:T + 18, L + 76:L + 96] = hx(INK); s.text(key, L + 87, T + 1, 'e8e0d0', 2, middle=True)
    s.paint(cut('gear', 328 + 40 * hers, 0, 32, 30), L + 82, T + 81); s.text(label, x, 452 + y - 388, 'f4ecdc', 2, middle=True)
    for j in range(n): one_hand(s, x - 5 + (j - (n - 1) / 2) * (20 if n < 4 else 17), T + 82, j, phase, n > 2)


def moment(foe, title, n, ring, hp, him=None, her=None, big=False, clapped=1, ghost=False, top=74, place=None, far=None, extra=None, two=None):
    """A second in a fight. n: how many hands clap. clapped: which button has earned them. two: the shares of two bars in place of the ring."""
    import story; s = story.place(place or STAND, rays=.3, far=far); s.a = s.a.astype(np.float32)
    if two is None: ringed(s, 455, 200, ring, 118 if top < 100 else 96, 'ff7a50' if big else 'ffa437')
    extra and extra(s, False); s.sprite(*(her or riva()), 112, 282, 2, shadow=.3); s.sprite(*(him or tau(look='fork')), 184, 290, 2, shadow=.3); s.sprite(*foe, 456, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); s.text(title, 455, 26, 'ffd08a', 3, middle=True); finish(s, hp[0], hp[1:], False)
    for i in range(4): button(s, i, n if i == clapped else 0, n % 2, 'YXAB'[i])
    n and clap(s, 455, top, n, phase=n % 2); extra and extra(s, True); return s


def sheet_of(a, name): q = np.concatenate([x.a for x in a], 1); q = np.concatenate([q, grey(q)], 0); s = Stage(*q.shape[1::-1]); s.a = q.astype(np.float32); s.save(f'{OUT}/{name}.png', 1)


def fight():
    """One after the other: nothing yet, one, three, and what happens at the fourth. Below the same in grey."""
    T = functools.partial(of, 'topiary'); sheet_of([moment(T(), 'Fan', 0, .3, (92, .9, 306)), moment(T('slash'), 'Fan', 1, 1., (85, .8, 272), him=tau('hurt', 0, look='fork')), moment(T('tea'), 'Pour', 3, .55, (85, .6, 204), her=riva('slash', 0)), moment(T('ovation', 3), 'Standing Ovation', 0, .7, (85, .55, 187), big=True)], 'anzeigen-klatschen')


def ballot(s, x, y, state):
    """One of three little cards. state: 0 empty, 1 half a cross, 2 a cross: one more no."""
    s.a[y - 2:y + 20, x - 2:x + 18] = hx(INK); s.a[y:y + 18, x:x + 16] = hx('fff8e4' if state else 'b8b0c4'); s.a[y + 2:y + 4, x + 2:x + 14] = hx('8cc8b8' if state else '9c94ac')
    for k in range(5): q = lambda i: (slice(y + 6 + 2 * k, y + 8 + 2 * k), slice(x + 3 + 2 * i, x + 6 + 2 * i)); state and s.a.__setitem__(q(k), hx('3c3078')); state > 1 and s.a.__setitem__(q(4 - k), hx('3c3078'))


def head_of(s, j, x, y):
    """The head of one of the Twins, cut out of the figure, so that nobody has to learn a sign."""
    im = of('twins', 'idle', 0)[0]; X, Y, w, h = TWIN[j]; s.paint(im[Y:Y + h, X:X + w].astype(np.float32) / 255, x, y)


TWIN = ((87, 47, 30, 25), (137, 48, 29, 24))


def pair(s, front):
    """Two bars, one over the other, each with the head of the one whom it belongs to. The upper one is a blow, the lower one a sleeve around both."""
    if not front: return
    for j, (share, col) in enumerate(((.45, 'ffa437'), (.8, '7cb8f4'))): bar(s, 400, 56 + 28 * j, 136, share, col, 8); head_of(s, j, 364, 47 + 27 * j)


def bosses():
    """The Twins with two bars, Madam Speaker who counts, and both halves of the finale."""
    import nextdoor as N
    def votes(s, front): front and [ballot(s, 486 + 22 * i, 312, (2, 1, 0)[i]) for i in range(3)]

    def sides(helps, sign):
        def extra(s, front):
            if front: return
            for j, (who, x) in enumerate((('one', 14), ('other', 622))): s.sprite(*N.draw(who, 'arm' if j == helps else 'stand'), x, 276, 2, flip=j == 1, shadow=.3)
            if sign: x, y = ((66, 118), (574, 112))[helps]; s.glow(x, y + 8, 70, 70, 'fff0b0', .6); s.a = s.a.astype(np.float32); tiny(s, sign, x - 10, y, 'fffbe8')
        return extra
    shield = (' wwwwwwww ', ' wwwwwwww ', ' wwwwwwww ', ' wwwwwwww ', '  wwwwww  ', '   wwww   ', '    ww    '); haste = ('ww  ww    ', ' ww  ww   ', '  ww  ww  ', '   ww  ww ', '  ww  ww  ', ' ww  ww   ', 'ww  ww    ')
    sheet_of([moment(of('twins', 'wrapped', 0), 'The Twins', 1, 0, (78, .8, 250), two=1, extra=pair, place='evenstreet', top=126), moment(of('speaker', 'raise', 3), 'Motion Carried', 2, .6, (66, .7, 220), big=True, place='evenhall', far='evenhall_votes_far', extra=votes, clapped=2),
              moment(of('thenod', 'idle', 1), 'Bob', 4, .4, (70, .6, 170), place='evenbed', extra=sides(0, shield)), moment(of('thenod', 'crook2', 0), 'Full Agreement', 1, .8, (61, .24, 70), big=True, place='evenbed', extra=sides(1, haste), clapped=3)], 'anzeigen-bosse')


def knobs():
    """The button three times larger: nothing, one, two and three hands, and below in grey."""
    s = Stage(560, 160); s.a[:] = hx('241c34'); s.a = s.a.astype(np.float32)
    for n in range(4): button(s, 1 + (n > 1), n, n % 2, 'X' if n < 2 else 'A', x=70 + 140 * n, y=64)
    a = np.concatenate([s.a, grey(s.a)], 0); q = Stage(560 * 3, 320 * 3); q.a = np.kron(a, np.ones((3, 3, 1), np.float32)); q.save(f'{OUT}/knopf.png', 1)


PLACES = dict(garten=(('evenplot', 'turnip', None), ('evenplot_wild', 'clipper', None)), strasse=(('evenstreet', 'ringer', None), ('evenback', 'yesbird', None)), saal=(('evenhall', 'raisedhand', None), ('evenhall', 'speaker', 'evenhall_votes_far'), ('evenrail', 'raisedhand', None), ('evenrail', 'paperstack', 'evenrail_votes_far')), finale=(('evenbed', 'thenod', None),))


def place(name):
    """A place as it is, and in the second row in grey."""
    import story; a = []
    for p, foe, far in PLACES[name]: s = story.place(p, rays=.35, far=far); s.a = s.a.astype(np.float32); s.sprite(*riva(), 112, 282, 2, shadow=.3); s.sprite(*tau(), 184, 290, 2, shadow=.3); s.sprite(*of(foe, 'raise' if far and foe == 'speaker' else 'idle', 3), 456, 290, 2, shadow=.3); a.append(s.a.astype(np.float32))
    q = np.concatenate(a, 1); q = np.concatenate([q, grey(q)], 0); s = Stage(*q.shape[1::-1]); s.a = q.astype(np.float32); s.save(f'{OUT}/ort-{name}.png', 1)


def dials():
    """The hands in their real size and three times larger, in color and in grey."""
    s = Stage(620, 150); s.a[:] = hx('3c6c60'); s.a = s.a.astype(np.float32)
    for i in range(4): clap(s, (40, 130, 280, 500)[i], 30, i + 1, phase=i % 2)
    for i in range(3): [one_hand(s, 60 + 130 * i + 24 * (j - i / 2), 100, j, i % 2, i == 2) for j in range(i + 1)]
    a = np.concatenate([s.a, grey(s.a)], 0); q = Stage(620 * 3, 300 * 3); q.a = np.kron(a, np.ones((3, 3, 1), np.float32)); q.save(f'{OUT}/haende.png', 1)


def clothes():
    """The Guest Robe in every pose of a fight, the fork, and what lies behind them of the red cloth."""
    r = functools.partial(riva, look='robe'); f = functools.partial(tau, look='fork'); calm = dict(sheathed=True, bare=True)
    line_up(f'{OUT}/kleidung.png', [[('Guest Robe', r()), ('strike, start', r('wind', 3)), ('strike', r('slash', 1)), ('chain', r('stab', 1)), ('shot', r('cast', 0)), ('shield', r('guard', 1)), ('big', r('final', 1))], [('hit', r('hurt', 0)), ('kick', r('kick', 0)), ('down', r('down', 3)), ('rest', r('rest')), ('on a chair', r('sit')), ('Tau, only on board', tau('sit', look='robe')), ('and standing', tau('rest', look='robe', **calm))],
        [('Garden Fork', f()), ('strike, start', f('wind', 3)), ('strike', f('slash', 1)), ('stab', f('stab', 1)), ('big', f('final', 1)), ('shot', f('shoot', 0)), ('hit', f('hurt', 0))], [('cloth, ironed', f('rest', ironed=True, **calm)), ('and a moment later', f('rest', **calm)), ('patch of the act', tau('rest', look='glove', **calm)), ('patch in a fight', tau(look='glove'))]], k=3, back=BACK, width=3700)


def neighbors():
    import nextdoor as N; L = ('stand', 'paper', 'show', 'hush', 'point', 'shout', 'arm', 'bowl', 'ladle'); line_up(f'{OUT}/nachbarn.png', [[({'stand': name, 'hush': 'hand before the mouth', 'arm': 'helps', 'point': 'the fence'}.get(d, d), N.draw(who, d)) for d in L] for who, name in (('one', 'Neighbour'), ('other', 'Other neighbour'))], k=3, back=BACK, width=3700)


def world():
    """The map under its veil and afterwards, and the planet beside two that are known."""
    import chart, map_even as m
    a = [np.kron(m.paint(True, o), np.ones((2, 2, 1))) for o in (False, True)]; s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)
    t = Stage(1060, 330); t.a[:] = hx('14142c'); t.a = t.a.astype(np.float32)
    for p, x, name in ((chart.postcards(True), 130, 'Yesterday'), (chart.halves(), 400, 'Evenfield'), (chart.halves(True), 660, 'afterwards'), (chart.envelope(), 930, 'The Post Office')): t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, x, 172, 3); t.text(name, x, 300, 'f0dcc8', 2, None, True)
    t.save(f'{OUT}/planet.png', 2)


def seg_(x, y, p, q): d = np.subtract(q, p); t = np.clip(((x - p[0]) * d[0] + (y - p[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(x - p[0] - t * d[0], y - p[1] - t * d[1])


def gems():
    """Peridot, Ametrine with a violet and a golden half, and Howlite with its grey veins."""
    import gear
    from gear import ramp
    gear.MATS |= {'peridot': (ramp('24400c', '4c7c14', '88b824', 'c4e858', 'f8ffb8'), .8), 'violet half': (ramp('30144c', '5c2c94', '9058cc', 'c498f0', 'f4e4ff'), .8), 'golden half': (ramp('6c3c0c', 'b87418', 'f0b038', 'fcdc80', 'fffce0'), .8), 'howlite': (ramp('747088', 'aca8b8', 'dcdae0', 'f8f8f8', 'ffffff'), .3)}; out = {}
    for f in (gear.cut, gear.raw):
        a, b, h = f('violet half').copy(), f('golden half'), f('howlite').copy(); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; m = a[..., :3].sum(-1) > 110; q = m & (xx - .5 * (yy - 12) > 12); a[q] = b[q]
        v_ = [seg_(xx, yy, p, q) for p, q in (((3, 8), (8, 10)), ((8, 10), (11, 7)), ((11, 7), (16, 8)), ((8, 10), (10, 15)), ((10, 15), (16, 17)), ((16, 17), (20, 13)), ((10, 15), (6, 18)))]; v = (h[..., :3].sum(-1) > 240) & (np.min(v_, 0) < .5); h[v, :3] = (124, 120, 142); out[f.__name__] = {'Peridot': f('peridot'), 'Ametrine': a, 'Howlite': h}
    return out


def small():
    """What one finds, and what the lids look like."""
    import tin, story_evenfield as E
    from PIL import Image
    s = Stage(1380, 900); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); put_ = lambda im, x, y, k: s.paint(np.kron(im.astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y)
    for n, x, t in (('plot', 20, 'the tin of The Shared Garden'), ('hedge', 470, 'the tin of Hedge Street'), ('hall', 920, 'the tin of The Quiet Parliament')): put_(np.asarray(Image.fromarray(tin.lid(n)).resize((450, 189), 0)), x, 20, 1); cap(t, x + 220, 222)
    G = gems()
    for i, n in enumerate(G['cut']): x, a, b = 40 + 440 * i, G['cut'][n], G['raw'][n]; put_(a, x, 270, 8); put_(b, x + 200, 270, 4); put_(a, x + 210, 380, 2); put_(a, x + 272, 392, 1); cap(n, x + 100, 484)
    def piece(q, x0, y0, x1, y1, x, y): q = np.asarray(Image.fromarray((np.clip(q.a, 0, 1) * 255).astype(np.uint8)).crop((x0, y0, x1, y1))); put_(np.dstack([q, np.full(q.shape[:2], 255, np.uint8)]), x, y, 1)
    piece(E.papers(), 60, 60, 580, 356, 20, 530); cap('The two deeds', 280, 850); piece(E.ballot(), 176, 44, 464, 384, 590, 508); cap('The ballot', 734, 870)
    b = E.bench(.62) if hasattr(E, 'bench') else Stage(); b.a = np.zeros_like(b.a) + hx('3c3454').astype(np.float32); E.glove_patch(b, 320, 240, 3.2); piece(b, 150, 90, 530, 380, 940, 520); cap('A patch from a garden glove', 1130, 850)
    s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


def still(n, *a, name=None): import story_evenfield; getattr(story_evenfield, n)(*a).save(f'{OUT}/szene-{name or n}.png', 2)


SCENES = {f'szene_{i + 1}': functools.partial(still, n, *a, name=f'{i + 1:02d}-{t}') for i, (t, n, *a) in enumerate((('zwei-schiffe', 'side_by_side'), ('sie-neigt-sich', 'side_by_side', True), ('innen', 'inside'), ('schrank', 'cupboard'), ('garten-verwildert', 'overgrown'), ('nachbarn', 'both_smile'), ('nachbarn-tor', 'both_smile', True), ('fuss-im-beet', 'my_foot'),
    ('hand-vor-dem-mund', 'hush'), ('blaetter-einzeln', 'papers', False), ('blaetter-nebeneinander', 'papers'), ('stimmzettel', 'ballot'), ('zweites-tor', 'settled'), ('an-einer-feder', 'envoy'), ('stille', 'silence'), ('zaun', 'too_far'), ('fenster', 'windows'), ('suppe', 'soup'), ('schief-am-himmel', 'crooked'), ('derselbe-ton', 'same_note'), ('logbuch', 'logbook')))}
JOBS = dict(world=world, small=small, bosses=bosses, knobs=knobs, clothes=clothes, neighbors=neighbors, ships=ships, topiary=topiary, dials=dials, fight=fight, foes=foes, twins=twins, speaker=speaker, nod=nod, known=known, shapes=shapes) | {f'ort_{n}': functools.partial(place, n) for n in PLACES}


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
