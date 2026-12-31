"""What the first course needs on the way and on the screen: the stove with five strokes, Miss Thyme's list, a glass bell, a sign with a missing word, an empty cushion, and all that Emil can cook with the five tastes."""
import numpy as np
from lampbits import art
from boardbits import hopper_at

K, CR = '1c2434', 'fff8e4'
E_ = lambda x, y, a, b, c: ('ellipse', (x - a, y - b, x + a, y + b), c)
B_ = lambda x0, y0, x1, y1, c: ('rectangle', (x0, y0, x1, y1), c)
P_ = lambda c, *q: ('polygon', tuple(q), c)


def L_(x0, y0, x1, y1, w, c): d = np.hypot(x1 - x0, y1 - y0) or 1; a, b = -(y1 - y0) / d * w, (x1 - x0) / d * w; return ('polygon', (x0 + a, y0 + b, x1 + a, y1 + b, x1 - a, y1 - b, x0 - a, y0 - b), c)
def fire(x, y, k, c='f09030', i='fce078'): return [P_(c, x - 6 * k, y, x - 7 * k, y - 6 * k, x - 3 * k, y - 10 * k, x - 1 * k, y - 16 * k, x + 4 * k, y - 10 * k, x + 7 * k, y - 5 * k, x + 5 * k, y), P_(i, x - 3 * k, y, x - 3 * k, y - 5 * k, x + .4 * k, y - 9 * k, x + 3.4 * k, y - 4 * k, x + 2.4 * k, y)]


def stove(p):
    """64x60. n: how many of the five strokes burn, five of them only while it boils over. Every stroke is taller than the last one, so the step can also be read without colours."""
    n, i = p['n'], p.get('i', 0); o = [B_(4, 20, 60, 57, K), B_(6, 22, 58, 55, '58708c'), B_(6, 22, 58, 26, 'a4b8cc'), B_(9, 57, 15, 60, K), B_(49, 57, 55, 60, K)]
    for j in range(5): x, h = 11.5 + 9 * j, 8 + 3.6 * j; o += [B_(x - 1, 52 - h - 1, x + 6, 53, K), B_(x, 52 - h, x + 5, 52, ('fce078', 'fcc858', 'f8a840', 'f08838', 'ffffff')[j] if j < n else '34445c')]
    if n == 5: o += [E_(32, 13, 16 + i, 9, K), E_(32, 13, 14 + i, 7.4, CR), *[E_(32 + dx, 8 - (i + q) % 3 * 2, 4.4, 4.4, K) or E_(0, 0, 0, 0, K) for q, dx in enumerate((-11, 0, 11))], *[E_(32 + dx, 8 - (i + q) % 3 * 2, 3, 3, 'ffffff') for q, dx in enumerate((-11, 0, 11))], *[P_(CR, 32 + s * 15, 13, 32 + s * 21, 18, 32 + s * 20, 28 + 2 * i, 32 + s * 16, 28 + 2 * i, 32 + s * 15, 18) for s in (-1, 1)]]
    else: o += [E_(32, 18, 17, 3.4, K)] + (fire(32, 19, .5 + .20 * n + .05 * (i % 2)) if n else [])
    return art(64, 60, o), None, None


def shopping(p):
    """Three lines of Miss Thyme's list, 64x76. done: how many of them are crossed out. What stands on them comes from row()."""
    o = [P_(K, 6, 3, 58, 1, 60, 70, 50, 75, 41, 70, 32, 75, 23, 70, 14, 75, 4, 70), P_('fff4d8', 8, 5, 56, 3, 58, 68, 50, 72.4, 41, 67.4, 32, 72.4, 23, 67.4, 14, 72.4, 6, 68), E_(32, 8, 3.4, 3.4, K), E_(32, 8, 2, 2, '9c70b8')] + [B_(10, y, 54, y + 1, 'd8c8a8') for y in (31, 50)]
    return art(64, 76, o), None, None


