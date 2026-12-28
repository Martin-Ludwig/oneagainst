"""Paints the places of the thirty-sixth act: python3 art/scene_ball.py [place] [layer]

cheapfloor   the lower part of a ballroom that hangs on a branch. The wall leans a little, for the whole hall swings
gallery      the dear seats above it: mirrors, candles, and between them more mirrors. _empty_far: the ball is over, one candle still burns"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R, words
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_ball.py'
low.SEA = low.SEA | {'brassb': (R('6c4018', 'b07828', 'e8b448', 'fce498', 'fffce0'), .45, .06), 'woodb': (R('3c2434', '64403c', '946450', 'c8987c'), .15, .04), 'clothb': (R('9890b0', 'd0c8d8', 'f4f0f0', 'ffffff'), .05, .04), 'plushb': (R('1c4450', '2c6c74', '54a09c', '9cd4c4'), .1, .04), 'plumb': (R('3c2050', '643878', '9460a4', 'c89ccc'), .1, .04), 'candleb': (R('c8a880', 'f4e4c0', 'fffcec'), .1, .02), 'flameb': (R('f8b040', 'ffe890', 'ffffff'), 'glow')}
el = lambda x, y, a, b: np.hypot((XX - x) / a, (YY - y) / b) < 1


def candle(img, x, y, k=1., lit=True):
    box(img, x - 2.4 * k, y - 13 * k, x + 2.4 * k, y, 'fcf0d4'); box(img, x - 5 * k, y, x + 5 * k, y + 2.4 * k, 'e0ac40')
    if lit: glow(img, x, y - 18 * k, 24 * k, 'ffd070', .42); img[el(x, y - 18 * k, 2.4 * k, 5 * k)] = C('ffe894'); img[el(x, y - 17 * k, 1.2 * k, 3 * k)] = C('ffffff')


def far_cheapfloor():
    """Teal wallpaper, a pair of stairs that goes up to where it costs more, and a window with leaves going by."""
    n, f = noise(H, W, 80, 3, 5) - .5, noise(H, W, 5, 2, 8) - .5; img = ramp(clamp(.56 + .2 * n + .04 * f - YY / 700), [(0, '284c5c'), (.5, '3c7078'), (1, '74a89c')]); img[(np.floor(XX / 24) % 2) == 0] *= .94; u, v = (XX % 48) - 24, ((YY + 20 * (np.floor(XX / 48) % 2)) % 40) - 20; img[(np.abs(u) / 5 + np.abs(v) / 8) < 1] = C('8cb8a4')
    box(img, 0, 196, W, 226, '3c3450'); box(img, 0, 196, W, 200, 'd8a84c'); [box(img, x, 204, x + 52, 220, '50486c') for x in range(6, W, 64)]; box(img, 0, 226, W, H, '4c3448')
    # the gallery runs along above, with its rail. Up there it is lighter
    box(img, 0, 0, W, 34, '5c3c64'); img[YY < 34] = (ramp(YY / 34, [(0, 'fcdc94'), (1, 'c88c74')]))[YY < 34]; box(img, 0, 34, W, 44, 'b07c34'); box(img, 0, 34, W, 37, 'fce49c'); box(img, 0, 44, W, 47, '3c2438'); [box(img, x, 14, x + 4, 34, 'fff0c4') for x in range(4, W, 14)]; box(img, 0, 11, W, 15, 'fff8dc')
    for x in (60, 176, 330, 590, 670): img[el(x, 6, 9, 9)] = C('7c5474'); img[el(x, 18, 13, 9)] = C('7c5474')
    # stairs from the left rail down to the middle
    for i in range(13): x0, y0 = 268 + 15 * i, 196 - 12.6 * i; box(img, x0, y0 - 12.6, x0 + 240 - 12 * i, 200, '64506c' if i % 2 else '5c4864'); box(img, x0, y0 - 12.6, x0 + 26, y0 - 9.6, 'e8d0b4')
    for i in range(13): x0, y0 = 268 + 15 * i, 196 - 12.6 * i; box(img, x0 + 4, y0 - 40, x0 + 7, y0 - 12, 'e8c06c')
    m = (np.abs(YY - (156 - .84 * (XX - 268))) < 3.4) & (XX > 262) & (XX < 468); img[m] = C('b07c34'); img[(np.abs(YY - (154 - .84 * (XX - 268))) < 1.4) & (XX > 262) & (XX < 468)] = C('fce49c'); img[el(265, 152, 8, 8)] = C('e0ac40'); img[el(263, 150, 3.4, 3.4)] = C('fff4c4')
    # columns
    for x in (22, 238, 520, 700): box(img, x - 13, 47, x + 13, 200, '9c8898'); q = (np.abs(XX - x) < 13) & (YY > 47) & (YY < 200); img[q] = ramp(clamp(.7 - (XX - x) / 26), [(0, '64547c'), (.5, 'b8a4b0'), (1, 'f4e8dc')])[q]; box(img, x - 18, 47, x + 18, 56, 'd8a84c'); box(img, x - 18, 192, x + 18, 200, 'd8a84c')
    # the window. The hall hangs on a branch, and outside something of it goes by
    for x in (130, 612): rbox(img, x - 40, 66, x + 40, 178, 36, 'd8a84c'); q = (np.abs(XX - x) < 35) & (YY > 104) & (YY < 174) | el(x, 105, 35, 35); img[q] = ramp(YY / 190, [(0, '3c4484'), (.7, '8474ac'), (1, 'd8a4b4')])[q]; l = q & (np.abs(YY - 92 - .3 * (XX - x)) < 7); img[l] = C('3c3054'); [img.__setitem__(q & el(x + a, 92 + b, 9, 6), C(c)) for a, b, c in ((-22, -2, 'b89c40'), (2, 14, 'd4b850'), (18, -4, 'b89c40'))]; box(img, x - 1.5, 70, x + 1.5, 176, 'e8c06c'); box(img, x - 35, 128, x + 35, 131, 'e8c06c')
    for x in (184, 566): box(img, x - 2, 110, x + 2, 122, 'd8a84c'); candle(img, x, 110, .9)
    glow(img, 372, 30, 300, 'ffe0a0', .2); finish(img, 'cheapfloor', .45, .08)


def far_gallery(empty=False):
    """Mirrors in golden frames, and in every one of them the backs of other people."""
    n, f = noise(H, W, 80, 3, 5) - .5, noise(H, W, 5, 2, 8) - .5; img = ramp(clamp(.52 + .2 * n + .04 * f - YY / 900), [(0, '482458'), (.5, '6c3c78'), (1, 'a870a4')]); img[(np.floor(XX / 18) % 2) == 0] *= .95; box(img, 0, 200, W, 226, '3c2048'); box(img, 0, 200, W, 204, 'e0ac40'); box(img, 0, 226, W, H, '3c2440'); box(img, 0, 0, W, 12, '3c2048'); box(img, 0, 12, W, 16, 'e0ac40')
    for i, (x, w, y0) in enumerate(((66, 40, 40), (190, 46, 30), (372, 62, 24), (552, 46, 30), (672, 40, 40))):
        rbox(img, x - w - 9, y0 - 9, x + w + 9, 193, w, '7c4c18'); rbox(img, x - w - 6, y0 - 6, x + w + 6, 190, w, 'e0ac40'); rbox(img, x - w - 6, y0 - 6, x + w - 2, 190, w, 'fce498'); rbox(img, x - w, y0, x + w, 184, w - 4, 'e0ac40'); q = (np.abs(XX - x) < w - 1) & (YY > y0 + w) & (YY < 183) | el(x, y0 + w, w - 1, w - 1); img[q] = ramp(clamp((YY - y0) / 160 + .1 * n), [(0, 'dcc8dc'), (.55, 'a890c4'), (1, '64508c')])[q]
        if not empty: [img.__setitem__(q & (el(x + a, 128 + b, 9 * s, 10 * s) | el(x + a, 160 + b, 16 * s, 26 * s)), C(c)) for a, b, s, c in ((-w * .5, 4, 1., '7c68a4'), (w * .44, 8, .92, '70609c'), (0, 14, .8, '8474ac'))]; [img.__setitem__(q & (np.abs(XX - x - a) < 7) & (np.abs(YY - b) < 4), C('f0e4d0')) for a, b in ((-w * .5, 158), (w * .44, 162))]
        s_ = q & ((np.abs(XX - x + .7 * (YY - 90)) < 6) | (np.abs(XX - x - 16 + .7 * (YY - 90)) < 2)); img[s_] = img[s_] * .72 + .26; img[el(x, y0 - 9, 9, 8)] = C('e0ac40'); img[el(x - 1, y0 - 11, 4, 3.4)] = C('fffce0')
    for x in (128, 282, 462, 616): box(img, x - 2, 108, x + 2, 126, 'd8a84c'); [box(img, x - 16, 116, x + 16, 119, 'd8a84c')]; [candle(img, x + d, 114, .9, not empty or (x == 462 and d < 0)) for d in (-14, 14)]
    if empty: img[:] = img * .50 + np.array([.09, .09, .20]) * .5; glow(img, 448, 98, 150, 'ffc870', .4)
    else: glow(img, 372, 90, 330, 'ffd890', .22)
    finish(img, 'gallery', .45, .08)


# ---------------------------------------------------------------- what stands there

def buffet(seed=1):
    """A table with a white cloth, and on it what has been carried around since nine."""
    def paint(c): c.hull((0, 13, 0), slab(34, 13, 10, 2), 'clothb'); c.hull((0, 27, 0), slab(36, 1.4, 12, 1), 'clothb'); [c.tube([(x, 24, 11), (x + 1, 4, 12)], [2.2], 'clothb') for x in (-26, -13, 0, 13, 26)]; c.hull((-18, 30, 2), drum(1.2, 11, 20), 'brassb'); [c.hull((x, 33, 2), slab(3, 2, 3, 1), m) for x, m in ((-24, 'plushb'), (-17, 'plumb'), (-11, 'plushb'))]; c.hull((14, 34, 0), drum(6, 6, 20, 11), 'brassb'); c.hull((14, 40, 0), drum(.8, 10.4, 20), 'plumb'); c.tube([(20, 40, 3), (27, 50, 3)], [1.2], 'brassb')
    return 88, 66, 14, 12, paint, None


def chair(seed=1):
    def paint(c): [c.tube([(x, 0, z), (x, 16, z)], [1.6], 'brassb') for x in (-9, 9) for z in (-8, 8)]; c.hull((0, 18, 0), slab(11, 2.6, 10, 2), 'plushb'); c.hull((0, 36, -9), slab(10, 13, 1.6, 6), 'brassb'); c.hull((0, 36, -7), slab(7.4, 10, 1.4, 5), 'plushb')
    return 36, 60, 24, 12, paint, None


def candles(seed=1):
    """A stand for five candles, as high as a guest."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 12, 20, 9), 'brassb'); c.tube([(0, 3, 0), (0, 58, 0)], [2.4, 1.8], 'brassb'); [c.blob((0, y, 0), 3.4, 'brassb') for y in (18, 40)]
        for x in (-18, -9, 0, 9, 18): y = 58 + 9 - abs(x) * .4; x and c.tube([(0, 50, 0), (x * .7, 48, 0), (x, y - 4, 0)], [1.4], 'brassb'); c.hull((x, y - 2, 0), drum(1, 4, 14), 'brassb'); c.tube([(x, y, 0), (x, y + 9, 0)], [2], 'candleb'); c.blob((x, y + 13, 0), (1.8, 3.4, 1.8), 'flameb')
    return 56, 92, 10, 10, paint, None


