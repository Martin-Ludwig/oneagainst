"""Paints Lamp Harbour: python3 art/scene_harbour.py [layer]

lamps     a harbour that has frozen over, in the evening. In every boat a lantern burns, for somebody whom somebody misses
lamps_far_1 is the same harbour from the second visit on: in the boat in front that was empty there is a light as well"""
import sys
import numpy as np
import scene_low as low
from clock import drum
from harbour import HARBOUR
from oldtusk import cup_
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp, save
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky
from scene_peak import cabin, ground_, mount, pines

low.SCRIPT = 'scene_harbour.py'
MISTY = low.depth.misty


def lit(img, *a):
    """Whatever stands on the ice becomes as blue as the evening, only not the light in the lanterns."""
    out = np.array(MISTY(img, *a)); q = np.asarray(img).astype(float); m = (q[..., 0] > 222) & (q[..., 1] > 145) & (q[..., 0] - q[..., 2] > 70) & (q[..., 3] > 0) & (q[..., 1] < q[..., 0]); out[m, :3] = np.asarray(img)[m, :3]; return out


low.depth.misty = lit
low.SEA = {k: v for k, v in HARBOUR.items() if k not in low.SEA} | low.SEA
low.SEA['glowy'] = ([hexc(q) for q in ('e09840', 'fcd068', 'ffe088', 'fff0a8')], .1, .3)
EMPTY = (506, 206, 1.25)


def rowing(img, x, y, k, col, lite, lit=True, turn=1):
    """A boat that has frozen in: a hull with a pointed bow, a mast as thick as a finger, and on it a lantern."""
    t = (XX - x) / (30 * k); top = y - 7 * k - 5 * k * np.abs(t) ** 3 * (1 + .5 * np.sign(t) * turn); m = (np.abs(t) < 1) & (YY > top) & (YY < y + 4 * k * (1 - np.abs(t) ** 4)); img[m] = C(col); img[m & (YY < top + 2.6 * k)] = C(lite); img[m & (np.abs(YY - top - 6 * k) < .8 * k)] *= .75
    s = (np.abs(t) < 1.16) & (np.abs(YY - y - 4 * k) < 2.4 * k * (1.2 - np.abs(t))); img[s] = C('e4ecfa'); mx = x - 8 * k * turn; box(img, mx - 1 * k, y - 34 * k, mx + 1 * k, y - 6 * k, '4c3448'); box(img, mx - 1 * k, y - 34 * k, mx + 8 * k * turn if turn > 0 else mx + 1 * k, y - 32.4 * k, '4c3448')
    if turn < 0: box(img, mx - 8 * k, y - 34 * k, mx, y - 32.4 * k, '4c3448')
    lx = mx + 7 * k * turn
    if lit: glow(img, lx, y - 26 * k, 30 * k, 'ffc060', .55); box(img, lx - 3 * k, y - 31 * k, lx + 3 * k, y - 22 * k, 'ffd070'); box(img, lx - 1.4 * k, y - 29 * k, lx + 1.4 * k, y - 23 * k, 'fff8d8'); box(img, lx - 4 * k, y - 32.4 * k, lx + 4 * k, y - 30.6 * k, '5c4440'); box(img, lx - 3.6 * k, y - 22.6 * k, lx + 3.6 * k, y - 21 * k, '5c4440'); r = np.exp(-((XX - lx) / (7 * k)) ** 2) * (YY > y + 5 * k) * np.exp(-(YY - y - 5 * k) / (18 * k)); img[:] = img + C('ffb050') * .42 * r[..., None]


def hut(img, x, y, w, h, col, lamp=True):
    """A house on the quay with a thick roof of snow."""
    box(img, x - w, y - h, x + w, y, col); r = (YY > y - h - 13 + np.abs(XX - x) * .55) & (YY < y - h + 3) & (np.abs(XX - x) < w + 5); img[r] = C('c8d4f0'); img[r & (YY > y - h)] = C('90a4d4'); lamp and [(box(img, x + d - 3, y - h + 8, x + d + 3, y - h + 15, 'ffd888'), glow(img, x + d, y - h + 11, 12, 'ffd080', .4)) for d in (-w * .45, w * .45)]


