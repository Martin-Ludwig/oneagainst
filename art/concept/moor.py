"""Concept drawings of the nineteenth act (SPOILER for Martin): python3 art/concept/moor.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import passage, sugar
from august import line_up
from passage import INK, finish, grey, of, tau as tau_
from sugar import glyph, riva
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/moor'
BACK = 'b4ccdc'
tau = functools.partial(tau_, look='bow')                                       # the bow of the last act is on the cloth
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])
def halved(q): im = np.asarray(Image.fromarray(np.asarray(q[0]).astype(np.uint8)).resize((q[0].shape[1] // 2, q[0].shape[0] // 2), 0)); return im, q[1] // 2, q[2] // 2


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


# ---------------------------------------------------------------- the figures

def boss():
    D = functools.partial(of, 'mooring'); R = [[('taut', D()), ('taut, later', D('idle', 3)), ('slack', D('slack')), ('slack, later', D('slack', 3)), ('in between', D('tense'))], [('Tug, start', D('wind', 2)), ('Tug', D('slash')), ('Sudden Jerk, start', D('raise', 3)), ('Sudden Jerk', D('final', 1))], [('held on the left', D('left')), ('held on the right', D('right')), ('held by both, calm', D('calm')), ('hit', D('hurt')), ('beaten', D('down', 3))]]
    line_up(f'{OUT}/the-mooring-rope.png', R, k=2, back=BACK, width=2600)
    line_up(f'{OUT}/the-mooring-rope-umriss.png', [[(t, black(q)) for t, q in R[0][:3:2] + [R[2][2]]], [(t, halved(q)) for t, q in R[0][:3:2] + [R[2][2]]]], k=2, back=BACK, width=1600)


FOES = (('Toast Rack', 'toastrack', 'Fullest Rack'), ('Porthole', 'porthole', None), ('Tea Egg', 'teaegg', 'Strongest Tea Egg'))


def foes():
    P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); own = dict(toastrack=[('salutes', 'attention', 0), ('guard', 'guard', 0)], porthole=[('longs for the other ship', 'sigh', 0)], teaegg=[])
    line_up(f'{OUT}/gegner.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(t, of(m, a, i)) for t, a, i in own[m]] + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in FOES], k=2, back=BACK, width=3000)


def shapes():
    line_up(f'{OUT}/silhouetten.png', [[(n, black(of(m))) for n, m, _ in FOES] + [('Deckhand', black(of('deckhand'))), ('Toast, act 1', black(of('toast')))], [('Fullest Rack', black(of('toastrack', big=1.))), ('Strongest Tea Egg', black(of('teaegg', big=1.))), ('The Rope, taut', black(of('mooring'))), ('The Rope, slack', black(of('mooring', 'slack')))]], k=2, back=BACK, width=2300)


# ---------------------------------------------------------------- the places

def at(place, foe, far=None, **kw): import story; return sugar.two(story.place(place, rays=.35, **({'far': far} if far else {})), him=tau(), her=riva(), foe=foe)
def decks(): sheet_of([at('gangway', of('teaegg')), at('herdeck', of('toastrack')), at('ourdeck', of('porthole'))], 'ort-gangway')
def pulls(): sheet_of([at('gangway', of('mooring', 'slack')), at('gangway', of('mooring'), 'gangway_ours_far'), at('gangway', of('mooring'), 'gangway_hers_far')], 'ort-zwei-schiffe')


# ---------------------------------------------------------------- the signs of the fight

#        a flat hand that waits, and a fist that holds. The rope runs through the fist from left to right
OPEN = ('   ww ww      ', 'ww ww ww ww   ', 'ww ww ww ww   ', 'ww ww ww ww   ', 'ww ww ww ww ww', 'wwwwwwwwwww ww', 'wwwwwwwwwwwwww', 'wwwwwwwwwwwww ', ' wwwwwwwwwww  ', '  wwwwwwww    ')
FIST = (' ww ww ww   ', 'wwdwwdwwdww ', 'wwdwwdwwdwww', 'wwdwwdwwdwww', 'wwdwwdwwdwww', 'dddddddddwww', 'wwwwwwwwwwww', 'wwwwwwwwwww ', ' dddddddddd ', '  cccccccc  ', '  cccccccc  ')
WHO = ('b87848', '7c4c30', '3c78c8'), ('fcc8a0', 'c08468', 'f08c3c')                     # skin, its shade and the cuff: Tau on the left, Riva on the right


def hand(s, x, y, side, held, k=2):
    """side: 0 for Tau, 1 for Riva. An empty hand is flat, dark and has a light edge, a holding one is larger, in the color of whose it is."""
    rows = FIST if held else OPEN; k = k + (1 if held else 0); w, h = len(rows[0]) * k, len(rows) * k; x, y = int(x - w / 2) // 2 * 2, int(y - h / 2) // 2 * 2; skin, dark, cuff = WHO[side]; s.a = s.a.astype(np.float32); col = {'w': skin, 'd': dark, 'c': cuff} if held else {'w': '4c4870'}
    for q, edge in ((1, INK), (0, None)) if held else ((2, INK), (1, 'fffaf0'), (0, None)):
        for j, r in enumerate(rows):
            for i, v in enumerate(r[::-1] if side else r):
                if v != ' ': s.a[max(y + j * k - q * 2, 0):y + (j + 1) * k + q * 2, x + i * k - q * 2:x + (i + 1) * k + q * 2] = hx(edge or col[v])


def calm(s, x, y, share, w=132):
    """Both hands hold: a short strip runs from both ends to the middle, three seconds long."""
    box = lambda a, b, c, d, col: s.a.__setitem__((slice(b, d), slice(a, c)), hx(col)); box(x - w // 2 - 4, y - 8, x + w // 2 + 4, y + 8, INK); h = int(w * share / 2) // 2 * 2; box(x - w // 2, y - 4, x + w // 2, y + 4, '4c4870'); box(x - h, y - 4, x + h, y + 4, 'fff4c8')


ENDS = dict(idle=(108, 210), slack=(108, 158), left=(108, 198), right=(108, 198), calm=(108, 188))
def fight(an, i, far, hands, hp, ring, him=None, her=None, more=None):
    dx, y = ENDS[an]; pull = far
    def extra(s): [hand(s, 456 + (2 * q - 1) * (dx + 4), y, q, hands[q]) for q in (0, 1)]; more and more(s)
    import story; keep = story.place; story.place = functools.partial(keep, **({'far': pull} if pull else {}))
    try: return sugar.fight('gangway', of('mooring', an, i), '', hp, ring, him=him or tau(), her=her or riva(), extra=extra)
    finally: story.place = keep


def fights(): sheet_of([fight('idle', 0, 'gangway_ours_far', (0, 0), (90, .9, 306), .4), fight('slack', 1, None, (0, 0), (84, .7, 238), .6), fight('left', 0, 'gangway_hers_far', (1, 0), (84, .6, 204), .5, him=tau('slash', 1))], 'anzeigen-1-straff-und-schlaff')
def holds(): sheet_of([fight('right', 0, 'gangway_ours_far', (0, 1), (80, .6, 204), .5, her=riva('slash', 0)), fight('calm', 0, None, (1, 1), (80, .5, 170), .5, more=lambda s: calm(s, 456, 60, .7)), fight('calm', 0, None, (1, 1), (80, .4, 136), .5, him=tau('final', 1), more=lambda s: calm(s, 456, 60, .25))], 'anzeigen-2-festhalten')


def signs():
    s = Stage(1500, 260); s.a = np.zeros_like(s.a, dtype=np.float32)
    for i, c in enumerate(('3c3454', 'a4c4dc', 'fcfcff')): X = 500 * i; s.a[:, X:X + 500] = hx(c); [hand(s, X + 70 + 110 * j, 90, q, h, 6) for j, (q, h) in enumerate(((0, 0), (0, 1), (1, 1), (1, 0)))]; calm(s, X + 250, 210, .6, 300)
    q = Stage(1500, 520); q.a = np.concatenate([s.a, grey(s.a)], 0).astype(np.float32); q.save(f'{OUT}/zeichen.png', 1)


# ---------------------------------------------------------------- small things

def clothes():
    """The knife in every pose of a fight, and the piece of rope that he wears as a belt."""
    p, r = (functools.partial(tau_, look=q) for q in ('butter', 'rope')); still = dict(sheathed=True, bare=True); P = (('at rest', 'idle', 1), ('strike, start', 'wind', 3), ('strike', 'slash', 1), ('stab', 'stab', 1), ('big', 'final', 1), ('hit', 'hurt', 0))
    line_up(f'{OUT}/kleidung.png', [[('Butter Knife' if i == 0 else t, p(a, n)) for i, (t, a, n) in enumerate(P)], [('before', tau('rest', **still)), ('with the rope', r('rest', **still)), ('in a fight', r()), ('strike', r('slash', 1)), ('big', r('final', 1)), ('hit', r('hurt', 0))]], k=3, back=BACK, width=3000)


SKILLS = (('gangway_knife', 0, 'Butter Knife'), ('gangway_knife', 1, 'second'), ('gangway_breakfast', 0, 'Second Breakfast'), ('gangway_heave', 0, 'Heave Ho'), ('gangway_hatch', 0, 'Closed Hatch'), ('gangway_pillow', 0, 'Soft Pillow'), ('gangway_swing', 0, 'Swing Across'))
def icons(): sugar.round_icons(__import__('skillicons_moor').PAINT, SKILLS, f'{OUT}/skills.png')


def world():
    """Both ships at the edge, still grey, and then the whole road in its colors."""
    import map_smooth as m; a = [np.kron(m.paint(True, k, w), np.ones((2, 2, 1))) for k, w in ((2, True), (3, False))]; s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)


def small():
    """The lid, the stone, the cup before and after, what is found, and what hangs in the galley afterwards."""
    import tin, gear, story_moor as S; gear.MATS |= {'kyanite': (gear.ramp('142c5c', '28589c', '5494d0', 'a0d0f0', 'f0fcff'), .3)}
    s = Stage(1700, 760); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); put = lambda im, x, y, k: s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y)
    put(Image.fromarray(tin.lid('gangway')).resize((600, 252), 0), 10, 30, 1); cap('the tin of The Gangway', 310, 300); a, b = gear.cut('kyanite').copy(), gear.raw('kyanite').copy()
    for im in (a, b): yy, xx = np.mgrid[0:24, 0:24]; v = ((xx * 1.6 + yy * .6) % 5 < 1.1) & (im[..., 3] > 0) & (im[..., :3].astype(int).sum(-1) > 260); im[v, :3] = (im[v, :3] * .74).astype(np.uint8)      # long fibres, all in one direction
    put(a, 640, 40, 8); put(b, 840, 60, 4); put(a, 850, 180, 2); put(a, 910, 192, 1); cap('Kyanite', 760, 300)
    for i, (w, t) in enumerate(((False, 'the cup, first run'), (True, 'the cup, from run 2 on'))): im = S.cup(w)[0]; put(im, 1060 + 320 * i, 20, 2); cap(t, 1060 + 320 * i + im.shape[1], 300)
    im = S.keepsake()[0]; put(im, 200, 400, 3); cap('hangs in the galley: the ninth jam', 200 + im.shape[1] * 3 // 2, 720); im = S.bit()[0]; put(im, 560, 440, 3); cap('Tarred rope', 560 + im.shape[1] * 3 // 2, 720); s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


JOBS = dict(small=small, clothes=clothes, icons=icons, world=world, fights=fights, holds=holds, signs=signs, decks=decks, pulls=pulls, boss=boss, foes=foes, shapes=shapes)
def still(name, title): import story_moor; getattr(story_moor, name)().save(f'{OUT}/szene-{title}.png', 2)
def scenes(): import story_moor; return {f'scene_{n}': functools.partial(still, n, f'{i + 1:02d}-{t}') for i, (n, t) in enumerate(story_moor.SCENES.items())}


SCENES = scenes()


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
