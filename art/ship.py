"""The Tiebreaker and the six of its thirteen parts that Arc 1 is about.

python3 art/ship.py && gofmt -w shipart.go     writes assets/ship.png, assets/parts.png and shipart.go
python3 art/ship.py <file.png>                 a sheet to look at while drawing

What broke off was unscrewed, not torn: every mount is empty and clean, its clamps are open. All parts share the grey of the
hull, a stripe of coral and a piece of the ring that glows. In the game the hull is one picture, and what a part changes on
it lies on top as a picture of its own.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
from raster import Canvas, hexc, rot, slab
from clock import disc, drum, gear

R = lambda *c: [hexc(x) for x in c]
MATS = {
    'hull':  (R('2c2c48', '50547a', '7c86a6', 'b0bccc', 'eef4f4'), .3, .04),
    'plate': (R('262440', '444668', '6a7294', '9aa6bc', 'd4dee4'), .3),
    'name':  (R('1c1c38', '2c3054', '3c4470', '54608c'), .1),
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
    'night': (R('0c1030', '182050', '283878', '4458ac', '7c8cd8'), .25, .03),
    'wood':  (R('2c1824', '54303a', '8a5444', 'c08860', 'ecc490'), .2),
    'leaf':  (R('143c38', '2c6c44', '5ca04c', 'a8d060', 'ecf8a0'), .1),
    'ice':   (R('3464a8', '64a4dc', 'a4dcf8', 'e4fcff', 'ffffff'), .8),
    'ring':  (R('ffb840', 'ffe07c', 'fff6c8', 'ffffff'), 'glow'),
    'fire':  (R('d83820', 'ff7c2c', 'ffc850', 'fff4b0'), 'glow'),
    'cold':  (R('2c7cd8', '54b8f4', 'a4ecff', 'ffffff'), 'glow'),
    'pink':  (R('d02890', 'ff5cb8', 'ffb0e0', 'ffffff'), 'glow'),
    'off':   (R('241c34', '342a48', '483c60'), .1),
}
SPILL = hexc('e8a860')

# The small letters painted on things. They are five pixels wide, one hexadecimal pair for each of seven rows.
FONT = dict(l.split(':', 1) for l in '''A:0E11111F111111 B:1E11111E11111E C:0E11101010110E D:1E11111111111E E:1F10101E10101F F:1F10101E101010 G:0E11101711110F
H:1111111F111111 I:0E04040404040E J:0702020202120C K:11121418141211 L:1010101010101F M:111B1515111111 N:11111915131111 O:0E11111111110E
P:1E11111E101010 Q:0E11111115120D R:1E11111E141211 S:0F10100E01011E T:1F040404040404 U:1111111111110E V:11111111110A04 W:1111111515150A
X:11110A040A1111 Y:11110A04040404 Z:1F01020408101F 0:0E11111111110E 1:040C040404040E 2:0E11010204081F 3:1F02040201110E 4:02060A121F0202
5:1F101E0101110E 6:0608101E11110E 7:1F010204080808 8:0E11110E11110E 9:0E11110F01020C +:0004041F040400 -:0000001F000000 ?:0E110102040004
.:0000000000000C ,:00000000000408  ':04040800000000 %:18190204081303 /:01020204080810 &:0C12140815120D'''.split())
FONT[':'] = '00000C000C0000'


def glyphs(s):
    """The pixels of a line in small letters, and how wide it is."""
    out, x = [], 0
    for ch in s.upper():
        if ch not in FONT: x += 4; continue
        bits = np.array([[int(FONT[ch][i * 2:i * 2 + 2], 16) >> (4 - b) & 1 for b in range(5)] for i in range(7)], bool)
        used = np.where(bits.any(0))[0]; ys, xs = np.nonzero(bits)
        out += [(x + int(a - used[0]), int(b)) for a, b in zip(xs, ys)]; x += int(used[-1] - used[0]) + 2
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


# The letters on the hull are the title of the game, so they are larger than the font.
HULL = {
    'O': '.#####. ####### ##...## ##...## ##...## ##...## ##...## ##...## ##...## ####### .#####.',
    'N': '##...## ###..## ###..## ####.## ####.## ##.#### ##.#### ##..### ##..### ##...## ##...##',
    'E': '###### ###### ##.... ##.... #####. #####. ##.... ##.... ##.... ###### ######',
    'A': '.#####. ####### ##...## ##...## ##...## ####### ####### ##...## ##...## ##...## ##...##',
    'G': '.#####. ####### ##...## ##..... ##..... ##.#### ##.#### ##...## ##...## ####### .#####.',
    'I': '## ## ## ## ## ## ## ## ## ## ##',
    'S': '.#####. ####### ##...## ##..... ######. .###### .....## .....## ##...## ####### .#####.',
    'H': '##...## ##...## ##...## ##...## ####### ####### ##...## ##...## ##...## ##...## ##...##',
    'R': '######. ####### ##...## ##...## ##...## ######. ######. ##.##.. ##..##. ##...## ##...##',
    'T': '######## ######## ...##... ...##... ...##... ...##... ...##... ...##... ...##... ...##... ...##...',
}


def paint(c, s, at, color, shade):
    """The title on the hull, each letter with a dark edge below."""
    x, at = 0, np.array(at, float); left = c.project(at)[0]
    for ch in s:
        if ch == ' ': x += 5; continue
        rows = HULL[ch].split(); p = at + (x / c.V[0, 0], 0, 0); p[0] += round(c.project(p)[0] - left) - (c.project(p)[0] - left)   # even gaps
        for dy, tone in ((1, shade), (0, color)):
            for j, row in enumerate(rows):
                for i, v in enumerate(row):
                    if v == '#': c.dot(p, 1, 1, tone, dx=i, dy=j + dy)
        x += len(rows[0]) + 2


def ship(have=(), yaw=-14, turn=0., legs=True, words=True, name=False):
    """The ship from its side, its nose on the right. have: the parts that are back. name: the plate behind the door is back.
    Returns the canvas."""
    c = Canvas(320, 176, 150, 14, yaw=yaw, pitch=8); c.world = rot('z', turn)
    def S(at, half, bevel=0, mat='hull', extra=(), T=None, new=True): c.hull(at, slab(*half, bevel) + list(extra), mat, new=new, **({} if T is None else {'R': T}))
    def port(x, y, r, mat, z=39.): c.hull((x, y, z), [((0, 0, s), .8) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), r) for a in np.arange(20) * np.pi / 10], mat)
    lit = 'core' in have
    if legs:
        for x in (-66, 62):
            for z in (-22, 26): c.tube([(x, 26, z), (x + 6, 3, z + 5)], [4.4, 3.2], 'iron'); S((x + 7, 1.6, z + 5), (10, 2.2, 7), 1, 'plate')
    # fuselage, its belly and the round room in the middle that is on no plan
    edge = lambda a, b, d: [((a * i, b * j, 0) if d == 'xy' else (a * i, 0, b * j) if d == 'xz' else (0, a * i, b * j), r) for i in (-1, 1) for j in (-1, 1) for r in [{'xy': 95 * a + 42 * b, 'xz': 95 * a + 38 * b, 'yz': 42 * a + 38 * b}[d] - 11]]
    q = .5 ** .5; S((0, 62, 0), (95, 42, 38), 0, extra=edge(q, q, 'xy') + edge(q, q, 'xz') + edge(q, q, 'yz')); S((0, 22, 0), (74, 8, 26), 5, 'plate')
    for x in (-68, -14, 22, 76): S((x, 58, 38.1), (.5, 34, .2), 0, 'plate')                              # seams
    c.hull((-32, 109, 0), drum(8, 34, 28), 'hull'); c.hull((-32, 117, 0), drum(2.4, 37, 28), 'plate'); c.blob((-32, 118, 0), (31, 12, 31), 'hull')
    for a in range(-80, 81, 20):
        n = np.radians(a); c.hull((-32 + 34.6 * np.sin(n), 109.5, 34.6 * np.cos(n)), slab(4, 3.8, .8, .8), 'fire' if lit else 'off', R=rot('y', a))
    # the nose with the bridge
    S((112, 56, 0), (40, 32, 31), 14, extra=[((.62, .78, 0), 31), ((.82, -.57, 0), 33)])
    S((113.5, 60, 0), (39, 28, 29), 9, 'glass', extra=[((.62, .78, 0), 30.4), ((0, -1, 0), -3), ((-1, 0, 0), -2)])
    for z in (-11, 11): c.tube([(118, 85, z), (149, 60, z)], [1.5], 'hull')
    c.tube([(114, 62, 30), (150, 62, 30)], [1.6], 'hull'); S((107, 66, 31), (8, 9, .9), 3, 'fire' if lit else 'off')
    # fin and stripe
    c.hull((-80, 116, 0), [((0, 0, 1), 3), ((0, 0, -1), 3), ((0, -1, 0), 18), ((-.94, .34, 0), 20), ((.60, .80, 0), 11), ((1, 0, 0), 38)], 'coral')
    S((0, 99.6, 32.6), (80, 1.6, 2.4), 0, 'coral', T=rot('x', 0))
    # what is left of the words: on both sides of them a plate is gone
    S((0, 84, 38.2), (84, 8, .6), 0, 'name')
    for x, w in ((-73.5, 9.5), (62, 21)) if words and not name else ():
        S((x, 84, 38.8), (w, 7.4, .5), 0, 'dark')
        for dx in (-1, 1):
            for y in (78.6, 89.4): c.blob((x + dx * (w - 2), y, 39.6), .9, 'trim')
    if name: S((0, 84, 38.6), (92, 8.4, .5), 0, 'name'); paint(c, 'ONE AGAINST ANOTHER', (-87, 89.8, 39.6), hexc('fff4d8'), hexc('14122a'))
    elif words: paint(c, 'ONE AGAINST', (-61.5, 89.8, 39.6), hexc('fff4d8'), hexc('14122a'))
    # the cabin of the bunks: somebody took them out through the wall and closed it again
    for x, m in ((-34, 'cloth1'), (4, 'cloth2')):
        port(x, 50, 12, 'plate', 38.2); port(x, 50, 9, 'fire' if 'bunks' in have else 'off')
        if 'bunks' in have:
            S((x - 5.4, 50, 39.8), (3, 8.4, .5), 1, m); S((x + 5.4, 50, 39.8), (3, 8.4, .5), 1, m)
    # the hatch: an even hole with open bolts, and a ramp
    S((48, 46, 38.2), (20, 28, .8), 5, 'trim')
    if 'hatch' in have: S((48, 46, 39.4), (17, 25, 1.6), 4, 'hull'); S((48, 56, 41), (8, 7, .6), 3, 'glass'); S((48, 39, 41.2), (15, 2, .5), 0, 'coral'); c.tube([(56, 47, 42), (62, 47, 42)], [1.4], 'trim')
    else:
        S((48, 46, 38.8), (17, 25, .8), 4, 'room'); S((48, 26, 39.4), (17, 5, .6), 1, 'wood')
    c.poly([(33, 21, 40), (63, 21, 40), (67, 2, 66), (35, 2, 66)], 'plate', normal=(.2, .8, .5))
    for y in (30, 46, 62): c.tube([(28, y, 40), (24, y + (0 if 'hatch' in have else 3), 42)], [1.7], 'steel')
    # empty mounts: the engine behind, the chimney and the antenna on the roof, the scanner under the nose
    for y in (44, 64, 84): S((-99, y, 0), (8, 3, 22), 1, 'iron')
    if 'engine' in have:
        c.hull((-110, 64, 0), disc(12, 34, 20), 'plate'); c.hull((-101, 64, 0), disc(2, 36, 20), 'coral'); c.hull((-124, 64, 0), disc(5, 28, 20), 'iron'); c.hull((-130, 64, 0), disc(1.6, 23, 20), 'cold')
    else:
        for y in (44, 64, 84): c.tube([(-106, y, 20), (-115, y + 6, 22)], [2], 'steel')
    c.hull((28, 106, 0), drum(3, 8, 12), 'iron')
    if 'hearth' in have: c.tube([(28, 106, 0), (28, 121, 0), (32, 126, 0), (40, 127, 0)], [5], 'iron'); c.tube([(28, 114, 0), (28, 117, 0)], [6.4], 'trim')
    for x, d in ((22, -3), (34, 3)): c.tube([(x, 108, 5), (x + d, 115, 6)], [1.3], 'steel')
    c.hull((62, 106, 0), drum(3, 7, 12), 'iron'); c.tube([(57, 108, 4), (54, 115, 5)], [1.3], 'steel'); c.tube([(67, 108, 4), (70, 115, 5)], [1.3], 'steel')
    if 'scanner' in have:
        c.tube([(118, 30, 12), (126, 24, 14)], [4], 'iron'); c.blob((132, 23, 14), (12, 8, 8), 'plate'); c.blob((143, 22, 15), 4.4, 'cold')
    else: c.hull((118, 26, 14), drum(3, 7, 12), 'iron'); c.tube([(122, 24, 18), (128, 18, 21)], [1.5], 'steel')
    if 'cloak' in have:                                                  # rolled up and strapped to the side
        c.tube([(-88, 34, 44), (-52, 34, 44)], [6.4], 'night'); c.blob((-89, 34, 44), (1, 5, 5), 'coral')
        for x in (-80, -60): c.tube([(x - 1, 34, 44), (x + 1, 34, 44)], [7.2], 'trim')
        for x, y in ((-86, 37), (-72, 33), (-66, 38), (-54, 35)): c.dot((x, y, 51), 1, 1, hexc('fff4d8'))
    if 'projector' in have:                                              # clamped on beside it, and it always finds a wall
        c.hull((-24, 34, 45), slab(9, 6.4, 4, 2), 'plate'); c.hull((-24, 34, 49), slab(9.4, 1.2, .8), 'coral'); T = rot('y', -90)
        c.hull((-28, 34, 51), disc(2, 5.4, 16), 'trim', R=T); c.hull((-28, 34, 53.4), disc(.8, 3.8, 16), 'cold', R=T)
        for x, r in ((-19, 5.2), (-29, 4.2)): c.hull((x, 43.4, 45), disc(1.2, r, 16), 'iron', R=T); c.hull((x, 43.4, 46.6), disc(.6, r * .4, 10), 'pink', R=T)
    if 'voice' in have:                                                  # a horn on the roof, and a scarf so that it does not catch a cold
        horn(c, np.array([62, 108, 0.]), np.eye(3), .62)
    if 'garden' in have: plants(c, np.array([47, 102, 22.]), .54)          # on the roof beside the chimney, where it is warm
    if 'keel' in have:                                                   # good wood from end to end
        c.tube([(-78, 12, 14), (-20, 10, 16), (60, 11, 16), (108, 18, 14), (134, 34, 8)], [4.4, 4.8, 4.8, 4, 2.4], 'wood')
        for x in (-60, -10, 40, 88): c.tube([(x, 10, 15), (x + 3, 14 + (x > 80) * 2, 16)], [6], 'trim')
    if 'cooling' in have:
        S((-74, 58, 42), (14, 11, 3.4), 2, 'plate')
        for i in range(5): c.hull((-84 + 5 * i, 58, 46.4), slab(1.1, 8.6, 1.6, .4), 'ice')
        c.tube([(-58, 62, 43), (-52, 66, 43), (-52, 74, 42)], [1.6], 'steel')
    if 'antenna' in have: dish(c, np.array([90, 98, 0.]), .44)
    return c


def horn(c, at, T, k):
    """The horn that the ship speaks with, on a bent neck. It opens to the right and to the front."""
    g = lambda *v: at + T @ (np.array(v, float) * k); c.hull(g(0, 0, 0), drum(4 * k, 11 * k, 16), 'iron')
    c.tube([g(0, 2, 0), g(0, 16, 0), g(4, 25, 1), g(12, 29, 3)], [4.6 * k, 4 * k, 4 * k, 5 * k], 'trim')
    D = T @ rot('y', -24) @ rot('z', 14)
    for r0, r1, x0, x1, m in ((5, 8, 12, 22, 'trim'), (8, 14, 22, 32, 'coral'), (14, 22, 32, 38, 'coral')):
        n = 14
        for i in range(n):
            a, b = i * 2 * np.pi / n, (i + 1) * 2 * np.pi / n; p = lambda x, r, t: g(0, 26, 2) + D @ (np.array([x - 8, r * np.sin(t), r * np.cos(t)]) * k); u = (a + b) / 2
            c.poly([p(x0, r0, a), p(x0, r0, b), p(x1, r1, b), p(x1, r1, a)], m, normal=D @ np.array([-.3, np.sin(u), np.cos(u)]), new=i == 0)
    e = g(0, 26, 2) + D @ (np.array([28, 0, 0]) * k); c.hull(e, disc(1.2 * k, 21 * k, 20), 'dark', R=D); c.blob(e + D @ np.array([2 * k, 0, 0]), (3 * k, 6 * k, 6 * k), 'trim', R=D)
    for i in range(20): t = i * np.pi / 10; c.blob(e + D @ (np.array([3, 22 * np.sin(t), 22 * np.cos(t)]) * k), 2.2 * k, 'trim', new=i % 5 == 0)
    c.tube([g(-6, 12, 2), g(0, 10.6, 6), g(6, 12, 2), g(0, 13.4, -5), g(-6, 12, 2)], [2.8 * k], 'pink'); c.tube([g(4, 11, 5), g(8, 4, 8), g(7, -2, 9)], [2.6 * k, 2.2 * k], 'pink')


# ---- the parts, each on a canvas of its own, standing on the ground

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


def cloak():
    """A roll of night on a stand, and what hangs down from it is full of stars."""
    c = Canvas(100, 100, 50, 8, yaw=-24, pitch=10)
    for x in (-27, 27): c.hull((x, 2.6, 0), slab(3, 2.6, 13, 1), 'iron'); c.hull((x, 34, 0), slab(2.4, 32, 4, 1), 'trim'); c.hull((x, 66, 0), disc(3.2, 7, 14), 'plate')
    c.tube([(-34, 66, 0), (34, 66, 0)], [2.4], 'steel'); c.blob((35, 66, 0), 3.4, 'ring'); c.tube([(-22, 66, 0), (22, 66, 0)], [11], 'night')
    r = np.random.default_rng(5); f = lambda x, t: (x * (1 + .10 * t), 66 - 60 * t, 11 + 2.4 * np.sin(x / 4.2 + t) + 7 * t * t)
    for i in range(16):
        a, b = -22 + i * 2.75, -22 + (i + 1) * 2.75
        for j in range(6): q, w = j / 6, (j + 1) / 6; n = np.cos((a + b) / 8.4 + q); c.poly([f(a, q), f(b, q), f(b, w), f(a, w)], 'night', normal=(-n * .6, .25, .8), new=False)
    c.tube([f(x, 1) for x in np.linspace(-22, 22, 16)], [1.3], 'trim')
    for _ in range(26): x, t = r.uniform(-20, 20), r.uniform(.08, .92); k = r.random() < .25; c.dot(np.array(f(x, t)) + (0, 0, 2), 1 + k, 1 + k, hexc(('fff4d8', 'a4c8ff')[int(r.integers(2))]))
    m = np.array(f(6, .42)) + (0, 0, 2.4); c.tube([m + (6 * np.cos(a), 6 * np.sin(a), 0) for a in np.radians(np.linspace(60, 300, 10))], [.7, 2.2, .7], 'ring')
    arc(c, (0, 66, 0), 17, 10, 170)
    return c


def projector():
    """It throws pictures of people. The reels are full, and every picture has the same outline."""
    c = Canvas(110, 104, 50, 8, yaw=30, pitch=10)
    for a in (-100, 20, 140): c.tube([(0, 30, 0), (20 * np.cos(np.radians(a)), 1.6, 18 * np.sin(np.radians(a)))], [2.6, 1.8], 'iron')
    c.hull((0, 31, 0), drum(2.6, 9, 14), 'trim'); T = rot('z', 6); at = lambda *v: np.array([0, 46, 0]) + T @ np.array(v, float)
    c.hull(at(0, 0, 0), slab(20, 12, 10, 4), 'hull', R=T); c.hull(at(0, -5, 0), slab(20.5, 1.6, 10.5, 4), 'coral', R=T)
    c.hull(at(23, 0, 0), disc(5, 7.6, 18), 'iron', R=T); c.hull(at(29, 0, 0), disc(2, 9.4, 18), 'trim', R=T); c.hull(at(31.4, 0, 0), disc(.8, 7, 18), 'cold', R=T)
    for x, y, r in ((-13, 22, 11.4), (11, 20, 9)):                                           # the reels, one nearly empty
        D = T @ rot('y', -90); m = at(x, y, 3); c.hull(m, disc(2.6, r, 20), 'plate', R=D); c.hull(m + (0, 0, 2.8), disc(.8, r * .84, 20), 'dark', R=D)
        for a in range(0, 360, 72): c.blob(m + D @ rot('x', a) @ np.array([3.8, r * .54, 0]), (r * .2, r * .2, .6), 'pink')
        c.blob(m + (0, 0, 4), (2, 2, 1.4), 'trim')
    c.tube([at(-24, 20, 4), at(-23, 4, 9), at(-10, 2, 11), at(6, 4, 11), at(19, 18, 4)], [.9], 'dark')
    for i in range(4): c.hull(at(-14 + 9 * i, 2.6, 10.6), slab(3, 3.4, .5, .8), 'cold', R=T); c.blob(at(-14 + 9 * i, 2, 11.4), (1.2, 1.8, .4), 'dark'); c.blob(at(-14 + 9 * i, 4.6, 11.4), (.9, .9, .4), 'dark')
    c.tube([at(-20, -2, 8), at(-27, -4, 10), at(-27, -9, 11)], [1.3], 'steel'); c.blob(at(-27, -10, 11), 2.4, 'coral')
    arc(c, at(23, 0, 0), 12, 30, 150, T @ rot('y', 90))
    return c


def voice():
    """What the ship speaks with. Somebody has knitted a scarf for it, against the draught on the stage."""
    c = Canvas(110, 104, 38, 8, yaw=4, pitch=9); c.hull((0, 5, 0), slab(17, 5, 14, 3), 'hull'); c.hull((0, 9.6, 0), slab(17.4, 1.2, 14.4, 2), 'coral'); horn(c, np.array([0, 14, 0.]), np.eye(3), 1.22)
    for x in (-9, 0, 9): c.hull((x, 5, 14.4), disc(.6, 2, 10), 'cold', R=rot('y', -90))
    arc(c, (0, 24, 0), 15, 200, 340, rot('x', -90)); return c


def plants(c, at, k):
    """A bed of herbs, a small tree and a bench under it."""
    p = lambda *v: at + k * np.array(v, float)
    c.hull(p(0, 4, 0), slab(30 * k, 5 * k, 15 * k, 2 * k), 'wood'); c.hull(p(0, 8.4, 0), slab(31 * k, 1.4 * k, 16 * k, 1.4 * k), 'trim'); c.hull(p(0, 9.6, 0), slab(28 * k, 1 * k, 13 * k), 'iron')
    c.tube([p(-15, 9, -3), p(-14, 24, -3), p(-17, 36, -3)], [3 * k, 2 * k], 'wood')
    for x, y, z, r in ((-16, 42, -3, 11), (-25, 36, 0, 8), (-7, 37, 0, 8.4), (-15, 50, -4, 7)): c.blob(p(x, y, z), r * k, 'leaf')
    for x, y in ((-22, 38), (-10, 44), (-4, 34)): c.blob(p(x, y, 8), 2 * k, 'coral')
    for i in range(6): c.tube([p(1 + 5 * i, 10, 8 - 3 * (i % 2)), p(1 + 5 * i + (i % 2) * 2, 18 + 3 * (i % 3), 8)], [2 * k, .8 * k], 'leaf'); c.blob(p(1 + 5 * i + (i % 2) * 2, 19 + 3 * (i % 3), 8), 1.7 * k, ('coral', 'ring', 'pillow')[i % 3])
    c.hull(p(13, 17, -6), slab(11 * k, 1.2 * k, 4 * k), 'wood'); c.hull(p(13, 24, -9), slab(11 * k, 3 * k, 1 * k), 'wood')
    for x in (4, 22): c.tube([p(x, 9, -4), p(x, 17, -4)], [1.3 * k], 'iron')


def garden():
    c = Canvas(100, 92, 52, 10, yaw=-20, pitch=12); plants(c, np.array([0, 0, 0.]), 1.15); arc(c, (-16, 48, -3), 19, 20, 150); return c


def keel():
    """A long bow of old wood on two trestles, and words are cut into it."""
    c = Canvas(118, 82, 56, 8, yaw=-18, pitch=10)
    for x in (-26, 22): 
        for z in (-8, 8): c.tube([(x - 5, 1, z), (x, 20, 0)], [2], 'iron'); c.tube([(x + 5, 1, z), (x, 20, 0)], [2], 'iron')
    c.tube([(-44, 25, 0), (-20, 23, 0), (14, 24, 0), (34, 32, 0), (46, 50, 0), (49, 64, 0)], [6, 6.6, 6.6, 6, 4.6, 2.6], 'wood')
    for x in (-34, -8, 18): c.tube([(x - 1.6, 24, 0), (x + 1.6, 24, 0)], [8], 'trim')
    for i in range(5): c.tube([(-29 + 4 * i, 26, 7), (-27.4 + 4 * i, 22.6, 7)], [.8], 'iron')
    c.blob((49, 66, 0), 4, 'coral'); arc(c, (30, 30, 0), 18, 10, 90); return c


def cooling():
    """A box with ribs of ice. It is so cold that it wears a small cap of snow."""
    c = Canvas(100, 92, 48, 8, yaw=-28, pitch=11); c.hull((0, 4, 0), slab(25, 4, 16, 2), 'iron'); c.hull((0, 30, 0), slab(23, 22, 13, 4), 'hull'); c.hull((0, 12, 0), slab(23.6, 1.6, 13.6, 3), 'coral')
    for i in range(6): c.hull((-15 + 6 * i, 32, 14.4), slab(1.7, 15, 2.4, .8), 'ice')
    for i in range(5): c.tube([(-14 + 7 * i, 16, 15), (-14 + 7 * i, 9 - 3 * (i % 2), 15.4)], [1.6, .4], 'ice')
    for x, r in ((-14, 7), (-3, 8), (9, 7.4), (18, 5)): c.blob((x, 53, 0), (r, 4.6, 10), 'pillow')
    c.tube([(23, 38, 0), (33, 38, 2), (33, 16, 4), (24, 14, 4)], [2.6], 'steel'); c.blob((33, 28, 3), 3.6, 'cold'); arc(c, (0, 30, 0), 27, 100, 200); return c


def dish(c, at, k):
    p = lambda *v: at + k * np.array(v, float); T = rot('z', 34) @ rot('y', -30)
    c.hull(p(0, 4, 0), drum(4 * k, 13 * k, 16), 'iron'); c.tube([p(0, 6, 0), p(0, 62, 0)], [2.6 * k, 1.8 * k], 'steel')
    for y, w in ((30, 9), (42, 7)): c.tube([p(-w, y, 0), p(w, y, 0)], [1.3 * k], 'trim'); c.blob(p(-w, y, 0), 2 * k, 'coral'); c.blob(p(w, y, 0), 2 * k, 'coral')
    m = p(0, 62, 0)
    for r, x, mat in ((9, 0, 'plate'), (15, 3, 'hull'), (20, 7, 'hull'), (21, 9.4, 'coral')): c.hull(m + T @ np.array([x * k, 0, 0]), disc(2.2 * k, r * k, 20), mat, R=T)
    c.hull(m + T @ np.array([12 * k, 0, 0]), disc(.8 * k, 18 * k, 20), 'plate', R=T); c.tube([m + T @ np.array([12 * k, 0, 0]), m + T @ np.array([27 * k, 0, 0])], [1.5 * k], 'trim'); c.blob(m + T @ np.array([28 * k, 0, 0]), 3.6 * k, 'cold')


def antenna(): c = Canvas(100, 104, 44, 8, yaw=20, pitch=9); dish(c, np.array([0, 0, 0.]), 1.); arc(c, (0, 14, 0), 16, 0, 180, rot('x', -90)); return c


PARTS = dict(garden=garden, keel=keel, cooling=cooling, antenna=antenna, hatch=hatch, hearth=hearth, scanner=scanner, bunks=bunks, engine=engine, core=core, cloak=cloak, projector=projector, voice=voice)


def finish(c, ember=SPILL):
    img, twin = c.finish(MATS, front=1, ember=ember); return img


ORDER = ('engine', 'hearth', 'bunks', 'core', 'hatch', 'scanner')       # the way they are laid on the hull
ALL = (*ORDER, 'cloak', 'projector', 'voice', 'garden', 'keel', 'cooling', 'antenna')                                              # with those of later acts
TURN, ROW = -2.5, 158                                                 # it lies a little on its nose, and in the ground below this row


def one(n):
    if n in PARTS: return finish(PARTS[n]())
    c = ship(ALL if n == 'whole' else n.split('+')[1:], turn=TURN, legs=False, name=n == '+name'); c.cut(ROW); return finish(c)


def earth():
    """What it pushed up when it came down, with grass on it, and the bolts of the hatch: sorted and laid in a row."""
    w, h = 300, 16; r = np.random.default_rng(4); img = np.zeros((h, w, 4), np.uint8); x = np.arange(w)
    soil, green = R('241826', '3c2430', '5c363a', '7c5044', 'a07050'), R('123634', '1f5440', '3a7a42', '6ca044', 'b0c850')
    lump = sum(np.interp(x / g, np.arange(w // g + 2), r.random(w // g + 2)) * a for g, a in ((23, 4), (7, 3), (3, 1.5))); fall = np.clip(np.minimum(x, w - 1 - x) / 26, 0, 1)
    top = h - 4 - (lump * .8 + 1) * fall; foot = h - 2 - 2 * (1 - fall) + np.interp(x / 5, np.arange(w // 5 + 2), r.random(w // 5 + 2)) * 1.6
    top[(x > 176) & (x < 226)] = h                                                        # the ramp stays free
    for i in range(w):
        for y in range(max(int(top[i]), 0), min(int(foot[i]), h)):
            t = (y - top[i]) / max(foot[i] - top[i], 1); img[y, i] = (*soil[int(np.clip(3.6 - 3.2 * t + r.normal(0, .5), 0, 4))], 255)
    for i in list(r.integers(4, 172, 60)) + list(r.integers(230, w - 4, 26)):
        L, lean, k = int(r.integers(3, 8)), r.normal(0, 1.6), int(r.integers(0, 3)); base = int(r.integers(h - 5, h))
        for j in range(L):
            X, Y = int(round(i + lean * (j / 7) ** 1.5)), base - j
            if 0 <= X < w and 0 <= Y < h: img[Y, X] = (*green[min(int(k + 2.2 * j / L), 4)], 255)
    for k in range(13): X = 232 + 4 * k; img[h - 3, X:X + 2] = (*hexc('eef4f4'), 255); img[h - 2:h, X] = (*hexc('7c86a6'), 255)
    return img


def carrier():
    """What Mainframe saw: Another, who carries the core through the rain. Gently, with one arm behind it and one in front."""
    import another
    p = another.frames()['carry'][0]; hold = another.draw(p)[0]; f = another.W - another.OX, another.H - another.OY; img = np.zeros((130, 130, 4), np.uint8); y, x = 118 - f[1], 80 - f[0]
    def lay(p, y, x): q = img[y:y + p.shape[0], x:x + p.shape[1]]; m = p[:q.shape[0], :q.shape[1], 3] > 0; q[m] = p[:q.shape[0], :q.shape[1]][m]
    lay(hold, y, x); small = finish(core())[::2, ::2]; lay(small, 118 - 14 - small.shape[0] + 4, 65 - small.shape[1] // 2)
    lay(another.near_arm(p), y, x)
    return img


def assets():
    from build import crop, pack, save
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: ims = list(ex.map(one, ['hull', *('+' + n for n in ALL), *ALL, '+name']))
    hull, on, off = ims[0], ims[1:len(ALL) + 1], ims[len(ALL) + 1:-1]
    pieces = [(hull, 0, 0)]
    for img in [*on, ims[-1]]:                                                    # only what the part changes
        d = np.where((img != hull).any(-1, keepdims=True), img, 0); pieces.append((d, 0, 0))
    def sheet(name, ims, width):
        boxes = [crop(i) for i in ims]; at, H = pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], width); out = np.zeros((H, width, 4), np.uint8); rows = []
        for i, b, (u, v) in zip(ims, boxes, at): w, h = b[2] - b[0], b[3] - b[1]; out[v:v + h, u:u + w] = i[b[1]:b[3], b[0]:b[2]]; rows.append((u, v, w, h, b[0], b[1]))
        save(out, name); return rows
    rows = sheet('ship', [p[0] for p in pieces] + [earth()], 320); rest = sheet('parts', off + [carrier()], 256)
    line = lambda r, ox, oy: '{X: %d, Y: %d, W: %d, H: %d, Left: %d, Top: %d}' % (*r[:4], r[4] - ox, r[5] - oy)
    go = ['// Code generated by art/ship.py. DO NOT EDIT.', '', 'package main', '',
          '// shipHull is the ship without its parts, from the point on the ground below its middle.', 'var shipHull = frame' + line(rows[0], 150, ROW), '',
          '// shipEarth is what it pushed up when it came down, from the same point.', 'var shipEarth = frame' + line(rows[-1], 150, 10), '',
          '// shipOn is what each part changes on the hull, in the order to draw them, and the plate with the\n// rest of the name.', 'var shipOn = []struct {', 'part string', 'frame', '}{']
    go += ['{"%s", frame%s},' % (n, line(r, 150, ROW)) for n, r in zip([*ALL, 'name'], rows[1:-1])] + ['}', '', '// shipParts are the parts by themselves, from the middle of their foot.', 'var shipParts = map[string]frame{']
    go += ['"%s": %s,' % (n, line(r, i.shape[1] // 2, i.shape[0] - 8)) for n, r, i in zip(ALL, rest, off)] + ['}', '', '// carrier is Another with the core, from between the feet.', 'var carrier = frame' + line(rest[-1], 80, 118), '']
    open(os.path.join(HERE, '..', 'shipart.go'), 'w').write('\n'.join(go))


def look(out):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: ims = list(ex.map(one, ['hull', 'whole', *PARTS]))
    W = sum(i.shape[1] for i in ims[2:]); s = Image.new('RGBA', (max(W, 640), 290), (92, 78, 88, 255)); x = 0
    s.alpha_composite(Image.fromarray(ims[0]), (0, 0)); s.alpha_composite(Image.fromarray(ims[1]), (320, 0))
    for i in ims[2:]: s.alpha_composite(Image.fromarray(i), (x, 290 - i.shape[0])); x += i.shape[1]
    s.resize((s.width * 3, s.height * 3), 0).save(out)


if __name__ == '__main__': look(sys.argv[1]) if len(sys.argv) > 1 else assets()
