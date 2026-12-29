"""Key scenes of the Picnic Kingdom, painted by art/concept/hill.py and meant as drafts for its stills."""
import numpy as np
import crumbguard, emil, hero, kingant, oldking, partner, scene_picnic, sugarporter
from clock import drum
from picnic import LOADS, PICNIC, R, basket, beaker, crumb, facing, starcrumb
from raster import Canvas, bezier, crag, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_low import grid, soften

HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
MATS = PICNIC | {'plank': (R('2c1c34', '5c3c48', '946454', 'c89470', 'f0c898'), .1, .05), 'paper': (R('8c7868', 'c4b498', 'ecdcbc', 'fcf4dc', 'ffffff'), .05, .1), 'stone': (R('1c2040', '3c4468', '64709c', '98a8c8', 'd4e0f0'), .1, .04), 'moss': (R('1c3c44', '34645c', '5c9478', '9cc894'), .05, .05)}


def pick(F, k, i): return F[k] if isinstance(F[k], dict) else F[k][i]
def tau(pose='rest', i=1, draw=hero.draw_skies, **kw): return draw(pick(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, draw=partner.draw_cave, **kw): return draw(pick(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def ant(an='idle', i=1, **kw): return kingant.draw(kingant.frames()[an][i] | kw)[0], kingant.OX, kingant.H - kingant.OY
def folk(m, an='idle', i=1, **kw): return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY
def done(c, mats=MATS): return c.finish(mats, front=1)[0], c.ox, c.h - c.oy


def prop(w, h, paint, yaw=0, pitch=10, oy=8):
    c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return done(c)


def bench(c, w=66):
    """An iron bench from a park that nobody remembers. The plank on the left is worn: somebody has sat there for years."""
    for z in (-7, 0, 7): c.hull((0, 19, z), slab(w, 1.5, 3), 'plank')
    for y in (30, 37): c.hull((0, y, -11), slab(w, 2.4, 1.1), 'plank')
    for x in (-w + 7, 0, w - 7): c.tube(bezier([(x, 0, 9), (x, 14, 10), (x, 17, 0), (x, 0, -9)], 11), [1.7], 'stone'); c.tube([(x, 18, -10), (x, 40, -13)], [1.7], 'stone'); c.tube(bezier([(x, 19, 9), (x, 29, 12), (x, 30, 0), (x, 28, -11)], 11), [1.4], 'stone'); c.blob((x, 41, -13), 2.4, 'stone')
    for i in range(24): c.mark((-w + 8 + 1.2 * i, 20.6, 4 + 3 * np.sin(i * 1.7)), 1.2, 2)
    for x in (-w + 2, -20, 14, w - 6): c.blob((x, 20.6, -8), (5, 1.4, 2.6), 'moss')


def label(c, o, F, w=11, h=7, lines=2):
    """Card with a hole and a string. On it are four words that everybody has read wrong."""
    g = lambda x, y, z=0.: np.array(o, float) + F @ np.array([x, y, z], float); c.hull(g(0, 0), [((0, 0, 1), .6), ((0, 0, -1), .6), ((1, 0, 0), w), ((-1, 0, 0), w), ((0, 1, 0), h), ((0, -1, 0), h), ((-.8, .6, 0), w * .8 + h * .3), ((-.8, -.6, 0), w * .8 + h * .3)], 'paper', R=F)
    c.blob(g(-w + 2.4, 0, .5), (1.7, 1.7, .5), 'loaf', R=F); c.tube(bezier([g(-w + 2.4, 0, 1), g(-w - 5, 3, 1), g(-w - 7, -5, 0), g(-w - 12, -2, 0)], 9), [.6], 'mint')
    for j in range(lines):
        for x in np.arange(-w + 5.4, w - 1.6 - 3 * j, .8):
            if int(x * 2.3 + 40 + 5 * j) % 5: c.mark(g(x, 1.8 - 3.8 * j, 1), hexc('4c3460'), 3); (int(x * 1.7 + 30) % 3 == 0) and c.mark(g(x, 2.7 - 3.8 * j, 1), hexc('4c3460'), 3)


def cloth_(c, W2, D2, y, n=8, m=5, skip=lambda i, j: False):
    """The tablecloth lying over a hill. y(x, z) is how high the ground is."""
    a, b = 2 * W2 / (2 * n), 2 * D2 / (2 * m)
    for k in (0, 1):
        for i in range(2 * n):
            for j in range(2 * m):
                q = (i % 2) + (j % 2)
                if skip(i, j): continue
                x, z = -W2 + a * i, -D2 + b * j; p = [np.array([x + u * a, y(x + u * a, z + v * b), z + v * b]) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]; k == 0 and c.poly(p, ('white', 'linen', 'cloth')[q], normal=np.cross(p[3] - p[0], p[1] - p[0]), new=i + j == 0)
    for i in range(int(4 * W2)): x = -W2 + .5 * i; c.tube([(x, y(x, D2), D2), (x, y(x, D2) - 2.2, D2 + .8)], [.35], 'white', new=False) if i % 3 == 0 else None


MATS |= {'stain': (R('2c1444', '4c2468', '643484', '7c489c', '9464b0'), .5, -.12), 'linen': (R('a86888', 'd090a4', 'ecb4c0', 'f8ccd0', 'fcdcdc'), 0, -.06), 'cloth': (R('98587c', 'c07c98', 'dc98ac', 'f0b0bc', 'f8c4c8'), 0, -.06), 'white': (R('a08ca4', 'd0c0c8', 'f0e4e0', 'fcf4ec', 'fffcf8'), 0, -.02)}


def put(c, thing, x, y, z, s=1., turn=0.):
    """A house of scene_picnic.py on the cloth."""
    keep = c.world, c.shift, c.stretched; c.world = rot('y', turn) * s; c.shift = np.array([x, y, z], float); c.stretched = True; thing[4](c); c.world, c.shift, c.stretched = keep


# ---------------------------------------------------------------- the scenes

def grave(show=lambda x, k: k < .6):
    s = soften(place('graveyard', rays=.6, show=show), 1.2); s.a = np.clip(s.a * 1.12, 0, 1).astype(np.float32); s.glow(210, 210, 420, 380, 'a0c8f8', .22); return s


def wait():
    """He sits upright on one end of the bench and has left room for somebody."""
    s = grave(); big(s, prop(170, 70, bench), 300, 408, 4); big(s, oldking.draw('wait'), 208, 404, 4); s.glow(208, 200, 260, 260, 'c8dcff', .16); s.vignette(); dark(s, 404, 430, .16); return s


def beside():
    """Somebody sits down next to him, and that is all it takes."""
    s = grave(); big(s, prop(170, 70, bench), 320, 408, 4); big(s, oldking.draw('wait', nod=6), 212, 404, 4); big(s, tau('sit', nod=-14, handR=(12, 26, 10), elbowR=(0, -1, .4)), 440, 398, 4, True); s.glow(326, 240, 420, 300, 'ffe0b0', .16); s.vignette(); dark(s, 404, 430, .16); return s


def tag():
    """Shelf 88 is the smallest one. There is a cloth in it, folded very neatly, and a label that Emil knows by heart."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 3); s.a[:] = (hx('241c38') * (.8 + .4 * n)[..., None]); r = np.random.default_rng(5)
    def rack(c):
        for x in (-78, -26, 26, 78): c.hull((x, 52, 0), slab(2, 54, 12), 'plank')
        for y in (2, 36, 70, 104): c.hull((0, y, 0), slab(80, 1.6, 12), 'plank')
        for j, y in enumerate((4, 38, 72)):
            for i, x0 in enumerate((-76, -24, 28)):
                if (i, j) == (1, 1):
                    for k in range(5): c.hull((1, y + 2.4 + 3.4 * k, 2), slab(17 - .4 * k, 1.5, 9, 1), ('linen', 'white', 'cloth')[k % 3])
                    c.blob((9, y + 15, 10.4), (2.6, 2, 1), 'jam'); c.tube([(-6, y, 11), (-6, y + 17, 11.6), (-6, y + 18.4, 0)], [.8], 'mint'); continue
                x = x0 + 3
                while x < x0 + 44:
                    w = r.uniform(4, 9); h = r.uniform(10, 26); t = int(r.integers(5)); m = ('wicker', 'mint', 'shawl', 'enamel', 'paper')[t]; c.hull((x + w, y + h / 2, 0), slab(w - .6, h / 2, 9, .8), m) if t != 3 else c.hull((x + w, y + h * .35, 2), drum(h * .35, w - .8, 14), m); c.hull((x + w, y + h * .4, 9.6), slab(min(w * .55, 3), 2.4, .5), 'white'); x += 2 * w + 1.2
        for i, x in enumerate((-51, 1, 53)): [c.hull((x, y, 12.6), slab(7, 2, .5), 'white') for y in (2, 36, 70)]
        for a, b in ((-2.6, 0), (-1.8, 0), (-1, 0), (-2.6, .8), (-1, .8), (-2.6, -.8), (-1, -.8), (-1.8, 1.4), (-1.8, -1.4), (3, 0), (3.8, 0), (4.6, 0), (3, .8), (4.6, .8), (3, -.8), (4.6, -.8), (3.8, 1.4), (3.8, -1.4)): c.mark((a, 36 + b, 13.4), hexc('4c3460'), 3)
    big(s, prop(176, 120, rack, yaw=0, pitch=6), 300, 402, 4); s = soften(s, .8); s.a *= .78; s.a = s.a.astype(np.float32); s.glow(312, 200, 330, 260, 'ffd090', .42)
    E = emil.frames()['card'][1] | dict(card=0., handN=(19, 17, 6), handF=(15, 14, -4), nod=2); big(s, (emil.draw(E)[0], emil.OX, emil.H - emil.OY), 486, 398, 5)
    c = Canvas(60, 40, 30, 20, yaw=0, pitch=0); label(c, (0, 0, 0), np.eye(3), 13, 8); im, ox, oy = done(c); s.sprite(im, ox, oy, 352, 262, 5); s.glow(352, 250, 230, 150, 'fff0c0', .20); s.vignette(); dark(s, 398, 426, .16); return s


def view(evening=False):
    """The land below, and the top of the hill in front."""
    s = Stage(); far = np.kron(picture('hill_far')[..., :3], np.ones((2, 2, 1), np.float32)); s.a[:300] = far[20:320, 40:680]; s.a[300:] = s.a[299]
    if evening:
        yy, xx = grid(); l = s.a @ np.array([.3, .59, .11], np.float32); w = ramp(np.clip(yy / 230, 0, 1), [(0, '3c3c84'), (.35, '9464a0'), (.65, 'f0908c'), (.85, 'ffc890'), (1, 'ffe4a8')]); k = np.interp(yy, [150, 210, 300], [.80, .44, .32])[..., None]; s.a = (s.a * (1 - k) + w * (.45 + .75 * l[..., None]) * k); s.a *= np.array([1., .90, .92]); s.a = np.clip(s.a, 0, 1).astype(np.float32); s.glow(520, 196, 420, 220, 'ffd890', .5)
    return s


def ground_(s, top, evening=False, seed=4):
    yy, xx = grid(); n, f = noise(480, 640, 40, 3, seed), noise(480, 640, 5, 2, seed + 1); t = top + 5 * (f - .5); m = yy > t; c = [(0, 'c8e480'), (.12, '8cc85c'), (.5, '4c9450'), (1, '2c5c48')] if not evening else [(0, 'e8c078'), (.12, '9ca454'), (.5, '4c7050'), (1, '2c3c48')]; s.a[m] = (ramp(np.clip((yy - t) / 200 + (n - .5) * .3, 0, 1), c) * (.88 + .24 * f)[..., None])[m]; r = np.random.default_rng(seed)
    for i in range(240): x = r.uniform(0, 640); y = float(top[min(int(r.uniform(300, 470)), 479), int(x)]) + r.uniform(0, 1) ** 1.6 * 190 if np.ndim(top) == 2 else 0; l = int(r.integers(3, 8)) * 2; rect(s, x, y - l, x + 2, y, ('a4d068', '78b454', 'ccec88')[i % 3] if not evening else ('d0b468', '8c9850', 'f0d088')[i % 3])
    s.a = s.a.astype(np.float32)


def stain():
    """He knows this stain. She has understood what his kingdom is, and says it kindly."""
    s = view(); yy, xx = grid(); ground_(s, 262 + ((xx - 320) / 30) ** 2 * .42); y = lambda x, z: -.0022 * x * x - .004 * z * z
    def paint(c):
        cloth_(c, 104, 38, y, 9, 5); r = np.random.default_rng(2)
        for i in range(70): a = r.uniform(0, 6.283); q = r.random() ** .5; x, z = 34 + 15 * q * np.cos(a), 8 + 9 * q * np.sin(a); c.blob((x, y(x, z) + .1, z), (3, .5, 2), 'stain', new=i == 0)
        put(c, scene_picnic.left('basket'), -70, y(-70, -14), -14, .74, 18); [crumb(c, (x, y(x, z) + 1.4, z), (2.4, 2, 2.4), i) for i, (x, z) in enumerate(((-22, 20), (-10, 27), (4, 20), (66, 24), (80, 6), (58, -16), (-38, 26)))]
    big(s, prop(230, 130, paint, 0, 30, 44), 320, 366, 3); big(s, oldking.draw('bow', eyes='open'), 292, 366, 4); big(s, tau('rest', 1, nod=4), 118, 372, 4); big(s, riva('rest', 1, nod=2, handR=(18, 25, 9), elbowR=(0, -1, .4)), 536, 372, 4, True); s.vignette(); dark(s, 400, 440, .2); return s


def town(night=False):
    """From above, and that is how one sees it: streets, a square, a town hall, and hundreds who carry something home."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 50, 3, 7), noise(480, 640, 4, 2, 8); s.a[:] = (ramp(np.clip(.35 + (n - .5) * .7 + (f - .5) * .5, 0, 1), [(0, '2c6c44'), (.5, '64a854'), (1, 'b4d868')])); s.a = s.a.astype(np.float32); y = lambda x, z: -.0012 * x * x - .0012 * z * z
    P = scene_picnic; r = np.random.default_rng(3); road = lambda t: (-118 + 236 * t, 26 * np.sin(t * 4.4 - .8))
    def paint(c):
        cloth_(c, 132, 78, y, 11, 7)
        for k in range(3):
            for i in range(230):
                t = i / 230; x, z = (road(t) if k == 0 else (-6 + 10 * np.sin(t * 5), -72 + 142 * t) if k == 1 else (22 + 34 * np.cos(t * 6.283), 22 + 24 * np.sin(t * 6.283))); u, v = r.normal(0, 2.2, 2); c.blob((x + u, y(x, z) + .5, z + v), (1.8, .8, 1.6), 'crumb' if i % 4 else 'butter', new=False)
        for i in range(80): a = r.uniform(0, 6.283); q = r.random() ** .5; x, z = -74 + 22 * q * np.cos(a), 44 + 15 * q * np.sin(a); c.blob((x, y(x, z) + .1, z), (4, .5, 3), 'stain', new=i == 0)
        for th, x, z, k, a in ((P.townhall(1), 22, -20, .62, 0), (P.house(1), -34, -34, .56, 20), (P.house(2), -62, -16, .52, -10), (P.house(3), -92, -34, .56, 14), (P.house(4), 66, -42, .54, 30), (P.house(5), 92, -14, .58, -20), (P.house(6), 70, 26, .54, 8), (P.house(7), 100, 38, .52, -14), (P.house(8), -28, 36, .50, 10), (P.house(9), 48, 58, .52, -8), (P.house(10), 8, 60, .48, 12), (P.house(11), -112, 12, .50, 0), (P.tower(1), -20, -62, .66, 0), (P.left('cup'), 112, -56, .66, 0), (P.left('jar'), -108, -62, .72, 0), (P.left('fork'), 60, -68, .64, 0), (P.heaps(2), -44, 62, .6, 0), (P.heaps(4), 88, 62, .6, 0)): put(c, th, x, y(x, z), z, k, a)
        for i in range(46):                                                                                                  # they carry crumbs home, and one carries a leaf like a sail
            t = (i + .5) / 46; x, z = road(t) if i % 3 else (22 + 34 * np.cos(t * 6.283 * 2), 22 + 24 * np.sin(t * 6.283 * 2)); z += 1.6 * (-1) ** i; h = y(x, z) + 2
            [c.blob((x + d, h, z), (1.3, 1.2, 1.2), 'ant', new=d < 0) for d in (-1.8, 0, 1.9)]; (i % 4 == 0) and c.blob((x, h + 3, z), (2.4, 1.8, 2), ('butter', 'crumb', 'sugar')[i % 3]); (i == 20) and c.poly([(x - 5, h + 3, z), (x, h + 9, z), (x + 5, h + 3, z), (x, h + 1, z)], 'grass')
    big(s, prop(330, 240, paint, -8, 50, 108), 322, 252, 2); r2 = np.random.default_rng(9)
    for i in range(40): x, y0 = (r2.uniform(0, 640), r2.choice([r2.uniform(0, 60), r2.uniform(430, 476)])); [rect(s, x + 4 * np.cos(a), y0 + 4 * np.sin(a), x + 4 * np.cos(a) + 4, y0 + 4 * np.sin(a) + 4, 'fff8f0') for a in np.arange(5) * 1.257] and rect(s, x, y0, x + 4, y0 + 4, 'fcd050')
    s.a = s.a.astype(np.float32); m = np.zeros((480, 640)); d = np.hypot((xx - 60) / 130, (yy - 40) / 40); q = gf((((np.abs(xx - 120) < 62) & (yy < 118)) | ((np.abs(xx - 236) < 50) & (yy < 92))).astype(float), 5); s.a *= (1 - .34 * q)[..., None].astype(np.float32); s.vignette(); return s                             # the shadows of two pairs of boots


def kings():
    """Two kings with paper crowns, and the label between them. Only the small one reads it as it is written."""
    s = soften(place('hill', rays=.4, show=lambda x, k: k < .5), 1.); big(s, oldking.draw('bow', nod=20, eyes='open', lean=17, handR=(20, 24, 9), elbowR=(0, -1, .4)), 176, 392, 4); big(s, ant('idle', 1, nod=-16, eyes='open'), 520, 392, 5)
    c = Canvas(70, 44, 35, 20, yaw=0, pitch=0); label(c, (0, 0, 0), rot('z', -5), 16, 9.6); im, ox, oy = done(c); s.sprite(im, ox, oy, 356, 244, 4); s.glow(356, 236, 280, 190, 'fff4d0', .22); s.vignette(); dark(s, 398, 430, .2); return s


def rises():
    """He stands up, and nobody had known how tall he is. The label has said it the whole time."""
    s = view(); yy, xx = grid(); ground_(s, 300 + ((xx - 330) / 34) ** 2 * .5, seed=6); s.glow(330, 150, 520, 420, 'fff4c8', .42); y = lambda x, z: -.0022 * x * x - .004 * z * z
    big(s, prop(230, 110, lambda c: cloth_(c, 104, 30, y, 9, 4), 0, 28, 40), 326, 376, 3); big(s, oldking.draw('heart', nod=-10, eyes='open'), 312, 388, 4); big(s, tau('rest', 1, nod=-12), 128, 388, 4); big(s, riva('rest', 1, nod=-12), 522, 386, 4, True); big(s, ant('idle', 1, nod=-20, eyes='open'), 430, 398, 2); s.vignette(); dark(s, 402, 436, .2); return s


def halves():
    """One takes the crumbs and the other one the view, and the line between them is a crease in the cloth."""
    s = view(); yy, xx = grid(); ground_(s, 288 + ((xx - 320) / 34) ** 2 * .5, seed=8); y = lambda x, z: -.0018 * x * x - .004 * z * z; P = scene_picnic; r = np.random.default_rng(5)
    def paint(c):
        cloth_(c, 104, 36, y, 9, 5); c.tube([(-6, y(-6, z) + .3, z) for z in np.linspace(-36, 36, 13)], [.8], 'cloth')
        for th, x, z, k in ((P.townhall(1), -62, -16, .62), (P.house(1), -94, 4, .62), (P.tower(1), -24, -20, .62), (P.house(2), -30, 10, .56), (P.house(5), -66, 22, .5), (P.sign(1), -14, 26, .6)): put(c, th, x, y(x, z), z, k, 8)
        for i in range(90): t = i / 90; x, z = -98 + 88 * t, 16 + 4 * np.sin(t * 6); c.blob((x, y(x, z) + .5, z + r.normal(0, 1.4)), (1.7, .7, 1.5), 'crumb', new=False)
    big(s, prop(230, 130, paint, 0, 30, 44), 320, 366, 3); big(s, ant('idle', 1, eyes='open', nod=4, cup=0.), 168, 286, 2, True); big(s, prop(80, 80, lambda c: basket(c, (0, 0, 0), np.eye(3), False), 0, 8), 446, 396, 4); big(s, oldking.draw('wait', nod=-12, eyes='open'), 470, 396, 4); s.vignette(); dark(s, 402, 436, .2); return s


def fold():
    """In the evening they fold the cloth together. One side is very strong, the other one is very tall."""
    s = view(True); yy, xx = grid(); ground_(s, 326 + ((xx - 320) / 40) ** 2 * .5, True, 9)
    def paint(c):
        a, b = np.array([-24, 56, 0.]), np.array([41, 31, 0.]); n, m = 14, 6
        def at(u, v): p = a + (b - a) * u; sag = 15 * np.sin(u * np.pi); w = 30 * (1 - .52 * u); return p + (0, -sag - w * v * (1 - .25 * np.sin(u * np.pi)), 5 * np.sin(v * 5 + u * 9) * v + 3 * np.sin(u * 13))
        for i in range(n):
            for j in range(m): p = [at((i + p_) / n, (j + q) / m) for p_, q in ((0, 0), (1, 0), (1, 1), (0, 1))]; c.poly(p, ('white', 'linen', 'cloth')[i % 2 + j % 2], normal=(.5 * np.cos((i + .5) / n * 9 + j), .35, 1), new=i + j == 0)
        for i in range(26): p = at(.36 + .06 * np.cos(i * 2.4) * (i / 26) ** .5, .52 + .18 * np.sin(i * 2.4) * (i / 26) ** .5) + (0, 0, 2.4); c.blob(p, (2, 1.8, .5), 'stain', new=i == 0)
    big(s, oldking.draw('fold', eyes='open'), 104, 398, 4); big(s, ant('idle', 1, handN=(17, 21, 9), handF=(17, 21, -7), eyes='open', nod=-8, lean=-8), 566, 396, 4); big(s, prop(150, 90, paint, 0, 0), 322, 372, 4); big(s, folk(crumbguard, 'idle', 1), 408, 412, 2); big(s, folk(sugarporter, 'idle', 1), 282, 414, 2); s.glow(520, 196, 700, 300, 'ffc080', .14); s.vignette(); dark(s, 404, 436, .2); return s


def gift():
    """The smallest load of all, and he has never had to go so deep for one. He carries it alone, because it is a present."""
    s = view(True); yy, xx = grid(); ground_(s, 318 + ((xx - 320) / 40) ** 2 * .5, True, 11); r = np.random.default_rng(3)
    for i in range(26): x, y = r.uniform(0, 640), r.uniform(0, 110); rect(s, x, y, x + 2, y + 2, 'fff0d0')
    for i in range(40): q = i / 40; x, y = 600 - 200 * q, 24 + 62 * q; z = 2 + 2 * (i > 20) + 2 * (i > 34); s.a[int(y) // 2 * 2:int(y) // 2 * 2 + z, int(x) // 2 * 2:int(x) // 2 * 2 + 6] = s.a[int(y) // 2 * 2:int(y) // 2 * 2 + z, int(x) // 2 * 2:int(x) // 2 * 2 + 6] * (1 - q) + hx('fff4c0') * q
    s.a = s.a.astype(np.float32); big(s, tau('rest', 1, nod=16, handR=(17, 20, 9), handL=(17, 20, -4), elbowR=(0, -1, .4), lean=8), 172, 396, 5); big(s, ant('star', 1), 404, 398, 5); s.glow(404, 170, 300, 240, 'fff0a0', .16); big(s, folk(crumbguard, 'idle', 3), 586, 404, 2); s.vignette(); dark(s, 402, 436, .2); return s


def gate():
    """The first one who lives there stands in the way with a crumb in front of him, and the town behind him looks on."""
    s = soften(place('hill', rays=.4, show=lambda x, k: k < .7), 1.); big(s, folk(crumbguard, 'idle', 2), 590, 372, 2, True); big(s, folk(sugarporter, 'idle', 1), 330, 366, 2, True); big(s, tau('rest', 1), 86, 392, 4); big(s, riva('rest', 1), 206, 392, 4); big(s, folk(crumbguard, 'idle', 1, handF=(17, 20, 3), lean=-6, eyes='fierce'), 500, 396, 4, True); s.vignette(); dark(s, 402, 436, .2); return s


def on_anvil():
    """In the forge of Highbough: a heap of them on the anvil, and next to it the smallest hammer that the smith has."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 3); s.a[:] = hx('38243c') * (.75 + .5 * n)[..., None]
    for j in range(12):                                                                                                      # bricks, and the fire is on the left
        for i in range(-1, 11): x, y = 70 * i + 35 * (j % 2), 36 * j - 10; k = .8 + .3 * np.sin(i * 7.3 + j * 3.1) ** 2; rect(s, x + 2, y + 2, x + 68, y + 34, '4c3048'); s.a[max(y + 2, 0):y + 34, max(x + 2, 0):max(x + 68, 0)] *= k
    s.a = s.a.astype(np.float32); s.glow(20, 300, 640, 560, 'ff8838', .75)
    mats = MATS | {'iron': (R('181828', '34384c', '5c6880', '94a8bc', 'dcecf4'), .5, .04), 'log': (R('2c1820', '54303c', '845040', 'b07c50'), .1, .05)}
    def paint(c):
        c.hull((0, 9, 0), drum(9, 17, 14), 'log'); [ring_(c, y) for y in (4, 14)]
        c.hull((0, 21, 0), slab(12, 3, 8, .6), 'iron'); c.hull((0, 27, 0), slab(7, 4, 5), 'iron'); c.hull((0, 35, 0), slab(22, 4.4, 8, .6), 'iron'); c.tube([(-22, 36, 0), (-32, 37, 0), (-41, 38, 0)], [4, 2.8, .7], 'iron')
        r = np.random.default_rng(4)
        for i, (x, y, z) in enumerate(((-12, 43, 2), (-3, 43, 4), (6, 43, 3), (-8, 43, -4), (2, 43, -4), (-7, 50, 1), (2, 50, 0), (-3, 56.5, 0))): starcrumb(c, (x, y, z), .62)
        c.tube([(19, 40, 4), (19, 58, 2)], [1.1], 'log'); c.hull((19, 60, 2), slab(4.4, 2.2, 2.2, .4), 'iron')
    def ring_(c, y): c.tube([(17.6 * np.cos(a), y, 17.6 * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [.9], 'iron')
    c = Canvas(110, 84, 55, 8, yaw=16, pitch=12); paint(c); s.glow(308, 190, 330, 250, 'ffe890', .34); big(s, done(c, mats), 330, 412, 5); s.glow(300, 176, 190, 140, 'fff4c0', .22)
    for i in range(18): r = np.random.default_rng(i); x, y = r.uniform(20, 420), r.uniform(60, 380); rect(s, x, y, x + 4, y + 4, ('ffd070', 'ff9c48')[i % 2])
    s.a = s.a.astype(np.float32); s.vignette(); dark(s, 400, 440, .16); return s


def case88():
    """A page of the log book. Two letters have grown."""
    from story_rounds import page
    return page(soften(view(True), 5), 'Case 88', 'One kingdom', lambda s: big(s, oldking.draw('heart', eyes='open'), 252, 306, 1), 'Returned')


def longarm():
    """Breakfast. The bread stands at her end of the table, and nobody gets up."""
    from galley import kitchen
    from story_home import board, bowl_, seat, steam
    s = kitchen(place('meadow').a, .3); reach = dict(handR=(27, 25, 9), elbowR=(0, -1, .3), lean=12, nod=4)
    def things(c): bowl_(c, -21, crack=True); bowl_(c, 24)
    seat(s, tau('sit', draw=hero.draw_picnic, **reach), 168, False); seat(s, riva('sit'), 548, True); board(s, things); big(s, prop(40, 24, lambda c: (c.blob((0, 5, 0), (13, 5.4, 6), 'loaf'), [c.tube([(x - 1.6, 9.6, 2), (x + 1.6, 9, 5)], [.8], 'crust') for x in (-6, -1, 4)]), 0, 14, 4), 324, 292, 4); steam(s, (238, 214), (418, 214)); s.glow(322, 210, 420, 260, 'ffc080', .14); dark(s, 344, 392, .1); return s


# The stills carry the keys of their slides.
NAMES = dict(kingwaits='wait', kingbench='beside', kinglabel='tag', kingstain='stain', anttown='town', antgate='gate', twokings='kings', kingrises='rises', twohalves='halves', clothfold='fold', stargift='gift', staranvil='on_anvil')
ALL = (*NAMES, 'case88', 'longarm')
