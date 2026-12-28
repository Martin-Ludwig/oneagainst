"""Paints the place of the thirty-second act: python3 art/scene_gong.py [layer]

ringroom    the ring room of the ship at night: rolled up mats, notches in the wood, and behind it all he has always stood. ringroom_the_gong_far is the same room without him, because then he stands in front"""
import os, shutil, sys
import numpy as np
import scene_low as low
from minihopper import small
from raster import hexc, lerp, rot, slab
from clock import disc, drum
from scene import C, W, clamp, noise, ramp
from scene_even import box
from scene_inside import rbox
from scene_low import H, XX, YY, finish, glow
from whiteside import QUIET

low.SCRIPT = 'scene_gong.py'
low.SEA = {k: v for k, v in QUIET.items() if k not in low.SEA} | low.SEA
FOOT = 236


def far_ringroom(gong=True):
    """Moonlight comes through one tall window and lies on everything that has been put away."""
    n, f = noise(H, W, 60, 3, 4) - .5, noise(H, W, 5, 2, 8) - .5; row = np.floor(YY / 21); r = np.random.default_rng(4).random(99); img = ramp(clamp(.60 + .16 * (r[row.astype(int)] - .5) + .14 * n + .06 * f - np.abs(XX - 330) / 1300), [(0, '28243c'), (.5, '4c4864'), (1, '847ca0')]); img[(YY % 21) < 1.6] *= .62
    [box(img, x, 0, x + 13, FOOT, '3c3450') or box(img, x, 0, x + 3, FOOT, '6c6484') for x in (28, 226, 480, 676)]
    # the window with the moon, and its light on the wall
    box(img, 268, 14, 440, 174, '302840'); box(img, 273, 19, 435, 169, '7c6c88'); w = (np.abs(XX - 354) < 74) & (YY > 26) & (YY < 162); img[w] = ramp(clamp((YY - 26) / 140 + .12 * n), [(0, '24407c'), (.6, '4c78b4'), (1, '94b8dc')])[w]; q = w & (np.hypot(XX - 384, YY - 66) < 23); img[q] = C('fff8e4'); img[w & (np.hypot(XX - 377, YY - 60) < 5)] = C('e8dcc8'); img[w & (np.hypot(XX - 393, YY - 73) < 6)] = C('e8dcc8')
    [img.__setitem__(w & (np.abs(XX - x) + np.abs(YY - y) < 2.6), C('f4f4ff')) for x, y in ((296, 44), (318, 88), (412, 112), (304, 126), (340, 40))]; q = w & (YY > 146 - 7 * np.sin((XX - 280) / 48)); img[q] = C('dce8fc'); [box(img, *z, '7c6c88') for z in ((351, 26, 357, 162), (280, 92, 428, 96))]; box(img, 262, 168, 446, 176, '9c8ca4'); box(img, 262, 176, 446, 179, '302840')
    # notches in three sizes, and beside them chalk strokes in fives
    box(img, 520, 34, 652, 128, '3c3450'); box(img, 524, 38, 648, 124, '605878'); rr = np.random.default_rng(9)
    for j in range(4):
        for i in range(5):
            x, y = 532 + 23 * i, 46 + 19 * j
            if (j, i) in ((3, 3), (3, 4)): continue
            [box(img, x + 3.6 * q, y + rr.uniform(-1, 1), x + 3.6 * q + 1.8, y + 12, 'f0ecf4') for q in range(4)]; m = np.abs((YY - y - 11) + (XX - x + 1) * .62) < 1.2; img[m & (XX > x - 2) & (XX < x + 15) & (YY > y - 1) & (YY < y + 13)] = C('f0ecf4')
    [box(img, 243, y, 243 + w_, y + 2.6, '241c34') or box(img, 243, y + 2.6, 243 + w_, y + 3.6, '9c94b4') for y, w_ in zip(range(30, 226, 11), (5, 5, 9, 5, 13, 5, 9, 5, 5, 13, 5, 9, 5, 5, 9, 5, 13, 5))]
    # mats, rolled up and standing at the wall like people who wait for something
    for i, (x, h_) in enumerate(((522, 74), (552, 82), (582, 70), (612, 80), (642, 72))): y0 = FOOT - h_; c, d, l = (('4c78ac', '34507c', '94c0e4'), ('5890a8', '386478', 'a0d4dc'))[i % 2]; box(img, x, y0, x + 28, FOOT, d); box(img, x + 4, y0, x + 21, FOOT, c); box(img, x + 7, y0, x + 10, FOOT, l); e = np.hypot((XX - x - 14) / 14, (YY - y0) / 6); img[e < 1] = C(l); img[(np.abs(e - .62) < .10) | (e < .22)] = C(d); [box(img, x, y0 + h_ * a, x + 28, y0 + h_ * a + 3.4, 'e8dcc8') for a in (.28, .74)]
    # a rack with ropes on the left, and a bench
    box(img, 58, 42, 206, 48, '94809c'); box(img, 58, 48, 206, 50, '302840')
    for i, x in enumerate((74, 104, 134)): e = np.abs(np.hypot((XX - x) / 9, (YY - 80) / 27) - 1); img[(e < .17) & (YY > 48)] = C(('d8b060', '70a0c8', 'c8bcd4')[i]); box(img, x - 1.4, 44, x + 1.4, 54, 'd8d0e0')
    box(img, 166, 48, 196, 104, 'c8c4dc'); box(img, 166, 48, 171, 104, 'ece8f8'); box(img, 166, 92, 196, 95, '70a0c8')
    if gong:                                                    # so large, and in all the pictures nobody has ever said a word about him
        box(img, 74, 116, 194, 124, 'a07c70'); box(img, 74, 116, 194, 118, 'd0ac94'); [box(img, x, 124, x + 8, FOOT, '805c5c') or box(img, x, 124, x + 2.4, FOOT, 'b08c80') or box(img, x - 7, FOOT - 7, x + 15, FOOT, 'a07c70') for x in (84, 176)]; e = np.hypot(XX - 134, YY - 178); [box(img, x, 124, x + 2, 146, 'dcd4e4') for x in (116, 150)]; img[e < 43] = C('302840'); img[e < 41] = C('b0803c'); img[e < 35] = C('dcac54'); img[np.abs(e - 26) < 1.4] = C('a87834'); img[(e < 34) & (np.hypot(XX - 122, YY - 164) < 13)] = C('f4d488'); [img.__setitem__(np.hypot(XX - 134 - 38 * np.sin(a), YY - 178 - 38 * np.cos(a)) < 2, C('f4d488')) for a in np.arange(13) / 13 * 6.283]
    else: [box(img, *q, '3c3450') for q in ((80, FOOT - 5, 98, FOOT), (172, FOOT - 5, 190, FOOT))]; box(img, 92, 152, 178, 153.6, '6c6484')
    a = clamp(1 - np.abs((XX - 354) + (YY - 170) * .5) / 110) * clamp((YY - 172) / 30); img += (a * .13)[..., None] * C('c8dcff'); box(img, 0, FOOT - 8, W, FOOT + 4, '3c3450'); box(img, 0, FOOT - 8, W, FOOT - 6, '847ca0'); glow(img, 370, 80, 190, 'c4dcff', .18); finish(img, 'ringroom', .5, .06)


