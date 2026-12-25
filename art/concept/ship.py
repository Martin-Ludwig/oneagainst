"""The Tiebreaker and the six of its thirteen parts that Arc 1 is about, as sprites for the concept pictures.

What broke off was unscrewed, not torn: every mount is empty and clean, its clamps are open. All parts share the grey of the
hull, a stripe of coral and a piece of the ring that glows.
"""
import os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from PIL import Image
from raster import Canvas, hexc, rot, slab
from clock import disc, drum, gear

R = lambda *c: [hexc(x) for x in c]
MATS = {
    'hull':  (R('2c2c48', '50547a', '7c86a6', 'b0bccc', 'eef4f4'), .3, .04),
    'plate': (R('262440', '444668', '6a7294', '9aa6bc', 'd4dee4'), .3),
    'dark':  (R('0c0a18', '14101f', '1e182c', '2a2238'), .1),
    'room':  (R('3c2030', '6c3a38', 'a86444', 'e8a05c'), .1),
    'trim':  (R('4c2c30', '8c5834', 'c88c40', 'f0c868', 'fff4c0'), .5),
    'coral': (R('581c30', '943440', 'd05848', 'f08c60', 'ffc894'), .3),
    'glass': (R('123048', '205878', '3c94a8', '84d4d0', 'e4fff4'), .7),
    'steel': (R('38405e', '64789a', '9cb4c8', 'd6e8ec', 'ffffff'), .6),
    'iron':  (R('14101e', '282236', '443c50', '6c6474', 'a89c9c'), .4),
    'cloth1': (R('56102c', '8c1a34', 'c62c38', 'ec5240', 'ff9660'), .2),
    'cloth2': (R('08262e', '0f4650', '1c7478', '3cb0a4', '9cecd0'), .2),
    'pillow': (R('6c5c74', 'a898a0', 'e0d2c8', 'fbf4e4'), .2, .1),
    'wood':  (R('2c1824', '54303a', '8a5444', 'c08860', 'ecc490'), .2),
    'ring':  (R('ffb840', 'ffe07c', 'fff6c8', 'ffffff'), 'glow'),
    'fire':  (R('d83820', 'ff7c2c', 'ffc850', 'fff4b0'), 'glow'),
    'cold':  (R('2c7cd8', '54b8f4', 'a4ecff', 'ffffff'), 'glow'),
    'pink':  (R('d02890', 'ff5cb8', 'ffb0e0', 'ffffff'), 'glow'),
    'off':   (R('241c34', '342a48', '483c60'), .1),
}
SPILL = hexc('e8a860')

_ui = np.asarray(Image.open(os.path.join(HERE, '../../assets/ui.png')).convert('RGBA'))[..., 3]
_src = open(os.path.join(HERE, '../../marks.go')).read()
LETTERS = {chr(int(a)): tuple(map(int, b)) for a, *b in re.findall(r'(\d+):\s*\{(\d+), (\d+), (\d+)\}', _src)}


def glyphs(s):
    """The pixels of a line in the font of the game, and how wide it is."""
    out, x = [], 0
    for ch in s.upper():
        if ch not in LETTERS: x += 4; continue
        gx, gy, w = LETTERS[ch]; ys, xs = np.nonzero(_ui[gy:gy + 7, gx:gx + w] > 100)
        out += [(x + int(a), int(b)) for a, b in zip(xs, ys)]; x += w + 1
    return out, x - 1


def write(c, s, at, right, color):
    """A line on a wall: whole pixels, every letter where the wall is."""
    x = 0
    for ch in s:
        px, w = glyphs(ch)
        if px:
            p = np.array(at, float) + np.array(right, float) * x
            for a, b in px: c.dot(p, 1, 1, color, dx=a, dy=b)
        x += (w + 1 if px else 4)