def row(p):
    """One line of the list, 40x18: a bag for a blow, a big bag with rays for the big move, a cup for a rest. x: crossed out."""
    k = p['k']; a, b = ('9c6480', 'dc9cb0') if not p.get('x') else ('8c8484', 'b8b0a8')
    if k == 2: o = [P_(K, 11, 5, 27, 5, 25, 15, 13, 15), P_(CR, 13, 6.6, 25, 6.6, 23.4, 13.6, 14.6, 13.6), E_(28, 9, 3.6, 3.6, K), E_(28, 9, 1.6, 1.6, 'fff4d8'), P_(CR, 20, 7, 25, 7, 24, 12, 20, 12)]
    else: g = 1 + .34 * k; o = [E_(20, 10 - 3 * g, 4.6 * g, 3.6 * g, K), E_(20, 10 - 3 * g, 2.6 * g, 1.8 * g, 'fff4d8'), B_(20 - 7 * g, 10 - 3 * g, 20 + 7 * g, 10 + 4.6 * g, K), B_(20 - 5.4 * g, 10 - 1.6 * g, 20 + 5.4 * g, 10 + 3.2 * g, a), B_(20 - 5.4 * g, 10 - 1.6 * g, 20 + 5.4 * g, 10 - .4 * g, b)] + ([L_(20 + s * 12, 9 + d, 20 + s * 17, 9 + 2 * d, .9, K) for s in (-1, 1) for d in (-3.4, 0, 3.4)] if k else [])
    if p.get('x'): o += [L_(3, 12, 37, 7, 1.1, '2c8c88')]
    return art(40, 18, o), None, None


def glass(W, H, x, foot, w, h, back):
    """A glass bell over a picture: a bright line, a shine and a knob."""
    X, Y = np.meshgrid(np.arange(W) + .5, np.arange(H) + .5); m = lambda g: (np.abs(X - x) < w + g) & (Y < foot + g) & (((X - x) / (w + g)) ** 2 + np.minimum(0, (Y - foot + h - w) / (w + g)) ** 2 < 1)
    a = back; i = m(0); s = a[..., 3] > 0; a[i & s, :3] = np.uint8(a[i & s, :3] * .86 + np.array([216, 244, 252]) * .14); a[i & ~s] = (196, 228, 240, 90); e = m(2) & ~i; a[e] = (240, 252, 255, 255); e = m(3.4) & ~m(2); a[e] = (28, 36, 52, 255); q = (np.abs(X - x + w * .72) < 2) & (Y > foot - h * .72) & (Y < foot - h * .22); a[q] = (255, 255, 255, 255)
    k = art(W, H, [E_(x, foot - h - 5, 5.4, 5.4, K), E_(x, foot - h - 5, 3.6, 3.6, 'fccc58')]); a[k[..., 3] > 0] = k[k[..., 3] > 0]; return a


def pillow(x, y, k=1., c='8c74c4', d='bca4e4'): return [P_(K, *[v for q in ((-32, -9), (-14, -13), (14, -13), (32, -9), (29, 0), (32, 10), (0, 13), (-32, 10), (-29, 0)) for v in (x + q[0] * k, y + q[1] * k)]), P_(c, *[v for q in ((-29, -7), (-13, -11), (13, -11), (29, -7), (26, 0), (29, 8), (0, 11), (-29, 8), (-26, 0)) for v in (x + q[0] * k, y + q[1] * k)]), P_(d, *[v for q in ((-27, -7), (-13, -11), (13, -11), (27, -7), (0, -4)) for v in (x + q[0] * k, y + q[1] * k)])] + [e for s in (-1, 1) for t in (-8, 9) for e in (E_(x + 32 * s * k, y + t * k, 4 * k, 4 * k, K), E_(x + 32 * s * k, y + t * k, 2.6 * k, 2.6 * k, 'fccc58'))]


