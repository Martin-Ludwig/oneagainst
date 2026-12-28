"""The stills of the eighteenth act, in the nicest town there is.

What counts lies above y 335, for below it stands what is said. Nothing here is red but the cloth. The town is smooth and even
at the beginning, and a little crooked at the end."""
import functools
import numpy as np
import baker, hero, partner, portrait, queuefolk as q, scene_pass as pass_, scene_sugar as town, seventhlayer
from PIL import Image
from clock import drum
from raster import bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, place
from story_august import rect
from story_evenfield import her, hum, made, tie
from story_low import child, grid
from story_passage import HF, NIGHT, PF, done, low, of, riva as riva_, seg
from story_post import f32
from story_yesterday import GLYPHS, clip, paper, planks, write
from sugarloaf import SUGAR, bow
import story_evenfield, story_shelf

for m in (story_evenfield.MATS, q.MATS): [m.setdefault(k, v) for k, v in (SUGAR | q.MATS).items()]
GLYPHS.setdefault('F', (1., [[(0, 0), (0, 1.7), (.95, 1.7)], [(0, .92), (.75, .92)]]))
riva = functools.partial(riva_, band=True)
CALM = dict(sheathed=True, bare=True)
def tau(pose='rest', i=1, bow_=False, **kw): return (hero.draw_bow if bow_ else hero.draw_cane)(of(HF, pose, i, hero.stills()) | CALM | kw)[0], hero.OX, hero.H - hero.OY


# ---------------------------------------------------------------- who lives here

LIVES = (dict(coat='mint', hat='sand', build='round', hair='snowy'), dict(coat='lilac', hat='milk', build='tall', hair='fox'), dict(coat='sand', hat='mint', build='bent', hair='snowy', hatless=True), dict(coat='sky', hat='sand', build='round', hair='coal'), dict(coat='milk', hat='lilac', build='tall', hair='coal'), dict(coat='ochre', hat='sage', build='bent', hair='snowy'), dict(coat='plumcoat', hat='ochre', build='round', hair='fox'))
q.townsfolk.HANDS |= dict(clap=((3, 34, 19), (-3, 34, 19)), forked=((17, 40, 12), (-14, 14, 8)), arms=((24, 34, 9), (-24, 34, 9)), chew=((4, 36, 17), (-14, 14, 8)))


def lives(i, look='smile', prop=None, sit=False, fork=False, S=1.):
    """Somebody from Sugarloaf. smile: the way all of them look at the beginning. talk, wow, chew and glad come later."""
    d = dict(LIVES[i % len(LIVES)]); c = q.townsfolk.folk(look='shut' if look in ('smile', 'glad') else 'calm', prop=prop, gear=None, trousers=('coal', 'case', 'denim')[i % 3], S=S, sit=sit, room=40, **d); b = d['build']; h, k = q.head(b, S); ink = hexc('241c2c')
    if look in ('smile', 'glad'):                                                       # the same bow of a mouth on every face
        [c.dot(h(x, 39.6 + .16 * x * x, 11.6), 1, 1, hexc('8c3444')) for x in np.arange(-4, 4.1, .8)]; [c.dot(h(4.4 * s + x, 48.4 + (1 - abs(x) * .6), 11.2), 1, 1, ink) for s in (-1, 1) for x in (-2, -1, 0, 1, 2)]
    if look == 'wow': [(c.dot(h(4.4 * s, 48.4, 11.4), 4, 6, hexc('fffcf4')), c.dot(h(4.4 * s, 48.4, 11.8), 2, 3, ink)) for s in (-1, 1)]
    if look in ('wow', 'talk'): c.blob(h(0, 39.8, 10.6), ((2.6 if look == 'wow' else 3.8) * k, (3.4 if look == 'wow' else 2.6) * k, 1.8 * k), 'inner')
    if look != 'smile': [c.tube([h(2 * s, 53.4 + 2.6 * (look == 'wow'), 11.8), h(7 * s, 53.4 + 1.6 * (look in ('wow', 'glad')), 10)], [1.3 * k], d['hair']) for s in (-1, 1)]
    if fork or prop in ('forked', 'chew'):
        B = q.townsfolk.BUILDS[b]; up = B['leg'] * (1 if not sit else 6 / B['leg']) + B['tall'] - 33; e = q.townsfolk.HANDS[prop][0]; a = np.array([e[0], e[1] + up, e[2] + B['lean'] * 1.1], float) * S; D = rot('z', 76) if prop == 'chew' else np.eye(3); t = lambda x, y: a + D @ np.array([x, y, 1.5]) * S
        c.tube([t(0, -5), t(0, 11)], [1.1 * S], 'steel'); c.tube([t(-3.4, 18), t(-3.4, 12.6), t(3.4, 12.6), t(3.4, 18)], [1.1 * S], 'steel'); c.tube([t(0, 12), t(0, 19)], [1.1 * S], 'steel')
        if prop == 'chew': c.blob(t(0, 18), (3.6 * S, 3. * S, 3 * S), 'sponge')
    return q.done(c)


