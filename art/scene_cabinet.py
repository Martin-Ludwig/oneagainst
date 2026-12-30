"""Paints the places of the fortieth act: python3 art/scene_cabinet.py [place] [layer]

coatcheck    a cloakroom with a great many hooks. The two bells below the ceiling are a figure of their own (callbell.py), here are only their brackets
favourites   a long hall of glass cases, in each somebody's favourite thing. _back_far: after act 41, the case with the pencil is open and empty
topshelf     the highest shelf of a huge cabinet, and far at the back a small ship. _gone_far: only its mark is left in the dust
weighed      the room up there: a window, a curtain, and an empty case that stands open. _taken_far: somebody stands in it"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow

low.SCRIPT = 'scene_cabinet.py'
low.SEA = low.SEA | {'woodc': (R('3c2028', '6c4038', 'a06c4c', 'd4a070', 'f4d4a0'), .2, .05), 'brassc': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), .9, .03), 'coatc': (R('1c2848', '34486c', '5c7898', '94b0c8'), .05, .06), 'coat2c': (R('44305c', '6c5084', '9c80ac', 'd0b4d4'), .05, .06), 'glassc': (R('5c8cac', 'a0ccdc', 'e0f8fc', 'ffffff'), 1.4, .02), 'velvc': (R('2c3c64', '4c6490', '80a0c4', 'c4dcec'), .1, .04), 'toyc': (R('8c5428', 'c88c44', 'f0c07c', 'fce8b8'), .1, .06), 'paperc': (R('a89c98', 'dcd0c4', 'fcf4e4', 'ffffff'), .05, .04)}
el = lambda x, y, a, b: np.hypot((XX - x) / a, (YY - y) / b) < 1
def quad(x0, y0, x1, y1): return (XX > x0) & (XX < x1) & (YY > y0) & (YY < y1)
def tint(img, k, c): img[:] = img * (1 - k) + C(c) * k


def panels(img, top, bottom, step, c):
    """Wainscot: a dark line, a lit line, and a field in between."""
    a, b, d = c; box(img, 0, top, W, bottom, b); box(img, 0, top, W, top + 3, d); box(img, 0, top + 3, W, top + 5, a)
    for x in range(step // 2, W, step): q = quad(x - step * .38, top + 12, x + step * .38, bottom - 8); img[q] = C(a); img[quad(x - step * .38 + 2, top + 14, x + step * .38, bottom - 8)] = C(b); img[quad(x - step * .38 + 2, bottom - 10, x + step * .38, bottom - 8)] = C(d)


def coat(img, x, y, h, c, w=15):
    """A coat on its hook, seen from the side of the sleeve."""
    a, b, d = c; t = clamp((YY - y) / h); m = (YY > y) & (YY < y + h) & (np.abs(XX - x) < w * (.5 + .5 * np.sqrt(np.minimum(t * 5, 1)) + .16 * t)); img[m] = C(b); img[m & (XX < x - w * .55)] = C(d); img[m & (XX > x + w * .5)] = C(a); img[m & (np.abs(XX - x - 1) < .8) & (YY > y + 8)] = C(a); q = m & (YY < y + 9) & (np.abs(XX - x) < w * .5); img[q] = C(d); img[quad(x - 1, y - 8, x + 1, y)] = C('fcd870')


def far_coatcheck():
    n, f = noise(H, W, 90, 3, 5) - .5, noise(H, W, 6, 2, 8) - .5; img = ramp(clamp(.62 + .12 * n - YY / 420 + .2 * np.exp(-((XX - 372) / 200) ** 2)), [(0, '244c5c'), (.5, '3c7480'), (1, '74aca8')])
    for x in range(0, W, 24): img[(np.abs(XX - x) < .8) & (YY > 14)] = C('508890')
    for x in range(12, W, 24): [img.__setitem__(el(x, y, 2.2, 3), C('6ca4a4')) for y in range(28, 150, 24)]
    box(img, 0, 0, W, 9, '6c4038'); box(img, 0, 9, W, 13, 'dca038'); box(img, 0, 13, W, 15, '3c2028'); panels(img, 150, 214, 60, ('54343c', '7c5048', 'b07c5c'))
    # two long rails of coats, calm on the left, where the two of them stand
    CO = (('24344c', '3c5470', '5c7c94'), ('3c3458', '5c5078', '80709c'), ('2c4c50', '48706c', '709c90'), ('4c4048', '706068', '988890'))
    for x0, x1, base, st in ((16, 264, 62, 25), (560, 716, 62, 25)):
        box(img, x0, base - 10, x1, base - 6, '5c3414'); box(img, x0, base - 10, x1, base - 8, 'e0ac48')
        for i, x in enumerate(range(x0 + 14, x1 - 6, st)): coat(img, x, base, 84 + 8 * ((i * 7) % 3), CO[(i * 5 + 1) % 4], 13)
        q = quad(x0, base - 12, x1, 160); img[q] = img[q] * .72 + C('4c808c') * .28
    # the board with the numbers, and the hooks below it
    rbox(img, 306, 42, 518, 146, 5, '3c2028'); rbox(img, 309, 45, 515, 143, 4, 'a06c4c'); rbox(img, 314, 50, 510, 138, 3, '4c2c30')
    for j in range(3):
        for i in range(8): x, y = 328 + 24 * i, 64 + 28 * j; img[el(x, y, 8, 8)] = C('7c4c1c'); img[el(x, y - .6, 7, 7)] = C('dca038'); img[el(x - 2, y - 2.6, 3, 2.4)] = C('fcd870'); img[quad(x - 1, y + 7, x + 1, y + 13)] = C('c4ccd8'); img[quad(x - 2, y - 2, x + 3, y + 3) & ((i * 3 + j * 5) % 7 != 0)] = C('7c4c1c')
    for x in (280, 540): box(img, x - 9, 13, x + 9, 18, '5c3414'); box(img, x - 7, 13, x + 7, 16, 'fcd870'); box(img, x - 1, 18, x + 1, 26, 'dca038')                     # where the bells hang
    # one hook at the height of a child
    box(img, 536, 158, 554, 164, 'dca038'); box(img, 543, 164, 547, 174, 'fcd870'); box(img, 541, 172, 549, 175, 'fcd870')
    for x in (150, 412, 640): glow(img, x, 70, 110, 'ffdc98', .16)
    finish(img, 'coatcheck', .45, .06)


# ---------------------------------------------------------------- the hall

def thing(img, kind, x, y, k=1.):
    """What somebody liked best. y: where it stands."""
    p = lambda a, b, c, d, col: box(img, x + a * k, y - d * k, x + c * k, y - b * k, col); e = lambda a, b, r, s, col: img.__setitem__(el(x + a * k, y - b * k, r * k, s * k), C(col))
    if kind == 'boat': img[quad(x - 16 * k, y - 9 * k, x + 16 * k, y) & (np.abs(XX - x) < 16 * k - (YY - y + 9 * k) * .7)] = C('4c9ca4'); p(-16, 7, 16, 9, 'fcf4e4'); p(-1, 9, 1, 34, '8c5428'); q = (XX > x + 2 * k) & (YY > y - 33 * k) & (YY < y - 12 * k) & (XX < x + 2 * k + (YY - y + 33 * k) * .6); img[q] = C('fcf4e4')
    if kind == 'kite': q = np.abs(XX - x) / (13 * k) + np.abs(YY - y + 26 * k) / (17 * k) < 1; img[q] = C('f0c050'); img[q & (XX > x)] = C('e08c3c'); img[q & (YY > y - 26 * k) & (XX < x)] = C('6cb4b0'); [e(d, h, 2.6, 1.6, 'c4a4d8') for d, h in ((3, 6), (-2, 2))]
    if kind == 'ball': e(0, 13, 13, 13, '4c64a0'); img[el(x, y - 13 * k, 13 * k, 13 * k) & (np.abs(YY - y + 13 * k) < 4 * k)] = C('fcf4e4'); e(-4, 18, 3.6, 3, 'c4d4f4')
    if kind == 'bay': e(0, 5, 17, 6, '4c3478'); e(0, 7, 14, 4, '7c5cac'); q = np.hypot((XX - x + (YY - y + 12 * k) * .9) / (4.2 * k), (YY - y + 12 * k) / (8 * k)) < 1; img[q] = C('5c8c3c'); img[q & (np.abs(XX - x + (YY - y + 12 * k) * .9) < 1)] = C('b4d474')
    if kind == 'drum': p(-13, 2, 13, 20, 'e0a848'); p(-13, 17, 13, 21, 'fcf4e4'); p(-13, 0, 13, 4, '805448'); [img.__setitem__((np.abs(YY - y + 10.5 * k - s * ((XX - x) % (9 * k) - 4.5 * k)) < 1) & quad(x - 13 * k, y - 17 * k, x + 13 * k, y - 4 * k), C('fcf4e4')) for s in (-1, 1)]
    if kind == 'house': p(-13, 0, 13, 20, 'f0d0a0'); q = (YY > y - 34 * k) & (YY < y - 20 * k) & (np.abs(XX - x) < (YY - y + 34 * k) * 1.2); img[q] = C('8060a4'); p(-3, 0, 4, 11, '4c7c84'); p(-10, 10, -5, 15, 'fff0a8'); p(6, 10, 11, 15, 'fff0a8')
    if kind == 'pencil': e(0, 4, 16, 4, '7c5cac'); q = np.abs(YY - y + 11 * k + (XX - x) * .3) < 2.4 * k; img[q & (np.abs(XX - x) < 11 * k)] = C('f0c050'); img[q & (XX > x + 7 * k) & (XX < x + 11 * k)] = C('a86c2c'); img[q & (XX > x - 13 * k) & (XX < x - 10 * k)] = C('3c3450')
    if kind == 'book': p(-13, 2, 13, 6, '4c7c84'); p(-11, 6, 11, 9, 'fcf4e4'); p(-12, 9, 12, 13, 'c87c3c')
    if kind == 'cushion': e(0, 4, 16, 4, '7c5cac')


def case(img, x, base, w, h, kind, k=1., open_=False):
    """A case of glass on a pedestal of wood."""
    box(img, x - w / 2 - 5, base - 40, x + w / 2 + 5, base, '3c2030'); box(img, x - w / 2 - 3, base - 38, x + w / 2 + 3, base, '805048'); box(img, x - w / 2 - 3, base - 38, x - w / 2, base, 'b87c5c'); box(img, x - w / 2 + 6, base - 28, x + w / 2 - 6, base - 6, '643c3c'); box(img, x - 9, base - 24, x + 9, base - 17, 'e8b850'); box(img, x - w / 2 - 6, base - 43, x + w / 2 + 6, base - 38, 'd8a03c'); box(img, x - w / 2 - 6, base - 43, x + w / 2 + 6, base - 41, 'fce494')
    y = base - 43; q = quad(x - w / 2, y - h, x + w / 2, y); img[q] = ramp(clamp(1.1 - np.hypot((XX - x) / (w * .7), (YY - y + h * .75) / (h * .95))), [(0, '3c4c78'), (.5, '7c8cac'), (1, 'f0e8c8')])[q]; thing(img, kind, x, y, k)
    if not open_: img[q & (np.abs(XX - x + (YY - y) * .5 + 4) < 3)] = img[q & (np.abs(XX - x + (YY - y) * .5 + 4) < 3)] * .6 + C('f4ffff') * .4
    for a in (x - w / 2, x + w / 2 - 2): box(img, a, y - h, a + 2, y, 'fcd870')
    box(img, x - w / 2 - 3, y - h - 5, x + w / 2 + 3, y - h, '9c6420'); box(img, x - w / 2 - 3, y - h - 5, x + w / 2 + 3, y - h - 3, 'fce494')
    if open_: box(img, x + w / 2, y - h, x + w / 2 + 15, y, 'dca038'); box(img, x + w / 2 + 2, y - h + 3, x + w / 2 + 13, y - 3, 'a4ccd8')


def far_favourites(back=False):
    n = noise(H, W, 90, 3, 5) - .5; img = ramp(clamp(.58 + .12 * n - YY / 520), [(0, '2c2c58'), (.5, '4c4c84'), (1, '7c80b0')])
    for x in range(60, W, 120):                                       # tall windows, and night behind them
        a = (np.abs(XX - x) < 27) & (YY > 34) & (YY < 160) | el(x, 36, 27, 26); b = (np.abs(XX - x) < 23) & (YY > 36) & (YY < 156) | el(x, 37, 23, 22); img[a] = C('343464'); img[b] = ramp(clamp(YY / 160), [(0, '20386c'), (1, '6c94bc')])[b]; img[b & (np.abs(XX - x) < 1.4)] = C('343464'); img[b & (np.abs(YY - 84) < 1.4)] = C('343464')
    for x in range(0, W + 1, 120): box(img, x - 11, 8, x + 11, 214, '383868'); box(img, x - 11, 8, x - 6, 214, '7074a8'); box(img, x - 15, 14, x + 15, 20, 'c89848'); box(img, x - 15, 196, x + 15, 214, '2c2c54')
    box(img, 0, 0, W, 10, '24244c'); box(img, 0, 10, W, 13, 'c89848')
    q = quad(0, 0, 268, 216); img[q] = img[q] * .70 + C('585c94') * .30
    for x, w, h, kind, k in ((34, 50, 78, 'boat', 1.2), (118, 46, 70, 'ball', 1.), (226, 46, 74, 'kite', 1.2), (322, 54, 66, 'bay', 1.2), (424, 50, 84, 'house', 1.4), (516, 46, 68, 'drum', 1.1), (606, 50, 64, 'pencil', 1.2), (690, 50, 80, 'book', 1.2)):
        case(img, x, 214, w, h, 'cushion' if back and kind == 'pencil' else kind, k, back and kind == 'pencil'); glow(img, x, 214 - 43 - h * .6, 60, 'ffe8b0', .10 if x < 270 else .20)
    # a stool in front of the leaf, and nobody says who sits there
    x = 358; [box(img, x + d, 194, x + d + 4, 214, '4c2c30') for d in (-13, 9)]; box(img, x - 16, 188, x + 16, 194, '5c4488'); box(img, x - 16, 188, x + 16, 190, 'a48ccc'); finish(img, 'favourites', .45, .06)


def far_topshelf(gone=False):
    """From down here a teacup is a tower."""
    n, f = noise(H, W, 100, 3, 5) - .5, noise(H, W, 7, 2, 8) - .5; g = np.sin(XX * .02 + 5 * np.sin(YY / 46) + 9 * n) * .5; img = ramp(clamp(.46 + .16 * g + .06 * f + .34 * np.exp(-(((XX - 420) / 190) ** 2 + ((YY - 110) / 110) ** 2))), [(0, '3c2028'), (.4, '6c4038'), (.75, 'a87050'), (1, 'e4b47c')])
    for x in range(-20, W, 118): img[np.abs(XX - x - 2 * np.sin(YY / 30)) < 1.4] = C('4c2830'); img[np.abs(XX - x - 3 - 2 * np.sin(YY / 30)) < .8] = C('bc8860')
    box(img, 0, 0, W, 16, '2c1824'); box(img, 0, 16, W, 21, 'c88c54'); box(img, 0, 21, W, 24, '4c2830')
    # books as high as houses, a cup, a ball of string: all of it far larger than anybody who walks here
    for x, w, t, c in ((8, 44, 40, ('24445c', '3c6880', '6ca0ac')), (54, 34, 62, ('4c305c', '6c4c80', '9c7cac')), (90, 50, 48, ('3c5038', '5c7850', '90a878')), (142, 30, 74, ('6c4c30', '987048', 'c89c6c'))): box(img, x, t, x + w, 214, c[0]); box(img, x + 2, t, x + w - 2, 214, c[1]); box(img, x + 2, t, x + 6, 214, c[2]); [box(img, x + 6, t + d, x + w - 6, t + d + 3, 'd0a858') for d in (14, 22, 120)]
    q = quad(0, 24, 180, 214); img[q] = img[q] * .66 + C('7c5450') * .34
    b = quad(604, 96, 700, 214) & (np.abs(XX - 652) < 46 - np.maximum(YY - 176, 0) * .5); img[(np.abs(np.hypot((XX - 602) / 20, (YY - 146) / 27) - 1) < .24)] = C('b4c0d8'); img[b] = ramp(clamp((XX - 606) / 92), [(0, 'fcfcf4'), (.5, 'd8dcec'), (1, '8c94b4')])[b]; img[b & (np.abs(YY - 124) < 5)] = C('4c78a4'); img[b & (np.abs(YY - 136) < 1.4)] = C('d8a03c'); img[el(652, 96, 46, 8)] = C('8c94b4'); img[el(652, 97, 42, 6)] = C('6c3c20')
    # the ship, far back, on a small cushion below a small lamp
    x, y = 420, 206; glow(img, x, y - 30, 90, 'fff0b8', .42)
    if gone: img[el(x, y, 34, 4)] = C('6c4038'); [img.__setitem__(el(x + a, y + d, 1.6, 1.2), C('f4dcb4')) for a, d in ((-46, 1), (44, -2), (52, 3), (-52, -3))]
    else:
        sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'concept'))
        keep = low.SCRIPT, low.SEA; from story_bill import tie_small
        low.SCRIPT, low.SEA = keep                                             # the stills bring their own places along
        img[el(x, y + 2, 50, 8)] = C('3c3468'); img[el(x, y, 47, 6)] = C('7468ac'); im = np.asarray(tie_small(.62, 4)[0]).astype(float); m = im[..., 3] > 128; hh, ww = m.shape; y0, x0 = y + 2 - hh, x - ww // 2; sub = img[y0:y0 + hh, x0:x0 + ww]; k = 1. if img.max() <= 1.5 else 255.; sub[m] = im[m][:, :3] / 255 * k
    box(img, 0, 212, W, 216, '4c2830'); box(img, 0, 210, W, 213, 'e4b47c'); finish(img, 'topshelf', .45, .06)


def far_weighed(taken=False):
    n = noise(H, W, 90, 3, 5) - .5; img = ramp(clamp(.52 + .12 * n - np.abs(XX - 400) / 1100), [(0, '2c2448'), (.5, '4c3c6c'), (1, '7c6498')])
    for i, x in enumerate(range(0, W, 30)): img[(np.abs(XX - x) < 5) & (YY > 12)] = img[(np.abs(XX - x) < 5) & (YY > 12)] * .86 + C('8c74ac') * .14; [img.__setitem__(el(x + 15, y + 14 * (i % 2), 3, 4.4), C('6c5890')) for y in range(28, 160, 28)]
    box(img, 0, 0, W, 9, '3c2030'); box(img, 0, 9, W, 13, 'd8a03c'); panels(img, 160, 214, 72, ('3c2838', '5c4050', '8c6870'))
    # a round window over the whole town
    x, y = 128, 86; img[el(x, y, 66, 66)] = C('3c2030'); img[el(x, y, 63, 63)] = C('b07c34'); q = el(x, y, 57, 57); img[q] = ramp(clamp((YY - 28) / 116), [(0, '1c2c60'), (.7, '4c6ca4'), (1, '8ca4c4')])[q]; [img.__setitem__(q & (np.abs(XX - a) < 1) & (np.abs(YY - b) < 1), C('fcfce4')) for a, b in ((96, 60), (110, 44), (142, 52), (160, 74), (120, 84), (148, 98), (88, 92))]; [img.__setitem__(q & (YY > t + 6 * np.sin(XX / 9 + t)), C(c)) for t, c in ((116, '34506c'), (130, '243c54'))]; img[q & ((np.abs(XX - x) < 2) | (np.abs(YY - y) < 2))] = C('b07c34')
    # a curtain on the right and the case in front of it
    for i in range(10): a = 488 + 24 * i; q = quad(a, 13, a + 24, 214); img[q] = ramp(clamp((XX - a) / 24), [(0, '1c4450'), (.5, '3c8080'), (1, '245058')])[q]
    box(img, 480, 13, 488, 214, 'd8a03c')
    x = 612; box(img, x - 52, 34, x + 52, 214, '3c2030'); box(img, x - 49, 37, x + 49, 214, 'c08c34'); box(img, x - 49, 37, x - 46, 214, 'fce494'); q = quad(x - 42, 46, x + 42, 184); img[q] = ramp(clamp(1.1 - np.hypot((XX - x) / 70, (YY - 74) / 130)), [(0, '34406c'), (.5, '7c84a8'), (1, 'fcecc4')])[q]; box(img, x - 42, 184, x + 42, 190, '7c5cac'); box(img, x - 42, 190, x + 42, 214, '6c4038'); box(img, x - 14, 198, x + 14, 208, 'fcf4e4'); box(img, x - 56, 28, x + 56, 38, 'd8a03c'); box(img, x - 56, 28, x + 56, 31, 'fff0b0')
    if taken:
        import magpie
        im = np.asarray(magpie.draw(magpie.stills()['idle'] | dict(held='none', eyes='shut', handN=(4, 28, 22)))[0]).astype(float); m = im[..., 3] > 128; ys, xs = np.nonzero(m); im, m = im[ys.min():ys.max() + 1, :], m[ys.min():ys.max() + 1, :]; a = magpie.OX - 42; im, m = im[:, a:a + 84], m[:, a:a + 84]; hh = len(m); y0, x0 = 185 - hh, x - 44; k = 1. if img.max() <= 1.5 else 255.; keep = quad(x - 42, 46, x + 42, 185)[y0:185, x0:x0 + m.shape[1]]; img[y0:185, x0:x0 + m.shape[1]][m & keep] = (im[..., :3] / 255 * k)[m & keep]
    else: box(img, x + 49, 40, x + 72, 212, 'c08c34'); box(img, x + 52, 46, x + 69, 206, '94bcd0'); box(img, x + 55, 50, x + 58, 200, 'e4fcff')
    glow(img, 400, 60, 170, 'ffdc98', .24); finish(img, 'weighed', .45, .06)


# ---------------------------------------------------------------- what stands there

def coatstand(seed=1):
    def paint(c): c.tube([(0, 0, 0), (0, 74, 0)], [2.4], 'woodc'); [c.tube([(0, 6, 0), (13 * np.cos(a), 0, 13 * np.sin(a))], [2.2], 'woodc') for a in (0, 2.1, 4.2)]; [c.tube([(0, 68, 0), (12 * s, 72, 0), (14 * s, 78, 0)], [1.6], 'brassc') for s in (-1, 1)]; c.blob((0, 78, 0), 3.6, 'brassc'); m = 'coatc' if seed % 2 else 'coat2c'; c.hull((-13, 46, 3), drum(20, 9.6, 20, 5), m); c.tube([(-20, 58, 6), (-23, 40, 8)], [3.4, 3], m)
    return 66, 92, 14, 10, paint, None


def cases(seed=1):
    """Luggage that somebody will come back for."""
    def paint(c): c.hull((0, 11, 0), slab(22, 11, 10, 2), 'woodc'); [c.hull((x, 11, 0), slab(2, 11.6, 10.6, .6), 'brassc') for x in (-13, 13)]; c.hull((-3, 31, 0), slab(16, 8, 9, 2), 'coat2c' if seed % 2 else 'coatc'); c.tube([(-8, 39, 0), (-8, 43, 0), (2, 43, 0), (2, 39, 0)], [1.4], 'brassc'); c.hull((6, 47, 0), drum(1, 10, 20), 'coatc'); c.hull((6, 52, 0), drum(5, 6.4, 20), 'coatc')
    return 56, 66, 18, 12, paint, None


def showcase(seed=1):
    def paint(c):
        c.hull((0, 14, 0), slab(17, 14, 14, 1.4), 'woodc'); c.hull((0, 29, 0), slab(19, 1.6, 16, .6), 'brassc'); c.hull((0, 71, 0), slab(18, 1.6, 15, .6), 'brassc'); [c.tube([(x, 30, z), (x, 70, z)], [1], 'brassc') for x in (-15.6, 15.6) for z in (-12, 12)]; c.hull((0, 33, 0), slab(11, 2.4, 9, 2), 'velvc'); c.hull((-15, 50, 0), slab(.4, 19, 11, .1), 'glassc')
        if seed % 2: c.blob((0, 44, 0), 9, 'toyc'); c.hull((0, 44, 0), drum(2, 9.4, 20), 'paperc')
        else: c.hull((0, 40, 0), slab(8, 5, 6, 1), 'toyc'); c.hull((0, 50, 0), drum(5, 8, 4, .6), 'velvc', R=rot('y', 45))
    return 56, 82, 22, 12, paint, None


def bookpile(seed=1):
    def paint(c): [(c.hull((dx, y, 0), slab(21, 4.6, 14, .8), m, R=rot('y', a)), c.hull((dx + .6, y, 0), slab(20.8, 3, 13.6, .3), 'paperc', R=rot('y', a))) for y, dx, a, m in ((5, 0, 4, 'velvc'), (15, 2, -8, 'coat2c'), (25, -2, 12, 'toyc'))]; c.hull((0, 35, 0), drum(5, 7, 20, 8), 'paperc'); c.tube([(7, 37, 0), (12, 36, 0), (8, 32, 0)], [1.3], 'paperc')
    return 62, 54, 16, 18, paint, None


def treasure(seed=1):
    """She has paid for all of it."""
    def paint(c): c.hull((0, 9, 0), drum(9, 14, 22, 8), 'velvc'); c.hull((0, 18.6, 0), drum(1.2, 9, 22), 'brassc'); c.tube([(0, 19, 0), (0, 32, 0)], [2.2], 'brassc'); c.blob((0, 40, 0), (10, 10, 10), 'glassc'); c.hull((0, 31, 0), drum(1.4, 6, 20), 'brassc'); c.hull((17, 5, 5), slab(6, 5, 5, 1), 'woodc'); c.blob((17, 12, 5), 3, 'toyc')
    return 58, 58, 16, 12, paint, None


low.PLACES |= {'coatcheck': ('4c7c88', '94bcb4', '1c3444', '5c5058', [(coatstand, 6, 1.3, 1), (cases, 148, .46, 2), (cases, 612, .7, 1), (coatstand, 714, 1.2, 2)]),
               'favourites': ('5c5c94', '9c9cc4', '20204c', '504c78', [(showcase, 4, 1.35, 1), (showcase, 160, .4, 2), (showcase, 630, .72, 2), (showcase, 716, 1.35, 1)]),
               'topshelf': ('94644c', 'd8a878', '3c2028', '7c4c40', [(bookpile, 6, 1.4, 1), (cases, 206, .4, 1), (bookpile, 616, .66, 1), (cases, 716, 1.3, 2)]),
               'weighed': ('5c4c7c', '9c84ac', '241c40', '4c3c5c', [(treasure, 6, 1.4, 1), (cases, 216, .4, 1), (treasure, 520, .5, 1), (cases, 716, 1.2, 2)])}


def carpet(a, b, edge, trim):
    """A runner of cloth on boards. Its pattern gets larger as it comes closer."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (14 + d * .52); v = np.log(d) * 5; img = g['pick'](.46 + .12 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .14 * g['pool'] + .10 * (np.floor(u * 2) % 2), *b); m = (d > 17) & (d < 92); img2 = g['pick'](.46 + .10 * (g['fine'] - .5) + .10 * (g['mid_'] - .5) + .14 * g['pool'], *a); img[m] = img2[m]; k = m & (np.abs((u + .5 * (np.floor(v) % 2)) % 1 - .5) + np.abs(v % 1 - .5) < .22); img[k] = C(edge); [img.__setitem__(np.abs(d - q) < w, C(trim)) for q, w in ((19, 1.2), (87, 2.6))]; e = ~m & (np.abs((u * 2) % 1 - .5) > .47); img[e] = C(b[0]); return img
    return paint


