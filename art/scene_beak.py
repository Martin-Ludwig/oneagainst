"""Paints the place of the thirty-eighth act: python3 art/scene_beak.py [layer]

pier   a small harbour that lacks its pier: two posts, a sign, and then only water. _back_far: the pier is there again, with its kiosk and a tuba. _night_far: the same at night"""
import os, shutil, sys
import numpy as np
import scene_low as low
from raster import hexc, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_bill import R
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky

low.SCRIPT = 'scene_beak.py'
low.SEA = low.SEA | {'dockp': (R('3c2c34', '6c5048', 'a07c60', 'd0ac84', 'f0d8b0'), .1, .08), 'ropep': (R('7c6444', 'b89868', 'e4cc98', 'fcf0cc'), .1, .06), 'ironp': (R('1c2840', '384c6c', '647c9c', 'a0b8cc'), .5, .04), 'lampp': (R('b07c28', 'f0c050', 'fff0b0', 'ffffff'), .2, .02), 'tealp': (R('1c4c58', '2c7480', '5ca8a8', 'a4dcd0'), .1, .03), 'creamp': (R('a89c98', 'dcd0c4', 'fcf4e4', 'ffffff'), .05, .04), 'brassp': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), 1., .03)}


def house(img, x, w, top, base, wall, roof, night=False):
    a, b, d = wall; box(img, x, top, x + w, base, a); box(img, x + 2, top, x + w - 2, base, b); q = (XX > x + 2) & (XX < x + 8) & (YY > top) & (YY < base); img[q] = C(d); r = (YY < top + 2) & (YY > top - w * .42) & (np.abs(XX - x - w / 2) < (YY - top + w * .42) * 1.32); img[r] = C(roof[0]); img[r & (XX < x + w / 2)] = C(roof[1])
    for i in range(int(w // 24)):
        for y in range(int(top) + 12, int(base) - 24, 28): u = x + 12 + i * 24; box(img, u - 1, y - 1, u + 11, y + 15, a); box(img, u, y, u + 10, y + 14, 'ffdc84' if night else '4c6c8c'); (glow(img, u + 5, y + 7, 26, 'ffd880', .22) if night else box(img, u, y, u + 10, y + 4, 'a4c8d8'))


def far_pier(kind=''):
    back, night = kind != '', kind == 'night'; n, f = noise(H, W, 90, 3, 5) - .5, noise(H, W, 6, 2, 8) - .5
    img = sky((0, '141c48'), (.5, '34467c'), (1, '7880ac')) if night else sky((0, '58a8d0'), (.5, 'a0d8e4'), (1, 'fcecc4'))
    if night: r = np.random.default_rng(5); [img.__setitem__((np.abs(XX - x) < 1) & (np.abs(YY - y) < 1), C('dce0fc')) for x, y in zip(r.integers(4, 716, 70), r.integers(4, 120, 70))]; glow(img, 560, 44, 60, 'e8ecff', .4); img[np.hypot(XX - 560, YY - 44) < 12] = C('fcf8e4')
    else:
        for x, y, a, b in ((300, 36, 60, 11), (350, 46, 44, 9), (600, 28, 52, 10)): img[np.hypot((XX - x) / a, (YY - y) / b) + .3 * f < 1] = C('fcfcf4')
    t = YY > 146 + 5 * np.sin(XX / 60); img[t & (XX > 500)] = C('4c5c8c' if night else '88bcb8')                                   # a coast far away
    w = YY > 158; k = clamp((YY - 158) / 60); img[w] = ramp(k, [(0, '4c5c94' if night else 'a4dcd8'), (1, '1c2c5c' if night else '3c94ac')])[w]; s = np.sin(XX * .16 + 6 * np.sin(YY * .5) + YY * 1.7) + 2.4 * f > 1.05; img[w & s] = C('8c9cd0' if night else 'dcf8f0')
    # the little town on the left, on its wall
    for q in (((0, 52, 104), ('6c4c5c', 'c89ca0', 'e8c4c0'), ('3c4c6c', '5c749c')), ((54, 48, 122), ('54705c', '8cb490', 'b8d8b4'), ('6c4438', 'a06c50')), ((104, 58, 96), ('8c6c40', 'dcb878', 'f8e0ac'), ('44546c', '6c84a4')), ((164, 46, 124), ('5c5c80', '9ca4cc', 'c8d0ec'), ('6c4438', 'a06c50'))): house(img, *q[0], 182, *q[1:], night)
    box(img, 0, 180, 226, 214, '3c4460'); box(img, 0, 180, 226, 185, 'c4b8b0'); [box(img, x + (y // 10 % 2) * 12, y, x + 1 + (y // 10 % 2) * 12, y + 10, '5c6888') for y in (186, 196, 206) for x in range(0, 226, 24)]
    # a lighthouse, small and far out
    box(img, 668, 92, 686, 158, 'd8ccc8'); [box(img, 668, y, 686, y + 11, '4c7ca4') for y in (102, 126)]; box(img, 666, 80, 688, 92, '3c4460'); box(img, 670, 82, 684, 91, 'ffe494'); glow(img, 677, 86, 40, 'ffe494', .4); box(img, 654, 156, 700, 162, '5c6480')
    for x, h_ in ((262, 30), (300, 30)): box(img, x, 200 - h_, x + 8, 214, '4c3830'); box(img, x, 200 - h_, x + 3, 214, 'a07c60'); box(img, x - 2, 197 - h_, x + 10, 201 - h_, 'd0ac84')
    if back:
        y = lambda x: 184 - (x - 262) * .036; m = (XX > 262) & (XX < 640) & (YY > y(XX)) & (YY < y(XX) + 9); img[m] = C('a07c60'); img[m & (YY < y(XX) + 3)] = C('e4c498'); img[m & (np.floor(XX) % 14 < 1.5)] = C('6c5048')
        for x in range(276, 640, 44): q = (XX > x) & (XX < x + 7) & (YY > y(XX) + 8) & (YY < 214 - (x - 262) * .06); img[q] = C('5c4038'); img[q & (XX < x + 3)] = C('8c6850')
        box(img, 482, 132, 534, 176, '8c5c34'); box(img, 484, 134, 532, 176, 'ecb868'); box(img, 490, 144, 526, 160, '3c3450' if not night else 'ffe094'); [box(img, 478 + 10 * i, 126, 488 + 10 * i, 138, ('fcf4e4', '4c9ca4')[i % 2]) for i in range(6)]; box(img, 488, 160, 528, 164, 'fcf0cc')
        box(img, 392, 164, 430, 168, 'd0ac84'); box(img, 392, 154, 430, 158, 'd0ac84'); [box(img, u, 158, u + 3, 180, '5c4038') for u in (396, 423)]                       # the bench
        [box(img, u, 148, u + 2, 176, '4c5c80') for u in (572, 612)]; [img.__setitem__(np.hypot(XX - u, YY - 145) < 5, C('ffe494')) for u in (573, 613)]; [glow(img, u, 145, 30, 'ffe494', .4) for u in (573, 613)] if night else None
    if night: img[:] = img * .84 + np.array([.05, .06, .16]) * .16
    finish(img, 'pier', .45, .07)


# ---------------------------------------------------------------- what stands there

def bollard(seed=1):
    """A post for ropes. The rope is still there, and it leads into the water."""
    def paint(c): c.hull((0, 9, 0), drum(9, 9, 22, 7), 'ironp'); c.blob((0, 20, 0), (10, 5, 10), 'ironp'); [c.tube([(9.4 * np.cos(a), 9 + 2.6 * i, 9.4 * np.sin(a)) for a in np.linspace(0, 6.283, 22)], [1.6], 'ropep') for i in range(3)]; c.tube([(8, 9, 5), (18, 3, 8), (30, 1, 8)], [1.6], 'ropep')
    return 72, 40, 12, 14, paint, None


def gap_sign(seed=1):
    """A sign with no pier behind it."""
    def paint(c): c.tube([(0, 0, 0), (0, 40, 0)], [2.4], 'dockp'); c.hull((0, 42, 2.4), slab(20, 11, 1.6, 1.6), 'creamp'); [c.hull((x, y, 4.4), slab(w, 1.4, .4), 'ironp') for x, y, w in ((-8, 46, 6), (6, 46, 5), (0, 40, 11))]; c.blob((0, 56, 0), 3, 'dockp')
    return 56, 72, 16, 10, paint, None


def nets(seed=1):
    """Baskets and a net. Whoever left them here meant to come back by the pier."""
    def paint(c): [c.hull((x, y, z), drum(7, 11, 20, 12.4), 'dockp') for x, y, z in ((-14, 7, 2), (12, 7, -2), (-2, 21, 0))]; [c.hull((x, y, z), drum(1.4, 12.8, 20), 'ropep') for x, y, z in ((-14, 14, 2), (12, 14, -2), (-2, 28, 0))]; c.tube([(-26, 3, 12), (-8, 5, 14), (10, 3, 13), (24, 2, 10)], [3.4, 4, 2.4], 'tealp')
    return 70, 58, 16, 16, paint, None


low.PLACES |= {'pier': ('88bccc', 'f0dcb4', '1c3850', '88785c', [(nets, 6, 1.3), (bollard, 146, .6), (gap_sign, 282, .5), (bollard, 612, .8), (nets, 716, 1.3)])}


def quay(g):
    """Flat stones, a little wet, with sand between them."""
    xx, yy, line = g['xx'], g['yy'], g['line']; d = np.maximum(yy - line + 14, 1); v = np.log(d) * 5; i = np.floor(v); u = (xx - g['w'] / 2) / (14 + d * .52) + .5 * (i % 2); j = np.floor(u); k = np.sin(i * 7.7 + j * 4.3) * .5; img = g['pick'](.50 + .18 * k + .14 * (g['fine'] - .5) + .18 * (g['mid_'] - .5) + .14 * g['pool'], '3c4458', '6c7080', 'a49c94', 'd4c4a8', 'f4e8cc'); e = (np.abs(u % 1 - .5) > .475) | (np.abs(v % 1 - .5) > .455); img[e] = C('4c5060')
    return img


low.FLOORS |= dict(pier=quay); low.FRONTS |= dict(pier=lambda s, r, a, b: [s.heap(x, 212, 104, 38, [(0, '1c3450'), (.55, '3c6884'), (1, '80b4bc')], int(x)) for x in (0, 720)]); low.NEAR |= dict(pier=('1c3450', '3c6884')); low.RAYS |= dict(pier=('fff4d0', 90, 4, 74, 6))
ALL = ('pier',); SHADE = '1c2c40'


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE, *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
    for kind in ('back', 'night'): far_pier(kind); shutil.move(f'{here}/pier_far.png', f'{here}/pier_{kind}_far.png')
    far_pier(); shutil.copy(f'{here}/pier_back_far.png', f'{here}/pier_home_far.png')   # the game asks for it under this name once the area is won


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('pier') if t == 'far' else ground('pier') if t == 'ground' else getattr(low, t)('pier')
