"""Concept drawings of the fourteenth act (SPOILER for Martin): python3 art/concept/yesterday.py <folder> [picture ...]"""
import functools, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from august import line_up
import hero, partner
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/yes'
BACK = 'dce0ec'


def of(name, an='idle', i=1, **kw):
    m = __import__(name); return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY


def tau(an='idle', i=1, look='child', **kw):
    p = dict(hero.stills(), **{k: v[min(i, len(v) - 1)] for k, v in hero.frames().items()})[an]; return getattr(hero, 'draw_' + look)(p | kw)[0], hero.OX, hero.H - hero.OY


def riva(an='idle', i=1, look='child', **kw):
    p = dict(partner.stills(), **{k: v[min(i, len(v) - 1)] for k, v in partner.frames().items()})[an]; return getattr(partner, 'draw_' + look)(p | kw)[0], partner.OX, partner.H - partner.OY


def line(name, rows, **kw): line_up(f'{OUT}/{name}.png', rows, back=BACK, **kw)


def children():
    line('tau-und-riva', [[('Tau, big', tau(look='spade')), ('Tau', tau()), ('Tau, no weapons', tau('rest', bare=True)), ('Riva', riva()), ('Mask up', riva('rest', mask='up', tool=False)), ('Riva, big', riva(look='parcel'))]], k=3, width=1700)