def flowers(n=16, seed=3, wide=26, high=22):
    """More flowers than anybody can hold."""
    import bouquet
    def paint(c):
        g = np.random.default_rng(seed)
        for i in range(n):
            a = i * 2.4; r = np.sqrt((i + .5) / n); p = np.array([wide * r * np.cos(a), 30 + high * r * np.sin(a), 11 * (1 - r)]); c.tube([(0, 6, 0), p], [1.1], 'husked'); bouquet.bloom_(c, p, rot('z', g.uniform(-20, 20)), 7.4, ('lilac', 'honey', 'bloom', 'water', 'grape')[i % 5], (0, 1, 0, 2, 1)[i % 5])
        for x, y in ((-22, 16), (22, 16), (-10, 8), (11, 8)): c.blob((x, y, -2), (3.4, 7, 2), 'husked', R=rot('z', x * 3))
    return made(100, 82, paint, 0, 6, 10)


def cake(n=7, **kw): p = seventhlayer.frames(n)['idle'][0] | dict(asleep=1.) | kw; return seventhlayer.draw(p)[0], seventhlayer.OX, seventhlayer.H - seventhlayer.OY


def slice_(layers=2, bite=False):
    """A slice on a plate. Every further one has more layers."""
    S = (('sponge', 'soapy'), ('soapy', 'lilac'), ('stale', 'icing'), ('sponge', 'mintp'), ('soapy', 'icing'), ('stale', 'lilac'), ('soapy', 'icing'))
    def paint(c):
        c.hull((0, 1, 0), drum(1, 25, 28, 28), 'icing'); c.hull((0, 2.2, 0), drum(.4, 22, 28), 'mintp')
        for i in range(layers):
            y = 6.4 + 8 * i; a, b = S[(i + 7 - layers) % 7]; tri = lambda y0, h: [((0, 1, 0), h), ((0, -1, 0), h), ((0, 0, 1), 9), ((-.86, 0, -.5), 8), ((.86, 0, -.5), 8)]
            c.hull((0, y, 0), tri(y, 3.6), a, R=rot('y', 20)); c.hull((0, y + 4, 0), tri(y, 1.2), b, R=rot('y', 20)); [c.tube([(x, y + 4, 9), (x, y + 1.4 + (j % 2), 9.6)], [1.7], b, new=False) for j, x in enumerate((-9, -3, 4, 10))]
        y = 6.4 + 8 * layers - 1; c.blob((1, y + 2, 2), (4, 3.8, 4), 'cherry'); [c.blob((x, yy, 10), r, 'soapy') for x, yy, r in ((-18, 12, 2.4), (19, 8 + 5 * layers, 3), (-15, 6 + 7 * layers, 1.8))]
        if layers > 4: c.tube([(-7, y - 2, 4), (-8, y + 9, 4)], [1.7], 'wax'); c.blob((-8, y + 12, 4), (1.6, 2.8, 1.6), 'flame')
    return made(76, 34 + 9 * layers, paint, 14, 12, 8)


def table(w=70, m='bloom'):
    def paint(c): c.hull((0, 27, 0), slab(w / 2, 1.6, 15, .6), m); c.hull((0, 20, 15), slab(w / 2, 6.6, .6, .3), m); [c.tube([(s * (w / 2 - 4), 26, 8), (s * (w / 2 - 4), 0, 8)], [2.2], 'trunk') for s in (-1, 1)]; [c.blob((x, 16, 15.8), (2.6, 2.6, 1), 'lilac') for x in np.arange(-w / 2 + 8, w / 2 - 4, 13)]
    return made(w + 34, 58, paint, 0, 14, 8)