def rail(seed=1):
    """The rail of the gallery. Below it one hears the other music."""
    def paint(c): c.hull((0, 30, 0), slab(44, 2, 3, 1), 'brassb'); c.hull((0, 2, 0), slab(44, 2, 3, 1), 'brassb'); [c.tube([(x, 4, 0), (x, 15, 0), (x, 28, 0)], [1.4, 2.6, 1.4], 'brassb') for x in range(-36, 37, 12)]
    return 100, 44, 0, 10, paint, None


low.PLACES |= {'cheapfloor': ('5c8888', '9cc4b4', '3c2c44', '7c6478', [(chair, 4, 1.25), (chair, 150, .5), (chair, 262, .3), (buffet, 604, .62), (chair, 668, .7), (chair, 716, 1.3)]),
               'gallery': ('8c6498', 'c49cbc', '3c2448', '7c5478', [(candles, 8, 1.3), (rail, 130, .3), (chair, 240, .36), (rail, 606, .4), (candles, 640, .62), (candles, 716, 1.3)])}


def parquet(g):
    """Two woods in squares. Many shoes have been over it."""
    v = np.floor(g['v'] / 9); u = np.floor((g['xx'] + 40 * (v % 2)) / 80); edge = np.abs((g['v'] / 9) % 1 - .5); img = g['pick'](.50 + .10 * np.sin(v * 5.3 + u * 2.9) + .12 * (g['fine'] - .5) + .10 * (g['mid_'] - .5) + .12 * g['pool'], '4c3450', '7c5464', 'ac7c70', 'd8ac88', 'f4d8ac'); img[edge > .46] = C('5c3c54'); return img