def under(p):
    """The little Hopper sits under a glass bell on a cushion, 140x176. The cushion hides his feet."""
    W, H = 140, 176; a = hopper_at(W, H, 70, 158, p['i'], 146); b = art(W, H, [E_(70, 162, 62, 11, K), E_(70, 161, 59, 9, 'a87850'), *pillow(70, 151, 1.5)]); m = b[..., 3] > 0; m[:136] = False; full = a.copy(); q = b[..., 3] > 0; back = b.copy(); g = (a[..., 3] > 0); back[g] = a[g]; X, Y = np.meshgrid(np.arange(W), np.arange(H)); f = q & (Y > 141); back[f] = b[f]
    return glass(W, H, 70, 163, 57, 146, back), None, None


def sign(p):
    """THE BEST, with a gap behind it. after: WE'VE GOT stands there as well, written by another hand. The words themselves are painted by the game or stay strokes."""
    o = [B_(44, 40, 52, 86, K), B_(46, 40, 50, 86, 'a87850'), B_(2, 6, 94, 48, K), B_(4, 8, 92, 46, 'e8c890'), B_(4, 8, 92, 11, 'fff0c8')]; w = [[(0, 0, 4, 0), (2, 0, 2, 7)], [(0, 0, 0, 7), (4, 0, 4, 7), (0, 3.5, 4, 3.5)], [(0, 0, 0, 7), (0, 0, 4, 0), (0, 3.5, 3, 3.5), (0, 7, 4, 7)], [], [(0, 0, 0, 7), (0, 0, 3.4, 1), (3.4, 1, 0, 3.5), (0, 3.5, 4, 5), (4, 5, 0, 7)], [(0, 0, 0, 7), (0, 0, 4, 0), (0, 3.5, 3, 3.5), (0, 7, 4, 7)], [(4, 0, 0, 1.6), (0, 1.6, 4, 4.8), (4, 4.8, 0, 7)], [(0, 0, 4, 0), (2, 0, 2, 7)]]
    for i, g in enumerate(w): o += [L_(12 + 9.4 * i + a * 1.35, 15 + b * 1.5, 12 + 9.4 * i + c * 1.35, 15 + d * 1.5, 1.1, '3c4c6c') for a, b, c, d in g]
    if p['after']: o += [L_(14, 40, 26, 34, 1.4, 'e07c98'), L_(26, 34, 30, 41, 1.4, 'e07c98'), L_(30, 41, 44, 34, 1.4, 'e07c98'), L_(44, 34, 50, 40, 1.4, 'e07c98'), L_(50, 40, 80, 35, 1.4, 'e07c98')]
    else: o += [B_(14, 33, 82, 42, 'f8e8c4')]
    return art(96, 88, o), None, None


def cushion(p):
    """An empty cushion with a label, 84x60. after: a pea is asleep on it."""
    o = pillow(42, 38, 1.1) + [L_(42, 48, 42, 52, .8, K), B_(32, 50, 53, 59, K), B_(33.4, 51.4, 51.6, 57.6, 'fff4d8'), B_(36, 53.4, 49, 54.6, '8c7c98')]
    if p['after']: q = p.get('i', 0) * .7; o += [E_(42, 19 + q, 15, 14 - q, K), E_(42, 19 + q, 13, 12 - q, '7cb848'), E_(38, 14 + q, 6, 4.4, 'b8e078'), L_(35, 21, 39, 22, .9, K), L_(45, 22, 49, 21, .9, K), E_(42, 25.4, 1.6, 1.2, K), L_(42, 6 + q, 45, 2 + q, 1.2, '3c6c34')]
    return art(84, 60, o), None, None


