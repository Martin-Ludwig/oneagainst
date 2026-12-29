"""Concept drawings of the acts 29 to 33 (SPOILER for Martin): python3 art/concept/quiet.py <folder> <act or picture ...>"""
import tracks
from tracks import *

K_ = 'inside'
SETS = {'29': 'skillicons_inside', '30': 'skillicons_slice', '31': 'skillicons_alone', '32': 'skillicons_gong', '33': 'skillicons_chair'}


def sets(act, which, name, extra=()): K = __import__(SETS[act]); sugar.round_icons(K.OWN, [(i, n, t) for i, n, t in SKILLS if i.split('_')[0] in which], f'{OUT}/{name}.png')
SKILLS = [('carpet_beater', 0, 'Carpet Beater'), ('carpet_beater', 1, 'Once More'), ('carpet_beater', 2, 'Clean'), ('carpet_bottle', 0, 'Hot Bottle'), ('carpet_coat', 0, 'Quilted Coat'), ('carpet_snuffer', 0, 'Candle Snuffer'), ('carpet_story', 0, 'Endless Story'),
          ('costumes_patch', 0, 'Sewn Patch'), ('costumes_hanger', 0, 'Hanger Throw'), ('costumes_disguise', 0, 'Old Disguise'), ('costumes_hat', 0, 'Top Hat'), ('dressed', 0, 'in a costume'), ('porch_ears', 0, 'Ear Scratch'), ('porch_umbrella', 0, 'Wet Umbrella'), ('porch_gap', 0, 'Door Gap'), ('porch_tail', 0, 'Long Tail')]


