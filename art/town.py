"""Draws the towns: python3 art/town.py  writes assets/town_<name>.png

Stills like those of the story, half as large as the screen and dark below y = 384 for the
words. The sails of the mill turn, although there is no wind: they lie below the picture of Millstead,
three in a row, and the game draws them on it.
"""
import os, sys
import numpy as np
from PIL import Image
import story, map as chart
from story import place, dark, champion
from stage import Stage, hx
from clock import drum
from raster import Canvas, hexc, slab
from scene import noise, ramp

MATS = chart.MATS | {'skin': ([hexc(c) for c in ('6c3c3c', 'b06c54', 'e0a078', 'f8d0a0')], .1), 'flour': ([hexc(c) for c in ('6c6078', 'b0a4a8', 'e0d8cc', 'fffaf0')], .1),
                     'coat': ([hexc(c) for c in ('2c2444', '4c3c64', '7c5c80', 'b088a0')], .1), 'thatch': ([hexc(c) for c in ('54343c', '8c5c40', 'c08c50', 'e8c070', 'fce8a0')], .1)}
HUB, SAIL = (456, 126), 50                                                     # on the screen; half the size of a picture of the sails


def canvas(w, h, yaw=-24): return Canvas(w, h, w / 2, 6, yaw=yaw, pitch=9)


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def house(w, h, d, top='roof', yaw=-24):
    c = canvas(int(w * 3.2), int(h * 3.4), yaw); c.hull((0, h / 2, 0), slab(w, h / 2, d), 'wall'); chart.roof(c, 0, h, 0, w + 3, d + 4, h * .8, top)
    for x in (-w, 0, w): c.hull((x, h / 2, d), slab(.9, h / 2, .7), 'bark')
    for y in (.6, h - 1): c.hull((0, y, d), slab(w, .9, .7), 'bark')
    c.hull((-w * .5, h * .33, d), slab(w * .22, h * .33, .8), 'bark'); c.hull((w * .5, h * .52, d), slab(w * .24, h * .16, .8), 'lamp'); c.hull((w * .5, h * .52, d + .6), slab(.5, h * .16, .6), 'bark', new=False)
    c.hull((w * .55, h * 1.55, -d * .3), slab(2.4, h * .35, 2.4), 'brick'); return done(c)


def mill():
    c = canvas(76, 116, -18); c.hull((0, 38, 0), drum(38, 21, 14, 13), 'wall'); c.hull((0, 82, 0), drum(9, 16, 14, 2), 'roof'); c.hull((0, 46, 0), drum(1.4, 19, 14), 'bark')
    c.hull((0, 9, 19.5), slab(5, 9, 1.4, 3), 'bark')
    for y in (32, 60): c.hull((0, y, 17 - (y - 32) * .12), slab(2.8, 3.4, 1), 'lamp')
    return done(c)


def sails(turn):
    n = SAIL * 2; c = Canvas(n, n, SAIL, SAIL, yaw=-10, pitch=3)
    for i in range(4):
        a = np.radians(turn + 90 * i); d, q = np.array([np.cos(a), np.sin(a), 0]), np.array([-np.sin(a), np.cos(a), 0]); c.tube([(0, 0, 0), d * 46], [1.3, .9], 'bark')
        c.poly([d * 11, d * 45, d * 45 + q * 10, d * 11 + q * 10], 'enamel', normal=(.3, .4, .8))
        for k in np.linspace(11, 45, 5): c.tube([d * k + (0, 0, 1), d * k + q * 10 + (0, 0, 1)], [.7], 'bark', new=False)
        c.tube([d * 11 + q * 10 + (0, 0, 1), d * 45 + q * 10 + (0, 0, 1)], [.7], 'bark', new=False)
    c.blob((0, 0, 2), 4, 'brass'); return c.finish(MATS, front=1)[0]


