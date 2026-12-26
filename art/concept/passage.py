"""Concept drawings of the seventeenth act (SPOILER for Martin): python3 art/concept/passage.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
import hero, partner
from shelf import grey
from yesterday import INK, bar, finish, tiny
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/passage'
BACK = 'c4d0d8'


def of(name, an='idle', i=0, **kw): m = __import__(name); p = m.frames()[an]; return m.draw(p[min(i, len(p) - 1)] | kw)[0], m.OX, m.H - m.OY


def tau(an='idle', i=1, look='sail', **kw):
    p = dict(hero.stills(), **{k: v[min(i, len(v) - 1)] for k, v in hero.frames().items()})[an]; return getattr(hero, 'draw_' + look)(p | kw)[0], hero.OX, hero.H - hero.OY


def riva(an='idle', i=1, look='molted', **kw):
    p = dict(partner.stills(), **{k: v[min(i, len(v) - 1)] for k, v in partner.frames().items()})[an]; return getattr(partner, 'draw_' + look)(p | kw)[0], partner.OX, partner.H - partner.OY


def boss():
    D = functools.partial(of, 'doorman_away')
    line_up(f'{OUT}/the-doorman.png', [[('as one knows him', of('doorman')), ('at rest', D()), ('waits, empty ring', D('wait')), ('below half, offended', D('sulk')), ('outraged', D('shock')), ('outraged, 2', D('shock', 1))],
        [('Step Aside, start', D('wind', 2)), ('Step Aside', D('slash')), ('I Insist, start', D('raise', 3)), ('I Insist', D('final', 1)), ('hit', D('hurt')), ('beaten', D('down', 3))]], k=3, back=BACK, width=3300)


FOES = (('Hat Tipper', 'hattipper', 'Highest Hat'), ('Folding Chair', 'foldingchair', 'Kindest Chair'), ('Price Tag', 'pricetag', None))


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); own = dict(hattipper=('tips itself', 'tip', 2), foldingchair=('offers itself', 'offer', 0))
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + ([(own[m][0], of(m, *own[m][1:]))] if m in own else []) + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in FOES], k=3, back=BACK, width=3300)


def shapes():
    """Only the outlines, beside the one who comes back."""
    black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])
    line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES] + [('Ticket Man', black(of('ticketman')))], [(n, black(of(m, big=1.))) for n, m in (('Highest Hat', 'hattipper'), ('Kindest Chair', 'foldingchair'))] + [('Doorman, act 1', black(of('doorman'))), ('Doorman, now', black(of('doorman_away')))], [('at rest', black(of('doorman_away'))), ('waits', black(of('doorman_away', 'wait'))), ('I Insist', black(of('doorman_away', 'final', 1))), ('offended', black(of('doorman_away', 'sulk')))]], k=3, back=BACK, width=2100)


# ---------------------------------------------------------------- the place

FAR = ('passroad_far', 'passroad2_far', 'passroad3_far')


def two(s, him=None, her=None, foe=None, x=456):
    s.a = s.a.astype(np.float32); s.sprite(*(her or riva()), 112, 282, 2, shadow=.3); s.sprite(*(him or tau()), 184, 290, 2, shadow=.3); foe and s.sprite(*foe, x, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); return s


def sheet_of(a, name): q = np.concatenate([x.a for x in a], 1); q = np.concatenate([q, grey(q)], 0); s = Stage(*q.shape[1::-1]); s.a = q.astype(np.float32); s.save(f'{OUT}/{name}.png', 1)


def road():
    """The way moves up to the tunnel: fights 1 to 3, 4 to 6, 7 to the boss. Below in grey."""
    import story; sheet_of([two(story.place('passroad', rays=.35, far=f), foe=of(*q)) for f, q in zip(FAR, (('foldingchair',), ('hattipper',), ('doorman_away',)))], 'ort-schlange')


def behind():
    """Whoever pushes past walks behind the tents."""
    import story; sheet_of([two(story.place('passback', rays=.35, far=f), foe=of(*q)) for f, q in zip([f.replace('road', 'back') for f in FAR], (('pricetag',), ('ticketman',), ('hattipper', 'raise', 3)))], 'ort-hinter-den-zelten')


def bearded():
    """Both of them, the girl on her suitcase, and the others in the line."""
    import queuefolk as q
    line_up(f'{OUT}/die-wartenden.png', [[('First in line', q.first()), ('after you', q.first('please')), ('amazed', q.first(None, 'wow')), ('braided, from trip 2', q.first('please', braid=True))], [('Second in line', q.second()), ('after you', q.second('please')), ('amazed', q.second(None, 'wow')), ('Little one', q.little()), ('runs', q.little('run')), ('with a lamp', q.little('look'))],
        [(f'in the line {i + 1}', q.waits(i)) for i in range(7)], [(t, q.waits(i, l, p)) for i, (t, l, p) in enumerate((('mouth open', 'wow', 'gasp'), ('outraged', 'cross', 'scold'), ('outraged', 'open', 'up'), ('mouth open', 'wow', None), ('outraged', 'cross', 'scold'), ('outraged', 'open', 'scold'), ('mouth open', 'wow', 'gasp')))]], k=3, back=BACK, width=2700)


# ---------------------------------------------------------------- the signs of the fight

def dial(s, x, y, share, r=112, col='ffa437', gap=True, k=1):
    """The ring around the foe. gap: its second half is cut into stripes, light and dark in turn and broader than the ring, and they stay to be seen when the bar runs over them."""
    yy, xx = np.mgrid[0:s.h // 2, 0:s.w // 2] * 2.; d = np.hypot(xx - x, yy - y); an = (np.degrees(np.arctan2(xx - x, y - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0; half = (an >= .5) if gap else an < 0; tick = np.floor(an * 40) % 2 < 1; full = an < share; w = np.where(half, 6.4, 3.) * k
    s.a[up(np.abs(d - r) < w + 2.6 * k)] = hx(INK); m = np.abs(d - r) < w; s.a[up(m & full & ~half)] = hx(col); s.a[up((np.abs(d - r) < 1.2 * k) & ~full & ~half)] = hx('8c84a0'); s.a[up(m & half & tick)] = hx('fffaf0'); s.a[up(m & half & tick & full)] = hx(col); s.a[up(m & half & ~tick)] = hx(INK)


CHEVRON = ('    ww    ', '   wwww   ', '  wwwwww  ', ' www  www ', 'www    www', 'w        w')


def dearer(s, x, y, n, k=2):
    """He has waited, so his next move is stronger: an arrow up at the ring, two of them when he is offended."""
    for i in range(n): tiny(s, CHEVRON, x - 5 * k, y - i * 8 * k, 'fff0b0', k)


def strip(s, x, y, share, w=112, h=10):
    """How long he stands open. The stripes of the gap once more, and they run out."""
    x -= w // 2; s.a[y - 3:y + h + 3, x - 3:x + w + 3] = hx(INK); s.a[y:y + h, x:x + w] = hx('4a3a4e'); n = int(w * share) // 2 * 2
    for i in range(0, n, 2): s.a[y:y + h, x + i:x + i + 2] = hx('fffaf0' if (i // 8) % 2 < 1 else 'ffa437')


def clock(s, share=.6):
    """The basic attack between the buttons, only as large as it is, so that one sees what is free."""
    yy, xx = np.mgrid[0:s.h, 0:s.w] // 2 * 2.; d = np.hypot(xx - 320, yy - 382); an = (np.degrees(np.arctan2(xx - 320, 382 - yy)) + 360) % 360 / 360; s.a[d < 57] = hx(INK); s.a[d < 34] = hx('3c6c9c'); s.a[(np.abs(d - 39) < 3) & (an < share)] = hx('64b4ff'); s.a[(np.abs(d - 50) < 3) & (an < .5) & (np.floor(an * 60) % 6 < 5)] = hx('74a4ff')


def moment(pose, title, hp, ring=None, n=0, gap=True, big=False, open_=None, him=None, her=None, bright=False):
    import even, story; s = story.place('passroad', rays=.35, far=FAR[2]); s.a = s.a.astype(np.float32)
    if bright: s.a = s.a * .22 + .78
    if ring is not None: dial(s, 455, 200, ring, col='ff7a50' if big else 'ffa437', gap=gap)
    two(s, him, her, of('doorman_away', *pose)); title and s.text(title, 455, 26, 'ffd08a', 3, middle=True); n and dearer(s, 560, 112, n, 3); open_ and strip(s, 455, 62, open_); finish(s, hp[0], hp[1:], False); clock(s)
    for i in range(4): even.button(s, i, 0, 0, 'YXAB'[i])
    return s


def fight():
    """He waits, loads, one pushes in, he is outraged; and the same below half. In grey underneath."""
    sheet_of([moment(('wait', 0), '', (90, .92, 313), 0., gap=False), moment(('raise', 3), 'I Insist', (90, .92, 313), .3, 1, big=True), moment(('raise', 3), 'I Insist', (90, .9, 306), .66, 1, big=True, him=tau('final', 1))], 'anzeigen-1-warten-und-luecke')
    sheet_of([moment(('shock', 0), 'Outraged', (90, .8, 272), open_=.7), moment(('wind', 2), 'Step Aside', (70, .42, 143), .4, 2), moment(('wind', 2), 'Step Aside', (70, .42, 143), .7, 2, her=riva('slash', 0), bright=True)], 'anzeigen-2-empoert-und-beleidigt')


def dials():
    """The signs three times larger, on dark, on the road and on something very bright."""
    s = Stage(1500, 300); s.a = np.zeros_like(s.a, dtype=np.float32)
    for i, c in enumerate(('3c3454', 'd8c4a0', 'fcfcff')): s.a[:, 500 * i:500 * i + 500] = hx(c); dial(s, 500 * i + 130, 150, .7, col='ff7a50'); dearer(s, 500 * i + 290, 70, 1, 4); dearer(s, 500 * i + 380, 100, 2, 4); strip(s, 500 * i + 350, 190, .6, 200, 20)
    a = np.concatenate([s.a, grey(s.a)], 0); q = Stage(1500, 600); q.a = a.astype(np.float32); q.save(f'{OUT}/zeichen.png', 1)


JOBS = dict(bearded=bearded, fight=fight, dials=dials, boss=boss, foes=foes, shapes=shapes, road=road, behind=behind)
SCENES = {}


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
