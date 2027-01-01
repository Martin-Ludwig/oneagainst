"""Draws the village on the trees: python3 art/village.py  writes assets/village_highbough.png and villageart.go

The picture is half as large as the screen and dark below y = 336, where the signs of the three
people are. They stand in cells below the picture, because the game lets them breathe: the trader,
the one with the quests and the smith.
"""
import os, sys
import numpy as np
from PIL import Image
import map as chart
from story import dark
import raster, stage
from stage import Stage, hx
from clock import drum
from raster import Canvas, hexc, slab
from scene import noise, ramp
from town import MATS, canvas, house, stand

MATS.update({'cloth': ([hexc(c) for c in ('5c2438', 'a03c44', 'dc6450', 'f8a068', 'ffd8a0')], .1), 'linen': ([hexc(c) for c in ('6c6078', 'b0a4a8', 'e8dcc4', 'fff8e4')], .1),
             'leather': ([hexc(c) for c in ('34202c', '5c3834', '8c5840', 'b88058', 'dcac80')], .1), 'blue': ([hexc(c) for c in ('1c2c54', '2c4c84', '4474b4', '70a4dc', 'b0d8f8')], .1),
             'hair': ([hexc(c) for c in ('4c4458', '8c8498', 'c8c4d0', 'f4f0f4')], .1), 'ginger': ([hexc(c) for c in ('4c2024', '8c3c28', 'c86430', 'f09c50')], .1)})
FEET, CELL = 300, (64, 76)                                                    # where they stand on the screen; the size of a cell
DOOR = (108, 320, 532)                                                         # the middle of each of the three
PEOPLE = (150, 366, 452)                                                       # where they stand next to it


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


def stall():
    """A counter with fruit and boxes under a striped roof."""
    c = canvas(120, 104, 0)
    for x in (-40, 40):
        for z in (-12, 14): c.hull((x, 32, z), slab(1.8, 32, 1.8), 'bark')
    c.hull((0, 34, -13), slab(40, 30, 1.5), 'leather')
    for y in (30, 46):                                                         # shelves with goods
        c.hull((0, y, -9), slab(38, 1.2, 4), 'wall')
        for i, x in enumerate(range(-32, 34, 9)): c.blob((x, y + 4.6, -8), (3 + i % 2, 3.6 + (i + y) % 3, 3), ('green', 'cloth', 'blue', 'flour', 'brass')[(i + y) % 5])
    for i in range(10):                                                        # the roof, one stripe after the other
        x = -45 + 10 * i; c.poly([(x, 74, -16), (x + 10, 74, -16), (x + 10, 58, 22), (x, 58, 22)], ('cloth', 'linen')[i % 2], normal=(0, .8, .5)); c.poly([(x, 58, 22), (x + 10, 58, 22), (x + 9, 52, 23), (x + 5, 50, 23), (x + 1, 52, 23)], ('cloth', 'linen')[i % 2], normal=(0, .3, .9))
    c.hull((0, 9, 14), slab(40, 9, 7), 'bark'); c.hull((0, 19, 14), slab(43, 1.4, 9), 'wall')
    for x in range(-34, 40, 14): c.hull((x, 9, 21.4), slab(5.6, 6.6, .6), 'leather')
    for i, x in enumerate((-34, -27, -30.5, -14, -7, -10.5)): c.blob((x, 23.4 + (i % 3 == 2) * 4.6, 17), 3.6, 'roof' if i < 3 else 'green')
    c.hull((14, 25, 14), drum(4.6, 5, 12), 'brass'); c.blob((30, 25, 15), (6, 5.4, 5), 'flour'); c.hull((30, 31, 15), drum(1.4, 2, 10), 'bark')
    return done(c)


