"""Draws the towns with nothing to do (the village is in village.py): python3 art/town.py  writes assets/town_<name>.png

Stills like those of the story, half as large as the screen and dark below y = 384 for the
words. The sails of the mill turn, although there is no wind: they lie below the picture of Millstead,
three in a row, and the game draws them on it.
"""
import os, sys
import numpy as np
from PIL import Image
import acts, story, story_august, story_bay, story_dusk, story_evenfield, story_guffaw, story_passage, story_case, story_low, story_post, story_refund, story_yesterday, map as chart
from story import place, dark, champion
import raster, stage
from stage import Stage, hx
from clock import drum
from raster import Canvas, hexc, slab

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
    stand(s, person('coat', 'flour'), 346, 312, shadow=.4); s.sprite(*champion('rest', 1), 222, 312, shadow=.4); dark(s, 336, 392, .13); return s


TOWNS = dict(millstead=millstead, eventide=story_dusk.town_eventide, drydock=story_low.town_drydock, queue=story_case.town_queue, door=story_refund.town_door, promenade=story_august.town_promenade, townsteps=story_bay.town_townsteps, booth=story_guffaw.town_booth, counter=story_post.door, busstop=story_yesterday.busstop, fence=story_evenfield.both_smile, tents=story_passage.town_tents) | acts.merged('TOWNS')


def save(a, name, colours=256):
    path = f'{chart.ART}/../assets/{name}.png'; whole = a[..., 3].min() == 255; Image.fromarray(a[..., :3] if whole else a).quantize(colours, method=1 if whole else 2, dither=Image.Dither.NONE).save(path, optimize=True); print(name, os.path.getsize(path) // 1024, 'KB')


if __name__ == '__main__':
    for n in sys.argv[1:] or TOWNS:
        im = Image.fromarray((np.clip(stage.finely(TOWNS[n]).a, 0, 1) * 255).round().astype(np.uint8)).convert('RGBA')
        if n == 'millstead':
            tall = Image.new('RGBA', (640, 880)); tall.paste(im); im = tall
            with raster.fine(2):
                for i in range(6): im.paste(Image.fromarray(np.asarray(sails(15 * i))), (i % 3 * 200, 480 + i // 3 * 200))
        save(np.asarray(im), 'town_' + n)
