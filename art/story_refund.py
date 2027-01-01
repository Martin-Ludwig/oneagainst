"""The stills of the fifth act besides its key scenes (story_depot.py), painted by art/story.py. SPOILERS.

In the Depot nothing has colour but the end of the red cloth, until something goes home. On the ship and in Millstead
everything has the colours it always had. The kitchen is the one that all acts share."""
import numpy as np
import galley as galley_room
import hero, partner, raster, ship, story_depot as key, story_low
from clock import drum
from raster import Canvas, hexc, rot, slab
from scene import noise, ramp
from stage import *
from story import NIGHT, big, dark, disc, place, ring
from story_case import INK, chair, galley, part, sheet
from story_depot import MATS, bag, cloth, done, mist, patch, rect, sewn, shelf, small
from story_dusk import kitchen
from story_home import board, bowl_, her, pot, seat, steam, tau
from story_low import child, folk, grid, pool, soften, stand

GREY = np.array([.80, .84, .96], np.float32)
brush = lambda pose='rest', i=1: tau(pose, i, hero.draw_brush)
court = lambda pose='rest', i=1: her(pose, i)
two_moons = ((452, 84, 44, 'f4ecd0', 'd8c8a4'), (150, 70, 26, 'e8f0ff', 'b0c0e0'))


def moon(s, x, y, r, light, dim):
    s.glow(x, y, r * 7, r * 7, light, .4); disc(s, x, y, r, dim); disc(s, x - 2, y - 2, r - 4, light)
    for a, b, q in ((-.3, .2, .22), (.35, -.25, .16), (.2, .45, .12)): disc(s, x + a * r, y + b * r, r * q, dim)


def jar(k=1.):
    """A dream, and one can see that there is somebody in it."""
    c = Canvas(50, 60, 25, 6, yaw=20, pitch=10); c.hull((0, 14, 0), drum(13, 11, 14), 'mirth'); c.hull((0, 29, 0), drum(2.6, 9, 14), 'stave'); c.hull((0, 11, 11), slab(5.4, 3.6, .5), 'paper'); return done(c)


def plate(word, w, h=15):
    """A piece of the hull with letters on it."""
    c = Canvas(int(2 * w) + 16, 2 * h + 14, w + 8, h + 7, yaw=0, pitch=0); c.hull((0, 0, 0), slab(w, h, 1.4, 1.6), 'tape')
    for a in (-1, 1):
        for b in (-1, 1): c.blob(((w - 4) * a, (h - 4) * b, 2), 1.4, 'brown')
    return done(c), word


def screwed(s, p, x, y, k=2):
    (im, ox, oy), word = p; s.sprite(im, ox, oy, x, y, k); s.text(word, x, y - 14, '1c2c5c', 4, None, True)


def aisle(home=False, rays=.6):
    """The first aisle, before or after the moon has left."""
    return at_home('moonaisle', rays) if home else place('moonaisle', rays=rays)


def at_home(name, rays=.8):
    """A place whose things have gone home: it has its second sky."""
    import story
    far = Image.open(f'{ASSETS}/{name}_home_far.png').convert('RGBA'); real = story.Image.open
    class Swap:
        def __getattr__(self, n): return getattr(Image, n)
        def open(self, path, *a): return far if str(path).endswith(f'{name}_far.png') else real(path, *a)
    kept = story.Image; story.Image = Swap()
    try: return story.place(name, rays=rays)
    finally: story.Image = kept


