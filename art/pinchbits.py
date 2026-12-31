"""What the third course needs on the way and on the screen: grains of salt on whoever was hit, the little Hopper on his back in the water, a boat with wet windows, tally marks, and one single pinch."""
import numpy as np
from coursebits import *
from coursebits import B_, CR, E_, K, L_, P_


def cube_(x, y, r, a=('ffffff', 'dce8f8', 'a4b8d8')): return [P_(K, x, y - 1.3 * r, x + 1.25 * r, y - .6 * r, x + 1.25 * r, y + .7 * r, x, y + 1.35 * r, x - 1.25 * r, y + .7 * r, x - 1.25 * r, y - .6 * r), P_(a[0], x, y - r, x + r, y - .5 * r, x, y, x - r, y - .5 * r), P_(a[1], x - r, y - .42 * r, x, y + .1 * r, x, y + r, x - r, y + .5 * r), P_(a[2], x + r, y - .42 * r, x, y + .1 * r, x, y + r, x + r, y + .5 * r)]


def grains(p):
    """One to five grains in a row, 62x20. With five of them they shine and carry. Below them one can count without colours."""
    n = p['n']; o = []
    for i in range(5): x = 8 + 11.5 * i; o += cube_(x, 10, 4.8) if i < n else [E_(x, 10, 2.6, 2.6, K), E_(x, 10, 1.4, 1.4, '8c98b0')]
    if n == 5: o = [E_(31, 10, 30.4, 9.6, 'fce498'), E_(31, 10, 28, 7.6, 'fff8dc')] + o + [L_(a, b, c, d, .9, 'fcc848') for a, b, c, d in ((3, 1, 5, 4), (59, 1, 57, 4), (3, 19, 5, 16), (59, 19, 57, 16))]
    return art(62, 20, o), None, None


def onbody(p):
    """One grain that sticks to somebody, 14x14. shine: with five of them."""
    return art(14, 14, ([E_(7, 7, 6.8, 6.8, 'fce498')] if p['shine'] else []) + cube_(7, 7, 4.2)), None, None


