"""Key scenes of Guffaw, painted by art/concept/laugh.py and meant as drafts for its stills."""
import numpy as np
import clown, giggles, hero, oldjoke, oldlaugh, partner, scene_guffaw as town, squib, straightman
from clock import drum
from guffaw import FAIR, facing, hexc, stamp
from raster import Canvas, bezier, rot, slab
from scene import noise, ramp
from stage import *
from story import big, dark, place
from story_august import rect
from story_low import grid, soften

HF, PF = hero.frames() | hero.stills(), partner.frames() | partner.stills()
MATS = town.low.SEA


def pick(F, k, i): return F[k] if isinstance(F[k], dict) else F[k][i]
def tau(pose='rest', i=1, draw=hero.draw_picnic, **kw): return draw(pick(HF, pose, i) | dict(sheathed=True, bare=True) | kw)[0], hero.OX, hero.H - hero.OY
def riva(pose='rest', i=1, draw=partner.draw_cave, **kw): return draw(pick(PF, pose, i) | dict(tool=False) | kw)[0], partner.OX, partner.H - partner.OY
def of(m, an='idle', i=1, **kw): return m.draw(m.frames()[an][i] | kw)[0], m.OX, m.H - m.OY
def done(c, mats=MATS): return c.finish(mats, front=1)[0], c.ox, c.h - c.oy