@functools.cache
def crooked(name, kind):
    """The town when nobody watches over it any more: one roof higher, one lower, and every window as its people want it."""
    keep = town.finish; got = {}; town.finish = lambda img, n, *a: got.setdefault('a', np.concatenate([np.repeat(img[:1], 20, 0), img]))
    try: getattr(town, 'far_' + kind)(name, lean=.055, mixed=True)
    finally: town.finish = keep
    a = clip(got['a']); a = np.dstack([a, np.ones(a.shape[:2])]); return np.kron(a[::2, ::2], np.ones((2, 2, 1))).astype(np.float32)


def street(name='avenue', things=lambda x, k: False, after=False, **kw): return f32(place(name, rays=.35, show=things, far=crooked(name, name) if after else None, **kw))


# ---------------------------------------------------------------- arrival

def dents():
    """Somebody is delighted with the ship, and above all with its dents."""
    s = street(things=lambda x, k: k < .5 and x < 260); big(s, tie(), 424, 322, 2); f32(s); big(s, lives(0, prop='clap'), 116, 322, 3); big(s, lives(1, prop='point'), 40, 312, 2); return done(f32(s))


def seat(w=150):
    def paint(c):
        for x in (-w / 2 + 12, w / 2 - 12): c.tube([(x, 0, 7), (x, 14, 6)], [1.8], 'mintp'); c.tube([(x, 0, -6), (x, 15, -6), (x, 40, -10)], [1.8], 'mintp')
        for z in (-4, 1.4, 6.8): c.tube([(-w / 2, 15, z), (w / 2, 15, z)], [2.4], 'creamp')
        for y in (24, 31, 38): c.tube([(-w / 2, y, -9), (w / 2, y, -9)], [2.4], 'creamp')
    return made(w + 20, 64, paint, 0, 10, 8)


def armful():
    """One gets flowers here for sitting down, and more for standing up again."""
    s = street(things=lambda x, k: k < .5); [big(s, lives(i, prop='clap'), x, 270, 1 + (i % 2) * 0 + 1, x > 320) for i, x in ((4, 44), (6, 104), (5, 548), (3, 604))]; f32(s)
    big(s, seat(), 270, 330, 3); big(s, tau('sit'), 226, 322, 4); f32(s); big(s, flowers(19, 3, 27, 21), 268, 318, 3); big(s, riva('rest', 1), 466, 332, 4, True); return done(f32(s))


def everybodys_cake():
    """It is higher than the doors. Everybody loves it, and there is not one crumb on anybody's fork."""
    s = f32(place('baking', rays=.35, show=lambda x, k: False)); big(s, table(150), 330, 330, 3); f32(s); s.glow(330, 160, 360, 330, 'fff4d8', .35); f32(s); big(s, cake(), 330, 254, 2)
    for x, i, p, k in ((44, 0, 'forked', 3), (118, 4, 'clap', 3), (570, 2, 'forked', 3)): big(s, lives(i, prop=p), x, 330, k, x > 320)
    big(s, tau('rest', 1), 196, 334, 3); big(s, riva('rest', 1), 474, 334, 3, True); return done(f32(s))


def kitchen(name, tone=1.): s = f32(place(name, rays=.3, show=lambda x, k: k < .57 and not 230 < x < 480)); s.a = s.a * tone; return f32(s)


def no_sleep():
    """The baker has not slept for two years, and he looks to the door before he says why."""
    s = kitchen('ovens', .86); s.glow(330, 170, 420, 300, 'ffc070', .3); f32(s); big(s, baker.baker('peek'), 372, 318, 3); big(s, tau('rest', 1), 118, 332, 4); big(s, riva('rest', 1), 556, 332, 4, True); return done(f32(s))