def floats(p):
    """The little Hopper lies on his back in the water and reads, 190x120. The water hides his feet."""
    from PIL import Image
    W, H = 190, 120; i = p['i']; a = hopper_at(150, 150, 74, 140, 0); im = Image.fromarray(a).rotate(62, resample=0, expand=False, center=(74, 100)); b = np.asarray(im); f = np.zeros((H, W, 4), np.uint8); ys, xs = np.nonzero(b[..., 3]); Y, X = ys - 26 + (i % 2), xs + 18; k = (Y >= 0) & (Y < H) & (X >= 0) & (X < W); f[Y[k], X[k]] = b[ys[k], xs[k]]
    w = 76 + 1.6 * np.sin(np.arange(W) / 9 + i * 1.57); yy = np.arange(H)[:, None]; sea = (yy > w[None]) & (((np.arange(W)[None] - 95) / 92) ** 2 + ((yy - 76) / 40) ** 2 < 1); e = np.abs(yy - w[None]) < 1.3; f[sea] = (76, 152, 188, 255); f[sea & ((yy + np.arange(W)[None] // 9) % 11 < 1.4)] = (132, 200, 220, 255); f[e & (np.abs(np.arange(W)[None] - 95) < 91)] = (240, 252, 252, 255)
    o = art(W, H, [P_(K, 34, 30, 52, 36, 52, 62, 34, 56), P_(K, 52, 36, 70, 30, 70, 56, 52, 62), P_('e8a85c', 36, 33, 51, 38, 51, 59, 36, 54), P_('c07c3c', 53, 38, 68, 33, 68, 54, 53, 59)]); m = o[..., 3] > 0; f[m] = o[m]; return f, None, None


def wetboat(p):
    """A boat with wet windows, 120x96. A man inside bales with a teacup. after: the boat is high up, and he drinks from the cup."""
    a = p['after']; y = 0 if a else 22; o = [B_(26, 14 + y, 94, 62 + y, K), B_(28.4, 16.4 + y, 91.6, 60 + y, 'f4e4c4'), B_(20, 8 + y, 100, 18 + y, K), B_(22.4, 10.4 + y, 97.6, 15.6 + y, 'e0944c'), E_(45, 36 + y, 13, 13, K), E_(75, 36 + y, 13, 13, K), E_(45, 36 + y, 10.6, 10.6, 'd4ecf4' if a else '64a4c0'), E_(75, 36 + y, 10.6, 10.6, 'fce8b0' if a else '64a4c0')]
    o += [E_(75, 40 + y, 6.4, 7, K), E_(75, 40 + y, 5, 5.6, 'ecbc98'), P_(K, 67, 35 + y, 83, 35 + y, 80, 29 + y, 70, 29 + y), P_('34506c', 69, 34 + y, 81, 34 + y, 79, 30.4 + y, 71, 30.4 + y), E_(73, 40 + y, .9, 1.3, K), E_(77, 40 + y, .9, 1.3, K)] + ([B_(60, 42, 70, 50, K), B_(61.4, 43.4, 68.6, 48.6, 'ffffff')] if a else [B_(92, 32 + y, 108, 45 + y, K), B_(93.6, 33.6 + y, 106.4, 43.4 + y, 'ffffff'), L_(90, 46 + y, 95, 40 + y, 2.4, 'ecbc98'), P_('8cd0e4', 98, 46 + y, 107, 46 + y, 112, 60 + y, 104, 60 + y)])
    o += [P_(K, 4, 60 + y, 116, 60 + y, 106, 94, 14, 94), P_('4c94bc', 7.4, 62.4 + y, 112.6, 62.4 + y, 104.4, 92, 15.6, 92), P_('fffaf0', 7.4, 62.4 + y, 112.6, 62.4 + y, 111.4, 67 + y, 8.6, 67 + y)] if a else [B_(4, 80, 116, 84, K), B_(4, 81, 116, 83, 'fffaf0')]
    o += [P_('3c84a8', 0, 84, 120, 84, 120, 96, 0, 96), B_(0, 83, 120, 85, 'ecfaf8')] if not a else [P_('3c84a8', 0, 90, 120, 90, 120, 96, 0, 96), B_(0, 89, 120, 91, 'ecfaf8')]; return art(120, 96, o), None, None


def marks(p):
    """Tally marks on the wall, and the last one is a question mark, 96x64. after: somebody has written "enough" next to it, as one long line."""
    o = []; c = '34507c'
    for j in range(2):
        for i in range(4): x, y = 6 + 21 * i, 6 + 26 * j; o += [] if j == 1 and i == 3 else [L_(x + 4 * q, y, x + 4 * q, y + 18, .9, c) for q in range(4)] + [L_(x - 2, y + 15, x + 14, y + 3, .9, c)]
    x, y = 72, 32; P = [(x, y + 4), (x + 2, y), (x + 8, y), (x + 10, y + 4), (x + 5, y + 9), (x + 5, y + 13)]; o += [L_(*a, *b, 1.2, c) for a, b in zip(P, P[1:])] + [E_(x + 5, y + 17, 1.6, 1.6, c)]
    if p['after']: w = [(8, 60), (14, 55), (12, 61), (20, 56), (22, 61), (27, 56), (33, 61), (39, 56), (45, 61), (52, 56), (56, 62), (62, 54), (64, 61), (70, 58)]; o += [L_(*a, *b, 1.1, 'd07c34') for a, b in zip(w, w[1:])]
    return art(96, 64, o), None, None


def pinch(p):
    """A tiny glass with one single pinch, 34x40."""
    return art(34, 40, [B_(6, 8, 28, 38, K), B_(8, 10, 26, 36, 'c4e4f0'), B_(8, 10, 11.6, 36, 'f4fcff'), P_('ffffff', 10, 36, 15, 32.6, 19, 32, 25, 36), B_(3, 2, 31, 11, K), B_(5, 4, 29, 9, 'c89460'), B_(5, 4, 29, 5.6, 'ecc490')]), None, None


def nets(p):
    """The net after the last show, 300x150: it is open, and the fish swim away, one after the other."""
    W, H = 300, 150; o = [B_(6, 0, 18, H, K), B_(8.4, 0, 15.6, H, '8c6048'), B_(282, 0, 294, H, K), B_(284.4, 0, 291.6, H, '8c6048')]
    for s in (0, 1):
        X = lambda x: x if not s else 300 - x; o += [L_(X(18), 12 + 13 * i, X(62 - 3 * i), 6 + 15 * i, .8, 'ecd4a8') for i in range(9)] + [L_(X(20 + 9 * i), 8, X(20 + 5 * i), 126, .8, 'ecd4a8') for i in range(5)]
    for i, c in enumerate(('88b8d4', 'e8b87c', '98ccb4', 'd8a0c0', 'b4b4dc', 'e8d078')): x = (70 + 46 * i + p['t'] * 11.5) % 276; y = 40 + 17 * ((i * 2) % 5) + 5 * np.sin(i + p['t'] * 1.57); 24 < x < 272 and o.extend([P_(K, x - 11, y, x - 20, y - 8, x - 20, y + 8), E_(x, y, 13, 8, K), P_(c, x - 10, y, x - 18, y - 5, x - 18, y + 5), E_(x, y, 11, 6.2, c), E_(x + 5, y - 1.4, 2.2, 2.2, 'ffffff'), E_(x + 5.6, y - 1.4, 1.1, 1.1, K)])
    return art(W, H, o), None, None


def found(k):
    if k == 'spoon': return art(64, 64, [L_(12, 54, 40, 24, 5, K), E_(45, 19, 14, 12, K), L_(12, 54, 40, 24, 3, 'a87448'), L_(12, 52, 39, 23, 1, 'dcac74'), E_(45, 19, 11.6, 9.6, 'a87448'), E_(45, 19, 8, 6.4, '7c5034'), *cube_(43, 19, 2.6), *cube_(48, 18, 2.4), *cube_(46, 22, 2.4)])
    return art(64, 64, [('arc', (14, 2, 40, 34), 0) for _ in ()] + [L_(32, 4, 32, 12, 2.4, K), L_(32, 12, 44, 18, 3, K), L_(44, 18, 42, 30, 3, K), L_(42, 30, 32, 32, 3, K), L_(32, 32, 28, 26, 3, K), L_(32, 5, 32, 12, 1.2, 'd4b47c'), L_(32, 12, 43, 18, 1.4, 'b8c8dc'), L_(43, 18, 41, 29, 1.4, 'b8c8dc'), L_(41, 29, 33, 30.6, 1.4, 'b8c8dc'), L_(32.4, 31, 29, 27, 1.4, 'ffffff'), P_(K, 12, 38, 46, 34, 54, 44, 50, 58, 16, 62), P_('c4d0e4', 14.6, 40.4, 45, 36.8, 51, 45, 47.8, 55.8, 18, 59), P_('f4f8ff', 14.6, 40.4, 45, 36.8, 46.4, 39, 15.4, 43), *[L_(20 + .6 * j, 47 + 5 * j, 43 - 5 * j, 44 + 5 * j, .9, '4c5c84') for j in (0, 1)]])


ALL = [('saltgrains', grains, dict(idle=[dict(n=1)], n0=[dict(n=0)], n2=[dict(n=2)], n3=[dict(n=3)], n4=[dict(n=4)], n5=[dict(n=5)]), 62, 20, 31, 10), ('onegrain', onbody, dict(idle=[dict(shine=0)], shine=[dict(shine=1)]), 14, 14, 7, 7),
       ('floathopper', floats, dict(idle=[dict(i=i) for i in range(4)]), 190, 120, 95, 4), ('wetboat', wetboat, dict(idle=[dict(after=0)], after=[dict(after=1)]), 120, 96, 60, 2), ('tally', marks, dict(idle=[dict(after=0)], after=[dict(after=1)]), 96, 64, 48, 2), ('onepinch', pinch, dict(idle=[dict()]), 34, 40, 17, 2), ('opennet', nets, dict(idle=[dict(t=t) for t in range(4)]), 300, 150, 150, 0)]
