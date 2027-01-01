"""Draws who helps on the wall during an ambush: python3 art/ambush.py  writes assets/ambush_folk.png and ambushart.go

One row for each helper, looking to the right, where the foes come from: standing, getting ready and doing it. Below them
lies what flies through the air."""
import os
import numpy as np
from PIL import Image
import map as chart
from clock import drum
from raster import Canvas, fine, hexc, rot, slab
from village import MATS

R = lambda *c: [hexc(x) for x in c]
MATS = MATS | {'hop': (R('1c4038', '2c7050', '58a85c', 'a0d86c', 'e4f8a0'), .2), 'belly': (R('8c7c54', 'd0c084', 'f4ecb8', 'fffce0'), .1), 'pink': (R('8c4458', 'd87c88', 'f8b4ac', 'ffdcd0'), .1),
               'soup': (R('8c3c1c', 'd87028', 'f8a840', 'ffe08c'), .3), 'tin': (R('343c54', '64708c', 'a0acbc', 'e0e8f0'), .6), 'pebble': (R('343448', '64647c', '9c9cac', 'd4d4dc'), .2)}
CELL = (76, 84); KEYS = ('lookout', 'trader', 'hopper', 'smith', 'miller', 'baby')
INK = hexc('241c2c')


def canvas(yaw=30): return Canvas(*CELL, CELL[0] / 2, 6, yaw=-yaw, pitch=9)


def done(c): return c.finish(MATS, front=1)[0]


def folk(coat, apron, hair, beard=None, hat=None, long=1., big=1., bare=False, t=0, tool=None):
    """Somebody from the village. t is 0 while they wait, 1 with the arm back and 2 when it is out."""
    c = canvas(); lean = (0, -5, 7)[t]; c.world = rot('z', -lean); dy = (0, -1, 1)[t]
    for x in (-3.4, 3.4): c.tube([(x, 1, 0), (x, 10, 0)], [2.8, 3], 'bark'); c.blob((x, 1.6, 1.6), (3.2, 2, 4.2), 'leather')
    c.hull((0, 19, 0), drum(10, 10 * big, 12, 7.4 * big), coat); c.hull((0, 16.6, 8.2 * big), slab(5.6, 8.4, 1.4, 1.6), apron)
    y = 36.4 + dy; c.blob((0, y, 0), (8.8, 8.6, 8.6), 'skin'); c.blob((0, y - 1.8, 8.6), (1.9, 1.7, 1.6), 'skin')
    for x in (-1, 1): c.dot((3.2 * x, y + 1, 8.8), 2, 3 if t < 2 else 2, INK)
    if beard: c.blob((0, y - 6, 6.2), (6.6, 6 * long, 3.6), beard); c.tube([(-3.6, y - 3.4, 9), (0, y - 4, 10), (3.6, y - 3.4, 9)], [1.2, 1.6, 1.2], beard)
    elif t == 2: c.dot((0, y - 4, 8.8), 3, 3, hexc('7c2c38'))
    c.blob((0, y + 4.6, -2.4), (9.6, 6.4, 8.6), hair)
    for x in (-1, 1): c.blob((8 * x, y - .4, -1), (2.2, 4.4, 4), hair, new=False)
    if hat: c.hull((0, y + 7.6, 0), drum(1.3, 14, 16), hat); c.hull((0, y + 12.6, 0), drum(4.6, 8, 12, 6), hat); c.hull((0, y + 9.6, 0), drum(1.2, 8.6, 12), 'cloth' if hat != 'cloth' else 'linen')
    skin = 'skin' if bare else coat
    def arm(x, elbow, hand): c.tube([(9 * x, 26, 1), elbow, hand], [3.4 * big, 2.6 * big], skin); c.blob(hand, 2.7, 'skin')
    arm(-1, *(((-12, 20, 5), (-7, 16, 9)), ((-13, 24, 6), (-8, 28, 12)), ((-14, 20, 0), (-13, 13, 4)))[t])
    hand = ((17, 27, 8), (12, 42, -8), (21, 33, 15))[t]; arm(1, ((13, 21, 4), (17, 32, -5), (15, 27, 9))[t], hand)
    if tool: tool(c, np.array(hand, float), t)
    return done(c)


def sling(c, h, t):
    c.tube([h - (0, 4, 0), h + (0, 5, 0)], [1.3], 'bark'); [c.tube([h + (0, 5, 0), h + (3.4 * s, 11, 0)], [1.1, .9], 'bark', new=False) for s in (-1, 1)]
    q = h + ((0, 8, 3), (-6, 6, -7), (0, 10, 3))[t]; [c.tube([h + (3.4 * s, 11, 0), q], [.6], 'cloth') for s in (-1, 1)]
    if t == 1: c.blob(q, 2.6, 'pebble')


def apple(c, h, t):
    if t < 2: c.blob(h + (0, 4.6, 0), 3.6, 'roof'); c.dot(h + (0, 8, 0), 1, 2, hexc('3c6c48'))


def hammer(c, h, t):
    d = np.array(((.1, 1, 0), (-.5, .9, -.2), (.35, -.9, .2))[t]); d /= np.linalg.norm(d); c.tube([h - d * 5, h + d * 14], [1.3], 'bark'); c.hull(h + d * 16, slab(6.4, 3.4, 3.4), 'stone')


def bowl(c, h, t):
    if t < 2: c.hull(h + (0, 4, 0), drum(2.8, 3.6, 12, 6), 'wall'); c.blob(h + (0, 6.8, 0), (5, 1, 5), 'soup')
    if t == 0: c.tube([h + (1, 7, 0), h + (5, 14, 0)], [.8], 'bark')


