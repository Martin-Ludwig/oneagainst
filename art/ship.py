"""The Tiebreaker and the six of its thirteen parts that Arc 1 is about.

python3 art/ship.py && gofmt -w shipart.go     writes assets/ship.png, assets/parts.png and shipart.go
python3 art/ship.py <file.png>                 a sheet to look at while drawing

What broke off was unscrewed, not torn: every mount is empty and clean, its clamps are open. All parts share the grey of the
hull, a stripe of coral and a piece of the ring that glows. In the game the hull is one picture, and what a part changes on
it lies on top as a picture of its own.
"""
import os, sys
import acts
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
from raster import Canvas, hexc, rot, slab
from clock import disc, drum, gear

R = lambda *c: [hexc(x) for x in c]
MATS = {
    'hull':  (R('2c2c48', '50547a', '7c86a6', 'b0bccc', 'eef4f4'), .3, .04),
    'plate': (R('262440', '444668', '6a7294', '9aa6bc', 'd4dee4'), .3),
    'name':  (R('1c1c38', '2c3054', '3c4470', '54608c'), .1),
    'p0':    (R('2c2c48', '50547a', '7c86a6', 'b0bccc', 'eef4f4'), .25, .02), 'p1': (R('292a46', '4a4e74', '727c9e', 'a0acc2', 'dce6ec'), .2, -.02),
    'p2':    (R('30304c', '585c80', '868eac', 'bcc6d2', 'f8fcfa'), .25, .05), 'p3': (R('2c2c44', '54586a', '868c94', 'b6bcb4', 'eef0e0'), .15, .0),
    'line': (R('581c30', '8c3040', 'd05848', 'ec8058', 'ffb888'), .1, -.10), 'copper': (R('4c2030', '88423c', 'c87850', 'f0b078', 'ffe8c0'), .4), 'heat': (R('282850', '4c4478', '9c6480', 'dca078', 'f8dca0'), .4),
    'rope':  (R('4c3430', '8c6848', 'c8a46c', 'ecd4a0'), .1), 'inside': (R('3a2434', '704038', 'b06844', 'e8a05c'), .1, .06), 'warm': (R('d07040', 'f8b85c', 'ffe08c', 'fff4c0'), 'glow'),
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


# ---- the hull: half of a cross section at every x, from the middle of the roof (f = 0) down its side to the keel (f = 1).
# The large pictures (artwork/craft.py) use the same body.
KEY = np.array([[-99, 33, 30, 63], [-94, 38, 34.5, 62.5], [-84, 41.4, 37.6, 62], [-60, 42.5, 38, 62], [72, 42.5, 38, 62], [84, 40.5, 37, 61], [96, 36, 34.5, 59], [112, 31.5, 32, 57.5], [128, 27, 27, 55.5], [140, 21, 21, 53.5], [148, 13.5, 13.5, 51.5], [152, 3, 3, 50]], float)
XS, FS = np.linspace(-99, 152, 420), np.linspace(0, 1, 320)
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def body():
    P = np.zeros((len(XS), len(FS), 3)); t = np.linspace(np.pi / 2, -np.pi / 2, 4001)
    for i, x in enumerate(XS):
        h, d, cy = (float(np.interp(x, KEY[:, 0], KEY[:, k])) for k in (1, 2, 3)); n = np.interp(x, [80, 130], [5.4, 2.8]); s, c = np.sin(t), np.cos(t)
        y = cy + h * np.sign(s) * abs(s) ** (2 / n); z = d * abs(c) ** (2 / n); L = np.r_[0, np.cumsum(np.hypot(np.diff(y), np.diff(z)))]; L /= L[-1]
        P[i, :, 0], P[i, :, 1], P[i, :, 2] = x, np.interp(FS, L, y), np.interp(FS, L, z)
    P[..., 1:] = gaussian_filter(P[..., 1:], (3, 0, 0), mode='nearest'); n = unit(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); n[n[..., 2] < -.2] *= -1
    if n[210, 160, 2] < 0: n = -n
    n[:, 0] = (0, 1, 0); n[:, -1] = (0, -1, 0); return P, n


BODY, NORM = body()


def on(x, f, off=0., side=1):
    """Points on the hull and the direction outwards. side -1 is the one away from the viewer."""
    x, f = np.broadcast_arrays(np.asarray(x, float), np.asarray(f, float)); q = [np.clip((x + 99) / 251, 0, 1).ravel() * (len(XS) - 1), np.clip(f, 0, 1).ravel() * (len(FS) - 1)]
    g = lambda A: np.stack([map_coordinates(A[..., k], q, order=1) for k in range(3)], 1).reshape(*x.shape, 3); n = unit(g(NORM)); return (g(BODY) + n * np.asarray(off)[..., None]) * (1, 1, side), n * (1, 1, side)


def row(y):
    """The f at which the side of the middle part is as high as y."""
    i = 210; m = FS > .2; return float(np.interp(-y, -BODY[i, m, 1], FS[m]))


def plate(c, x0, x1, f0, f1, mat, off=0., side=1):
    """One plate of the skin, bent like the hull."""
    x = np.linspace(x0, x1, max(int((x1 - x0) / 9), 1) + 1); f = np.linspace(f0, f1, max(int((f1 - f0) * 160 / 5), 1) + 1); X, F = np.meshgrid(x, f, indexing='ij'); P, _ = on(X, F, off, side); c.new()
    for i in range(len(x) - 1):
        for j in range(len(f) - 1): c.poly([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]], mat, normal=on((x[i] + x[i + 1]) / 2, (f[j] + f[j + 1]) / 2, 0, side)[1], new=False)


def score(c, a, b, tone, gap=0., near=.85):
    """A line of single pixels from a to b. gap: only one in so many units, as for rivets."""
    a, b = np.array(a, float), np.array(b, float); n = max(int(np.linalg.norm(b - a) / (gap or .5)), 1)
    for t in (np.arange(n) + .5) / n if gap else np.linspace(0, 1, n + 1): c.mark(a + (b - a) * t, tone, near)