def person(coat, hat, glass=False):
    """Somebody who lives here, in the size of the hero."""
    c = canvas(52, 70, -72 if glass else -30)
    for x in (-3, 3): c.tube([(x, 1, 0), (x, 9, 0)], [2.4, 2.6], 'bark'); c.blob((x, 1.4, 1.4), (2.8, 1.8, 3.8), 'bark')
    c.hull((0, 18, 0), drum(9, 9.4, 12, 6.6), coat)
    c.hull((0, 16, 7.4), slab(5, 7, 1.4, 1.6), 'flour' if coat != 'flour' else 'wall')
    c.blob((0, 34, 0), (8.6, 8.4, 8.4), 'skin'); c.blob((0, 32.4, 8.4), (1.8, 1.6, 1.6), 'skin')
    if glass:                                                                 # looks into the distance
        c.tube([(5, 25, 2), (9, 28, 7), (4, 33, 10)], [2.6, 2.2], coat); c.tube([(2, 34, 9), (3, 35.4, 22)], [1.8, 2.6], 'brass'); c.hull((0, 42, 0), drum(4, 10, 12, 3), hat)
    else:
        for x in (-1, 1): c.tube([(8 * x, 25, 1), (11 * x, 19, 4), (6 * x, 15, 8)], [2.7, 2.2], coat); c.dot((3.1 * x, 35, 8.6), 2, 2, hexc('241c2c'))
        c.tube([(-4, 30, 8), (0, 29, 9.4), (4, 30, 8)], [2.2, 2.6, 2.2], 'flour'); c.hull((0, 42.6, 0), drum(2.2, 9, 12, 8), hat); c.blob((0, 46, 0), (9.4, 4, 9.4), hat)
    return done(c)


def stand(s, thing, x, y, **kw): img, ox, oy = thing; s.sprite(img, ox, oy, x, y, **kw)


def millstead():
    s = place('meadow', sky=(1, .97, .9), land=(1, .98, .9), rays=.7, show=lambda x, k: k < .36 or k < .5 and not 330 < x < 560); warm = np.array([1, .97, .92])
    yy, xx = np.mgrid[0:480, 0:640]; r = np.random.default_rng(6)
    stand(s, house(13, 17, 9, 'thatch', 22), 300, 262, shadow=.4, tint=warm * .92); stand(s, mill(), 456, 292, shadow=.5, tint=warm); stand(s, house(24, 30, 15), 118, 288, shadow=.5, tint=warm)
    for x in range(0, 640, 6):                                                # the wheat in front
        for row in range(3):
            X, Y, h = x + int(r.integers(-2, 3)) * 2, 330 + row * 16, 22 + int(r.integers(0, 5)) * 2; s.a[Y - h:Y + 14, max(X, 0):X + 2] = hx(('b88840', 'd8a848', 'e8c060')[row]) * (.72 + .28 * r.random()); s.a[Y - h - 8:Y - h, max(X - 2, 0):X + 4] = hx(('d8a848', 'ecc868', 'fce494')[row])
    stand(s, person('coat', 'flour'), 346, 312, shadow=.4); s.sprite(*champion('idle', 1), 222, 312, shadow=.4); dark(s, 336, 392, .13); return s