# ---------------------------------------------------------------- what stands there

def mats(seed=1):
    """Blue mats, rolled up and laid one on the other."""
    def paint(c):
        for i, (x, y) in enumerate(((-13, 11), (13, 11), (0, 32))[:3 if seed % 2 else 2]):
            R = rot('x', 90); m = ('dishc', 'petrol', 'dishc')[i]; c.hull((x, y, 0), drum(17, 11, 26), m, R=R); [c.hull((x, y, z), drum(1.4, 11.8, 26), 'icing_', R=R) for z in (-9, 10)]; [c.tube([(x + (8.6 - .9 * a) * np.cos(a), y + (8.6 - .9 * a) * np.sin(a), 17.4) for a in np.linspace(0, 7.6, 40)], [.9], 'icing_')]
    return 64, 58, 20, 12, paint, None


def bucket(seed=1):
    """Water, and a broom. Somebody cleans here at night."""
    def paint(c): c.hull((0, 9, 0), drum(9, 10, 22, 13), 'mintc'); c.hull((0, 18, 0), drum(1.2, 14, 22), 'icing_'); c.blob((0, 18.6, 0), (12, 1.6, 12), 'dishc'); c.tube([(6, 14, 2), (16, 44, -4), (24, 70, -8)], [1.7], 'planks'); c.tube([(12.4 * np.cos(a), 18 + 14 * np.sin(a), 0) for a in np.linspace(0, 3.14, 17)], [1.], 'gold')
    return 62, 88, 22, 12, paint, None