def skin(c):
    """The hull is put together from plates. No plate has the tone of its neighbour, some were replaced. The joints and
    rivets are single pixels, the light catches the plate below a joint."""
    g = np.random.default_rng(8); rows = [0, .125, row(93), row(75), row(53), row(31), row(19), 1]
    line = lambda x0, x1, f, tone, gap=0.: score(c, on(x0, f, .1)[0], on(x1, f, .1)[0], tone, gap) if x1 < 90 else [score(c, on(q, f, .1)[0], on(q + 4, f, .1)[0], tone, gap) for q in np.arange(x0, x1 - 3, 4)]
    down = lambda x, f0, f1, tone, gap=0.: [score(c, on(x, a, .1)[0], on(x, b, .1)[0], tone, gap) for a, b in zip(np.linspace(f0, f1, 7), np.linspace(f0, f1, 7)[1:])]
    for j, (f0, f1) in enumerate(zip(rows, rows[1:])):
        x = -99.
        while x < 145:
            x1 = x + (g.uniform(22, 40) if x < 84 else g.uniform(14, 20)); x1 = 145. if x1 > 137 else x1; m = 'p%d' % g.choice(4, p=(.40, .27, .18, .15))
            if x < 96 < x1 and j < 4: x1 = 96.
            glass = x >= 96 and f1 <= rows[4] + .01
            for side in (1, -1) if j < 2 else (1,): plate(c, x, x1, f0, f1, 'glass' if glass else m, side=side)
            if not glass:
                line(x + 2, x1 - 1, f0 + .013, 1); down(x + 1.4, f0 + .012, f1 - .012, 1)
                line(x + 3, x1 - 2, f0 + .024, -1, 5); line(x + 3, x1 - 2, f1 - .014, -1, 5); down(x + 3, f0 + .02, f1 - .01, -1, 5); down(x1 - 2, f0 + .02, f1 - .01, -1, 5)
                down(x, f0, f1, -2); line(x, x1, f0, -2)
            x = x1
    plate(c, 145, 151.6, 0, 1, 'coral')
    c.hull((-97, 63, 0), disc(3, 33, 28), 'plate')
    # the frame of the bridge: glass between bars, with a bright streak on it
    for f in (.17, rows[3], rows[4]):
        for q in range(96, 144, 4): c.tube([on(q, f, .3)[0], on(q + 4, f, .3)[0]], [.9 if f == rows[4] else .6], 'plate', new=q == 96)
    for q in (96, 110, 123, 135, 145): c.tube(list(on(np.full(12, q), np.linspace(0, rows[4], 12), .3)[0]), [1.1 if q in (96, 145) else .6], 'plate')
    for x, f in ((101, row(84)), (104, row(84)), (114, row(70)), (128, row(66))): score(c, on(x + 4, f - .03, .2)[0], on(x, f + .04, .2)[0], hexc('f4fffa'), near=1)
    for x in (112, 119, 126): c.hull(on(x, row(46), .4)[0], slab(2.6, .7, .5), 'dark')


