"""Paints the places of the forty-seventh act: python3 art/scene_crank.py [place] [layer]

bands    the front of an enormous drawer: a town made of odds and ends, and rubber bands across the way
keys     the very back of the drawer: keys hang from the ceiling like trees. _crank_far: behind them lies a crank made of brass
coach    the edge of the drawer above the kitchen floor: boards with a deep gap, and in the wall the small door. _shut_far: the small door is shut"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *

low.SCRIPT = 'scene_crank.py'
low.SEA = low.SEA | {'dwood': (R('3c2420', '7c5040', 'b8845c', 'e8bc8c'), .1, .07), 'dcork': (R('5c3c24', '94683c', 'c89c64', 'f0d09c'), .02, .10), 'dpeg': (R('6c4c30', 'ac8050', 'dcb47c', 'fce4b4'), .05, .06), 'dband': (R('84380c', 'cc7420', 'f4a848', 'fcdc9c'), .3, .02), 'dteal': (R('0c3c44', '1c6c70', '3ca89c', '94dcc8'), .4, .03), 'dbra': (R('4c2c0c', '94601c', 'd8a038', 'fcd878', 'fffce0'), 1.2, .03), 'dtin': (R('343c58', '6c7894', 'b0bcd0', 'f0f4fc'), 1.2, .03), 'dcell': (R('142040', '24386c', '3c5ca0', '7ca4dc'), .5, .03)}
OAK = [(0, '241828'), (.4, '4c3438'), (.75, '84604c'), (1, 'b88c68')]


def seg_(x0, y0, x1, y1): t = clamp(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)); return np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)), t


def walls(img, dark, mid, light, n):
    """The inside of a drawer: a back wall of one board, its grain, and a sky of light above it."""
    img[:] = ramp(clamp(.30 + .26 * n + .10 * np.sin(YY * .42 + 3 * np.sin(XX * .012 + YY * .01)) + YY / 700), [(0, dark), (.5, mid), (1, light)])


def bandline(img, x0, y0, x1, y1, r=2.4, c='e08c38', d='fcc878', sag=0.):
    t = clamp((XX - x0) / (x1 - x0)); y = y0 + (y1 - y0) * t + sag * np.sin(np.pi * t); m = (XX > min(x0, x1)) & (XX < max(x0, x1)); s = abs(y1 - y0) / abs(x1 - x0) * .5 + 1; img[m & (np.abs(YY - y) < r * s + 1.4)] = C('3c1810'); img[m & (np.abs(YY - y) < r * s)] = C(c); img[m & (np.abs(YY - y + r * .4) < r * .34)] = C(d)


def tower(img, x, y, w, h, kind, lit=True):
    """Houses of the town: cell a battery, cork, peg a clothes peg, tape a tape measure, die a die."""
    v = clamp((XX - x + w / 2) / w); q = quad(x - w / 2, y - h, x + w / 2, y); o = quad(x - w / 2 - 1.6, y - h - 1.6, x + w / 2 + 1.6, y)
    if kind == 'tape':
        r = w / 2; img[el(x, y - r, r + 1.6, r + 1.6)] = C('1c1830'); m = el(x, y - r, r, r); img[m] = ramp(clamp(1 - v), [(0, '8c6418'), (.6, 'd8a83c'), (1, 'fce48c')])[m]; img[el(x, y - r, r * .5, r * .5)] = C('3c3450'); img[quad(x + r - 5, y - h - 30, x + r + 4, y - r)] = C('1c1830'); q = quad(x + r - 4, y - h - 30, x + r + 3, y - r); img[q] = C('f8e088'); img[q & (YY % 5 < 1)] = C('5c4c30'); return
    img[o] = C('1c1830'); pal = dict(cell=('1c3060', '6c94cc'), cork=('6c4828', 'd8b078'), peg=('7c5430', 'ecc890'), die=('a8a0b8', 'fcf8f4'), spool=('145058', '6cc4b4'))[kind]; img[q] = ramp(clamp(1.06 - v + (0 if kind != 'cork' else .14 * np.sin(XX * 1.7) * np.sin(YY * 1.3))), [(0, pal[0]), (1, pal[1])])[q]
    if kind == 'cell': img[q & (YY < y - h * .68)] = ramp(clamp(1.06 - v), [(0, '9c5420'), (1, 'fcd090')])[q & (YY < y - h * .68)]; box(img, x - w * .18, y - h - 6, x + w * .18, y - h, 'b0bcd0')
    if kind == 'peg': img[q & (np.abs(XX - x) < 1.6) & (YY > y - h * .55)] = C('1c1830'); img[q & (np.abs(YY - y + h * .62) < 3)] = C('a8b4d0')
    if kind == 'die': [img.__setitem__(el(x + a * w * .26, y - h * .5 + b * h * .26, 2.6, 2.6), C('3c3450')) for a, b in ((-1, -1), (1, 1), (0, 0), (1, -1), (-1, 1))]
    if lit and kind != 'die': [(box(img, x + a * w - 3, y - b * h - 5, x + a * w + 3, y - b * h + 4, '1c1830'), box(img, x + a * w - 2, y - b * h - 4, x + a * w + 2, y - b * h + 3, 'fcd070')) for a, b in ((-.22, .24), (.2, .42))]


def far_bands():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 21); walls(img, '3c3448', '6c5c6c', 'a48c88', n); glow(img, 380, 40, 330, 'fce0b0', .50); box(img, 0, 0, W, 12, 'f4d8a8'); box(img, 0, 11, W, 15, '2c2030')
    [img.__setitem__(np.abs(YY - y - 2 * np.sin(XX / 70)) < .9, C('4c3c4c')) for y in (58, 118)]
    for x, w, h, k in ((40, 40, 96, 'peg'), (92, 36, 72, 'cell'), (140, 46, 50, 'cork'), (196, 56, 62, 'tape'), (258, 30, 44, 'die'), (306, 30, 88, 'peg'), (456, 34, 66, 'cell'), (500, 40, 40, 'die'), (548, 44, 84, 'spool'), (604, 58, 58, 'tape'), (668, 44, 92, 'cell')): tower(img, x, 196, w, h, k)
    [glow(img, x, 170, 60, 'ffc070', .22) for x in (100, 300, 470, 640)]
    # the bands across the way, from one pin to the next
    for x, y in ((18, 40), (232, 88), (420, 34), (580, 96), (704, 30)): img[(np.abs(XX - x) < 2.8) & (YY > y) & (YY < 200)] = C('1c1830'); img[(np.abs(XX - x) < 1.6) & (YY > y) & (YY < 200)] = C('b8c4dc'); img[el(x, y, 7, 7)] = C('1c1830'); img[el(x, y, 5.6, 5.6)] = C('3ca89c'); img[el(x - 1.6, y - 1.6, 2, 2)] = C('e0fcf4')
    bandline(img, 18, 52, 232, 96, 2.6, sag=6); bandline(img, 232, 100, 420, 48, 2.6, 'c89430', 'fce48c', 8); bandline(img, 420, 52, 580, 106, 2.6, sag=5); bandline(img, 580, 110, 704, 46, 2.6, '3c9c98', 'b0ece0', 6); bandline(img, 18, 150, 420, 164, 2, '9468b4', 'dcbcf0', 9)
    box(img, 0, 196, W, 216, '5c4448'); box(img, 0, 196, W, 197.6, 'c49c7c'); finish(img, 'bands', .45, .10)


def hangkey(img, x, y0, l, k, c, d, e, kind=0):
    """A key that hangs from the ceiling: a thread, the bow, the shaft, the bit below."""
    img[(np.abs(XX - x) < .9) & (YY < y0)] = C('8c7c94'); r = 13 * k; o = lambda g: (np.abs(np.hypot(XX - x, YY - y0 - r) - r * .72) < r * .26 + g) | ((np.abs(XX - x) < 3 * k + g) & (YY > y0 + 1.9 * r) & (YY < y0 + l + g)) | ((XX > x) & (XX < x + 11 * k + g) & (((np.abs(YY - y0 - l + 5 * k) < 3 * k + g)) | (np.abs(YY - y0 - l + 14 * k) < 3 * k + g))) | ((np.abs(XX - x) < 6 * k + g) & (np.abs(YY - y0 - 2.1 * r) < 2 * k + g))
    img[o(1.5)] = C('14101e'); m = o(0); img[m] = C(c); img[m & ((XX - x) < -1.2 * k) | m & (np.hypot(XX - x, YY - y0 - r) < r * .7) & (YY > y0 + r)] = C(d); img[m & (np.abs(XX - x + 1.8 * k) < .8 * k)] = C(e)


def far_keys(crank=False):
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 22); walls(img, '1c1a2c', '3c3444', '6c5c5c', n); glow(img, 380, 190, 240, 'e8b058', .36); box(img, 0, 0, W, 10, '14101e')
    for x, y, l, k, i in ((60, 4, 96, .8, 0), (130, 18, 84, .7, 1), (196, 2, 104, .8, 2), (262, 22, 74, .64, 0), (468, 20, 80, .66, 1), (520, 4, 100, .8, 0), (590, 16, 88, .74, 2), (668, 2, 104, .84, 1)): hangkey(img, x, y, l, k, *(('5c5464', '80748c', 'a498ac'), ('6c5434', '94784c', 'c4a870'), ('4c5468', '707c94', '9caabc'))[i])
    for x, y, l, k, i in ((14, 0, 150, 1.2, 1), (166, 0, 138, 1.05, 0), (566, 0, 142, 1.1, 1), (706, 0, 154, 1.2, 0)): hangkey(img, x, y, l, k, *(('b08434', 'dcb458', 'fff0b0'), ('8c94a8', 'c0c8d8', 'fcfcff'))[i])
    # a lock as a gate, and locks as houses
    for x, w, h in ((96, 40, 34), (300, 34, 28), (452, 36, 30), (628, 42, 36)): img[(np.abs(np.hypot((XX - x) / (w * .34), (YY - 198 + h) / (h * .7)) - 1) < .22) & (YY < 200 - h)] = C('8c94a8'); box(img, x - w / 2 - 1.4, 198 - h - 1.4, x + w / 2 + 1.4, 198, '14101e'); q = quad(x - w / 2, 198 - h, x + w / 2, 198); img[q] = ramp(clamp(1.05 - (XX - x + w / 2) / w), [(0, '6c4c1c'), (1, 'd8b058')])[q]; img[el(x, 198 - h * .6, 3.4, 3.4)] = C('fcd070'); img[(np.abs(XX - x) < 1.6) & (YY > 198 - h * .6) & (YY < 198 - h * .2)] = C('fcd070'); glow(img, x, 198 - h * .5, 30, 'ffc060', .22)
    if crank:
        glow(img, 380, 170, 120, 'ffe4a0', .55)
        for g, c in ((2, '2c1808'), (0, 'd8a038')): img[(seg_(330, 180, 426, 174)[0] < 5.4 + g) | (seg_(426, 174, 426, 158)[0] < 5 + g)] = C(c); img[el(330, 180, 13 + g, 14 + g)] = C(c); img[quad(419 - g, 128 - g, 433 + g, 158)] = C('2c1808' if g else 'a07048')
        img[seg_(338, 177, 424, 171)[0] < 1.4] = C('fff4c0'); img[el(330, 180, 5.4, 6)] = C('2c1808'); img[quad(420, 128, 424, 158)] = C('dcac7c'); [box(img, 417, y, 435, y + 4, 'f4c860') for y in (126, 154)]
    box(img, 0, 196, W, 216, '2c2430'); box(img, 0, 196, W, 197.6, '94785c'); finish(img, 'keys', .45, .10)


def far_coach(shut=False):
    """Boards like a wide road along the edge of the drawer, and far below and beyond is the kitchen with the cold stove."""
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 23); img[:] = ramp(clamp(YY / 210 + .18 * (n - .5)), [(0, '20203c'), (.6, '4c4868'), (1, '8c7c8c')]); glow(img, 150, 190, 240, 'fcc088', .34)
    # the stove with its old sun, black and cold
    keep = img.copy(); iron(img, 210, '181c38', '2c3258', 7); part = (XX > 402) & (XX < 640) & (YY > 44); img[:] = np.where(part[..., None], img, keep); box(img, 394, 40, 648, 48, '4c5480'); box(img, 394, 40, 648, 41.6, '8c98c0'); img[el(520, 44, 62, 10) & (YY < 44)] = C('0c0e20'); img[el(520, 42, 58, 8) & (YY < 42)] = C('1c2038')
    for g, c in ((2, '0c0e20'), (0, '242a4c')): img[quad(440 - g, 92 - g, 600 + g, 176 + g)] = C(c)
    [box(img, 462, y, 578, y + 5, '10122a') for y in (112, 126, 140)]; [(img.__setitem__(el(x, 68, 8, 8), C('0c0e20')), img.__setitem__(el(x, 68, 6, 6), C('5c648c'))) for x in (436, 478, 562, 604)]; img[el(520, 68, 10, 10)] = C('0c0e20'); img[el(520, 68, 3, 3)] = C('8c6430')
    # the skirting board with the small door in it
    q = quad(0, 128, 402, 200); img[q] = ramp(clamp(.7 - (YY - 128) / 160 + .2 * (n - .5)), [(0, '3c3450'), (1, '8c7c90')])[q]; box(img, 0, 126, 402, 130, 'bca8b0'); x = 250
    img[quad(x - 25, 134, x + 25, 200)] = C('241828'); img[quad(x - 22, 137, x + 22, 200)] = C('7c5438' if shut else 'fce0a0')
    if shut: img[quad(x - 22, 137, x - 18, 200)] = C('a87c54'); [box(img, x - 14, y, x + 14, y + 20, '5c3c2c') for y in (144, 172)]; img[el(x + 15, 170, 3.4, 3.4)] = C('fcd870')
    else: img[quad(x + 22, 137, x + 40, 204)] = C('241828'); img[quad(x + 24, 139, x + 38, 202)] = C('a87c54'); glow(img, x, 170, 60, 'ffe0a0', .4)
    box(img, 0, 200, W, 216, '5c4448'); box(img, 0, 200, W, 201.6, 'c49c7c'); finish(img, 'coach', .45, .10)


# ---------------------------------------------------------------- what stands there

def bench(seed=1):
    """A clothes peg as a bench, and a cork to sit on."""
    def paint(c): c.hull((-4, 12, 0), slab(24, 2.4, 6, 1), 'dpeg'); c.hull((-4, 22, -5), slab(24, 5, 1.8, 1), 'dpeg'); [c.hull((x, 6, z), slab(2, 6, 1.8, .6), 'dpeg') for x in (-22, 14) for z in (-4, 4)]; c.hull((30, 8, 4), drum(8, 8, 22, 9), 'dcork')
    return 86, 48, 40, 12, paint, None


def pinpost(seed=1):
    """Two pins, and a band wound round both."""
    def paint(c):
        for x, m in ((-16, 'dteal'), (16, 'dteal')): c.tube([(x, 0, 0), (x, 44, 0)], [2], 'dtin'); c.blob((x, 47, 0), 6, m)
        [c.tube([(-18, y, 0), (-16, y, 3), (16, y + 1, 3), (18, y + 1, 0), (16, y + 1, -3), (-16, y, -3), (-18, y, 0)], [1.8], 'dband') for y in (20, 28)]
    return 56, 66, 28, 10, paint, None


def cell(seed=1):
    def paint(c): c.hull((0, 9, 0), drum(26, 9, 26), 'dcell', R=rot('z', 86)); c.hull((-22, 9, 0), drum(6, 9.4, 26), 'dband', R=rot('z', 86)); c.hull((-30, 9.4, 0), drum(2, 4, 16), 'dtin', R=rot('z', 86)); c.hull((22, 24, -6), slab(9, 9, 9, 2), 'dtin', R=rot('y', 24)); [c.blob((22 + a, 24 + b, 4), 1.6, 'dcell') for a, b in ((-4, 4), (4, -4), (0, 0))]
    return 82, 54, 40, 12, paint, None


def keytree(seed=1):
    """An old key stuck in the ground, with smaller ones on it like fruit."""
    def paint(c):
        m = 'dbra' if seed % 2 else 'dtin'; c.tube([(0, 0, 0), (0, 44, 0)], [3.6], m); c.tube([(13 * np.cos(a), 56 + 12 * np.sin(a), 0) for a in np.linspace(0, 6.283, 27)], [3.8], m); c.hull((0, 42, 0), drum(1.6, 6.4, 20), m); [c.hull((8, y, 0), slab(7, 2.6, 2.4, .8), m) for y in (8, 17)]
        for x, y, q in ((-11, 46, 'dtin' if seed % 2 else 'dbra'), (12, 47, 'dteal')): c.tube([(x, y, 2), (x, y - 8, 4)], [.6], 'dband'); c.tube([(x + 3 * np.cos(a), y - 11 + 3 * np.sin(a), 4) for a in np.linspace(0, 6.283, 13)], [1.2], q); c.tube([(x, y - 14, 4), (x, y - 24, 4), (x + 4, y - 24, 4)], [1.3], q)
    return 54, 88, 26, 12, paint, None


def padlock(seed=1):
    def paint(c): c.hull((0, 13, 0), slab(16, 13, 6, 3), 'dbra' if seed % 2 else 'dtin'); c.tube([(-10, 24, 0), (-10, 36, 0), (0, 44, 0), (10, 36, 0), (10, 30, 0)], [2.8], 'dtin'); c.blob((0, 15, 6), (3.4, 3.4, 1), 'dcell'); c.tube([(0, 14, 6.6), (0, 6, 6.6)], [1.6], 'dcell')
    return 48, 62, 24, 10, paint, None


low.PLACES |= {'bands': ('a08c94', 'dcb498', '1c1828', '6c5450', [(cell, 10, 1.25, 1), (bench, 176, .62, 1), (pinpost, 606, .84, 1), (cell, 716, 1.2, 2)]), 'keys': ('6c6070', 'a88c70', '141020', '5c4c50', [(keytree, 8, 1.15, 1), (padlock, 178, .66, 2), (padlock, 606, .84, 1), (keytree, 714, 1.2, 2)]), 'coach': ('6c6480', 'b89c90', '1c1828', '6c5450', [(pinpost, 8, 1.1, 1), (padlock, 716, 1.2, 1)])}


def boards(dark, a, b, c, d, gap=False):
    """The bottom of the drawer: long boards that run away from one, their grain, and in the last place a deep gap."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; z = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (16 + z * .40); j = np.abs((u + .5) % 1.0 - .5); i = np.floor(u + .5); img = g['pick'](.46 + .10 * np.sin(i * 2.7) + .12 * np.sin(u * 31 + 2 * np.sin(z * .06 + i)) + .16 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .20 * g['pool'], dark, a, b, c, d); img[j < .035] = C(dark) * .7
        if gap: m = (z > 26) & (z < 33); img[m] = C('0c0a16'); img[(z >= 33) & (z < 34.4)] = C(d); img[(z > 24.6) & (z <= 26)] = C(a)
        return img
    return paint


low.FLOORS |= dict(bands=boards('2c2028', '4c3838', '6c5048', '8c6c58', 'bc987c'), keys=boards('1c1620', '342a34', '4c3e40', '685850', '94806c'), coach=boards('2c2028', '4c3838', '6c5048', '8c6c58', 'bc987c', True)); q0 = {'bands': ('1c1828', '4c3438', '8c6450'), 'keys': ('141020', '342a34', '6c5c50'), 'coach': ('1c1828', '443440', '7c6460')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(bands=('ffe0b0', 430, 4, 80, 5), keys=('ffd090', 380, 3, 70, 5), coach=('ffd8b0', 240, 3, 70, 5))
sp.ALL = ALL = ('bands', 'keys', 'coach'); sp.SHADE = {p: q[0] for p, q in q0.items()}; sp.MORE = dict(bands={}, keys={'crank': True}, coach={'shut': True}); sp.far_bands, sp.far_keys, sp.far_coach = far_bands, far_keys, far_coach


if __name__ == '__main__':
    what = sys.argv[1:]; places = [q for q in what if q in ALL] or ALL; layers = [q for q in what if q not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in places:
        for t in layers: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