def medals():
    """A whole wall of them. The one that he points to is for modesty, and it is the largest."""
    s = Stage(); a = np.zeros((town.H, town.W, 3)); town.tiles(a, 0, 300, 'dce4e4', 'b8c8d0', 22); r = np.random.default_rng(8)
    for j in range(4):
        for i in range(10):
            x, y = 34 + 34 * i + 17 * (j % 2), 24 + 42 * j
            if np.hypot(x - 188, (y - 58) * 1.1) < 48: continue
            town.rosette(a, x, y, 1.05, ('b494e4', '74b8ac', 'e8b850', '88a8dc')[(i * 3 + j) % 4])
    town.rosette(a, 188, 50, 3.1, '9470d0', 'fff8e0'); town.cup(a, 188, 60, .8); s.a[:] = np.kron(a[:240, :320], np.ones((2, 2, 1))); s.a *= .92; f32(s); yy, xx = grid(); m = yy > 296; s.a[m] = hx('8c98a8'); m = (yy > 290) & (yy < 298); s.a[m] = hx('b07c50'); f32(s); s.glow(376, 100, 260, 240, 'fff4c8', .4); f32(s)
    im, ox, oy = baker.baker('happy'); big(s, (im, ox, oy), 540, 330, 3, True); big(s, riva('rest', 1), 84, 332, 4); big(s, tau('rest', 1), 236, 334, 4); return done(f32(s))


def in_the_way():
    """They still smile, and there is no way past them."""
    s = street('shouting', things=lambda x, k: k < .5)
    for x, i in ((330, 1), (404, 4), (478, 1 + 3), (560, 1), (620, 4)): big(s, lives(i + 7 * (x > 500), prop='arms'), x, 300, 2)
    for x, i in ((350, 0), (446, 5), (540, 3)): big(s, lives(i, prop='arms'), x, 328, 3)
    big(s, tau('rest', 1), 216, 334, 4); big(s, riva('rest', 1), 72, 332, 4); return done(f32(s))


# ---------------------------------------------------------------- the end

def plate(n=2, look='wow'):
    """The first slice goes to the guest. n: how many layers it has, for the next one is always larger."""
    s = f32(place('baking', rays=.35, show=lambda x, k: False)); W_ = ((40, 0), (112, 4), (184, 6), (470, 5), (536, 3), (606, 1))
    for x, i in W_: big(s, lives(i, look if n < 3 else 'smile', 'forked' if n < 3 else 'clap'), x, 316, 2 + (x in (40, 606)), x > 320)
    f32(s); s.glow(320, 200, 340, 330, 'fff4d0', .30); f32(s); big(s, tau('rest', 1), 268, 316, 4); f32(s); big(s, table(76), 372, 348, 3); big(s, slice_(n), 372, 272, 3); return done(f32(s))


def first_slice(): return plate()
def larger(): return plate(4)
def largest(): return plate(7)


def hug():
    """The baker has waited two years for that one word, and now there is flour on the red cloth."""
    s = f32(place('baking', rays=.35, show=lambda x, k: False)); [big(s, lives(i, 'wow', 'forked'), x, 300, 2, x > 320) for x, i in ((40, 0), (104, 4), (546, 3), (606, 1))]; f32(s); s.glow(320, 190, 420, 330, 'fff0c8', .34); f32(s); big(s, tau('hurt', 0), 282, 334, 4); big(s, baker.baker('hug'), 366, 334, 3); r = np.random.default_rng(3)
    for i in range(26): x, y = 330 + int(r.normal(0, 60)) // 2 * 2, 120 + int(r.normal(0, 60)) // 2 * 2; rect(s, x, y, x + 4, y + 4, 'ffffff')
    big(s, riva('rest', 1), 502, 334, 4, True); return done(f32(s))


def all_at_once():
    """Now they eat it, and everybody has something to say about it. The houses do not stand quite straight any more."""
    s = street('baking', after=True); s.a *= np.array([1.02, .98, .92], np.float32); f32(s); big(s, table(150), 330, 326, 3); f32(s); big(s, cake(3, bubbles=0.), 330, 250, 2)
    for x, i, l, p, k in ((50, 0, 'talk', 'forked', 3), (132, 2, 'talk', 'arms', 3), (214, 3, 'glad', 'chew', 3), (448, 5, 'talk', 'scold', 3), (528, 1, 'talk', 'chew', 3), (606, 6, 'glad', 'forked', 3)): big(s, lives(i, l, p), x, 332, k, x > 320)
    return done(f32(s))