def world(name, first, title, more=()):
    """The map with a picture for every step, and the planet on the star chart."""
    import chart, acts; pics = [first(*q) for q, _ in title]; s = blank(1300, 440 * ((len(pics) + 1) // 2) + 330)
    for i, (a, (_, t)) in enumerate(zip(pics, title)): lay(s, np.dstack([np.clip(a, 0, 1) * 255, np.full(a.shape[:2], 255.)]), 650 * (i % 2), 440 * (i // 2), 2); label(s, t, 650 * (i % 2) + 320, 440 * (i // 2) + 415)
    y = 440 * ((len(pics) + 1) // 2)
    for i, n in enumerate(name): im = chart.PLANETS[n](); lay(s, im, 120 + 440 * i, y, 2); label(s, n, 120 + 440 * i + im.shape[1], y + 300)
    s.save(f'{OUT}/karte-und-planet.png', 1)


# ---------------------------------------------------------------- the house of Aunt Winter

HOUSE = (('Hot Water Bottle', 'waterbottle', 'Warmest Bottle'), ('Tea Cosy', 'teacosy', ''), ('Coat Hanger', 'coathanger', 'Widest Hanger'), ('Costume 212', 'costume212', 'Bravest Costume'), ('Umbrella Stand', 'umbrellastand', 'Fullest Stand'))
def foes29(): rows(HOUSE, 'gegner', 2300, dict(teacosy=[('shield', 'shield', 0)], umbrellastand=[('shield', 'shield', 0)], costume212=[('bows', 'bow', 0)]))
def chair29(): import armchair; boss('The Armchair', 'armchair', [('tells', 'tells', 1), ('tells', 'tells', 3), ('they sit', 'hosts', 1)], 2500)
def doll29(): boss("The Tailor's Doll", 'tailorsdoll', [('measures', 'measures', 0), ('dresses them', 'dresses', 0), ('and again', 'dresses', 1)], 2500)
def dog29(): line_up(f'{OUT}/boss-sausage.png', [[('Sausage', of('sausage')), ('a wave, 1', of('sausage', 'wave', 1)), ('a wave, 2', of('sausage', 'wave', 3)), ('and at his tail', of('sausage', 'wave', 7))], [('the tail strikes', of('sausage', 'strike', 1)), ('he wags', of('sausage', 'wag', 0)), ('big, start', of('sausage', 'raise', 3)), ('big', of('sausage', 'final', 1))], [('hit', of('sausage', 'hurt')), ('lies down', of('sausage', 'down', 3)), ('his front half', of('sausage', 'front', 0)), ('his back half', of('sausage', 'back', 0))]], k=2, back=BACK, width=2900)
def aunt29(): line_up(f'{OUT}/aunt-winter.png', [[('Aunt Winter', of('auntwinter')), ('both paws at the door', of('auntwinter', 'hold', 0)), ('and she leans', of('auntwinter', 'hold', 1)), ('one cold paw', of('auntwinter', 'paw', 0)), ('a blanket flies', of('auntwinter', 'slash', 0))]], k=2, back=BACK, width=2500)
def shapes29(): shapes_([(n, m) for n, m, _ in HOUSE], 'silhouetten'); shapes_([('The Armchair', 'armchair'), ("The Tailor's Doll", 'tailorsdoll'), ('Sausage', 'sausage'), ('Fenna', 'fenna')], 'silhouetten-bosse')


def fenna():
    """Her reference sheet: from four sides, what she does, and the colors."""
    line_up(f'{OUT}/fenna.png', [[(t, of('fenna', turn=a)) for t, a in (('Fenna', 0), ('from the front', 20), ('from the side', -45), ('from behind', 180))] + [('beside Tau', tau()), ('and Riva', riva())],
        [('talks', of('fenna', 'talk', 1)), ('shouts', of('fenna', 'shout', 0)), ('rings', of('fenna', 'ring', 0)), ('glad', of('fenna', 'glad', 1)), ('drives', of('fenna', 'drive', 0)), ('cross', of('fenna', 'cross', 0)), ('tucked in', of('fenna', 'tucked', 0))]], k=3, back=BACK, width=2300)


def warm(s, n):
    """One, two or three blankets lie on both of them."""
    k = ('', 'one', 'two', 'three')[n]
    if n: s.sprite(*of('bedding', k), 112, 280, 2); s.sprite(*of('bedding', k), 184, 288, 2)
def fight29(place, foe, n=0, far=None, over=None, extra=None, him=None, her=None):
    import story; s = story.place(place, rays=.35, **({'far': far} if far else {})); s = sugar.two(s, him=him or tau(), her=her or riva(), foe=foe); s.a = s.a.astype(np.float32); warm(s, n); over and s.sprite(*of('bedding', *over[:2]), *over[2:], 2); extra and extra(s); s.a = s.a.astype(np.float32); return s


def places29(): sheet_of([fight29('carpet', of('waterbottle')), fight29('costumes', of('costume212')), fight29('porch', of('sausage')), fight29('halfopen', of('auntwinter', 'hold', 0))], 'orte')
def rule29(): sheet_of([fight29('carpet', of('teacosy'), 1), fight29('carpet', of('waterbottle'), 2, over=('fly', 1, 330, 262)), fight29('costumes', of('coathanger'), 3), fight29('porch', of('waterbottle'), 1, over=('over', 1, 456, 316))], 'regel-decken')


def seated(s):
    import armchair, hero, partner; s.sprite(*armchair.stool(), 150, 298, 2)
    s.sprite(partner.draw_snow(partner.stills()['sit'] | dict(tool=False))[0], partner.OX, partner.H - partner.OY, 110, 262, 2); s.sprite(hero.draw_snow(hero.stills()['sit'] | dict(axe=False, sheathed=True, bare=True))[0], hero.OX, hero.H - hero.OY, 188, 264, 2)
def on_the_seat():
    import story; s = story.place('carpet', rays=.35); s.a = s.a.astype(np.float32); s.sprite(*of('armchair', 'hosts', 1), 456, 290, 2); seated(s); s.a = s.a.astype(np.float32); return s


def button(s, x, y, im, ring, key=None): S_ = im.shape[0]; yy, xx = np.mgrid[0:480, 0:640]; d = np.hypot(xx - x, yy - y); s.a[d < 37] = hx('241c34'); s.a[d < 35] = hx(ring); s.a = s.a.astype(np.float32); lay(s, im, int(x - S_ / 2), int(y - S_ / 2), 1)
def buttons_(s, dressed):
    """The four buttons keep their place, the color of their rim and their key. Only the picture is another one."""
    import skillicons_inside as K
    for i, (n, ring) in enumerate((('carpet_story', 'e8b050'), ('carpet_coat', '70b8d0'), ('costumes_hanger', '70b8d0'), ('carpet_bottle', '80c880'))): button(s, 92 + 152 * i, 404, face_of(K, 'dressed' if dressed else n), ring)
def face_of(K, n):
    import skills; im = skills.paint(K.OWN, n, 0).convert('RGB').resize((66, 66), Image.LANCZOS); yy, xx = np.mgrid[0:66, 0:66] - 32.5; return np.dstack([np.asarray(im).astype(float), 255. * (np.hypot(xx, yy) < 33)])


def door_bar(s, n):
    """Four steps of the door: what is open is bright. While it cannot close, a wedge lies below."""
    for i in range(4): x = 150 + 38 * i; s.a[44:66, x:x + 30] = hx('241c34'); s.a[46:64, x + 2:x + 28] = hx('d8ecff' if i < n else '5c4c74'); s.a[46:50, x + 2:x + 28] = hx('ffffff' if i < n else '7c6c94')
def tail_bar(s, full, wave):
    """His back end has a bar of its own, above the tail. The wave runs below him as a bright spot."""
    s.a[128:144, 372:500] = hx('241c34'); s.a[131:141, 375:497] = hx('4c3c50'); s.a[131:141, 375:375 + int(122 * full)] = hx('e8a868'); s.a[131:134, 375:375 + int(122 * full)] = hx('fcd8a0')
def bosses29(): sheet_of([on_the_seat(), fight29('costumes', of('tailorsdoll', 'dresses', 0), extra=lambda s: buttons_(s, False)), fight29('costumes', of('tailorsdoll'), extra=lambda s: buttons_(s, True))], 'bosse-1'); sheet_of([fight29('porch', of('sausage', 'wave', 3), 1, extra=lambda s: tail_bar(s, .7, .4)), fight29('porch', of('sausage', 'strike', 1), 1, extra=lambda s: tail_bar(s, 0, 0)), fight29('porch', of('sausage', 'wag', 0), far='porch_far_1')], 'bosse-2'); sheet_of([fight29('halfopen', of('auntwinter', 'hold', i % 2), far='halfopen_far' + (f'_{i}' if i else ''), extra=lambda s, i=i: door_bar(s, i)) for i in (0, 1, 2, 3, 4)], 'finale-fuenf-tueren')


def icons29(): sets('29', ('carpet', 'costumes', 'dressed'), 'skills-1'); sets('29', ('porch',), 'skills-2')
def map29(): import map_inside as m; world(('inside', 'inside_1'), m.paint, (((True, False), 'inside'), ((True, True), 'inside_1, after the finale')))
def asleep29():
    """The map of Highbough while the whole village is locked: a cap of snow, a door, and in front of it somebody long."""
    import map as m, map_peak; here = os.path.dirname(m.__file__); g = np.asarray(Image.open(f'{here}/../assets/map_green.png').convert('RGBA'))[:196].astype(float); M = m.Map(); M.a = g[..., :3] / 255.; x, y = m.PLACES['highbough']; M.put(map_peak.snowed_in(), x, y + 8); s = blank(1300, 440); lay(s, g, 0, 0, 2); lay(s, np.dstack([M.a * 255, np.full(M.a.shape[:2], 255.)]), 650, 0, 2); label(s, 'before', 320, 415); label(s, 'until the end of act 33', 970, 415); s.save(f'{OUT}/karte-highbough.png', 1)


STONES |= {'charoite': (gear.ramp('2c1850', '583090', '8c5cc4', 'c49cec', 'f4e4ff'), .22), "cat's eye": (gear.ramp('5c3c0c', '9c6c18', 'd8a430', 'f8dc78', 'ffffe0'), .5), 'snow quartz': (gear.ramp('8c94b0', 'b8c0d8', 'dce0ec', 'f4f6fc', 'ffffff'), .12)}


# ---------------------------------------------------------------- the bridge that is made of cake

CAKE = (('Cake Fork', 'cakefork', 'Sharpest Fork'), ('Doily', 'doily', 'Whitest Doily'))
def foes30(): rows(CAKE, 'gegner', 2300, dict(doily=[('shield', 'shield', 0)]))
def nibs30(): boss('Nibs', 'nibs', [('she hides', 'hides', 0), ('and looks through', 'peeps', 0), ('startled', 'startled', 0), ('she is sorry', 'sorry', 0), ('one paw down', 'onepaw', 0), ('glad', 'glad', 0)], 2700)
def shapes30(): shapes_([(n, m) for n, m, _ in CAKE] + [('Nibs', 'nibs')], 'silhouetten')
def places30(): sheet_of([fight29('cakebridge', of('cakefork')), fight29('cakebridge', of('nibs')), fight29('cakebridge', of('nibs', 'peeps', 0)), fight29('cakebridge', of('nibs', 'sorry', 0))], 'ort')


def cut_out(paint, box):
    """What is painted straight onto a still, cut out: once on black and once on white, and the difference says where nothing is."""
    from story_giant import Stage, f32
    a, b = Stage(), Stage(); [f32(t) for t in (a, b)]; a.a[:] = 0; b.a[:] = 1; paint(a); paint(b); al = 1 - np.abs(b.a - a.a).mean(-1); x0, y0, x1, y1 = box; return np.dstack([np.clip(a.a, 0, 1) * 255, np.where(al > .9, 255, 0)]).astype(np.uint8)[y0:y1, x0:x1]


def galley29():
    import story_inside as S; sheet_of([S.galley_with(w) for w in ('smith', 'trader', 'anvil', 'dog')], 'kombuese')


def small29():
    import story_inside as S, scene_inside as B; m = lambda w, h, f, yaw=-10, oy=8: story_evenfield.made(w, h, f, yaw, 14, oy)[0]
    def snuffer(c): [c.hull((-10, 6 + 3 * i, 0), drum(1.8, 8 - 1.5 * i, 16), 'gold') for i in range(5)]; c.blob((-10, 21, 0), 1.6, 'gold'); c.tube([(-3, 9, 0), (12, 15, 0), (27, 20, 0)], [1.5], 'gold'); c.blob((29, 21, 0), (3, 3, 1.6), 'gold')
    def thread(c): c.tube([(-20 + 40 * t, 14 + 8 * np.sin(t * 9) * (1 - t * .4), 6 * np.cos(t * 9)) for t in np.linspace(0, 1, 60)], [1.2], 'dachs'); c.hull((-23, 10, 0), slab(5, 9, 3, 1), 'uphol')
    def umbrellas(c): [(c.tube([(x, 8, 0), (x + 1, 24, 0), (x + 2, 44, 0)], [1.4, 5, 3.4], col), c.tube([(x + 2, 44, 0), (x + 2, 52, 0), (x + 6, 55, 0), (x + 9, 51, 0)], [1.3], 'planks'), c.blob((x, 1, 3), (7, 1.4, 5), 'water')) for x, col in ((-34, 'petrol'), (-17, 'mustard'), (0, 'mauve'), (17, 'uphol'), (34, 'livery'))]
    def duck(c): c.blob((0, 9, 0), (15, 9, 8), 'castm'); c.tube([(10, 12, 0), (12, 22, 0)], [5, 4], 'castm', new=False); c.blob((13, 25, 0), (6.4, 6, 5.6), 'castm'); c.hull((21, 24, 0), slab(4, 1.6, 3, .6), 'gold'); c.tube([(-12, 13, 0), (-20, 19, 0)], [4.6, 1.6], 'castm', new=False); c.mark((15, 26.6, 5.4), hexc('241c2c'), 5); c.hull((2, 1.6, 0), slab(16, 1.6, 9, .4), 'planks')
    def welcome(open_): return lambda s: (S.rect(s, 30, 20, 130, 200, '3c2430'), S.rect(s, 36, 26, 124, 200, '34806c' if not open_ else 'f0c890'), open_ and S.rect(s, 36, 26, 70, 200, '205c50'), S.sign(s, 80 if not open_ else 97, 74, 'Welcome' if not open_ else '', 78 if not open_ else 46, 5.6))
    coat = lambda s: S.on_the_line(s, 80, 20, 'coat', ('1c5c5c', '48a090', 'a0dcc4'), 'f0c050', 1.2)
    hook = lambda s: (S.hook_(s, 74, 66, 1.8), S.sign(s, 80, 30, 'Wim', 84, 13.))
    def tag(s): S.rect(s, 10, 20, 210, 100, '3c2430'); S.rect(s, 13, 23, 207, 97, 'f4dcac'); S.write(s, 'Thursday', 34, 68, 13, '4c4c60', 5, k=2.4)
    def nose(s): S.rect(s, 20, 20, 140, 200, '3c2430'); S.rect(s, 26, 26, 134, 200, '7c5444'); S.rect(s, 76, 26, 92, 200, 'e4f0ff'); yy, xx = np.mgrid[0:480, 0:640]; X, Y = xx // 2 * 2, yy // 2 * 2; s.a[np.hypot((X - 80) / 18, (Y - 168) / 13) < 1] = hx('d8a878'); s.a[np.hypot((X - 70) / 9, (Y - 162) / 7) < 1] = hx('241c2c'); s.a[np.hypot((X - 67) / 2.6, (Y - 160) / 1.8) < 1] = 1.
    small([('carpet', 'The Warm Corridor'), ('costumes', 'The Dressing Room'), ('porch', 'The Porch')], [('charoite', 'Charoite'), ("cat's eye", "Cat's Eye"), ('snow quartz', 'Snow Quartz')], [(cut_out(coat, (10, 5, 150, 175)), 'Quilted Coat', 1), (m(80, 40, snuffer), 'Candle Snuffer', 3), (cut_out(hook, (30, 10, 134, 140)), 'Empty hook', 2), (cut_out(tag, (8, 18, 212, 102)), 'Costume tag, on the back', 1), (m(60, 36, thread), 'Loose thread', 4), (cut_out(welcome(False), (28, 18, 132, 200)), 'Welcome, on both sides', 1), (B.napper and S.prop(B.napper, 1)[0], 'from run 2: one more asleep', 2), (m(104, 66, umbrellas), 'very wet umbrellas', 2)], 'kleines-1')
    small([], [], [(S.prop(B.mat_, 1)[0], 'a mat with a worn edge', 2), (cut_out(nose, (18, 18, 142, 200)), 'a cold nose in the gap', 1), (m(60, 40, duck), 'the doorstop', 3)], 'kleines-2')


CAKES = [('cakebridge_knife', 0, 'Cake Knife'), ('cakebridge_knife', 1, 'Next Slice'), ('cakebridge_knife', 2, 'Last One'), ('cakebridge_slice', 0, 'Last Slice'), ('cakebridge_icing', 0, 'Icing'), ('cakebridge_rail', 0, 'Sugar Railing'), ('cakebridge_plate', 0, 'cakebridge_plate'), ('cakebridge_wedding', 0, 'cakebridge_wedding')]
def icons30(): SKILLS.extend(CAKES); sets('30', ('cakebridge',), 'skills')
def map30(): import map_quietside as m; world(('quietside', 'quietside_1', 'quietside_4'), m.paint, tuple(((True, i), f'quietside_{i}, act {29 + i}') for i in (1, 2, 3, 4)))


def small30():
    import story_slice as S
    def note(s): S.rect(s, 20, 20, 120, 84, '4c3c5c'); S.rect(s, 23, 23, 117, 81, 'fff4d8'); S.rect(s, 69, 23, 71, 81, 'd4bc98'); S.rect(s, 23, 51, 117, 53, 'd4bc98'); [S.rect(s, 32, y, x, y + 3, '6c6880') for y, x in ((32, 104), (41, 96), (62, 108), (71, 74))]
    def plate(empty): return lambda s: (S.rect(s, 20, 110, 220, 126, '8c84b8'), S.rect(s, 20, 112, 220, 124, 'fcfaff'), S.slice_on(s, 90, 112, 1.) if not empty else [s.a.__setitem__(np.hypot((S.grid()[1] // 2 * 2 - 90) / a, (S.grid()[0] // 2 * 2 - y) / b) < 1, hx(c)) for y, a, b, c in ((109, 50, 12, '5c6498'), (108, 47, 10, 'dce4f8'), (107, 36, 6.4, 'b4bce0'), (106, 8, 1.6, 'ffffff'))], S.rect(s, 150, 60, 212, 100, '4c3458'), S.rect(s, 153, 63, 209, 97, 'e8dcc0'), [S.rect(s, 160, y, x, y + 3, '9c8ca0') for y, x in ((71, 200), (80, 192), (89, 197))], S.rect(s, 178, 100, 184, 112, '6c4c5c'))
    small([('cakebridge', 'Cakebridge')], [('unakite', 'Unakite')], [(cut_out(note, (18, 18, 122, 86)), 'Folded note', 2), (cut_out(plate(False), (18, 30, 222, 128)), 'A plate on the railing', 1), (cut_out(plate(True), (18, 30, 222, 128)), 'after Nibs', 1)], 'kleines')


# ---------------------------------------------------------------- the island on which nothing is wrong

GUESTS = (('Casserole', 'casserole', 'Hottest Casserole'), ('Get-Well Card', 'card', 'Loudest Card'), ('Metronome', 'metronome', 'Strictest Metronome'), ('House Plant', 'houseplant', ''))
def foes31(): rows(GUESTS, 'gegner', 2300, dict(card=[('sings', 'sings', 1)], metronome=[('waves', 'wave', 1)], houseplant=[('waves', 'wave', 1)])); line_up(f'{OUT}/sonnenschirm-winkt.png', [[('Sunshade', of('sunshade')), ('says goodbye', of('sunshade', 'wave', 0)), ('and again', of('sunshade', 'wave', 1))]], k=3, back=BACK, width=900)
def goose31(): boss('The Concerned Goose', 'goose', [('asks', 'asks', 1), ('pats', 'pats', 0), ('offers a casserole', 'offers', 1), ('glad', 'glad', 1)], 2900)
def philippa31(): line_up(f'{OUT}/boss-philippa.png', [[('Philippa', of('philippa')), ('plays', of('philippa', 'plays', 1)), ('over her shoulder', of('philippa', 'looks', 0)), ('nods', of('philippa', 'nods', 0))], [('a skill hits her', of('philippa', 'hurt', 0)), ('tired', of('philippa', 'down', 3)), ('the lid is shut', of('philippa', 'closed', 0)), ('without her piano', of('philippa', 'stands', 0))]], k=2, back=BACK, width=2300)
def shapes31(): shapes_([(n, m) for n, m, _ in GUESTS] + [('The Concerned Goose', 'goose'), ('Philippa', 'philippa')], 'silhouetten')
def places31(): sheet_of([fight29('ringboats', of('casserole')), fight29('ringboats', of('goose')), fight29('oneroom', of('metronome')), fight29('oneroom', of('philippa', 'plays', 1), far='oneroom_philippa_far')], 'orte')


POTS = [('ringboats_casserole', 0, 'Casserole'), ('ringboats_number', 0, 'Number 31'), ('ringboats_oar', 0, 'Oar Slap'), ('ringboats_pots', 0, 'Thirty Pots'), ('oneroom_goodbye', 0, 'Nice Goodbye'), ('oneroom_window', 0, 'Open Window'), ('oneroom_lid', 0, 'Piano Lid'), ('oneroom_piano', 0, 'Grand Piano')]
def icons31(): SKILLS.extend(POTS); sets('31', ('ringboats', 'oneroom'), 'skills')


def _px(s, x0, y0, x1, y1, c): s.a[y0:y1, x0:x1] = hx(c)


def wave_button(s, on, k=2):
    """Above the skills and 72 px high. The small hand waves, and while a foe attacks it is grey and hangs down."""
    S_ = __import__('story_alone'); S_.rect(s, 196, 276, 444, 348, '241c34'); S_.rect(s, 200, 280, 440, 344, '3c7468' if on else '4c4858'); S_.rect(s, 200, 280, 440, 284, '6cb498' if on else '686478')
    m = np.zeros((19, 18), bool)
    for x, y0 in ((5, 2), (8, 1), (11, 1), (14, 3)): m[y0:9, x:x + 2] = True                   # four fingers with air between them, then the palm and the thumb
    m[8:14, 5:16] = True; m[14:15, 6:15] = True; m[9:11, 2:5] = True; m[7:10, 1:3] = True; cuff = np.zeros_like(m); cuff[15:18, 7:14] = True; e = np.zeros_like(m); q = m | cuff
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): e |= np.roll(q, (a, b), (0, 1))
    m, cuff, e = (v if on else v[::-1] for v in (m, cuff, e))
    for v, col in ((e, '241c34'), (m, 'fcd8a8' if on else 'a8a0a8'), (cuff, 'fff4d8' if on else '847c8c')): [_px(s, 210 + 3 * i, 284 + 3 * j, 213 + 3 * i, 287 + 3 * j, col) for j, i in zip(*np.nonzero(v))]
    on and [s.a.__setitem__((slice(y, y + 8), slice(x, x + 4)), hx('fff4d8')) for x, y in ((206, 288), (202, 298), (264, 288), (268, 298))]; s.text('Leave in peace', 356, 304, 'fff4d8' if on else 'a49cb0', 2, None, True); s.a = s.a.astype(np.float32)
def bar_(s, x, w, full):
    y = 40; s.a[y:y + 16, x:x + w] = hx('241c34'); s.a[y + 3:y + 13, x + 3:x + w - 3] = hx('5c5468')
    if full is None: s.a[y + 5:y + 11, x + 5:x + w - 5] = hx('342c44')
    else: s.a[y + 3:y + 13, x + 3:x + 3 + int((w - 6) * full)] = hx('e8b050')
def ring__(s): yy, xx = np.mgrid[0:480, 0:640]; d = np.hypot(xx - 320, yy - 382); s.a[np.abs(d - 58) < 8] = hx('241c34'); s.a[np.abs(d - 58) < 5] = hx('fcdc8c'); s.a[d < 50] = hx('342848'); s.a = s.a.astype(np.float32)
def rule31():
    pot = lambda n, a='': (lambda s: (ring__(s), s.sprite(*of('potring', a or ('one', 'two', 'three')[n - 1], 0), 320, 404, 1, shadow=0)))
    sheet_of([fight29('oneroom', of('metronome', 'wave', 1), extra=lambda s: (bar_(s, 386, 160, None), wave_button(s, True))), fight29('ringboats', of('card', 'sings', 1), extra=lambda s: (bar_(s, 386, 160, .6), wave_button(s, False))), fight29('oneroom', of('philippa', 'looks', 0), far='oneroom_philippa_far', extra=lambda s: (bar_(s, 386, 160, None), wave_button(s, True)))], 'regel-in-ruhe-lassen')
    sheet_of([fight29('ringboats', of('goose', 'pats', 0), extra=ring__), fight29('ringboats', of('goose', 'offers', 1), extra=pot(1)), fight29('ringboats', of('goose', 'asks', 1), extra=pot(2)), fight29('ringboats', of('goose', 'glad', 1), extra=pot(3))], 'regel-auflaeufe')


def small31():
    import story_alone as S, scene_alone as B; m = lambda w, h, f, yaw=-10, oy=8: story_evenfield.made(w, h, f, yaw, 14, oy)[0]
    def biscuit(c): c.new(); [c.hull((x, 2.6, 0), drum(2, np.sqrt(max(1, 256 - x * x)) * .5, 16), 'spongec', new=False) for x in np.arange(-15, 1, 2)]; [c.blob((x, 5, z), 1.4, 'planks2') for x, z in ((-10, 3), (-5, -4), (-4, 5), (-9, -3))]; c.hull((16, 1, 0), slab(11, .8, 8, .2), 'icing_', R=rot('y', 12)); [c.mark((x, 2, z), hexc('6c6880'), 4) for z in (-4, 0, 4) for x in np.arange(9, 23, .5)]
    bench = lambda s: (S.rect(s, 20, 40, 300, 74, '4c3440'), S.rect(s, 24, 44, 296, 70, 'c8946c'), [S.rect(s, x0, 34, x1, 52, 'f4f6ff') for x0, x1 in ((24, 110), (210, 296))], [S.rect(s, x, 44, x + 3, 70, '7c5444') for x in (114, 204)])
    small([('ringboats', 'The Ring of Boats'), ('oneroom', 'One Room')], [('variscite', 'Variscite'), ('serpentine', 'Serpentine')], [(cut_out(bench, (18, 30, 302, 76)), 'Empty boat', 1), (m(70, 30, biscuit), 'Half a biscuit, and a note', 3), (S.prop(B.pots, 1)[0], 'A stack of clean pots', 2), (S.prop(B.ticket, 1)[0], 'the machine with the numbers', 2), (S.thing(S.MQ.tree_)[0], 'A tree with one chair', 3)], 'kleines')



# ---------------------------------------------------------------- the ring room

ROPES = (('Skipping Rope', 'skippingrope', 'Longest Rope'),)
def foes32(): rows(ROPES, 'gegner', 2300, dict(skippingrope=[('trips', 'trips', 0), ('on purpose', 'trips', 1)])); line_up(f'{OUT}/anfuehrer.png', [[('Longest Rope', of('skippingrope', big=1.)), ('Quietest Polisher', of('polisher', big=1.))]], k=3, back=BACK, width=900)
def gong32(): boss('The Gong', 'thegong', [('first third', 'swing', 0), ('second third', 'swing', 1), ('last third', 'swing', 2), ('and he strikes himself', 'swing', 3), ('calls', 'calls', 0), ('bows', 'bows', 0), ('on his own chair', 'sits', 0)], 3300)
def shapes32(): shapes_([(n, m) for n, m, _ in ROPES] + [('The Gong', 'thegong')], 'silhouetten')
def places32(): sheet_of([fight29('ringroom', of('skippingrope')), fight29('ringroom', of('polisher', big=1.)), fight29('ringroom', of('thegong'), far='ringroom_the_gong_far'), fight29('ringroom', of('thegong', 'swing', 3), far='ringroom_the_gong_far')], 'ort')


def swing_bar(s, at, cross=None, note=None):
    """The bar of the gong: three equal parts with chalk strokes between them. at: how far it is, cross: in which part the last skill landed."""
    x0, y0, w = 354, 312, 204; s.a[y0:y0 + 26, x0:x0 + w] = hx('241c34'); s.a[y0 + 3:y0 + 23, x0 + 3:x0 + w - 3] = hx('4c3c50'); n = x0 + 3 + int((w - 6) * at); s.a[y0 + 3:y0 + 23, x0 + 3:n] = hx('d09c38'); s.a[y0 + 3:y0 + 7, x0 + 3:n] = hx('f4cc68')
    for i in (1, 2): x = x0 + 3 + 66 * i; s.a[y0 - 3:y0 + 29, x - 1:x + 2] = hx('f8f4f0')
    if cross is not None:
        cx, cy = x0 + 36 + 66 * cross, y0 + 13
        for e, col in ((3, '241c34'), (0, 'fcfcff')):
            for q in range(-8, 9):
                for sg in (-1, 1): s.a[cy + q * sg - 1 - e // 2:cy + q * sg + 2 + e // 2, cx + q - 1 - e // 2:cx + q + 2 + e // 2] = hx(col)
    s.a = s.a.astype(np.float32)
def rule32(): F = lambda i, at, x=None: fight29('ringroom', of('thegong', 'swing', i), far='ringroom_the_gong_far', extra=lambda s: swing_bar(s, at, x)); sheet_of([F(0, .22), F(1, .52, 0), F(2, .84, 1), F(3, 1., 1)], 'regel-kreidekreuz')


CHAIRS = [('ringroom_chair', 0, 'Own Chair'), ('ringroom_mat', 0, 'Rolled Mat'), ('ringroom_rope', 0, 'Double Skip'), ('ringroom_cross', 0, 'Chalk Cross'), ('ringroom_gong', 0, 'Gong Strike')]
def icons32(): SKILLS.extend(CHAIRS); sets('32', ('ringroom',), 'skills')


def small32():
    import story_gong as S, scene_gong as B
    def notches(s): S.rect(s, 20, 20, 240, 130, '3c3450'); S.rect(s, 24, 24, 236, 126, '7c5c5c'); [S.rect(s, 24, y, 236, y + 2, '5c4048') for y in (58, 92)]; [(S.rect(s, x, y, x + 4, y + h, '2c1c28'), S.rect(s, x + 4, y, x + 6, y + h, 'c09c84')) for x, y, h in ((44, 34, 22), (60, 34, 22), (76, 34, 34), (92, 34, 22), (108, 34, 50))]; S.write(s, 'Today', 134, 76, 13, 'fcfaff', 5, k=2.4)
    def list_(s):
        S.rect(s, 20, 20, 130, 170, '3c2c48'); S.rect(s, 24, 24, 126, 166, '4c5468'); r = np.random.default_rng(2)
        for j in range(6):
            for i in range(4 if j < 5 else 2): x, y = 34 + 22 * i, 36 + 21 * j; [S.rect(s, x + 4 * q, y + int(r.integers(2)), x + 4 * q + 2, y + 13, 'f0ecf4') for q in range(4)]; [S.rect(s, x - 1 + 2 * q, y + 11 - q, x + 1 + 2 * q, y + 13 - q, 'f0ecf4') for q in range(9)]
        [S.rect(s, 92 + 3 * i, 142 + 3 * j, 95 + 3 * i, 145 + 3 * j, 'f0a0c0') for j, q in enumerate(('0110110', '1111111', '1111111', '0111110', '0011100', '0001000')) for i, on in enumerate(q) if on == '1']
    small([('ringroom', 'The Ring Room')], [('marcasite', 'Marcasite')], [(cut_out(list_, (18, 18, 132, 172)), 'Chalk list', 1), (cut_out(notches, (18, 18, 242, 132)), 'notches, afterwards', 1), (S.cap_and_hopper(1.4)[0], 'somebody holds his cap', 3), (S.chair(1.)[0], 'his chair', 2)], 'kleines')



# ---------------------------------------------------------------- the end of the track

SILENT = (('Footprint', 'footprint', ''), ('Snowdrift', 'snowdrift', 'Deepest Drift'), ('Curtain', 'curtain', 'Heaviest Curtain'), ('Window Seat', 'windowseat', 'Warmest Seat'))
def glass(n, an='idle', i=0): import reflection as r; q = r.draw(r.with_hats(n)[an][i])[0]; return q, r.OX, r.H - r.OY
def foes33(): rows(SILENT, 'gegner', 2700, dict(snowdrift=[('guard', 'guard', 2), ('shield', 'shield', 0)], curtain=[('closes', 'closes', 1), ('shut', 'closes', 2)], windowseat=[('guard', 'guard', 2), ('shield', 'shield', 0)]))
def eraser33(): boss('The Eraser', 'eraser', [('lowers its shield', 'lowers', 1), ('down', 'lowers', 2), ('rubs it out', 'rubs', 0), ('leaves it', 'lifts', 0)], 2700)
def glass33(): line_up(f'{OUT}/boss-reflection.png', [[('The Reflection', glass(3)), ('strike, start', glass(3, 'wind', 2)), ('strike', glass(3, 'slash', 0)), ('tips its hat', glass(3, 'tips', 1)), ('hit', glass(3, 'hurt', 0)), ('two hats', glass(2)), ('lifts the horn', glass(2, 'post', 0)), ('blows it', glass(2, 'post', 2))], [('the last hat', glass(1)), ('strike', glass(1, 'slash', 0)), ('the bobble', glass(1, 'bobble', 0)), ('catches a blow', glass(1, 'bobble', 1)), ('big', glass(1, 'final', 0)), ('no hat', glass(0))]], k=2, back=BACK, width=2900)
def latch33(): boss('Colonel Latch', 'colonel', [('takes out a lock', 'locks', 0), ('and hangs it up', 'locks', 1), ('salutes', 'salute', 0), ('his list', 'reads', 0), ('the slope comes down', 'snowed', 0), ('he says nothing', 'snowed', 2), ('goes downhill', 'rides', 0)], 3500)
def wim33():
    line_up(f'{OUT}/wim.png', [[(t, of('wim', turn=a)) for t, a in (('Wim', 0), ('from the front', 24), ('from the side', -45), ('from behind', 180))] + [('with his rucksack', of('wim', 'behind', 0)), ('beside Tau', tau()), ('and Riva', riva())],
        [('sits, on the edge', of('wim', 'sits', 1)), ('half risen', of('wim', 'half', 0)), ('steps back', of('wim', 'backs', 0)), ('laughs', of('wim', 'laughs', 0)), ('waves', of('wim', 'waves', 0)), ('glad', of('wim', 'sitwaves', 1))],
        [('his half', of('wim', 'bread', 0)), ('offers it', of('wim', 'bread', 1)), ('standing', of('wim', 'offers', 0)), ('hides a shoe', of('wim', 'tucks', 0)), ('listens', of('wim', 'shut', 0)), ('soup', of('wim', 'soup', 0))]], k=3, back=BACK, width=2300)
def shapes33(): shapes_([(n, m) for n, m, _ in SILENT], 'silhouetten'); line_up(f'{OUT}/silhouetten-bosse.png', [[('The Eraser', black(of('eraser'))), ('The Reflection', black(glass(3))), ('Colonel Latch', black(of('colonel'))), ('Wim', black(of('wim')))]], k=2, back=BACK, width=1900)
def places33():
    sheet_of([fight29('whitepage', of('footprint')), fight29('whitepage', of('eraser'), far='whitepage_1_far'), fight29('windows', of('curtain')), fight29('windows', glass(3))], 'orte'); sheet_of([fight29('saynothing', of('colonel')), fight29('saynothing', of('colonel', 'locks', 1), far='saynothing_1_far'), fight29('saynothing', of('colonel', 'snowed', 1), far='saynothing_2_far')], 'ort-finale')


def rule33():
    """Up to five tracks lie between the two and the foe, one for every costly move. The lock hangs on one button, so the other three stay where they were."""
    import story_peak as P, skillicons_chair as K; N = (('whitepage_socks', '80c880'), ('whitepage_soup', '70b8d0'), ('windows_half', 'e8b050'), ('windows_trumpet', '70b8d0'))
    def track(s, n):
        for i in range(n): x, y = 236 + 26 * i, 300 + 9 * (i % 2); P.step(s, x, y, 1.7, -8, 'f4f8ff'); P.step(s, x, y - 1, 1.35, -8, '3c5cb0')
    def lock_(s, x, y, left):
        s.a = s.a.astype(np.float32); yy, xx = np.mgrid[0:480, 0:640]; d = np.hypot(xx - x, yy - y); s.a[d < 35] *= .42; a = (np.degrees(np.arctan2(xx - x, y - yy)) % 360) / 360; s.a[(d > 35) & (d < 41)] = hx('241c34'); s.a[(d > 35.5) & (d < 40) & (a < left)] = hx('f4e0a0')
        r_ = np.hypot(xx - x, yy - y + 8); m = (r_ < 14) & (r_ > 4) & (yy < y - 3) | (np.abs(xx - x) < 14) & (yy > y - 7) & (yy < y + 19) & (np.abs(xx - x) > 3); s.a[(r_ < 15) & (yy < y - 4) | (np.abs(xx - x) < 18) & (yy > y - 8) & (yy < y + 21)] = hx('241c34'); s.a[(r_ < 13) & (r_ > 8) & (yy < y - 5)] = hx('dce4f4'); s.a[(np.abs(xx - x) < 16) & (yy > y - 6) & (yy < y + 19)] = hx('d8a040'); s.a[(np.abs(xx - x) < 16) & (yy > y - 6) & (yy < y - 1)] = hx('fce08c'); s.a[(np.hypot(xx - x, yy - y - 4) < 4) | (np.abs(xx - x) < 1.6) & (yy > y + 4) & (yy < y + 14)] = hx('241c34')
    def look(n, which=None, left=1.):
        def e(s):
            track(s, n)
            for i, (k, ring) in enumerate(N): button(s, 92 + 152 * i, 404, face_of(K, k), ring)
            which is None or lock_(s, 92 + 152 * which, 404, left)
        return e
    sheet_of([fight29('whitepage', of('eraser'), extra=look(3)), fight29('whitepage', of('eraser', 'rubs', 0), far='whitepage_1_far', extra=look(5))], 'regel-spuren')
    sheet_of([fight29('saynothing', of('colonel', 'locks', 1), extra=look(0, 2, 1.)), fight29('saynothing', of('colonel'), far='saynothing_1_far', extra=look(0, 2, .4))], 'regel-schloss')


QUIETLY = [('whitepage_socks', 0, 'Sock Boots'), ('whitepage_soup', 0, 'Quiet Soup'), ('whitepage_track', 0, 'Deep Track'), ('whitepage_sweep', 0, 'Snow Sweep'), ('whitepage_out', 0, 'White Out'), ('windows_half', 0, 'Other Half'), ('windows_hat', 0, 'Woolly Hat'), ('windows_glass', 0, 'Foggy Window'), ('windows_trumpet', 0, 'Loud Trumpet')]
def icons33(): SKILLS.extend(QUIETLY); sets('33', ('whitepage', 'windows'), 'skills')


def small33():
    import story_chair as S
    def six(s):
        S.rect(s, 20, 20, 210, 110, '3c3450'); S.rect(s, 24, 24, 206, 106, 'fcf4e0'); [S.rect(s, 24, y, 206, y + 1, 'b0a4c0') for y in (44, 54, 64, 74, 84)]
        for i, y in enumerate((80, 70, 60, 60, 70, 50)): x = 40 + 27 * i; S.rect(s, x, y, x + 10, y + 8, '3c3450'); S.rect(s, x + 8, y - 24, x + 10, y + 4, '3c3450')
    def boots(s):
        for x in (30, 92): S.rect(s, x, 20, x + 34, 76, '241c34'); S.rect(s, x, 60, x + 52, 92, '241c34'); S.rect(s, x + 3, 23, x + 31, 74, 'dca04c'); S.rect(s, x + 3, 62, x + 49, 86, 'dca04c'); [S.rect(s, x + 3, y, x + 31, y + 6, 'fcf0e8') for y in (22, 30, 38)]; S.rect(s, x + 3, 86, x + 49, 90, '6c4834'); S.rect(s, x + 38, 62, x + 49, 84, 'fcf0e8')
    def track(s): s.a[20:120, 20:240] = hx('e8f0ff'); [S.step(s, 40 + 30 * i, 62 + 12 * (i % 2), 2, 0, '7c90cc') for i in range(7)]
    def book(s): S.rect(s, 20, 20, 110, 140, '1c2448'); S.rect(s, 24, 24, 106, 136, '34508c'); S.rect(s, 24, 24, 34, 136, '243868'); S.rect(s, 46, 44, 96, 70, 'fcf4e0'); S.rect(s, 52, 52, 90, 54, '34508c'); S.rect(s, 52, 60, 80, 62, '34508c'); S.rect(s, 100, 72, 112, 88, 'd8a040')
    def letter(s): S.rect(s, 20, 20, 170, 120, '5c3c1c'); S.rect(s, 23, 23, 167, 117, 'e0ac40'); S.rect(s, 28, 28, 162, 112, 'fff8e4'); [S.rect(s, 28 + i, 28 + int(i * .62), 31 + i, 31 + int(i * .62), 'd8c498') or S.rect(s, 159 - i, 28 + int(i * .62), 162 - i, 31 + int(i * .62), 'd8c498') for i in range(0, 67)]; S.rect(s, 84, 60, 106, 82, '6c4890'); S.rect(s, 88, 64, 102, 78, '9470b8')
    small([('whitepage', 'The White Page'), ('windows', "Everybody's Window")], [('azurite', 'Azurite'), ('apophyllite', 'Apophyllite')], [(cut_out(boots, (18, 18, 146, 94)), 'Sock Boots', 1), (cut_out(track, (20, 20, 240, 120)), 'One long track', 1), (cut_out(book, (18, 18, 114, 142)), 'Notebook', 1), (cut_out(six, (18, 18, 212, 112)), 'six notes', 1), (cut_out(letter, (18, 18, 172, 122)), 'envelope, golden edge', 1)], 'kleines')
    line_up(f'{OUT}/stuhl-mit-dach.png', [[('new', S.chair_out('new')), ('in the snow', S.chair_out(True)), ('the last morning', S.chair_out(True, True, True))]], k=3, back=BACK, width=1100)


ACTS = {'33': [foes33, eraser33, glass33, latch33, wim33, shapes33, places33, rule33, icons33, small33], '32': [foes32, gong32, shapes32, places32, rule32, icons32, small32], '31': [foes31, goose31, philippa31, shapes31, places31, rule31, icons31, small31], '30': [foes30, nibs30, shapes30, places30, icons30, map30, small30],
    '29': [galley29, small29, foes29, chair29, doll29, dog29, aunt29, shapes29, fenna, places29, rule29, bosses29, icons29, map29, asleep29]}
STILLS = {'29': 'story_inside', '30': 'story_slice', '31': 'story_alone', '32': 'story_gong', '33': 'story_chair'}
JOBS = {f.__name__: f for q in ACTS.values() for f in q}
for a_, m_ in STILLS.items(): JOBS |= scenes(m_, a_)


def run(n): JOBS[n](); return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); want = []
    for a in sys.argv[2:]: want += [f.__name__ for f in ACTS[a]] + [n for n in JOBS if n.startswith(a + '_')] if a in ACTS else [a]
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n)