def far_lamps(second=False):
    """The last light is still over the hills, on the ice it is already evening."""
    img = sky((0, '1c2460'), (.24, '3c3c88'), (.44, '7c5ca0'), (.56, 'd08ca0'), (.64, 'f8c49c'), (1, '7078b0')); low.stars(img, 40, 50, 11)
    mount(img, 110, 92, 220, 'b0a0cc', '6c68b0', 5, 160, 'b490b8'); mount(img, 600, 78, 230, 'b8a4cc', '6c68b0', 9, 160, 'c098b8'); mount(img, 360, 116, 200, 'c4a8cc', '7c70b4', 3, 160, 'c89cb8')
    h = ground_(img, 156, 14, 8, '94a0d4', '6474b4', 130); pines(img, h, (30, 52, 78, 300, 322, 640, 668, 694), '343c78', '94a4d4', .8); [hut(img, *q) for q in ((150, 158, 17, 22, '4c4070'), (196, 160, 13, 17, '3c3c6c'), (236, 158, 15, 26, '544474'), (430, 158, 16, 20, '44406c'), (470, 160, 12, 26, '4c4070'))]
    # the light at the end of the mole
    box(img, 556, 100, 572, 158, '6470a8'); box(img, 556, 100, 562, 158, '8c98cc'); box(img, 554, 118, 574, 126, 'e8ecfa'); box(img, 554, 138, 574, 146, 'e8ecfa'); box(img, 552, 96, 576, 100, '343c70'); box(img, 557, 84, 571, 96, 'ffe49c'); box(img, 555, 80, 573, 84, '343c70'); glow(img, 564, 90, 70, 'ffd890', .5); [box(img, x, 158, x + 5, 166, '4c3c60') for x in range(500, 640, 14)]; box(img, 496, 156, 644, 160, 'a8b4dc')
    ice = YY > 164; n, f = noise(H, W, 60, 3, 6), noise(H, W, 7, 2, 4); v = clamp((YY - 164) / 70); img[ice] = ramp(clamp(.72 - .5 * v + .24 * (n - .5) + .10 * (f - .5)), [(0, '38488c'), (.5, '6c80c0'), (1, 'd0a8c4')])[ice]; c = ice & (np.abs(np.sin(XX / 37 + 3 * n + YY / 11)) < .035); img[c] = C('b4c4ec')
    r = np.random.default_rng(4)
    for i, (x, y, k) in enumerate(((40, 178, .5), (96, 174, .42), (170, 180, .55), (244, 175, .44), (306, 181, .56), (372, 175, .44), (436, 181, .55), (508, 175, .42), (590, 180, .54), (660, 176, .46), (76, 196, .8), (200, 199, .84), (330, 197, .8), (630, 199, .86))): rowing(img, x, y, k, *(('2c4c70', '5c84a8'), ('4c3868', '806ca0'), ('5c4048', 'a07868'), ('24545c', '58949c'))[i % 4], True, 1 if i % 3 else -1)
    # in one of them sits somebody small and minds the lamp
    x, y = 214, 189; [img.__setitem__(np.hypot((XX - x - dx) / a, (YY - y - dy) / b) < 1, C(c)) for dx, dy, a, b, c in ((0, 0, 5, 4.6, '3c8c54'), (0, -5, 4.4, 3.4, '5cb064'), (-2.2, -8, 1.8, 1.8, '5cb064'), (2.2, -8, 1.8, 1.8, '5cb064'))]; box(img, x + 5, y - 1, x + 11, y + 3, 'f0e4c8')
    rowing(img, *EMPTY, '34486c', '6c88b4', second); finish(img, 'lamps', .55, .12)
    return img


# ---------------------------------------------------------------- what stands there

def skiff(seed=1, frog=False):
    """A boat on the ice, seen from near, and in it a lantern on a pole."""
    def paint(c):
        c.new(); [c.blob((30 * t, 9 + 7 * abs(t) ** 3, 0), (6, 9, 13 * (1 - abs(t) ** 2.4) ** .5 + 1), ('teal', 'plum', 'livery')[seed % 3], new=False) for t in np.linspace(-1, 1, 15)]; c.tube([(33 * t, 17.4 + 7.6 * abs(t) ** 3, 13 * (1 - abs(t) ** 2.4) ** .5 + 1.4) for t in np.linspace(-1, 1, 17)], [1.8], 'planks'); c.hull((4, 17, 0), slab(4, 1.2, 13), 'planks')
        c.blob((0, 1, 6), (37, 3, 15), 'snowm'); c.tube([(-12, 10, 0), (-12, 54, 0), (-3, 56, 0)], [1.6], 'planks2'); c.hull((-3, 47, 0), drum(5, 4.6, 14), 'glowy'); c.hull((-3, 53, 0), drum(1.4, 5.4, 14, 2), 'gold'); c.hull((-3, 41.4, 0), drum(1.2, 5.4, 14), 'gold')
        if frog: c.blob((14, 22, 3), (6.4, 6, 6), 'leaf'); c.blob((13, 30, 4), (6, 4.6, 5), 'leaf'); [(c.blob((13 + d, 34, 6), 2.2, 'leaf'), c.dot((12.6 + d, 34, 9), 2, 2, (24, 20, 40))) for d in (-3.4, 3.4)]; c.hull((24, 20, 4), slab(4, 3, 3, .6), 'whisk')
    return 84, 66, 24, 10, paint, None


