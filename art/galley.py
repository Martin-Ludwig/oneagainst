"""The galley of the ship, the one room that every act comes back to. Whatever plays there starts with kitchen().

The wall never changes, or nobody would know the room again. What the two bring home with them lies
on top of it: things() paints a sheet of small pictures, and the game puts each of them up once its
part of the story was told (galley.go), in every still that shows the room."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))
import acts, build, raster
from clock import drum
from raster import Canvas, hexc, rot
from scene import noise, ramp
from stage import *

WINDOW, GLASS = (252, 152), 62                                                        # the middle of the round window
HOB = (408, 236)                                                                       # the middle of the top of the stove
MATS = {k: ([hexc(c) for c in cs], .1) for k, cs in dict(
    copper=('4c2430', '94483c', 'cc7848', 'f0b070', 'ffe0a8'), black=('1c1a2c', '34344c', '545874', '8088a0'), enamel=('6c6480', 'b0a8b8', 'e4dcd8', 'ffffff'), blue=('24406c', '3c70a0', '6cacc8', 'b8e0e8'),
    rose=('6c2c48', 'a8486c', 'd87c8c', 'f8b8b0'), green=('24402c', '3c6c40', '6c9c50', 'a8cc70'), straw=('5c3c34', '94683c', 'c89c58', 'f0d490'), white=('5c5470', 'a8a0b4', 'e4dcd8', 'ffffff'), red=('5c1c34', '9c3040', 'd04c4c', 'f08870'), mustard=('74482c', 'b8782c', 'e4ac48', 'f8dc88'),
    wood=('2c1c34', '4c3044', '74484c', '9c6c54', 'c89868'), leather=('2c1a24', '54303c', '845040', 'b88058'), brass=('6c4420', 'b07c30', 'e8bc50', 'fff0a0'), dark=('0c0a14', '1c1828', '2c2840')).items()}
PEG, PIN, NOTE, MEDAL = (116, 60), (440, 132), (436, 180), (492, 176)                                  # where a ring hangs, and where notes are pinned beside the stove
TAP = 4                                                                               # a pixel of the room, as large as one of the figures


def done(c): return c.finish(MATS, front=1)[0], c.ox, c.h - c.oy


DIM = np.array([.80, .76, .86], np.float32)                                            # what hangs on the wall stays behind the two


def put(s, c, x, y): img, ox, oy = done(c); s.sprite(img, ox, oy, x, y, TAP, tint=DIM)


def disc(s, xx, yy, x, y, r, col): s.a[np.hypot(xx + .5 - x, yy + .5 - y) < r] = hx(col)


def pipe(s, x0, y0, x1, y1, col='7c7890'):
    """A pipe that runs straight across or straight down, 12 thick, with the light on its upper left."""
    for a, b, k in ((0, 12, 1), (0, 4, 1.35), (8, 12, .62)):
        if y0 == y1: s.a[y0 + a:y0 + b, x0:x1] = np.minimum(hx(col) * k, 1)
        else: s.a[y0:y1, x0 + a:x0 + b] = np.minimum(hx(col) * k, 1)
    if y0 == y1: s.a[y0 + 12:y0 + 20, x0:x1] *= .72
    else: s.a[y0:y1, x0 + 12:x0 + 20] *= .76


def band(s, x, y, w, h, col):
    """What holds a pipe together where it has been mended."""
    s.a[y:y + h, x:x + w] = hx(col); s.a[y:y + 4, x:x + w] = np.minimum(hx(col) * 1.35, 1); s.a[y + h - 4:y + h, x:x + w] = hx(col) * .65


def wall(s, xx, yy):
    s.a[:] = ramp(yy / 380, [(0, '34344f'), (.5, '55557a'), (1, '44405c')]); s.a *= .86 + .28 * noise(480, 640, 90, 3, 5)[..., None]
    for x0, x1, y0, y1, k in ((0, 148, 0, 132, 1.), (148, 356, 0, 60, .95), (0, 88, 132, 264, .93), (88, 356, 60, 264, 1.03), (356, 500, 0, 264, .96), (500, 640, 0, 148, 1.02), (500, 640, 148, 264, .92)):   # no two plates are alike
        s.a[y0:y1, x0:x1] *= k; s.a[y0:y1, x0:x0 + 4] *= 1.14; s.a[y0:y0 + 4, x0:x1] *= 1.12; s.a[y0:y1, x1 - 4:x1] *= .68; s.a[y1 - 4:y1, x0:x1] *= .70
        for x in (x0 + 12, x1 - 16):
            for y in (y0 + 12, y1 - 16): s.a[y:y + 4, x:x + 4] = hx('8c88a4')
    s.a[204:248, 520:588] = hx('6c5868'); s.a[204:208, 520:588] = hx('94808c'); s.a[244:248, 520:588] = hx('443848')                       # a patch, she could not leave it alone
    for x in (524, 580):
        for y in (212, 236): s.a[y:y + 4, x:x + 4] = hx('c0a8a8')
    m = (yy >= 264) & (yy < 332); s.a[m] = (ramp((yy - 264) / 70, [(0, '6c4850'), (1, '4c3040')]) * (.9 + .2 * noise(480, 640, 30, 2, 8)[..., None]))[m]      # planks below
    for x in range(20, 640, 44): s.a[272:332, x:x + 4] *= .66; s.a[272:332, x + 4:x + 8] *= 1.12
    s.a[260:264] = hx('a07864'); s.a[264:272] = hx('744c50'); s.a[272:276] *= .7
    m = yy >= 332; s.a[m] = ramp((yy - 332) / 60, [(0, '6c4c50'), (1, '241a30')])[m]; s.a[332:336] *= 1.2; s.a = s.a.astype(np.float32)


def window(s, xx, yy, back):
    x, y = WINDOW; back = np.roll(back, (x - 320, y - 158), (1, 0))
    disc(s, xx, yy, x + 4, y + 6, GLASS + 22, '2c2844')
    for r, col in ((GLASS + 20, '5c5470'), (GLASS + 16, 'a89cac'), (GLASS + 8, '7c7490'), (GLASS + 4, '342c4c')): disc(s, xx, yy, x, y, r, col)
    for a in np.radians(np.arange(8) * 45 + 22): u, v = int(x + (GLASS + 12) * np.cos(a)) // 4 * 4, int(y + (GLASS + 12) * np.sin(a)) // 4 * 4; s.a[v:v + 4, u:u + 4] = hx('e8d8c8')
    m = np.hypot(xx + .5 - x, yy + .5 - y) < GLASS; s.a[m] = back[m]; s.a[m & (np.abs(xx + yy - x - y + 58) < 10)] *= 1.2


def stove(s, xx, yy, lit):
    """A small one, but it has cooked for a long time: the wall behind it shows every soup."""
    x, y = HOB
    s.a *= (1 - .42 * np.exp(-(((xx - x) / 66) ** 2 + ((yy - y + 26) / 66) ** 2)))[..., None]; r = np.random.default_rng(4)
    for _ in range(16): u, v = int(x + r.normal() * 34) // 4 * 4, int(y - 16 - abs(r.normal()) * 40) // 4 * 4; s.a[v:v + 4, u:u + 4] *= (.74, 1.24)[int(r.integers(2))]
    pipe(s, x - 32, 40, x - 32, y - 4, '4c4c64'); band(s, x - 36, 92, 20, 12, 'b07c44'); band(s, x - 36, 180, 20, 8, '74708c')
    s.a[y + 8:y + 104, x - 52:x + 52] = hx('3c3c54'); s.a[y + 8:y + 104, x - 52:x - 48] = hx('6c6c88'); s.a[y + 8:y + 104, x + 48:x + 52] = hx('24243a'); s.a[y + 100:y + 112, x - 48:x - 36] = hx('24243a'); s.a[y + 100:y + 112, x + 36:x + 48] = hx('24243a')
    s.a[y + 8:y + 12, x - 52:x + 52] *= .6; s.a[y + 16:y + 20, x - 44:x + 44] = hx('d07468')
    for u, col in ((x + 28, 'e8bc50'), (x + 40, 'e8bc50')): s.a[y + 24:y + 28, u:u + 4] = hx(col)
    door = (np.abs(xx + .5 - x + 8) < 26) & (yy >= y + 26) & (yy < y + 72); s.a[door] = hx('b07c44'); hole = (np.abs(xx + .5 - x + 8) < 22) & (yy >= y + 32) & (yy < y + 68)
    s.a[hole] = (ramp((yy - y - 32) / 36, [(0, 'a83c28'), (.5, 'f08838'), (1, 'ffe080')]) if lit else ramp((yy - y - 32) / 36, [(0, '140e1c'), (1, '3c2028')]))[hole]
    for u in (x - 20, x - 8, x + 4): s.a[y + 32:y + 68, u:u + 4] = hx('2c2438')
    s.a[y:y + 8, x - 60:x + 60] = hx('dcd4dc'); s.a[y:y + 4, x - 60:x + 60] = hx('fffaf4'); s.a[y + 4:y + 8, x - 60:x + 60] = hx('a49cb4')


def cups(s):
    """No two cups are alike. Two have lost their handles. The peg beside them waits for what the sea will bring."""
    s.a[96:104, 8:80] = hx('9c6c54') * DIM; s.a[96:100, 8:80] = hx('c89868') * DIM; s.a[104:112, 12:80] *= .7
    for x in (16, 68): s.a[104:120, x:x + 4] = hx('54303c')
    for x, r, h, mat, handle in ((20, 2.8, 4.6, 'mustard', 1), (46, 1.9, 6.4, 'enamel', 0), (67, 2.6, 3.4, 'blue', 0)):
        c = Canvas(24, 20, 12, 3, yaw=0, pitch=12); c.hull((0, h / 2, 0), drum(h / 2, r, 16), mat); c.hull((0, h, 0), drum(.3, r - 1, 16), 'dark')
        if handle: c.tube([(r, h * .8, 0), (r + 1.8, h * .7, 0), (r + 1.8, h * .3, 0), (r, h * .2, 0)], [.45], mat)
        put(s, c, x, 100)
    x, y = PEG; s.a[y - 4:y + 4, x - 4:x + 4] = hx('c0943c'); s.a[y + 4:y + 8, x - 4:x + 4] *= .6


def pans(s):
    """Round ones with long handles, and two ladles."""
    s.a[76:80, 460:632] = hx('e8bc50'); s.a[80:84, 460:632] = hx('8c5834')
    for x in (464, 624): s.a[64:76, x:x + 4] = hx('8c5834')
    for x, r, long, mat in ((524, 5, 6, 'copper'), (568, 6, 4, 'black'), (608, 4, 8, 'copper')):
        c = Canvas(28, 44, 14, 3, yaw=0, pitch=0); top = 38; c.tube([(0, top, 0), (0, top - long - 2, 0)], [1.1], mat)
        c.hull((0, top - long - r, 0), drum(1.5, r, 24), mat, R=rot('x', 90)); c.blob((-r * .1, top - long - r - .4, 1), (r * .74, r * .74, 1.6), mat)
        put(s, c, x, 76 + 38 * TAP + 6)
    for x, long in ((476, 12), (492, 15)): c = Canvas(12, 34, 6, 3, yaw=0, pitch=0); c.tube([(0, 28, 0), (0, 28 - long, 0)], [.7], 'enamel'); c.blob((.8, 27 - long, 0), (2.8, 2, 2.4), 'enamel'); put(s, c, x, 76 + 28 * TAP + 6)


def herbs(s):
    """They dry in a net, where the stove is warm."""
    c = Canvas(24, 34, 12, 3, yaw=0, pitch=0); c.tube([(0, 24, 0), (0, 20, 0)], [.6], 'straw')
    for x, y, r in ((0, 14, 3.4), (-2, 11, 3), (2, 10.4, 3.2), (0, 8, 2.6), (1, 16, 2.4)): c.blob((x, y, 0), (r, r * .9, r * .8), 'green')
    for t in (-1, 0, 1): c.tube([(0, 20, 3), (4 * t, 13, 4), (2.6 * t, 8.4, 4), (0, 5.4, 2)], [.35], 'straw')
    for y in (10, 14.4): c.tube([(-4, y, 3), (0, y - 1.2, 5), (4, y, 3)], [.35], 'straw')
    put(s, c, 440, 36 + 24 * TAP - 4)


def hooks(s, hers):
    """His belt of cartridges, and beside it her rag as soon as she lives here."""
    s.a[88:96, 336:364] = hx('9c6c54'); s.a[88:92, 336:364] = hx('c89868')
    if hers: s.a[96:100, 356:360] = hx('e8bc50'); s.a[100:136, 352:364] = hx('9c94ac'); s.a[100:132, 352:356] = hx('d4ccd4'); s.a[116:120, 352:364] = hx('34a49c'); s.a[128:132, 352:364] = hx('34a49c')
    s.a[96:100, 340:344] = hx('e8bc50'); s.a[100:152, 336:340] = hx('54303c'); s.a[100:148, 344:348] = hx('54303c'); s.a[148:152, 336:348] = hx('845040')
    for y in range(108, 146, 8): s.a[y:y + 4, 336:340] = hx('e8bc50'); s.a[y:y + 4, 344:348] = hx('c88c38')


def curtains(s):
    """She has sewn them herself, as one sees at the hem."""
    x, y = WINDOW
    for k in (-1, 1):
        for j in range(5):
            u = x + k * (52 + j * 8) - 4
            for i in range(8):                                                           # one fold, round at the hem
                low = 232 + 4 * (j % 2) + int(3 * np.sin((i + .5) / 8 * np.pi))
                for v in range(76, low): w = u + i + k * int(max(0, 1 - abs(v - 176) / 60) ** 1.4 * (4 - j) * 5); s.a[v, w] = hx('a0546a') * (.72 + .3 * (j % 2)) * (1.1 if i < 2 else 1) if v < low - 8 else hx('34a49c')
        w = x + k * 78 - 14; s.a[172:180, w:w + 28] = hx('e8bc50')
    s.a[68:76, x - 96:x + 96] = hx('c89868'); s.a[72:76, x - 96:x + 96] = hx('74484c')
    for u in (x - 104, x + 96): s.a[64:80, u:u + 8] = hx('e8bc50')


def pipes(s, bands=((40, 'b07c44'), (204, 'a86464'), (300, '94808c'), (520, 'b07c44'))):
    pipe(s, 0, 24, 640, 24, '6c6884')
    for x, col in bands: band(s, x, 20, 24, 20, col)


def kitchen(back=None, lamp=.28, hers=True, lit=True):
    """The room with back in the window, or the evening. hers: Riva lives on board. lit: the fire is burning."""
    if back is None: from story_dusk import sky; back = sky(.8, 0).a
    s = Stage(); yy, xx = np.mgrid[0:480, 0:640].astype(float); wall(s, xx, yy); window(s, xx, yy, back)
    pipes(s)
    stove(s, xx, yy, lit); cups(s); pans(s); herbs(s); hooks(s, hers)
    if hers: curtains(s)
    s.a = s.a.astype(np.float32); s.glow(560, 120, 320, 260, 'ffb060', lamp)
    if lit: s.glow(HOB[0] - 8, HOB[1] + 50, 200, 150, 'ff9040', .35)
    return s


# ---------------------------------------------------------------- what comes on board later

def lifebelt():
    """From Low Tide, with a piece of rope."""
    c = Canvas(20, 20, 10, 3, yaw=0, pitch=0); r = 4.4
    for k in range(8): c.tube([(r * np.sin(a), 6 + r * np.cos(a), 0) for a in np.radians(np.linspace(k * 45 - 22, k * 45 + 22, 7))], [1.7], ('white', 'red')[k % 2], new=k == 0)
    c.tube([(0, 11, 1), (0, 13.4, 1)], [.5], 'straw'); return c


def lists():
    """What he has promised and what she has repaired, on two sheets that will never be long enough. They hang above the cups."""
    a = np.zeros((9, 21, 4), np.uint8)
    for x0, col, pin, words in ((0, 'fcf0d4', 'd04c4c', (6, 4, 7)), (12, 'd8e8ec', '34a49c', (4, 6, 5))):
        a[1:, x0:x0 + 9, :3] = (hx(col) * 255).astype(np.uint8); a[1:, x0:x0 + 9, 3] = 255; a[8, x0:x0 + 9, :3] = (hx(col) * 180).astype(np.uint8)
        for y, w in zip((3, 5, 7), words): a[y, x0 + 1:x0 + 1 + w, :3] = (hx('6c5878') * 255).astype(np.uint8)
        a[0:2, x0 + 4, :3] = (hx(pin) * 255).astype(np.uint8); a[0:2, x0 + 4, 3] = 255
    return a


def number():
    """The slip of paper from the queue."""
    a = np.zeros((9, 13, 4), np.uint8); a[1:, :, :3] = (hx('ece0c8') * 255).astype(np.uint8); a[1:, :, 3] = 255; a[8, :, :3] = (hx('b0a090') * 255).astype(np.uint8)
    for x0, rows in ((1, ('101', '101', '111', '001', '001')), (5, ('111', '101', '101', '101', '111')), (9, ('111', '101', '101', '101', '111'))):
        for y, row in enumerate(rows):
            for x, on in enumerate(row):
                if on == '1': a[y + 3, x0 + x, :3] = (hx('a83448') * 255).astype(np.uint8)
    a[0:2, 6, :3] = (hx('34a49c') * 255).astype(np.uint8); a[0:2, 6, 3] = 255; return a


def recipe():
    """Page 13, with its other side to the front."""
    a = np.zeros((11, 9, 4), np.uint8); a[1:, :, :3] = (hx('e8d8b4') * 255).astype(np.uint8); a[1:, :, 3] = 255; a[10, :, :3] = (hx('b49c84') * 255).astype(np.uint8); a[1:, 0, :3] = (hx('34a49c') * 255).astype(np.uint8)
    for y, w in ((3, 4), (5, 6), (7, 5), (9, 3)): a[y, 2:2 + w, :3] = (hx('846c74') * 255).astype(np.uint8)
    a[0:2, 4, :3] = (hx('d04c4c') * 255).astype(np.uint8); a[0:2, 4, 3] = 255; return a


def medal():
    """The medal for modesty. The baker does not need it any more."""
    ink = dict(l='a884dc', d='6c4cac', w='fff8e4', g='f0c040'); rows = ('  lllll  ', ' lwwwwwl ', 'llwgggwll', 'dlwgggwld', 'llwgggwll', ' lwwwwwl ', '  lllll  ', ' ll   ll ', ' dl   ld ', ' ll   ll ', ' l     l ')
    a = np.zeros((len(rows), 9, 4), np.uint8)
    for y, row in enumerate(rows):
        for x, q in enumerate(row):
            if q != ' ': a[y, x] = (*(hx(ink[q]) * 255).astype(np.uint8), 255)
    return a


THINGS = (lists, lifebelt, number, recipe, medal, *acts.merged('SOUVENIRS').values())                                                              # in the order of the sheet, see galley.go
CELL = 24


def things():
    """One row, a cell for each. They hang from the middle of the top of their cell."""
    F = TAP; C = CELL * F; out = np.zeros((C, C * len(THINGS), 4), np.uint8)
    for i, f in enumerate(THINGS):
        with raster.fine(F): img = f(); img = build.sharp(done(img)[0] if isinstance(img, Canvas) else img, F)
        ys, xs = np.nonzero(img[..., 3]); img = img[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
        img[..., :3] = (img[..., :3] * DIM).astype(np.uint8); h, w = img.shape[:2]; x = i * C + (C - w) // 2; out[:h, x:x + w] = img[:C]
    Image.fromarray(out).save(f'{ASSETS}/galley.png', optimize=True); return out


if __name__ == '__main__':
    out = things()
    if len(sys.argv) > 1:                                                                # galley.py picture.png [alone]
        s = kitchen(hers='alone' not in sys.argv)
        for i, at in enumerate((PEG, PIN, NOTE, MEDAL)): s.sprite(raster.painted(out[:, i * CELL * TAP:(i + 1) * CELL * TAP].copy(), TAP), CELL // 2, 0, *at, TAP)
        s.save(sys.argv[1], 2)
