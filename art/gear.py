"""Paints the equipment, the gems and the material into assets/gear.png. Run
from anywhere: python3 art/gear.py

The sheet: the pieces in the order of core.Pieces and the heads of the heroes. Below them a row with the
empty socket, scrap and the cut gems in the order of core.Gems, and under the
gems the raw ones, under the scrap a Star Crumb. The places are repeated in gear.go.
"""
import os
import numpy as np
from PIL import Image
import acts, champion, raster
from raster import Canvas, hexc, slab
from tin import cube

HERE = os.path.dirname(os.path.abspath(__file__))
ramp = lambda *c: [hexc(x) for x in c]
GEMS = {'amber': ramp('7a3208', 'c8641a', 'ffa437', 'ffd070', 'fff3c4'), 'ruby': ramp('5a0c1c', 'a81a28', 'f03a30', 'ff7a62', 'ffd8c4'),
        'tiger': ramp('3a1c10', '6a3a1c', '9a6228', 'c98a3a', 'e8b860'), 'moon': ramp('17504e', '35938a', '7fe0c3', 'b8f5de', 'f4fffa'),
        'sapphire': ramp('101c5c', '2444b0', '4a80f0', '90c0ff', 'e8f6ff'),
        'opal': ramp('4c2a78', '9a5cc8', 'f08cc8', '9cf0e4', 'ffffff'),
        'onyx': ramp('0e0c1c', '241e3c', '483c70', '8c7cc0', 'e8e0ff'),
        'glass': ramp('184860', '2c88a0', '6cd8e4', 'f8b4dc', 'ffffff'),
        'amethyst': ramp('34105c', '6c28a8', 'b455e6', 'dc9cfc', 'fcecff'),
        'moss': ramp('12342c', '2c6c48', '6cb45c', 'c4e8b0', 'f4fff0'), 'flint': ramp('1c1c28', '3c3c50', '6c6c84', 'a8a4b4', 'ffe0a0'),
        'aqua': ramp('14506c', '2c98b4', '68dce0', 'b8f8f4', 'ffffff'), 'topaz': ramp('7c4c0c', 'd09418', 'ffdc3c', 'fff4a0', 'ffffff'),
        'chalk': ramp('6c7088', 'a8b0c0', 'dce4ec', 'f8fcff', 'ffffff'), 'carnelian': ramp('5c1814', 'a83420', 'e46838', 'ffa468', 'ffe0c0'),
        'slate': ramp('141c2c', '2c3c54', '50688c', '88a4c4', 'd4e8f8'),
        'selenite': ramp('585070', '9890b0', 'd8d0e4', 'fcf4e4', 'ffffff'), 'lapis': ramp('0c1448', '1c3088', '3450c8', '7088ec', 'ffe08c'),
        'pearl': ramp('78607c', 'b8a0b0', 'e8d4d8', 'e0f4f0', 'ffffff'),
        'crystal': ramp('5878a8', '94bcdc', 'd4f0fc', 'ffffff', 'ffffff'), 'coral': ramp('7c2418', 'c84c28', 'f8844c', 'ffb888', 'fff0e0'),
        'citrine': ramp('705010', 'b8941c', 'f0dc50', 'fcf8a4', 'ffffff'),
        'sunstone': ramp('5c1c3c', 'c84c5c', 'ff9c58', 'ffe088', 'ffffff'), 'agate': ramp('402c5c', '8c5c94', 'f0dce8', '94c4c8', 'fffcf4'),
        'quartz': ramp('6c6474', 'b4a8ac', 'ece4dc', 'fffcf4', 'ffffff'), 'tanzanite': ramp('2c2054', '5444a0', '7c70d4', 'b8a4ec', 'f0ecff'),
        'garnet': ramp('3c0818', '7c1830', 'b83848', 'ec7c70', 'ffd8c8'),
        'rose': ramp('6c3c5c', 'b87494', 'f0b0c0', 'ffdce0', 'ffffff'), 'jasper': ramp('381c18', '703820', 'ac6830', 'dca45c', 'f8dca0'),
        'fluorite': ramp('20504c', '3c8c80', '78c8ac', 'b8f0cc', 'ffffff'),
        'malachite': ramp('0c3c34', '146450', '2c9c74', '70d0a0', 'd8fce4'), 'jade': ramp('34604c', '5c9474', '88bc90', 'b4dcac', 'e8fcdc'),
        'turquoise': ramp('0c4454', '18808c', '34b4b4', '5cc8c0', '90e4d8'), 'larimar': ramp('2c6ca4', '58a4d4', '74bce4', '9cd4f0', 'd4f0fc'),
        'spinel': ramp('28104c', '5c2488', '9844c0', 'b868dc', 'e0a4f4'),
        'linarite': ramp('08103c', '101c78', '1c38bc', '3c68e4', '8cb4fc'),
        'peridot': ramp('24400c', '4c7c14', '88b824', 'c4e858', 'f8ffb8'), 'ametrine': ramp('30144c', '5c2c94', '9058cc', 'c498f0', 'f4e4ff'), 'howlite': ramp('747088', 'aca8b8', 'dcdae0', 'f8f8f8', 'ffffff'), 'zircon': ramp('54405c', 'a08494', 'e0bc9c', 'f8dcb0', 'fff4d8'),
        'pyrite': ramp('4c3818', '8c6c28', 'd0a83c', 'f4dc7c', 'fffcd8'), 'calcite': ramp('8c5c34', 'd09c5c', 'f4cc90', 'fcecc4', 'ffffff'), 'celestine': ramp('4c6c94', '84a8cc', 'b4d4ec', 'dcf0fc', 'ffffff'),
        'talc': ramp('5c746c', '94b0a0', 'c4d8c4', 'e4f0e0', 'fcfff8'), 'sodalite': ramp('101c4c', '20347c', '3450a4', '6c84c8', 'f4f4fc'),
        'none': ramp('1c1626', '282036', '342a46', '443858', '5a4c70')}