def lullaby():
    """The children are in bed. Before the window stands the white ship and sings, and Riva stops at the door."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 5); s.a[:] = ramp(clip(.6 - .3 * yy / 480 + .2 * (n - .5)), [(0, '34305c'), (1, '6c649c')]); s.a[(xx % 48 < 6) & (yy < 300)] *= 1.12; m = yy > 300; s.a[m] = hx('3c3058'); s.a[(yy > 292) & (yy < 302)] = hx('847cb4'); s.a[m & ((yy - 300) % 26 < 3)] *= .8; f32(s)
    x0, x1, y0, y1 = 214, 486, 34, 232; w = Stage(); w.a[:] = ramp(yy / 260, [(0, '18204c'), (.6, '344c84'), (1, '6c80ac')]); r = np.random.default_rng(5)
    for _ in range(40): a, b = 2 * r.integers(107, 243), 2 * r.integers(16, 80); rect(w, a, b, a + 2, b + 2, 'fffbe0')
    f32(w); im, ox, oy = her(6, eyes=.45, legs=False); big(w, (im, ox, oy), 520, 300, 2, tint=np.array([.70, .70, .86], np.float32)); f32(w); w.glow(300, 190, 200, 160, 'fff0c0', .12); f32(w)
    rect(s, x0 - 14, y0 - 14, x1 + 14, y1 + 14, '241c40'); rect(s, x0 - 12, y0 - 12, x1 + 12, y1 + 12, 'd8d0e8'); s.a[y0:y1, x0:x1] = w.a[y0:y1, x0:x1]; rect(s, 346, y0, 354, y1, 'd8d0e8'); rect(s, x0 - 22, y1 + 8, x1 + 22, y1 + 20, 'f0e8f4'); f32(s); s.glow(350, 250, 560, 240, 'ffecc0', .16); f32(s)
    for k in (-1, 1): X = 350 + k * 156; rect(s, X - 18, 14, X + 18, 250, '6c5498'); [rect(s, X - 18 + 12 * j, 14, X - 14 + 12 * j, 250, '8c74bc') for j in range(3)]
    rect(s, 184, 10, 516, 16, 'c8a060'); f32(s); hum(s, 440, 96, .7)
    def bed(c):
        for x in (-46, 46): c.hull((x, 22 if x < 0 else 16, 0), slab(2.4, 22 if x < 0 else 16, 22, 1), 'creamp'); c.blob((x, 45 if x < 0 else 33, 20), 3, 'honey')
        c.hull((0, 15, 0), slab(45, 5, 21, 1), 'milk'); c.hull((-33, 23, 0), slab(9, 4, 18, 3), 'bloom')
        for z, m, t in ((-12, 'fox', 1), (10, 'coal', 0)): c.blob((-31, 32, z), (8.6, 8, 8.6), 'skin'); c.blob((-35, 35, z), (8.4, 8.4, 9), m); c.dot((-28 + 3, 32, z + 8), 4, 1, hexc('241c2c')); c.dot((-23, 33, z + 5), 3, 1, hexc('241c2c'))
        c.blob((8, 21, 0), (36, 8, 21), 'lilac'); [c.tube([(x, 22, 20), (x, 28.4, 10), (x, 28.6, -8)], [1.2], 'bloom') for x in (-18, -4, 10, 24)]; c.hull((-24, 24, 0), slab(4, 3.4, 20.6, 2), 'bloom')
    big(s, made(140, 84, bed, 24, 30, 26), 160, 318, 3, tint=np.array([.84, .82, 1.], np.float32)); f32(s); big(s, riva('rest', 1), 560, 334, 4, True, tint=np.array([.86, .84, 1.], np.float32)); return done(f32(s))


def empty_bowl():
    """She has eaten her soup and still holds the bowl. The song is one that she ought not to know."""
    s = f32(place('avenue', rays=0., show=lambda x, k: k < .5, far=crooked('avenue', 'avenue'))); s.a *= np.array([.36, .38, .62], np.float32); f32(s); yy, xx = grid(); r = np.random.default_rng(2)
    for x, y in ((38, 140), (118, 128), (230, 146), (430, 140), (520, 128), (598, 146)): s.glow(x, y, 80, 80, 'ffd080', .4)
    f32(s); s.glow(330, 240, 420, 260, 'ffd8a0', .3); f32(s); big(s, seat(150), 320, 330, 3); big(s, riva('bowl', 0, bowl='empty'), 390, 326, 4, True); big(s, tau('sit', bow_=True), 236, 322, 4); return done(f32(s))


def logbook():
    """The page of this day: a slice, and somebody has bitten into it at last."""
    s = Stage(); s = planks(s); s.a = s.a * .5; yy, xx = grid(); f32(s); rect(s, 70, 24, 572, 336, '34508c'); rect(s, 70, 332, 572, 338, '1c2c5c'); [paper(s, *b, 'fbf0d4', (), 4 + i) for i, b in enumerate(((82, 32, 320, 326), (320, 32, 560, 326)))]; m = (np.abs(xx - 320) < 26) & (yy > 32) & (yy < 328); s.a[m] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m]; f32(s)
    for y in range(66, 320, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, line in enumerate(('One cake,', 'two years.', 'Terrible,', 'at last.')): write(s, line, 344, 98 + 34 * j + 34 * (j > 1), 12.4, '3c4c80', 3 + j, k=2.6)
    pen = lambda pts, c='3c4c80', w=1.7: [s.a.__setitem__(seg(xx, yy, p, r) < w, hx(c)) for p, r in zip(pts, pts[1:])]; A, B, C_ = (128, 222), (268, 222), (268, 128); t = np.linspace(0, 1, 9)
    m = (xx > 128) & (xx < 268) & (yy < 222) & (yy > 146); s.a[m & ((yy - 146) // 25 % 2 == 0)] = hx('e8d8f0'); bite = np.minimum(np.minimum(np.hypot(xx - 128, yy - 142), np.hypot(xx - 118, yy - 168)), np.hypot(xx - 146, yy - 134)); s.a[m & (bite < 27)] = hx('fbf0d4')
    a = np.radians(np.linspace(68, -34, 11)); pen([(128, 222), (268, 222), (268, 146), (174, 146)]); pen([(133, 194), (143, 178), (154, 162), (166, 154), (174, 146)]); pen([(128, 222), (133, 194)]); [pen([(150 + (y < 180) * 14, y), (268, y)], w=1.2) for y in (171, 197)]; pen([(196, 146), (198, 154), (206, 154), (208, 146)]); pen([(236, 146), (238, 157), (246, 157), (248, 146)])
    b = np.linspace(0, 6.3, 19); pen([(222 + 10 * np.cos(u), 134 + 10 * np.sin(u)) for u in b], '9070c4', 2); pen([(224, 124), (230, 108), (242, 104)], '9070c4'); pen([(108, 234), (290, 234)]); pen([(108, 234), (122, 242), (276, 242), (290, 234)]); f32(s); s.glow(320, 180, 640, 380, 'ffe8b8', .12); s.vignette(); return low(f32(s), 340, 360)


# ---------------------------------------------------------------- pictures in the picture

def daub(s, x0, y0, x1, y1):
    """The oldest picture of The Portrait: a white ship comes down on a meadow. Below her the paint is newer, thicker, and goes in another direction."""
    yy, xx = grid(); n, f = noise(480, 640, 30, 3, 7), noise(480, 640, 5, 2, 9); w = Stage(); v = (yy - y0) / (y1 - y0); w.a[:] = ramp(clip(v + .10 * (n - .5) + .05 * np.sin(xx / 9 + 5 * n)), [(0, '6c94bc'), (.5, 'b8ccc8'), (.70, 'ecdcac'), (.72, '8cac78'), (1, '5c8460')]); f32(w)
    im, ox, oy = her(-3, eyes=.45, legs=True); cx = (x0 + x1) // 2; big(w, (im, ox, oy), cx + 2, y0 + 176, 1); f32(w)
    e = ((xx - cx) / 96) ** 2 + ((yy - y0 - 208) / 34) ** 2 + .7 * (n - .5); m = e < 1; stroke = np.sin(yy / 3.4 + 1.8 * np.sin(xx / 26) + 3 * f); w.a[m] = ramp(clip(.55 + .22 * stroke + .3 * (f - .5)), [(0, '8cb088'), (.5, 'b0cc98'), (1, 'd8e4b4')])[m]; r = (e > .92) & (e < 1.04); w.a[r] = w.a[r] * .88; f32(w)
    w.a *= (.95 + .10 * (noise(480, 640, 3, 1, 4)))[..., None]; w.a *= np.array([1.0, .95, .84], np.float32); f32(w); s.a[y0:y1, x0:x1] = w.a[y0:y1, x0:x1]; return f32(s)


def framed(s, x0, y0, x1, y1): rect(s, x0 - 22, y0 - 22, x1 + 22, y1 + 22, '241c38'); rect(s, x0 - 20, y0 - 20, x1 + 20, y1 + 20, '8c5c1c'); rect(s, x0 - 20, y0 - 20, x1 + 16, y1 + 16, 'd8a438'); rect(s, x0 - 14, y0 - 14, x1 + 14, y1 + 14, 'b0801c'); rect(s, x0 - 10, y0 - 10, x1 + 10, y1 + 10, 'f0cc68'); rect(s, x0 - 4, y0 - 4, x1 + 4, y1 + 4, '3c2438')


def painted_over():
    """The Portrait alone, late at night, before the one picture that it has never shown to anybody."""
    s = kitchen('shelves', .4); s.a *= np.array([.8, .84, 1.16], np.float32); f32(s); s.glow(210, 180, 560, 420, 'ffc878', .5); f32(s); framed(s, 58, 48, 350, 292); daub(s, 58, 48, 350, 292); p = portrait.frames()['look'][1] | dict(pale=1., eyes='open'); im = portrait.draw(p)[0]; f32(s); big(s, (im, portrait.OX, portrait.H - portrait.OY), 500, 332, 2, tint=np.array([.96, .92, .92], np.float32)); return done(f32(s))


def sketch():
    """What The Portrait gives away: the town in pencil, a little crooked."""
    w, h = 260, 200; a = crooked('avenue', 'avenue')[36:36 + 210, 200:200 + 273]; g = a[..., :3] @ np.array([.3, .59, .11]); im = np.asarray(Image.fromarray((clip(g) * 255).astype(np.uint8)).resize((w // 2, h // 2), 1)).astype(float) / 255; e = np.hypot(np.gradient(im)[0], np.gradient(im)[1]); v = clip(1 - 5. * (e - .02)); n = noise(h // 2, w // 2, 4, 2, 5); paper_ = np.array(hx('fbf0d8')); ink = np.array(hx('4c5080')); t = clip(1 - v) * (.7 + .5 * n); hatch = ((np.arange(w // 2)[None] + np.arange(h // 2)[:, None]) % 4 < 1) & (im < .62); t = np.maximum(t, hatch * .4); img = paper_ * (1 - t[..., None]) + ink * t[..., None]; img[:4] = img[-4:] = paper_; img[:, :4] = img[:, -4:] = paper_
    out = np.dstack([img, np.ones(img.shape[:2])]); out[:14, -14:][np.add.outer(np.arange(14), -np.arange(14)) < 0] = 0; return np.kron(out, np.ones((2, 2, 1))).astype(np.float32)


def card_first():
    """The first recipe. Three things stand on it, and each has a tick."""
    s = Stage(320, 200); s.a = np.zeros((480, 640, 3), np.float32) + hx('fbf0d8'); s.w, s.h = 640, 480
    for y in (62, 104, 146): rect(s, 16, y, 244, y + 2, 'd4c0bc')
    rect(s, 0, 0, 260, 8, 'b494e4')
    for j, t in enumerate(('Flour', 'eggs', 'butter')): write(s, t, 58, 58 + 42 * j, 15, '6c4438', 3 + j, k=3); yy, xx = grid(); [s.a.__setitem__(seg(xx, yy, p, r) < 2, hx('5ca08c')) for p, r in (((24, 48 + 42 * j), (32, 58 + 42 * j)), ((32, 58 + 42 * j), (46, 34 + 42 * j)))]
    a = s.a[:200, :260]; a = np.dstack([a, np.ones(a.shape[:2])]).astype(np.float32); yy, xx = np.mgrid[0:200, 0:260]; m = np.hypot(xx - 214, yy - 170) < 22; a[m, :3] *= (.86, .78, .62); return a


SCENES = dict(dents='lovely-dents', armful='tau-mit-blumen', everybodys_cake='der-grosse-kuchen', no_sleep='der-baecker', medals='wand-voller-orden', in_the_way='im-weg', first_slice='vor-dem-teller', larger='groesseres-stueck', largest='groesstes-stueck', hug='umarmung', all_at_once='alle-kosten', lullaby='das-lied', empty_bowl='leere-schuessel', logbook='logbuch', painted_over='das-alte-bild')
NAMES = {f'sugar_{n}': n for n in SCENES}
ALL = tuple(NAMES)