def ship(have=(), yaw=-14, turn=0., legs=True, words=True):
    """The ship from its side, its nose on the right. have: the parts that are back. Returns the canvas and where the hatch is."""
    c = Canvas(320, 176, 150, 14, yaw=yaw, pitch=8); c.world = rot('z', turn)
    def S(at, half, bevel=0, mat='hull', extra=(), T=None, new=True): c.hull(at, slab(*half, bevel) + list(extra), mat, new=new, **({} if T is None else {'R': T}))
    lit = 'core' in have
    if legs:
        for x in (-66, 62):
            for z in (-22, 26): c.tube([(x, 26, z), (x + 6, 3, z + 5)], [4.4, 3.2], 'iron'); S((x + 7, 1.6, z + 5), (10, 2.2, 7), 1, 'plate')
    # fuselage, its belly and the round room in the middle that is on no plan
    S((0, 62, 0), (95, 42, 38), 20); S((0, 22, 0), (74, 8, 26), 5, 'plate')
    for x in (-62, -27, 19, 76): S((x, 62, 38.1), (.5, 41, .2), 0, 'plate')                              # seams
    c.hull((-14, 111, 0), drum(9, 40, 28), 'hull'); c.hull((-14, 121, 0), drum(2.4, 43, 28), 'plate'); c.blob((-14, 122, 0), (37, 15, 37), 'hull')
    for a in range(-80, 81, 20):
        n = np.radians(a); c.hull((-14 + 40.6 * np.sin(n), 111, 40.6 * np.cos(n)), slab(4.6, 4.4, .8, .8), 'fire' if lit else 'off', R=rot('y', a))
    # the nose with the bridge
    S((112, 56, 0), (40, 32, 31), 14, extra=[((.62, .78, 0), 31), ((.82, -.57, 0), 33)])
    S((113.5, 60, 0), (39, 28, 29), 9, 'glass', extra=[((.62, .78, 0), 30.4), ((0, -1, 0), -3), ((-1, 0, 0), -2)])
    for z in (-11, 11): c.tube([(118, 85, z), (149, 60, z)], [1.5], 'hull')
    c.tube([(114, 62, 30), (150, 62, 30)], [1.6], 'hull'); c.hull((103, 66, 31), slab(8, 10, .9, 3), 'fire' if lit else 'glass')
    # fin and stripe
    c.hull((-78, 118, 0), [((0, 0, 1), 3), ((0, 0, -1), 3), ((0, -1, 0), 18), ((-.94, .34, 0), 20), ((.60, .80, 0), 19), ((1, 0, 0), 38)], 'coral')
    S((0, 97, 24), (78, 2.4, 9.6), 0, 'coral')
    # what is left of the words: on both sides of them a plate is gone
    S((0, 84, 38.2), (72, 6.6, .6), 0, 'plate')
    for x, w in ((-64.5, 7.5), (41, 31)) if words else ():
        S((x, 84, 38.8), (w, 6.2, .5), 0, 'dark')
        for dx in (-1, 1): c.blob((x + dx * (w - 2), 88, 39.6), .9, 'trim'); c.blob((x + dx * (w - 2), 80, 39.6), .9, 'trim')
    if words: write(c, 'ONE AGAINST', (-54.5, 87.4, 39.6), (1, 0, 0), hexc('fff4d8'))
    for x in (-50, -10):                                                                              # portholes
        c.hull((x, 52, 38.2), [((0, 0, s), .8) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), 11) for a in np.arange(20) * np.pi / 10], 'plate')
        c.hull((x, 52, 39), [((0, 0, s), .8) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), 8) for a in np.arange(20) * np.pi / 10], 'fire' if lit else 'glass')
    # the hatch: an even hole with open bolts, and a ramp
    S((48, 49, 38.2), (20, 29, .8), 5, 'trim')
    if 'hatch' in have: S((48, 49, 39.4), (17, 26, 1.6), 4, 'plate'); S((48, 60, 41), (8, 7, .6), 3, 'fire' if lit else 'glass'); S((48, 42, 41.2), (15, 2, .5), 0, 'coral')
    else:
        S((48, 49, 38.8), (17, 26, .8), 4, 'room'); S((48, 28, 39.4), (17, 5, .6), 1, 'wood')
        for y in (30, 49, 68): c.tube([(28, y, 40), (23, y + 3, 42)], [1.7], 'steel')
        c.poly([(33, 23, 40), (63, 23, 40), (67, 2, 66), (35, 2, 66)], 'plate', normal=(.2, .8, .5))
    # empty mounts: the engine behind, the antenna on the roof, the scanner under the nose
    for y in (44, 64, 84): S((-99, y, 0), (8, 3, 22), 1, 'iron')
    if 'engine' in have:
        c.hull((-110, 64, 0), disc(12, 34, 20), 'plate'); c.hull((-101, 64, 0), disc(2, 36, 20), 'coral'); c.hull((-124, 64, 0), disc(5, 28, 20), 'iron'); c.hull((-130, 64, 0), disc(1.6, 23, 20), 'cold')
    else:
        for y in (44, 64, 84): c.tube([(-106, y, 20), (-115, y + 6, 22)], [2], 'steel')
    c.hull((52, 107, 0), drum(3, 7, 12), 'iron'); c.tube([(47, 109, 4), (44, 117, 5)], [1.3], 'steel'); c.tube([(57, 109, 4), (60, 117, 5)], [1.3], 'steel')
    if 'scanner' in have:
        c.tube([(118, 30, 12), (126, 22, 14)], [4], 'iron'); c.blob((132, 20, 14), (12, 8, 8), 'plate'); c.blob((143, 19, 15), 4.4, 'cold')
    else: c.hull((118, 24, 14), drum(3, 7, 12), 'iron'); c.tube([(122, 22, 18), (128, 15, 21)], [1.5], 'steel')
    return c


