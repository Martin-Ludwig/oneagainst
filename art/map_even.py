"""The map of Evenfield, painted by art/map.py: one straight hedge from below to above, and whatever stands on its left stands on its right as well.

paint(open_way, over=False): afterwards somebody has disagreed. Before that a grey veil lies over houses and meadows, and only the way, the
places and the ship stay clear. veil() is meant for later maps too: it takes any painted map."""
import numpy as np
import agreeable, map as green, nextdoor, ship
from map import LAND, MATS, W, Map, canvas, curve, done, drum, house, rgb, tree
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'e wall': (R('7c6c84', 'b8a4a4', 'e4d4bc', 'fcf4dc', 'ffffff'), .1), 'e slate': (R('2c3458', '4c5880', '7484a8', 'a4b4cc', 'd8e4ec'), .1), 'e mint': (R('1c4c50', '34847c', '6cbca8', 'a8e4c8', 'e4fff0'), .1), 'e lilac': (R('3c2c68', '6c5498', '9c84c8', 'c8b4e4', 'f0e8ff'), .1),
         'e gold': (R('6c4424', 'ac7828', 'e4b03c', 'fcdc7c', 'fff8d0'), .3), 'e box': (R('14403c', '28685c', '44946c', '7cc07c', 'b8e4a0'), .1), 'e soil': (R('3c2838', '644440', '8c6450', 'b48c68'), .1), 'e wood': (R('3c2838', '6c4840', 'a07458', 'd0a87c'), .1)}
PLACES = dict(ship=(30, 162), plot=(160, 160), street=(92, 108), hall=(160, 60), gate=(228, 108))
WAY = ['ship', 'plot', 'street', 'hall', 'gate']
BEND = {('ship', 'plot'): [(92, 174)], ('plot', 'street'): [(112, 140)], ('street', 'hall'): [(112, 74)], ('hall', 'gate'): [(208, 74)]}
WHO = dict(fence=(216, 160))                                                   # where the two neighbours stand


def pair(make, *at): return [(q, y, make(s), k) for x, y, k in at for s, q in ((1, x), (-1, W - x))]


def gates():
    """The garden: a fence, two gates beside each other, and one row of turnips that crosses the line."""
    c = canvas(64, 44, 0)
    for s, m in ((-1, 'e mint'), (1, 'e wall')):
        [c.hull((s * x, 2.6, -6), slab(.9, 2.8, .6), m) for x in range(16, 27, 3)]; c.hull((s * 21, 3, -6), slab(6, .5, .4), m)
        for x in (3, 13): c.tube([(s * x, 0, -4), (s * x, 10, -4)], [1], m)
        c.tube([(s * (8 + 5 * np.cos(a)), 10 + 5 * np.sin(a), -4) for a in np.linspace(0, np.pi, 11)], [1.6], 'e box'); [c.hull((s * x, 3, -4), slab(.8, 3, .4), m) for x in (6, 8, 10)]; c.blob((s * 8, 15.4, -3), 1, 'e gold')
    for x in range(-22, 23, 6): c.hull((x, .8, 5), slab(2.6, .9, 2.4), 'e soil'); c.blob((x, 2.6, 5), (1.7, 1.6, 1.7), 'e lilac' if x % 4 else 'e wall'); c.blob((x, 5, 5), (1.5, 1.9, 1.5), 'e box')
    return done(c)


def hall():
    """The parliament: five columns, a dome, and on top of it a bell that has not had to ring for a year."""
    c = canvas(62, 58, 0); c.hull((0, 1.2, 1), slab(23, 1.2, 9), 'stone'); c.hull((0, 8, -1), slab(20, 7, 6.4), 'e wall'); [c.hull((x, 8, 6.4), drum(6.2, 1.5, 10), 'e wall') for x in (-16, -8, 8, 16)]; c.hull((0, 7, 6), slab(3.4, 5, .8), 'e lilac'); c.hull((0, 15.4, 1), slab(22, 1.2, 8.4), 'e gold')
    c.poly([(-21, 16.6, 7), (21, 16.6, 7), (0, 23, 5)], 'e wall', normal=(0, .3, 1)); c.blob((0, 18.6, 7), 1.5, 'e gold'); c.hull((0, 20, -2), drum(3, 9, 18), 'e wall'); c.blob((0, 23, -2), (9, 7, 9), 'e slate'); [c.tube([(0, 31, -2), (0, 35, -2)], [.7], 'e gold')]; c.blob((0, 32, -2), 2.4, 'e gold'); return done(c)