def polished(g):
    """Dark wood, so smooth that the candles stand on their heads in it."""
    v = np.floor(g['v'] / 8); edge = np.abs((g['v'] / 8) % 1 - .5); img = g['pick'](.40 + .10 * np.sin(v * 7.1) + .12 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .12 * g['pool'], '2c1c40', '503058', '7c4c74', 'ac7c94', 'dcb4b4'); img[edge > .46] = C('30204c')
    for x in (.18, .39, .64, .86): m = np.exp(-((g['xx'] - x * g['w']) / 9) ** 2) * np.exp(-((g['yy'] - g['line'] - 16) / 26) ** 2) * (.6 + .4 * np.sin(g['yy'] * 1.3)); img = img + (C('ffd890') - img) * (.34 * m)[..., None]
    return img


low.FLOORS |= dict(cheapfloor=parquet, gallery=polished); low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in dict(cheapfloor=('2c3c54', '3c6470', '7cacA4'), gallery=('3c2050', '643878', 'a470b0')).items()}; low.NEAR |= dict(cheapfloor=('2c3c54', '3c6470'), gallery=('3c2050', '643878')); low.RAYS |= dict(cheapfloor=('ffe8b0', 90, 4, 74, 6), gallery=('ffdc98', 84, 4, 70, 5))
ALL = ('cheapfloor', 'gallery'); SHADE = dict(cheapfloor='34284c', gallery='2c1c40')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    if place == 'gallery': far_gallery(True); shutil.move(f'{here}/{place}_far.png', f'{here}/{place}_empty_far.png')
    globals()[f'far_{place}']()


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far(p) if t == 'far' else ground(p) if t == 'ground' else getattr(low, t)(p)