def board():
    """What people ask for hangs here."""
    c = canvas(96, 100, 0)
    for x in (-30, 30): c.hull((x, 34, 0), slab(2.6, 34, 2.6), 'bark')
    c.hull((0, 40, 0), slab(29, 22, 1.6), 'leather')
    for y in (19, 61): c.hull((0, y, 1), slab(33, 2, 2.4), 'bark')
    chart.roof(c, 0, 66, 0, 36, 9, 11, 'green')
    for i, (x, y, w, h, m) in enumerate(((-19, 48, 7, 8, 'linen'), (0, 50, 8, 6.4, 'flour'), (19, 47, 6.6, 9, 'linen'), (-17, 29, 8, 6, 'flour'), (2, 32, 6.4, 8.4, 'linen'), (20, 28, 7, 5.6, 'flour'))):
        c.hull((x, y, 2.6), slab(w, h, .5), m); c.blob((x, y + h - 1.6, 3.6), 1.3, 'cloth' if i % 2 else 'blue')
        for k in range(int(h * 2 // 4) - 1): c.dot((x, y + h - 5.4 - 3.4 * k, 3.4), int(w * 1.2) - k % 2 * 3, 1, hexc('7c6c78'))
    return done(c)


def forge():
    """A furnace with its chimney, and the anvil before it."""
    c = canvas(130, 150, 0)
    c.hull((12, 24, -10), slab(30, 24, 14), 'brick'); c.hull((12, 50, -10), slab(33, 2.6, 16), 'stone')
    c.hull((12, 84, -14), slab(12, 34, 9), 'brick'); c.hull((12, 119, -14), slab(15, 2.6, 11), 'stone')
    for y in range(8, 48, 8):
        for x in range(-14, 40, 10): c.hull((x + y // 8 % 2 * 5, y, 4.3), slab(3.8, 2.7, .5), 'brick')
    c.hull((12, 18, 5), slab(17, 14, 1.4, 4), 'iron'); c.hull((12, 16, 6), slab(13.4, 11, 1.2, 4), 'fire')
    for x in (4, 12, 20): c.hull((x, 7, 8), slab(3.6, 2.6, 1), 'iron')
    c.hull((-36, 7, 14), drum(7, 9, 12), 'bark'); c.hull((-36, 17, 14), slab(5, 3.4, 4), 'iron'); c.hull((-36, 23, 14), slab(12, 3, 5), 'stone'); c.tube([(-46, 24, 14), (-55, 23, 14)], [2.6, .8], 'stone', new=False)
    c.tube([(50, 0, 6), (50, 34, 0)], [1.3], 'bark'); c.hull((50, 36, 0), slab(6, 3, 3), 'iron')                # a hammer leans there
    return done(c)


def someone(coat, apron, hair, beard=None, hat=None, hold=None, big=1.):
    c = Canvas(*CELL, CELL[0] / 2, 5, yaw=-20 if hold != 'hammer' else 24, pitch=9)
    for x in (-3.4, 3.4): c.tube([(x, 1, 0), (x, 10, 0)], [2.8, 3], 'bark'); c.blob((x, 1.6, 1.6), (3.2, 2, 4.2), 'leather')
    c.hull((0, 19, 0), drum(10, 10 * big, 12, 7.4 * big), coat); c.hull((0, 16.6, 8.2 * big), slab(5.6, 8.4, 1.4, 1.6), apron)
    c.blob((0, 36.4, 0), (8.8, 8.6, 8.6), 'skin'); c.blob((0, 34.6, 8.6), (1.9, 1.7, 1.6), 'skin')
    for x in (-1, 1): c.dot((3.2 * x, 37.4, 8.8), 2, 3, hexc('241c2c'))
    if beard: c.blob((0, 30.4, 6.2), (6.6, 6 * (1.3 if hold == 'scroll' else 1), 3.6), beard); c.tube([(-3.6, 33, 9), (0, 32.4, 10), (3.6, 33, 9)], [1.2, 1.6, 1.2], beard)
    c.blob((0, 41, -2.4), (9.6, 6.4, 8.6), hair)
    for x in (-1, 1): c.blob((8 * x, 36, -1), (2.2, 4.4, 4), hair, new=False)
    if hat: c.hull((0, 44, 0), drum(1.3, 14, 16), hat); c.hull((0, 49, 0), drum(4.6, 8, 12, 6), hat); c.hull((0, 46, 0), drum(1.2, 8.6, 12), 'cloth' if hat != 'cloth' else 'linen')
    arm = lambda x, *p: (c.tube([(9 * x, 26, 1), *p], [3.4 * big, 2.6 * big], coat if hold != 'hammer' else 'skin'), c.blob(p[-1], 2.7, 'skin'))
    if hold == 'scroll': arm(-1, (-11, 20, 6), (-5, 21, 11)); arm(1, (11, 20, 6), (6, 24, 11)); c.hull((0, 24, 13), slab(7, 5.6, .7), 'linen'); [c.dot((0, 27 - 2.6 * k, 14), 8 - k % 2 * 3, 1, hexc('7c6c78')) for k in range(3)]
    elif hold == 'hammer': arm(-1, (-14, 20, 4), (-10, 15, 9)); arm(1, (15, 24, 4), (16, 32, 8)); c.tube([(16, 25, 9), (16.6, 44, 8)], [1.3], 'bark'); c.hull((16.6, 46, 8), slab(6.4, 3.4, 3.4), 'stone')
    else: arm(-1, (-12, 20, 5), (-8, 16, 9)); arm(1, (13, 21, 4), (17, 27, 8)); c.blob((17.4, 31.6, 8), 3.4, 'roof'); c.dot((17.4, 35, 8), 1, 2, hexc('3c6c48'))
    return done(c)


def crowns(s, spots, tint, seed):
    c = canvas(340, 130, 0)
    for x, y, z, q in spots: c.blob((x, y, z), (q, q * .7, q), 'deep')
    img, ox, oy = done(c); m = img[..., 3] > 0; n = noise(*img.shape[:2], 7, 2, seed); img[m & (n > .56), :3] = (img[m & (n > .56), :3] * .78).astype(np.uint8); s.sprite(img, ox, oy, 320, 168, tint=np.array(tint))


def highbough():
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); yy, xx = yy // 2 * 2, xx // 2 * 2; r = np.random.default_rng(9)
    s.a[:] = ramp(yy / 300, [(0, '1c2454'), (.4, '3c4888'), (.72, '9c6c98'), (.95, 'e89c80'), (1, 'f0b48c')]).clip(0, 1)
    for _ in range(60): x, y = int(r.uniform(0, 640)) // 2 * 2, int(r.uniform(0, 150)) // 2 * 2; s.a[y:y + 2, x:x + 2] = hx('dce8ff') * r.uniform(.55, 1)
    s.glow(320, 262, 560, 130, 'ff9c78', .4)
    for k, (y0, col) in enumerate(((246, '5c5080'), (264, '3c4870'), (284, '28405c'))):
        n = noise(480, 640, 60 - 10 * k, 3, 40 + k)[:1].repeat(480, 0); s.a[yy > y0 - 26 * np.abs(np.sin(xx / (38 - 7 * k) + 2 * k)) * (.6 + n)] = hx(col)
    far = np.array([.62, .6, .8])                                              # houses on other trees, a bridge leads there
    for x, y, q in ((214, 206, 14), (424, 196, 15)):
        c = Canvas(70, 130, 35, 60, yaw=0, pitch=9); c.tube([(0, -60, -6), (0, 0, -4)], [7, 5], 'bark'); c.hull((0, 0, 0), drum(2, q + 8, 14), 'bark'); c.hull((0, q * .7, 0), drum(q * .7, q, 12), 'wall'); chart.roof(c, 0, q * 1.4, 0, q + 3, q + 3, q, 'green'); c.hull((2, q * .7, q), slab(3, 3.4, 1), 'lamp')
        img, ox, oy = done(c); s.sprite(img, ox, oy, x, y, tint=far); s.glow(x + 4, y - 20, 70, 60, 'ffc060', .35)
    for x in range(250, 392, 2):                                              # it hangs between them
        t = (x - 250) / 140; y = int(202 - 6 * t + 34 * t * (1 - t)) // 2 * 2; s.a[y:y + 6, x:x + 2] = hx('4c3c5c' if x // 4 % 3 else '342c4c'); s.a[y - 16:y - 14, x:x + 2] = hx('4c3c5c')
        if x % 14 == 0: s.a[y - 16:y, x:x + 2] = hx('4c3c5c')
    c = Canvas(340, 230, 170, 40, yaw=0, pitch=9)                              # the platform between two trunks
    for x in (-154, 160): c.tube([(x, -60, -34), (x + 3, 190, -34)], [21, 16], 'bark')
    for a, b in (((-152, 100, -34), (-90, 150, -26)), ((160, 96, -34), (96, 146, -26)), ((-152, 120, -34), (-172, 160, -30))): c.tube([a, b], [9, 5], 'bark', new=False)
    c.hull((0, 6, 0), slab(176, 3, 28), 'bark')
    for x in range(-171, 176, 9): c.hull((x, 9.6, 0), slab(4, .9, 29, .4), 'wall')
    for x in range(-160, 170, 20): c.hull((x, 21, -27), slab(1.6, 12, 1.6), 'bark')
    for y in (21, 31): c.tube([(-162, y, -27), (162, y, -27)], [1.4], 'bark')
    img, ox, oy = done(c); s.sprite(img, ox, oy, 320, 326, tint=np.array([.8, .72, .86]))
    lit = np.array([.96, .9, .96])
    stand(s, stall(), DOOR[0] - 12, 300, tint=lit); stand(s, board(), DOOR[1] - 14, 292, tint=lit); stand(s, forge(), DOOR[2] + 28, 298, tint=lit)
    crowns(s, ((-168, 60, 0, 34), (-138, 76, -8, 28), (-104, 72, 0, 24), (-74, 80, -6, 18), (-40, 86, 0, 14), (168, 62, 0, 34), (136, 78, -6, 27), (104, 76, 0, 22), (76, 82, 0, 16), (30, 90, 0, 14), (-4, 90, 0, 16), (56, 88, 0, 16)), (.72, .76, .92), 5)
    for x, y in ((226, 116), (436, 104)):                                      # lanterns hang from the crowns
        s.a[:y - 8, x:x + 2] = hx('342c4c'); s.a[y - 10:y + 12, x - 8:x + 10] = hx('342c3c'); s.a[y - 6:y + 8, x - 4:x + 6] = hx('ffe0a0'); s.glow(x, y, 190, 170, 'ffb050', .32)
    s.glow(DOOR[0], 250, 230, 150, 'ffb860', .16); s.glow(DOOR[2] + 52, 268, 170, 150, 'ff8838', .3)
    dark(s, 330, 384, .13); return s


def aboard():
    """While the village is locked its people live in the galley: the empty room, and below it the same three."""
    from galley import kitchen
    im = Image.fromarray((np.clip(stage.finely(lambda: kitchen(None)).a, 0, 1) * 255).round().astype(np.uint8)).convert('RGBA')
    old = Image.open(f'{chart.ART}/../assets/village_highbough.png').convert('RGBA'); all = Image.new('RGBA', old.size); all.paste(im); all.paste(old.crop((0, 480, *old.size)), (0, 480))
    path = f'{chart.ART}/../assets/village_aboard.png'; all.quantize(256, method=2, dither=Image.Dither.NONE).save(path, optimize=True); print(os.path.getsize(path) // 1024, 'KB')


def box():
    """The village in the fallen box: the quay as it is in town_freshbox, and below it three Smalls, as large as the people of Highbough."""
    import smalls, story_spoon
    im = Image.fromarray((np.clip(stage.finely(story_spoon.port_).a, 0, 1) * 255).round().astype(np.uint8)).convert('RGBA')
    all = Image.new('RGBA', (640, 480 + 2 * CELL[1])); all.paste(im)
    for i, (who, tall) in enumerate((('c', 58), ('old', 53), ('d', 55))):     # trader, quests, smith
        raster.FINE = 2                                                         # the picture is done, and nothing comes after them
        at = lambda k: (lambda a: a.crop(a.getbbox()))(Image.fromarray(np.asarray(smalls.draw(smalls.REST | dict(who=who, k=k))[0])))
        k = 1.; tall *= 2
        for _ in range(4): k *= tall / at(k).height
        p = at(k); p = p.transpose(Image.FLIP_LEFT_RIGHT) if i == 0 else p        # the trader turns to the others
        all.paste(p, (2 * i * CELL[0] + (2 * CELL[0] - p.width) // 2, 480 + 2 * CELL[1] - 4 - p.height), p)
        print(who, p.size, round(k, 2))
    path = f'{chart.ART}/../assets/village_box.png'; all.quantize(256, method=2, dither=Image.Dither.NONE).save(path, optimize=True); print(os.path.getsize(path) // 1024, 'KB')
    see = im.copy()
    for i, x in enumerate(PEOPLE): p = all.crop((2 * i * CELL[0], 480, 2 * (i + 1) * CELL[0], 480 + 2 * CELL[1])); see.paste(p, (x - CELL[0], FEET - 2 * CELL[1] + 10), p)
    see.resize((1280, 960), 0).save('/tmp/village_box.png'); all.resize((1280, all.height * 4), 0).save('/tmp/village_box_sheet.png')


if __name__ == '__main__':
    if sys.argv[1:] == ['aboard']: aboard(); sys.exit()
    if sys.argv[1:] == ['box']: box(); sys.exit()
    im = Image.fromarray((np.clip(stage.finely(highbough).a, 0, 1) * 255).round().astype(np.uint8)).convert('RGBA')
    all = Image.new('RGBA', (640, 480 + 2 * CELL[1])); all.paste(im)
    with raster.fine(2): people = (someone('green', 'linen', 'ginger', 'ginger', 'cloth'), someone('blue', 'blue', 'hair', 'hair', hold='scroll'), someone('linen', 'leather', 'bark', 'bark', hold='hammer', big=1.16))
    for i, who in enumerate(people): all.paste(Image.fromarray(np.asarray(who[0])), (2 * i * CELL[0], 480))
    path = f'{chart.ART}/../assets/village_highbough.png'; all.quantize(256, method=2, dither=Image.Dither.NONE).save(path, optimize=True); print(os.path.getsize(path) // 1024, 'KB')
    see = im.copy()
    for i, x in enumerate(PEOPLE): p = all.crop((2 * i * CELL[0], 480, 2 * (i + 1) * CELL[0], 480 + 2 * CELL[1])); see.paste(p, (x - CELL[0], FEET - 2 * CELL[1] + 10), p)
    see.resize((1280, 960), 0).save('/tmp/village.png')
    open(f'{chart.ART}/../villageart.go', 'w').write(f'''// Code generated by art/village.py. DO NOT EDIT.

package main

// The people of the village stand below its picture, one cell for each.
const (
	personW, personH = {CELL[0]}, {CELL[1]}
	personFeet = {FEET} // on the screen
)

// personAt is where each of them stands on the screen.
var personAt = [...]float32{{{', '.join(map(str, PEOPLE))}}}
''')
