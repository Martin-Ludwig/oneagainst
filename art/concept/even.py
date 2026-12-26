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


STAND = 'town'                                                                        # until the places of this act are painted


def moment(foe, title, n, ring, hp, him=None, her=None, big=False, clapped=1, ghost=False, top=74, place=None):
    """A second in a fight. n: how many hands clap. clapped: which button has earned them."""
    import story; s = story.place(place or STAND, rays=.3); s.a = s.a.astype(np.float32); ringed(s, 455, 200, ring, 118 if top < 100 else 96, 'ff7a50' if big else 'ffa437')
    s.sprite(*(her or riva()), 112, 282, 2, shadow=.3); s.sprite(*(him or tau()), 184, 290, 2, shadow=.3); s.sprite(*foe, 456, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); s.text(title, 455, 26, 'ffd08a', 3, middle=True); finish(s, hp[0], hp[1:])
    n and clap(s, 455, top, n, phase=n % 2); n and clap(s, (20, 156, 384, 526)[clapped] + 47, 400, n, False, phase=n % 2, shake=n > 2); return s


def fight():
    """One after the other: nothing yet, one, three, and what happens at the fourth. Below the same in grey."""
    T = functools.partial(of, 'topiary'); a = [moment(T(), 'Fan', 0, .3, (92, .9, 306)), moment(T('slash'), 'Fan', 1, 1., (85, .8, 272), him=tau('hurt', 0)), moment(T('tea'), 'Pour', 3, .55, (85, .6, 204), her=riva('slash', 0)), moment(T('ovation', 3), 'Standing Ovation', 0, .7, (85, .55, 187), big=True)]
    q = np.concatenate([x.a for x in a], 1); q = np.concatenate([q, grey(q)], 0); s = Stage(*q.shape[1::-1]); s.a = q.astype(np.float32); s.save(f'{OUT}/anzeigen-klatschen.png', 1)


def dials():
    """The hands in their real size and three times larger, in color and in grey."""
    s = Stage(620, 150); s.a[:] = hx('3c6c60'); s.a = s.a.astype(np.float32)
    for i in range(4): clap(s, (40, 130, 280, 500)[i], 30, i + 1, phase=i % 2)
    for i in range(3): s.a[62:124, 10 + 110 * i:104 + 110 * i] = hx('2c2440'); clap(s, 57 + 110 * i, 78, i + 1, False, phase=i % 2, shake=i == 2)
    a = np.concatenate([s.a, grey(s.a)], 0); q = Stage(620 * 3, 300 * 3); q.a = np.kron(a, np.ones((3, 3, 1), np.float32)); q.save(f'{OUT}/haende.png', 1)


def still(n, *a, name=None): import story_evenfield; getattr(story_evenfield, n)(*a).save(f'{OUT}/szene-{name or n}.png', 2)


SCENES = {}
JOBS = dict(ships=ships, topiary=topiary, dials=dials, fight=fight)


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
