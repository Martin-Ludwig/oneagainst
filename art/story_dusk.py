"""The stills of Long Dusk, painted by art/story.py, and its town, painted by art/town.py.

Everything here is lit from both sides: the desert glows on the left, the ice shines on the
right. The bell, the snoring and the fair have lost their sound, which is an empty bubble."""
import numpy as np
import dusk, hero, hopper, map as chart, nightmayor, ship
import map_dusk  # noqa: F401  its materials
from clock import drum
from raster import Canvas, hexc, rot, slab
from stage import *
from story import NAMES, big, dark, disc, half, near, place, riva  # noqa: F401
from scene import noise, ramp

MATS = chart.MATS | dusk.SOFT | {
    'skin': ([hexc(c) for c in ('6c3c3c', 'b06c54', 'e0a078', 'f8d0a0')], .1), 'face': ([hexc(c) for c in ('b06c5c', 'e0a080', 'f8d0a8', 'ffe8c8')], .1), 'blush': ([hexc(c) for c in ('d87870', 'f09888', 'f8b0a0')], .1), 'hair': ([hexc(c) for c in ('5c5474', '9490ac', 'ccc8d8', 'ffffff')], .1),
    'navy': ([hexc(c) for c in ('141c40', '243468', '38548c', '6084b4', 'a0c4dc')], .15), 'hush': ([hexc(c) for c in ('2c2048', '443064', '644884', '8868a4', 'b094c4')], .1),
    'fuzz': ([hexc(c) for c in ('4c3c64', '74608c', 'a08cb0', 'ccb8d0', 'f0e4ec')], .1), 'jar': ([hexc(c) for c in ('6c5c30', 'c8a050', 'ffe08c', 'ffffd8')], 'glow'), 'plank': ([hexc(c) for c in ('2c1c34', '4c3044', '74484c', '9c6c54', 'c89868')], .1)}
COOL = np.array([.96, .92, 1.])


def done(c, mats=MATS): return c.finish(mats, front=1)[0], c.ox, c.h - c.oy


def house(w, h, d, wall='dusk', top='pillow', yaw=-24, pot=True):
    """As in Millstead, but with a pillow for a roof."""
    c = Canvas(int(w * 4), int(h * 3) + 20, w * 2, 6, yaw=yaw, pitch=9); c.hull((0, h / 2, 0), slab(w, h / 2, d), wall)
    for x in (-w, 0, w): c.hull((x, h / 2, d), slab(.9, h / 2, .7), 'plum')
    if pot: c.hull((w * .4, h * 1.7, -d * .2), slab(2.6, h * .4, 2.6), 'brick'); c.hull((w * .4, h * 2.1, -d * .2), drum(1.6, 4, 10), 'iron')
    c.blob((0, h + w * .26, 0), (w * 1.34, w * .42, d * 1.5), top)
    for x in (-1, 1):
        for z in (-1, 1): c.blob((x * w * 1.12, h + w * .24, z * d * 1.16), w * .2, top, new=False)
    for z in (-1, 0, 1): c.tube([(-w * 1.1, h + w * .3, d * 1.36), (0, h + w * .2, d * 1.54), (w * 1.1, h + w * .3, d * 1.36)], [.6], 'rose', new=False) if z == 0 else None
    c.hull((-w * .5, h * .34, d), slab(w * .2, h * .34, .8, w * .1), 'plum'); c.hull((w * .5, h * .55, d), slab(w * .22, h * .17, .8), 'lamp'); c.hull((w * .5, h * .55, d + .6), slab(.5, h * .17, .6), 'plum', new=False)
    return done(c)