def highbough():
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2
    s.a[:] = ramp(yy / 300, [(0, '1c2454'), (.4, '3c4888'), (.72, '9c6c98'), (.95, 'e89c80'), (1, 'f0b48c')]).clip(0, 1); r = np.random.default_rng(9)
    for _ in range(60): x, y = int(r.uniform(0, 640)) // 2 * 2, int(r.uniform(0, 150)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('dce8ff') * r.uniform(.55, 1)
    lit = []
    for i in range(46):                                                       # Midnight, far away: its windows are lit
        x, w, h = int(r.uniform(330, 640)) // 2 * 2, int(r.integers(5, 12)) * 2, int(r.integers(8, 30)) * 2; m = (xx >= x) & (xx < x + w) & (yy > 268 - h) & (yy < 290); s.a[m] = hx('343464') * (.85 + .3 * r.random())
        for _ in range(6): a, b = x + int(r.integers(1, max(w // 2 - 1, 2))) * 2, 268 - int(r.integers(1, h // 2)) * 2; lit.append((a, b))
    for a, b in lit: s.a[b:b + 2, a:a + 2] = hx(('ffd078', 'ffd078', 'ff70b0', '60e8e0')[int(r.integers(4))])
    m = (abs(xx - 500) < 13) & (yy > 156) & (yy < 290) | (abs(xx - 500) < (yy - 126) * .5) & (yy > 126) & (yy <= 156); s.a[m] = hx('2c2c5c'); s.a[np.hypot(xx - 499, yy - 176) < 9] = hx('d0ecff'); s.glow(500, 176, 70, 70, '90c8ff', .5); s.glow(480, 268, 330, 90, 'ff9c78', .35)
    for k, (y0, col) in enumerate(((272, '2c4860'), (290, '22404c'), (312, '183440'))):       # the crowns of the forest below
        n = noise(480, 640, 60 - 10 * k, 3, 30 + k)[:1].repeat(480, 0); m = yy > y0 - (n * 5 % 1 * 3 % 1 > 2) - 26 * np.abs(np.sin(xx / (34 - 6 * k) + k)) * (.6 + n); s.a[m] = hx(col)
    c = Canvas(330, 210, 165, 40, yaw=0, pitch=9); c.tube([(-112, -60, -24), (-108, 170, -24)], [22, 17], 'bark')
    for a, b in (((-108, 96, -24), (-40, 150, -20)), ((-108, 110, -24), (-160, 150, -20))): c.tube([a, b], [9, 5], 'bark', new=False)
    c.hull((-50, 6, 4), slab(112, 3, 22), 'bark')
    for x in range(-156, 62, 9): c.hull((x, 9.6, 4), slab(4, .9, 23, .4), 'wall')
    for x in range(-20, 64, 20): c.hull((x, 22, -17), slab(1.6, 13, 1.6), 'bark')
    c.tube([(-22, 32, -17), (62, 32, -17)], [1.6], 'bark'); c.tube([(-22, 22, -17), (62, 22, -17)], [1.1], 'bark'); c.tube([(20, 6, 4), (-90, -26, -10)], [3], 'bark')
    img, ox, oy = done(c); s.sprite(img, ox, oy, 320, 318, tint=np.array([.86, .78, .9]))
    stand(s, house(22, 28, 14, 'green', 22), 62, 296, shadow=.3, tint=np.array([.9, .84, .92])); s.glow(40, 250, 170, 140, 'ffc060', .3)
    c = canvas(330, 90, 0)
    for x, y, z, q in ((-150, 60, 0, 26), (-118, 70, -8, 30), (-80, 64, 0, 24), (-52, 74, -6, 20), (-160, 38, 8, 18), (-30, 68, 0, 13)): c.blob((x, y, z), (q, q * .7, q), 'deep')
    img, ox, oy = done(c); m = img[..., 3] > 0; n = noise(*img.shape[:2], 7, 2, 5); img[m & (n > .56), :3] = (img[m & (n > .56), :3] * .78).astype(np.uint8); s.sprite(img, ox, oy, 320, 168, tint=np.array([.8, .84, .96]))
    lit = np.array([.96, .88, .96]); stand(s, person('green', 'roof', True), 350, 300, shadow=.4, tint=lit); s.sprite(*champion('idle', 1), 236, 300, shadow=.4, tint=lit); dark(s, 336, 388, .14); return s


def save(a, name, colours=128):
    path = f'{chart.ART}/../assets/{name}.png'; Image.fromarray(a).quantize(colours, dither=Image.Dither.NONE).save(path, optimize=True); print(name, os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    for n in sys.argv[1:] or ('millstead', 'highbough'):
        im = Image.fromarray((np.clip(globals()[n]().a, 0, 1) * 255).round().astype(np.uint8)).resize((320, 240), Image.BOX).convert('RGBA')
        if n == 'millstead':
            tall = Image.new('RGBA', (320, 440)); tall.paste(im); im = tall
            for i in range(6): im.paste(Image.fromarray(sails(15 * i)), (i % 3 * 100, 240 + i // 3 * 100))
        save(np.asarray(im), 'town_' + n)