def corner(seed=1):
    """The corner post of a ring, with two ropes that have been taken down."""
    def paint(c): c.hull((0, 3, 0), slab(10, 3, 10, 2), 'planks2'); c.hull((0, 30, 0), slab(5, 28, 5, 1.6), 'planks'); c.blob((0, 61, 0), (6.4, 4, 6.4), 'gold'); [c.tube([((8 + .5 * i) * np.sin(a), y - 9 * max(0, np.cos(a)), (8 + .5 * i) * np.cos(a)) for a in np.linspace(0, 6.283, 29)], [1.6], m) for i, (y, m) in enumerate(((46, 'icing_'), (30, 'dishc')))]
    return 44, 80, 20, 12, paint, None


def stool_(seed=1):
    """A low stool with a piece of chalk on it."""
    def paint(c): c.hull((0, 19, 0), drum(2, 13, 22), 'planks'); [c.tube([(9 * np.cos(a), 18, 9 * np.sin(a)), (12 * np.cos(a), 1, 12 * np.sin(a))], [2], 'planks2') for a in (.5, 2.6, 4.7)]; c.tube([(-5, 22.6, 4), (5, 22.6, 1)], [1.6], 'icing_')
    return 42, 40, 18, 12, paint, None


low.PLACES |= {'ringroom': ('7c84b0', 'b0b4d4', '1c1c30', '54587c', [(corner, 22, 1.06), (mats, 118, .54, 1), (bucket, 236, .38), (stool_, 470, .38), (mats, 598, .56, 2), (corner, 700, 1.02)])}


def matted(g):
    """Boards, and on them a round mat with a chalk ring, on which every case began."""
    col = np.floor(g['u'] / 19); a = g['u'] / 19 - col; r = np.random.default_rng(6).random(997); img = g['pick'](.44 + .26 * g['pool'] + .22 * (r[col.astype(int) % 997] - .5) + .14 * (g['fine'] - .5), '2c283c', '443c54', '605470', '84748c', 'ac9cb0'); img[a < .07] *= .6
    e = np.hypot((g['xx'] - g['w'] / 2) / 196, (g['yy'] - g['line'] - 10) / 32); m = e < 1; t = g['pick'](.48 + .30 * g['pool'] + .16 * (g['fine'] - .5), '283c64', '3c5c8c', '5880b0', '8cb0d4'); img[m] = t[m]; img[(e > 1) & (e < 1.05)] *= .55; k = m & (np.abs(e - .84) < .022) & (g['fine'] > .28); img[k] = C('e8ecf8'); return img


low.FLOORS |= dict(ringroom=matted)
def f_ring(s, r, a, b): [s.heap(x, 212, rx, ry, [(0, '1c1c30'), (.55, '3c3c5c'), (1, '6c74a0')], int(x)) for x, rx, ry in ((0, 98, 36), (720, 98, 38))]
low.FRONTS |= dict(ringroom=f_ring); low.NEAR |= dict(ringroom=('1c1c30', '3c3c5c')); low.RAYS |= dict(ringroom=('c8dcff', 66, 120, 60, 7)); ALL = ('ringroom',); SHADE = dict(ringroom='5c5878')


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); far_ringroom(False); shutil.move(f'{here}/ringroom_far.png', f'{here}/ringroom_the_gong_far.png'); far_ringroom()


if __name__ == '__main__':
    a = sys.argv[1:]
    for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']: far('ringroom') if t == 'far' else ground('ringroom') if t == 'ground' else getattr(low, t)('ringroom')