# ---------------------------------------------------------------- Dish of the Day
def plate(o): return [E_(32, 42, 30, 17, K), E_(32, 41, 28, 15, 'e4ecf0'), E_(32, 40.4, 26, 13, 'ffffff'), E_(32, 41, 19, 9, 'c8d4e0'), E_(32, 41.6, 18, 8, 'f0f4f8')] + o
def bowl_(c, o, rim='5c94b0', d='94c8dc'): return [P_(K, 5, 28, 59, 28, 52, 52, 42, 59, 22, 59, 12, 52), P_(rim, 8, 30, 56, 30, 50, 50, 41, 56.6, 23, 56.6, 14, 50), P_(d, 8, 30, 20, 30, 24, 54, 23, 56.6, 14, 50), E_(32, 28, 28, 10, K), E_(32, 28, 26, 8.4, CR), E_(32, 28.6, 22, 6.6, c)] + o
def ball_(x, y, r, c, l): return [E_(x, y, r + 1.6, r + 1.6, K), E_(x, y, r, r, c), E_(x - r * .34, y - r * .38, r * .4, r * .34, l)]
def slice_(x, y, k, c, l, r='a06838'): return [P_(K, x - 15 * k, y - 10 * k, x + 15 * k, y - 10 * k, x + 13 * k, y + 13 * k, x - 13 * k, y + 13 * k), E_(x - 8 * k, y - 10 * k, 9 * k, 7 * k, K), E_(x + 8 * k, y - 10 * k, 9 * k, 7 * k, K), P_(r, x - 14 * k, y - 9 * k, x + 14 * k, y - 9 * k, x + 11.6 * k, y + 11.4 * k, x - 11.6 * k, y + 11.4 * k), E_(x - 8 * k, y - 10 * k, 7.4 * k, 5.4 * k, r), E_(x + 8 * k, y - 10 * k, 7.4 * k, 5.4 * k, r), P_(c, x - 11 * k, y - 10 * k, x + 11 * k, y - 10 * k, x + 9.4 * k, y + 9 * k, x - 9.4 * k, y + 9 * k), E_(x - 6 * k, y - 10 * k, 5.6 * k, 3.4 * k, c), E_(x + 6 * k, y - 10 * k, 5.6 * k, 3.4 * k, c), E_(x - 5 * k, y - 8 * k, 4 * k, 2 * k, l)]
def steam_(*xs): return [L_(x + 2 * (j % 2), 16 - 4 * j, x + 2 * ((j + 1) % 2), 12 - 4 * j, 1.1, 'ffffff') for x in xs for j in range(3)]