def hopper(t):
    """The tiny one that is always there first."""
    c = canvas(34); y = (0, -3, 13)[t]; wide = (1, 1.14, .9)[t]; tall = (1, .8, 1.16)[t]
    c.blob((0, 13 * tall + y, 0), (13 * wide, 12 * tall, 12 * wide), 'hop'); c.blob((0, 10 * tall + y, 6), (9 * wide, 8 * tall, 7 * wide), 'belly')
    for s in (-1, 1):
        c.blob((6.4 * s, 23 * tall + y, 5), (4.8, 5, 4.6), 'hop'); c.blob((6.6 * s, 23.4 * tall + y, 8), (3.2, 3.6, 2.4), 'linen'); c.dot((7 * s, 23 * tall + y, 11), 2, 3, INK)
        c.tube([(11 * s, 8 + y, -2), (15 * s, 12 + y * .6, -4), (13 * s, 1 + y * (.4 if t == 2 else 0), 3)], [3.6, 2.6, 2], 'hop'); c.blob((14 * s, 1.2 + y * (.3 if t == 2 else 0), 5), (3.4, 1.6, 4.6), 'hop')
    c.tube([(-4, 14 * tall + y, 12), (0, 12.6 * tall + y, 13), (4, 14 * tall + y, 12)], [.8], 'deep'); return done(c)


def baby(t):
    """The baby of the smith and the largest pot of the village."""
    c = canvas(24); up = (0, 5, 0)[t]
    c.hull((0, 8, 0), drum(8, 8.6, 12, 7), 'linen'); c.blob((0, 21, 0), (9.6, 9, 9), 'pink'); c.blob((0, 19.4, 9), 1.5, 'pink'); [c.dot((3.6 * s, 21.6, 9), 2, 3, INK) for s in (-1, 1)]; c.blob((0, 16.6, 8.8), (2.8, (1, 1, 2.2)[t], 1), 'cloth')
    c.tube([(0, 29, 2), (1, 33, 3), (4, 33, 4)], [1.3, .7], 'ginger'); [c.blob((9 * s, 20.6, 0), (2, 2.6, 2), 'pink') for s in (-1, 1)]
    c.hull((15, 6, 9), drum(6, 9, 16, 8), 'tin'); c.hull((15, 12, 9), drum(1, 9.8, 16), 'tin')
    for s, h in ((1, (15, 16 + 14 * (t == 1) + 3 * (t == 0), 11)), (-1, (-9, 16 + up, 10))): c.tube([(7.4 * s, 13, 2), (np.sign(s) * 11, 13 + up * .5, 6), h], [2.6, 2], 'linen'); c.blob(h, 2.4, 'pink')
    h = np.array((15, 16 + 14 * (t == 1) + 3 * (t == 0), 11)); c.tube([h, h + ((6, 8, 0), (-3, 12, 0), (5, -3, 2))[t]], [1, .9], 'wall'); c.blob(h + ((7, 9, 0), (-3.4, 13, 0), (6, -3.6, 2))[t], (2.6, 3.4, 1.6), 'wall'); return done(c)


FOLK = dict(lookout=lambda t: folk('blue', 'blue', 'hair', 'hair', long=1.3, t=t, tool=sling), trader=lambda t: folk('green', 'linen', 'ginger', 'ginger', 'cloth', t=t, tool=apple), hopper=hopper,
            smith=lambda t: folk('linen', 'leather', 'bark', 'bark', big=1.16, bare=True, t=t, tool=hammer), miller=lambda t: folk('flour', 'wall', 'flour', None, 'flour', t=t, tool=bowl), baby=baby)


def thing(paint):
    c = Canvas(24, 24, 12, 12, yaw=20, pitch=16); paint(c); return done(c)


THINGS = (lambda c: c.blob((0, 0, 0), 4, 'pebble'), lambda c: (c.blob((0, 0, 0), 5, 'roof'), c.dot((0, 5, 0), 1, 3, hexc('3c6c48'))), lambda c: (c.hull((0, 0, 0), drum(3.4, 4, 12, 7.4), 'wall'), c.blob((0, 3.6, 0), (6.2, 1.2, 6.2), 'soup')))

if __name__ == '__main__':
    w, h = CELL; sheet = Image.new('RGBA', (6 * w, 2 * len(KEYS) * h + 48)); light = []
    with fine(2):
        for i, k in enumerate(KEYS):
            for t in range(3): sheet.paste(Image.fromarray(np.asarray(FOLK[k](t))), (2 * t * w, 2 * i * h))
        for i, paint in enumerate(THINGS): sheet.paste(Image.fromarray(np.asarray(thing(paint))), (48 * i, 2 * len(KEYS) * h))
    path = f'{chart.ART}/../assets/ambush_folk.png'; sheet.quantize(200, dither=Image.Dither.NONE).save(path, optimize=True); print(os.path.getsize(path) // 1024, 'KB')
    see = Image.new('RGBA', sheet.size, '#50507c'); see.alpha_composite(sheet); see.resize((sheet.width * 2, sheet.height * 2), 0).save('/tmp/art/folk.png')
    open(f'{chart.ART}/../ambushart.go', 'w').write(f'''// Code generated by art/ambush.py. DO NOT EDIT.

package main

// Who helps on the wall: one row for each, with standing, getting ready and doing it.
const (
	folkW, folkH = {w}, {h}
	folkFeet     = 6 // rows below them
	thingSize    = 24
)

// folkRows is in which row a helper stands.
var folkRows = map[string]int{{{', '.join(f'"{k}": {i}' for i, k in enumerate(KEYS))}}}
''')
