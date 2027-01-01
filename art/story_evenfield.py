"""Key scenes of the sixteenth act, painted by art/concept/even.py and meant as drafts for its stills.

Everybody smiles in them until the noise comes back, and the white ship is never a threat: friendly, a little too soft, and lonely."""
import numpy as np
import agreeable as white, evenfield, nextdoor, scene_even as even, ship, story_yesterday as past, thenod, turnip
from clock import disc, drum
from raster import Canvas, bezier, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_home import steam
from story_low import grid, soften
from story_post import f32
from story_shelf import MATS as SHELF
from story_yesterday import arc, clip, mouse, paper, write

MATS = SHELF | even.low.SEA
past.GLYPHS |= dict(Y=(1.1, [[(0, 1.75), (.5, .9), (1.04, 1.78)], [(.5, .9), (.52, 0)]]), O=(1.4, [arc(.62, .88, .62, .88, 80, 440, 19)]))
calm = dict(sheathed=True, bare=True)
tau = lambda pose='rest', i=1, look='sail', **kw: past.tau(pose, i, look, **kw)
riva = lambda pose='rest', i=1, look='molted', **kw: past.riva(pose, i, look, **kw)
one, other = (lambda does='stand', **kw: nextdoor.draw('one', does, **kw)), (lambda does='stand', **kw: nextdoor.draw('other', does, **kw))