# ---- the six parts of Arc 1, each on a canvas of its own, standing on the ground

def arc(c, at, r, a0, a1, T=np.eye(3), w=1.3):
    """The piece of the ring that every part carries."""
    c.tube([np.array(at, float) + T @ np.array([r * np.cos(a), r * np.sin(a), 0]) for a in np.radians(np.linspace(a0, a1, 14))], [w * .6, w, w * .6], 'ring')


def hatch():
    c = Canvas(110, 96, 36, 8, yaw=-16, pitch=8)
    B = lambda at, h, b=0, m='hull': c.hull(at, slab(*h, b), m)
    B((0, 2, 0), (24, 3, 9), 1, 'plate')
    for x in (-19, 19): B((x, 36, 0), (3.6, 34, 5), 1, 'trim')
    B((0, 71, 0), (22.6, 3.6, 5), 2, 'trim')
    # the door is open and shows its inner side; the bolts are drawn back, the wheel is on this side
    D = rot('y', -8); at = lambda v: np.array([22, 36, 5]) + D @ np.array(v, float)
    c.hull(at((17, 0, 0)), slab(15.5, 31, 2, 1), 'hull', R=D); c.hull(at((17, 15, 2.4)), slab(8.4, 8, .6, 3), 'glass', R=D); c.hull(at((17, -23, 2.4)), slab(14.6, 2.4, .5), 'coral', R=D)
    for y in (-26, 0, 26): c.tube([at((-1, y - 2, 1)), at((-1, y + 2, 1))], [2.4], 'iron')
    for y in (-14, 26): c.tube([at((19, y - 1, 3)), at((28, y - 1, 3))], [1.6], 'steel')
    w = at((17, -6, 5)); c.tube([w + D @ np.array([6 * np.cos(a), 6 * np.sin(a), 0]) for a in np.linspace(0, 2 * np.pi, 20)], [1.2], 'trim')
    arc(c, (0, 72, 5), 19, 20, 160, np.diag([1, .35, 1]))
    return c


