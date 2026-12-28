"""Concept drawings of the acts 21 to 23 (SPOILER for Martin): python3 art/concept/ships.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
from passage import INK, finish, of, tau, two
from passage import riva as riva_
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ships'
BACK = 'b8c4d4'
riva = functools.partial(riva_, look='band')
MOVES = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3))
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])


def row(n, m, lead=None, extra=()):
    F = __import__(m).frames(); out = [(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in MOVES]
    if 'shield' in F: out.append(('shield', of(m, 'shield')))
    return out + [(t, of(m, *a, **k)) for t, a, k in extra] + ([(lead, of(m, big=1.))] if lead else [])


def foes21(): line_up(f'{OUT}/21-gegner.png', [row('Footnote', 'footnote', 'Longest Footnote'), row('Life Ring', 'lifering', 'Freshest Ring'), row('Chalk', 'chalk', 'Squeakiest Chalk')], k=2, back=BACK, width=2700)

def foes22(): line_up(f'{OUT}/22-gegner.png', [row('Slipper', 'slipper', 'Left Slipper'), row('Draught', 'draught', 'Coldest Draught')], k=2, back=BACK, width=2700)
def bosses22():
    P = functools.partial(of, 'thepillow'); line_up(f'{OUT}/22-the-pillow.png', [row('at rest', 'thepillow'), [('thin, below half', P('thin')), ('thin, strike', P('thin_slash')), ('thin, hit', P('thin_hurt')), ('sighs', P('sigh', 2)), ('falls onto you', P('fall')), ('falls, 2', P('fall', 1)), ('afterwards', P('soft'))]], k=2, back=BACK, width=2900)
def foes23(): line_up(f'{OUT}/23-gegner.png', [row('Napkin Ring', 'napkinring', 'Tightest Ring'), row('Coaster', 'coaster', 'Cleanest Coaster'), row('Centerpiece', 'centerpiece', 'Tallest Centerpiece')], k=2, back=BACK, width=2700)
def maitre():
    P = functools.partial(of, 'maitre'); line_up(f'{OUT}/23-the-maitre.png', [row('with his sign', 'maitre'), [('knows it already', P('knows')), ('sign, empty for the game', P(sign=2.)), ('writes a new one', P('write')), ('writes, 2', P('write', 1)), ('writes, hit', P('write_hurt')), ('without a sign', P('free'))]], k=2, back=BACK, width=2900)
def toasting():
    P = functools.partial(of, 'thetoast'); line_up(f'{OUT}/23-the-toast.png', [row('at rest', 'thetoast'), [('his speech', P('speak')), ('his speech, 2', P('speak', 1)), ('one sheet less', P('speak2')), ('two sheets less', P('speak1')), ('nothing left to say', P('lost'))]], k=2, back=BACK, width=2700)
def host():
    P = functools.partial(of, 'hostess'); line_up(f'{OUT}/23-agreeable.png', [row('at rest', 'hostess'), [('does not know what to do', P('lost')), ('asks', P('ask', 1)), ('contradicts', P('contradict')), ('contradicts, 2', P('contradict', 1)), ('afterwards', P('joy'))]], k=2, back=BACK, width=2700)


def bosses21():
    D, P, A = (functools.partial(of, m) for m in ('dictionary', 'pointer', 'actually'))
    line_up(f'{OUT}/21-the-dictionary.png', [row('at rest', 'dictionary'), [('turns its pages', D('turn')), ('open, room for a letter', D('open')), ('with a letter', D('open', letter='S')), ('open, hit', D('open_hurt')), ('looks something up', D('listen')), ('turned towards you', D('ovation', 1))]], k=2, back=BACK, width=2700)
    line_up(f'{OUT}/21-the-pointer.png', [row('at rest', 'pointer'), [('points at a skill', P('aim')), ('without glasses', P('blind')), ('without glasses, 2', P('blind', 1)), ('without glasses, hit', P('blind_hurt')), ('asks', P('ask'))]], k=2, back=BACK, width=2700)
    line_up(f'{OUT}/21-actually.png', [row('at rest', 'actually'), [('corrects', A('correct')), ('corrects, 2', A('correct', 2)), ('out of breath', A('tired')), ('alone with her sentence', A('alone')), ('afterwards', A('soft'))]], k=2, back=BACK, width=2900)


# ---------------------------------------------------------------- the places

def at(place, *foe, him=None, her=None, **kw): import story; return two(story.place(place, rays=.35), him=him, her=her or riva(), foe=of(*foe, **kw) if foe else None)
def sheet_of(a, name): import passage; passage.OUT = OUT; passage.sheet_of(a, name)
def places21(): sheet_of([at('emptydeck', 'lifering'), at('lecture', 'pointer'), at('bow', 'actually')], '21-orte')
def places22(): sheet_of([at('corridor', 'footnote'), at('concord', 'footnote')], '22-ort')
def places23(): sheet_of([at('concord', 'footnote'), at('longtable', 'footnote'), at('tablehead', 'footnote')], '23-orte')


# ---------------------------------------------------------------- the stills

def still(act, name): import story_ships as st; N = st.SCENES[act]; s = getattr(st, name)(); s.save(f'{OUT}/{act}-szene-{list(N).index(name) + 1:02d}-{N[name].replace("_", "-")}.png', 1)
def sheet(act):
    """All stills of an act on one page, to look at them quickly."""
    from PIL import Image; import glob; P = sorted(glob.glob(f'{OUT}/{act}-szene-*.png')); w = Image.new('RGB', (4 * 480, -(-len(P) // 4) * 360))
    for i, p in enumerate(P): w.paste(Image.open(p).convert('RGB').resize((480, 360), Image.LANCZOS), (i % 4 * 480, i // 4 * 360))
    w.save(f'{OUT}/{act}-alle-szenen.png')


def clothes22():
    import story_ships as st, hero, partner; t = lambda n, i=1: st.tau(n, i, hero.draw_night); r = lambda n, i=1: st.riva(n, i, partner.draw_night)
    line_up(f'{OUT}/22-kleidung.png', [[('Tau at night', t('rest')), ('walks', t('idle', 3)), ('sits', t('sit')), ('Riva at night', r('rest')), ('walks', r('idle', 3)), ('sits', r('sit'))]], k=4, back=BACK, width=2400)
def clothes23():
    import story_ships as st, hero, partner; t = lambda f, n, i=1, **k: st.tau(n, i, f, **k); r = lambda f, n, i=1: st.riva(n, i, f); w = dict(sheathed=False, bare=False)
    line_up(f'{OUT}/23-kleidung.png', [[('spoon', t(hero.draw_spoon, 'idle', 1, **w)), ('spoon, strikes', t(hero.draw_spoon, 'slash', 1, **w)), ('jacket, cloth as napkin', t(hero.draw_napkin, 'idle', 1, **w)), ('at rest', t(hero.draw_napkin, 'rest')), ('cloth taken back', t(hero.draw_dinner, 'rest')), ('in a fight', t(hero.draw_dinner, 'slash', 1, **w))], [('jacket, cape as napkin', r(partner.draw_napkin, 'idle')), ('at rest', r(partner.draw_napkin, 'rest')), ('sits', r(partner.draw_napkin, 'sit')), ('cape taken back', r(partner.draw_dinner, 'rest')), ('in a fight', r(partner.draw_dinner, 'slash'))]], k=3, back=BACK, width=2600)


def small(act):
    """The lids, the stones, the patch as a thing and as they wear it, and what hangs in the galley afterwards."""
    import tin, gear, story_ships as S, hero, partner
    from PIL import Image
    sets, stones, patch, keep = {21: (('deck', 'lecture'), ('pyrite', 'calcite'), S.slate_cloth, S.half_pencil), 22: (('corridor',), ('celestine',), S.pillow_corner, S.feather_glass), 23: (('concord', 'table'), ('talc', 'sodalite'), S.half_napkin, S.second_bell)}[act]
    worn = {21: ('Blackboard cloth', 'Half a red pencil', S.riva('rest', 1, partner.draw_slate)), 22: ('Pillowcase', 'Feather in a jar', S.riva('rest', 1, partner.draw_feather)), 23: ('Half a napkin', 'The second bell', S.tau('rest', 1, hero.draw_towel))}[act]
    s = Stage(1760, 700); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); put = lambda im, x, y, k: s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y)
    for i, n in enumerate(sets): put(tin.lid(n), 20 + 620 * i, 20, 2); cap('the tin: ' + n, 320 + 620 * i, 288)
    for i, n in enumerate(stones): x = 1270 + 240 * i; put(gear.cut(n), x, 30, 6); put(gear.raw(n), x + 150, 50, 3); put(gear.cut(n), x + 160, 140, 1); cap(n.title(), x + 100, 200)
    put(patch()[0], 60, 370, 4); cap(worn[0], 170, 640); L = (S.riva('idle', 1, {21: partner.draw_slate, 22: partner.draw_feather}[act]) if act < 23 else S.tau('shoot', 2, hero.draw_towel, sheathed=False, bare=False)); [put(im, x - ox * 4, 640 - oy * 4, 4) for (im, ox, oy), x in ((worn[2], 500), (L, 800))]; cap('as they wear it', 640, 660); put(keep()[0], 1080, 340, 4); cap('in the galley: ' + worn[1], 1160, 660)
    if act == 23:
        for i, a in enumerate(S.place_cards_()): s.a[340 + 150 * i:460 + 150 * i, 1400:1660] = a
        cap('the place cards, before and after', 1530, 640)
    s.a = s.a.astype(np.float32); s.save(f'{OUT}/{act}-kleines.png', 1)
def small21(): small(21)
def small22(): small(22)
def small23(): small(23)


def shapes(act):
    """Everybody as a black shape: one has to know them all by it."""
    F = {21: (('Footnote', 'footnote', 'Longest Footnote'), ('Life Ring', 'lifering', 'Freshest Ring'), ('Chalk', 'chalk', 'Squeakiest Chalk'), ('The Dictionary', 'dictionary', 0), ('The Pointer', 'pointer', 0), ('Actually', 'actually', 0)), 22: (('Slipper', 'slipper', 'Left Slipper'), ('Draught', 'draught', 'Coldest Draught'), ('The Pillow', 'thepillow', 0)),
        23: (('Napkin Ring', 'napkinring', 'Tightest Ring'), ('Coaster', 'coaster', 'Cleanest Coaster'), ('Centerpiece', 'centerpiece', 'Tallest Centerpiece'), ('The Maitre', 'maitre', 0), ('The Toast', 'thetoast', 0), ('Agreeable', 'hostess', 0))}[act]
    line_up(f'{OUT}/{act}-silhouetten.png', [[(n, black(of(m))) for n, m, _ in F], [(l, black(of(m, big=1.))) for _, m, l in F if l] + [(n + ', big', black(of(m, 'raise', 3))) for n, m, _ in F]], k=2, back='a8c4d8', width=2700)
def shapes21(): shapes(21)
def shapes22(): shapes(22)
def shapes23(): shapes(23)


def friends():
    import story_ships as S; line_up(f'{OUT}/23-freunde.png', [[(f'{n}, {w}', S.friend(n, k)) for n in S.QUIET] for k, w in ((False, 'quiet'), (True, 'loud'))], k=2, back=BACK, width=1700)


# ---------------------------------------------------------------- a second in a fight

def icon_(name, stage=0, r=23.5):
    """The round picture of a skill, as the signs and pages show it."""
    import skills; im = np.asarray(skills.paint(__import__('skillicons_ships').PAINT, name, stage).convert('RGB')).astype(np.float32) / 255; yy, xx = np.mgrid[0:48, 0:48] - 23.5; return np.dstack([im, np.hypot(xx, yy) < r]).astype(np.float32)
def halo(s, i, col='ffd860'):
    import even; x = even.CENTERS[i]; yy, xx = np.mgrid[0:s.h, 0:s.w]; d = np.maximum(np.abs(xx - x), np.abs(yy - 388)); s.a[(d > 51) & (d < 56)] = hx(col); s.glow(x, 388, 190, 190, col, .45)


def scene_fight(place, foe, title, hp, ring=.5, extra=None, **kw): import sugar; s = sugar.fight(place, foe, title, hp, ring, extra=extra, **kw); s.a = s.a.astype(np.float32); return s


def fights21():
    def struck(s): yy, xx = np.mgrid[0:s.h, 0:s.w]; s.text('60', 420, 96, 'c8bcc8', 4, middle=True); s.a[(np.abs(yy - 112 + .18 * (xx - 420)) < 2.4) & (np.abs(xx - 420) < 30)] = hx('e84c70'); s.text('50', 486, 92, 'fff4dc', 5, middle=True)
    def aims(s): halo(s, 2, 'ff8ca8')
    sheet_of([scene_fight('emptydeck', of('lifering', 'hurt'), 'Life Ring', (120, .6, 90), .4, struck, him=tau('slash', 1)), scene_fight('lecture', of('dictionary', 'open', letter='L'), 'The Dictionary', (100, .7, 238), .6, lambda s: halo(s, 1)), scene_fight('lecture', of('pointer', 'aim'), 'The Pointer', (96, .5, 165), .5, aims)], '21-anzeigen')


def moves_(m, k): f = __import__(m).frames()[k]; return f if isinstance(f, dict) else f[0]


def fights22():
    import story_ships as S
    def down(s): r = np.random.default_rng(3); [s.sprite(*S.plume(int(r.integers(0, 12)) * 30, True), int(456 + r.uniform(-46, 46)), int(y), 2) for y in r.uniform(180, 288, 14)]
    def ours(s): r = np.random.default_rng(5); [s.sprite(*S.plume(int(r.integers(0, 12)) * 30, True), int(150 + r.uniform(-60, 60)), int(y), 2) for y in r.uniform(170, 288, 14)]
    sheet_of([scene_fight('corridor', of('thepillow', 'idle'), 'The Pillow', (100, 1., 330), .4), scene_fight('corridor', of('thepillow', 'hurt'), 'The Pillow', (90, .7, 230), .4, down, him=tau('final', 1)), scene_fight('corridor', of('thepillow', 'thin'), 'The Pillow', (74, .4, 130), .4, ours)], '22-anzeigen')


def fights23():
    import maitre
    def sign(s): x, y = maitre.spot(moves_('maitre', 'idle')); s.paint(np.kron(icon_('concord_spoon'), np.ones((1, 1, 1), np.float32)), int(456 + 2 * x) - 24, int(290 - 2 * y) - 24)
    def agree(s): halo(s, 1); import even; x = even.CENTERS[1]; [s.a.__setitem__((slice(318, 325), slice(x - 47 + 24 * i, x - 27 + 24 * i)), hx('ffd860' if i < 3 else '5c5670')) for i in range(4)]
    sheet_of([scene_fight('concord', of('napkinring', 'shield'), 'Napkin Ring', (110, .8, 120), .4, agree), scene_fight('concord', of('maitre', 'idle', sign=2.), 'The Maitre', (96, .6, 210), .5, sign), scene_fight('longtable', of('thetoast', 'speak1'), 'The Toast', (90, .5, 175), .7), scene_fight('tablehead', of('hostess', 'lost'), 'Agreeable', (80, .33, 130), None)], '23-anzeigen')


# ---------------------------------------------------------------- the skills

ICONS = {21: (('deck_word', 0, 'Long Word'), ('deck_word', 1, 'second'), ('deck_word', 2, 'third'), ('deck_sun', 0, 'Sun Deck'), ('deck_footnote', 0, 'Footnote'), ('deck_strike', 0, 'Cross Out'), ('lecture_chalk', 0, 'Chalk Dust'), ('lecture_glasses', 0, 'Glasses On'), ('lecture_potato', 0, 'Half a Potato'), ('lecture_answer', 0, 'Right Answer')),
    22: (('corridor_swing', 0, 'Pillow Swing'), ('corridor_swing', 1, 'second'), ('corridor_feathers', 0, 'Feather Fall'), ('corridor_feet', 0, 'Cold Feet'), ('corridor_seam', 0, 'Turquoise Seam'), ('corridor_door', 0, 'Shut the Door')),
    23: (('concord_spoon', 0, 'Wooden Spoon'), ('concord_spoon', 1, 'second'), ('concord_spoon', 2, 'third'), ('concord_coat', 0, 'Coat Check'), ('concord_nothanks', 0, 'No, Thank You'), ('concord_napkin', 0, 'Napkin Fold'), ('table_speech', 0, 'Long Speech'), ('table_salt', 0, 'Extra Salt'), ('table_glass', 0, 'Clink Clink'), ('table_breakfast', 0, 'Loud Breakfast'))}


def icons(act):
    """The skills as they stand in their round buttons, at three sizes, and in grey."""
    import skills; from shelf import grey; N = ICONS[act]; P = __import__('skillicons_ships').PAINT; s = Stage(186 * len(N), 330); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); Y, X = np.mgrid[0:s.h, 0:s.w]
    for i, (n, k, t) in enumerate(N):
        im = np.asarray(skills.paint(P, n, k).convert('RGB')).astype(np.float32) / 255; yy, xx = np.mgrid[0:48, 0:48] - 23.5; m = np.hypot(xx, yy) < 23.5
        for q, x, y in ((3, 94 + 186 * i, 100), (2, 60 + 186 * i, 262), (1, 146 + 186 * i, 262)): d = np.hypot(X - x, Y - y); s.a[d < 24 * q + 5] = hx(INK); s.a[np.abs(d - 24 * q - 1.5) < 1.5] = hx('ffb84c'); s.paint(np.kron(np.dstack([im, m]).astype(np.float32), np.ones((q, q, 1), np.float32)), x - 24 * q, y - 24 * q)
        s.a = s.a.astype(np.float32); s.text(t, 94 + 186 * i, 184, 'f0dcc8', 2, None, True)
    a = np.concatenate([s.a, grey(s.a)], 0); q = Stage(s.w, 660); q.a = a.astype(np.float32); q.save(f'{OUT}/{act}-skills.png', 1)
def icons21(): icons(21)
def icons22(): icons(22)
def icons23(): icons(23)


# ---------------------------------------------------------------- the maps and the planet

def side(a, name): s = Stage(640 * len(a), 392); s.a = np.concatenate([np.kron(np.clip(q, 0, 1), np.ones((2, 2, 1))) for q in a], 1).astype(np.float32); s.save(f'{OUT}/{name}.png', 1)
def map21():
    import chart, map_ships as m; side([m.paint(True, k) for k in (0, 1)], '21-karte'); t = Stage(1060, 380); t.a = np.zeros_like(t.a, dtype=np.float32) + hx('14142c')
    for p, x, name in ((chart.road(True), 130, 'The Smooth Road'), (chart.flotilla(), 400, 'Three Ships'), (chart.flotilla(True), 660, 'afterwards'), (chart.envelope(), 930, 'The Post Office')): t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, x, 212, 3); t.text(name, x, 346, 'f0dcc8', 2, None, True)
    t.save(f'{OUT}/21-planet.png', 2)
def map22(): import map_ships as m; side([m.corridor(True), m.corridor(False, 1)], '22-karte'); side([m.paint(True, 2)], '22-karte-danach')
def map23(): import map_ships as m; side([m.concord(), m.concord(True)], '23-karte'); side([m.paint(True, 3)], '23-karte-danach')


JOBS = dict(fights21=fights21, fights22=fights22, fights23=fights23, small21=small21, small22=small22, small23=small23, shapes21=shapes21, shapes22=shapes22, shapes23=shapes23, friends=friends, clothes22=clothes22, clothes23=clothes23, map21=map21, map22=map22, map23=map23, icons21=icons21, icons22=icons22, icons23=icons23, places21=places21, places22=places22, places23=places23, foes21=foes21, bosses21=bosses21, foes22=foes22, bosses22=bosses22, foes23=foes23, maitre=maitre, toasting=toasting, host=host)
def one(n):
    if ':' in n: act, k = n.split(':'); still(int(act), k)
    else: JOBS[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS) + ['stills21', 'stills22', 'stills23']; from story_ships import SCENES
    acts = [int(q[6:]) for q in L if q.startswith('stills')]; L = [q for q in L if not q.startswith('stills')] + [f'{a}:{k}' for a in acts if a in SCENES for k in SCENES[a]]
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
    [sheet(a) for a in {*acts, *(int(q.split(':')[0]) for q in L if ':' in q)} if a in SCENES]