def hammock(wide=60, mat='rose', asleep=True):
    """Between two posts, with somebody in it."""
    w = wide + 20; q = wide / 2; c = Canvas(w, 62, w / 2, 5, yaw=0, pitch=14); at = lambda t, d=0.: np.array([(2 * t - 1) * (q - 5), 30 - 17 * (1 - (2 * t - 1) ** 2) + d, 0])
    for s in (-1, 1):
        c.tube([(s * q, 0, 0), (s * q, 38, 0)], [2, 1.5], 'plank'); c.blob((s * q, 39, 0), 2.4, 'brass')
        for z in (-3, 3): c.tube([(s * q, 36, 0), at((s + 1) / 2) + (0, 0, z)], [.5], 'pillow')
    if asleep: c.blob(at(.28, 9), 6.4, 'skin'); dusk.nightcap(c, at(.22, 13), rot('z', 36), 5.6, .8); c.tube([at(.4, 5), at(.62, 6), at(.82, 4)], [6, 6.4, 4], 'navy')
    for i in range(14): c.tube([at(i / 14), at((i + 1) / 14)], [5], mat if i // 2 % 2 == 0 else 'pillow', new=i % 2 == 0)
    if asleep: e = at(.33, 10) + (0, 0, 6.6); c.dot(e, 3, 1, hexc('3a2230'))
    return done(c)


def master(point=False, yaw=36):
    """The Harbour Master: her coat has the shape of the bell that she misses, and she listens for it with a horn."""
    c = Canvas(84, 100, 40, 6, yaw=yaw, pitch=8)
    for x in (-6, 6): c.blob((x, 3, 6), (4.6, 3, 7), 'bark')
    c.hull((0, 15, 0), drum(11, 20, 18, 15), 'navy'); c.hull((0, 5.4, 0), drum(1.6, 21, 18), 'brass'); c.blob((0, 28, 0), (14, 12, 13), 'navy', new=False); c.tube([(-9, 38, 4), (0, 36, 10), (9, 37, 4)], [2.6], 'rose')
    for y in (12, 19, 26, 32): c.blob((0, y, 19.4 - (y - 12) * .38), 1.5, 'brass')
    c.blob((0, 49, 0), (12, 11.4, 11.4), 'face'); c.blob((0, 46.4, 11.6), (2.6, 2.4, 2.4), 'face', new=False)
    for x in (-1, 1): c.blob((7 * x, 45, 8), (2.8, 2, 2), 'blush', new=False); c.tube([(11 * x, 53, 0), (14 * x, 44, 1), (13 * x, 33, 5)], [4.4, 3.6, 2.6], 'hair'); c.blob((13 * x, 31, 5.4), 2.2, 'rose'); c.dot((4.4 * x, 50, 11), 2, 4, hexc('241c2c')); c.dot((4.4 * x, 50, 11), 1, 1, hexc('ffffff'), dy=-1)
    c.dot((0, 42, 11), 4, 1, hexc('8c3444')); c.hull((0, 59, 0), drum(2.4, 12.4, 14), 'navy'); c.tube([(-8, 57.6, 8), (0, 56.8, 13.8), (8, 57.6, 8)], [1.6], 'bark'); c.blob((0, 60, 12.4), 2.3, 'brass'); dusk.nightcap(c, (0, 60, 0), rot('z', -4), 9.6, .7)
    # one hand holds the horn at her ear, the other greets or points up
    c.tube([(13, 34, 2), (20, 36, 5), (17, 47, 7)], [4.6, 3.6], 'navy'); c.blob((17, 48, 7), 3.4, 'skin'); c.tube([(12, 49, 4), (19, 50, 8), (26, 53, 12)], [1.4, 2.4, 6], 'brass'); c.blob((27, 53.4, 12.6), (3.4, 4.6, 4.6), 'lead' if 'lead' in MATS else 'plum')
    end = (-24, 58, 8) if point else (-24, 40, 12); c.tube([(-13, 34, 2), (-20, 33 if not point else 40, 6), end], [4.6, 3.6], 'navy'); c.blob(end, 3.8, 'skin'); c.tube([end, np.add(end, (-3, 7, 1) if point else (-5, 4, 2))], [1.7], 'skin', new=False)
    return done(c)


def bell(swing=0., size=1.):
    c = Canvas(120, 110, 60, 96, yaw=20, pitch=6); T = rot('z', swing); g = lambda *v: T @ (np.array(v, float) * size)
    c.tube([g(0, 0, 0), g(0, -8, 0)], [3 * size], 'iron'); c.hull(g(0, -22, 0), drum(14 * size, 17 * size, 20, 7 * size), 'brass', R=T); c.blob(g(0, -11, 0), 10.6 * size, 'brass', new=False)
    c.hull(g(0, -38, 0), drum(3 * size, 24 * size, 20, 5 * size), 'brass', R=T); c.hull(g(0, -30, 0), drum(1.2 * size, 19.6 * size, 20), 'copper', R=T); c.blob(g(2, -44, 0), 5 * size, 'iron'); return done(c)


def bubble(s, x, y, k=1., tail=-1):
    """A speech bubble with nothing in it. tail: the side where the sound would come from."""
    yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2 + 1, xx // 2 * 2 + 1; w, h = 38 * k, 24 * k
    def shape(g): t = (yy - y - h * .6) / (h * .95); return ((np.abs((xx - x) / (w + g)) ** 3 + np.abs((yy - y) / (h + g)) ** 3) < 1) | ((t > 0) & (t < 1 + g / h) & (np.abs(xx - x - tail * w * (.45 + .5 * t)) < (1 - t) * 8 * k + g))
    s.a[shape(4)] = hx('2c2044'); s.a[shape(0)] = hx('fff4e0'); s.a[shape(0) & (yy > y + h * .45)] = hx('dcc8dc')


def sky(rays_=.6, dy=0):
    """The evening behind everything, without its roofs in front."""
    s = Stage(); far = np.asarray(Image.open(f'{ASSETS}/dusk_far.png').convert('RGBA')).astype(np.float32) / 255; s.paint(np.kron(far, np.ones((2, 2, 1), np.float32)), -40, -30 + dy); s.layer('dusk_rays', -10, 340, add=True, alpha=rays_); return s


def quay(s, y0=276, water=226):
    """Water with the last light on it, and the planks of the harbour."""
    yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; k = np.clip((xx / 640 - .2) / .6, 0, 1)[..., None]
    sea = ramp((yy - water) / (y0 - water), [(0, 'c87c70'), (.5, '7c4c74'), (1, '3c2c5c')]) * (1 - k) + ramp((yy - water) / (y0 - water), [(0, '84a0bc'), (.5, '50609c'), (1, '30305c')]) * k
    wave = np.sin(yy * 1.9 + 3 * np.sin(xx / 23)) * np.sin(xx / 17 + yy / 5) > .55; m = (yy >= water) & (yy < y0); s.a[m] = sea[m]; s.a[m & wave] = np.clip(sea * 1.35 + .03, 0, 1)[m & wave]
    row = (yy - y0) / 26; n = noise(480, 640, 9, 2, 5); d = np.maximum(yy - y0, 0) + 60; u = (xx - 320) / d * 60; board = np.floor(u / 26); tone = np.random.default_rng(3).random(200)[(board.astype(int) + 100) % 200]
    v = np.clip(.34 + .3 * tone + .25 * (n - .5) - (np.abs(u / 26 - board - .5) > .47) * .3, 0, 1); planks = ramp(v, [(0, '241834'), (.4, '583850'), (.8, '8c5c60'), (1, 'b88070')]); m = yy >= y0; s.a[m] = planks[m]
    s.a[(yy >= y0 - 4) & (yy < y0 + 2)] = hx('d8a888'); s.a[(yy >= y0 + 2) & (yy < y0 + 8)] = hx('38243c')
    for x in range(18, 640, 86): s.a[y0 - 20:y0 + 6, x:x + 12] = hx('4c3048'); s.a[y0 - 20:y0 - 16, x - 2:x + 14] = hx('e0b090')
    s.a = np.clip(s.a, 0, 1).astype(np.float32); return s


def stand(s, thing, x, y, k=2, **kw): s.sprite(*thing, x, y, k, **kw)


def gate(s, x, y, k, swing):
    """The two posts and the roof the bell hangs from."""
    c = Canvas(150, 150, 75, 6, yaw=18, pitch=6)
    for q in (-34, 34): c.hull((q, 56, 0), slab(4, 56, 5), 'dusk'); c.hull((q, 4, 0), slab(6.4, 4, 7), 'plum')
    c.hull((0, 114, 0), slab(44, 3.4, 6.4), 'plum'); c.blob((0, 123, 0), (50, 9, 13), 'pillow')
    for q in (-1, 1): c.blob((q * 46, 121, 6), 4.4, 'pillow', new=False)
    stand(s, done(c), x, y, k, tint=COOL); img, ox, oy = bell(swing); s.sprite(img, ox, oy, x, y - 111 * k, k)


def tiny(s, x, y, flip=False): i, ox, oy = figure('hopper', 'idle'); s.sprite(half(i), ox // 2, oy // 2, x, y, 1 if flip else 1, flip)


def town_eventide():
    s = quay(sky(), 292, 236)
    for x, y, a in ((40, 292, house(22, 24, 13, 'dusk', 'pillow', 24)), (134, 284, house(17, 20, 11, 'plum', 'rose', 20)), (590, 292, house(24, 26, 14, 'dusk', 'pillow', -26)), (510, 284, house(16, 22, 10, 'plum', 'pillow', -20, False))): stand(s, a, x, y, tint=COOL)
    stand(s, hammock(60, 'rose'), 246, 296, tint=COOL); gate(s, 410, 300, 1, 13); s.a = s.a.astype(np.float32); bubble(s, 494, 176, .8)
    stand(s, master(), 318, 330, shadow=.35); tiny(s, 598, 322, True); s.glow(60, 250, 120, 90, 'ffb060', .2); dark(s, 344, 392, .13); return s


def evening():
    """The strip between the desert and the ice from above, and the ship on its way there."""
    s = sky(.8, 26); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; base = 226; d = np.clip((yy - base) / 150, 0, 1.4)
    n, f = noise(480, 640, 60, 4, 12), noise(480, 640, 10, 3, 13); u = (xx - 320) / (.30 + d) / 640 + (n - .5) * .5
    sand = ramp(np.clip(.5 + .34 * np.sin(yy / (1.6 + 5 * d) + 2.4 * np.sin(xx / 60 + d * 4)) + (f - .5) * .3, 0, 1), [(0, 'a04c3c'), (.5, 'd47844'), (1, 'f8b468')]); ice = ramp(np.clip(n * .8 + (f - .5) * .5 + .1, 0, 1), [(0, '7c9cc8'), (.5, 'a4c4e0'), (1, 'dcf0fc')]); land = ramp(np.clip(n + (f - .5) * .4, 0, 1), [(0, '3c3064'), (.5, '584a84'), (1, '7864a0')])
    ice[(np.abs(noise(480, 640, 26, 2, 19) - .5) < .012)] = hx('6484b8')
    mix = np.where((u < -.34)[..., None], sand, np.where((u > .34)[..., None], ice, land)); m = yy > base - 6 + 5 * np.sin(xx / 70); s.a[m] = mix[m]; rim = (np.abs(np.abs(u) - .34) < .02) & m; s.a[rim] = hx('2c2450')
    haze = np.clip(1 - (yy - base) / 40, 0, 1)[..., None] * .5 * m[..., None]; s.a = s.a * (1 - haze) + (hx('d07c60') * np.clip(1 - xx / 420, 0, 1)[..., None] + hx('8098bc') * np.clip((xx - 220) / 420, 0, 1)[..., None]) * haze
    r = np.random.default_rng(9); spots = sorted((base + 8 + r.uniform(0, 1) ** 1.5 * 126, r.uniform(-.27, .27)) for _ in range(120))
    for y, q in spots:                                                                          # the towns below: a pillow on every house
        t = (y - base) / 150; x = int(320 + q * (.30 + t) * 640) // 2 * 2; y = int(y) // 2 * 2; h = 2 + int(5 * t) * 2; s.a[y - h:y, x:x + h + 4] = hx('2c2050'); s.a[y - h - 2 - h // 4 * 2:y - h, x - 2:x + h + 6] = hx(('d8c8e0', 'c890a8', 'a088c0')[int(r.integers(3))])
        if r.random() < .7: s.a[y - h:y - h + 2, x + 2:x + 4] = hx('ffd080')
    s.a = s.a.astype(np.float32); c = ship.ship(ship.ORDER, legs=False, turn=-4); s.glow(176, 116, 260, 130, '54b8f4', .5); stand(s, (ship.finish(c), 150, 162), 340, 206, 1); dark(s, 340, 394, .12); return s


def breakfast():
    """The kitchen of the ship. For the first time there are two bowls on the table."""
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 4 * 4, xx // 4 * 4; s.a[:] = ramp(yy / 380, [(0, '3c3c5c'), (.5, '5c5c80'), (1, '44405c')]); n = noise(480, 640, 90, 3, 5)[..., None]; s.a *= .86 + .28 * n
    for x in range(-20, 660, 132): s.a[:330, max(x, 0):x + 4] *= .7; s.a[:330, max(x + 4, 0):x + 8] *= 1.14
    for y in (48, 300): s.a[y:y + 4] *= .72; s.a[y + 4:y + 8] *= 1.12
    for x in range(-8, 660, 132):
        for y in (64, 284): s.a[y:y + 8, max(x + 20, 0):x + 28] = hx('a8a0b8')
    back = sky(.8, 0).a; back = np.kron(back[0:480:2, 0:640:2], np.ones((2, 2, 1)))                    # a round window with the evening in it
    for r, col in ((86, '2c2844'), (80, 'a09cb4'), (70, '3c3858')): disc(s, 320, 158, r, col)
    m = np.hypot(xx + 2 - 320, yy + 2 - 158) < 64; s.a[m] = back[m]; s.a[m & (np.abs(xx + yy - 420) < 10)] *= 1.2
    m = yy > 330; s.a[m] = (ramp((yy - 330) / 60, [(0, '6c4c50'), (1, '241a30')]))[m]; s.a = s.a.astype(np.float32); s.glow(560, 120, 320, 260, 'ffb060', .28)
    for x, h in ((486, 34), (524, 48), (562, 30)): s.a[60:60 + h, x:x + 4] = hx('2c2438'); s.a[60 + h:60 + h + 22, x - 14:x + 18] = hx('c87848'); s.a[60 + h:60 + h + 4, x - 14:x + 18] = hx('f0b070')       # pans
    c = Canvas(60, 44, 30, 4, yaw=0, pitch=8); c.hull((0, 21, 0), slab(26, 1.8, 10), 'plank'); c.hull((-20, 9, 0), slab(2, 10, 7), 'bark'); c.hull((20, 9, 0), slab(2, 10, 7), 'bark')
    for x in (-13, 14): c.blob((x, 26, 2), (5.6, 3.2, 5.2), 'enamel'); c.hull((x, 28.2, 2), drum(1.2, 5, 14), 'enamel', new=False); c.hull((x, 29.6, 2), drum(.3, 4.2, 14), 'copper')
    big(s, done(c), 322, 392, 4); _, _, _, _, img, ox, oy = __import__('scene_roof').chair((0, 1.05)); big(s, (img, ox, oy), 522, 388, 4, True); big(s, riva('bowl'), 516, 388, 4, True)
    for x in (270, 378):                                                                         # steam
        for j in range(9): u = 214 + j * 9; q = x + int(4 * np.sin(j * 1.1 + x)) // 4 * 4; s.a[u // 4 * 4:u // 4 * 4 + 8, q:q + 4] = s.a[u // 4 * 4:u // 4 * 4 + 8, q:q + 4] * .5 + .45
    dark(s, 344, 392, .1); return s


def soften(s, blur, y=0):
    a = np.stack([gf(s.a[..., i], blur) for i in range(3)], -1); s.a = (np.round(a * 26) / 26).astype(np.float32); return s


def harbour():
    """She greets a regular guest, who would rather be a post."""
    s = soften(quay(sky(), 300, 236), 3); big(s, master(), 190, 392, 4, True); big(s, riva('away'), 566, 380, 4, tint=np.array([.86, .84, .94])); c = Canvas(40, 110, 20, 6, yaw=20, pitch=6); c.hull((0, 52, 0), slab(6, 52, 6), 'dusk'); c.hull((0, 3, 0), slab(9, 4, 9), 'plum'); c.hull((0, 78, 0), slab(7.4, 2, 7.4), 'brass'); big(s, done(c), 492, 396, 4); dark(s, 348, 394, .12); return s


def bell_():
    """It swings with all its weight, and there is only an empty bubble."""
    s = soften(quay(sky(), 330, 236), 3); img, ox, oy = bell(17); c = Canvas(170, 30, 85, 8, yaw=6, pitch=6); c.hull((0, 8, 0), slab(80, 5, 7), 'plum'); stand(s, done(c), 320, 30, 4, tint=COOL); s.sprite(img, ox, oy, 344, 24, 4); bubble(s, 520, 130, 2, -1); big(s, master(True), 96, 420, 4, True); dark(s, 348, 394, .12); return s


def hush():
    """Something huge and soft, seen from behind. Who it is stays open."""
    c = Canvas(170, 160, 86, 8, yaw=0, pitch=6)
    c.blob((0, 40, -8), (30, 40, 24), 'fuzz')
    for x in (-1, 1):                                                                           # wings like a cape, with eyes that are shut
        c.blob((x * 30, 34, 6), (30, 36, 6), 'hush', R=rot('z', x * 16)); c.blob((x * 19, 60, 9), (24, 27, 6), 'hush', R=rot('z', x * -22)); c.blob((x * 27, 50, 14), (11, 11, 2.4), 'fuzz'); c.tube([(x * 27 + 7 * np.cos(t), 50 - 5 * np.sin(t), 17) for t in np.linspace(.3, 2.8, 7)], [1], 'hush')
        for k in range(5): c.blob((x * (12 + 9 * k), 6 + 1.6 * k * k * .7, 11), 4.6, 'fuzz', new=False)
        c.tube([(x * 7, 114, 0), (x * 20, 130, 2), (x * 36, 136, 2)], [1.3], 'fuzz')
        for k in np.linspace(.15, 1, 8): p = np.array([x * (7 + 29 * k), 114 + 16 * min(k * 1.7, 1) + 6 * k, 1]); c.tube([p, p + (x * 5, -8 + 4 * k, 0)], [1.1], 'fuzz', new=False)
    c.blob((0, 96, 0), (22, 20, 20), 'fuzz')
    for i in range(15): a = i * .42; c.blob((25 * np.cos(a), 78 + 3 * np.sin(i * 2.3), 20 * np.sin(a)), 8.4, 'pillow', new=False)
    c.tube([(-26, 66, -6), (-46, 54, 0), (-60, 50, 4)], [7, 6, 5], 'fuzz'); dusk.nightcap(c, (0, 109, 0), rot('z', 4), 16, .8, 'cap', 1.4); return done(c)


def madame():
    """She leans on whatever is there. A pillow with feelers, and nobody was ever as polite."""
    c = Canvas(190, 176, 92, 8, yaw=-20, pitch=6); T = rot('z', 9); at = lambda x, y, z=0: T @ np.array([x, y, z], float)
    for x in (-1, 1): c.blob(at(x * 34, 44, -8), (27, 40, 7), 'hush', R=T @ rot('z', x * 14)); c.blob(at(x * 25, 72, -6), (24, 26, 7), 'hush', R=T @ rot('z', x * -20), new=False); c.blob(at(x * 41, 52, 0), (9, 10, 2), 'fuzz', R=T)
    c.blob(at(0, 38), (33, 36, 25), 'pillow', R=T)                                              # soft, with a corner at every end
    for x in (-1, 1): c.blob(at(x * 27, 9, 6), (9, 8, 8), 'pillow', R=T, new=False); c.blob(at(x * 27, 66, 4), (8, 7, 7), 'pillow', R=T, new=False)
    c.tube([at(-29, 12, 14), at(-10, 8, 25), at(12, 8, 25), at(29, 12, 14)], [1.4], 'rose'); c.tube([at(0, 14, 25.4), at(0, 38, 26), at(0, 58, 21)], [.9], 'rose')
    for y in (22, 36, 50): c.blob(at(0, y, 26 - abs(y - 34) * .12), 2.4, 'rose')
    for i in range(13): a = np.pi * i / 12; c.blob(at(24 * np.cos(a), 71 + 2 * np.sin(i * 2.3), 18 * np.sin(a)), 8, 'fuzz', new=False)
    F = T @ rot('z', 8); hd = at(2, 92, 3); h = lambda x, y, z: hd + F @ np.array([x, y, z], float); c.blob(hd, (22, 19, 18), 'fuzz', R=F); c.blob(h(0, -2, 7), (17, 14, 13), 'face', R=F)
    for x in (-1, 1):
        c.tube([h(8 * x, 15, 2), h(19 * x, 31, 4), h(35 * x, 36, 4)], [1.4], 'hush')
        for k in np.linspace(.12, 1, 10): p = h(x * (8 + 27 * k), 15 + 18 * min(k * 1.7, 1) + 4 * k, 4); c.tube([p, p + F @ np.array([x * 5, -9 + 5 * k, 0])], [1.3], 'fuzz', new=False); c.tube([p, p + F @ np.array([x * 1, 7 - 3 * k, 0])], [1.1], 'fuzz', new=False)
        c.blob(h(10.4 * x, -6, 15.6), (3.6, 2.4, 2), 'blush', R=F, new=False); c.blob(h(6.6 * x, 1.6, 17.6), (4.4, 3.6, 2.4), 'pillow', R=F); c.dot(h(6.6 * x, .4, 20), 4, 3, hexc('3a2050')); c.dot(h(6.6 * x, 3.4, 20), 9, 3, hexc('a08cb0')); c.dot(h(6.6 * x, 1.6, 20), 9, 1, hexc('4c3c64'))
    c.blob(h(0, -3.4, 20), (2, 1.6, 1.4), 'blush', R=F)
    for x, y in ((-2, 0), (-1, 1), (0, 1), (1, 1), (2, 0)): c.dot(h(0, -8.6, 19.4), 1, 1, hexc('8c3450'), dx=x, dy=y)
    c.tube([at(-26, 56, 8), at(-44, 48, 20), at(-52, 60, 26)], [8, 6.4, 5], 'fuzz'); c.tube([at(27, 58, 8), at(44, 62, 10), at(56, 74, 8)], [8, 6.4, 5], 'fuzz'); return done(c)


def jar(k=1., full=True):
    c = Canvas(40, 46, 20, 5, yaw=20, pitch=10); c.hull((0, 13, 0), drum(12, 10, 14), 'jar' if full else 'ice'); c.hull((0, 27, 0), drum(2.4, 8, 14), 'plum'); c.hull((0, 10, 10), slab(5, 3.4, .5), 'pillow'); return done(c)


def tucked():
    """He sleeps at last. Somebody pulls up his blanket and takes his snoring along."""
    s = soften(place('dusk', rays=.5), 2); s.a *= np.array([.74, .70, .90], np.float32); F = nightmayor.frames(); img = nightmayor.draw(F['down'][-1])[0]; s.glow(470, 200, 300, 260, 'ffd070', .25)
    stand(s, (img, nightmayor.W - nightmayor.OX, nightmayor.H - nightmayor.OY), 230, 330, 3); big(s, hush(), 486, 350, 2); stand(s, jar(), 372, 262, 2); s.glow(372, 232, 150, 130, 'ffe08c', .5); bubble(s, 372, 236, .26, -1)
    c = Canvas(110, 30, 55, 5, yaw=0, pitch=12)                                                    # the blanket
    for i in range(12): c.tube([(-46 + 8 * i, 1, 0), (-45 + 8 * i, 9 + 4 * np.sin(i / 2.2), 0), (-44 + 8 * i, 2, -8)], [5.4], 'rose' if i % 2 else 'pillow', new=True)
    stand(s, done(c), 246, 344, 3); dark(s, 346, 394, .12); return s


def tau(pose, draw=hero.draw_dusk): return draw(pose)[0], hero.OX, hero.H - hero.OY


def coat():
    """The wind comes over from the ice, and she has a coat that was always too long for her."""
    s = quay(sky(.4), 300, 236); r = np.random.default_rng(8)
    for _ in range(46):                                                                         # the wind
        x, y, w = int(r.uniform(0, 640)) // 4 * 4, int(r.uniform(20, 380)) // 4 * 4, int(r.uniform(20, 90)); s.a[y:y + 4 if r.random() < .3 else y + 2, x:x + w] = s.a[y:y + 4 if r.random() < .3 else y + 2, x:x + w][:1] * .55 + .42
    big(s, tau(hero.frames()['rest'][2] | dict(bare=True)), 232, 392, 4); big(s, riva('away'), 470, 392, 4); dark(s, 356, 398, .12); return s


def daybreak():
    """A dagger of glass on a cushion, between mirrors that show the cushion alone."""
    s = soften(place('fair', rays=.5), 2.4); s.a *= np.array([.6, .54, .76], np.float32); s.glow(320, 190, 420, 300, 'ffa860', .5)
    def cushion(k, full=True):
        c = Canvas(110, 70, 55, 14, yaw=0, pitch=16); c.blob((0, 8, 0), (40, 10, 18), 'hush')
        for x in (-1, 1):
            for z in (-1, 1): c.blob((x * 38, 9, z * 12), 5, 'hush', new=False); c.blob((x * 43, 9, z * 14), 3, 'brass')
        stand(s, done(c), 320 if full else k, 372 if full else 300, 4 if full else 1)
    for x in (92, 548):
        c = Canvas(90, 130, 45, 6, yaw=0, pitch=4); c.blob((0, 66, 0), (32, 54, 4), 'brass'); c.blob((0, 66, 3), (27, 48, 3), 'glassy'); stand(s, c.finish(MATS | {'glassy': ([hexc(q) for q in ('1c2050', '2c3c74', '4c6c9c', '88b0cc')], .8)}, front=1)[0:1] + (c.ox, c.h - c.oy), x, 380, 2); cushion(x, False)
    cushion(0); c = Canvas(120, 44, 40, 22, yaw=0, pitch=0); at = lambda x, y, z=0: np.array((x, y, z), float)
    c.tube([at(-26, 0), at(-8, 0)], [3.6, 3.2], 'plank'); c.blob(at(-29, 0), 5, 'brass'); c.tube([at(0, 14), at(-5, 8), at(-5, -8), at(0, -14)], [2, 3.4, 3.4, 2], 'brass')
    prof = [(-3, 6), (16, 10.5), (36, 9.6), (54, 6), (69, .8)]
    for side, mat in ((1, 'dawn'), (-1, 'glass')):
        c.new()
        for (x0, r0), (x1, r1) in zip(prof, prof[1:]): c.poly([at(x0, 0, 1), at(x1, 0, 1), at(x1, side * r1), at(x0, side * r0)], mat, normal=(.2, .4, .8), new=False)
    stand(s, (c.finish(MATS | hero.DAYBREAK, front=1)[0], c.ox, c.h - c.oy), 262, 300, 4); dark(s, 356, 398, .1); return s


def encore():
    """She has sung, at last, and hands out what is left of the evening."""
    s = soften(place('opera', rays=.6), 1.6); i, ox, oy = figure('diva', 'idle'); big(s, (i, ox, oy), 330, 446, 3); s.glow(320, 160, 420, 360, 'ffe0b0', .22); dark(s, 352, 396, .12); return s


def wheel():
    """The highest cabin of a big wheel that stands still, and two who have the whole evening for themselves."""
    s = sky(.9, 28); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2
    r = np.random.default_rng(21); lamps = [(r.uniform(0, 640), 322 + r.uniform(0, 1) ** 1.4 * 120, r.integers(4)) for _ in range(90)]       # the lamps of the fair, far below
    m = yy > 300 + 6 * np.sin(xx / 60) + 4 * np.sin(xx / 23); s.a[m] = ramp((yy - 300) / 130, [(0, '4c3468'), (1, '1c1638')])[m]
    for x in range(14, 640, 58):                                                                # and its tents
        w = 20 + x * 7 % 13; y = 322 + x * 5 % 47; t = (yy - y + w) / w; k = (t > 0) & (t < 1.5) & (np.abs(xx - x) < np.minimum(t, 1) * w); c = hx(('a0487c', '38688c', '8c6c50')[x // 58 % 3]); s.a[k] = np.where(((xx - x) // 8 % 2 == 0)[..., None], c, c * .62)[k]
    for x, y, q in lamps: s.a[int(y) // 2 * 2:int(y) // 2 * 2 + 4, int(x) // 2 * 2:int(x) // 2 * 2 + 4] = hx(('ffd080', 'ff90b8', '88e0f8', 'fff0c0')[q])
    d = np.hypot(xx - 322, yy - 860); ang = np.arctan2(yy - 860, xx - 322)                        # the rim they hang from
    for q, w in ((790, 7), (742, 4)): s.a[np.abs(d - q) < w + 3] = hx('1c1638'); s.a[np.abs(d - q) < w] = hx('6c5498'); s.a[np.abs(d - q - w * .5) < w * .3] = hx('b894c8')
    for i in range(-5, 6):
        t = -np.pi / 2 + i * .085; x, y = 322 + 766 * np.cos(t), 860 + 766 * np.sin(t); g = np.hypot(xx - x, yy - y); s.a[g < 9] = hx('1c1638'); s.a[g < 6] = hx(('ffd080', 'ff90b8', '88e0f8')[i % 3]); s.glow(x, y, 60, 60, ('ffd080', 'ff90b8', '88e0f8')[i % 3], .3)
    s.a = np.clip(s.a, 0, 1).astype(np.float32); s.glow(150, 230, 460, 260, 'ff9860', .22)
    back = Canvas(180, 130, 90, 6, yaw=0, pitch=8)                                              # the back of the cabin and its roof
    for x in (-66, 66): back.tube([(x, 10, 0), (x, 92, 0)], [2.6], 'brass')
    back.tube([(0, 124, 0), (0, 96, 0)], [3], 'iron'); back.blob((0, 96, 0), (76, 13, 22), 'rose')
    for x in range(-60, 61, 24): back.blob((x, 89, 17), (12, 5, 6), 'pillow' if x // 24 % 2 else 'rose', new=x == -60)
    back.hull((0, 18, -14), slab(66, 18, 2), 'plum')
    stand(s, done(back), 322, 392, 3); i, w, h = hero.draw_dusk(hero.stills()['sit'])[0], hero.OX, hero.H - hero.OY
    big(s, (i, w, h), 212, 372, 3); big(s, riva('floss'), 436, 372, 3, True)
    front = Canvas(180, 70, 90, 6, yaw=0, pitch=8); front.hull((0, 11, 16), slab(72, 12, 3, 5), 'rose'); front.hull((0, 24, 16), slab(74, 2.4, 4, 1), 'brass')
    for x in range(-54, 55, 27): front.blob((x, 11, 19.4), (4, 4, 1.2), 'brass')
    stand(s, done(front), 322, 396, 3); dark(s, 372, 404, .16); return s


def steps():
    """She leans on a lamp of the fair and holds out a jar that is still empty."""
    s = soften(place('fair', rays=.4), 2.4); s.a *= np.array([.66, .62, .82], np.float32); c = Canvas(40, 150, 20, 6, yaw=20, pitch=6); c.hull((0, 4, 0), drum(4, 9, 14), 'plum'); c.tube([(0, 4, 0), (0, 126, 0)], [3], 'brass'); c.blob((0, 134, 0), 9, 'lamp'); c.hull((0, 143, 0), drum(1.4, 8, 14), 'plum')
    stand(s, done(c), 452, 372, 3); s.glow(452, 14, 420, 420, 'ffd090', .4); big(s, madame(), 316, 408, 3); stand(s, jar(1., False), 160, 258, 3); dark(s, 344, 394, .12); return s


def costume():
    """The two bunks of the ship. In one hangs what somebody wore for Case 212, and it was sewn by hand."""
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; n = noise(480, 640, 60, 3, 9); s.a[:] = ramp(np.clip(.62 - yy / 900 + .16 * (n - .5) - .3 * np.abs(xx / 640 - .42), 0, 1), [(0, '141230'), (.5, '34386c'), (1, '6c7cac')])
    for x in range(-30, 640, 134): s.a[:, max(x, 0):max(x + 3, 0)] = hx('1c1c44'); s.a[:, max(x + 3, 0):max(x + 5, 0)] *= 1.25
    for x in range(-14, 640, 134):
        for y in (30, 170, 310): m = np.hypot(xx - x, yy - y) < 5; s.a[m] = hx('8494bc')
    d = np.hypot(xx - 540, yy - 120); s.a[d < 66] = hx('c89850'); sk = ramp((yy - 60) / 120, [(0, '3c2c6c'), (.6, 'b06088'), (1, 'f8b070')]); s.a[d < 54] = sk[d < 54]; s.a[(np.hypot(xx - 560, yy - 100) < 12)] = hx('fff0c0')
    c = Canvas(200, 170, 100, 6, yaw=-24, pitch=10)                    # two bunks, and both of them are made
    for x in (-84, 84):
        for z in (-26, 26): c.hull((x, 74, z), slab(4, 74, 4, 1), 'plank')
    for y, m in ((22, 'rose'), (92, 'navy')): c.hull((0, y, 0), slab(84, 4, 27, 1), 'plank'); c.hull((0, y + 8, 0), slab(80, 5, 25, 3), 'pillow'); c.hull((14, y + 12, 1), slab(66, 5, 26, 3), m); c.blob((-60, y + 17, 0), (16, 7, 18), 'pillow'); c.hull((-46, y + 14, 1), slab(6, 5, 26.4, 3), 'pillow')
    stand(s, done(c), 214, 412, 2, shadow=.4)
    c = Canvas(110, 150, 55, 6, yaw=16, pitch=6); at = lambda *v: np.array(v, float)      # a coat with nobody in it
    c.tube([at(0, 144, 0), at(3, 141, 0), at(3, 136, 0), at(0, 132, 0)], [1.3], 'iron'); c.tube([at(-26, 118, 0), at(0, 131, 0), at(26, 118, 0)], [2.2], 'plank')
    c.hull((0, 74, 0), drum(12, 27, 16, 23), 'hush'); c.hull((0, 98, 0), slab(20, 22, 10, 7), 'hush', new=False)
    for i in range(9): a = (i - 4) * .36; c.tube([at(17 * np.sin(a), 84, 11 * np.cos(a)), at(27 * np.sin(a), 46 + 3 * (i % 2), 17 * np.cos(a))], [5, 7], 'hush' if i % 2 else 'rose')
    for x in (-1, 1): c.tube([at(20 * x, 114, 0), at(33 * x, 92, 3), at(34 * x, 66, 6)], [8, 7.4, 8.6], 'hush'); c.tube([at(34 * x, 67, 6), at(34 * x, 60, 6)], [9.4], 'pillow'); c.blob(at(34 * x, 53, 6), (5, 7, 4), 'pillow')
    for y in (84, 94, 104, 114): c.blob(at(0, y, 11), 2.6, 'brass')
    for i in range(11): a = i * np.pi / 10; c.blob(at(19 * np.cos(a), 119, 13 * np.sin(a)), (6, 4, 6), 'pillow', new=i % 2 == 0)
    stand(s, done(c), 494, 470, 3, shadow=.4); s.glow(494, 210, 380, 420, 'ffd090', .28)
    s.a[290:338, 556:618] = hx('3a2a4c'); s.a[293:335, 559:615] = hx('f8f0dc'); s.text('212', 587, 304, '3a2a4c', 2, None, True); s.a[268:292, 586:589] = hx('f8f0dc'); dark(s, 344, 394, .12); return s


def jars():
    """Behind the stage: everything that has gone quiet, in jars, with a label on each. In one of them somebody hops."""
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; n = noise(480, 640, 40, 3, 19); s.a[:] = ramp(np.clip(.5 + .3 * (n - .5) - .5 * np.abs(xx / 640 - .5), 0, 1), [(0, '120a24'), (.6, '34204c'), (1, '54386c')])
    r = np.random.default_rng(12); kinds = [('jar', 'ffd070'), ('mint', '70e8c8'), ('berry', 'ff90d0'), ('blue', '80b8ff')]
    mats = MATS | {'mint': ([hexc(c) for c in ('1c6058', '40b098', '8cf0d4', 'e0fff4')], 'glow'), 'berry': ([hexc(c) for c in ('742860', 'd05ca0', 'ffa0d8', 'ffe4f8')], 'glow'), 'blue': ([hexc(c) for c in ('28407c', '5080d0', '98c4ff', 'e8f4ff')], 'glow')}
    def glass(m, w, h):
        c = Canvas(60, 74, 30, 5, yaw=20, pitch=10); c.hull((0, h / 2, 0), drum(h / 2, w, 14, w), m); c.hull((0, h + 2, 0), drum(2.6, w * .84, 14), 'plum'); c.hull((0, h * .42, w - .6), slab(w * .5, h * .16, .5), 'pillow'); return done(c, mats)
    for q, y in enumerate((112, 226, 344)):
        x = 30 + 12 * q
        while x < 630:
            w, h = r.uniform(9, 13), r.uniform(20, 33); m, g = kinds[int(r.integers(4))]
            if not (q == 1 and 236 < x < 404): stand(s, glass(m, w, h), x, y, 2, tint=np.array([.74, .70, .80])); s.glow(x, y - h, 90, 90, g, .13)
            x += w * 4 + r.uniform(8, 22)
        s.a[y:y + 14] = hx('6c4454'); s.a[y:y + 3] = hx('b8846c'); s.a[y + 14:y + 26] *= .55
    s.glow(320, 176, 330, 260, 'ffe8a0', .55); c = Canvas(60, 74, 30, 5, yaw=20, pitch=10); c.hull((0, 2, 0), drum(2, 19, 16), 'ice'); c.hull((0, 45, 0), drum(3, 16, 16), 'plum'); stand(s, done(c), 320, 226, 2.0 and 2)
    m = (np.abs(xx - 320) < 38) & (yy > 138) & (yy < 222); s.a[m] = s.a[m] * .5 + hx('c8f0e8') * .34; tiny(s, 316, 208); m = m & ((np.abs(xx - 288) < 4) | (np.abs(xx - 350) < 2)); s.a[m] = np.clip(s.a[m] + .35, 0, 1); bubble(s, 338, 158, .30, -1)
    dark(s, 348, 396, .12); return s


ALL = ('evening', 'breakfast', 'harbour', 'bell', 'coat', 'tucked', 'wheel', 'daybreak', 'steps', 'encore', 'costume', 'jars')