GEMS = {k: v for k, v in GEMS.items() if k != 'none'} | acts.merged('GEMS') | {'none': GEMS['none']}
MATS = dict(champion.MATS, groove=(ramp('2c3454', '4c5a80', '7484a8'), .2), silver=(ramp('3c3a54', '6a6a8a', 'a4a6c0', 'd8dae6', 'ffffff'), .6),
            copper=(ramp('2c4c44', '4c7c68', '6cac88', 'a4d8a8', 'd8f4c8'), .2),
            leather=(ramp('2c1620', '56282c', '8a4634', 'b86c44', 'e0a068'), .2), cloth=(ramp('161c40', '243666', '34568f', '4f84ba', '94c8e2'), .15))
MATS |= {name: (colors, {'turquoise': .35, 'larimar': .35, 'spinel': .8, 'linarite': .9, 'peridot': .8, 'ametrine': .8, 'howlite': .3, 'zircon': .4, **acts.merged('SHINE')}.get(name, .7)) for name, colors in GEMS.items()} | {'golden half': (ramp('6c3c0c', 'b87418', 'f0b038', 'fcdc80', 'fffce0'), .8)}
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
    """A dagger from the lower left to the upper right: a broad leaf with a groove, horns and a pommel."""
    c = Canvas(78, 84, 39, 42, yaw=0, pitch=0)
    a = np.radians(-45)
    at = lambda x, y, z=0: (x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), z)  # y runs along the blade
    prof = [(-10, 5.4), (8, 8.8), (20, 7.4), (42, 0)]
    for s in (-1, 1):
        c.new()
        for (y0, w0), (y1, w1) in zip(prof, prof[1:]): c.poly([at(s * w0, y0, 0), at(0, y0, 2), at(0, y1, 2)] + [at(s * w1, y1, 0)] * (w1 > 0), 'steel', normal=(s * .8 + .2, .5 if s < 0 else -.2, .5), new=False)
    c.tube([at(0, -7, 3), at(0, 24, 3)], [1.5, .8], 'groove')
    c.tube([at(-15, -7, 2), at(-9, -12, 3), at(0, -12.6, 4), at(9, -12, 3), at(15, -7, 2)], [1.6, 2.8, 3.6, 2.8, 1.6], 'trim')
    c.tube([at(0, -15, 1), at(0, -29, 1)], [3.2, 2.9], 'grip')
    for k in range(4): c.tube([at(-3, -18 - k * 3.4, 3), at(3, -19.6 - k * 3.4, 3)], [.8, .8], 'leather')
    c.blob(at(0, -33, 2), 5, 'trim')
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

def shoes():
    """A pair of old ankle boots, one a little behind the other, with loose laces."""
    c = Canvas(78, 84, 39, 40, yaw=0, pitch=0)
    for x, y, z in ((9, 4, -16), (-7, -11, 8)):
        c.tube([(x - 6, y + 17, z), (x - 6, y + 4, z)], [10, 9.5], 'leather')  # the shaft
        c.tube([(x - 6, y - 5, z), (x + 6, y - 7, z + 1), (x + 17, y - 9, z + 1)], [10.5, 9.5, 7.5], 'leather')
        c.blob((x + 18, y - 9, z + 2), (8, 6.5, 8), 'grip')  # the cap
        c.tube([(x - 15, y - 16, z + 3), (x + 4, y - 17, z + 5), (x + 24, y - 16, z + 3)], [3, 3, 2.6], 'groove')  # the sole
        c.tube([(x - 15, y - 14, z + 2), (x - 9, y - 14, z + 6)], [4, 4], 'groove')  # the heel
        c.tube([(x - 16, y + 27, z + 5), (x - 6, y + 25, z + 11), (x + 4, y + 27, z + 5)], [2.8] * 3, 'trim')
        c.blob((x - 6, y + 28, z + 1), (9, 2.6, 6), 'groove')  # the lining
        for k in range(4): c.tube([(x - 5 + k * 3, y + 18 - k * 6, z + 11), (x + 3 + k * 3, y + 16 - k * 6, z + 9)], [1.2, 1.2], 'cloth')
        c.tube([(x + 2, y + 17, z + 11), (x + 9, y + 13, z + 12), (x + 11, y + 5, z + 12)], [1.2] * 3, 'cloth')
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

