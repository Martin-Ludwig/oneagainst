"""Paints the equipment, the gems and the material into assets/gear.png. Run
from anywhere: python3 art/gear.py

The sheet: the pieces in the order of core.Pieces. Below them a row with the
empty socket, scrap and the cut gems in the order of core.Gems, and under the
gems the raw ones. The places are repeated in gear.go.
"""
import os
import numpy as np
from PIL import Image
import hero
from raster import Canvas, hexc, slab

HERE = os.path.dirname(os.path.abspath(__file__))
ramp = lambda *c: [hexc(x) for x in c]
GEMS = {'amber': ramp('7a3208', 'c8641a', 'ffa437', 'ffd070', 'fff3c4'), 'ruby': ramp('5a0c1c', 'a81a28', 'f03a30', 'ff7a62', 'ffd8c4'),
        'tiger': ramp('3a1c10', '6a3a1c', '9a6228', 'c98a3a', 'e8b860'), 'moon': ramp('17504e', '35938a', '7fe0c3', 'b8f5de', 'f4fffa'),
        'sapphire': ramp('101c5c', '2444b0', '4a80f0', '90c0ff', 'e8f6ff'),
        'opal': ramp('4c2a78', '9a5cc8', 'f08cc8', '9cf0e4', 'ffffff'),
        'none': ramp('1c1626', '282036', '342a46', '443858', '5a4c70')}
MATS = dict(hero.MATS, silver=(ramp('3c3a54', '6a6a8a', 'a4a6c0', 'd8dae6', 'ffffff'), .6),
            leather=(ramp('2c1620', '56282c', '8a4634', 'b86c44', 'e0a068'), .2), cloth=(ramp('161c40', '243666', '34568f', '4f84ba', '94c8e2'), .15))
MATS |= {name: (colors, .7) for name, colors in GEMS.items()}
circle = lambda n: np.linspace(0, 2 * np.pi, n)

def stone(c, gem, cy, z, w, h):
    """A cut gem: eight facets around a flat top."""
    ts = np.arange(8) * np.pi / 4 + np.pi / 8
    o = [(w * np.cos(t), cy + h * np.sin(t), z) for t in ts]
    i = [(w * .55 * np.cos(t), cy + h * .55 * np.sin(t), z + 3) for t in ts]
    c.new()
    for k in range(8):
        t, j = (k + 1) * np.pi / 4, (k + 1) % 8
        c.poly([o[k], o[j], i[j], i[k]], gem, normal=(np.cos(t) * .9, np.sin(t) * .9, .35), new=False)
    c.poly(i, gem, normal=(.35, .55, .75), new=False)
    if gem == 'tiger':  # the slit of an eye, or it looks like an amber
        for y in range(-5, 6): c.dot((0, cy + y, z + 5), 2 if abs(y) < 4 else 1, 1, hexc('2a100c'))

def weapon():
    """A sword from the lower left to the upper right."""
    c = Canvas(78, 84, 39, 42, yaw=0, pitch=0)
    a = np.radians(-45)
    at = lambda x, y, z: (x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), z)  # y runs along the blade
    for s in (-1, 1):
        c.poly([at(0, -12, 3), at(s * 5, -12, 0), at(s * 5, 34, 0), at(0, 44, 2)], 'steel', normal=(s * .8 + .2, .5 if s < 0 else -.2, .5))
    c.tube([at(-13, -14, 2), at(0, -12, 4), at(13, -14, 2)], [2.6, 3.4, 2.6], 'trim')
    for s in (-1, 1): c.blob(at(s * 14, -14, 2), 3.4, 'trim')
    c.tube([at(0, -15, 1), at(0, -30, 1)], [2.8, 2.6], 'grip')
    for k in range(4): c.tube([at(-2.6, -18 - k * 3.4, 3), at(2.6, -19.6 - k * 3.4, 3)], [.8, .8], 'leather')
    c.blob(at(0, -34, 2), 4.6, 'trim')
    return c.finish(MATS, 1)[0]

def gloves():
    c = Canvas(78, 84, 39, 40, yaw=0, pitch=0)
    for x, s, z in ((-13, -1, -14), (12, 1, 8)):
        c.tube([(x, -30, z), (x, -8, z)], [11.5, 8.5], 'leather')  # the cuff, wide at the arm
        c.tube([(x - 11, -31, z + 6), (x, -33, z + 11), (x + 11, -31, z + 6)], [2.4] * 3, 'trim')
        c.tube([(x - 8, -9, z + 4), (x, -11, z + 8.5), (x + 8, -9, z + 4)], [1.8] * 3, 'trim')
        c.blob((x, 3, z), (11, 13, 7), 'leather')
        for k, l in enumerate((20, 24, 23, 18)):
            u = x + (-8 + k * 5.3) * s
            c.tube([(u, 8, z + 3), (u, l, z + 4), (u, l + 3, z + 3)], [3.2, 3.1, 2.8], 'leather')
        c.tube([(x - 9 * s, -3, z + 4), (x - 14 * s, 5, z + 5), (x - 14 * s, 12, z + 5)], [3.8, 3.6, 3.2], 'leather')
        c.new(); c.poly([(x - 6, -2, z + 9), (x + 6, -2, z + 9), (x + 7, 8, z + 9), (x, 11, z + 9), (x - 7, 8, z + 9)], 'grip', normal=(.2, .8, .5), new=False)
    return c.finish(MATS, 1)[0]