def boards(*c):
    """Boards as wide as a street."""
    def paint(g): xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); v = np.log(d) * 2.2; gr = np.sin(xx * .03 + 9 * np.sin(v * 7) + 6 * g['mid_']) * .5; img = g['pick'](.50 + .14 * gr + .10 * (g['fine'] - .5) + .14 * g['pool'] + .08 * np.sin(np.floor(v) * 4.4), *c); img[np.abs(v % 1 - .5) > .485] = C(c[0]); return img
    return paint


WOOD_ = ('3c2430', '6c4440', '94644c', 'bc8c64', 'dcb888')
low.FLOORS |= dict(coatcheck=carpet(('1c3c48', '2c5860', '44787c', '6ca09c', 'a0c8bc'), WOOD_, '94bcb0', 'dcac50'), favourites=boards('24244c', '3c3c70', '585c94', '8084b8', 'b0b4d8'), topshelf=boards('4c2830', '7c4c3c', 'ac7850', 'd4a474', 'f0cc9c'), weighed=carpet(('2c2850', '40406c', '5c6090', '8488b4', 'b4b8d8'), WOOD_, 'a4a0cc', 'dcac50'))
F_ = dict(coatcheck=('1c3444', '34606c', '6c9c9c'), favourites=('20204c', '40407c', '7478ac'), topshelf=('3c2028', '7c4c3c', 'c08c60'), weighed=('241c40', '4c3c6c', '80709c'))
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in F_.items()}; low.NEAR |= {p: q[:2] for p, q in F_.items()}; low.RAYS |= dict(coatcheck=('ffe8b8', 90, 4, 70, 5), favourites=('c4d8fc', 90, 4, 74, 6), topshelf=('fff0c0', 96, 4, 66, 5), weighed=('ffe8b8', 90, 4, 64, 4))
ALL = ('coatcheck', 'favourites', 'topshelf', 'weighed'); SHADE = dict(coatcheck='14283c', favourites='181840', topshelf='341c2c', weighed='1c1838'); MORE = dict(favourites='back', topshelf='gone', weighed='taken')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); fn = globals()[f'far_{place}']
    if place in MORE: fn(True); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_{MORE[place]}_far.png')
    fn()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