def ship(have=(), yaw=-14, turn=0., legs=True, words=True, name=False, held=False):
    """The ship from its side, its nose on the right. have: the parts that are back. name: the plate behind the door is back.
    Returns the canvas."""
    c = Canvas(320, 176, 150, 14, yaw=yaw, pitch=8); c.world = rot('z', turn)
    def S(at, half, bevel=0, mat='hull', extra=(), T=None, new=True): c.hull(at, slab(*half, bevel) + list(extra), mat, new=new, **({} if T is None else {'R': T}))
    def port(x, y, r, mat, z=39.): c.hull((x, y, z), [((0, 0, s), .8) for s in (-1, 1)] + [((np.cos(a), np.sin(a), 0), r) for a in np.arange(20) * np.pi / 10], mat)
    def screws(at, w, h, z, tone=-2):                                       # one in each corner
        for i in (-1, 1):
            for j in (-1, 1): c.mark((at[0] + i * w, at[1] + j * h, z), tone)
    lit = 'core' in have
    if legs:
        for x in (-66, 62):
            for z in (-22, 26): c.tube([(x, 26, z), (x + 6, 3, z + 5)], [4.4, 3.2], 'iron'); S((x + 7, 1.6, z + 5), (10, 2.2, 7), 1, 'plate')
    skin(c); S((0, 20, 0), (76, 6, 24), 4, 'plate')
    for x in range(-66, 74, 16): S((x, 20, 0), (1.4, 6.4, 25), 1, 'iron')
    for x, m in ((-44, 'copper'), (-6, 'hull')):                            # tanks between the ribs
        c.tube([(x - 13, 17, 23), (x + 13, 17, 23)], [6], m); [c.tube([(x + q, 17, 23), (x + q + 1, 17, 23)], [6.7], 'iron') for q in (-9, 8)]
    # coral lines, one under the roof and one low, worn down to the metal
    worn = np.random.default_rng(6)
    for x0, x1, y0, y1 in ((-92, 92, 99.4, 95.6), (-94, 25, 29.6, 25.6), (71, 130, 29.6, 25.6)):
        plate(c, x0, x1, row(y0), row(y1), 'line', .5)
        for _ in range(int((x1 - x0) / 9)):
            x, y = worn.uniform(x0 + 2, x1 - 6), worn.choice((y0, y1)); n = worn.integers(2, 5); score(c, on(x, row(y), .6)[0], on(x + n, row(y), .6)[0], hexc('b0bccc'))
    # the round room in the middle that is on no plan: windows between posts, a rim, and a roof of single sheets
    X = -32; c.hull((X, 102.4, 0), drum(3, 34.6, 32), 'plate'); c.hull((X, 110, 0), drum(7, 32, 32), 'warm' if lit else 'off')
    for a in range(-90, 91, 15):
        T = rot('y', a); d = T @ np.array([0, 0, 1.]); c.hull(np.array([X, 110.4, 0]) + d * 33, slab(1.1, 6.6, 1.2), 'trim', R=T); c.mark(np.array([X, 102.6, 0]) + d * 34.8, -2)
        h = rot('y', a + 7.5); c.hull(np.array([X, 112, 0]) + h @ np.array([0, 0, 32.4]), slab(4, .5, .4), 'iron', R=h)
    c.hull((X, 117, 0), drum(2.2, 37, 32), 'coral'); c.blob((X, 118.4, 0), (33, 11, 33), 'p0')
    top = lambda a, r: np.array([X + 33 * r * np.sin(a), 118.4 + 11 * np.sqrt(max(1 - r * r, 0)), 33 * r * np.cos(a)])
    for a in np.radians(np.arange(-112, 113, 28)):
        for r in np.linspace(.14, .96, 60): c.mark(top(a, r), -2); c.mark(top(a + .06 / r, r), 1)
        for r in (.5, .74, .92): c.mark(top(a + .12 / r, r), -1)
    c.hull((X, 129.6, 0), drum(1.4, 5, 14), 'trim')
    # fin: ribs under tin, a warm edge, a sewn patch, a lamp at the top
    c.hull((-80, 116, 0), [((0, 0, 1), 3), ((0, 0, -1), 3), ((0, -1, 0), 18), ((-.94, .34, 0), 20), ((.60, .80, 0), 11), ((1, 0, 0), 38)], 'coral')
    for x, y in ((-86, 124), (-76, 124), (-66, 116)): score(c, (x - 5, 101, 3.1), (x, y, 3.1), -2); score(c, (x - 3.4, 101, 3.1), (x + 1.4, y - 2, 3.1), -1, 5)
    score(c, (-96, 110, 3.1), (-58, 110, 3.1), -2); c.tube([(-101.6, 98, 0), (-87.6, 137, 0)], [1.3], 'trim'); c.blob((-87, 139.6, 0), 2.1, 'ring')
    S((-79, 117, 3.4), (4.4, 3.4, .5), 0, 'cloth1', T=rot('z', -12)); [c.mark(np.array([-79, 117, 4.2]) + rot('z', -12) @ np.array([x, 4.2 * s, 0]), hexc('ffe8c0')) for x in (-3.4, 0, 3.4) for s in (-1, 1)]
    # what is left of the words: on both sides of them a plate is gone, and one sees the ribs
    S((0, 84, 38.2), (84, 8, .6), 0, 'name'); score(c, (-83, 91.4, 38.9), (83, 91.4, 38.9), 1)
    for x, w in ((-73.5, 9.5), (62, 21)) if words and not name else ():
        S((x, 84, 38.8), (w, 7.4, .5), 0, 'dark'); score(c, (x - w, 84, 39.4), (x + w, 84, 39.4), 3)
        for q in np.arange(x - w + 5, x + w - 3, 5.5): score(c, (q, 77.4, 39.4), (q, 90.6, 39.4), 3)
        for dx in (-1, 1):
            for y in (78.6, 89.4): c.blob((x + dx * (w - 2), y, 39.6), .9, 'trim')
    if name: S((0, 84, 38.6), (92, 8.4, .5), 0, 'name'); paint(c, 'ONE AGAINST ANOTHER', (-87, 89.8, 39.6), hexc('fff4d8'), hexc('14122a'))
    elif words: paint(c, 'ONE AGAINST', (-61.5, 89.8, 39.6), hexc('fff4d8'), hexc('14122a'))
    for x in (-52, -14, 26, 66): c.tube([(x, 98, 37), (x, 98.6, 42)], [.7], 'iron'); c.hull((x, 96.6, 42), [((0, -1, 0), 1.4), ((0, 1, 0), 1.6), ((.7, .7, 0), 2.1), ((-.7, .7, 0), 2.1), ((0, .7, .7), 2.1), ((0, .7, -.7), 2.1)], 'copper')
    # the cabin of the bunks: somebody took them out through the wall and closed it again
    home = 'bunks' in have
    for x, m in ((-34, 'cloth1'), (4, 'cloth2')):
        port(x, 50, 14, 'plate', 38.2); port(x, 50, 11.4, 'trim', 38.7); port(x, 50, 9.8, 'warm' if home else 'off', 39.1)
        for a in np.arange(10) * np.pi / 5 + .3: c.mark((x + 12.8 * np.cos(a), 50 + 12.8 * np.sin(a), 39.2), -2)
        if home:                                                                                  # curtains, a lamp, a plant on the sill
            for s in (-1, 1): c.poly([(x + s * 9.4, 57, 40), (x + s * 2.6, 59, 40), (x + s * 5, 50, 40), (x + s * 6, 42, 40), (x + s * 9.2, 44, 40)], m, normal=(-.3 * s, .3, .9)); score(c, (x + s * 6.4, 57, 40.2), (x + s * 7.6, 44, 40.2), -1)
            c.hull((x, 42.6, 40), slab(6, 1, .6), 'wood'); c.hull((x - 1, 45, 40), slab(1.6, 1.6, .5), 'copper'); c.blob((x - 1, 48, 40), (2.4, 2, .8), 'leaf')
        else: score(c, (x - 5, 48, 40), (x + 2, 56, 40), 1); score(c, (x - 1, 45, 40), (x + 5, 52, 40), 1)
    # a ring to throw to somebody, a pipe with clips, slits for the air, patches, and rust below the joints
    for a in np.arange(12) * np.pi / 6: c.tube([(-15 + 5 * np.cos(a + q), 65 + 5 * np.sin(a + q), 39.6) for q in (0, .28, .52)], [1.7], 'coral' if int(a / np.pi * 6 + .5) % 3 else 'pillow', new=False)
    c.tube([(-97, 40, 33), (-90, 40, 40), (-60, 37.4, 41), (20, 35.4, 41), (24, 35, 40), (24, 26, 39)], [1.5], 'copper')
    for x in (-84, -52, -14, 14): y = np.interp(x, (-90, -60, 20), (40, 37.4, 35.4)); S((x, y, 41), (1.6, 2.6, 2), 0, 'iron')
    for x in (-84, -70):
        S((x, 60, 38.4), (5.4, 11, .7), 0, 'plate')
        for y in range(52, 70, 4): S((x, y, 39.2), (4.2, 1, .5), 0, 'dark')
    for x, y, w, h, m, t in ((-54, 68, 6.4, 4.6, 'copper', 4), (23, 66, 4.6, 5.6, 'p3', 3), (96, 50, 4, 4, 'copper', -5)):
        z = float(on(x, row(y))[0][2]) + .5; T = rot('z', t); c.hull((x, y, z), slab(w, h, .5), m, R=T); [c.mark(np.array([x, y, z + .6]) + T @ np.array([i * (w - 1.4), j * (h - 1.4), 0]), -2) for i in (-1, 1) for j in (-1, 1)]
    for x, y, l in ((-60, 74, 9), (-22, 74, 13), (-19, 37, 7), (17, 38, 9), (27, 60, 8), (-92, 74, 12)):
        for q, k in ((0, 1), (1, .55)): score(c, on(x + q, row(y), .3)[0], on(x + q, row(y - l * k), .3)[0], hexc('a46a54'), near=.8)
        c.mark(on(x, row(y - l - 1.6), .3)[0], hexc('b09088'), .8)
    for x in (76, 85): c.tube([(x, 31, 40), (x, 73, 41)], [.9], 'copper')
    for y in range(35, 72, 6): c.tube([(76, y, 40.6), (85, y, 40.6)], [.7], 'copper')          # steps up to the roof
    # the hatch: an even hole with open bolts, and a ramp
    S((48, 46, 38.2), (20.4, 28.4, .8), 5, 'trim'); [c.mark((48 + 18.8 * i, y, 39.1), -2) for i in (-1, 1) for y in range(24, 72, 8)]
    if 'hatch' in have:
        S((48, 46, 39.4), (17, 25, 1.6), 4, 'p1'); S((48, 57, 41), (9.4, 8.4, .5), 3, 'trim'); S((48, 57, 41.5), (7.6, 6.6, .5), 2, 'glass'); score(c, (43, 54, 42.2), (48, 61, 42.2), hexc('f4fffa'))
        S((48, 39.6, 41.2), (15.4, 1.8, .5), 0, 'coral'); S((48, 29, 41), (12, 6, .5), 1, 'p2'); [score(c, (38, y, 41.7), (58, y, 41.7), -2) for y in (26, 29, 32)]
        for y in range(24, 70, 7): c.mark((33, y, 41.2), -2); c.mark((63, y, 41.2), -2)
        c.tube([(57 + 3.6 * np.cos(a), 45.6 + 3.6 * np.sin(a), 43.4) for a in np.linspace(0, 2 * np.pi, 16)], [.9], 'trim'); c.blob((57, 45.6, 43.4), 1.2, 'copper')
    else:
        S((48, 46, 38.8), (17, 25, .8), 4, 'inside'); S((48, 24.6, 39.4), (17, 3.4, .6), 1, 'wood'); [score(c, (q, 22, 40.2), (q, 27.4, 40.2), -1) for q in range(34, 64, 6)]
        for x in (49, 60): c.tube([(x, 27, 40), (x, 69, 40)], [.9], 'iron')                          # the ladder to the round room
        for y in range(31, 69, 6): c.tube([(49, y, 40), (60, y, 40)], [.6], 'iron')
        c.tube([(40, 70, 40), (40, 66, 40)], [.5], 'iron'); S((40, 64, 40.4), (3.4, 1.4, .8), 1, 'coral'); c.blob((40, 61.6, 40.4), 1.7, 'fire')
        c.tube([(36, 54, 40.4), (36.6, 46, 40.6), (36, 40, 40.4)], [1.6, 2.6, 2], 'cloth1')                                      # a coat on a hook
    c.poly([(33, 21, 40), (63, 21, 40), (67, 2, 66), (35, 2, 66)], 'wood', normal=(.2, .8, .5))
    for i in range(1, 6): t = i / 6; score(c, (33 + 2 * t, 21 - 19 * t, 40 + 26 * t), (63 + 4 * t, 21 - 19 * t, 40 + 26 * t), -1)
    for x0, x1 in ((33, 35), (63, 67)): c.tube([(x0, 21, 40), (x1, 2, 66)], [1.2], 'iron')
    for y in (30, 46, 62): S((26.6, y, 39), (2.4, 3, .8), 0, 'iron'); c.tube([(28, y, 40), (24, y + (0 if 'hatch' in have else 3), 42)], [1.7], 'steel')
    # the deck: a railing with a rope, herbs, a barrel for the rain, a rolled rope and a crate
    S((46, 105, 0), (38, .8, 15), 0, 'wood')
    posts = [(x, 105, 15) for x in (10, 28, 46, 64, 82)]
    for x, y, z in posts: c.tube([(x, y, z), (x, y + 8, z)], [.8], 'trim')
    for (x, y, z), (u, _, _) in zip(posts, posts[1:]):
        for h in (4, 7.6): c.tube([(x, y + h, z), ((x + u) / 2, y + h - 1.4, z), (u, y + h, z)], [.55], 'rope')
    S((45, 108, 6), (8, 2.4, 3), 0, 'wood')
    for i in range(7): x = 38.6 + 2.2 * i; h = 113 + (i * 5 % 4); c.tube([(x, 110, 6), (x + .6, h, 6)], [.9, .6], 'leaf'); c.blob((x + .6, h + .6, 6.6), 1.1, ('coral', 'leaf', 'pillow')[i % 3])
    c.hull((76, 110, -6), drum(6, 5.4, 14), 'wood'); [c.hull((76, y, -6), drum(.7, 5.9, 14), 'iron') for y in (107, 113)]
    for i in range(3): c.tube([(17 + 3.6 * np.cos(a), 106.8 + 1.7 * i, 8 + 3.6 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 14)], [1], 'rope')
    # empty mounts: the engine behind, the chimney and the antenna on the roof, the scanner under the nose
    for y in (44, 64, 84): S((-99, y, 0), (8, 3, 22), 1, 'iron')
    if 'engine' in have:
        E = np.array([0, 64, 0.]); c.hull(E + (-109, 0, 0), disc(11, 33, 24), 'p0'); c.hull(E + (-101, 0, 0), disc(2.4, 36, 24), 'coral'); c.hull(E + (-118.6, 0, 0), disc(1.4, 32, 24), 'trim')
        c.hull(E + (-125, 0, 0), disc(5.4, 28, 24), 'heat'); c.hull(E + (-130.4, 0, 0), disc(1, 26, 24), 'iron'); c.hull(E + (-131.4, 0, 0), disc(1, 23, 24), 'cold')
        for a in range(-90, 100, 22):
            q = rot('x', a + 90) @ np.array([0, 33.2, 0.]); score(c, E + (-117, 0, 0) + q, E + (-104, 0, 0) + q, -2); r = rot('x', a + 101) @ np.array([0, 33.4, 0.]); c.mark(E + (-106, 0, 0) + r, -2); c.mark(E + (-115, 0, 0) + r, -2)
            q = q * 28.2 / 33.2; score(c, E + (-130, 0, 0) + q, E + (-120, 0, 0) + q, -2)
        for a in range(0, 360, 45): c.hull(E + (-132.4, 0, 0) + rot('x', a) @ np.array([0, 13, 0]), slab(.6, 8, 1.3), 'iron', R=rot('x', a))
        c.blob(E + (-133, 0, 0), (2.4, 5, 5), 'trim')
        for y, z in ((78, 30), (48, 31)): c.tube([(-96, y - 4, 36), (-104, y, z + 5), (-114, y, z + 5), (-119, y - 2, z)], [1.7], 'copper')
    else:
        c.hull((-99.6, 64, 0), disc(.8, 20, 24), 'dark')
        for y in (44, 64, 84): c.tube([(-106, y, 20), (-115, y + 6, 22)], [2], 'steel')
    c.hull((28, 106, 0), drum(3, 8, 12), 'iron')
    if 'hearth' in have:
        c.tube([(28, 106, 0), (28, 121, 0), (32, 126, 0), (40, 127, 0)], [5], 'iron'); c.hull((41, 127, 0), disc(1.4, 6.4, 16), 'copper')
        for y in (112, 119): c.hull((28, y, 0), drum(1.1, 6, 16), 'copper')
    for x, d in ((22, -3), (34, 3)): c.tube([(x, 108, 5), (x + d, 115, 6)], [1.3], 'steel')
    c.hull((62, 106, 0), drum(3, 7, 12), 'iron'); c.tube([(57, 108, 4), (54, 115, 5)], [1.3], 'steel'); c.tube([(67, 108, 4), (70, 115, 5)], [1.3], 'steel')
    if 'scanner' in have:
        c.tube([(118, 30, 12), (126, 24, 14)], [4], 'iron'); c.blob((132, 23, 14), (12, 8, 8), 'plate'); c.hull((131, 23, 14), disc(1.2, 8.8, 16), 'coral'); c.blob((143, 22, 15), 4.4, 'cold'); [c.mark((x, 26, 22), -2, 3) for x in (124, 127, 135, 138)]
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
        c.tube([(-78, 13, 26), (-20, 11, 28), (60, 12, 26), (108, 18, 16), (134, 34, 8)], [4.4, 4.8, 4.8, 4, 2.4], 'wood')
        for x in (-60, -10, 40, 88): c.tube([(x, 11, 27 - (x > 80) * 9), (x + 3, 14 + (x > 80) * 2, 27 - (x > 80) * 9)], [6], 'trim')
    if 'cooling' in have:
        S((-74, 58, 42), (14, 11, 3.4), 2, 'plate')
        for i in range(5): c.hull((-84 + 5 * i, 58, 46.4), slab(1.1, 8.6, 1.6, .4), 'ice')
        c.tube([(-58, 62, 43), (-52, 66, 43), (-52, 74, 42)], [1.6], 'steel')
    if 'antenna' in have: dish(c, np.array([90, 98, 0.]), .44)
    from agreeable import dent
    dent(c, lambda u, v: on(103 + u, np.interp(-(35 + v), -BODY[int((202 + u) / 251 * (len(XS) - 1)), FS > .2, 1], FS[FS > .2]), 1)[0], '485074', '8c98b4', held)  # somebody has held it once, and nobody has ever asked who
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
    from build import crop, even, pack, save, sharp
    from concurrent.futures import ProcessPoolExecutor
    import raster
    with raster.fine(2), ProcessPoolExecutor(4) as ex: ims = list(ex.map(one, ['hull', *('+' + n for n in ALL), *ALL, '+name']))
    hull, on, off = ims[0], ims[1:len(ALL) + 1], ims[len(ALL) + 1:-1]
    pieces = [(hull, 0, 0)]
    for img in [*on, ims[-1]]:                                                    # only what the part changes
        d = raster.painted(np.where(np.asarray(img != hull).any(-1, keepdims=True), img, 0).astype(np.uint8), 2); pieces.append((d, 0, 0))
    def sheet(name, ims, width):
        ims = [sharp(i) for i in ims]; width *= 2; boxes = [even(crop(i), 2) for i in ims]; at, H = pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], width, 2); out = np.zeros((H, width, 4), np.uint8); rows = []
        for i, b, (u, v) in zip(ims, boxes, at): w, h = b[2] - b[0], b[3] - b[1]; out[v:v + h, u:u + w] = i[b[1]:b[3], b[0]:b[2]]; rows.append(tuple(q / 2 for q in (u, v, w, h, b[0], b[1])))
        save(out, name); return rows
    with raster.fine(2): more = taken() | given() | hoped() | settled() | asked() | crowned() | laughed() | papered() | posted() | forgotten() | outgrown() | agreed() | worn() | acts.merged('PARTS'); off += more.values()
    rows = sheet('ship', [p[0] for p in pieces] + [earth()], 320); rest = sheet('parts', off + [carrier()], 256)
    line = lambda r, ox, oy: '{X: %g, Y: %g, W: %g, H: %g, Left: %g, Top: %g, Fine: 2}' % (*r[:4], r[4] - ox, r[5] - oy)
    go = ['// Code generated by art/ship.py. DO NOT EDIT.', '', 'package main', '',
          '// shipHull is the ship without its parts, from the point on the ground below its middle.', 'var shipHull = frame' + line(rows[0], 150, ROW), '',
          '// shipEarth is what it pushed up when it came down, from the same point.', 'var shipEarth = frame' + line(rows[-1], 150, 10), '',
          '// shipOn is what each part changes on the hull, in the order to draw them, and the plate with the\n// rest of the name.', 'var shipOn = []struct {', 'part string', 'frame', '}{']
    go += ['{"%s", frame%s},' % (n, line(r, 150, ROW)) for n, r in zip([*ALL, 'name'], rows[1:-1])] + ['}', '', '// shipParts are the parts by themselves, from the middle of their foot.', 'var shipParts = map[string]frame{']
    go += ['"%s": %s,' % (n, line(r, i.shape[1] // getattr(i, 'F', 1) // 2, i.shape[0] // getattr(i, 'F', 1) - 8)) for n, r, i in zip([*ALL, *more], rest, off)] + ['}', '', '// carrier is Another with the core, from between the feet.', 'var carrier = frame' + line(rest[-1], 80, 118), '']
    open(os.path.join(HERE, '..', 'shipart.go'), 'w').write('\n'.join(go))


def taken():
    """What the bailiffs of the fourth act took, for the same sheet: the meadow rolled up, a bucket of red and a file."""
    import scene_case
    from paper import DESK
    def paint(draw, w, h, yaw=24, pitch=14): c = Canvas(w, h, w / 2, 8, yaw=yaw, pitch=pitch); draw(c); return c.finish(DESK, front=1)[0]
    def red(c):
        c.hull((0, 15, 0), drum(14, 12, 18, 15), 'gray'); c.hull((0, 29, 0), drum(1.2, 15.8, 18), 'black'); c.hull((0, 30, 0), drum(1, 14, 18), 'red'); c.tube([(-15, 28, 3), (-12, 42, 4), (0, 47, 4), (12, 42, 4), (15, 28, 3)], [1], 'black')
        for a, L in ((.5, 9), (1.1, 16), (1.8, 7), (2.4, 12)): c.tube([(15.6 * np.cos(a), 30, 15.6 * np.sin(a)), (14.6 * np.cos(a), 29 - L, 14.6 * np.sin(a))], [1.7, 1.1], 'red')
    def file(c):
        for i in range(4): c.hull((.6 * (i % 2), 3 + 4.4 * i, 0), slab(19, 2, 13, .5), ('green', 'paper', 'paper', 'green')[i], R=rot('y', (0, 4, -3, 2)[i]))
        c.hull((0, 19, 2), slab(8, .5, 4, .2), 'paper'); c.hull((0, 9.6, 0), slab(20, 9.4, 1.4, .3), 'stamp'); c.hull((0, 19.6, 0), slab(20, .5, 1.4, .2), 'stamp')
    return {'meadow': paint(scene_case.rolls(1)[4], 78, 60, 34), 'red': paint(red, 60, 68), 'file': paint(file, 66, 50)}


def given():
    """What lay in the aisles of the depot: a moon with its ribbon, a dream in a jar and a sea behind a bung."""
    from paper import DESK
    M = DESK | {'moon': (R('584c78', '9484b0', 'd4c8dc', 'fcf0d8', 'ffffff'), .1, .1), 'dream': (R('5c2c8c', '9c5ccc', 'd89cf0', 'ffd8f4', 'ffffff'), .5, .02), 'ice': (R('184860', '3c90b0', '8cd8ec', 'd8faff', 'ffffff'), .9, 0),
                'oak': (R('321a1c', '5c3024', '94582f', 'c4884c', 'ecc080'), .2, .1), 'sea': (R('0c2c60', '1c5ca0', '3c98d8', '88d4f4', 'f0ffff'), .8, .03)}
    def paint(draw, w, h, yaw=18, pitch=12): c = Canvas(w, h, w / 2, 8, yaw=yaw, pitch=pitch); draw(c); return c.finish(M, front=1)[0]
    ringed = lambda c, at, r, w, mat, T=np.eye(3): c.tube([np.array(at, float) + T @ np.array([r * np.cos(a), 0, r * np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 26)], [w], mat)
    def moon(c):
        c.hull((0, 3, 0), slab(20, 3, 14, 1), 'paper'); c.tube([(-20, 6, 9), (-12, 10, 11), (0, 7, 13), (12, 11, 11), (21, 5, 9)], [2.4], 'old'); c.blob((0, 33, 0), 25, 'moon')
        for x, y, z, r in ((-9, 42, 21, 5), (6, 29, 24, 6), (-12, 25, 21, 3.4), (12, 45, 17, 3)): c.blob((x, y, z), (r, r * .9, 1.6), 'old')
        for T in (np.eye(3), rot('x', 90)): ringed(c, (0, 33, 0), 25.4, 1.7, 'stamp', T)
        for k in (-1, 1): c.tube([(0, 59, 0), (9 * k, 66, 2), (14 * k, 60, 3), (0, 59, 1)], [1.8, 2.6, 2, 1.6], 'stamp'); c.tube([(0, 59, 2), (8 * k, 52, 14)], [2, 1.4], 'stamp')
    def dream(c):
        c.hull((0, 4, 0), slab(22, 4, 17, 4), 'rose'); c.hull((0, 10, 0), drum(2, 16, 20), 'brass'); c.hull((0, 27, 0), drum(15, 14, 20, 15), 'dream')
        for x, y, r in ((-5, 26, 5), (3, 29, 6), (8, 25, 4)): c.blob((x, y, 14), (r, r * .8, 2), 'paper')
        for x in (-12, 12): c.tube([(x, 14, 11), (x, 40, 11)], [1], 'ice')
        c.hull((0, 43, 0), drum(2.4, 12, 20), 'brass'); c.blob((0, 48, 0), 4, 'brass')
        for x, y in ((-9, 36), (7, 18), (-2, 38), (10, 35)): c.dot((x, y, 16), 2, 2, hexc('fffcf0'))
    def sea(c):
        T = rot('y', 0); at = np.array([0, 28, 0.])
        for y, r in ((-20, 19), (-10, 23), (0, 24.4), (10, 23), (20, 19)): c.hull(at + (0, y, 0), drum(5.4, r, 22), 'oak', new=y == -20)
        for y, r in ((-20, 20), (-7, 24.4), (7, 24.4), (20, 20)): ringed(c, at + (0, y, 0), r, 1.5, 'gray')
        c.hull((0, 53, 0), drum(.8, 17, 20), 'sea'); c.hull((3, 32, 24), disc(3, 5, 14), 'brass', R=rot('y', -90)); c.tube([(3, 31, 27), (4, 24, 32), (4, 8, 33), (4, 1, 34)], [2.4, 2.6, 3], 'sea')
        c.blob((5, 1, 34), (12, 1.6, 6), 'sea')
        for x, z in ((-4, 36), (13, 35), (5, 39)): c.dot((x, 3, z), 2, 1, hexc('f0ffff'))
    return {'moon': paint(moon, 74, 84), 'dream': paint(dream, 66, 72), 'sea': paint(sea, 74, 76)}


def hoped():
    """What leads to a warm house in the first world of the second saga: postcards, the mitten of a child and a key of glass."""
    from raster import crag
    from snow import WINTER, mitten
    def paint(draw, w, h, yaw=22, pitch=14): c = Canvas(w, h, w / 2, 8, yaw=yaw, pitch=pitch); draw(c); return c.finish(WINTER, front=1)[0]
    def postcards(c):
        for i, (x, a, sky) in enumerate(((-13, 16, 'candy'), (12, -13, 'aqua'), (0, 2, 'sun'))):
            T = rot('y', -20) @ rot('z', a) @ rot('x', -10); at = lambda *v: np.array([x, 27, -5 + 5 * i]) + T @ np.array(v, float)
            c.hull(at(0, 0, 0), slab(21, 15, .8, .4), 'cream', R=T); c.hull(at(0, 3, .8), slab(18, 9, .5, .2), sky, R=T); c.hull(at(0, -7, 1), slab(18, 4.4, .5, .2), 'snow', R=T)
            c.blob(at(-8, 5, 1.6), (4, 4, .8), 'post' if sky != 'sun' else 'carrot', R=T); c.tube([at(8, -6, 2), at(9, 2, 2), at(8, 7, 2)], [1.1, .8], 'wood')
            for k in range(5): b = -.3 + .95 * k; c.tube([at(8, 7, 2), at(8 + 6 * np.cos(b), 7 + 3 * np.sin(b) - .5, 2)], [1.4, .6], 'green', new=k == 0)
        c.hull((0, 3, 3), crag(4, 26, 4, 12, 24, .06), 'snow')
    def red(c): mitten(c, (0, 32, 0), rot('z', -10) @ rot('y', -72), 7.2); c.tube([(4, 9, 0), (9, 3, 7), (20, 1, 8), (26, 3, 6)], [1.5, 1.1], 'wool')
    def glass(c):
        T = rot('y', -14) @ rot('z', -22); at = lambda *v: np.array([0, 28, 0]) + T @ np.array(v, float)
        c.tube([at(-15 + 11 * np.cos(a), 11 * np.sin(a), 0) for a in np.linspace(0, 2 * np.pi, 26)], [3], 'brass'); c.hull(at(-15, 0, 0), disc(1.4, 8.6, 18), 'ice', R=T @ rot('y', 90))
        c.tube([at(-15, 0, 2), at(-15, 6, 2)], [1.4, .7], 'green'); c.tube([at(-15, -1, 2), at(-20, 4, 2)], [1.4, .6], 'green'); c.tube([at(-15, -1, 2), at(-10, 4, 2)], [1.4, .6], 'green')
        c.tube([at(-3.4, 0, 0), at(29, 0, 0)], [2.8], 'brass')
        for x, y in ((18, 9), (26, 11)): c.hull(at(x, -y / 2, 0), slab(2.6, y / 2, 1.8, .4), 'brass', R=T)
        for x in (1, 6): c.tube([at(x, 3 * np.cos(a), 3 * np.sin(a)) for a in np.linspace(0, 6.3, 13)], [1.2], 'brass')
    return {'postcards': paint(postcards, 82, 64), 'mitten': paint(red, 66, 72), 'glasskey': paint(glass, 80, 62)}


def settled():
    """What the first two crates of the second saga leave behind: a pot holder for the good one, and a cloth that rustles a moment too late."""
    from oven import MATS as BAKERY
    MORE = BAKERY | {'pad': (R('8c6450', 'c4987c', 'f0d4a8', 'fff0d0'), .1, .1), 'scorch': (R('201418', '3c2428', '5c3c34'), 0, 0), 'edge': (R('184c50', '2c8480', '68bcb0', 'b4ecdc'), .1, .06),
                     'silk': (R('44388c', '6c68c0', '94a8e0', 'b8e8ec', 'f4ffff'), .6, .1)}
    def paint(draw, w, h): c = Canvas(w, h, w / 2, 8, yaw=18, pitch=12); draw(c); return c.finish(MORE, front=1)[0]
    def holder(c):
        T = rot('y', -12) @ rot('z', 45); at = lambda *v: np.array([0, 30, 0]) + T @ np.array(v, float)
        c.hull(at(0, 0, 0), slab(18, 18, 3, 2.4), 'pad', R=T); p = [(-17, -17), (17, -17), (17, 17), (-17, 17), (-17, -17)]
        for a, b in zip(p, p[1:]): c.tube([at(*a, 1.4), at(*b, 1.4)], [2.6], 'edge')
        for k in range(-12, 13, 6): [c.tube([at(k, -14, 3), at(k, 14, 3)], [.7], 'edge'), c.tube([at(-14, k, 3), at(14, k, 3)], [.7], 'edge')]
        c.tube([at(17 + 5 * np.cos(a), 17 + 5 * np.sin(a), 1) for a in np.linspace(-2.2, 3.6, 14)], [1.5], 'edge'); c.hull(at(-10, -7, 3), slab(5, 6, 1, 2), 'scorch', R=T)
        for s in (-1, 1): c.blob(at(4 + 2.4 * s, 4 - 2.4 * s, 3.6), (3.6, 3.6, 1.6), 'cream', R=T)
        c.hull(at(1.6, 1.6, 3.6), slab(3, 3, 1.2, .4), 'cream', R=T)
    def cloth(c):
        x = np.linspace(-26, 26, 14); top = [np.array([u, 41 + 4 * np.sin(u / 7), 5 * np.sin(u / 5)]) for u in x]; low = [np.array([u * 1.06, 10 + 5 * np.sin(u / 6 + 1), 6 * np.sin(u / 5 + .6)]) for u in x]
        for i in range(13): d = top[i + 1] - top[i]; c.poly([top[i], top[i + 1], low[i + 1], low[i]], 'silk', normal=(-d[2] / 3, -.5, .8), new=i == 0)
        c.tube(top, [1.5], 'silk'); [c.tube([p, p + (0, -5, 1)], [.9, .5], 'silk') for p in low]
        for k in (1, 2): c.tube([(31 + 4 * k, 26 + 11 * np.sin(a) * (.6 + .3 * k), 0) + np.array([4 * np.cos(a), 0, 0]) for a in np.linspace(-1.1, 1.1, 9)], [1], 'ice')
    return {'holder': paint(holder, 74, 72), 'cloth': paint(cloth, 92, 64)}


def laughed():
    """The poster from the tent of the penguin, on which somebody was cut out, and the crate with what a whole town has lost."""
    sys.path.insert(0, os.path.join(HERE, 'concept')); import story_guffaw
    def poster(c):
        T = rot('y', -8) @ rot('z', 3); at = lambda x, y, z=0: T @ np.array([x, y, z], float)
        c.hull(at(0, 31), slab(20, 28, .8, .3), 'glass', R=T); c.hull(at(0, 31, .8), slab(18, 26, .4, .2), 'butter', R=T); [c.hull(at(x, 60, 1.4), slab(2.2, 1.4, .8, .3), 'tin', R=T) for x in (-15, 15)]
        for y, w in ((52, 13), (14, 12), (9.4, 8)): c.tube([at(-w, y, 1.8), at(w, y, 1.8)], [1.2], 'plume')
        c.hull(at(-8, 27, 1.8), slab(4.4, 8, .5, .2), 'suit', R=T); c.hull(at(-7.4, 26, 2.4), slab(2.2, 6.4, .4, .2), 'white', R=T); c.hull(at(-8, 37.4, 1.8), slab(6.4, .9, .5, .2), 'suit', R=T); c.hull(at(-8, 42, 1.8), slab(4.2, 4, .5, .2), 'suit', R=T)
        P = [(4, 20), (4, 29), (2, 33), (4, 40), (9, 42), (13, 38), (13, 31), (12, 20)]; c.poly([at(x, y, 1.6) for x, y in P], 'white', normal=(.2, .4, .9), new=False)
        for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
            n = max(int(np.hypot(x1 - x0, y1 - y0) / 1.6), 1); [c.mark(at(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, 2), hexc('4c3460'), 3) for k in range(0, n, 2)]
    c = Canvas(60, 78, 30, 8, yaw=14, pitch=8); poster(c); img, ox, oy = story_guffaw.crate(False, 5.); return {'poster': c.finish(story_guffaw.MATS, front=1)[0], 'laugh': img}


def crowned():
    """A crown that somebody has cut from yellow paper. There is something to read on the inside."""
    from picnic import PICNIC
    c = Canvas(80, 62, 40, 12, yaw=24, pitch=30)
    for i in range(8):
        a, b = .7854 * i, .7854 * (i + 1); m = (a + b) / 2; q = lambda t, r, y: (r * np.cos(t), y, r * np.sin(t))
        c.poly([q(a, 24, 0), q(b, 24, 0), q(b, 26, 14), q(m, 28, 29), q(a, 26, 14)], 'crown', normal=(np.cos(m), .3, np.sin(m)) if np.sin(m) > -.2 else (-np.cos(m), .5, -np.sin(m)), new=True)
    for i in range(3):
        for t in np.arange(4.05, 5.5, .034): (int(t * 61 + i * 7) % 5) and c.mark((23.6 * np.cos(t), 11 - 3.6 * i, 23.6 * np.sin(t)), -2.6, 3)
    return {'papercrown': c.finish(PICNIC, front=1)[0]}


def papered():
    """A roll of the wallpaper of Number 44, with hills on it."""
    from scene_low import SEA
    c = Canvas(130, 90, 65, 10, yaw=0, pitch=16); w = np.array([52., 0, 0]); c.tube([(-26, 9, 0), (26, 9, 0)], [8.4], 'mint'); c.new()
    P = [np.array([-26, 9 + 9 * np.sin(t), 9 * np.cos(t)]) for t in np.linspace(1.57, -1.2, 9)] + [np.array([-26, .4 + .1 * k, 9 + 5 * k]) for k in range(1, 7)]
    for p, q in zip(P, P[1:]): c.poly([p, p + w, q + w, q], 'mint', new=False)
    for k, (p, q) in enumerate(zip(P, P[1:])):
        for x in np.arange(0, 52, .8):
            for u in (0, .33, .66):
                v = p * (1 - u) + q * u + (x, 0, 0); h = (k + u) * 1.1 % 4.4; g = 2.2 + 1.5 * np.cos(x * .42 + 3 * ((k + u) * 1.1 // 4.4))
                if abs(h - g) < .5: c.mark(v, hexc('ecfcd8'), 4)
                elif h > g: c.mark(v, hexc('4c8070'), 4)
    c.blob((26.4, 9, 0), (.8, 5.4, 5.4), 'cream'); c.blob((27, 9, 0), (.8, 2.6, 2.6), 'black'); return {'wallpaper': c.finish(SEA, front=1)[0]}


def asked():
    """What the two keepers of a colour hand over: the sketchbook of the painter and a feather that has gone grey."""
    from bay import BAY
    from snow import WINTER
    MORE = WINTER | BAY | {'plume': (R('4c4450', '7c7480', 'aca4a8', 'd8d0cc', 'f4ece4'), .1, .06), 'faint': (R('8c6c78', 'bc98a0', 'e4c4c8'), .1, .06)}
    def paint(draw, w, h, yaw=14, pitch=16): c = Canvas(w, h, w / 2, 8, yaw=yaw, pitch=pitch); draw(c); return c.finish(MORE, front=1)[0]
    def book(c):
        for s in (-1, 1):
            T = rot('x', -28) @ rot('y', 16 * s); at = lambda *v: np.array([14.5 * s, 24, 0]) + T @ np.array(v, float)
            c.hull(at(0, 0, -1.4), slab(15.4, 20.4, 1.2, .6), 'deep', R=T); c.hull(at(0, 0, .8), slab(14, 18.8, 1.4, .3), 'paper', R=T)
        T = rot('x', -28) @ rot('y', 16); at = lambda *v: np.array([14.5, 24, 0]) + T @ np.array(v, float)
        [c.tube([at(x, -9 + 5 * i + 1.6 * abs(np.sin(x / 3)), 2.8) for x in np.linspace(-10, 10, 14)], [.6], 'wet') for i in range(2)]; c.hull(at(3, 6, 2.6), slab(7, 5, .4, .2), 'almost', R=T)      # the sky as far as he remembers it
        T = rot('x', -28) @ rot('y', -16); at = lambda *v: np.array([-14.5, 24, 0]) + T @ np.array(v, float)
        c.hull(at(0, -1, 2.6), slab(2.4, 9, .4, .3), 'almost', R=T); c.hull(at(0, 9.4, 2.6), slab(3.4, 1, .4, .2), 'ink', R=T); c.tube([at(-9, -11, 2.8), at(9, -11, 2.8)], [.6], 'ink')
        c.tube([(30, 5, 12), (44, 26, 4)], [1.5, 1.2], 'timber'); c.tube([(27.6, 1.6, 13), (30.4, 5.6, 12)], [.8, 2.4], 'wet')
    def feather(c):
        q = [np.array([-22 + 44 * t, 6 + 40 * t - 10 * t * t + 6 * np.sin(t * 3), 0.]) for t in np.linspace(0, 1, 16)]
        for i in range(3, 15):
            d = q[i + 1] - q[i - 1] if i < 15 else q[i] - q[i - 1]; d /= np.linalg.norm(d); n = np.array([-d[1], d[0], 0]); w = 11 * np.sin(np.pi * ((i - 2) / 14) ** .8) + 2
            for s in (-1, 1): c.tube([q[i], q[i] + n * s * w * .6 + d * 4, q[i] + n * s * w + d * 9], [2.2, 2, .7], 'faint' if i == 13 else 'plume', new=i % 4 == 0)
        c.tube(q, [1.3, .7], 'paper')
    return {'sketchbook': paint(book, 100, 66), 'feather': paint(feather, 76, 66, 0, 6)}


def posted():
    """What nobody can sort: the key to an empty shelf with its label, and a parcel without a name."""
    import scene_post, story_post
    from clock import drum
    c = Canvas(110, 60, 55, 30, yaw=0, pitch=10); c.tube([(-30 + 9 * np.cos(a), 9 * np.sin(a), 0) for a in np.linspace(0, 6.3, 25)], [2.4], 'post'); c.tube([(-21, 0, 0), (26, 0, 0)], [2.2], 'post')
    for x, h in ((24, 5), (17, 3.6)): c.hull((x, -6, 0), slab(2, h, 1.6, .3), 'post')
    c.hull((-19, 0, 0), drum(1.6, 3.6, 14, 3.6), 'iron', R=np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1.]])); c.tube([(-37, -5, 2), (-42, -14, 3), (-34, -19, 3)], [.8], 'white'); c.hull((-30, -20, 3), slab(7, 4.6, .6, .2), 'cream')
    for x in np.arange(0, 9, .5):
        if int(x) % 3 != 2: c.mark((-34.4 + x, -20, 4), hexc('4c3460'), 3)
    return {'key': c.finish(scene_post.low.SEA, front=1)[0], 'nameless': story_post.made(76, 74, lambda c: story_post.parcel(c, k=1.3), 18, 14, 10)[0]}


def outgrown():
    """A shell as small as a button. Somebody grew."""
    import story_shelf
    return dict(buttonshell=np.pad(story_shelf.made(44, 26, lambda c: story_shelf.button_shell(c, (6, 1, 0), .5), 0, 12, 5)[0], ((2, 2), (2, 2), (0, 0))))


def forgotten():
    """What was left behind when it rained: a torch, a calendar with one page and the blotting paper, on which only two words can be read, and backwards."""
    import nightboy, story_yesterday as past
    from stage import Stage, hx
    def torch(c):
        D = rot('z', 14); g = lambda x, y=0, z=0: D @ np.array([x, y, z], float); c.tube([g(-24), g(8)], [5], 'torch'); c.tube([g(7), g(18)], [5.4, 10.5], 'torch'); c.hull(g(19), slab(1.6, 11, 11, 3), 'torch', R=D); c.blob(g(20.6), (2, 9.4, 9.4), 'beam', R=D); c.hull(g(-4, 4.6), slab(3.2, 1.2, 2, .5), 'glove', R=D); c.hull(g(-25), slab(1.4, 5.4, 5.4, 1.4), 'glove', R=D)
        for x in (-19, -16, -13): c.tube([g(x, 5.2 * np.cos(a), 5.2 * np.sin(a)) for a in np.linspace(0, 6.3, 19)], [.7], 'sheet', new=False)
    def flat(s, x0, y0, x1, y1, w):
        im = Image.fromarray((np.clip(s.a[y0:y1, x0:x1], 0, 1) * 255).round().astype(np.uint8)); a = np.array(im.resize((w, round(w * (y1 - y0) / (x1 - x0))), Image.BOX)); a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); out = np.zeros((a.shape[0] + 10, a.shape[1] + 10, 4), np.uint8); out[4:-4, 4:-4] = (*hexc('181230'), 255); out[5:-5, 5:-5] = a; return out
    c = Canvas(72, 56, 36, 28, yaw=30, pitch=10); torch(c)
    b = Stage(); b.a = b.a.astype(np.float32); b.a[:] = hx('3c3454'); past.paper(b, 60, 90, 580, 390, 'd4b4bc', folds=(), seed=6); r = np.random.default_rng(8); yy, xx = np.mgrid[0:480, 0:640].astype(float)
    for _ in range(9): x, y, w = r.uniform(110, 530), r.uniform(120, 360), r.uniform(4, 13); m = np.hypot(xx - x, yy - y) < w * (1 + .25 * np.sin(5 * np.arctan2(yy - y, xx - x) + x)); b.a[m] = b.a[m] * .62 + hx('5c6ca4') * .38
    dry = b.a.copy(); l = Stage(); l.a = dry[:, ::-1].astype(np.float32); past.write(l, 'To the', 130, 120, 84, '4c5890', seed=5, k=12); wave = np.sin(xx / 9) * 5 + np.sin(xx / 5.3 + 1) * 3
    for y, x0, x1 in ((246, 130, 420), (320, 150, 380)): l.a[(np.abs(yy - y - wave) < 4) & (xx > x0) & (xx < x1) & (np.sin(xx / 23) > -.6)] = hx('6c74a8')
    b.a = l.a[:, ::-1]
    return {'torch': c.finish(nightboy.MATS, front=1)[0], 'calendar': flat(past.lastpage(), 176, 36, 466, 404, 50), 'blotting': flat(b, 64, 94, 576, 386, 80)}


def agreed():
    """One garden on two papers, which say the same, and a ballot from the time before."""
    import story_evenfield as even
    from stage import Stage, hx
    def flat(s, x0, y0, x1, y1, w):
        im = Image.fromarray((np.clip(s.a[y0:y1, x0:x1], 0, 1) * 255).round().astype(np.uint8)); a = np.array(im.resize((w, round(w * (y1 - y0) / (x1 - x0))), Image.BOX)); a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); out = np.zeros((a.shape[0] + 10, a.shape[1] + 10, 4), np.uint8); out[4:-4, 4:-4] = (*hexc('181230'), 255); out[5:-5, 5:-5] = a; return out
    def paper(edge): s = Stage(); s.a = s.a.astype(np.float32); s.a[:] = hx('3c3454'); even.deed(s, 320, 220, edge); return flat(s, 196, 80, 444, 360, 56)
    return dict(deed_left=paper('74b8a8'), deed_right=paper('a894d4'), old_ballot=flat(even.ballot(), 186, 54, 454, 374, 54))


def worn():
    """A ring of ribbon, still round from the hat, with its bow."""
    import hattipper
    c = Canvas(64, 50, 32, 28, yaw=20, pitch=24); c.stretched = True; ring = [(20 * np.cos(t), 0, 20 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)]
    for y in (-3, 0, 3): c.tube([np.add(q, (0, y, 0)) for q in ring], [2.4], 'lilac', new=y == -3)
    for z in (-1, 1): c.blob((7.5 * z, 1, 22), (5.6, 4.4, 2.4), 'lilac'); c.tube([(1.5 * z, -1, 23), (5 * z, -10, 24)], [2.2, 2.8], 'lilac')
    c.blob((0, 1, 24), (2.4, 3, 2), 'honey'); return dict(hatband=c.finish(hattipper.MATS, front=1)[0])


def look(out):
    from concurrent.futures import ProcessPoolExecutor
    import raster
    with raster.fine(2), ProcessPoolExecutor(4) as ex: ims = list(ex.map(one, ['hull', 'whole', *PARTS]))
    W = sum(i.shape[1] for i in ims[2:]); s = Image.new('RGBA', (max(W, 640), 290), (92, 78, 88, 255)); x = 0
    s.alpha_composite(Image.fromarray(ims[0]), (0, 0)); s.alpha_composite(Image.fromarray(ims[1]), (320, 0))
    for i in ims[2:]: s.alpha_composite(Image.fromarray(i), (x, 290 - i.shape[0])); x += i.shape[1]
    s.resize((s.width * 3, s.height * 3), 0).save(out)


if __name__ == '__main__': look(sys.argv[1]) if len(sys.argv) > 1 else assets()