# The two heroes as signs on their skills, so small that every pixel is set by hand.
HEADS = ("""
...hhhhhh....
..hHwhHwHHh..
.hhgwHgwHHHh.
.hhghhghHHHh.
hhhhhhhhhHHhh
hhhhhhhhhhHhh
hhhhhhhhsssh.
hhhhhhhsweSs.
.hhhhhhsweSS.
.hhhhhhssSSSs
..hhhhhhsshh.
..rrrrrrrrR..
""", """
..yYy........
.yYYYyyyyy...
yyYyyYYYYYy..
yo.oyYYyYYYy.
yo.ooyYyYyYYy
o..oyyoyYyyYy
...ooyosyosy.
...oossweswe.
...oosswesSe.
....ossssSSs.
.....osSSSs..
...rrrrrRr...
""")
INKS = dict(h='30242e', H='685056', g='e0a040', w='ffffff', s='9c5c3a', S='c8865a', e='241018', r='c62c38', R='f0603c', y='f0b848', Y='fff0a0', o='a8642c')
FAIR = dict(s='e8a880', S='fcd4b0', e='184850')

def head(rows, inks):
    """Twice as large, with a dark edge and a fine light one around it."""
    rows = rows.split(); img = np.zeros((len(rows) * 2 + 6, len(rows[0]) * 2 + 6, 4), np.uint8)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.': img[y * 2 + 3:y * 2 + 5, x * 2 + 3:x * 2 + 5] = (*hexc(inks[ch]), 255)
    for wide, col in ((2, '140e1c'), (1, 'f8ecd4')):
        for _ in range(wide):
            solid = img[..., 3] > 0; near = solid.copy()
            near[1:] |= solid[:-1]; near[:-1] |= solid[1:]; near[:, 1:] |= solid[:, :-1]; near[:, :-1] |= solid[:, 1:]
            img[near & ~solid] = (*hexc(col), 255)
    return img

sheet = np.zeros((132, 24 * (len(GEMS) + 1), 4), np.uint8)
def put(img, x, y): sheet[y:y + img.shape[0], x:x + img.shape[1]] = img
for i, piece in enumerate((weapon, gloves, amulet, armor, shoes)): put(piece(), i * 80, 0)
for i, inks in enumerate((INKS, INKS | FAIR)): put(head(HEADS[i], inks), 408 + i * 40, 0)
put(cut('none'), 0, 84)
put(cube(), 24, 84)
def star_crumb():
    """The material for a tier: as small as a nut, with light in its holes."""
    from picnic import PICNIC, starcrumb
    c = Canvas(24, 24, 12, 12, yaw=20, pitch=12); starcrumb(c, (0, -.4, 0), 1.18); img = c.finish(PICNIC, front=1)[0]
    for x, y in ((4, 5), (20, 7), (18, 20)):
        img[y, x] = (255, 244, 176, 255)
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if img[y + b, x + a, 3] < 9: img[y + b, x + a] = (248, 208, 96, 255)
    return img