def hearth():
    c = Canvas(90, 100, 45, 8, yaw=-22, pitch=14)
    B = lambda at, h, b=0, m='iron': c.hull(at, slab(*h, b), m)
    for x in (-18, 18): B((x, 3, 8), (3, 4, 3), 1)
    B((0, 24, 0), (25, 18, 16), 4); B((0, 43, 0), (28, 2.4, 19), 1, 'plate'); B((0, 36, 16.4), (24, 1.4, .6), 0, 'coral')
    c.tube([(-14, 44, -8), (-14, 70, -8), (-8, 78, -8), (4, 80, -8)], [5], 'iron'); c.tube([(-14, 58, -8), (-14, 61, -8)], [6.2], 'trim')
    c.hull((0, 21, 16.4), slab(13, 10, 1, 4), 'trim'); c.hull((0, 21, 17.4), slab(10.5, 7.6, .8, 3), 'fire')
    for x in (-5, 0, 5): c.tube([(x, 13, 19), (x, 29, 19)], [.9], 'iron')
    arc(c, (0, 21, 19), 17, 20, 160)
    for x, z, m in ((3, 5, 'cloth1'), (18, 7, 'cloth2')):                                     # two bowls, both used
        c.hull((x, 48.6, z), drum(3.2, 3.6, 16, 7), m); c.blob((x, 51.6, z), (6.4, 1.2, 6.4), 'dark'); c.blob((x, 51.0, z), (4, 1.6, 4), 'pillow')
        c.tube([(x + 1, 51, z), (x + 6, 57, z - 2)], [.9, 1.1], 'steel')
    return c


def scanner():
    c = Canvas(96, 90, 44, 8, yaw=24, pitch=8)
    for a in (-120, 0, 120): c.tube([(0, 24, 0), (17 * np.cos(np.radians(a)), 1.6, 15 * np.sin(np.radians(a)))], [2.6, 1.8], 'iron')
    c.hull((0, 26, 0), drum(3, 8, 14), 'trim')
    T = rot('z', 12); at = lambda v: np.array([0, 40, 0]) + T @ np.array(v, float)
    c.hull(at((-4, 0, 0)), slab(16, 12, 12, 6), 'hull', R=T); c.hull(at((-4, 5, 0)), slab(16.6, 1.6, 12.6, 5), 'coral', R=T)
    c.blob(at((14, -2, 0)), (15, 8.4, 8.4), 'plate', R=T); c.blob(at((27.4, .6, 0)), (5, 4.6, 5.4), 'cold')        # it really is a nose
    for z in (-5, 5): c.blob(at((22, -4, z)), 2, 'dark')
    for z in (-8, 8): c.tube([at((-8, 11, z)), at((-12, 23, z * 1.5))], [1.5, 1], 'iron'); c.blob(at((-12, 24, z * 1.5)), 2.6, 'ring')
    for y in (-3, 0, 3): c.tube([at((16, y - 1, 8)), at((25, y * 2.4 - 2, 15))], [.8, .4], 'steel')
    arc(c, at((-20, 0, 0)), 9, -80, 80, T @ rot('y', 90))
    return c


def bunks():
    c = Canvas(120, 104, 60, 8, yaw=-20, pitch=14)
    B = lambda at, h, b=0, m='hull': c.hull(at, slab(*h, b), m)
    for x in (-42, 42):
        for z in (-13, 13): c.tube([(x, 1, z), (x, 78, z)], [2.4], 'trim')
    for y, m, sign in ((14, 'cloth2', 0), (50, 'cloth1', 1)):
        B((0, y, 0), (43, 4.6, 14), 2); B((0, y, 14.2), (41, 1.2, .6), 0, 'coral'); B((0, y + 6, 0), (39, 3, 12), 2, 'pillow')
        c.hull((8, y + 8, 1), slab(31, 3.4, 12.6, 3), m); c.blob((-30, y + 11, 0), (8, 4, 9), 'pillow')
        B((-26, y - .5, 16), (12, 5.6, .8), 1, 'dark')
        if sign: write(c, 'ONE', (-34.5, y + 2.6, 17.4), (1, 0, 0), hexc('fff0c8'))
        else:                                                                                  # somebody scratched the name out
            for d in (-1, 1): c.tube([(-36, y - .5 + 3.4 * d, 17.2), (-26, y - .5 - 2.4 * d, 17.4), (-16, y - .5 + 3 * d, 17.2)], [.8], 'steel')
            c.tube([(-35, y - 1, 17.4), (-17, y + .6, 17.4)], [.8], 'steel')
    for y in np.arange(12, 62, 9): c.tube([(28, y, 17), (38, y, 17)], [1.2], 'iron')
    for x in (28, 38): c.tube([(x, 2, 17), (x, 66, 17)], [1.4], 'iron')
    arc(c, (0, 72, -13), 41, 0, 180, np.diag([1, .3, 1]))
    return c