def dishes():
    D = {}; D['empty'] = plate([])
    D['radish'] = plate(ball_(32, 32, 13, 'e07090', 'fcc4d0') + [P_(K, 28, 44, 36, 44, 33, 53), P_('fff0f0', 29.6, 44, 34.4, 44, 32.6, 50)] + [e for x in (22, 32, 42) for e in (L_(32, 20, x, 6, 3, K), L_(32, 20, x, 7, 1.7, '7cb848'))] + fire(50, 46, .62))
    D['pea'] = plate(ball_(32, 34, 12, '88c050', 'd0f098') + [L_(32, 21, 32, 47, 1, K)] + [e for s in (-1, 1) for e in (L_(32 + 28 * s, 24, 32 + 20 * s, 44, 2.4, K), L_(32 + 28 * s, 24, 32 + 20 * s, 44, 1.1, 'dce4ec'))])
    D['crust'] = [E_(32, 24, 27, 10, K), P_(K, 5, 24, 59, 24, 54, 54, 10, 54), P_('5c6880', 8, 26, 56, 26, 51.6, 51.6, 12.4, 51.6), P_('8c9cb4', 8, 26, 18, 26, 20, 51.6, 12.4, 51.6), E_(32, 24, 25, 8.4, 'a4b0c4'), E_(32, 25, 21, 6.4, '6c4030'), P_(K, 22, 8, 46, 12, 40, 28, 18, 24), P_('a86c38', 24, 10.4, 43, 13.6, 38.6, 25.6, 20.6, 22.4), P_('dca05c', 24, 10.4, 34, 12, 30, 24, 20.6, 22.4)]
    D['noodles'] = bowl_('6ca890', [E_(x, y, 9, 5, c) for x, y, c in ((22, 25, '3c7460'), (22, 24, '78c49c'), (41, 25, '3c7460'), (41, 24, '78c49c'), (32, 21, '3c7460'), (32, 20, '94d8ac'))] + [E_(32, 20, 5, 2.4, '3c7460'), E_(22, 24, 5, 2.4, '3c7460'), E_(41, 24, 5, 2.4, '3c7460'), L_(44, 21, 60, 3, 2.4, K), L_(44, 21, 60, 3, 1.1, 'dcac70')])
    D['toast'] = plate(slice_(32, 34, 1.05, 'f0cc88', 'fff0c4') + [E_(x, y, 1.9, 1.9, K) for x, y in ((25, 30), (33, 34), (39, 28), (27, 39), (37, 41))] + [E_(x, y, 1.4, 1.4, 'ffffff') for x, y in ((25, 30), (33, 34), (39, 28), (27, 39), (37, 41))])
    D['lemon'] = plate(ball_(32, 31, 15, 'f8d848', 'fff8c0') + [E_(47, 31, 3.4, 3.4, K), E_(47, 31, 2, 2, 'f8d848'), L_(23, 27, 28, 29, 1, K), L_(23, 31, 28, 29, 1, K), L_(41, 27, 36, 29, 1, K), L_(41, 31, 36, 29, 1, K), E_(32, 38, 2.4, 2, K)])
    D['stew'] = steam_(20, 31, 42) + [P_(K, 14, 22, 50, 22, 55, 56, 9, 56), P_('a8b4c8', 16.4, 24, 47.6, 24, 52, 53.6, 12, 53.6), P_('dce4f0', 16.4, 24, 24, 24, 22, 53.6, 12, 53.6), E_(32, 22, 19, 6, K), E_(32, 22, 17, 4.6, 'c86c40')] + [E_(x, y, 1.7, 1.7, '5c6c8c') for y in (34, 41, 48) for x in range(20 + (y == 41) * 4, 50, 8)]
    D['pudding'] = plate([P_(K, 14, 48, 18, 22, 46, 22, 50, 48), P_('c88848', 16.4, 46, 20, 24, 44, 24, 47.6, 46), P_('f0c070', 20, 24, 44, 24, 45.4, 33, 40, 38, 35, 32, 29, 38, 24, 32, 18.6, 35)] + [E_(x, y, 2, 2, '5c3028') for x, y in ((24, 42), (33, 44), (41, 42))])
    D['chew'] = plate([P_(K, 8, 40, 14, 18, 52, 24, 58, 44, 34, 52), P_('e8a848', 11, 39, 16, 20.6, 50, 26, 55, 42.4, 34, 49.4), P_('fcd880', 14, 34, 17, 23, 49, 28, 52, 38, 34, 43), E_(28, 32, 3, 2.4, 'dc9c40'), E_(41, 35, 3.6, 2.6, 'dc9c40')])
    D['cherry'] = plate([L_(24, 34, 36, 8, 1.6, K), L_(42, 34, 36, 8, 1.6, K), E_(44, 10, 8, 4.4, K), E_(44, 10, 6.4, 3, '7cb848')] + ball_(23, 37, 8.6, 'e07098', 'ffd0dc') + ball_(42, 38, 8.6, 'e07098', 'ffd0dc'))
    D['salad'] = bowl_('5c8c44', [e for a, x, y in ((-1, 20, 18), (1, 44, 18), (0, 32, 13)) for e in (P_(K, 32, 30, x - 8, y + 5, x - 6, y - 3, x + a * 5, y - 11, x + 7, y - 2, x + 8, y + 6), P_('88bc58', 32, 28, x - 6, y + 4.4, x - 4.4, y - 2, x + a * 4.4, y - 8.4, x + 5.4, y - 1.4, x + 6, y + 5), L_(32, 27, x + a * 3, y - 5, .8, 'd8f0a0'))] + ball_(32, 25, 4.6, 'fcd850', 'fffbc8'), 'c09058', 'e8c08c')
    D['pickle'] = plate([L_(18, 44, 46, 26, 11, K), E_(18, 44, 11, 11, K), E_(46, 26, 11, 11, K), L_(18, 44, 46, 26, 9.4, '6c9c48'), E_(18, 44, 9.4, 9.4, '6c9c48'), E_(46, 26, 9.4, 9.4, '6c9c48'), L_(17, 39, 42, 23, 2.4, 'b0d47c')] + [E_(x, y, 1.6, 1.6, '3c6430') for x, y in ((20, 46), (28, 42), (36, 36), (45, 31))])
    D['pocket'] = steam_(24, 38) + [P_(K, 8, 28, 56, 28, 54, 54, 44, 60, 20, 60, 10, 54), P_('5c7cb0', 10.6, 30, 53.4, 30, 51.6, 52.4, 43, 57.6, 21, 57.6, 12.4, 52.4), P_('8cacd8', 10.6, 30, 53.4, 30, 53, 36, 11, 36)] + [e for x, y in ((21, 26), (33, 22), (44, 27)) for e in (E_(x, y, 8, 7.4, K), E_(x, y, 6.4, 5.8, '94502c'), E_(x - 2, y - 2, 2.4, 1.8, 'dc9c68'), P_('f0d0a0', x - 2, y + 5.6, x + 2, y + 5.6, x, y + 2))] + [P_('5c7cb0', 10.6, 34, 53.4, 34, 53, 42, 11, 42), L_(12, 35, 52, 35, .9, 'fce4a8')]
    return D


