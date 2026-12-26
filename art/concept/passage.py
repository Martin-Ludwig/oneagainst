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
    line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES] + [('Ticket Man', black(of('ticketman')))], [(n, black(of(m, big=1.))) for n, m in (('Highest Hat', 'hattipper'), ('Kindest Chair', 'foldingchair'))] + [('Doorman, act 1', black(of('doorman'))), ('Doorman, now', black(of('doorman_away')))]], k=3, back=BACK, width=2100)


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


JOBS = dict(boss=boss, foes=foes, shapes=shapes, road=road, behind=behind)
SCENES = {}


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