def prop(w, h, paint, yaw=0, pitch=10, oy=8): c = Canvas(w, h, w // 2, oy, yaw=yaw, pitch=pitch); paint(c); return done(c)


def folk(seed, laugh=False, turn=0, s=3.2, what='', sit=False):
    """One of the town, as large as in a still."""
    c = Canvas(90, 100, 45, 8, yaw=0, pitch=8); town.person(c, (0, 0, 0), rot('y', turn), seed, s, sit, what, laugh); return done(c)


def ha(s, x, y, r, n=9, a0=200, a1=340, col='ffd860', k=2):
    """Strokes around something that laughs."""
    for a in np.radians(np.linspace(a0, a1, n)):
        for q in range(0, 18, 2): u = r + q; rect(s, x + u * np.cos(a), y + u * np.sin(a), x + u * np.cos(a) + 2 * k, y + u * np.sin(a) + 2 * k, col)


def paperbits(s, n, seed=2, y1=400, cols=('f8cc58', '6cc0a8', 'fff6dc', 'c8bce0')):
    r = np.random.default_rng(seed)
    for i in range(n): x, y = r.uniform(0, 640), r.uniform(0, y1); w, h = ((8, 4), (4, 8), (6, 6))[i % 3]; rect(s, x, y, x + w, y + h, cols[i % len(cols)])
    s.a = s.a.astype(np.float32)


def crate(open_=False, lift=0.):
    """Pale boards and a tin strap, dusty from the shelf. A frill of waistcoat hangs out of the gap."""
    def paint(c):
        w, h, d = 24, 17, 16; r = np.random.default_rng(3); T = rot('z', lift)
        for i in range(5):
            y = 3.6 + 7 * i
            for o, q in (((0, y, d), (w, 3, 1.1)), ((w, y, 0), (1.1, 3, d)), ((-w, y, 0), (1.1, 3, d))): c.hull(T @ np.array(o, float), slab(q[0], q[1] - r.uniform(0, .3), q[2]), 'bake', R=T)
        for x in (-w + 3, w - 3): c.hull(T @ (x, 17.4, d + 1.2), slab(2.6, 17.6, .8), 'cream', R=T); [c.blob(T @ (x, y, d + 2.4), .9, 'black') for y in (4, 17, 31)]
        c.hull(T @ (0, 11, d + 1.4), slab(w + 1, 1.6, .7), 'tin', R=T); q = T @ (1, 23, d + 1.6); c.hull(q, slab(10, 6.4, .5), 'white', R=T @ rot('z', -4)); [c.mark(q + T @ np.array([x, 3 - 3 * j, 1]), hexc('4c3460'), 3) for j in range(3) for x in np.arange(-7, 7 - 3 * (j == 2), .8) if int(x * 2.1 + 40 + 7 * j) % 5]
        if open_: c.hull((0, 33, 0), slab(w - 1.4, 1, d - 1.4), 'black')
        else:
            L = T @ rot('z', 7); o = T @ (0, 36.4, 0); c.hull(o + (1, 1.8, 0), slab(w - 2, 2, d - 1), 'black', R=T); [c.blob(T @ (x, 36, d + .4 * np.sin(x)), (2.6, 2 + .6 * np.sin(x), 2), 'dust2', new=False) for x in np.arange(-17, 18, 3)]
            c.hull(o + (0, 5.4, 0), slab(w + 1.6, 1.6, d + 2), 'bake', R=L); [c.hull(o + L @ np.array([x, 7.6, 0]), slab(2, .8, d + 2), 'cream', R=L) for x in (-15, 15)]
    return prop(100, 90, paint, -18, 13, 12)


def deck():
    """On the roof of the ship, in the morning, between two worlds."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 70, 4, 12), noise(480, 640, 6, 2, 5); s.a[:] = ramp(np.clip(yy / 300, 0, 1), [(0, '5c9cd4'), (.5, 'a4d4ec'), (1, 'fce8cc')])
    for j, (y0, h) in enumerate(((120, 70), (190, 60), (262, 70))): t = y0 - (noise(480, 640, 90 + 30 * j, 4, 31 + j)[60:61] - .42).clip(0) * h * 4; m = (yy > t) & (yy < y0 + 40 + 12 * (f - .5)); s.a[m] = s.a[m] * .25 + ramp(np.clip((yy - t) / 80 + (f - .5) * .2, 0, 1), [(0, 'fffcf4'), (1, 'd4d4ec')])[m] * .75
    g = yy > 316; v = (yy - 316) / 100; seam = np.abs((xx - 320) / (1 + np.clip(v, 0, 2)) % 44) < 2; s.a[g] = (ramp(np.clip(v, 0, 1), [(0, 'a4a8c0'), (.4, '7c84a8'), (1, '444c74')]) * (.9 + .16 * f)[..., None])[g]; s.a[g & seam] *= .74
    for y in range(330, 480, 34):
        for x in range(14, 640, 44): u = 320 + (x - 320) * (1 + (y - 316) / 130); rect(s, u + 8, y, u + 10, y + 2, 'd4d8ec')
    for x in range(20, 660, 88): rect(s, x, 226, x + 8, 318, '545c84'); rect(s, x, 226, x + 2, 318, '98a4c8')
    for y in (222, 264): rect(s, 0, y, 640, y + 8, '646c94'); rect(s, 0, y, 640, y + 2, 'd0d8ec')
    s.a = s.a.astype(np.float32); return s


def dust(s, x, y, n=60, seed=1, w=120, h=40):
    r = np.random.default_rng(seed)
    for i in range(n): a, b = x + r.normal(0, w), y - abs(r.normal(0, h)); q = 2 * int(r.integers(1, 3)); rect(s, a, b, a + q, b + q, ('fffcf4', 'd8cce8', 'ecdcc8')[i % 3])
    s.a = s.a.astype(np.float32)


# ---------------------------------------------------------------- arrival

def giggle():
    """A crate that cannot stand still. Nobody has said anything funny."""
    s = deck(); yy, xx = grid(); d = np.hypot((xx - 322) / 104, (yy - 392) / 14); s.a[d < 1] *= .6; s.a = s.a.astype(np.float32); im = crate(False, 7.); big(s, im, 326, 380, 4); ha(s, 322, 262, 116, 9, 205, 335); dust(s, 322, 396, 40, w=70, h=8)
    big(s, tau('rest', 1, nod=12, lean=-4), 104, 400, 4); big(s, riva('rest', 1, nod=10), 552, 400, 4, True); s.vignette(); dark(s, 402, 434, .2); return s


def straight():
    """Everything one can wish for at a fair, and not one corner of a mouth goes up."""
    s = soften(place('serious', rays=.3, show=lambda x, k: k < .62), 1.); 
    for i, (x, q) in enumerate(((40, 'paper'), (344, 'case'), (596, 'paper'))): big(s, folk(i * 2 + 3, turn=(20, 0, -20)[i], what=q, s=2.6), x, 350, 2 if i == 1 else 3)
    big(s, tau('rest', 1, nod=0), 130, 408, 3); big(s, riva('rest', 1), 236, 410, 3); big(s, of(clown, 'show', 0), 470, 408, 3); s.vignette(); dark(s, 408, 438, .2); return s


def escapes():
    """He only wanted to look. It is round, it is dusty, and it has waited for years."""
    s = soften(place('serious', rays=.3, show=lambda x, k: k < .5), 1.4); x, y = 330, 398; big(s, crate(True), x, y, 4); s.glow(x, 250, 420, 420, 'fff0c0', .45)
    P = bezier([(332, 262), (330, 170), (350, 130), (396, 140)], 40); r = np.random.default_rng(4)
    for i, (a, b) in enumerate(P):
        for _ in range(4): u, v = r.normal(0, 26 - .3 * i, 2); q = 2 * int(r.integers(2, 7)); rect(s, a + u, b + v, a + u + q, b + v + q, ('fffcf4', 'e4d8f0', 'c8bce0')[int(r.integers(3))])
    s.a = s.a.astype(np.float32); T = rot('z', 0); c = Canvas(90, 60, 45, 20, yaw=-24, pitch=18); L = rot('z', 38); c.hull((0, 14, 0), slab(24, 1.6, 17), 'bake', R=L); [c.hull(L @ np.array([k, 1.8, 0]) + (0, 14, 0), slab(2, .8, 17), 'cream', R=L) for k in (-14, 14)]; big(s, done(c), 196, 150, 3)
    big(s, of(oldlaugh, 'glad', 2), 400, 206, 2, True); dust(s, 330, 250, 60, 5, 50, 50)
    big(s, tau('hurt', 0, eyes='open'), 118, 404, 4); big(s, riva('guard', 1) if 'guard' in PF else riva('rest'), 560, 404, 4, True); s.vignette(); dark(s, 408, 438, .2); return s


def cloud_(s, x, y, k): im, ox, oy = of(oldlaugh, 'cloud', 1); s.sprite(im, ox, oy, x, y, k)


def hatcloud():
    """It finds the hats very funny. The jokes less so."""
    s = place('hats', rays=.4, show=lambda x, k: k < .95); cloud_(s, 352, 258, 3); r = np.random.default_rng(3)
    for i, (x, y, a) in enumerate(((112, 118, 24), (196, 70, -20), (556, 94, 16), (590, 190, -30), (236, 176, 34))): c = Canvas(44, 40, 22, 18, yaw=16, pitch=10); town.hat(c, (0, 0, 0), (0, 5, 1, 2, 4)[i], town.HATS[(i * 3 + 1) % 7], 2.3, R=rot('z', a), band='cream'); big(s, done(c), x, y, 2)
    for i, (x, l) in enumerate(((36, False), (598, False))): big(s, folk(i * 3 + 1, l, turn=(24, -24)[i], s=2.7), x, 398, 3)
    big(s, tau('rest', 1, nod=-22), 168, 412, 3); big(s, riva('rest', 1, nod=-20), 266, 414, 3); big(s, of(clown, 'show', 0, nod=-10), 480, 412, 3); s.vignette(); dark(s, 412, 440, .2); return s


def bigtop(light=(430, 300), warm=.4, door=False, full=0):
    """The tent from within: canvas in stripes that meet at the top, a ring of sawdust, and rows of benches. full: how many have come."""
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 60, 3, 9), noise(480, 640, 4, 2, 10); a = np.arctan2(xx - 330, yy + 150); k = np.floor(a / .105).astype(int); fold = (a / .105) % 1; c1 = np.where((k % 2 == 0)[..., None], hx('b8843c'), hx('cfc0a4')); s.a[:] = c1 * (.52 + .34 * np.sin(fold * 3.1416) + .10 * (n - .5))[..., None]
    q = (yy > 150) & (yy < 162); s.a[q] = s.a[q] * .5; [rect(s, x, 0, x + 12, 330, '4c3040') or rect(s, x, 0, x + 4, 330, '805468') for x in (96, 556)]
    for i in range(33): x = 20 * i; y = 150 + 10 * np.sin((x - 102) / 460 * 3.1416 * 2) ** 2; rect(s, x, y, x + 12, y + 8, ('6cc0a8', 'f4d078', 'fff0d8')[i % 3]); rect(s, x + 4, y + 8, x + 8, y + 12, ('34807c', 'c89030', 'c8b090')[i % 3])
    g = yy > 306; s.a[g] = (ramp(np.clip((yy - 306) / 120, 0, 1), [(0, '9c7850'), (.4, 'c09860'), (1, '6c4c44')]) * (.86 + .26 * f)[..., None])[g]
    d = np.hypot((xx - 400) / 270, (yy - 372) / 62); m = (d > .94) & (d < 1.03) & (yy < 440); s.a[m] = (hx('f0dcb4') * np.where((np.degrees(np.arctan2((yy - 372) * 4, xx - 400)) // 12 % 2 == 0), 1., .62)[..., None])[m]; m = (d >= 1.03) & (d < 1.07) & (yy > 372); s.a[m] = hx('5c3c40')
    if door:                                                                                                                    # the evening looks in, and somebody stands in it
        m = (np.abs(xx - 196) < 44 - np.clip(150 - yy, -160, 0) * .16) & (yy > 176) & (yy < 330); s.a[m] = ramp(np.clip((yy - 176) / 150, 0, 1), [(0, 'fce8a8'), (.6, 'ffd088'), (1, 'f0a468')])[m]
        for sgn in (-1, 1): m = (np.abs(xx - 196 - sgn * (52 + (yy - 176) * .16)) < 9 + (yy - 176) * .05) & (yy > 170) & (yy < 334); s.a[m] = hx('e8dcc0' if sgn > 0 else 'c89848') * .9
    s.a = s.a.astype(np.float32); x, y = light
    if warm: beam = np.clip(1 - np.abs((xx - (330 + (x - 330) * yy / y)) / (22 + yy * .30)), 0, 1) * (yy < y + 80); s.a += (beam[..., None] ** .6 * hx('fff0c0') * .24).astype(np.float32); s.glow(x, y + 60, 360, 110, 'ffe8b0', warm)
    if door: w = np.clip((yy - 322) / 110, 0, 1); m = (yy > 322) & (np.abs(xx - 196 - 90 * w) < 54 + 60 * w); s.a[m] = np.minimum(s.a[m] + hx('ffd890') * .32, 1)
    s.a = s.a.astype(np.float32); return s


def seat(s, x, y, k=3, yaw=62): big(s, prop(60, 60, lambda c: (c.hull((0, 11, 0), slab(8, 1.4, 7), 'bake'), c.hull((0, 21, -7), slab(8, 6, 1.1), 'mint'), [c.tube([(a, 0, b), (a, 11, b)], [1], 'bake') for a in (-7, 7) for b in (-6, 6)]), yaw, 12), x, y, k)


def tent():
    """Every evening at eight, for thirty years. The first row is reserved for whoever laughs."""
    s = bigtop((452, 300)); big(s, of(straightman, 'ask', 1), 470, 388, 3)
    for x, y in ((36, 340), (94, 338), (152, 337), (210, 337)): seat(s, x, y, 2)
    for x, y in ((24, 370), (100, 368), (176, 366), (252, 365)): seat(s, x, y, 3)
    for x, y in ((40, 414), (142, 412), (244, 410)): seat(s, x, y, 4)
    s.vignette(); dark(s, 412, 440, .2); return s


# ---------------------------------------------------------------- the end

def crowd(s, laugh, back=True):
    for i, (x, y) in enumerate(((22, 352), (92, 346), (160, 350), (478, 350), (548, 346), (618, 352))): back and big(s, folk(i + 6, laugh, turn=18 if x < 320 else -18, s=2.5), x, y - (8 if laugh and i % 2 else 0), 2 if False else 3)


def waits():
    """They have put on their hats and stand around it. Who begins?"""
    s = place('hats', rays=.4, show=lambda x, k: k < .7); crowd(s, False); s.glow(322, 240, 360, 340, 'fff0c8', .26); big(s, of(oldlaugh, 'calm', 1, eyes='open', false=1.), 322, 390, 3); big(s, tau('rest', 1), 110, 412, 4); big(s, riva('rest', 1), 548, 412, 4, True); s.vignette(); dark(s, 412, 440, .2); return s


def bang():
    """Two seconds of silence, and then somebody goes off who has never gone off before."""
    s = place('hats', rays=.4, show=lambda x, k: k < .7); crowd(s, False); s.a = s.a * np.array([.74, .72, .86], np.float32); s.glow(322, 250, 620, 520, 'fff0b0', .8); big(s, of(squib, 'bang', 2), 322, 376, 3); paperbits(s, 46, 5, cols=('f8cc58', '6cc0a8', 'fff6dc', '2c7c6c'))
    big(s, tau('hurt', 1, eyes='open', nod=-4), 84, 414, 3); big(s, riva('hurt', 1, eyes='open'), 566, 414, 3, True); s.vignette(); dark(s, 412, 440, .2); return s


def everybody():
    """It is not the old one. It is much louder, and it is theirs."""
    s = place('hats', rays=.7, show=lambda x, k: k < .7); s.a *= np.array([1.05, 1.02, .98], np.float32); crowd(s, True)
    for i, (x, y, a) in enumerate(((70, 70, 24), (160, 120, -28), (262, 56, 12), (392, 84, -16), (488, 48, 30), (574, 116, -20))): c = Canvas(44, 40, 22, 18, yaw=16, pitch=10); town.hat(c, (0, 0, 0), i, town.HATS[(i * 2 + 1) % 7], 2.5, R=rot('z', a), band='cream'); big(s, done(c), x, y, 2)
    s.glow(322, 240, 520, 400, 'ffe8a8', .30); big(s, of(oldlaugh, 'glad', 1), 236, 398, 3); big(s, of(squib, 'glad', 2), 366, 410, 2); big(s, of(clown, 'laugh', 1), 466, 406, 3); paperbits(s, 60, 7, 330); big(s, tau('rest', 1, nod=-16, eyes='shut', lean=-6), 84, 414, 3); big(s, riva('rest', 1, nod=-14, eyes='shut'), 576, 414, 3, True); s.vignette(); dark(s, 412, 440, .2); return s


def firstrow():
    """Somebody asks whether the seat is taken. It has not been for thirty years."""
    s = bigtop((490, 300)); big(s, of(straightman, 'stall', 0, lean=-2, hat=.3), 506, 388, 3)
    for i, (x, y) in enumerate(((40, 346), (106, 342), (172, 340))): seat(s, x, y, 3)
    seat(s, 60, 410, 4); seat(s, 330, 412, 4); big(s, of(oldlaugh, 'calm', 1, eyes='open', handF=(24, 27, -16), nod=6), 192, 408, 3, True); s.vignette(); dark(s, 414, 440, .2); return s


def door():
    """The last evening. The light comes from the wrong side."""
    s = bigtop((500, 300), .3, True); g = of(giggles, 'answer', 0); big(s, g, 196, 346, 2, True); s.glow(196, 250, 240, 220, 'ffe0a0', .30)
    for i, (x, l) in enumerate(((30, False), (104, False), (290, False), (364, False))): big(s, folk(i + 1, False, turn=196 if i < 2 else 168, s=2.6, sit=True), x, 352, 3); seat(s, x, 404, 3, 180)
    big(s, of(straightman, 'stall', 1), 512, 392, 3); s.vignette(); dark(s, 410, 440, .2); return s


def cork():
    """The parcel held a board, the last one of the wall between the cabins, and Riva has kept it. The light from either side meets at it, and in its knothole there is a cork."""
    import board
    s = Stage(); yy, xx = grid(); n, f = noise(480, 640, 40, 3, 5), noise(480, 640, 5, 2, 6); left = xx < 320; plank = np.abs(yy % 44 - 2) < 2; t = np.clip((xx - 250) / 140, 0, 1)[..., None]; t = np.round((t + (f - .5)[..., None] * .16) * 10).clip(0, 10) / 10
    s.a[:] = (hx('3c4870') * (1 - t) + hx('9c6c54') * t) * (.86 + .24 * n + .08 * f)[..., None]; s.a[plank] *= .72; s.a[np.roll(plank, 2, 0)] *= 1.12
    for x in (60, 180, 460, 580): s.a[np.abs(xx - x) < 3] *= .8; [rect(s, x - 1, y + 8, x + 1, y + 10, '8c94b8' if x < 320 else 'd4b498') for y in range(0, 380, 44)]
    m = yy > 372; s.a[m] = ((hx('4c4460') * (1 - t) + hx('805048') * t) * (.8 + .3 * f)[..., None])[m]; rect(s, 0, 368, 640, 374, '2c2038')
    s.a = s.a.astype(np.float32); d = np.hypot(xx - 84, yy - 118); s.a[d < 46] = hx('8c7c80'); s.a[d < 40] = hx('1c2458'); s.a[(d < 40) & (yy > 96 + 14 * np.sin(xx / 30))] = hx('28387c'); r = np.random.default_rng(3)
    for i in range(16): u, v = r.uniform(-26, 26, 2); rect(s, 84 + u, 118 + v, 86 + u, 120 + v, 'fff4d0')
    def hers(c):
        c.hull((0, 0, 0), slab(36, 1.4, 7, .4), 'bake'); [c.tube([(x, -1, -4), (x, -7, -6), (x, -1, 4)], [.8], 'tin') for x in (-28, 28)]; c.hull((-29, 6.4, 0), drum(5, 4, 14), 'glass'); c.hull((-29, 12, 0), drum(1, 4.2, 14), 'tin'); [c.blob((-29 + d, 4 + e, 3.6), 1, 'gold') for d, e in ((-2, 0), (0, 1), (1.6, -.4), (-.6, 3), (1.6, 3))]                 # a jar full of screws
        for y in (2.6, 11.4): c.hull((-17, y, 0), drum(.8, 4, 14), 'bake')
        c.hull((-17, 7, 0), drum(3.8, 3, 14), 'mint'); [c.tube([(-20.2, y, 1), (-13.8, y + .5, 1)], [.35], 'cream') for y in (4.6, 6.6, 8.6)]                                                                                                                                              # a spool, and it is the thread that everybody knows
        c.hull((-4, 5, 0), drum(3.6, 4, 14, 4.6), 'crust'); [c.tube(bezier([(-4, 8, 0), (-4 + 2 * d, 14, 0), (-4 + 6 * d, 15 - 2 * abs(d), 1)], 7), [1.2, 1.6, .4], 'leaf') for d in (-1, -.4, .4, 1)]
        c.tube([(8, 2.6, 0), (20, 4.4, 0)], [1.5], 'tin'); ring_ = [(22.4 + 3 * np.cos(q), 5 + 3 * np.sin(q), 0) for q in np.linspace(.8, 5.6, 13)]; c.tube(ring_, [1.3], 'tin'); c.hull((29, 5, 0), drum(3.8, 3.4, 14), 'cream'); c.tube([(32, 7, 0), (35, 5.4, 0), (32, 3.4, 0)], [.8], 'cream')
    def his(c):
        c.hull((0, 0, 0), slab(17, 1.3, 6, .4), 'bake'); c.hull((-9, 3, 0), drum(1.6, 4.4, 14), 'bake'); c.blob((-9, 8.6, 0), 4.6, 'glass'); c.blob((-9, 6.4, 0), (3.6, 1.8, 3.6), 'white')
        for i, m in enumerate(('jam', 'mustard', 'plume')): c.hull((2, 2.6 + 2.6 * i, 0), slab(6 - .5 * i, 1.2, 4), m, R=rot('y', 8 * i)); c.hull((2.4, 2.6 + 2.6 * i, .5), slab(5.6 - .5 * i, .8, 4), 'white', R=rot('y', 8 * i))
        c.hull((13, 4, 0), drum(2.6, 2.4, 12), 'tin'); c.tube([(13, 6, 0), (14, 12, 0)], [.7], 'mustard')
    big(s, prop(90, 40, hers, 0, 10, 14), 520, 124, 2)
    s.a = s.a.astype(np.float32)
    lamp = prop(40, 50, lambda c: (c.hull((0, 1.4, 0), drum(1.4, 6, 14), 'tin'), c.tube([(0, 2, 0), (0, 18, 0)], [1], 'tin'), c.hull((0, 22, 0), drum(5, 8, 16, 4.6), 'mustard'), c.blob((0, 17, 0), 3, 'spark')), 0, 6); table = prop(60, 40, lambda c: (c.hull((0, 20, 0), slab(14, 1.4, 9), 'bake'), [c.tube([(x, 0, z), (x, 20, z)], [1.3], 'bake') for x in (-11, 11) for z in (-6, 6)]), 20, 10); big(s, table, 590, 398, 3); big(s, lamp, 590, 334, 3); s.glow(590, 270, 460, 420, 'ffc878', .55)
    # his hammock, and the blanket that was sewn for him
    P = bezier([(-52, 34, 0), (-24, 6, 0), (24, 6, 0), (52, 30, 0)], 25)
    def hammock(c): c.tube(P, [1.2, 5, 7, 8, 7, 5, 1.2], 'mint'); c.tube(P[7:19] + np.array([0, 3.4, 3.]), [3, 5, 6, 5, 3], 'plume'); [c.mark(q + (0, 4 * np.sin(i * 1.7), 8), hexc('b4ecd0'), 5) for i, q in enumerate(P[4:21])]; [c.tube([P[k], P[k] + (8 * g, 14, 0)], [.8], 'bake') for k, g in ((0, -1), (-1, 1))]; c.blob(P[4] + (0, 6, 2), (8, 4, 5), 'cream')
    big(s, prop(140, 70, hammock, 0, 6, 8), 112, 366, 2, tint=np.array([.72, .74, .84], np.float32)); big(s, prop(50, 40, his, 0, 10, 10), 252, 106, 2, tint=np.array([.72, .76, .92], np.float32))
    # her bunk, and a lamp that is always on
    def bunk(c): c.hull((0, 12, 0), slab(34, 3, 12), 'bake'); [c.hull((x, 14, 0), slab(1.6, 14, 12), 'bake') for x in (-34, 34)]; c.hull((0, 17, 0), slab(32, 3, 11, 1), 'cream'); c.hull((6, 19.6, .6), slab(26, 2.4, 11.6, 1.4), 'mint'); c.blob((-25, 22, 0), (6, 3, 8), 'white'); [c.mark((x, 20, 13), hexc('fff6dc'), 4) for x in np.arange(-18, 32, 2)]
    big(s, prop(100, 50, bunk, 12, 14, 8), 500, 384, 2, tint=np.array([.86, .80, .80], np.float32))
    s.a = np.where((xx < 316)[..., None], s.a * np.array([.84, .90, 1.06]), s.a); s.a = np.clip(s.a, 0, 1).astype(np.float32)
    c = Canvas(110, 110, 55, 10, yaw=14, pitch=8); board.board(c, wrap=True); big(s, done(c, MATS | board.MATS), 330, 402, 3)
    big(s, tau('rest', 1, nod=0), 176, 406, 4); big(s, riva('rest', 1, nod=2, handR=(22, 28, 8), elbowR=(0, -1, .4)), 458, 406, 4, True); s.glow(334, 246, 120, 110, 'ffe8b8', .22); s.vignette(); dark(s, 412, 440, .2); return s


# ---------------------------------------------------------------- before the first trips, and what else there is to see

def never_off():
    """A firecracker that has waited all its life. Nobody hurries it."""
    s = place('serious', rays=.4, show=lambda x, k: k < .7); big(s, of(squib, 'calm', 2, eyes='open'), 372, 402, 4, True); big(s, riva('rest', 1, nod=8), 190, 408, 4); s.vignette(); dark(s, 412, 440, .2); return s


def know_this():
    """The beard has told this one before."""
    s = place('hats', rays=.4, show=lambda x, k: k < .7); big(s, of(oldjoke, 'calm', 2), 436, 402, 4, True); big(s, tau('rest', 1, nod=2), 190, 408, 4); s.vignette(); dark(s, 412, 440, .2); return s


def case351():
    """The page of the log book for the old laugh, which sits in the first row by now."""
    from story_rounds import page
    return page(soften(bigtop(), 5), 'Case 351', 'One laugh', lambda s: big(s, of(oldlaugh, 'glad', 1), 252, 306, 1), 'Returned')


def town_booth():
    """Tickets are sold here for whoever wants to enjoy it quietly."""
    s = place('serious', rays=.4, show=lambda x, k: k < .7); w, h, ox, oy, paint, _ = town.booth(4); c = Canvas(w, h, ox, oy, yaw=0, pitch=10); paint(c); big(s, done(c), 226, 338, 3); big(s, of(clown, 'show', 0), 404, 340, 3, True); dark(s, 344, 400, .16); return s


def lifted(still):
    """The same a little higher, so that nobody stands behind the lines below."""
    def paint(): s = still(); s.a = np.concatenate([s.a[34:], s.a[-34:]]).astype(np.float32); s.a[446:] = s.a[445:446]; dark(s, 366, 400, .14); return s
    return paint


# The stills carry the keys of their slides.
ALL = ('giggle', 'straight', 'escapes', 'hatcloud', 'tent', 'waits', 'bang', 'everybody', 'firstrow', 'door', 'cork', 'never_off', 'know_this', 'case351')
for n in ALL[:-1]: globals()[n] = lifted(globals()[n])