DISHES = ('empty', 'radish', 'pea', 'crust', 'noodles', 'toast', 'lemon', 'stew', 'pudding', 'chew', 'cherry', 'salad', 'pickle', 'pocket')
def dish(p): return art(64, 64, dishes()[p['k']]), None, None


def taste(p):
    """The five tastes, 26x26, told apart by their outline."""
    k = p['k']
    if k == 'sweet': o = [L_(8, 14, 16, 2, 1.8, K), L_(18, 15, 16, 2, 1.8, K), L_(8, 14, 16, 3, .8, '7cb848'), L_(18, 15, 16, 3, .8, '7cb848'), *ball_(8, 17.4, 5, 'e878a0', 'ffe0e8'), *ball_(18.4, 18.4, 5, 'e878a0', 'ffe0e8')]
    elif k == 'salty': o = [P_(K, 13, 1, 24, 7, 24, 19, 13, 25, 2, 19, 2, 7), P_('d4e4f4', 13, 3.4, 22, 8.2, 22, 18, 13, 22.6, 4, 18, 4, 8.2), P_('ffffff', 13, 3.4, 22, 8.2, 13, 13, 4, 8.2), P_('a4bcd8', 13, 13, 22, 8.2, 22, 18, 13, 22.6)]
    elif k == 'bitter': o = [P_(K, 2, 24, 3, 12, 10, 4, 24, 1, 22, 15, 15, 22, 6, 22), P_('5c9c50', 5, 20.4, 5.6, 13, 11.4, 6.4, 21.4, 3.6, 19.8, 14, 14, 19.8), P_('a0d484', 6, 18, 6.6, 13, 11.4, 6.4, 21.4, 3.6), L_(2, 24, 16, 9, 1, K)]
    elif k == 'hot': o = [P_(K, 3, 18, 4, 10, 9, 8, 12, 0, 19, 8, 23, 14, 21, 21, 15, 25, 8, 24), P_('f09030', 5.2, 17.4, 6, 11.4, 10.4, 10, 12.8, 4.4, 17.4, 9.4, 20.6, 14.4, 19, 20, 14.4, 22.8, 8.8, 22), P_('fce47c', 9, 18, 11, 14, 13.4, 11.4, 16.4, 16, 16, 20, 13, 21.6, 10, 20.8)]
    else: o = [E_(13, 13, 9.4, 10.4, K), E_(13, 2.8, 3, 2.6, K), E_(13, 23.2, 3, 2.6, K), E_(13, 13, 7.6, 8.6, 'f8d848'), E_(13, 3.4, 1.4, 1.4, 'f8d848'), E_(13, 22.6, 1.4, 1.4, 'f8d848'), E_(10.4, 9.4, 2.6, 3, 'fffbd0'), E_(17, 16, 1, 1, 'c89020'), E_(12, 18, 1, 1, 'c89020')]
    return art(26, 26, o), None, None