def made(w, h, paint, yaw=0, pitch=10, oy=8, k=1.):
    """A thing on its own. k: how much larger, so that near things have as fine pixels as all others."""
    c = Canvas(int(w * k), int(h * k), int(w * k) // 2, oy, yaw=yaw, pitch=pitch)
    if k != 1: c.world = np.eye(3) * k; c.stretched = True
    paint(c); return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def prop(fn, *a, k=1., yaw=None): w, h, y, p, paint, _ = fn(*a); return made(w + 10, h + 14, paint, y if yaw is None else yaw, p, k=k)


# ---------------------------------------------------------------- two ships

def tie(turn=0., held=False, legs=True): return ship.finish(ship.ship(ship.ALL, turn=turn, name=True, held=held, legs=legs)), 150, 162


def her(lean=0., held=False, legs=True, eyes=.45, left=True, sign=True):
    """The white ship, her nose on the left if asked."""
    im = white.finish(white.agreeable(lean=lean, held=held, legs=legs, eyes=eyes, mirror=left, sign=sign)); w, h = im.shape[1], im.shape[0]; return (im[:, ::-1], w - white.OX, h - white.OY) if left else (im, white.OX, h - white.OY)


def hum(s, x, y, k=1., n=3):
    """The same small wave in the air at both ships: the note that they hum."""
    f32(s); yy, xx = grid()
    for j in range(n):
        w = (30 + 16 * j) * k; Y = y - (12 * j) * k; m = (np.abs(xx - x) < w) & (np.abs(yy - Y - 4 * k * np.sin((xx - x) / (7 * k))) < 1.6 * k); s.a[m] = s.a[m] * .25 + hx('fffbe8') * .75
    return f32(s)


def lawn(): s = place('meadow', sky=(1, .94, .90), land=(1, .97, .92), rays=.6, show=lambda x, k: k < .42); return f32(s)


def side_by_side(leans=False):
    """In the morning a second ship stands beside theirs, larger and white from nose to tail. In the second picture she bends over: only there the place under both keels is a tone clearer."""
    s = lawn(); big(s, tie(held=leans), 34, 338, 2, tint=np.array([.98, .95, .95], np.float32)); big(s, her(9 if leans else 0, leans, eyes=.62 if leans else .45), 596 - 14 * leans, 352, 2); f32(s)
    r = np.random.default_rng(4)
    for i in range(0 if leans else 9): px, py = 2 * r.integers(190, 310), 2 * r.integers(60, 130); rect(s, px - 6, py, px + 8, py + 2, 'ffffff'); rect(s, px, py - 6, px + 2, py + 8, 'ffffff')
    f32(s)
    if leans: big(s, tau(**calm), 446, 408, 2, True); big(s, mouse('stand', 0), 506, 404, 2, True); big(s, riva('rest', 1), 566, 408, 2, True)
    else: big(s, tau(ironed=True, **calm), 446, 408, 3, True); big(s, riva('rest', 1), 536, 410, 3, True)
    s.vignette(); dark(s, 416, 450, .2); return s


def parlor(shelf=False):
    """Inside the white ship: everything is soft, everything is bright, and there is not one corner that somebody could sit in."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 5) - .5; f = noise(480, 640, 5, 2, 9) - .5
    X, Y = (xx - 320) / 64, (yy - 14) / 52; row = np.floor(Y); u = X + .5 * (row % 2); cx, cy = np.abs(u - np.floor(u) - .5) * 2, np.abs(Y - row - .5) * 2; puff = clip(1 - cx ** 3) * clip(1 - cy ** 3)
    v = .56 + .30 * puff + .16 * n + .04 * f - .10 * np.abs(xx - 320) / 320 + .06 * (np.floor(u * 2) % 2) * puff; s.a[:] = ramp(clip(np.round(v * 22) / 22), [(0, 'a898b4'), (.4, 'd4c4cc'), (.7, 'f4e8dc'), (1, 'fffcf4')])                  # quilted walls
    for j in range(8):
        for i in range(-6, 7): x, y = 320 + (i + .5 * (j % 2)) * 64, 14 + 52 * j; rect(s, x - 3, y - 3, x + 3, y + 3, '8cc4b8'); rect(s, x - 3, y - 3, x + 1, y - 1, 'e4fcf0')
    for x, R0 in ((150, 74), (490, 74)) if not shelf else ((110, 66),):                                                                                    # round windows with a rolled frame and a view of the morning
        d = np.hypot(xx - x, yy - 128)
        for r, q in ((R0 + 20, 'b0a0bc'), (R0 + 17, 'fffaf0'), (R0 + 8, 'e0d0d4'), (R0 + 3, 'a898b0')): s.a[d < r] = hx(q)
        g = d < R0; s.a[g] = ramp(clip((yy - 60) / 140), [(0, '8cb8e0'), (.6, 'd4e8f0'), (1, 'fcf0dc')])[g]; m = g & (yy > 158 + 12 * np.cos((xx - x) / 40)); s.a[m] = hx('9ccc98'); m = g & (yy > 174 + 8 * np.sin((xx - x) / 26)); s.a[m] = hx('74b088')
        m = g & (np.abs(xx - x + (yy - 128) * .7 + 16) < 9); s.a[m] = np.minimum(s.a[m] + .14, 1)
        for sx in (-1, 1): e = x + sx * (R0 + 14 - 10 * np.sin(clip((yy - 40) / 190) * 3.1)); m = (np.abs(xx - e) < 16 + 4 * np.sin(yy / 12)) & (yy > 30) & (yy < 236); s.a[m] = (hx('b8a8dc') * (.86 + .22 * np.sin((xx - e) / 3.4))[..., None])[m]; m &= np.abs(yy - 176) < 4; s.a[m] = hx('fce8b8')
        m = (np.abs(xx - x) < R0 + 30) & (np.abs(yy - 28) < 5); s.a[m] = hx('fce8b8')
    f32(s)
    for x, y, r in ((320, 66, 17), (252, 40, 11), (390, 44, 12)): rect(s, x - 1, 0, x + 1, y - r, 'c8b8c8'); d = np.hypot(xx - x, yy - y); s.a[d < r + 2] = hx('e8c890'); s.a[d < r] = hx('fff8dc'); f32(s); s.glow(x, y, 150, 150, 'ffe8b0', .42)
    f32(s); m = yy > 326 + 5 * np.sin(xx / 31); q = clip(.55 + .5 * f + .3 * n + .10 * ((np.floor(xx / 6) + np.floor(yy / 6)) % 2)); s.a[m] = ramp(q, [(0, '9c8cc0'), (.5, 'c4b4dc'), (1, 'ece0f4')])[m]                         # a carpet in which shoes disappear
    m = (yy > 312 + 5 * np.sin(xx / 31)) & (yy < 330 + 5 * np.sin(xx / 31)); t = (yy - 312 - 5 * np.sin(xx / 31)) / 18; s.a[m] = ramp(clip(1 - np.abs(t - .36) * 1.5), [(0, '9c8ca8'), (1, 'fffaf0')])[m]                                     # and a skirting like a bolster
    f32(s); s.glow(320, 250, 700, 420, 'fff0d0', .16); return f32(s)


def armchair(c, m='plump', high=26):
    """It swallows whoever sits down in it."""
    c.blob((-1, 12, 0), (19, 8, 15), m); c.blob((-15, high, 0), (7.6, 18, 16), m, R=rot('z', 14)); [c.blob((-2, 19, 14 * k), (17, 6.4, 5.4), m) for k in (-1, 1)]; c.blob((2, 17, 0), (13, 5, 10), 'cush'); [c.blob((x, 3, z), 3.2, 'honey') for x in (-13, 13) for z in (-10, 10)]
    c.blob((-9, 27, 3), (4, 8, 8), 'cush', R=rot('z', 20))


R = lambda *q: [hexc(x) for x in q]
MATS |= {'plump': (R('7c9ca8', 'a4ccc8', 'cceee0', 'ecfff4', 'ffffff'), .05, .1), 'cush': (R('9080b8', 'b8a8dc', 'dcd0f4', 'f8f0ff'), .05, .1), 'cream9': (R('a898b4', 'd8c8cc', 'f8ece0', 'fffcf4', 'ffffff'), .15, .06)}


def side_table(c):
    c.hull((0, 1.4, 0), drum(1.4, 8, 20, 6), 'cream9'); c.tube([(0, 2, 0), (0, 19, 0)], [2.4, 1.8], 'cream9'); c.hull((0, 20, 0), drum(1.4, 13, 26), 'cream9'); c.blob((-5, 24.4, 2), (4, 3.4, 4), 'plump'); c.blob((-5, 26.8, 2), (3.2, .8, 3.2), 'tea'); c.tube([(-9, 26, 2), (-11.6, 24.4, 2), (-8.6, 22.6, 2)], [.8], 'plump')
    c.hull((6, 22, 0), drum(.5, 5, 18, 5.6), 'plump'); [c.blob((6 + 2.4 * np.cos(a), 24, 2.4 * np.sin(a)), 1.9, 'honey') for a in np.arange(4) * 1.57]


def inside():
    """The best chair is always free, and it does not let go. She has already hung up his coat, brushed."""
    s = parlor(); rect(s, 318, 164, 322, 176, 'fce8b8'); rect(s, 314, 176, 326, 180, 'fce8b8')
    import hero; coat = tau(**calm)[0].copy(); f32(s)
    hook(s, 320, 178)
    big(s, made(60, 70, armchair, -28, 8, k=1.5), 214, 414, 3); f32(s); big(s, tau('sit', look='robe', pelvis=(-3, 11, 0), lean=-14, nod=-6, footR=(13, 3, 4.5), footL=(14, 3, -4), handR=(11, 19, 12), handL=(9, 19, -9), eyes='wide'), 226, 410, 4); f32(s)
    big(s, made(60, 70, lambda c: (c.blob((-2, 19, 16), (17, 6.4, 5.4), 'plump'), c.blob((0, 8, 14), (18, 7, 6), 'plump')), -28, 8, k=1.5), 214, 414, 3); f32(s)
    big(s, made(36, 40, side_table, 0, 14, k=1.4), 372, 416, 3); f32(s); big(s, riva('rest', 1, look='robe', handL=(8, 20, -8)), 500, 416, 4, True); s.vignette(); dark(s, 420, 452, .22); return s


def hook(s, x, y):
    """His coat on a hook, with everything that is sewn on it."""
    f32(s); yy, xx = grid(); Y = (yy - y) / 122; Z = clip(Y); u = xx - x; body = (np.abs(u) < 12 + 12 * clip(Y * 7) ** .6 + 14 * Z ** 1.5) & (Y > 0) & (Y < 1 + .02 * np.sin(xx / 7)); r = np.random.default_rng(2)
    for k in (-1, 1):                                                                                       # the sleeves hang straight down, one cuff is turned up
        c = 25 + 13 * Y + 3 * np.sin(Y * 5); arm = (np.abs(u * k - c) < 9 - 1.5 * Y) & (Y > .07) & (Y < .74); edge = (np.abs(u * k - c) < 12 - 1.5 * Y) & (Y > .05) & (Y < .765); s.a[edge] = hx('241c44'); s.a[arm] = ramp(clip(np.round((.5 - .05 * (u * k - c) - .1 * k) * 8) / 8), [(0, '1c2c5c'), (.5, '40609c'), (1, '88a4d0')])[arm]; cuff = arm & (Y > .67); s.a[cuff] = hx('f4e8d0')
    edge = (np.abs(u) < 15 + 12 * clip(Y * 7) ** .6 + 14 * Z ** 1.5) & (Y > -.02) & (Y < 1.03); s.a[edge] = hx('241c44'); fold = .56 + .15 * np.sin(u / (4.4 + 3 * Y)) - .10 * u / 30; s.a[body] = ramp(clip(np.round(fold * 9) / 9), [(0, '1c2c5c'), (.4, '34508c'), (.7, '5878b4'), (1, '90acd4')])[body]
    m = body & (np.abs(u - 1) < 1 + 8 * clip(1 - Y * 2.6)); s.a[m] = hx('8c5c7c'); m = body & (np.abs(np.abs(u - 1) - 3 - 8 * clip(1 - Y * 2.6)) < 2.4) & (Y < .4); s.a[m] = hx('a0bce0'); m = body & (np.abs(u - 1) < 1.4) & (Y > .36); s.a[m] = hx('1c2450')
    for px, py, w0, h0, q, l in ((-22, 30, 12, 14, 'fce8e0', 'd84c5c'), (12, 34, 12, 14, 'c4987c', 'f0d4a8'), (-24, 56, 16, 16, '2c80ec', '50a0f8'), (10, 60, 18, 16, 'fcf0d4', 'd8c8a0'), (-8, 84, 16, 16, '9ccc7c', '5c9c5c'), (20, 88, 14, 14, 'f0a0b8', '7c5ca4')):
        X, Y0 = x + px, y + py; rect(s, X - 2, Y0 - 2, X + w0 + 2, Y0 + h0 + 2, '241c44'); rect(s, X, Y0, X + w0, Y0 + h0, q); rect(s, X + 4, Y0 + 4, X + w0 - 4, Y0 + h0 - 4, l); [rect(s, X + d, Y0 - 4, X + d + 2, Y0 + 2, '90ecd4') for d in (2, w0 - 4)]
    return f32(s)


def cupboard():
    """She looks for a mistake, and there is none: every cup stands beside its neighbour as if it had been poured there."""
    s = parlor(True); yy, xx = grid(); x0, x1, y0, y1, r = 250, 520, 66, 372, 46
    def tub(g=0): dx, dy = np.maximum(np.maximum(x0 + r - xx, xx - x1 + r), 0), np.maximum(np.maximum(y0 + r - yy, yy - y1 + r), 0); return np.hypot(dx, dy) < r - g
    s.a[tub(-4)] = hx('8c7c9c'); s.a[tub(0)] = hx('fffaf0'); s.a[tub(12)] = hx('b4a4bc'); m = tub(15); s.a[m] = ramp(clip(.35 + .5 * (yy - y0) / (y1 - y0)), [(0, 'a898c0'), (1, 'd8ccdc')])[m]; f32(s)
    for j, y in enumerate((142, 208, 274, 340)):
        m = tub(15) & (np.abs(yy - y) < 4); s.a[m] = hx('fffaf0'); m = tub(15) & (yy >= y + 4) & (yy < y + 10); s.a[m] = hx('9484ac')
        for i in range(5):
                x = 292 + 46.5 * i; w, h = (15, 26) if j != 1 else (18, 14); m = (np.abs(xx - x) < w * (1 - .16 * clip((yy - y + h) / h) ** 3)) & (yy > y - 4 - h) & (yy <= y - 4); s.a[m] = ramp(clip(.75 - (xx - x + 4) / w * .5), [(0, '7cbcb0'), (.5, 'b4e8d4'), (1, 'f4fff8')])[m] if j % 2 == 0 else ramp(clip(.75 - (xx - x + 4) / w * .5), [(0, 'a090c8'), (.5, 'd4c8ec'), (1, 'ffffff')])[m]
                m = np.hypot((xx - x) / w, (yy - y + 4 + h) / 4) < 1; s.a[m] = hx('fffdf4'); m = np.hypot((xx - x) / (w - 4), (yy - y + 4 + h) / 2.4) < 1; s.a[m] = hx('a8c8c0')
                if j != 1: m = (np.abs(np.hypot((xx - x - w) / 7, (yy - y + 18) / 8) - 1) < .26) & (xx > x + w - 1); s.a[m] = hx('8cc8b8')
    f32(s); d = (xx > 520) & (xx < 604) & (yy > 74 + (xx - 520) * .16) & (yy < 380 + (xx - 520) * .12); s.a[d] = ramp(clip(.7 - (xx - 520) / 200 + .2 * (np.abs(xx - 562) < 26)), [(0, 'b8a8bc'), (1, 'fffaf0')])[d]; m = np.hypot(xx - 590, (yy - 232) / 1.6) < 7; s.a[m] = hx('e8b84c')           # its door, which closes without a sound
    m = (np.abs(xx - 522) < 3) & (yy > 74) & (yy < 380); s.a[m] = hx('8c7c9c'); f32(s); big(s, riva('rest', 1, look='robe', tool=True, handL=(17, 31, 2), nod=-4), 190, 424, 5); f32(s); s.vignette(); dark(s, 420, 452, .22); return s


# ---------------------------------------------------------------- one garden, two gates

def garden(wild=True, near=True, **kw):
    """Their garden from the street. Two gates, and the small one with the long legs exactly between them."""
    s = place('evenplot_wild' if wild else 'evenplot', rays=.35, show=(lambda x, k: not .32 < k < .40) if near else (lambda x, k: True), **kw); return f32(s)


def gates(s, y=356, open_=False):
    """The fence from near: his half, the other half, and one gate each right beside the middle."""
    for x, m, n in ((44, 'mintp', 3), (596, 'creamp', 3)): big(s, prop(even.pickets, 7, m, 3, k=1.3, yaw=0), x, y, 2)
    for x, m in ((236, 'mintp'), (404, 'creamp')): big(s, prop(even.gate, m, k=1.3, yaw=0), x, y, 2)
    big(s, prop(even.pickets, 1, 'mintp', 5, k=1.3, yaw=0), 308, y - 2, 2); big(s, prop(even.pickets, 1, 'creamp', 5, k=1.3, yaw=0), 334, y - 2, 2); big(s, prop(even.between, k=1.2, yaw=0), 320, y + 4, 2); return f32(s)


def overgrown():
    """She is proud of it: twenty years of shouting, and now it is quiet. That nobody can get in any more is not something she would mention."""
    s = garden(); big(s, prop(even.thicket, 21, 62, 1.6, k=1.6), 116, 420, 2); big(s, prop(even.thicket, 25, 62, 1.6, k=1.6), 524, 420, 2, True); f32(s)
    gates(s, 372)
    for x, q in ((158, 31), (482, 33)): big(s, prop(even.thicket, q, 34, 1.1, k=1.5), x, 408, 2, q == 33)
    s.vignette(); dark(s, 404, 446, .2); return s


def neighbours(a='stand', b='stand', heroes=True, wild=True, y=420, k=3, ax=92, bx=548, **kw):
    s = garden(wild=wild, **kw); gates(s); big(s, one(a), ax, y, k); big(s, other(b), bx, y, k, True); f32(s)
    if heroes: big(s, tau(**calm), 268, y - 16, 2); big(s, riva('rest', 1), 372, y - 16, 2, True)
    return f32(s)


def both_smile(heroes=False):
    """Each at his own gate, and both smile. In the second picture somebody walks up to them, and the player opens a gate."""
    s = neighbours(heroes=heroes); s.vignette(); dark(s, 424, 452, .2); return s


def my_foot():
    """One leg in the bed. For the first time in months somebody in Evenfield makes an angry noise."""
    s = garden(); gates(s, 300); f32(s); yy, xx = grid(); m = yy > 330 + 6 * np.sin(xx / 40); n = noise(480, 640, 7, 3, 3); s.a[m] = ramp(clip(.2 + .7 * n + .25 * np.sin((yy - 330) / 9)), [(0, '3c2838'), (.5, '6c4840'), (1, 'a07858')])[m]; f32(s)
    big(s, prop(even.turnips, 3, 4, k=1.5), 116, 398, 2); big(s, prop(even.turnips, 3, 9, k=1.5), 540, 396, 2); f32(s)
    t = turnip.frames(); big(s, (turnip.draw(t['hurt'][0] | dict(eyes='fierce'))[0], turnip.OX, turnip.H - turnip.OY), 432, 408, 3); f32(s)
    big(s, tau(footL=(12, 3, -4), footR=(-6, 0, 4.5), lean=-8, nod=10, handR=(12, 30, 14), handL=(-8, 30, -14), eyes='wide', **calm), 276, 424, 4); f32(s)
    d = np.hypot((xx - 336) / 46, (yy - 424) / 26); m = (d + .16 * (n - .5) < 1) & (yy > 392); s.a[m] = ramp(clip(.72 - .5 * d + .5 * (n - .5) - .012 * (yy - 402)), [(0, '3c2838'), (.5, '7c5444'), (1, 'b88c64')])[m]                                    # up to the ankle
    [rect(s, x, y, x + 4, y + 4, '8c6048') for x, y in ((300, 380), (352, 372), (338, 356), (364, 390))]; f32(s); s.vignette(); dark(s, 424, 452, .2); return s


def hush():
    """Not because of him. They have heard somebody be angry, and both of them have missed it."""
    s = garden(); gates(s); big(s, one('hush'), 160, 452, 5); big(s, other('hush'), 480, 456, 5, True); s.vignette(); dark(s, 416, 452, .2); return s


# ---------------------------------------------------------------- what the papers say

def emblem(s, x, y, r, col='6cb0a4'):
    """Her seal: a ball with a line exactly in the middle."""
    yy, xx = grid(); d = np.hypot(xx - x, yy - y); m = np.abs(d - r) < 2.2; s.a[m] = hx(col); m = (np.abs(xx - x) < 1.6) & (d < r); s.a[m] = hx(col); f32(s)


def deed(s, x, y, edge='74b8a8', w=248, h=280):
    """She has written both of them on the same morning, with the same pen, down to the same blot."""
    x0, y0, x1, y1 = x - w // 2, y - h // 2, x + w // 2, y + h // 2; paper(s, x0, y0, x1, y1, 'fffaf0', (.62,), 3)
    for g, t in ((10, 3), (17, 1)):
        for q in ((x0 + g, y0 + g, x1 - g, y0 + g + t), (x0 + g, y1 - g - t, x1 - g, y1 - g), (x0 + g, y0 + g, x0 + g + t, y1 - g), (x1 - g - t, y0 + g, x1 - g, y1 - g)): rect(s, *q, edge)
    f32(s); emblem(s, x, y0 + 50, 19, edge)
    for j, line in enumerate(('The garden', 'is yours alone.')): write(s, line, x - past.wide(line, 12.6) / 2 + 3, y0 + 108 + 36 * j, 12.6, '4c4470', 5 + j, k=2.6)
    b = y1 - 44                                                                                              # the garden from the side: two gates, and it does not say whose is which
    for k in (-1, 1): cx = x + 30 * k; yy, xx = grid(); d = np.hypot(xx - cx, yy - b + 16); m = (np.abs(d - 17) < 1.8) & (yy < b - 14); s.a[m] = hx('8c84ac'); rect(s, cx - 18, b - 16, cx - 15, b + 12, '8c84ac'); rect(s, cx + 15, b - 16, cx + 18, b + 12, '8c84ac'); [rect(s, cx + i, b - 6, cx + i + 2, b + 12, 'a8a0c4') for i in (-9, -3, 3, 9)]
    for k in (-1, 1): [rect(s, x + k * i - 2, b - 4, x + k * i + 2, b + 12, 'a8a0c4') for i in range(56, 100, 8)]; rect(s, x - 98 if k < 0 else x + 52, b + 1, x - 52 if k < 0 else x + 98, b + 3, 'a8a0c4')
    yy, xx = grid(); m = np.hypot(xx - x1 + 44, yy - y0 - 176) < 4.5; s.a[m] = hx('4c4470'); rect(s, x1 - 52, y0 + 180, x1 - 48, y0 + 184, '4c4470'); return f32(s)


def bench(light=.9):
    """The table on board from above."""
    s = Stage(); s = past.planks(s); s.a = s.a * light; return f32(s)


def papers(together=True):
    """Both of them say it, word for word. Before the player pushes them together they lie apart."""
    s = bench(.62); dx, dy = (128, 0) if together else (176, 26); deed(s, 320 - dx, 206 + dy); deed(s, 320 + dx, 206 - dy, 'a894d4'); f32(s); s.glow(320, 190, 560, 420, 'fff0c8', .16); s.vignette(); dark(s, 392, 430, .2); return s


def ballot():
    """An old paper from the bottom of the box. It was folded twice, and somebody has pressed the pencil very hard."""
    s = bench(.52); s.glow(320, 200, 640, 460, 'ffe0a8', .14); f32(s); x0, y0, x1, y1 = 186, 54, 454, 374; paper(s, x0, y0, x1, y1, 'e8d4a8', (.34, .67), 6); yy, xx = grid(); n = noise(480, 640, 14, 3, 7)
    m = (np.hypot(xx - 420, yy - 90) < 34 + 12 * n) & (np.hypot(xx - 420, yy - 90) > 28 + 12 * n) & (xx < x1) & (yy > y0); s.a[m] *= np.array([.88, .78, .66], np.float32)                      # a cup of tea has stood on it since
    for j, (line, x) in enumerate((('Yes', 294), ('No', 294))):
        y = 158 + 112 * j; [rect(s, 222 + g, y - 44 + g, 276 - g, y + 10 - g, q) for g, q in ((0, '54486c'), (4, 'f4e4bc'))]; write(s, line, x, y + 4, 27, '54486c', 4, k=5)
    past_x = [((228, 208), (274, 276)), ((280, 204), (222, 282))]; f32(s); yy, xx = grid()
    for (ax, ay), (bx, by) in past_x: L = np.hypot(bx - ax, by - ay); t = clip(((xx - ax) * (bx - ax) + (yy - ay) * (by - ay)) / L ** 2); d = np.hypot(xx - ax - t * (bx - ax), yy - ay - t * (by - ay)); m = d < 5.5 - 1.5 * t + 1.6 * (n - .5); s.a[m] = hx('2c2450')
    f32(s); s.vignette(); dark(s, 392, 430, .2); return s


# ---------------------------------------------------------------- the second gate

def belly(s, x=330, y=70, lean=0.):
    """She floats above them, so low that one sees her keel, and lets nobody feel it."""
    big(s, her(lean, legs=False, sign=False), x, y, 2, tint=np.array([.92, .90, .98], np.float32)); f32(s); return s


def bed(show=lambda x, k: not .33 < k < .41, wild=False): return f32(place('evenbed', rays=.35, show=show))


def settled():
    """Both hold on to their papers. She has come down a little, in case somebody becomes loud."""
    s = bed(); belly(s, 330, 74, 4); gates(s, 356); big(s, one('show'), 92, 420, 3); big(s, other('show'), 548, 420, 3, True); f32(s); big(s, tau(**calm), 268, 412, 2); big(s, riva('rest', 1), 372, 412, 2, True); s.vignette(); dark(s, 424, 452, .2); return s


def nodder(pose='idle', i=0, **kw): return thenod.draw(thenod.frames()[pose][i] | kw)[0], thenod.OX, thenod.H - thenod.OY


def envoy():
    """Something comes down on a long spring, and it has begun to nod before it has arrived."""
    s = bed(); belly(s, 330, 58); f32(s); yy, xx = grid(); m = np.abs(xx - 322) < 60 + (yy - 90) * .22; v = clip((yy - 90) / 40) * clip((330 - yy) / 200); s.a = np.where(m[..., None], clip(s.a + (v * .30)[..., None] * hx('fff4c8')), s.a); f32(s)
    def coil(c): c.tube([(12 * np.cos(a), a * 2.05, 12 * np.sin(a)) for a in np.linspace(0, 37, 260)], [2.2], 'steel')
    big(s, made(36, 92, coil, 0, 10), 320, 196, 2); big(s, nodder('idle', 1), 326, 388, 2); f32(s)
    big(s, one('hush'), 84, 420, 3); big(s, other('hush'), 556, 420, 3, True); f32(s)
    for k in (-1, 1): [rect(s, 320 + k * (92 + 12 * j) - 2, 210 + 18 * j, 320 + k * (92 + 12 * j) + 2, 246 + 18 * j, 'fffbe8') for j in range(3)]                        # it is still coming down
    f32(s); s.vignette(); dark(s, 424, 452, .2); return s


# ---------------------------------------------------------------- the first row

def silence():
    """The spring lies in the bed, and for one moment nobody nods."""
    s = bed(); big(s, nodder('down', 3), 372, 396, 2); f32(s); big(s, one('stand', eyes='wide'), 92, 420, 3); big(s, other('stand', eyes='wide'), 560, 420, 3, True); s.glow(320, 170, 420, 200, 'ffe8b0', .16); s.vignette(); dark(s, 424, 452, .2); return s


def too_far():
    """A finger in a garden glove, and at its other end a fence that stands too far to the left."""
    s = bed(); f32(s); big(s, prop(even.pickets, 9, 'mintp', 3, k=1.7, yaw=0), 320, 350, 2); big(s, one('point'), 142, 436, 5); big(s, other('stand', eyes='fierce', nod=-4, handR=(10, 26, 4), handL=(9, 27, 8), elbowR=(0, -.8, 1), elbowL=(0, -.8, -1)), 506, 440, 5, True); s.vignette(); dark(s, 416, 450, .2); return s


def folk_at(i):
    """Whoever lives behind the windows. Nobody of them has a red coat."""
    import townsfolk; q = (dict(coat='navy', hat='gold', hair='silver', prop=None), dict(coat='mint', hat='mustard', hair='gold', build='tall'), dict(coat='plum', hat='cream', hair='silver', build='tall'), dict(coat='mustard', hat='navy', hair='silver', build='round'), dict(coat='teal', hat='gold', build='bent', hair='gold'))[i % 5]
    try: c = townsfolk.folk(**q)
    except KeyError: c = townsfolk.folk(coat='navy', hat='gold', hair=q['hair'], build=q.get('build', 'round'))
    return c.finish(MATS | townsfolk.MATS | {'red': MATS['lilac']}, front=1)[0], c.ox, c.h - c.oy


def windows():
    """All over Evenfield the windows go up. They have come to listen, and it is the best evening for a year."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 5) - .5, noise(480, 640, 5, 2, 9) - .5; s.a[:] = ramp(clip(.60 + .24 * n + .16 * f + .10 * (1 - yy / 480)), [(0, 'c0a498'), (.5, 'ecd4b8'), (1, 'fff4dc')]); r = np.random.default_rng(7)
    for i in range(46): x, y = 2 * r.integers(0, 320), 2 * r.integers(0, 180); [rect(s, x + dx, y + dy, x + dx + 20, y + dy + 8, 'd8b8a0' if i % 3 else 'c8a494') for dx, dy in ((0, 0), (24, 0), (12, 10))[:1 + i % 3]]                        # where the plaster has come off one sees bricks
    rect(s, 0, 176, 640, 186, 'f8ecd8'); rect(s, 0, 186, 640, 190, 'a88c88'); f32(s)
    import yesbird; bird = (yesbird.draw(yesbird.frames()['ovation'][0])[0], yesbird.OX, yesbird.H - yesbird.OY); twin = __import__('twins'); goose = __import__('speaker'); lady = goose.draw(goose.frames()['idle'][0])[0], goose.OX, goose.H - goose.OY
    for j, y in enumerate((30, 206)):
        for i, x in enumerate((84, 242, 400, 558)):
            w, h = 100, 118; X, Y = x - w // 2, y; rect(s, X - 8, Y - 8, X + w + 8, Y + h + 6, 'fffaf0'); rect(s, X - 8, Y + h + 2, X + w + 8, Y + h + 6, 'b49c98'); q = Stage(); q.a[:] = s.a; f32(q); rect(q, X, Y, X + w, Y + h, '6c4c58'); f32(q); q.glow(x, Y + 60, 150, 150, 'ffc874', .75); f32(q)
            for k in range(3): rect(q, X + 8 + 34 * k, Y + 16, X + 26 + 34 * k, Y + 20, 'a87c5c'); rect(q, X + 10 + 34 * k, Y + 6, X + 24 + 34 * k, Y + 16, ('74b8a8', 'a894d4', 'e8b84c')[(i + j + k) % 3])
            f32(q); who = (i + 4 * j); fl = x > 320
            if who == 1:                                                                                      # their necks are long enough for one window each half
                im = twin.draw(twin.frames()['idle'][0])[0]; F = getattr(im, 'F', 1); [big(q, (im[44 * F:88 * F, c0 * F:(c0 + 36) * F], 18, 44), cx, Y + 106, 2) for c0, cx in ((84, x - 24), (134, x + 26))]
            elif who == 6: big(q, bird, x + 4, Y + 164, 2, fl)
            elif who == 3: big(q, lady, x + 6, Y + 214, 2)
            else: big(q, folk_at(who), x + (6 if fl else -6), Y + (150, 168, 168, 152, 148, 152, 0, 168)[who], 2, fl)
            f32(q); s.a[Y:Y + h, X:X + w] = q.a[Y:Y + h, X:X + w]
            for k in (-1, 1):                                                                                 # both shutters are wide open
                a, b = (X - 34, X - 10) if k < 0 else (X + w + 10, X + w + 34); rect(s, a - 2, Y - 6, b + 2, Y + h + 4, '3c4c68'); rect(s, a, Y - 4, b, Y + h + 2, ('5ca898', '9484c4')[j]); [rect(s, a + 4, Y + 4 + 10 * t, b - 4, Y + 8 + 10 * t, ('84ccb8', 'b8a8e0')[j]) for t in range(11)]
            rect(s, X - 12, Y + h - 10, X + w + 12, Y + h - 2, 'fffaf0'); rect(s, X - 12, Y + h - 2, X + w + 12, Y + h + 4, 'c4acac'); rect(s, X + 6, Y + h - 24, X + w - 6, Y + h - 10, 'a86c4c'); rect(s, X + 6, Y + h - 24, X + w - 6, Y + h - 20, 'd89c6c')
            for t in range(9): cx, cy = X + 12 + 10 * t, Y + h - 28 - 3 * (t % 2); rect(s, cx - 4, cy, cx + 6, cy + 6, '58a074'); rect(s, cx, cy - 4, cx + 4, cy, ('fce49c', 'f4f0fc', 'c4b0ec')[t % 3])                                       # geraniums, and none of them red
            f32(s)
    s.a[330:] *= .5; f32(s); m = yy > 356; s.a[m] = ramp(clip(.5 + .3 * f + .2 * n), [(0, '4c7c5c'), (1, '9cc080')])[m]; f32(s); big(s, one('shout'), 246, 440, 3); big(s, other('shout'), 396, 442, 3, True); s.vignette(); dark(s, 436, 460, .3); return s


def soup():
    """The bed is dug over, divided and put together again. Two pots, two recipes, and nothing has been decided."""
    s = bed(show=lambda x, k: k < .33 or k > .41 and k < .6 and abs(x - 360) > 180); s.a *= np.array([.86, .72, .86], np.float32); f32(s); yy, xx = grid(); f, n = noise(480, 640, 5, 2, 9), noise(480, 640, 30, 3, 5); m = yy > 286 + 3 * np.sin(xx / 22); fur = .5 + .5 * np.sin((xx - 320) / (3 + clip((yy - 270) / 200) * 17)); s.a[m] = ramp(clip(.16 + .44 * fur + .3 * f + .2 * (n - .5)), [(0, '34243c'), (.5, '6c4448'), (1, 'a8786c')])[m]; f32(s)
    for i in range(12): x = 40 + 51 * i; big(s, prop(even.pickets, 1, ('mintp', 'creamp')[(i * 5 + i // 3) % 2], i, k=1., yaw=(-20, 14, 4)[i % 3]), x, 300 + (i * 7) % 5, 2)                     # the fence has been moved so often that nobody knows whose half it is
    def fire(c):
        [c.tube([(16 * np.cos(a), 1.5, 9 * np.sin(a)), (-10 * np.cos(a), 4, -6 * np.sin(a))], [2], 'bark') for a in (.3, 1.4, 2.5)]; [c.blob((x, 7, z), (3.4, h, 3), 'flame') for x, z, h in ((-4, 2, 7), (3, 1, 9), (7, 3, 5))]
        for k in (-1, 1): c.tube([(17 * k, 0, 0), (12 * k, 20, 0)], [1.2], 'steel'); c.tube([(-14, 19, 0), (14, 19, 0)], [1.2], 'steel')
        c.hull((0, 27, 0), drum(8, 13, 24), 'tin'); c.hull((0, 35.6, 0), drum(1, 14, 24), 'tin'); c.hull((0, 36.8, 0), drum(.4, 12, 24), 'soupy'); [c.blob((x, 37.4, z), 1.8, m) for x, z, m in ((-5, 2, 'honey'), (4, 4, 'box2'), (1, -3, 'honey'))]; [c.tube([(13 * k, 31, 0), (17, 33, 0) * np.array([k, 1, 1]), (13 * k, 28, 0)], [1.1], 'dark') for k in (-1, 1)]
    for x in (254, 392): s.glow(x, 372, 230, 190, 'ffa850', .6); f32(s)
    big(s, one('ladle'), 178, 424, 3); big(s, other('ladle'), 468, 426, 3, True); [big(s, made(50, 50, fire, 0, 14), x, 420, 3) for x in (254, 392)]; f32(s); [steam(s, (x, 296)) for x in (254, 392)]; f32(s)
    big(s, tau('sit', 1, look='sail'), 82, 432, 3); big(s, riva('bowl', 0), 566, 432, 3, True); f32(s); s.glow(320, 330, 700, 240, 'ffb860', .16); s.vignette(); dark(s, 430, 456, .25); return s


MATS |= {'soupy': (R('9c5c20', 'd8943c', 'f8cc70', 'fff0b0'), .3, .25)}


# ---------------------------------------------------------------- and above

def evening_sky(dark_=False):
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 90, 3, 12) - .5; s.a[:] = ramp(clip(yy / 420 + .10 * n), [(0, '2c3468'), (.4, '6c64a0'), (.7, 'd094a8'), (1, 'fcc898')]); r = np.random.default_rng(8)
    for i in range(44): x, y = 2 * r.integers(0, 320), 2 * r.integers(0, 90); rect(s, x, y, x + 2, y + 2, 'dcdcfc' if i % 4 else 'ffffff')
    for x, y, w in ((110, 250, 120), (520, 214, 150), (330, 300, 200)): m = (np.hypot((xx - x) / w, (yy - y) / 13) < 1 + .5 * n) & (yy < y + 6); s.a[m] = s.a[m] * .45 + hx('fcd0bc') * .55
    return f32(s)


def village(s, y0=356):
    """Evenfield from above: all windows are lit, and out of every chimney comes the smoke of another soup."""
    yy, xx = grid(); n = noise(480, 640, 9, 3, 5) - .5; r = np.random.default_rng(3)
    for j, (dy, col, lite) in enumerate(((0, '46587c', '647a94'), (16, '38506c', '50708c'), (40, '283c54', '3c5870'))):
        top = y0 + dy + (10 - 2 * j) * np.cos((xx - 320) / (90 - 16 * j)); m = yy > top; s.a[m] = hx(col) * .94 + n[m][..., None] * .10; e = m & (yy < top + 3); s.a[e] = hx(lite)
        for i in range(26 - 6 * j): x = int(r.uniform(0, 640)); X, Y = np.hypot(xx - x, yy - top - 1), 5 + 1.6 * j; m = X < Y; s.a[m] = hx(col) * .86; m = np.hypot(xx - x + 2, yy - top + 1) < Y * .55; s.a[m] = hx(lite)
    f32(s); L = []
    for i, x in enumerate((60, 134, 212, 276, 364, 428, 506, 580)):
        y = y0 + 40 + 9 * (i % 2); w = 21; L.append((x, y)); rect(s, x - w, y - 20, x + w, y, 'a898b4'); rect(s, x - w, y - 20, x + w, y - 18, '6c6488'); rect(s, x + w - 6, y - 18, x + w, y, '8878a0')
        for j in range(8): k = w + 5 - 2.4 * j; rect(s, x - k, y - 22 - 2 * j, x + k, y - 20 - 2 * j, ('4c5484', '5c6494')[j % 2])
        for d in (-1, 1): rect(s, x + 9 * d - 3, y - 42, x + 9 * d + 3, y - 32, '9c8ca4'); rect(s, x + 9 * d - 4, y - 43, x + 9 * d + 4, y - 41, 'c4b4c0'); rect(s, x + 12 * d - 5, y - 15, x + 12 * d + 5, y - 5, 'e8dcd8'); rect(s, x + 12 * d - 4, y - 14, x + 12 * d + 4, y - 6, 'ffd878'); rect(s, x + 12 * d, y - 14, x + 12 * d + 1, y - 6, 'c89458')
        rect(s, x - 4, y - 13, x + 4, y, 'e8dcd8'); rect(s, x - 3, y - 12, x + 3, y, ('3c8480', '7c6cac')[x > 320])
        t = np.clip((y - 44 - yy) / 46, 0, 1.2); cx = x + 9 + 7 * np.sin(t * 6 + i) * t + 10 * t; m = (yy < y - 44) & (t < 1) & (np.abs(xx - cx) < 2 + 6 * t); s.a[m] = s.a[m] * (.62 + .3 * t[m])[..., None] + hx('ece0ec') * (.38 - .3 * t[m])[..., None]
    f32(s); [s.glow(x, y - 8, 80, 54, 'ffc868', .38) for x, y in L]; f32(s); m = (np.abs(xx - 320) < 3 + (yy - y0) * .16) & (yy > y0 + 4); s.a[m] = hx('3c7464') * .9 + n[m][..., None] * .3; m &= xx < 318; s.a[m] = clip(s.a[m] * 1.3); return f32(s)


def crooked():
    """She hangs in the sky a little askew and does not understand it. It was so quiet when she left."""
    s = evening_sky(); village(s, 352); im, ox, oy = her(-7, legs=False, eyes=.2, left=False); big(s, (im, ox, oy), 330, 262, 1, tint=np.array([.96, .90, .98], np.float32)); f32(s)
    for x, y, k in ((206, 326, 1.), (322, 318, 1.3), (438, 328, .9)):                                       # what comes up from below: not one word, only that there are many
        for j in range(3): yy, xx = grid(); d = np.hypot((xx - x) / 1.6, yy - y - 30); m = (np.abs(d - (14 + 9 * j) * k) < 1.1) & (yy < y + 26 - 6 * j) & (np.abs(xx - x) < (12 + 9 * j) * k); s.a[m] = s.a[m] * .4 + hx('ffe8b0') * .6
    f32(s); s.vignette(); dark(s, 420, 452, .3); return s


def same_note():
    """Both take off, and in the air behind both stands the same small wave. Nobody says anything about it."""
    s = evening_sky(); village(s, 372); big(s, tie(-6, legs=False), 162, 176, 1); im, ox, oy = her(-6, legs=False, left=False); big(s, (im, ox, oy), 446, 318, 1); f32(s); hum(s, 70, 246, 1.1); hum(s, 208, 330, 1.1); s.vignette(); dark(s, 420, 452, .3); return s


def logbook():
    """The page of this day. The patch is pressed between the pages until Riva finds her thread."""
    s = bench(.5); yy, xx = grid(); f32(s); rect(s, 70, 44, 572, 392, '34508c'); rect(s, 70, 388, 572, 394, '1c2c5c'); [paper(s, *q, 'fbf0d4', (), 4 + i) for i, q in enumerate(((82, 52, 320, 382), (320, 52, 560, 382)))]; m = np.abs(xx - 320) < 26; s.a[m & (yy > 52) & (yy < 384)] *= (1 - .34 * np.exp(-(np.abs(xx - 320) / 9)))[..., None][m & (yy > 52) & (yy < 384)]; f32(s)
    for y in range(92, 372, 34): rect(s, 98, y, 304, y + 2, 'd4c8c8'); rect(s, 338, y, 544, y + 2, 'd4c8c8')
    for j, line in enumerate(('One garden,', 'two owners.', 'Still being', 'discussed.')): write(s, line, 350, 126 + 68 * (j // 2) * 1.2 + 34 * (j % 2) - 2, 13, '3c4c80', 3 + j, k=2.6)
    for k, c in ((-1, '6cb09c'), (1, 'a894d4')):                                                             # two hats and one garden, drawn in two minutes
        x = 200 + 52 * k; m = np.hypot((xx - x) / 34, (yy - 150) / 6) < 1; s.a[m] = hx('e0b85c'); m = (np.hypot((xx - x) / 17, (yy - 148) / 20) < 1) & (yy < 149); s.a[m] = hx('f0cc78'); rect(s, x - 17, 142, x + 18, 148, c); m = np.abs(np.hypot(xx - x, yy - 172) - 19) < 1.6; m &= yy > 156; s.a[m] = hx('3c4c80'); [rect(s, x + d, 170, x + d + 3, 175, '3c4c80') for d in (-8, 6)]; m = (np.hypot((xx - x + 14 * k), (yy - 182) * 1.2) < 5); s.a[m] = hx('3c4c80')
    for i in range(7): x = 112 + 27 * i; rect(s, x, 222 + (i * 5) % 7, x + 3, 256, 'a07858'); [rect(s, x + d, 226 + 8 * j + (i * 5) % 7, x + d + 7, 230 + 8 * j + (i * 5) % 7, '70a878') for j, d in enumerate((2, -6, 2))]
    f32(s); glove_patch(s, 200, 316); s.glow(320, 200, 640, 420, 'ffe8b8', .12); s.vignette(); dark(s, 396, 432, .2); return s


def glove_patch(s, x, y, k=1.):
    """The palm of a garden glove with its thumb still on it."""
    f32(s); yy, xx = grid(); n = noise(480, 640, 6, 2, 3); u, v = (xx - x) / k, (yy - y) / k; q = np.maximum(np.abs(u) / 38, np.abs(v) / 30) + .10 * (np.hypot(u / 38, v / 30) - 1); th = np.hypot(u - np.clip(u, 30, 52), v + 16 + .5 * (np.clip(u, 30, 52) - 30)); body = (q + .05 * (n - .5) < 1) | (th < 11)
    edge = (q + .05 * (n - .5) < 1.09) | (th < 14); s.a[edge] = hx('5c4430'); s.a[body] = ramp(clip(.5 + .4 * (n - .5) - .006 * u - .008 * v), [(0, 'a07c48'), (.6, 'd4b074'), (1, 'f4dca4')])[body]; m = body & (v > 19) & (np.abs(u) < 39); s.a[m] = hx('64946c'); m = body & (np.abs(v - 24) < 1.4) & (np.abs(u) < 39); s.a[m] = hx('a0c898'); f32(s)
    for i in range(7): X = x + (-32 + 10.6 * i) * k; rect(s, X, y - 34 * k, X + 3, y - 24 * k, '90ecd4')
    return f32(s)


NAMES = {'even_leans': 'leans', 'even_at_the_gate': 'at_the_gate', 'even_papers_apart': 'papers_apart'} | {f'even_{n}': n for n in ('side_by_side', 'inside', 'cupboard', 'overgrown', 'both_smile', 'my_foot', 'hush', 'papers', 'ballot', 'settled', 'envoy', 'silence', 'too_far', 'windows', 'soup', 'crooked', 'same_note', 'logbook')}
ALL = tuple(NAMES)


def leans(): return side_by_side(True)
def at_the_gate(): return both_smile(True)
def papers_apart(): return papers(False)