def armor():
    c = Canvas(78, 84, 39, 42, yaw=0, pitch=0)
    c.hull((0, 6, 0), slab(20, 20, 11, 9), 'steel')
    c.tube([(-9, 26, -5), (0, 24, -7), (9, 26, -5)], [2.6] * 3, 'cloth')
    c.tube([(0, -6, 0), (0, -18, 0)], [17, 16], 'steel')
    for s in (-1, 1):
        c.poly([(s * .5, 20, 13), (s * 15, 19, 11), (s * 17, 4, 11), (s * .5, -3, 15)], 'steel', normal=(s * .45 + .1, .45, .7))
        for k, y in enumerate((20, 13, 7)): c.blob((s * (22 + k * 1.4), y, 3 - k * 2), (9.5 - k, 7, 9), 'steel')
        c.tube([(s * 16, 24, 6), (s * 26, 22, 10), (s * 32, 14, 6)], [1.5] * 3, 'trim')
        c.poly([(s, -24, 9), (s * 18, -24, 8), (s * 20, -37, 8), (s * 3, -39, 9)], 'cloth', normal=(s * .3 + .2, .3, .7))
    c.tube([(0, 20, 14), (0, 4, 17), (0, -18, 17)], [1.4] * 3, 'trim')
    c.tube([(-18, -21, 5), (0, -23, 17), (18, -21, 5)], [3] * 3, 'leather')
    c.blob((0, -23, 20), (4.5, 4, 2), 'trim')
    c.tube([(-13, 27, 6), (-6, 21, 14), (0, 19, 15), (6, 21, 14), (13, 27, 6)], [1.9] * 5, 'trim')
    return c.finish(MATS, 1)[0]

def amulet():
    """A plain disc on a chain. The gem set in it is shown next to it."""
    c = Canvas(78, 84, 39, 42, yaw=0, pitch=0)
    for k, t in enumerate(np.linspace(-2.55, 2.55, 34)):
        c.blob((28 * np.sin(t), 14 + 24 * np.cos(t), 0), 2.3 if k % 2 else 1.5, 'trim')
    c.tube([(0, -6, 2), (0, -10, 2)], [2.6, 2.6], 'trim')
    c.tube([(13 * np.cos(t), -23 + 13 * np.sin(t), 2) for t in circle(40)], [3, 3], 'trim')
    c.blob((0, -23, 0), (11.5, 11.5, 4), 'silver')
    star = [(r * np.sin(t), -23 + r * np.cos(t), 7) for t, r in zip(np.arange(8) * np.pi / 4, (9, 2.6) * 4)]
    c.new()
    for k in range(8):
        t = (k + .5) * np.pi / 4
        c.poly([(0, -23, 9), star[k], star[(k + 1) % 8]], 'trim', normal=(np.sin(t) * .6, np.cos(t) * .6, .5), new=False)
    return c.finish(MATS, 1)[0]

def cut(gem):
    c = Canvas(24, 24, 12, 12, yaw=0, pitch=0)
    stone(c, gem, 0, 0, 10, 9)
    return c.finish(MATS, 1)[0]

def raw(gem):
    """Uncut splinters."""
    c = Canvas(24, 24, 12, 4, yaw=0, pitch=0)
    for x, h, lean in ((-5, 8, -3), (5, 10, 3), (0, 15, 0)):
        c.new()
        c.poly([(x - 3, 0, h), (x, -2, h + 1), (x + lean, h, h)], gem, normal=(-.7, .3, .6), new=False)
        c.poly([(x, -2, h + 1), (x + 3.5, 0, h), (x + lean, h, h)], gem, normal=(.8, -.2, .4), new=False)
    return c.finish(MATS, 1)[0]

def scrap():
    c = Canvas(24, 24, 12, 6, yaw=0, pitch=0)
    c.tube([(-8, 0, 0), (7, 3, 0)], [2.6, 2.6], 'silver')
    c.tube([(-5, 8, 3), (6, -1, 3)], [2.2, 2.2], 'silver')
    c.tube([(3 + 4 * np.cos(t), 8 + 4 * np.sin(t), 5) for t in circle(16)], [1.6, 1.6], 'silver')
    return c.finish(MATS, 1)[0]

sheet = np.zeros((132, 360, 4), np.uint8)
def put(img, x, y): sheet[y:y + img.shape[0], x:x + img.shape[1]] = img
for i, piece in enumerate((weapon, gloves, amulet, armor)): put(piece(), i * 80, 0)
put(cut('none'), 0, 84)
put(scrap(), 24, 84)
for i, gem in enumerate(list(GEMS)[:-1]):
    put(cut(gem), 48 + i * 24, 84)
    put(raw(gem), 48 + i * 24, 108)
Image.fromarray(sheet, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'gear.png'), optimize=True)