def found(k):
    """What the two find, as acts.py wants it for PARTS."""
    if k == 'list': o = [P_(K, 14, 3, 54, 1, 56, 52, 50, 60, 12, 62, 8, 54, 14, 48), P_('fff4d8', 16, 5, 52, 3, 54, 51, 49, 57.6, 13, 59.6, 11, 54, 16, 49)] + [e for i, y in enumerate((11, 18, 25, 32, 39)) for e in (L_(20, y, 46 - 4 * (i % 2), y - 1, .9, '6c7894'), L_(18, y + 1.4, 49, y - 2.4, .7, '2c8c88'))] + [L_(20, 50, 44, 49, 1.2, '3c3458')]
    else: o = [P_(K, 10, 16, 34, 14, 38, 30, 56, 36, 60, 50, 8, 52), P_('5ca4b0', 12.6, 18.4, 32, 16.6, 36, 32.4, 54, 38.6, 56, 44, 12, 46), P_('a4dce0', 12.6, 18.4, 20, 17.6, 20, 45, 12, 46), P_('8c5c44', 11, 46, 57, 44.4, 57.4, 48, 11, 49.6), E_(22, 17, 12, 4, K), E_(22, 17, 9.6, 2.4, '34506c'), P_(K, 33, 30, 40, 20, 46, 28, 38, 34), P_(K, 38, 32, 50, 27, 50, 37), P_('fcd468', 35, 29, 39.6, 22.6, 43.4, 28, 38, 32), P_('fcd468', 40, 32, 48.4, 29, 48.4, 35)]
    return art(64, 64, o)


ALL = [('stove', stove, dict(idle=[dict(n=1, i=i) for i in (0, 1)], n2=[dict(n=2, i=i) for i in (0, 1)], n3=[dict(n=3, i=i) for i in (0, 1)], n4=[dict(n=4, i=i) for i in (0, 1)], over=[dict(n=5, i=i) for i in (0, 1, 2)]), 64, 60, 32, 0),
       ('threelines', shopping, dict(idle=[dict()]), 64, 76, 32, 0),
       ('listrow', row, dict(idle=[dict(k=0)], big=[dict(k=1)], rest=[dict(k=2)], idle_x=[dict(k=0, x=1)], big_x=[dict(k=1, x=1)], rest_x=[dict(k=2, x=1)]), 40, 18, 20, 9),
       ('bellseat', under, dict(idle=[dict(i=i) for i in range(6)]), 140, 176, 70, 3),
       ('thebest', sign, dict(idle=[dict(after=0)], after=[dict(after=1)]), 96, 88, 48, 2),
       ('emptycushion', cushion, dict(idle=[dict(after=0)], after=[dict(after=1, i=i) for i in (0, 1, 2, 1)]), 84, 60, 42, 2),
       ('dish', dish, dict(idle=[dict(k='empty')], **{k: [dict(k=k)] for k in DISHES[1:]}), 64, 64, 32, 32),
       ('taste', taste, dict(idle=[dict(k='sweet')], salty=[dict(k='salty')], bitter=[dict(k='bitter')], hot=[dict(k='hot')], sour=[dict(k='sour')]), 26, 26, 13, 13)]