def post(seed=1, cosy=False):
    """A lamp on a post. Somebody has knitted a cover for it, so that the light does not catch a cold."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 40, 0)], [2.6], 'planks2'); c.blob((0, 1, 2), (10, 4, 8), 'snowm'); c.hull((0, 41, 0), drum(1.4, 7, 16), 'gold'); c.hull((0, 49, 0), drum(7, 5.6, 16), 'glowy'); c.hull((0, 57, 0), drum(1.6, 7.4, 16, 2), 'gold')
        if cosy: c.hull((0, 57, 0), drum(5, 8, 18, 5), 'mustard'); [c.hull((0, 53.4 + 3 * i, 0), drum(1, 8.4 - .8 * i, 18), ('creamw', 'plum')[i % 2]) for i in range(3)]; c.blob((0, 64, 0), 3, 'creamw')
        else: c.blob((0, 59, 0), (6, 3, 6), 'snowm')
    return 34, 74, 18, 10, paint, None


def ropes(seed=1):
    """A coil of rope and two crates in the snow."""
    def paint(c): c.hull((-10, 9, 0), slab(11, 9, 9, 1), 'planks'); [c.hull((-10, y, 9.4), slab(11, .7, .4), 'planks2') for y in (6, 12)]; c.blob((-10, 19, 0), (12, 3, 10), 'snowm'); [c.tube([(15 + (9 - .6 * i) * np.cos(a), 2.4 + 3 * i, 3 + (9 - .6 * i) * np.sin(a)) for a in np.linspace(0, 6.283, 17)], [2], 'hemp') for i in range(3)]
    return 60, 36, 22, 12, paint, None


def heap(seed=1):
    def paint(c): [c.blob((x, y, z), r, 'snowm', new=i == 0) for i, (x, y, z, r) in enumerate(((0, 2, 0, (22, 8, 12)), (-12, 3, 3, (12, 6, 9)), (14, 1, 4, (13, 6, 9))))]
    return 66, 18, 0, 10, paint, None


def cosy(seed=1): return post(seed, True)


low.PLACES |= {'lamps': ('7c84c0', '94a0d4', '1c2450', '7c8ccc', [(skiff, 44, .96, 0), (post, 122, .66), (heap, 262, .5), (heap, 452, .44), (ropes, 580, .60), (cosy, 634, .86), (skiff, 706, 1.02, 1)])}


def ice(g):
    """Snow has been swept off the ice in broad strokes, and below it is dark."""
    u, v, pick = g['u'], g['v'], g['pick']; img = pick(.50 + .30 * g['pool'] + .20 * (g['fine'] - .5), '3c4c90', '5468ac', '7088c4', '94a8d8', 'c0ccec'); q = np.sin(u / 41 + 2.4 * np.sin(v / 60) + 3 * g['pool']); m = q > .72; img[m] = pick(.35 + .3 * g['fine'], '24347c', '304894', '4460ac', '6480c0')[m]
    c = m & (np.abs(np.sin(u / 13 + v / 17 + 3 * g['fine'])) < .08); img[c] = C('a8bce8'); return img


def banks(s, r, a, b):
    for x, rx, ry in ((0, 104, 54), (720, 108, 58)): s.heap(x, 206, rx, ry, [(0, '1c2858'), (.55, '4860a4'), (1, 'a8bce8')], int(x))


low.FLOORS |= dict(lamps=ice); low.FRONTS |= dict(lamps=banks); low.NEAR |= dict(lamps=('141c44', '4860a4')); low.RAYS |= dict(lamps=('ffd8a8', 84, 20, 44, 9))


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], '3c4884', *keep[3:]); low.ground(place); low.PLACES[place] = keep


def far(place):
    import os, shutil; here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets'); far_lamps(True); shutil.move(f'{here}/lamps_far.png', f'{here}/lamps_far_1.png'); far_lamps()


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('lamps') if t == 'far' else ground('lamps') if t == 'ground' else getattr(low, t)('lamps')