def second():
    """The other gate, right in the hedge. Nobody has gone through it for a year either."""
    c = canvas(44, 42, 0)
    for s, m in ((-1, 'e mint'), (1, 'e wall')): c.hull((s * 10, 7, 0), slab(2, 7.4, 2), m); c.hull((s * 10, 15, 0), slab(2.8, .9, 2.8), 'e gold'); c.hull((s * 16, 4, -1), slab(4.4, 4.4, 2.4, 1), 'e box'); [c.hull((s * x, 5.4, 0), slab(.9, 5.4, .5), m) for x in (2, 4.4, 6.8)]; c.tube([(s * 1, 9, .6), (s * 8, 3, .6)], [.7], m)
    c.tube([(10 * np.cos(a), 16 + 8 * np.sin(a), 0) for a in np.linspace(0, np.pi, 15)], [2.2], 'e box'); [c.blob((10 * np.cos(a), 16.6 + 8 * np.sin(a), 2), 1.1, ('e lilac', 'e wall', 'e gold')[i % 3]) for i, a in enumerate(np.linspace(.3, 2.84, 7))]; return done(c)


def cottage(s): return house('e wall', 'e slate', 30 * s, 5.4)
def bakery(s): c = canvas(30, 32, 26 * s); c.hull((0, 4, 0), slab(6.4, 4, 4.4), 'e wall'); green.roof(c, 0, 8, 0, 7.6, 5.6, 5, 'e slate'); c.tube([(-4, 10, 0), (-4, 15.4, 0)], [1.3], 'e wood'); [c.hull((x, 6, 5.4), slab(1.2, .8, 1.6), ('e gold', 'e wall')[i % 2]) for i, x in enumerate((-4.8, -2.4, 0, 2.4, 4.8))]; c.hull((3, 2.6, 4.6), slab(1.4, 2.4, .4), 'e mint'); c.hull((-2.4, 3, 4.6), slab(2, 1.4, .4), 'lamp'); return done(c)


def fountain(s): c = canvas(22, 22, 0); c.hull((0, 1.6, 0), drum(1.6, 7, 18), 'stone'); c.hull((0, 3, 0), drum(.4, 5.8, 18), 'e mint'); c.tube([(0, 3, 0), (0, 8, 0)], [1.2], 'stone'); c.hull((0, 8, 0), drum(.7, 3, 14), 'stone'); [c.tube([(0, 9.4, 0), (2 * k, 11, 1), (4.4 * k, 4, 2)], [.7, .5], 'e wall') for k in (-1, 1)]; return done(c)


def round_tree(s): return tree(3, 'e box', .8)
def bench(s): c = canvas(16, 12, 20 * s); c.hull((0, 2.6, 0), slab(4.6, .6, 1.6), 'e wood'); c.hull((0, 5, -1.6), slab(4.6, 1.2, .4), 'e wood'); [c.hull((x, 1, 0), slab(.5, 1.2, 1.4), 'e slate') for x in (-3.4, 3.4)]; return done(c)