put(star_crumb(), 24, 108)
def banded(img):
    """Fluorite grows in bands of green and violet."""
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]; m = (img[..., 3] > 0) & (((yy * 2 + xx) // 5) % 3 == 1) & (img[..., :3].astype(int).sum(-1) > 150); img = img.copy()
    img[m, :3] = (img[m, :3] * .5 + np.array([150, 100, 210]) * .5).astype(np.uint8); return img
def ringed(img):
    """Malachite has rings like a tree."""
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]; img = img.copy(); r = np.hypot(xx - 14.5, (yy - 15) * 1.15)
    m = (img[..., 3] > 0) & (img[..., :3].astype(int).sum(-1) > 150) & (np.floor(r * .72) % 2 == 0); img[m, :3] = (img[m, :3] * .45 + np.array([10, 60, 52]) * .55).astype(np.uint8); return img
def polished(img):
    """Many hands have held the jade, and no edge on it is sharp."""
    img = img.copy(); a = img[..., :3].astype(float); m = (img[..., 3] > 0) & (a.sum(-1) > 150); near = sum(np.roll(a, d, x) for d in (-1, 1) for x in (0, 1)) / 4
    img[m, :3] = (a * .4 + near * .6)[m].astype(np.uint8); return img
def veined(img):
    """Turquoise keeps the dark veins of its rock."""
    img = img.copy(); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(float); m = (img[..., 3] > 0) & (img[..., :3].astype(int).sum(-1) > 150)
    img[m & ((np.abs(yy - 9 - .5 * (xx - 6) - 1.6 * np.sin(xx)) < .55) | (np.abs(xx - 13 - .4 * (yy - 12) - 1.4 * np.sin(yy * .9)) < .5)), :3] = (76, 60, 60); return img
def rippled(img):
    """On larimar lies the light from the bottom of the sea."""
    img = img.copy(); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(float); w = np.sin(xx * .9 + 1.5 * np.sin(yy * .7)) + np.sin(yy * 1.1 + 1.4 * np.sin(xx * .6 + 1))
    m = (img[..., 3] > 0) & (img[..., :3].astype(int).sum(-1) > 150) & (np.abs(w) < .26); img[m, :3] = (img[m, :3] * .2 + 204).astype(np.uint8); return img
def coppery(img):
    """Linarite is deep blue and has grown on green copper."""
    img = img.copy(); under = MATS['copper'][0]; yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(float); bright = img[..., :3].astype(int).sum(-1); m = (img[..., 3] > 0) & (bright > 110) & (yy > img.shape[0] * .54 + 1.6 * np.sin(xx * .9) + .24 * xx - 2)
    img[m, :3] = np.array(under)[np.clip(bright[m] // 130, 0, 4)]; return img
def halved(img):
    """One half of an ametrine is violet, the other one golden."""
    img = img.copy(); gold = cut('golden half') if np.array_equal(img[..., 3], cut('ametrine')[..., 3]) else raw('golden half'); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    m = (img[..., :3].sum(-1) > 110) & (xx - .5 * (yy - 12) > 12); img[m] = gold[m]; return img
def marbled(img):
    """Howlite is white with thin grey veins, as if somebody had tried to disagree."""
    img = img.copy(); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(float); near = np.full(img.shape[:2], 99.)
    for (ax, ay), (bx, by) in (((3, 8), (8, 10)), ((8, 10), (11, 7)), ((11, 7), (16, 8)), ((8, 10), (10, 15)), ((10, 15), (16, 17)), ((16, 17), (20, 13)), ((10, 15), (6, 18))):
        t = np.clip(((xx - ax) * (bx - ax) + (yy - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1); near = np.minimum(near, np.hypot(xx - ax - t * (bx - ax), yy - ay - t * (by - ay)))
    img[(img[..., :3].astype(int).sum(-1) > 240) & (near < .5), :3] = (124, 120, 142); return img
def fiery(img):
    """Zircon is clear and a little golden, and wherever the light leaves it, it falls apart into colors."""
    img = img.copy(); whole = np.array_equal(img[..., 3], cut('zircon')[..., 3])
    for x, y, c in ((7, 9, 'ff9c58'), (8, 9, 'ffdc6c'), (15, 7, '74d8f0'), (16, 7, '7ce8a8'), (12, 16, 'b48cf0'), (13, 16, 'f49cd0'), (17, 13, 'ffdc6c'), (6, 14, '74d8f0')) if whole else ((12, 8, 'ff9c58'), (12, 9, 'ffdc6c'), (17, 13, '74d8f0'), (8, 15, 'b48cf0'), (13, 16, '7ce8a8')):
        if img[y, x, :3].astype(int).sum() > 200: img[y:y + 2, x, :3] = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    return img
GROWN = dict(zircon=fiery, ametrine=halved, howlite=marbled, linarite=coppery, turquoise=veined, larimar=rippled, fluorite=banded, malachite=ringed, jade=polished) | acts.merged('GROWN')
for i, gem in enumerate(list(GEMS)[:-1]):
    grown = GROWN.get(gem, lambda img: img)
    put(grown(cut(gem)), 48 + i * 24, 84)
    put(grown(raw(gem)), 48 + i * 24, 108)
if __name__ == '__main__':
    Image.fromarray(sheet, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'gear.png'), optimize=True)
    large = np.zeros((84 * 2, 80 * 2 * 5, 4), np.uint8)                              # the pieces twice as fine, for the page on which they are large
    with raster.fine(2):
        for i, f in enumerate((weapon, gloves, amulet, armor, shoes)): im = f(); large[:im.shape[0], i * 160:i * 160 + im.shape[1]] = im
    Image.fromarray(large, 'RGBA').save(os.path.join(HERE, '..', 'assets', 'gear_fine.png'), optimize=True)