def moves(who, F, name):
    N = list(F); rows = [N[i:i + 7] for i in range(0, len(N), 7)]
    line(name, [[(n.replace('_', ' ').capitalize(), who(n, len(F[n]) // 2)) for n in r] for r in rows], width=1700)


def tau_moves(): moves(tau, hero.frames(), 'tau-posen')
def riva_moves(): moves(riva, partner.frames(), 'riva-posen')


def bosses():
    P = __import__('postsnail'); s = lambda n, i=0: (P.draw(P.fight()[n][i])[0], P.OX, P.H - P.OY)
    line('night-mayor', [[(t, of('nightboy', *q)) for t, *q in r] for r in ((('Awake', 'idle', 1), ('Torch, drawn', 'wind', 2), ('Torch', 'slash', 0), ('Not Tired, drawn', 'raise', 3), ('Not Tired', 'final', 1)), (('Yawns', 'yawn', 1), ('Naps', 'nap', 1), ('Hit', 'hurt', 0), ('Beaten', 'down', 3), ('Falls asleep', 'down', 1)))], width=1300)
    line('quarry-prince', [[(t, of('quarryprince', *q)) for t, *q in r] for r in ((('Calm', 'idle', 1), ('Shovel, drawn', 'wind', 2), ('Shovel', 'slash', 0), ('Bucket, drawn', 'raise', 3), ('Bucket', 'final', 1)), (('Builds', 'build', 1), ('Tower stands', 'build', 3), ('Looks after it', 'stare', 1), ('Hit', 'hurt', 0), ('Beaten', 'down', 3)))], width=1400)
    line('tablecloth', [[(t, of('tablecloth', *q)) for t, *q in r] for r in ((('Calm', 'idle', 1), ('Fold, drawn', 'wind', 2), ('Fold', 'slash', 0), ('Smooth Out, drawn', 'raise', 3), ('Smooth Out', 'final', 1)), (('Pulled away', 'pulled', 0), ('Every glass stands', 'pulled', 2), ('Hit, it clinks', 'hurt', 0), ('Beaten', 'down', 1), ('Folded', 'down', 3)))], width=1500)
    line('postmaster-snail', [[(t, s(*q)) for t, *q in r] for r in ((('Trail wet', 'idle', 1), ('Trail dry', 'dry', 1), ('Postmark, drawn', 'wind', 2), ('Postmark', 'slash', 1)), (('Mail Sack, drawn', 'raise', 3), ('Mail Sack', 'final', 1), ('Hit', 'hurt', 0), ('One August', 'fetch_august', 1)), (('One laugh', 'fetch_laugh', 1), ('One blue', 'fetch_blue', 1), ('Closed', 'shut'), ('Somebody rings', 'ring')), (('A crack', 'crack', 0), ('Wider', 'crack', 2), ('Without his cap', 'bare', 1)))], width=1500)
    line('gross-und-klein', [[('Night Mayor', of('nightmayor')), ('aged seven', of('nightboy')), ('Quarry King', of('quarryking')), ('aged six', of('quarryprince')), ('Tau', tau()), ('Riva', riva())]], width=1300)


def foes():
    row = lambda n, big, q: [(t, of(n, *a)) for t, *a in q] + ([(big, of(n, big=1.))] if big else [])
    line('gegner', [row('kite', 'Highest Kite', (('Kite', 'idle', 1), ('Dives', 'slash', 0), ('Throws its reel', 'stab', 0), ('Hit', 'hurt', 0), ('Beaten', 'down', 2))), row('deckchair', None, (('Deck Chair', 'idle', 1), ('Inviting', 'wind', 2), ('Snaps', 'slash', 0), ('Guard', 'guard', 2), ('Hit', 'hurt', 0), ('Beaten', 'down', 2))),
        row('napkin', 'Proudest Swan', (('Napkin', 'idle', 1), ('Pecks', 'slash', 0), ('Guard', 'guard', 2), ('Hit', 'hurt', 0), ('Beaten', 'down', 2))), row('hopperegg', 'Fastest Egg', (('Hopper, an egg', 'idle', 1), ('Ducks', 'wind', 2), ('Jumps', 'slash', 0), ('Hit', 'hurt', 0), ('Beaten', 'down', 2)))], width=1500)


def known():
    """Who comes from an earlier act, and what their leaders wear."""
    line('alte-bekannte', [[(t, of(*q)) if len(q) < 4 else (t, of(q[0], q[1], q[2], **q[3])) for t, *q in r] for r in ((('Letterbox', 'letterbox'), ('Weathercock', 'weathercock'), ('Custard Pie', 'custardpie'), ('First Pie', 'custardpie', 'idle', 1, dict(big=1.)), ('Beach Ball', 'beachball')), (('Drip', 'drip'), ('Same Drip', 'drip', 'idle', 1, dict(big=1.)), ('Lamplighter', 'lamplighter'), ('First Lamplighter', 'lamplighter', 'idle', 1, dict(big=1.)), ('Toast', 'toast')),
        (('Sleepwalker', 'sleepwalker'), ('Strikes', 'sleepwalker', 'slash', 0), ('Big move', 'sleepwalker', 'final', 1), ('Hit', 'sleepwalker', 'hurt', 0), ('Beaten', 'sleepwalker', 'down', 2)))], width=1500)


def shapes():
    """Black outlines: who is new, and who stands beside them."""
    B = lambda q: (np.where(q[0][..., 3:] > 200, 255, 0).astype(np.uint8) * np.ones(4, np.uint8), *q[1:])
    line('silhouetten', [[(t, B(of(*q))) for t, *q in r] for r in ((('Kite', 'kite'), ('Hopper, an egg', 'hopperegg'), ('Letterbox', 'letterbox'), ('Weathercock', 'weathercock'), ('Paper Plane', 'paperplane')), (('Deck Chair', 'deckchair'), ('Custard Pie', 'custardpie'), ('Drip', 'drip'), ('Beach Ball', 'beachball')),
        (('Napkin', 'napkin'), ('Sleepwalker', 'sleepwalker'), ('Lamplighter', 'lamplighter'), ('Toast', 'toast')), (('Night Mayor', 'nightboy'), ('Quarry Prince', 'quarryprince'), ('Tablecloth', 'tablecloth'), ('Postmaster Snail', 'postsnail')))] + [[('Tau', B(tau())), ('Riva', B(riva())), ('Tau, big', B(tau(look='spade'))), ('Riva, big', B(riva(look='parcel')))]], black=True, width=1500)


# ---------------------------------------------------------------- signs in the fight

OURS, HIS, INK = 'ffe9a8', 'a9b8ff', '181122'
ENVELOPE = ['wwwwwwwww', 'ww     ww', 'w w   w w', 'w  www  w', 'w       w', 'wwwwwwwww']
MOON = ['   www   ', '  www    ', ' www     ', ' www     ', ' wwww   w', '  wwwwww ', '   wwww  ']
BELL = ['      ww      ', '    wwwwww    ', '   wwwwwwww   ', '   wwwwwwww   ', '   wwwwwwww   ', '  wwwwwwwwww  ', '  wwwwwwwwww  ', ' wwwwwwwwwwww ', 'wwwwwwwwwwwwww', '     wwww     ', '      ww      ']


def ringed(s, x, y, share, r=96, col='ffa437'):
    """The ring around the foe that says how far its move is."""
    yy, xx = np.mgrid[0:240, 0:320] * 2.; d = np.hypot(xx - x, yy - y); an = (np.degrees(np.arctan2(xx - x, y - yy)) + 360) % 360 / 360; up = lambda q: np.kron(q, np.ones((2, 2))) > 0
    s.a[up(np.abs(d - r) < 5.6)] = hx(INK); s.a[up((np.abs(d - r) < 3) & (an < share))] = hx(col); s.a[up((np.abs(d - r) < 1.2) & (an >= share))] = hx('8c84a0')


def bar(s, x, y, w, share, col='78d488', h=6):
    x, y, w = int(x), int(y), int(w); s.a[y - 2:y + h + 2, x - 2:x + w + 2] = hx(INK); s.a[y:y + h, x:x + w] = hx('4a3a4e'); s.a[y:y + h, x:x + int(w * share) // 2 * 2] = hx(col)


def tiny(s, rows, x, y, col, k=2, ink=INK):
    """One color, one letter each, with a dark rim."""
    x, y = int(x), int(y)
    for c, d in ((ink, 1), (col, 0)):
        for j, row in enumerate(rows):
            for i, q in enumerate(row):
                if q == 'w': s.a[max(y + (j - d) * k, 0):y + (j + 1 + d) * k, max(x + (i - d) * k, 0):x + (i + 1 + d) * k] = hx(c)


def postmark(ours, share, cloth=False):
    """Open post on the floor, 24 by 14 pixels: a round mark for ours, an angular one for his. The rim closes within five seconds, and a notch points at whom it goes to."""
    h, w = 14, 26; yy, xx = np.mgrid[0:h, 0:w].astype(float); x, y = xx - 12.5, (yy - 6.5) * 1.75
    if ours: d = np.hypot(x, y) - 10.4; an = (np.degrees(np.arctan2(x, -y)) + 360) % 360 / 360
    else:                                                          # once around the edge, from the middle of its upper side
        d = np.maximum(np.abs(x), np.abs(y)) - 10.2; e = 10.2; X, Y = np.clip(x, -e, e), np.clip(y, -e, e); an = np.select([(np.abs(y) >= np.abs(x)) & (y < 0), (np.abs(x) > np.abs(y)) & (x > 0), (np.abs(y) >= np.abs(x)) & (y > 0)], [(X / (8 * e)) % 1, .125 + (Y + e) / (8 * e), .375 + (e - X) / (8 * e)], .625 + (e - Y) / (8 * e))
    col = OURS if ours else HIS; a = np.zeros((h, w, 4), np.float32); rim, body = np.abs(d) < 1.05, d < -1; m = (d < 1.05); e = m.copy()
    tip = (np.abs(y) < 3.4 - 1.2 * (np.abs(x) - 10.4)) & (np.abs(x) > 10.4) & ((x > 0) == ours); m |= tip; e = m.copy()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): e |= np.roll(m, (dy, dx), (0, 1))
    a[e] = (*hx(INK), 1); a[body] = (*(hx(col) * .30 + hx(INK) * .5), .86); a[rim & (an >= share)] = (*(hx(col) * .45 + hx(INK) * .3), 1); a[(rim & (an < share)) | tip] = (*hx(col), 1)
    if cloth: k = ((xx // 3 + yy // 3) % 2 < 1) & e; a[k] = (*hx('d4e8f0'), 1); a[~k & e] = a[~k & e] * (.45, .5, .6, 1)
    if cloth: a[4:10, 8:17] = (*hx(INK), 1)
    for j, row in enumerate(ENVELOPE):
        for i, q in enumerate(row):
            if q == 'w': a[j + 4, i + 8] = (*hx(col), 1)
    return a


def post(s, x, y, ours, shares, more=0, k=2, cloth=False):
    """Up to three marks side by side. What goes beyond that is a small number."""
    for i, v in enumerate(shares): im = np.kron(postmark(ours, v, cloth), np.ones((k, k, 1), np.float32)); s.paint(im, int(x + (1 if ours else -1) * 27 * k * i - 13 * k), y)
    if more: s.text(f'+{more}', int(x + (1 if ours else -1) * 27 * k * (len(shares) - .15)), y + 3 * k, OURS if ours else HIS, 2, middle=True)


def arrives(s, x, y, text, ours):
    """The second delivery hits: the mark has jumped up and lands, and its number carries an envelope."""
    c = OURS if ours else HIS; s.text(text, x - 10, y, c, 3, middle=True); tiny(s, ENVELOPE, int(x + 14), y + 2, c)


def moons(s, x, y, n):
    for i in range(3): tiny(s, MOON, int(x + (i - 1) * 28 - 9), y, 'fff0b0' if i < n else '6a6288')


def water(s, share):
    """The line of water at the lower edge of the ring. It climbs for eight seconds and then runs over."""
    top = int(334 - 66 * share); yy, xx = np.mgrid[0:480, 0:640]; q = top + 2 * np.round(2.4 * np.sin(xx // 2 * 2 / 26) + 1.4 * np.sin(xx // 2 * 2 / 11 + 1)); m = (yy >= q) & (yy < 336)
    s.a[m] = s.a[m] * .42 + hx('2c78b8') * .58; s.a[(yy >= q) & (yy < q + 4)] = hx('f4fcff'); k = (yy >= q + 10) & (yy < q + 12) & ((xx // 2 * 2 + 30) % 74 < 26) & (yy < 336); s.a[k] = hx('a4d8f0')


def spread(s):
    """The tablecloth over the ring: a cloth in the light of a lamp, and what waits below it shows as bumps."""
    yy, xx = np.mgrid[0:240, 0:320] * 2.; v = (yy - 252) / 84; half = 232 + 66 * v; u = (xx - 320) / half; fold = 3 * np.sin(u * 19) * v; m = (np.abs(u) < 1 + .012 * np.sin(v * 22)) & (v > 0) & (v < 1 + .05 * np.sin(u * 24)); i, j = np.floor((u + 1) * 7 + .02 * fold), np.floor(v * 5)
    col = np.where((((i % 2) + (j % 2)) == 0)[..., None], hx('f4ecdc'), np.where((((i % 2) + (j % 2)) == 2)[..., None], hx('3c6c98'), hx('98bcd0'))); light = 1 - .18 * (np.sin(u * 31 + 2 * v) > .55) + 0 * u
    for x, y in ((258, 280), (312, 280), (372, 304)):               # a mark below it
        d = np.hypot((xx - x) / 30, (yy - y) / 13); light = light + .22 * ((d < 1) & (yy < y - 3)) - .24 * ((d < 1) & (yy > y + 5)) - .5 * (np.abs(d - 1) < .05)
    up = lambda q: np.kron(q, np.ones((2, 2) + (1,) * (q.ndim - 2), q.dtype)); M = up(m); s.a[M] = up(np.clip(col * light[..., None], 0, 1).astype(np.float32))[M]
    e = up(m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))); s.a[e] = hx('fffcf4')


def glasses(s, x, y, tipped=False):
    """Three glasses at the edge say: pull this with care."""
    for i in range(3):
        rows = ['wwwwwww', 'w     w', 'wwwwwww', ' wwwww ', '  www  ', '   w   ', '   w   ', ' wwwww ']
        if tipped and i == 1: rows = ['        ', '        ', '        ', 'w  wwwww', 'w wwww w', 'wwwwww w', 'w wwww w', 'w  wwwww']
        tiny(s, rows, x + 26 * i, y - (3 if not tipped and i == 1 else 0) * 0, 'e0c8ff')


def sign(s, kind, x, y, cloth=False):
    import skillstatus; im = np.asarray(skillstatus.status(kind)).astype(np.float32) / 255
    if cloth: yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]; k = ((xx // 3 + yy // 3) % 2 < 1) & (im[..., 3] > 0); im = im.copy(); im[k] = (*hx('d4e8f0'), 1); im[~k, :3] *= .55
    s.paint(np.kron(im, np.ones((2, 2, 1), np.float32)), x, y)


def bell(s, x=20, y=384, w=600, h=86, on=True):
    """The last button: as wide as all four skills, and nothing else can be pressed."""
    s.a[y:y + h, x:x + w] = hx('fff0c0' if on else '6c5c50'); s.a[y + 4:y + h - 4, x + 4:x + w - 4] = hx('5c3c28'); s.a[y + 4:y + 40, x + 4:x + w - 4] = hx('74503a'); tiny(s, BELL, x + 152, y + 22, 'ffd860', 4); s.text('Ring the bell', x + 236, y + 32, 'fff4d8', 4)


def scene(place, far=None):
    import story; s = story.place(place, rays=.3); s.a = s.a.astype(np.float32); return s


STAND = dict(lane='july', noon='beach', supper='square', closing='hall')                     # until the places of this act are painted, others stand in for them


def moment(place, foe, title, him=None, her=None, before=None, ring=None):
    import story; s = scene(place if os.path.exists(f'{ASSETS}/{place}_ground.png') else STAND[place]); before and before(s); ring and ringed(s, 455, 200, *ring)
    s.sprite(*(her or riva()), 112, 282, 2, shadow=.3); s.sprite(*(him or tau()), 184, 290, 2, shadow=.3); s.sprite(*foe, 456, 290, 2, shadow=.3); s.a = s.a.astype(np.float32); s.text(title, 455, 32, 'ffd08a', 3, middle=True); return s


def finish(s, hp, foe, buttons=True):
    s.a[336:] *= .25; bar(s, 135, 304, 100, hp / 100); s.text(str(hp), 185, 318, middle=True); bar(s, 405, 304, 100, foe[0]); s.text(str(foe[1]), 455, 316, middle=True)
    for x in (20, 156, 384, 526) if buttons else (): s.a[384:470, x:x + 94] = hx('2c2440')
    return s


GREY = np.array([.3, .59, .11], np.float32)
def grey(a): return np.repeat((a @ GREY)[..., None], 3, -1)


def fight():
    """Seven moments, each in color and in grey."""
    P = __import__('postsnail'); snail = lambda n, i=0: (P.draw(P.fight()[n][i])[0], P.OX, P.H - P.OY); a = []
    s = moment('lane', of('kite'), 'Kick', ring=(.35,)); finish(s, 92, (.8, 88)); post(s, 262, 262, True, (.86, .5, .16), 1); post(s, 366, 292, False, (.4,)); a.append(s)
    s = moment('lane', of('nightboy', 'yawn', 1), 'Yawn', tau('shoot'), ring=(.2,)); finish(s, 84, (.62, 236)); post(s, 262, 262, True, (.3,)); post(s, 366, 292, False, (.7,)); moons(s, 455, 336, 2); arrives(s, 440, 128, '6', True); a.append(s)
    s = moment('noon', of('quarryprince', 'build', 3), 'Shovel', None, riva('guard'), ring=(.6,)); water(s, .55); finish(s, 77, (.55, 160)); post(s, 262, 262, True, (.62, .2)); post(s, 366, 292, False, (.8,)); a.append(s)
    s = moment('supper', of('tablecloth', 'final', 1), 'Smooth Out', before=spread, ring=(.8, 108, 'ff7a50')); finish(s, 70, (.5, 185)); post(s, 258, 266, True, (.7, .4), cloth=True); post(s, 372, 292, False, (.5,), cloth=True); sign(s, 'burn', 60, 292, True); sign(s, 'regen', 514, 292, True); glasses(s, 282, 344); a.append(s)
    s = moment('closing', snail('wind', 1), 'Postmark', tau('aim'), ring=(.5, 118)); finish(s, 58, (.55, 171)); post(s, 262, 262, True, (.9,)); post(s, 352, 292, False, (.6, .3)); a.append(s)
    s = moment('closing', snail('dry', 1), 'Mail Sack', tau('shoot'), ring=(.7, 118, 'ff7a50')); finish(s, 52, (.42, 130)); post(s, 262, 262, True, (.3,)); post(s, 352, 292, False, (.8,)); arrives(s, 330, 150, '9', True); a.append(s)
    s = moment('closing', snail('shut'), 'Closed', tau('rest', bare=True), riva('rest', mask='up', tool=False)); s.a[336:] *= .25; bell(s); a.append(s)
    s = Stage(1280, 480 * len(a)); s.a = np.concatenate([np.concatenate([q.a, grey(q.a)], 1) for q in a], 0).astype(np.float32); s.save(f'{OUT}/anzeigen-kampf.png', 1)


def dials():
    """The same signs alone and large, in color and in grey."""
    s = Stage(1280, 1240); s.a[:] = hx('5c5478'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True)
    for i, v in enumerate((0., .3, .65, 1.)): post(s, 110 + 130 * i, 30, True, (v,), k=4); post(s, 760 + 130 * i, 30, False, (v,), k=4)
    cap('Our post: round, points to the right', 300, 104); cap('Their post: angular, points to the left', 950, 104)
    post(s, 90, 150, True, (.9, .6, .2), 2); post(s, 420, 150, False, (.9, .6, .2), 2); cap('In the size of the game', 260, 190); arrives(s, 700, 140, '14', True); arrives(s, 860, 140, '9', False); arrives(s, 1020, 140, '+7', True); cap('A second delivery arrives', 860, 190)
    for i in range(4): moons(s, 130 + 130 * i, 240, i)
    cap('Yawns', 320, 270); glasses(s, 760, 236); glasses(s, 940, 236, True); cap('Pulled with care, pulled too fast', 880, 270)
    c = __import__('quarryprince'); from raster import Canvas
    for i, v in enumerate((1., .66, .33, 0.)): k = Canvas(80, 80, 40, 10, yaw=36, pitch=9); k.world = np.eye(3) * 1.2; k.stretched = True; c.tower(k, np.zeros(3), v); s.sprite(k.finish(c.MATS, front=-1)[0], 40, 70, 110 + 140 * i, 440, 2)
    cap('The tower loses a storey with each third', 320, 462)
    P = __import__('postsnail')
    for i, n in enumerate(P.SIGNS): k = Canvas(60, 50, 30, 20, yaw=30, pitch=9, mirror=True); P.parcel(k, np.zeros(3), np.eye(3), n); s.sprite(k.finish(P.MATS, front=-1)[0], 30, 30, 760 + 130 * i, 400, 3); cap(('August', 'Laugh', 'Blue')[i], 760 + 130 * i, 462)
    bell(s, 340, 510); s.a[620:1240] = grey(s.a[:620]); s.a = s.a.astype(np.float32); s.save(f'{OUT}/anzeigen.png', 1)



def pair(s, name, foe=None, title='', him=None, her=None):
    """A place with a moment of a fight in it, without any signs, and below the same in grey."""
    a = moment(name, foe, title).a if foe else s; return np.concatenate([a, grey(a)], 0)


def places():
    """The easy road, the hard one, and what they look like in grey."""
    for name, rows in (('ort-lane', (('lane', of('kite')), ('shady', of('weathercock')))), ('ort-noon', (('noon', of('deckchair')), ('wet', of('beachball')))), ('ort-supper', (('supper', of('napkin')), ('kitchen', of('toast'))))):
        a = np.concatenate([pair(None, p, f) for p, f in rows], 1); s = Stage(*a.shape[1::-1]); s.a = a.astype(np.float32); s.save(f'{OUT}/{name}.png', 1)
    import story; f = lambda far: story.place('closing', rays=.3, far=far).a

    def second():                                                                               # from the second trip on: the ground with two trails
        kept = story.Stage.layer; story.Stage.layer = lambda s, n, *a, **k: kept(s, n.replace('lane_ground', 'lane_two_ground'), *a, **k)
        try: return story.place('lane', rays=.3).a
        finally: story.Stage.layer = kept
    a = np.concatenate([np.concatenate([f(None), f('closing_six_far')], 1), np.concatenate([f('closing_dusk_far'), second()], 1)], 0); s = Stage(*a.shape[1::-1]); s.a = a.astype(np.float32); s.save(f'{OUT}/ort-closing.png', 1)


def world():
    """The map before and after the rain, and the planet between two that are known."""
    import chart, map_yesterday as m
    a = [np.kron(m.paint(True, o), np.ones((2, 2, 1))) for o in (False, True)]; s = Stage(1280, 392); s.a = np.concatenate(a, 1).astype(np.float32); s.save(f'{OUT}/karte.png', 2)
    t = Stage(800, 330); t.a[:] = hx('14142c'); t.a = t.a.astype(np.float32)
    for p, x, name in ((chart.envelope(), 130, 'The Post Office'), (chart.postcards(), 400, 'Yesterday'), (chart.postcards(True), 660, 'afterwards')): t.sprite(p, p.shape[1] // 2, p.shape[0] // 2, x, 172, 3); t.text(name, x, 300, 'f0dcc8', 2, None, True)
    t.save(f'{OUT}/planet.png', 2)


def clothes():
    """A postage stamp that was postmarked at six. Coat and vest are full, so it sticks to the shaft of Tau's front boot."""
    line('kleidung', [[('before', tau(look='tent')), ('the stamp', tau(look='stamp')), ('shoots', tau('shoot', 2, 'stamp')), ('at rest', tau('rest', look='stamp', bare=True)), ('sits', tau('sit', look='stamp'))]], k=4, width=1900)


def gems_():
    """Turquoise with the dark veins of its rock, larimar with light at the bottom of the sea on it, and spinel like the last drop in a glass."""
    import gear
    from gear import ramp
    gear.MATS |= {'turquoise': (ramp('0c4454', '18808c', '34b4b4', '5cc8c0', '90e4d8'), .35), 'larimar': (ramp('2c6ca4', '58a4d4', '74bce4', '9cd4f0', 'd4f0fc'), .35), 'spinel': (ramp('28104c', '5c2488', '9844c0', 'b868dc', 'e0a4f4'), .8)}; out = []
    for g in ('turquoise', 'larimar', 'spinel'):
        for im in (gear.cut(g).copy(), gear.raw(g).copy()):
            yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(float); m = (im[..., 3] > 0) & (im[..., :3].sum(-1) > 150)
            if g == 'turquoise': q = m & ((np.abs(yy - 9 - .5 * (xx - 6) - 1.6 * np.sin(xx)) < .55) | (np.abs(xx - 13 - .4 * (yy - 12) - 1.4 * np.sin(yy * .9)) < .5)); im[q, :3] = (76, 60, 60)
            if g == 'larimar': w = np.sin(xx * .9 + 1.5 * np.sin(yy * .7)) + np.sin(yy * 1.1 + 1.4 * np.sin(xx * .6 + 1)); q = m & (np.abs(w) < .26); im[q, :3] = (im[q, :3] * .2 + 204).astype(np.uint8)
            out.append(im.astype(np.float32) / 255)
    return out


def small():
    """What one finds, and what the lids look like."""
    import story_yesterday as sy, tin, nightboy as nb
    from raster import Canvas, rot, slab
    s = Stage(1380, 900); s.a[:] = hx('3c3454'); s.a = s.a.astype(np.float32); cap = lambda t, x, y: s.text(t, x, y, 'f0dcc8', 2, None, True); big_ = lambda im, x, y, k: s.paint(np.kron(im, np.ones((k, k, 1), np.float32)), x, y)
    for n, x, t in (('lane', 20, 'the tin of August Lane'), ('noon', 470, 'the tin of the Bay at Noon'), ('supper', 920, 'the tin of Supper Square')): im = np.asarray(__import__('PIL.Image', fromlist=['Image']).fromarray(tin.lid(n)).resize((450, 189), 0)); big_(im.astype(np.float32) / 255, x, 20, 1); cap(t, x + 220, 222)
    G = gems_()
    for i, n in enumerate(('Turquoise', 'Larimar', 'Spinel')): x, (a, b) = 40 + 440 * i, G[2 * i:2 * i + 2]; big_(a, x, 270, 8); big_(b, x + 200, 270, 4); big_(a, x + 210, 380, 2); big_(a, x + 272, 392, 1); cap(n, x + 100, 484)
    def torch(c):
        D = rot('z', 14); g = lambda x, y=0, z=0: D @ np.array([x, y, z], float); c.tube([g(-24), g(8)], [5], 'torch'); c.tube([g(7), g(18)], [5.4, 10.5], 'torch'); c.hull(g(19), slab(1.6, 11, 11, 3), 'torch', R=D); c.blob(g(20.6), (2, 9.4, 9.4), 'beam', R=D); c.hull(g(-4, 4.6), slab(3.2, 1.2, 2, .5), 'glove', R=D); c.hull(g(-25), slab(1.4, 5.4, 5.4, 1.4), 'glove', R=D)
        for x in (-19, -16, -13): c.tube([g(x, 5.2 * np.cos(a), 5.2 * np.sin(a)) for a in np.linspace(0, 6.3, 19)], [.7], 'sheet', new=False)
    c = Canvas(72, 56, 36, 28, yaw=30, pitch=10); torch(c); big_(c.finish(nb.MATS, front=1)[0].astype(np.float32) / 255, 40, 530, 5); cap('Torch', 220, 840)
    shrink = lambda q, a, b, c_, d: q.a[b:d:2, a:c_:2]
    q = shrink(sy.lastpage(), 176, 36, 466, 404); im = np.ones((*q.shape[:2], 4), np.float32); im[..., :3] = q; big_(im, 480, 550, 1); cap('Calendar with one page', 552, 850)
    b = sy.Stage(); b.a = b.a.astype(np.float32); b.a[:] = hx('3c3454'); sy.paper(b, 60, 90, 580, 390, 'd4b4bc', folds=(), seed=6); r = np.random.default_rng(8); yy, xx = np.mgrid[0:480, 0:640].astype(float)
    for _ in range(9): x, y, w = r.uniform(110, 530), r.uniform(120, 360), r.uniform(4, 13); m = np.hypot(xx - x, yy - y) < w * (1 + .25 * np.sin(5 * np.arctan2(yy - y, xx - x) + x)); b.a[m] = b.a[m] * .62 + hx('5c6ca4') * .38
    k = b.a.copy(); l = sy.Stage(); l.a = k[:, ::-1].astype(np.float32); [sy.write(l, t, 110 + 24 * i, 170 + 74 * i, 22, '6c74a8', seed=5 + i) for i, t in enumerate(('To the', '', ''))]; yy2 = np.sin(xx / 9) * 5 + np.sin(xx / 5.3 + 1) * 3; [l.a.__setitem__((np.abs(yy - y - yy2) < 2.6) & (xx > a_) & (xx < b_) & (np.sin(xx / 23) > -.6), hx('6c74a8')) for y, a_, b_ in ((236, 130, 420), (310, 150, 380))]; m = sy.noise(480, 640, 12, 3, 5) > .44; b.a = np.where(m[..., None], l.a[:, ::-1], k)                                     # seen from the other side. Only two words can be read: the rest belongs to the finale
    q = shrink(b, 40, 60, 600, 410); im = np.ones((*q.shape[:2], 4), np.float32); im[..., :3] = q; big_(im, 790, 540, 2) if q.shape[1] < 300 else big_(im, 800, 446, 1); cap('Blotting paper', 1080, 880)
    s.a = s.a.astype(np.float32); s.save(f'{OUT}/kleines.png', 1)


def still(n):
    import story_yesterday; getattr(story_yesterday, n)().save(f'{OUT}/szene-{n}.png', 2)


JOBS = dict(clothes=clothes, small=small, places=places, world=world, children=children, tau_moves=tau_moves, riva_moves=riva_moves, bosses=bosses, foes=foes, known=known, shapes=shapes, fight=fight, dials=dials)
SCENES = {n: functools.partial(still, n) for n in __import__('story_yesterday').NAMES.values()} | {'another_morning': functools.partial(still, 'another_morning')}


def one(n): (JOBS | SCENES)[n]()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); L = sys.argv[2:] or list(JOBS | SCENES)
    with ProcessPoolExecutor(4) as ex: list(ex.map(one, L))