def shrunk(im, ox, foot, k):
    img = green.Image.fromarray(im).resize((im.shape[1] // k, im.shape[0] // k), green.Image.BOX); a = np.array(img); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[e, :3] = (a[e, :3] * .5).astype(np.uint8); return a, ox // k, foot // k


def neighbour(k):
    """One is wide and one is tall, as in the ring, only small."""
    im, ox, oy = nextdoor.draw('one' if k < 0 else 'other'); im, ox = (im, ox) if k < 0 else (im[:, ::-1], im.shape[1] - ox); return shrunk(im, ox, oy, 3)


AXLE = (160, 17)                                                               # above the dome


def vane(turn):
    """An arrow on the dome. It has two points, so it is right whichever way the wind goes."""
    c = Canvas(28, 28, 14, 14, yaw=0, pitch=26); T = rot('y', turn); g = lambda *v: T @ np.array(v, float); c.tube([g(-8, 0, 0), g(8, 0, 0)], [1], 'e gold')
    for k in (-1, 1): c.poly([g(11 * k, 0, 0), g(6 * k, 3, 0), g(6 * k, -3, 0)], 'e gold', normal=T @ np.array([0, .3, 1.]))
    c.blob((0, 0, 0), 2, 'e gold'); return c.finish(MATS, front=1)[0]


FINDS = dict(yours=("..............", ".oooooooooooo.", ".oWWWWWWWWWWo.", ".oWkkWkkWkkWo.", ".oWWWWWWWWWWo.", ".oooooooooooo.", "...oo....oo...", "...oo....oo...", "...oo....oo..."),
             curtain=("..oooooooooo..", "..oYYYooYYYo..", "..oWWYooYWWo..", "..oWWYooYWWo..", "..oWWWooWWWo..", "..oWWWooWWWo..", "..oooooooooo..", ".oooooooooooo."),
             laws=(".oooooooooooo.", ".oWWWWooWWWWo.", ".oWkkWooWkkWo.", ".oWWWWooWWWWo.", ".oWkkWooWkkWo.", ".oWWWWooWWWWo.", ".oooooooooooo.", "...oo....oo...", "...oo....oo..."))


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def veil(a, clear, k=1., seed=4):
    """A grey veil over a painted map. clear: 0 to 1, where nothing is veiled. The light and dark of every house stays, so one still knows what it is."""
    h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(float); g = a @ np.array([.34, .54, .12]); g = np.round((.30 + .54 * g) * 16) / 16; out = np.stack([g * .98, g * 1.0, g * 1.05], -1)
    m = noise(h, w, 80, 3, seed); band = np.clip((.5 + .5 * np.sin((yy + 9 * np.sin(xx / 47)) / 10.5)) * m * 1.7 - .34, 0, .38); band = np.round(band * 12) / 12; out = out * (1 - band[..., None]) + np.array(rgb('dce0e8')) / 255 * band[..., None]                            # it lies in long flat strips, like the mist of a morning
    t = (np.clip(1 - clear, 0, 1) * k)[..., None]; t = np.round(t * 6) / 6; return a * (1 - t) + out * t


def paint(open_way=True, over=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); u = np.abs(xx - 159.5); same = lambda q: np.where(xx < 160, q, q[:, ::-1])
    n, fine, broad = (same(noise(LAND, W, *q)) for q in ((60, 4, 61), (6, 2, 9), (90, 3, 13))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('5c9c68', '74b470', '94c878', 'b8dc8c'), 1.5 + 2.6 * (broad - .5) + 1.6 * (fine - .5) + .5 * (np.floor((yy + 5 * np.sin(u / 17)) / 9) % 2))              # mown in stripes, of course
    for x, y, a, b, pal, t in ((44, 70, 30, 13, ('c8a850', 'e4c868', 'f8e48c'), 3), (118, 118, 19, 9, ('8c78b8', 'ac98d4', 'd4c4f0'), 2.4), (52, 134, 25, 9, ('7c5448', '9c7058', 'bc9070'), 2.6), (118, 38, 15, 8, ('c8a850', 'e4c868', 'f8e48c'), 2.4)):        # fields, each twice
        d = np.maximum(np.abs(u - (160 - x)) / a, np.abs(yy - y - .1 * (u - 160 + x)) / b); m = d < 1; s.a[m] = pick(pal, 1 + .9 * np.sin((yy + .25 * u) / t * 1.6) + .8 * (fine - .5))[m]; m = (d >= 1) & (d < 1 + 1.6 / b); s.a[m] = rgb('3c7858') / 255
    top = yy < 30 + 5 * np.cos(u / 20); s.a[top] = pick(('7ca4a0', '94bcac', 'b4d4b8'), 1 + 1.6 * (broad - .5) + (fine - .5) + .06 * (30 - yy))[top]; m = np.abs(yy - 30 - 5 * np.cos(u / 20)) < .8; s.a[m] = rgb('c8e4c0') / 255
    path = way(); D = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0)
    hedge = (u < 4.4) & (yy > 14) & ~((np.abs(yy - 166) < 22) | (np.abs(yy - 56) < 24)); v = xx - 159.5; low = np.roll(hedge, 3, 0) & (yy > 14); s.a[(u < 6.2) & low] *= .62
    bump = u < 4.9 + .9 * np.sin(yy * 1.05); s.a[hedge & bump] = pick(('1c5044', '2c6c5c', '44946c', '6cb878', 'a0d890'), 2.4 + .27 * v + .45 * np.sin(yy * 1.05) + 1.5 * (fine - .5))[hedge & bump]; e = hedge & (u > 4) & bump; s.a[e] *= .72
    for i, y in enumerate(range(20, 196, 7)): x = 159 + (-2, 1, 2, -1)[i % 4]; m = hedge & (np.abs(xx - x) < 1) & (np.abs(yy - y) < 1); s.a[m] = rgb(('fcf4f4', 'd4c4f0', 'fce49c')[i % 3]) / 255
    square = np.hypot(u - 68, (yy - 108) * 1.5) < 27; s.a[square] = pick(('b0a0a8', 'ccbcb4', 'e4d8c4'), 1.4 + .9 * np.sin(np.floor(u / 4 + .5 * (np.floor(yy / 3) % 2)) * 5 + np.floor(yy / 3) * 9) + fine - .5)[square]
    for q, c in ((5.6, '4c6458'), (4.2, 'f8ecc8' if open_way else 'b8b0b8')): s.a[D < q] = rgb(c) / 255
    for x, y in path[4::6]: s.a[int(y), int(x):int(x) + 2] = rgb('d0b890' if open_way else '9c949c') / 255
    m = (np.abs(xx - 159.5) < .9) & (yy > 140) & (np.floor(yy / 3) % 2 < 1); s.a[m] = rgb('fff8e0') / 255
    T = [(160, 160, gates(), .3), (160, 58, hall(), .35), (228, 110, second(), .35)]
    T += pair(cottage, (28, 98, .4), (50, 92, .4), (72, 88, .4), (24, 118, .4), (126, 88, .4), (138, 128, .3)) + pair(bakery, (128, 108, .4)) + pair(fountain, (92, 122, .35)) + pair(bench, (74, 124, .3), (134, 178, .3), (132, 72, .3)) + pair(cottage, (20, 58, .4), (84, 52, .4), (60, 44, .4))
    T += pair(round_tree, *[(x, 34 + (x * 7) % 5, .3) for x in range(10, 130, 15)], (8, 82, .3), (8, 100, .3), (8, 134, .3), (76, 142, .3), (86, 148, .3), (112, 60, .3), (96, 70, .3)) + [(W - x, y, round_tree(1), .3) for x, y in ((14, 176), (28, 168), (50, 180), (74, 182), (96, 186))]
    T += [(31, 172, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3), (52, 150, shrunk(agreeable.finish(agreeable.agreeable(sign=False)), agreeable.OX, agreeable.H - agreeable.OY, 6), .3)]
    fx, fy = WHO['fence']; T += [(fx - 11, fy, neighbour(-1), .3), (fx + 11, fy, neighbour(1), .3)] if not over else [(fx - 16, fy + 2, neighbour(-1), .3), (fx - 1, fy + 2, neighbour(1), .3)]             # afterwards both stand on the same side
    def post(): c = canvas(22, 18, 0); [c.hull((x, 3.4, 0), slab(1, 3.6, .5), 'e mint' if x < 0 else 'e wall') for x in (-6, -2, 2, 6)]; c.hull((0, 3.4, -.6), slab(8, .6, .3), 'e wood'); return done(c)
    T += [(fx + (0 if not over else 15), fy + (4 if not over else -2), post(), .2)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    if over:                                                                                                  # smoke of many soups, and windows with somebody in them
        for i, (x, y) in enumerate(((28, 82), (72, 72), (128, 76), (208, 84), (248, 72), (292, 82), (84, 36), (260, 28))): t = (y - yy) / 20; m = (t > 0) & (t < 1) & (np.abs(xx - x - 5 * t - 2 * np.sin(t * 6 + i)) < 1 + 2.4 * t); s.a[m] = s.a[m] * .45 + .55
        for x, y in ((92, 108), (228, 108), (160, 150)): s.glow(x, y, 26, 'ffe0a0', .16)
        return s.a
    clear = np.clip((7.5 - D) / 2, 0, 1)
    for x, y, q in ((160, 154, 30), (92, 108, 17), (160, 46, 27), (228, 102, 20), (30, 162, 30), (56, 144, 22), (fx, fy - 4, 17)): clear = np.maximum(clear, np.clip(3.4 - 2.8 * np.hypot((xx - x), (yy - y) * 1.1) / q, 0, 1) * .8)
    return veil(s.a, clear)