def room(**kw):
    """The galley with what hangs there by now, because somebody may stand in front of it here. See galleyLight in galley.go."""
    s = kitchen(**kw); sheet_ = np.asarray(Image.open(f'{galley_room.ASSETS}/galley.png').convert('RGBA'))
    for i, at in enumerate((galley_room.PEG, galley_room.PIN)): c = galley_room.CELL * galley_room.TAP; s.sprite(raster.painted(sheet_[:, i * c:(i + 1) * c].copy(), galley_room.TAP), galley_room.CELL // 2, 0, *at, galley_room.TAP)
    return s


# ---------------------------------------------------------------- before the flight

def cold():
    """Two bowls again. One is empty, the other one has not steamed for a long time."""
    s = room(lamp=.12, lit=False); s.a *= np.array([.80, .82, .98], np.float32)
    def things(c): bowl_(c, -21, full=False); bowl_(c, 21); pot(c, 0)
    seat(s, brush('sit'), 104, False); _, _, _, _, im, ox, oy = key.story_home.scene_roof.chair((0, 1.05)); big(s, (im, ox, oy), 546, 388, 4, True); board(s, things); dark(s, 344, 392, .1); return s


def nothing_broken():
    """He has the toolbox with him, and everything is whole."""
    s = galley(330); s.a *= np.array([.88, .88, 1.], np.float32); stand(s, part('bunks'), 520, 390, 3); chair(s, 330, 394, 3); c = Canvas(70, 50, 35, 5, yaw=-24, pitch=12); c.hull((0, 8, 0), slab(17, 7, 8, 1), 'teal'); c.hull((0, 16, 0), slab(17.6, 1.2, 8.6, .4), 'plum'); c.tube([(-9, 17, 0), (-8, 24, 0), (8, 24, 0), (9, 17, 0)], [1.4], 'enamel')
    c.tube([(-4, 17, 4), (-13, 27, 5)], [1.6], 'enamel'); c.blob((-13, 27, 5), (3.4, 2.4, 2), 'enamel'); stand(s, done(c), 230, 402, 3, shadow=.3); big(s, brush(), 112, 392, 3); dark(s, 358, 402, .14); return s


def patches():
    """From everybody one, and hardly one is cut straight."""
    s = soften(place('square', rays=.8, show=lambda x, k: k < .3), 3); s.glow(320, 190, 560, 420, 'fff0c8', .3)
    for n, x, k, f in (('nightmayor', 74, 1, True), ('oldstag', 180, 1, True), ('puddle', 556, 1, False), ('ringmaster', 462, 1, False)): big(s, figure(n, 'idle', 0), x, 330, k, f)
    big(s, patch('rest'), 320, 394, 4)
    for i, (x, y, c, d) in enumerate(((172, 176, 'fcac48', 'dc7828'), (204, 96, '74b450', '3c8044'), (320, 44, 'a078d0', '6c44a0'), (438, 96, 'f4cc50', 'c89028'), (470, 176, 'b07890', '7c4464'))):
        t = (i - 2) * .12; rect(s, x - 20, y - 18 + 4 * i % 6, x + 20, y + 18, d); rect(s, x - 16, y - 14 + 4 * i % 6, x + 16, y + 14, c)
        for q in range(x - 18, x + 18, 8): rect(s, q, y - 20 + 4 * i % 6, q + 4, y - 18 + 4 * i % 6, '34b0a8'); rect(s, q, y + 14, q + 4, y + 16, '34b0a8')
    dark(s, 360, 400, .14); return s


def guidance():
    """He knows the way. He has sent enough there."""
    s = place('square', rays=0, **NIGHT); s.glow(486, 180, 380, 340, 'd8b0ff', .18); s = soften(s, 3); big(s, patch(), 150, 392, 4); big(s, figure('magpie', 'idle', 1), 490, 392, 3); r = np.random.default_rng(8)
    for _ in range(26): x, y = r.uniform(0, 640), r.uniform(0, 130); rect(s, x, y, x + 2, y + 2, 'fff8e0')
    for i, (x, y) in enumerate(((258, 108), (292, 86), (326, 74), (360, 72))): rect(s, x, y, x + 8 - i, y + 8 - i, 'dc3c3c')         # the way there, and a dark ball at its end
    disc(s, 404, 78, 26, '3c4460'); disc(s, 400, 74, 21, '7c88a4'); rect(s, 383, 66, 421, 70, 'b8c4d4'); rect(s, 383, 80, 421, 84, 'b8c4d4'); dark(s, 356, 398, .13); return s


def doorman():
    """Nothing around it, no wall and no bell. Next to it stands somebody who has quit."""
    s = key.door(); big(s, figure('inspector', 'idle', 0), 548, 390, 2); return s


def shelves():
    """There is no end to be seen."""
    s = mist(); yy, xx = grid()
    for z in range(9, 0, -1):
        k = 1 / (z * .42 + .5); w, h = 54 * k, 300 * k; y = 210 + 96 * k
        for side in (-1, 1): x = 320 + side * (64 + 128 * k) - w / 2; shelf(s, int(x) - (0 if side > 0 else int(w)), int(y - h), int(x) + (int(2 * w) if side > 0 else int(w)), int(y), max(int(24 * k), 8), max(int(34 * k), 10), z * 3 + side, min(z * .10, .8))
    m = yy > 306; t = np.clip((yy - 306) / 120, 0, 1); s.a[m] = ramp(np.clip(.9 - t + .05 * ((xx // 40 + yy // 20) % 2), 0, 1), [(0, '4c586c'), (1, 'c0ccd8')])[m]; s.a = s.a.astype(np.float32)
    cloth(s, ((326, 262), (312, 288), (334, 318), (300, 352), (256, 396)), (2, 11)); big(s, patch(), 214, 390, 2)
    for x in (300, 336): disc(s, x, 98, 10, '3c4660'); disc(s, x, 98, 7, 'ffd870'); s.glow(x, 98, 60, 60, 'ffd870', .5)
    dark(s, 366, 402, .14); return s


# ---------------------------------------------------------------- what goes home

def ribbon():
    """A moon in brown paper, and one end of the ribbon hangs down to him."""
    s = soften(aisle(rays=.9), 2); c = Canvas(190, 190, 95, 95, yaw=16, pitch=8); c.blob((0, 0, 0), 58, 'brown')
    for i in range(16): a = i * 2.4; y = 1 - 2 * (i + .5) / 16; q = np.array([np.sqrt(1 - y * y) * np.cos(a), y, abs(np.sqrt(1 - y * y) * np.sin(a))]) * 57; c.tube([q, q * (.94, .86, 1) + (7, 8 * (i % 3 - 1), 2)], [1.6], 'lamp' if 'lamp' in MATS else 'heat')
    for u, v in (((1, 0, 0), (0, 0, 1)), ((0, 1, 0), (0, 0, 1)), ((0, 1, 0), (1, 0, 0))): c.tube([59.4 * (np.array(u) * np.cos(a) + np.array(v) * np.sin(a)) for a in np.linspace(0, 6.3, 41)], [2.4], 'teal')
    for q in (-1, 1): c.tube([(0, 59, 4), (18 * q, 76, 6), (26 * q, 64, 6), (0, 59, 4)], [4], 'teal')
    s.glow(384, 176, 560, 520, 'fff0c0', .5); s.sprite(*done(c), 384, 176, 2)
    for t in np.linspace(0, 1, 160): x, y = 262 - 92 * t + 10 * np.sin(t * 9), 172 + 92 * t + 26 * np.sin(t * 3.1); rect(s, x, y, x + 6, y + 6, '34b0a8'); rect(s, x, y + 6, x + 6, y + 8, '1c7478')
    big(s, patch('raise', 2), 124, 392, 3); dark(s, 362, 402, .14); return s


def moonrise():
    """It comes out of the door, a little creased, and knows the way."""
    s = place('meadow', **NIGHT); moon(s, *two_moons[1]); moon(s, 330, 112, 70, 'fff4d8', 'e0ccA0'.lower())
    for x, y, q in ((286, 212, 14), (308, 232, 10), (350, 226, 8), (372, 208, 12)): rect(s, x, y, x + q, y + 6, 'bc8048')                    # the last bits of paper
    r = np.random.default_rng(3)
    for _ in range(40):
        x, y = r.uniform(0, 640), r.uniform(0, 150)
        if np.hypot(x - 330, y - 112) > 84: rect(s, x, y, x + 2, y + 2, 'fff8e0')
    big(s, patch(), 116, 392, 3); big(s, figure('magpie', 'idle', 1), 528, 392, 2); dark(s, 356, 398, .13); return s


def gift():
    """For once somebody has packed something for her."""
    s = soften(aisle(True), 2); s.glow(280, 270, 420, 320, 'fff0c8', .3); big(s, figure('packer_0', 'idle', 0), 440, 392, 2); c = Canvas(90, 84, 45, 6, yaw=-24, pitch=14); c.hull((0, 15, 0), slab(20, 14, 18, 1), 'paper'); c.hull((0, 30, 0), slab(21, 2, 19, .6), 'paper')
    for i in range(8):                                                                                                      # eight bows, one for every arm
        a = i * .785; x, z = 14 * np.cos(a), 12 * np.sin(a); y = 33; m = ('teal', 'mirth', 'plum', 'tape')[i % 4]
        for q in (-1, 1): c.tube([(x, y, z), (x + 4 * q, y + 7, z), (x + 7 * q, y + 3, z), (x, y, z)], [1.7], m)
    for x in (-8, 8): c.hull((x, 15, 0), slab(1.6, 14.4, 18.6, .2), 'teal')
    stand(s, done(c), 212, 396, 3, shadow=.3); dark(s, 364, 402, .14); return s


def listening():
    """She holds it to where others have an ear."""
    s = soften(place('dreamaisle', rays=.9), 2); s.glow(330, 170, 460, 400, 'ffd0c0', .3); big(s, figure('hush', 'idle', 0), 366, 392, 3); s.glow(256, 196, 190, 190, 'ffb0c8', .6); stand(s, jar(), 252, 248, 2); big(s, patch(), 92, 392, 3); r = np.random.default_rng(6)
    for i in range(18): a, q = r.uniform(0, 6.28), r.uniform(40, 104); x, y = 252 + q * np.cos(a), 200 + q * np.sin(a) * .8; rect(s, x, y, x + 4, y + 4, ('ffe0a0', 'ffb0d0', 'b0e8ff')[i % 3])
    dark(s, 358, 400, .14); return s


def counting():
    """One, two, three."""
    s = soften(at_home('dreamaisle'), 2); s.a *= np.array([.80, .76, .92], np.float32); big(s, figure('stocktaker', 'nap', 1), 410, 394, 3); big(s, figure('hush', 'idle', 2), 124, 392, 2, True)
    for i, (x, y) in enumerate(((216, 104), (296, 78), (376, 96))): lamb(s, x, y); s.text(str(i + 1), x + 4, y + 20, 'fff4dc', 2, '3c3050', True)
    dark(s, 358, 400, .14); return s


def lamb(s, x, y, k=2):
    """Somebody very small jumps over nothing."""
    c = Canvas(40, 34, 20, 8, yaw=30, pitch=8)
    for a in range(7): c.blob((6 * np.cos(a * .9), 10 + 2.6 * np.sin(a * 2.1), 3.4 * np.sin(a * .9)), 4, 'wool')
    c.blob((9, 14, 2), (3.6, 3.4, 3), 'soot'); [c.tube([(q, 7, 0), (q * 1.7, 1, 0)], [1.2], 'soot') for q in (-4, 4)]; stand(s, done(c), x, y, k)


def coat_of_shelves():
    """What stood there like a wall has shoulders."""
    s = place('drawer', rays=.5); s.glow(420, 110, 460, 420, 'ffd890', .2); big(s, figure('claimant', 'idle', 1), 396, 404, 3); big(s, patch(), 96, 396, 2); dark(s, 356, 404, .14); return s


def barrel():
    """He has been sitting there for years, and nobody ever offered him a hand."""
    s = soften(place('cellar', rays=.8), 2); s.glow(400, 210, 420, 380, 'c8f0f0', .2); big(s, figure('stopper', 'idle', 0), 440, 394, 3); big(s, patch('fist', 1), 150, 392, 3); dark(s, 362, 402, .14); return s


def wave():
    """A sea remembers the way, and it does not take the stairs."""
    s = soften(at_home('cellar'), 1.4); yy, xx = grid(); top = 226 + 26 * np.sin(xx / 88 + 1.1) - 120 * np.exp(-((xx - 430) / 120) ** 2); m = yy > top; d = np.clip((yy - top) / 180, 0, 1); n = noise(480, 640, 46, 3, 9)
    sea = ramp(np.clip(1 - d * .9 + (n - .5) * .4, 0, 1), [(0, '0c3c64'), (.4, '1c84ac'), (.75, '48bcd0'), (1, 'b8f4ec')]); s.a[m] = sea[m].astype(np.float32); foam = m & (yy < top + 10 + 8 * np.sin(xx / 13)); s.a[foam] = hx('f4ffff'); f2 = m & (np.abs(yy - top - 40 - 9 * np.sin(xx / 31)) < 3); s.a[f2] = hx('98ecec'); r = np.random.default_rng(2)
    for _ in range(70): x = r.uniform(250, 610); y = 226 - 120 * np.exp(-((x - 430) / 120) ** 2) - r.uniform(4, 60); rect(s, x, y, x + 4, y + 4, 'e8ffff')
    keep = s.a.copy(); lid = Canvas(80, 40, 40, 8, yaw=10, pitch=16); lid.hull((0, 5, 0), drum(3, 27, 20), 'stave'); stand(s, done(lid), 180, 262, 3); big(s, patch('raise', 2), 178, 250, 2); m = yy > 256 + 7 * np.sin(xx / 24); m &= (np.abs(xx - 180) < 110); s.a[m] = keep[m]; dark(s, 372, 408, .16); return s


def shoreline():
    """All the way to the edge."""
    s = story_low.sky(-20); yy, xx = grid(); y0 = 214; m = yy > y0; t = np.clip((yy - y0) / 190, 0, 1); n = noise(480, 640, 50, 3, 6); w = np.sin(xx / 23 + 3 * np.sin(yy / 17)) * .06
    s.a[m] = ramp(np.clip(.95 - .7 * t + (n - .5) * .35 + w, 0, 1), [(0, '14486c'), (.35, '1c7c9c'), (.65, '3cb0b8'), (.88, 'a0e4d0'), (1, 'fce8b8')])[m]; r = np.random.default_rng(5)
    for _ in range(110): y = y0 + 160 * r.random() ** 1.5; q = (4 + 26 * (y - y0) / 170) * r.uniform(.5, 1.2); x = r.uniform(0, 640); rect(s, x, y, x + q, y + 2, 'e8fcf0' if r.random() < .5 else '8ce0d4')
    s.a = s.a.astype(np.float32); beach = yy > 352 + 8 * np.sin(xx / 60); s.a[beach] = hx('ecd49c'); s.a[beach & (yy < 358 + 8 * np.sin(xx / 60))] = hx('f8fff4'); s.a = s.a.astype(np.float32)
    big(s, figure('quarryking', 'idle', 0), 96, 330, 1, True); keep = s.a.copy(); big(s, figure('stopper', 'air', 1), 338, 372, 2); wet = (yy > 272 + 5 * np.sin(xx / 14)) & (yy < 350); s.a[wet] = keep[wet]; tub = yy >= 348; s.a[tub] = keep[tub]; rect(s, 290, 270, 392, 274, 'e8fcf0')
    big(s, figure('puddle', 'idle', 0), 548, 374, 2); stand(s, child('bucket', 1.1, True), 196, 402, 2); dark(s, 384, 412, .2); return s


# ---------------------------------------------------------------- after the last drawer

def ring_out():
    """This one goes out, and with it every other."""
    s = at_home('drawer', 1.); s.a *= np.array([.92, .88, .94], np.float32); ring(s, .34, 13); big(s, patch(), 128, 392, 3); big(s, small('stand'), 344, 394, 3); big(s, court(), 540, 392, 3, True); r = np.random.default_rng(7)
    for i in range(46): a, q = r.uniform(0, 6.28), r.uniform(.8, 1.05); x, y = 320 + 250 * q * np.cos(a), 290 + 36 * q * np.sin(a) - r.uniform(0, 150); rect(s, x, y, x + 4, y + 4, 'ffe090' if i % 3 else 'fff8d8')
    dark(s, 360, 400, .14); return s


def bare_door(s, x=330, y=340):
    c = Canvas(130, 150, 65, 6, yaw=-9, pitch=3); key.slab_door(c)
    s.sprite(*done(c), x, y, 2); rect(s, x - 30, 142, x + 30, 144, '9ca8bc')


def no_sign():
    """There is only a paler patch where it hung."""
    s = mist()
    for x0, y, h, k in ((-30, 262, 150, .74), (470, 262, 170, .72)): shelf(s, x0, y - h, x0 + 180, y, 30, 34, int(h), k * .7, (('8c5c94', 'd094b4', 'ffd8b0'), ('4c64a8', '7c98dc', 'c8dcff'), ('14789c', '30b4c4', 'a8f4e8'), ('8c6434', 'd8a450', 'ffe8a0')))
    yy, xx = grid(); m = yy > 288; t = np.clip((yy - 288) / 192, 0, 1); s.a[m] = ramp(np.clip(.9 - t * .9, 0, 1), [(0, '5c687c'), (.6, '94a0b4'), (1, 'ccd4e0')])[m]; s.a = s.a.astype(np.float32); s.glow(330, 180, 540, 430, 'fff4d8', .35); bare_door(s)
    big(s, patch(), 108, 392, 3); big(s, court(), 520, 392, 3, True); screwed(s, plate('NO', 22, 13), 456, 314, 2); dark(s, 366, 404, .14); return s


def same_side():
    """They sit side by side, and the pot stands where both can reach it."""
    s = room(lamp=.36)
    def things(c): bowl_(c, 4); bowl_(c, 26); pot(c, -16)
    seat(s, court('sit'), 526, True); seat(s, patch('sit'), 372, True); board(s, things, 32, 156); steam(s, (92, 180), (172, 212), (260, 212)); s.glow(230, 220, 460, 280, 'ffc080', .2); dark(s, 344, 392, .1); return s


def whole_name():
    """For the first time one can read all of it."""
    s = Stage(); yy, xx = grid(); s.a[:] = ramp(yy / 400, [(0, '5c3c44'), (.5, '8c5c54'), (1, '4c3040')])
    for y in range(-10, 400, 46): rect(s, 0, y, 640, y + 4, '3c2834'); rect(s, 0, y + 4, 640, y + 6, 'c08c74')
    for i, x in enumerate(range(20, 640, 74)): [rect(s, x, y, x + 6, y + 6, 'd8b078') for y in range(12, 380, 46)]
    s.glow(320, 130, 700, 380, 'ffd8a0', .35); screwed(s, plate('NO', 26), 72, 104); screwed(s, plate('ONE AGAINST', 80), 268, 104); screwed(s, plate('ANOTHER', 56), 522, 104)
    big(s, patch(), 96, 392, 3); big(s, court('away'), 560, 392, 3, True); dark(s, 356, 398, .13); return s


# ---------------------------------------------------------------- the table

def mill(turn, look=None, bend=False):
    """Millstead, with its sails painted into it."""
    import town
    kept = town.champion; town.champion = lambda a, i=0: patch('rest', i)
    try: s = town.millstead()
    finally: town.champion = kept
    x, y = town.HUB; im = town.sails(turn); keep = s.a[336:].copy(); s.sprite(im, town.SAIL, town.SAIL, x, y, 2); s.a[336:] = keep; return s


def still_mill(): return mill(20)


def wind():
    """Quite ordinary wind."""
    s = mill(58); r = np.random.default_rng(11); s.a = s.a * .97 + .03 * hx('fff4d0').astype(np.float32)
    for i in range(9):                                                                                                       # one sees it by what it carries
        x0, y0, L = r.uniform(-40, 520), r.uniform(20, 250), r.uniform(70, 170)
        for t in np.linspace(0, 1, 60): x, y = x0 + L * t, y0 + 9 * np.sin(t * 5 + i); rect(s, x, y, x + 4, y + 2, 'f8fcf4')
    for i in range(34): x, y = r.uniform(0, 640), r.uniform(60, 330); rect(s, x, y, x + 6, y + 4, ('f4d070', '8cc060', 'fff0c0')[i % 3])
    return s


def cellar():
    """The room below the mill: beams, one lamp, and the end of an axle that stands still."""
    s = Stage(); yy, xx = grid(); n = noise(480, 640, 60, 3, 12); s.a[:] = ramp(np.clip(.75 - np.hypot(xx - 330, yy - 190) / 480 + (n - .5) * .2, 0, 1), [(0, '20162c'), (.5, '5c3c40'), (1, '9c6c50')])
    for j, y in enumerate(range(0, 330, 34)):
        for x in range(-40 + 34 * (j % 2), 640, 68): rect(s, x, y, x + 66, y + 2, '34222c'); rect(s, x, y, x + 2, y + 34, '34222c')
    for x in (20, 590): rect(s, x, 0, x + 30, 336, '4c3034'); rect(s, x, 0, x + 6, 336, '8c5c48')
    rect(s, 0, 20, 640, 46, '4c3034'); rect(s, 0, 20, 640, 26, '8c5c48'); m = yy > 330; s.a[m] = ramp((yy - 330) / 90, [(0, '6c4840'), (1, '2c1c2c')])[m]
    rect(s, 328, 46, 332, 84, '2c1c2c'); rect(s, 312, 84, 348, 96, 'd09048'); rect(s, 318, 96, 342, 104, 'fff4c0'); s.a = s.a.astype(np.float32); s.glow(330, 130, 520, 420, 'ffd080', .5); return s


def old_man(coat, cap, laurel=False):
    """Somebody with a long beard and cards in his hand, who sits here for longer than there are rings."""
    c = Canvas(110, 120, 55, 6, yaw=30, pitch=8)
    for x in (-13, 13): c.tube([(x, 0, -8), (x, 22, -8)], [2], 'bark'); c.tube([(x * .5, 2, 14), (x * .5, 16, 12), (x * .5, 21, 0)], [4, 4.6], 'dim'); c.blob((x * .5, 2.4, 17), (4.4, 3, 6.4), 'soot')
    c.hull((0, 22, -4), slab(17, 2, 13), 'stave'); c.hull((0, 38, -2), drum(16, 14, 18, 10), coat); c.blob((0, 51, -1), (12, 7, 10), coat, new=False)
    for x in (-1, 1): c.tube([(12 * x, 50, 0), (17 * x, 38, 7), (6 * x, 35, 17)], [5, 4], coat); c.blob((5 * x, 35.6, 19), (4, 3.6, 3.6), 'face')
    c.blob((0, 66, 0), (12, 12, 11.4), 'face'); c.blob((0, 65, 12), (3, 2.8, 3), 'face', new=False)
    for x in (-1, 1): c.dot((4.6 * x, 68.6, 11.2), 2, 3, hexc('241c2c')); c.tube([(2.4 * x, 72, 11), (7.4 * x, 73, 9.4)], [1.7], 'wool'); c.blob((11 * x, 64, 0), (3, 5, 5), 'wool')
    for x in range(-2, 3): c.tube([(3.6 * x, 60, 10.6 - abs(x)), (3 * x, 51, 13 - abs(x)), (1.6 * x, 42 + 1.4 * abs(x), 14)], [4, 3.6, 1.6], 'wool', new=x == -2)
    c.hull((0, 76, 0), drum(1.2, 16, 18), cap); c.hull((0, 82, 0), drum(6, 10.6, 18, 8.6), cap)
    if laurel: [c.hull((10.6 * np.sin(a), 78.6 + 1.2 * (i % 2), 10.6 * np.cos(a)), slab(2.4, 1.1, .7, .2), 'green', R=rot('y', np.degrees(a)) @ rot('z', 24)) for i, a in enumerate(np.linspace(-.9, 1.5, 6))]
    for i in range(4): c.hull((-4.5 + 3 * i, 41 + 1.2 * (i % 3 > 0), 20 + .4 * i), slab(2.4, 4, .3, .1), 'paper' if laurel else 'plum', R=rot('z', 14 - 9 * i))
    return done(c)


def tabletop(s, x=330, y=398, cards=True, k=3, r=36):
    """The table everything began at. It is round, and one of its legs is too short."""
    c = Canvas(2 * r + 30, 74, r + 15, 6, yaw=0, pitch=16); c.hull((0, 30, 0), drum(2, r, 26), 'crate'); c.hull((0, 27.4, 0), drum(1, r - 3, 26), 'bark')
    for a, h in ((.6, 0), (2.4, 0), (4.2, 0)): c.tube([(r * .6 * np.cos(a), 27, r * .5 * np.sin(a)), (r * .72 * np.cos(a), 1.6, r * .6 * np.sin(a))], [2.6, 2], 'bark')
    if cards:
        for x0, z0, a, m in ((-13, 8, 12, 'paper'), (-6, 11, -8, 'paper'), (4, 6, 20, 'paper'), (12, 10, -14, 'paper'), (0, -4, 4, 'plum')): c.hull((x0, 32.8, z0), slab(3, .5, 4.4, .1), m, R=rot('y', a))
        for i in range(12): c.blob((21 + 5 * np.cos(i * 2.4) * (i / 12) ** .5, 33 + (12 - i) * .32, 2 + 5 * np.sin(i * 2.4) * (i / 12) ** .5), (1.9, 1, 1.9), ('brass', 'plum', 'teal')[i % 3])
    im = done(c); stand(s, im, x, y, k)


def card_game():
    """They have not noticed that the ring is gone. It was only the mark their table had left."""
    s = cellar(); big(s, old_man('dim', 'stave'), 122, 394, 3, True); big(s, old_man('plum', 'dim', True), 532, 394, 3); tabletop(s, 326, 400); dark(s, 366, 404, .14); return s


def name_card():
    """He holds it in both paws. Somebody looks aside, and nobody says anything about it."""
    s = soften(cellar(), 3); big(s, old_man('plum', 'dim', True), 566, 390, 2, True); tabletop(s, 452, 400, True, 2); chair(s, 366, 402, 2); big(s, patch(), 96, 392, 3); s.glow(262, 300, 260, 220, 'fff0c0', .4); big(s, small('card', 1), 256, 394, 3)
    c = Canvas(30, 24, 15, 12, yaw=-14, pitch=0); c.hull((0, 0, 0), slab(10, 6.4, .6, .3), 'paper'); [c.hull((x, 1, 1), slab(w, .8, .3, .1), 'plum') for x, w in ((-5, 1.6), (-.6, 1.8), (4.4, 2))]; c.hull((0, -3, 1), slab(6.6, .5, .3, .1), 'tape'); stand(s, done(c), 218, 336, 2); dark(s, 366, 404, .14); return s


def crooked():
    """His own seam, and it runs wherever it likes."""
    s = room(lamp=.4); s.glow(320, 230, 560, 380, 'ffb870', .24); big(s, court('sit'), 538, 392, 4, True); big(s, sewn('sit'), 112, 392, 4)
    from story_verdict import cloth as band
    band(s, ((186, 326), (268, 380), (392, 292), (484, 330)), 18, seam=(.44, .48, .53)); r = np.random.default_rng(5)
    for t in np.linspace(0, 1, 90): x, y = 330 + 10 * np.sin(t * 21) - 40 * t, 330 - 86 * t; rect(s, x, y, x + 2, y + 2, '7ce0d0')
    dark(s, 356, 398, .12); return s


def recipe():
    """The page that was missing hangs over the hearth, the wrong way round."""
    s = soften(room(lamp=.4), 3); x0, y0, x1, y1 = 196, 20, 444, 330; s.glow(320, 170, 520, 440, 'ffd8a0', .3); sheet(s, x0, y0, x1, y1); mid = 320; rect(s, 312, 12, 328, 28, 'd0a040'); s.text('Soup', mid, y0 + 24, INK, 3, None, True); rect(s, x0 + 18, y0 + 58, x1 - 18, y0 + 60, '8c7c98')
    for j, t in enumerate(('2 onions', '4 carrots', '1 leek', 'Salt', '2 spoons')): s.text(t, x0 + 26, y0 + 76 + 32 * j, INK, 2, None)
    d = np.hypot(*(np.array(grid()[::-1]) - np.array([396, 272])[:, None, None])); s.a[(np.abs(d - 24) < 2)] = hx('e0c8a0'); rect(s, x0 + 26, y0 + 250, x1 - 60, y0 + 252, 'c0b0b0'); dark(s, 352, 400, .14); return s


def full_shelves():
    """Colourful as far as one can see, and still full."""
    s = mist(); hues = (('8c5c94', 'd094b4', 'ffd8b0'), ('4c64a8', '7c98dc', 'c8dcff'), ('14789c', '30b4c4', 'a8f4e8'), ('8c6434', 'd8a450', 'ffe8a0'), ('3c7c50', '74b46c', 'd0f0a0'))
    for j, (y, h, cell, haze) in enumerate(((196, 60, 16, .55), (236, 96, 26, .34), (300, 150, 40, .12))): shelf(s, -10, y - h, 650, y, cell, max(int(cell * 1.15), 16), 21 + j, haze, hues)
    s.glow(320, 60, 700, 300, 'ffe8c0', .5); yy, xx = grid(); frame = (np.abs(xx - 320) > 262) | (yy < 26) | (yy > 306); s.a[frame] = hx('6c4048'); edge = ~frame & ((np.abs(xx - 320) > 250) | (yy < 38) | (yy > 292)); s.a[edge] = hx('c08c5c'); edge2 = ~frame & ((np.abs(xx - 320) > 258) | (yy < 30)); s.a[edge2] = hx('f0c890')
    s.a = s.a.astype(np.float32); big(s, sewn(), 196, 392, 3); big(s, court(), 452, 392, 3, True); c = Canvas(60, 30, 30, 0, yaw=0, pitch=12); bowl_(c, 0); im = done(c)
    stand(s, im, 262, 356, 2); stand(s, im, 386, 356, 2); steam(s, (264, 226), (386, 226)); dark(s, 356, 398, .13); return s


def off_again():
    """Somebody very small and green is already up there."""
    s = place('meadow', sky=(1, .90, .86), land=(1, .9, .9), rays=.8, show=lambda x, k: False); yy, xx = grid(); below = s.a.copy(); s.a[:300] = s.a[np.minimum(np.arange(300) * 5 // 12, 479)]; r = np.random.default_rng(4)
    m = yy > 300; n = noise(480, 640, 70, 4, 9); far = np.clip((yy - 300) / 120, 0, 1); s.a[m] = ramp(np.clip(.35 + (n - .5) * 1.3 + .3 * far, 0, 1), [(0, '3c7c50'), (.5, '74b45c'), (1, 'c4d880')])[m]; haze = (np.clip(1 - far * 2.2, 0, 1) * .7 * m)[..., None]; s.a = (s.a * (1 - haze) + hx('ffe4d0') * haze).astype(np.float32)
    for x, y, q in ((90, 330, 26), (170, 356, 38), (520, 338, 30), (430, 366, 40)): [disc(s, x + a * q, y + b * q * .3, q * .42, '2c6444') for a, b in ((-.6, 0), (0, -.6), (.6, .1), (.1, .5))]
    c = ship.ship(ship.ALL, legs=False, turn=5, name=True); s.glow(320, 190, 620, 380, 'ffe8c8', .3); s.sprite(ship.finish(c), 150, 162, 330, 316, 2)
    q = Canvas(40, 30, 20, 15, yaw=-10, pitch=0); q.hull((0, 0, 0), slab(13, 8.6, .8, .8), 'slate', R=rot('z', 6)); stand(s, done(q), 128, 184, 2); s.text('NO', 128, 176, 'fff4d8', 2, '14122a', True)
    im, ox, oy = figure('hopper', 'idle', 0); tiny = np.asarray(Image.fromarray(im).resize((im.shape[1] // 2, im.shape[0] // 2), Image.BOX)).copy(); tiny[..., 3] = np.where(tiny[..., 3] > 110, 255, 0); s.sprite(tiny, ox // 2, oy // 2, 262, 60, 2)
    for x, y, w in ((40, 250, 90), (566, 220, 110), (520, 60, 80), (90, 90, 70)):
        for i in range(5): disc(s, x + (i - 2) * w / 5, y - 5 * (2 - abs(i - 2)), w / 7 + 4 * (i % 2), 'fff4ec')
    dark(s, 370, 420, .2); return s


# ---------------------------------------------------------------- while she is away

def all_beds():
    """One bed for each of them, and both are made."""
    s = galley(320); s.a *= np.array([.62, .62, .84], np.float32); stand(s, part('bunks'), 390, 392, 4); s.glow(390, 230, 420, 340, 'ffc070', .3); big(s, brush('cloth', 1), 110, 392, 3); dark(s, 360, 400, .12); return s


def care_magpie():
    """He has washed up, and there is no bill."""
    s = room(lamp=.4)
    def things(c): [c.hull((-14, 24.6 + 2.2 * i, 2), drum(.9, 7.4, 16), 'white') for i in range(5)]; bowl_(c, 16, full=False)
    big(s, figure('magpie', 'idle', 0), 516, 392, 3); seat(s, patch('sit'), 100, False); board(s, things, 34, 300)
    for x, y in ((258, 262), (276, 244), (244, 238)): s.glow(x, y, 26, 26, 'e8fcff', .7)
    dark(s, 344, 392, .1); return s


def care_hush():
    """Cocoa. Some of it is still there."""
    s = room(lamp=.3); s.a *= np.array([.90, .86, 1.], np.float32)
    def mug(c, x): c.hull((x, 27.4, 2), drum(4.4, 4.4, 14), 'rose'); c.hull((x, 31.8, 2), drum(.4, 3.6, 14), 'dark'); c.tube([(x + 4, 29.6, 2), (x + 7.6, 28, 2), (x + 4, 25.6, 2)], [1], 'rose')
    big(s, figure('hush', 'idle', 0), 508, 392, 3); seat(s, patch('sit'), 100, False); board(s, lambda c: (mug(c, -14), mug(c, 14)), 32, 300); steam(s, (246, 196), (358, 196)); dark(s, 344, 392, .1); return s


def care_puddle():
    """He has brought his own seat."""
    s = room(lamp=.36); big(s, figure('puddle', 'idle', 0), 512, 392, 3); seat(s, patch('sit'), 100, False)
    def things(c): bowl_(c, -12); pot(c, 14)
    board(s, things, 32, 296); steam(s, (252, 214), (354, 178)); dark(s, 344, 392, .1); return s


def emil(): return key.lowest()
def letter(): return key.letter()
def afloat(): return key.forest()
def spoons(): return key.spoons()
def feast(): return key.feast()


def town_door():
    """The door, and next to it somebody who knows every rule and keeps none of them any more."""
    s = mist()
    for x0, y, h, k in ((-30, 262, 150, .74), (470, 262, 170, .72), (-60, 292, 210, .50), (540, 292, 230, .48)): shelf(s, x0, y - h, x0 + 180, y, 30 if k > .6 else 44, 34 if k > .6 else 48, int(h), k)
    yy, xx = grid(); m = yy > 288; t = np.clip((yy - 288) / 192, 0, 1); s.a[m] = ramp(np.clip(.9 - t * .9, 0, 1), [(0, '5c687c'), (.6, '94a0b4'), (1, 'ccd4e0')])[m]; s.a = s.a.astype(np.float32); s.glow(330, 180, 540, 430, 'f8fbff', .35)
    c = Canvas(130, 150, 65, 6, yaw=-9, pitch=3); key.slab_door(c); key.sign(c, 84); ship.paint(c, 'NO', (-8.5, 89.5, 7.6), MATS['navy'][0][0], MATS['brown'][0][-1]); s.sprite(*done(c), 330, 340, 2); big(s, figure('inspector', 'idle', 0), 516, 372, 2); big(s, patch(), 150, 380, 2); dark(s, 366, 404, .14); return s


ALL = ('cold', 'nothing_broken', 'patches', 'guidance', 'doorman', 'shelves', 'ribbon', 'moonrise', 'gift', 'listening', 'counting', 'coat_of_shelves', 'barrel', 'wave', 'afloat', 'shoreline', 'letter', 'emil', 'ring_out', 'spoons',
       'no_sign', 'same_side', 'whole_name', 'still_mill', 'card_game', 'name_card', 'wind', 'feast', 'crooked', 'recipe', 'full_shelves', 'off_again', 'all_beds', 'care_magpie', 'care_hush', 'care_puddle')
