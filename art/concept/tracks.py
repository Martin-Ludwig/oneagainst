"""Concept drawings of the acts 25 to 28 (SPOILER for Martin): python3 art/concept/tracks.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import gear, passage, story_evenfield, sugar
from clock import disc, drum
from raster import hexc, rot, slab
from august import line_up
from passage import INK, finish, grey, of, riva as riva_, tau as tau_
from sugar import glyph
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/tracks'
BACK = 'a8b4cc'
tau, riva = functools.partial(tau_, look='snow'), functools.partial(riva_, look='snow')
black = lambda q: (np.where(np.array(q[0])[..., 3:] > 0, np.array([24, 28, 52, 255], np.uint8), 0).astype(np.uint8), *q[1:])


def sheet_of(a, name): passage.OUT = OUT; passage.sheet_of(a, name)


def blank(w, h): s = Stage(w, h); s.a = np.zeros_like(s.a, dtype=np.float32) + hx('3c3454'); return s
def lay(s, im, x, y, k): s.paint(np.kron(np.asarray(im).astype(np.float32) / 255, np.ones((k, k, 1), np.float32)), x, y); s.a = s.a.astype(np.float32)
def label(s, t, x, y): s.text(t, x, y, 'f0dcc8', 2, None, True)


# ---------------------------------------------------------------- the figures

P = (('at rest', 'idle', 0), ('strike, start', 'wind', 2), ('strike', 'slash', 0), ('big, start', 'raise', 3), ('big', 'final', 1), ('hit', 'hurt', 0), ('beaten', 'down', 3)); USUAL = P[1:]
def rows(foes, name, width=2500, own=None): line_up(f'{OUT}/{name}.png', [[(n if t == 'at rest' else t, of(m, a, i)) for t, a, i in P] + [(t, of(m, a, i)) for t, a, i in (own or {}).get(m, ())] + ([(lead, of(m, big=1.))] if lead else []) for n, m, lead in foes], k=2, back=BACK, width=width)
def boss(name, m, own, width=2300, usual=USUAL): line_up(f'{OUT}/boss-{m}.png', [[(name, of(m))] + [(t, of(m, a, i)) for t, a, i in own], [(t, of(m, a, i)) for t, a, i in usual]], k=2, back=BACK, width=width)
def shapes_(names, name): line_up(f'{OUT}/{name}.png', [[(n, black(of(m))) for n, m in names]], k=2, back=BACK, width=1700)


BOTTLE = (('Tweezers', 'tweezers', 'Finest Tweezers'), ('Glue Pot', 'gluepot', 'Stickiest Pot'))
def foes25(): rows(BOTTLE, 'gegner', 2100)
def finnick(): boss('Finnick', 'finnick', [('takes the rope', 'reach', 2), ('he builds', 'build', 1), ('cross', 'cross', 1), ('it is finished', 'done', 0)], 2700)
def shapes25(): shapes_([(n, m) for n, m, _ in BOTTLE] + [('Finnick', 'finnick')], 'silhouetten')

def at(place, foe, far=None): import story; return sugar.two(story.place(place, rays=.35, **({'far': far} if far else {})), him=tau(), her=riva(), foe=foe)
def places25(): sheet_of([at('bottleneck', of('tweezers')), at('bottleneck', of('gluepot'), 'bottleneck_far_1'), at('bottleneck', of('finnick', 'build', 1), 'bottleneck_far_2'), at('bottleneck', of('finnick', 'done', 0), 'bottleneck_far_3')], 'ort-vier-stufen')


def sets(which, name): import skillicons_tracks as K; sugar.round_icons(K.OWN, [(i, n, t) for i, n, t in SKILLS if i.split('_')[0] in which], f'{OUT}/{name}.png')
SKILLS = [('tallorder_paddle', 0, 'Bread Paddle'), ('tallorder_paddle', 1, 'Turned Over'), ('tallorder_butter', 0, 'Bread and Butter'), ('tallorder_push', 0, 'All Together'), ('tallorder_door', 0, 'Open Door'), ('tallorder_wave', 0, 'Big Wave'), ('tallorder_thumb', 0, 'Under the Thumb'), ('lamps_hook', 0, 'Mooring Hook'), ('lamps_hook', 1, 'Made Fast'), ('lamps_sugar', 0, 'Two Sugars'), ('lamps_ice', 0, 'Thin Ice'), ('lamps_lantern', 0, 'Boat Lantern'), ('lamps_cup', 0, 'Another Cup'), ('lamps_foghorn', 0, 'Foghorn'), ('carfour_oil', 0, 'Drop of Oil'), ('carfour_slippers', 0, 'Soft Slippers'), ('carfour_squeak', 0, 'Squeak'), ('carfour_rack', 0, 'Luggage Rack'), ('carnine_thermos', 0, 'Shared Thermos'), ('carnine_seat', 0, 'Window Seat'), ('carnine_brake', 0, 'Hand Brake'), ('carnine_express', 0, 'Night Express'), ('bottleneck_tweezers', 0, 'Fine Tweezers'), ('bottleneck_tweezers', 1, 'Again'), ('bottleneck_tweezers', 2, 'Got It'), ('bottleneck_plaster', 0, 'Sticky Plaster'), ('bottleneck_anchor', 0, 'Tiny Anchor'), ('bottleneck_cork', 0, 'Cork Pop'), ('bottleneck_glass', 0, 'Behind Glass'), ('bottleneck_stool', 0, 'Quiet Stool')]
def icons25(): sets(('bottleneck',), 'skills')


def world():
    """The one map of the four acts, with a picture for every step, and the planet on the star chart."""
    import map_tracks as m, chart; s = blank(1960, 1270)
    for i in range(5): a = m.paint(True, i + 1); lay(s, np.dstack([np.clip(a, 0, 1) * 255, np.full(a.shape[:2], 255.)]), 650 * (i % 3), 430 * (i // 3), 2); label(s, ('tracks_1, act 25', 'tracks_2, act 26', 'tracks_3, act 27', 'tracks_4, act 28', 'tracks_5, afterwards')[i], 650 * (i % 3) + 320, 430 * (i // 3) + 400)
    for i, n in enumerate(('tracks', 'tracks_1', 'tracks_2', 'tracks_3')): im = chart.PLANETS[n](); lay(s, im, 120 + 440 * i, 880, 3); label(s, n, 120 + 440 * i + im.shape[1] * 3 // 2, 1240)
    s.save(f'{OUT}/karte-und-planet.png', 1)


STONES = dict(amazonite=(gear.ramp('0c4850', '1c8080', '40b8ac', 'b8f4e4', 'fcfffc'), .2), prehnite=(gear.ramp('3c5c44', '6c9470', 'a0c89c', 'd0e8c0', 'f0fce4'), .12), labradorite=(gear.ramp('1c2430', '34505c', '2c8c94', '6cd0c0', '586878'), .3), jet=(gear.ramp('08080c', '14141c', '24242e', '3c3c4a', '5c5c6c'), .05), **{'smoky quartz': (gear.ramp('2c1c18', '5c4034', '946c54', 'd0ac8c', 'fcecd8'), .8)})
def small(lids, stones, things, name='kleines'):
    """The lids, the stones, and what one finds."""
    import tin; gear.MATS |= STONES; n = max(len(lids) + len(stones), 1); s = blank(max(640 * len(lids) + 330 * len(stones), 330 * len(things)) + 20, 640)
    for i, (k, t) in enumerate(lids): im = Image.fromarray(tin.lid(k)); lay(s, im.resize((im.width * 2, im.height * 2), 0), 10 + 640 * i, 10, 1); label(s, t, 320 + 640 * i, 290)
    for i, (k, t) in enumerate(stones): x = 640 * len(lids) + 330 * i + 20; lay(s, gear.cut(k), x, 40, 8); lay(s, gear.raw(k), x + 200, 130, 4); label(s, t, x + 150, 290)
    for i, (im, t, k) in enumerate(things): lay(s, im, 330 * i + 165 - im.shape[1] * k // 2, 600 - im.shape[0] * k, k); label(s, t, 330 * i + 165, 620)
    s.save(f'{OUT}/{name}.png', 1)


def small25():
    import story_bottle as S, scene_bottle as B
    def sail(c): [c.tube([(x, 34 - 1.2 * abs(x) * .2, 0), (x, 18, 2.4), (x, 4 + 1.4 * np.sin(x / 4), 3)], [2.6], 'sail', new=x == -15) for x in range(-15, 17, 3)]; [c.mark((sx, y, 6), hexc('c87848'), 4) for sx in (-15, 15) for y in np.arange(6, 32, 2.5)]
    def cork(c, door=False): c.hull((0, 18, 0), drum(17, 15, 26, 18), 'corkm'); door and (c.hull((0, 13, 16.4), slab(6, 11, 1, 1), 'teal'), c.blob((3.4, 13, 18), 1.3, 'gold'))
    lid_ = lambda f, *a: story_evenfield.made(52, 46, lambda c: f(c, *a), -8, 18, 6)[0]
    small([('bottleneck', 'Bottleneck')], [('labradorite', 'Labradorite')], [(lid_(sail), 'Tiny sail', 4), (S.stool_()[0], 'One of the stools', 4), (lid_(cork), 'The cork', 4), (lid_(cork, True), 'after the run: a door', 4)] + [(B.ship(i, .8, i > 0, i == 3)[0], f'ship, {i} parts', 1) for i in range(4)])


def still(mod, name, title): m = __import__(mod); getattr(m, name)().save(f'{OUT}/szene-{title}.png', 2)
def scenes(mod, act): m = __import__(mod); return {f'{act}_{n}': functools.partial(still, mod, n, f'{i + 1:02d}-{t}') for i, (n, t) in enumerate(m.SCENES.items())}


TRAIN = (('Tea Trolley', 'teatrolley', 'Shyest Trolley'), ('Sleep Mask', 'sleepmask', ''), ('Snore', 'snoreling', 'Deepest Snore'))
def foes26(): rows(TRAIN, 'gegner', 2500, dict(sleepmask=[('shield', 'guard', 0)]))
def door(): boss('The Squeaky Door', 'squeakydoor', [('it trembles', 'tremble', 0), ('it opens', 'open', 1), ('open', 'ajar', 0), ('with oil', 'soft', 1)], 2700)
def conductor(): boss('The Conductor', 'conductor', [('he dodges', 'dodge', 2), ('he tucks in', 'tuck', 0), ('too loud', 'ears', 0), ('he writes', 'write', 0)], 2900)
def shapes26(): shapes_([(n, m) for n, m, _ in TRAIN] + [('The Squeaky Door', 'squeakydoor'), ('The Conductor', 'conductor')], 'silhouetten')


def bubble(s, kind, x, y):
    """Over the foe: what comes next. A small claw for a strike, a star for the big move, a shield."""
    yy, xx = np.mgrid[0:s.h, 0:s.w]; X, Y = (xx // 2 * 2 + 1. - x), (yy // 2 * 2 + 1. - y); put = lambda m, c: s.a.__setitem__(m, hx(c)); r = np.hypot(X, Y); tail = (np.abs(X) < 9 - (Y - 16) * .8) & (Y > 14) & (Y < 28); put((r < 25) | ((np.abs(X) < 12 - (Y - 16) * .8) & (Y > 14) & (Y < 32)), INK); put((r < 22) | tail, 'fcf4e0')
    if kind == 'strike':
        for k in (-7, 0, 7): m = (np.abs(X - k + Y * .45) < 2.6 - np.abs(Y) * .10) & (np.abs(Y) < 14); put(m, '4c5c90')
    elif kind == 'big': a = np.arctan2(Y, X); q = r < 9 + 7 * np.abs(np.cos(a * 4)) ** 3; put(q, 'e09020'); put(r < 7, 'fce488')
    else: w = np.where(Y < 2, 12, 12 * np.sqrt(np.clip(1 - ((Y - 2) / 15) ** 2, 0, 1))); m = (np.abs(X) < w) & (Y > -12) & (Y < 17); put(m, '2c7480'); put(m & (X < 0), '5cb4b0'); put(m & (np.abs(X) < 1.6), 'fcf4e0')
    s.a = s.a.astype(np.float32)


def carriage(place, foe, who=('idle',) * 3, far=None, hint=None, row=True, him=None):
    """The sleepers sit behind the two fighters. In the tunnel nobody sees them."""
    import story; s = story.place(place, rays=.35, **({'far': far} if far else {})); s.a = s.a.astype(np.float32)
    if far and 'tunnel' in far: s.a = (s.a * np.array([.50, .52, .74])).astype(np.float32); s.glow(210, 150, 240, 260, 'ffd890', .30)
    if row:
        import sleepers; s.sprite(*sleepers.bank(), 300, 232, 1, tint=np.array([.80, .84, .96], np.float32))
        for i, w in enumerate(who): s.sprite(*of('sleepers', w, i, kind=i), 250 + 48 * i, 226, 1, tint=np.array([.86, .90, 1.0], np.float32))
    s = sugar.two(s, him=him or tau(), her=riva(), foe=foe); s.a = s.a.astype(np.float32); hint and bubble(s, hint[0], 456, hint[1]); return s


Z, A_, S_ = 'idle', 'awake', 'hiss'
def places26(): sheet_of([carriage('carfour', of('teatrolley'), hint=('strike', 90)), carriage('carfour', of('squeakydoor'), (A_, Z, Z)), carriage('carnine', of('conductor'), (A_, A_, Z)), carriage('carnine', of('conductor', 'raise', 3), far='carnine_tunnel_far', row=False)], 'orte')
def rule26(): sheet_of([carriage('carfour', of('snoreling'), hint=('big', 70)), carriage('carfour', of('sleepmask', 'hurt'), (A_, A_, Z), him=tau('slash', 1)), carriage('carfour', of('sleepmask'), (S_, S_, S_)), carriage('carnine', of('conductor', 'tuck', 1), (A_, A_, A_))], 'regel-schlaefer')
def sleeping(): line_up(f'{OUT}/schlaefer.png', [[(t, of('sleepers', a, i, kind=k)) for k in range(3) for t, a, i in (('asleep', Z, 2), ('awake', A_, 0), ('hisses', S_, 0))]], k=2, back=BACK, width=1700)


def icons26(): sets(('carfour', 'carnine'), 'skills')
def one(kind): q = Stage(72, 68); q.a = np.zeros_like(q.a, dtype=np.float32) + hx('344070'); bubble(q, kind, 36, 32); return np.dstack([q.a.clip(0, 1) * 255, np.full((68, 72), 255.)])
def bubble26(): s = blank(1960, 330); [(lay(s, one(k), 60 + 650 * i, 10, 4), label(s, t, 210 + 650 * i, 300)) for i, (k, t) in enumerate((('strike', 'a hit'), ('big', 'a big hit'), ('shield', 'a shield')))]; s.save(f'{OUT}/naechster-zug.png', 1)


def midnight26():
    import map_tracks as m; chart_dir = os.path.dirname(m.__file__); s = blank(1300, 440); green = np.asarray(Image.open(f'{chart_dir}/../assets/map_green.png').convert('RGBA'))[:196].astype(float); lay(s, green, 0, 0, 2); lay(s, m.neon_asleep(green), 650, 0, 2); label(s, 'before', 320, 415); label(s, 'from the end of act 26', 970, 415); s.save(f'{OUT}/karte-midnight.png', 1)


def small26():
    import story_carriage as S; m = lambda w, h, f, yaw=-10, oy=8: story_evenfield.made(w, h, f, yaw, 14, oy)[0]
    def pin(c): c.hull((0, 14, 0), drum(12, 3.4, 16), 'copper'); c.hull((0, 27.4, 0), drum(1.8, 6, 18), 'gold'); c.hull((0, 25, 0), drum(.6, 4.4, 18), 'copper'); c.mark((-1.4, 19, 5), hexc('fff8dc'), 4); c.mark((-1.4, 14, 5), hexc('fff8dc'), 4)
    small([('carfour', 'Car Four'), ('carnine', 'Car Nine')], [('jet', 'Jet'), ('smoky quartz', 'Smoky Quartz')], [(m(30, 40, pin), 'Hinge pin', 5), (S.paper_(('Reserved', 'for W.'), 128, 66, 'f8ecd0'), 'Window seat sign', 2), (S.paper_(('No trumpets', 'No crisps', 'No good news'), 190, 100, 'f8ecd0'), 'Forbidden sounds, first run', 2), (S.paper_(('No trumpets', 'No crisps', 'No good news'), 190, 128, 'f8ecd0', 'Tau'), 'from the second run', 2), (S.two_pillows(), 'Passenger with two pillows', 3), (np.dstack([S.timetable().a.clip(0, 1) * 255, np.full((220, 300), 255.)]), 'Souvenir beside the hatch', 1)])


ICE = (('Lantern Fish', 'lanternfish', 'Brightest Fish'), ('Bollard', 'bollard', 'Firmest Bollard'))
def foes27(): rows(ICE, 'gegner', 2300, dict(bollard=[('shield', 'guard', 0)]))
def tusk(): boss('Old Tusk', 'oldtusk', [('hand on the table', 'table', 1), ('before the chair', 'before', 0), ('snow on him', 'shaken', 0), ('he shakes it off', 'shaken', 2), ('he laughs', 'laugh', 0), ('he tells', 'tells', 1), ('he drinks', 'sips', 0)], 2700)
def girl(): line_up(f'{OUT}/hafenmaedchen.png', [[('Harbour girl', of('harbourgirl')), ('she talks', of('harbourgirl', 'talk', 1)), ('glad', of('harbourgirl', 'glad', 1)), ('quietly', of('harbourgirl', 'whisper', 0))]], k=2, back=BACK, width=1100)
def shapes27(): shapes_([(n, m) for n, m, _ in ICE] + [('Old Tusk', 'oldtusk')], 'silhouetten')

def places27(): sheet_of([at('lamps', of('lanternfish')), at('lamps', of('bollard'), 'lamps_far_1'), at('lamps', of('oldtusk', 'before', 0)), on_the_ground()], 'ort-lamps')


def on_the_ground():
    """The fight is over: the two of them sit in the snow, and the chair stays free."""
    import story; s = story.place('lamps', rays=.35, far='lamps_far_1'); return sugar.two(s, him=tau('sit', 0), her=riva('sit', 0), foe=of('oldtusk', 'tells', 1))


def icons27(): sets(('lamps',), 'skills')
def small27():
    import story_harbour as S, scene_harbour as B; m = lambda w, h, f, yaw=-10, oy=8: story_evenfield.made(w, h, f, yaw, 14, oy)[0]
    def bag(c): c.hull((0, 9, 0), slab(8, 9, 2, 2), 'whisk'); c.hull((0, 18, 0), slab(5, 2, 1.6, .6), 'whisk'); c.tube([(0, 19, 0), (3, 27, 0), (13, 29, 0), (17, 22, 0)], [.7], 'creamw'); c.hull((19, 18, 0), slab(4, 5, .6, .6), 'creamw'); c.hull((19, 18, .8), slab(2, 2, .4, .4), 'teal')
    small([('lamps', 'Lamp Harbour')], [('prehnite', 'Prehnite')], [(m(56, 44, bag), 'Tea bag, dried carefully', 5), (S.prop(B.post, 1)[0], 'A lamp', 3), (S.prop(B.cosy, 1)[0], 'after the run: every lamp', 3), (S.chair_()[0], 'His chair', 3), (S.little()[0], 'little Hopper minds a lamp', 3)])


ELBOW = (('Shoehorn', 'shoehorn', 'Longest Shoehorn'), ('Doorstep', 'doorstep', 'Proudest Doorstep'))
def foes28(): rows(ELBOW, 'gegner', 2300, dict(doorstep=[('shield', 'guard', 0)]))
def hand(): boss('Little', 'little', [('a small move', 'one', 0), ('two fingers', 'two', 0), ('a big move', 'flat', 0), ('he waves', 'wave', 1), ('and back', 'wave', 3), ('he forgets it', 'forgot', 0), ('it tickles', 'tickle', 0), ('and again', 'tickle', 1)], 2500)
def shapes28(): shapes_([(n, m) for n, m, _ in ELBOW] + [('Little', 'little')], 'silhouetten')


def places28(): sheet_of([at('tallorder', of('shoehorn')), at('tallorder', of('little', 'one', 0), 'tallorder_far_1'), at('tallorder', of('little', 'wave', 1), 'tallorder_far_2'), at('tallorder', of('little', 'tickle', 0), 'tallorder_far_3')], 'ort-vier-stufen')


def icons28(): sets(('tallorder',), 'skills')
def small28():
    import story_giant as S, scene_giant as B; m = lambda w, h, f, yaw=-10, oy=8: story_evenfield.made(w, h, f, yaw, 14, oy)[0]
    def fluff(c): c.new(); [c.blob((x, y, z), r, 'liner', new=False) for x, y, z, r in ((0, 13, 0, (17, 11, 12)), (-13, 9, 3, (9, 7, 8)), (13, 10, 2, (10, 8, 8)), (4, 22, 0, (9, 6, 7)))]; [c.tube([(9 * np.cos(a) + 2, 13 + 6 * np.sin(a), 12), (23 * np.cos(a), 13 + 16 * np.sin(a), 6), (25 * np.cos(a + .3), 13 + 18 * np.sin(a + .3), 3)], [2.6, 1.6, .6], 'liner', new=False) for a in np.arange(0, 6.2, .52)]; c.tube([(-6, 15, 13), (2, 18, 14), (8, 12, 13)], [.7], 'gold')
    small([('tallorder', 'Tall Order')], [('amazonite', 'Amazonite')], [(m(60, 48, fluff), 'Pocket fluff', 4), (S.prop(B.ladder, 1)[0], 'A ladder up to an ear', 3), (S.prop(B.ladder, 1, True)[0], 'after the run: a small one', 3), (S.prop(B.tub, 1)[0], 'All the butter', 4), (S.hat_im()[0], 'One of the hats', 5)])


ACTS = {'28': [icons28, small28, places28, foes28, hand, shapes28], '27': [icons27, small27, places27, foes27, tusk, girl, shapes27], '26': [icons26, bubble26, midnight26, small26, foes26, door, conductor, shapes26, sleeping, places26, rule26], '25': [foes25, finnick, shapes25, places25, icons25, world, small25]}
STILLS = {'28': 'story_giant', '27': 'story_harbour', '26': 'story_carriage', '25': 'story_bottle'}
JOBS = {f.__name__: f for q in ACTS.values() for f in q}
for a_, m_ in STILLS.items(): JOBS |= scenes(m_, a_)


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); want = []
    for a in sys.argv[2:]: want += [f.__name__ for f in ACTS[a]] + [n for n in JOBS if n.startswith(a + '_')] if a in ACTS else [a]         # an act by its number, or one picture by its name
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n)
