"""Paints the place of the forty-eighth act: python3 art/scene_broom.py [layer]

floor    boards as wide as streets, dark gaps between them, and dust. _fenna_far: far above somebody sweeps, huge and out of focus. _kneel_far: she kneels down and looks. _night_far: afterwards"""
import os, shutil, sys
import numpy as np
from PIL import Image, ImageFilter
import scene_spoon as sp
from scene_spoon import *
from scene_crank import boards

low.SCRIPT = 'scene_broom.py'
low.SEA = low.SEA | {'brown': (R('3c2420', '7c5040', 'b8845c', 'e8bc8c'), .1, .07), 'fluf': (R('4c4864', '7c7694', 'b0a8c6', 'e4dcf0'), .05, .10), 'crumbl': (R('7c4c24', 'b88040', 'e4b46c', 'f8dca4'), .05, .07), 'btin': (R('343c58', '6c7894', 'b0bcd0', 'f0f4fc'), 1.2, .03), 'bcloth': (R('14484c', '247c7c', '54b8ac', 'a8ecd4'), .1, .06)}


def giant_(img, what, x, y, k, blur, tint=1., flip=False):
    """Somebody from upstairs, seen from the floor: x, y the middle of the feet in the picture."""
    import fenna, emil
    M = dict(fenna=fenna, emil=emil)[what[0]]; a = np.asarray(M.draw(M.frames()[what[1]][0] | (what[2] if len(what) > 2 else {}))[0]).astype(np.uint8); q = Image.fromarray(a); q = q.transpose(Image.FLIP_LEFT_RIGHT) if flip else q; q = q.resize((q.width * k, q.height * k), Image.BICUBIC).filter(ImageFilter.GaussianBlur(blur)); l = Image.new('RGBA', (W, H)); l.paste(q, (int(x - M.OX * k), int(y - (M.H - M.OY) * k)))
    b = np.asarray(l).astype(float) / 255; img[:] = img * (1 - b[..., 3:]) + b[..., :3] * tint * b[..., 3:]


def far_floor(kind=''):
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 31); night = kind == 'night'; img[:] = ramp(clamp(YY / 200 + .18 * (n - .5)), [(0, '14162c'), (.6, '2c2c4c'), (1, '4c4464')] if night else [(0, '34304c'), (.55, '7c6474'), (1, 'd0a48c')])
    if not night: glow(img, 250, 160, 300, 'fcd8a4', .40)
    # walls, a table leg, the stove as a mountain
    d = .5 if night else 1.; box(img, 0, 150, W, 154, 'a88c94' if not night else '3c3858')
    keep = img.copy(); iron(img, 210, '181c38', '2c3258', 9); part = (XX < 206) & (YY > 26); img[:] = np.where(part[..., None], img * (1 if not night else .7), keep); box(img, 0, 22, 214, 30, '4c5480'); box(img, 0, 22, 214, 23.6, '8c98c0'); box(img, 24, 70, 172, 160, '0c0e20'); box(img, 27, 73, 169, 157, '242a4c'); [box(img, 50, y, 146, y + 5, '10122a') for y in (96, 112, 128)]; [img.__setitem__(el(x, 48, 6, 6), C('5c648c')) for x in (30, 70, 126, 166)]
    for x, w in ((620, 40),): r = w * (1 + .14 * np.sin(YY / 24)) / 2; m = np.abs(XX - x) < r; img[(np.abs(XX - x) < r + 2)] = C('14101e'); img[m] = ramp(clamp(.95 - (XX - x + r) / (2 * r)), [(0, '2c2030'), (.6, '7c5448'), (1, 'bc9070')])[m] * d
    if kind == 'fenna': giant_(img, ('fenna', 'idle'), 420, 292, 4, 3.2, .80, True)
    if kind == 'kneel': giant_(img, ('fenna', 'idle', dict(nod=14)), 420, 440, 6, 3.4, .92)
    if kind == 'night': glow(img, 420, 40, 160, '8c9ce0', .2)
    box(img, 0, 186, W, 216, '5c4448' if not night else '2a243c'); box(img, 0, 186, W, 187.6, 'c49c7c' if not night else '4c4460')
    # heaps of dust as hills, and huts at the edge of a gap
    r = np.random.default_rng(8); [img.__setitem__(el(x + a, 196 - b, c * 1.3, c), C(q) * d) for x in (258, 356, 470, 560, 690) for a, b, c, q in ((-9, 0, 9, '7c7694'), (8, 1, 8, '8c86a4'), (0, 5, 9, 'a49cba'), (3, 7, 5, 'c4bcd8'))]
    home(img, 306, 200, 30, 28, 2, (0,) if not night else (0, 1), .8, (2, 1), True, .9); home(img, 516, 200, 28, 24, 1, (1,), .8, (2, 1), True, .9); finish(img, 'floor', .45, .10)