def engine():
    c = Canvas(110, 104, 52, 8, yaw=34, pitch=9)
    c.hull((0, 4, 0), slab(22, 4, 16, 2), 'iron')
    for x in (-12, 12): c.hull((x, 14, 0), slab(3, 10, 12, 2), 'iron')
    at = (0, 44, 0)
    c.hull((-16, 44, 0), disc(8, 24, 20), 'hull'); c.hull((-2, 44, 0), disc(8, 28, 20), 'plate'); c.hull((5, 44, 0), disc(1.6, 30, 20), 'coral')
    gear(c, (11, 44, 0), np.eye(3), 27, 16, 0, 'trim', None, 2.4)
    c.hull((14.4, 44, 0), disc(1.4, 21, 20), 'iron'); c.hull((15.8, 44, 0), disc(1, 17.6, 20), 'cold')
    for a in range(0, 360, 45): c.hull(np.array(at) + rot('x', a) @ np.array([17.4, 10.4, 0]), slab(.8, 7, 1.7), 'iron', R=rot('x', a + 0) @ rot('x', 16))
    c.hull((18, 44, 0), disc(2, 4.6, 12), 'trim')
    arc(c, (18, 44, 0), 24, 20, 130, rot('y', 90))
    for y in (24, 64): c.tube([(-22, y, 14), (-32, y + 5, 16)], [2], 'steel')                  # its clamps are open too
    return c


def core():
    c = Canvas(80, 104, 40, 8, yaw=-20, pitch=10)
    c.hull((0, 4, 0), drum(4, 19, 20), 'iron'); c.hull((0, 11, 0), drum(4, 15, 20), 'hull'); c.hull((0, 15.4, 0), drum(1, 16, 20), 'coral')
    c.hull((0, 38, 0), drum(23, 10, 20), 'pink'); c.blob((0, 38, 8), (3.4, 16, 3), 'cold')
    for a in (15, 135, 255):
        x, z = 14 * np.cos(np.radians(a)), 14 * np.sin(np.radians(a)); c.tube([(x, 12, z), (x, 64, z)], [1.8], 'trim')
    c.hull((0, 65, 0), drum(4, 16, 20), 'hull'); c.hull((0, 71, 0), drum(3, 11, 20), 'plate')
    c.tube([(-9, 73, 0), (-7, 84, 0), (7, 84, 0), (9, 73, 0)], [2], 'trim')
    arc(c, (0, 26, 0), 19, -170, -10, rot('x', -90)); arc(c, (0, 26, 0), 19, 10, 170, rot('x', -90))
    return c


PARTS = dict(hatch=hatch, hearth=hearth, scanner=scanner, bunks=bunks, engine=engine, core=core)


def finish(c, ember=SPILL):
    img, twin = c.finish(MATS, front=1, ember=ember); return img



def _one(n):
    return finish(PARTS[n]() if n in PARTS else ship(('hatch', 'engine', 'scanner', 'core') if n == 'whole' else ()))


if __name__ == '__main__':
    out = sys.argv[1]; k = 2
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: ims = list(ex.map(_one, ['wreck', 'whole', *PARTS]))
    W = max(320 * 2, sum(i.shape[1] for i in ims[2:])); sheet = Image.new('RGBA', (W, 290), (92, 78, 88, 255))
    sheet.alpha_composite(Image.fromarray(ims[0]), (0, 0)); sheet.alpha_composite(Image.fromarray(ims[1]), (320, 0)); x = 0
    for i in ims[2:]: sheet.alpha_composite(Image.fromarray(i), (x, 290 - i.shape[0])); x += i.shape[1]
    sheet.resize((W * k * 3 // 2, 435 * k), 0).save(out)