# ---------------------------------------------------------------- what stands there

def dustheap(seed=1):
    def paint(c): [c.blob(q, r, 'fluf') for q, r in (((-10, 9, 0), 12), ((9, 8, 3), 11), ((0, 17, -2), 11), ((18, 4, 6), 6))]; c.blob((-4, 5, 12), 4, 'crumbl'); c.tube([(4, 18, 8), (12, 24, 8), (18, 17, 8)], [1.2], 'bcloth')
    return 72, 44, 34, 12, paint, None


def nail(seed=1):
    """A bent nail, with a hat that somebody has lost on it."""
    def paint(c): c.tube([(0, 0, 0), (0, 26, 0), (6, 40, 0)], [2.8, 2.8, 2.6], 'btin'); c.hull((7, 42, 0), drum(1.6, 8, 20), 'btin', R=rot('z', -24)); c.hull((9, 45, 1), drum(1.2, 10, 20), 'crumbl', R=rot('z', -24)); c.blob((10, 48, 1), (6, 5, 6), 'crumbl'); [c.blob((x, 2, 4), 3, 'brown') for x in (-7, 7)]
    return 46, 66, 20, 10, paint, None


def flipped(seed=1):
    """A chip of a board that stands up, and a basket behind it."""
    def paint(c): c.hull((-6, 18, 0), slab(17, 18, 2.6, 1), 'brown', R=rot('z', 12)); [c.tube([(-6 + a, 36, 0), (-9 + a, 46, 0)], [2.4, .5], 'brown') for a in (-10, 0, 8)]; c.hull((20, 7, 6), drum(7, 7, 18, 10), 'crumbl'); c.hull((20, 14, 6), drum(1, 10.6, 18), 'brown')
    return 76, 66, 36, 12, paint, None


low.PLACES |= {'floor': ('9c7c84', 'e0b090', '1c1828', '6c5450', [(dustheap, 8, 1.3, 1), (nail, 178, .74, 1), (flipped, 608, .80, 1), (dustheap, 716, 1.35, 2)])}
low.FLOORS |= dict(floor=boards('2c2028', '5c4238', '805e48', 'a47e60', 'd4b08c')); q0 = ('1c1828', '4c3840', '8c6c5c'); low.FRONTS |= dict(floor=lambda s, r, a, b: [s.heap(x, 212, 104, 38, [(0, q0[0]), (.55, q0[1]), (1, q0[2])], int(x)) for x in (0, 720)]); low.NEAR |= dict(floor=q0[:2]); low.RAYS |= dict(floor=('ffe0b8', 250, 4, 80, 5))
sp.ALL = ALL = ('floor',); sp.SHADE = dict(floor='1c1626'); sp.MORE = dict(floor={k: k for k in ('fenna', 'kneel', 'night')}); sp.far_floor = far_floor


if __name__ == '__main__':
    for t in sys.argv[1:] or ['far', 'mid', 'ground', 'near', 'rays']: far('floor') if t == 'far' else ground('floor') if t == 'ground' else getattr(low, t)('floor')
