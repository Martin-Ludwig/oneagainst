"""Paints the places on the three ships: python3 art/scene_ships.py [place] [layer]

emptydeck  the deck of the Actually: a number on every door, and nobody at the rail
lecture    her lecture hall: a blackboard on which everything has been answered already
bow        her bow in the evening. The two other ships wait below
corridor   the corridor between two bunks at night, and far too long
concord    the long hallway of Concord: carpet, curtains, and a cloakroom with what the guests had to hand in
longtable  the table of everybody. It reaches to the horizon
tablehead  the head of that table, where one chair is much larger than the others"""
import sys
import numpy as np
import scene_house as house, scene_low as low, scene_pass
from clock import drum
from raster import bezier, hexc, lerp, rot, slab
from scene import C, W, blur, clamp, noise, over, ramp
from scene_even import box
from scene_low import H, XX, YY, finish, glow, sky, stars
from scene_post import DIGITS, sit
from scene_sugar import cloud
from threeships import SHIPS, coin, bow as ribbon

low.SCRIPT = 'scene_ships.py'
low.SEA = SHIPS | low.SEA | {k: SHIPS[k] for k in ('lacquer', 'maple', 'cover', 'page', 'line', 'cork', 'board', 'chalky', 'plaid', 'fleece', 'linen', 'silver', 'china', 'wine', 'gown', 'cushion', 'ink', 'pencil', 'gold')}
Y0 = 226


# ---------------------------------------------------------------- what is far away

def digits(img, x, y, word, s, col):
    for i, d in enumerate(str(word)):
        g = np.array([int(q) for q in DIGITS[d]]).reshape(5, 3); u, v = np.floor((XX - x) / s - i * 4 + len(str(word)) * 2).astype(int), np.floor((YY - y) / s + 2.5).astype(int); ok = (u >= 0) & (u < 3) & (v >= 0) & (v < 5); m = ok & (g[v.clip(0, 4), u.clip(0, 2)] > 0); img[m] = C(col)


def disc_(img, x, y, r, col): img[np.hypot(XX - x, YY - y) < r] = C(col)


def cabin(img, x, n, top, wall='6c88a4', open_=False):
    """A door with a round window and a number, exactly like the next one."""
    box(img, x - 17, top, x + 17, Y0, 'dce8ec'); box(img, x - 14, top + 3, x + 14, Y0, '48688c'); box(img, x - 14, top + 3, x - 12, Y0, '7c9cb8'); disc_(img, x, top + 24, 8.4, 'e8f0f0'); disc_(img, x, top + 24, 6, 'ffe8a8' if open_ else '203450'); open_ or box(img, x - 4, top + 19, x - 1, top + 22, '88b0cc'); box(img, x - 10, top + 42, x + 10, top + 54, 'f4f4ec'); digits(img, x, top + 48, n, 1.6, 'b03850'); disc_(img, x + 9, top + 70, 2, 'ecc458')


def far_emptydeck():
    img = sky((0, '5c9cd4'), (.35, '98c8e8'), (.6, 'd8ecf4'), (1, 'c4dcec')); [cloud(img, x, y, s) for x, y, s in ((60, 40, .9), (300, 26, .7), (640, 44, 1.))]
    y = 74; m = YY > y; n = noise(H, W, 50, 3, 3)[..., None]; img[m] = (C('7894b0') * (1.06 - .16 * clamp((YY - y) / 150)[..., None]) * (.97 + .05 * n))[m]                   # the wall lies in the shade of the deck above
    for yy in range(y + 30, Y0, 24): box(img, 0, yy, W, yy + 1.4, '6880a0')
    box(img, 0, y - 12, W, y + 4, 'f4f8f8'); box(img, 0, y + 4, W, y + 8, '3c5478'); box(img, 0, y - 15, W, y - 12, 'b03850'); [box(img, x, y - 46, x + 2.4, y - 14, 'f4f8f8') for x in range(6, W, 28)]; [box(img, 0, y - q, W, y - q + 2, 'f4f8f8') for q in (46, 36, 26)]                          # and there is the rail of the deck above
    for i in range(9): cabin(img, 36 + 82 * i, 112 + i, 106)
    for i in range(8): x = 77 + 82 * i; box(img, x - 2.6, 92, x + 2.6, 96, 'ecc458'); disc_(img, x, 101, 5, 'fff4d0'); box(img, x - 5, 96, x + 5, 98, 'dce8ec')
    box(img, 0, Y0 - 8, W, Y0, '3c5478'); box(img, 0, Y0 - 9.6, W, Y0 - 8, 'dce8ec'); finish(img, 'emptydeck', .7, .30)


def chalkline(img, x0, x1, y, seed, k=.62):
    """A line of an answer: signs that nobody has asked for."""
    r = np.random.default_rng(seed); x = x0
    while x < x1 - 6:
        w = r.uniform(3, 7); t = r.integers(5); c = C('dcece0') * k + C('2c5848') * (1 - k)
        if t < 3: q = (np.abs(YY - y - 2.4 * np.sin((XX - x) * 1.5 + t)) < 1) & (XX > x) & (XX < x + w)
        elif t == 3: q = (np.abs(np.hypot(XX - x - 3, YY - y) - 2.6) < .9)
        else: q = ((np.abs(XX - x - 2) < .9) | (np.abs(YY - y) < .9)) & (np.abs(XX - x - 2) < 3.2) & (np.abs(YY - y) < 3.6)
        img[q] = c; x += w + r.choice([2, 2, 6])


def far_lecture():
    img = np.zeros((H, W, 3)); house.panels(img, YY < 300, -10, Y0, '8c6448', '5c3c3c', 'b88860', 60); glow(img, 360, 20, 260, 'ffe8b0', .10)
    for s in (-1, 1):                                                                                          # rows of benches climb up on both sides, and all of them are empty
        for i in range(6):
            y = Y0 - 6 - 32 * i; x = 226 + 26 * i; m = (s * (XX - 360) > x) & (YY > y - 24) & (YY < y + 40); img[m] = (C('5c3c3c') * (1 + .07 * i))[None]; m = (s * (XX - 360) > x) & (YY > y - 26) & (YY < y - 20); img[m] = C('dcac74') * (1 - .05 * i); m = (s * (XX - 360) > x + 4) & (YY > y - 20) & (YY < y) & ((s * (XX - 360) - x) % 26 < 22); img[m] = C('a87450') * (1 - .06 * i)
            for j in range(5): a = 360 + s * (x + 16 + 26 * j); disc_(img, a, y - 30, 2.4, 'f4ead4'); box(img, a - 6, y - 28, a + 6, y - 26, 'e8dcc4')              # paper lies at every seat
    box(img, 146, 22, 574, 190, 'c88c50'); box(img, 146, 22, 574, 25, 'f0c080'); box(img, 154, 30, 566, 182, '2c5848'); n = noise(H, W, 40, 3, 6); m = (XX > 154) & (XX < 566) & (YY > 30) & (YY < 182); img[m] = (C('2c5848') + (n[..., None] - .5) * .13)[m]
    for i in range(3):
        a = 168 + 136 * i
        for j in range(7): chalkline(img, a, a + (112, 88, 120, 70, 104, 116, 60)[(j + 2 * i) % 7], 46 + 19 * j, i * 9 + j, .66 - .24 * (j > 2))
        i and box(img, a - 13, 40, a - 11.6, 172, 'a8c8b4', .6)
    for x, y in ((250, 142), (398, 160), (530, 86)): q = (np.abs(np.hypot((XX - x) / 26, (YY - y) / 10) - 1) < .09); img[q] = C('f0a0a4')                                # and what counts is ringed twice
    box(img, 146, 190, 574, 197, 'e8b474'); [box(img, x, 186, x + 10, 190, c) for x, c in ((200, 'ffffff'), (214, 'f4c8c8'), (470, 'ffffff'), (420, 'e8dcb0'))]; box(img, 0, Y0 - 12, W, Y0, '5c3c3c'); box(img, 146, Y0 - 16, 574, Y0 - 11, 'c88c50'); finish(img, 'lecture', .8, .34)


def small(kind, k):
    """The two others, made small."""
    import agreeable, ship
    from map_even import shrunk
    if kind == 'white': im = agreeable.finish(agreeable.agreeable(lean=0., legs=False, eyes=.3, open_=False)); return shrunk(im, agreeable.OX, agreeable.H - agreeable.OY, k)
    return shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, k)


def far_bow(name='bow', others=True):
    img = sky((0, '2c4c8c'), (.3, '6c84b8'), (.52, 'd8a8b0'), (.68, 'fcd8a8'), (.78, 'fff0c8'), (1, 'e8b8a0')); glow(img, 520, 190, 130, 'fff0b0', .34); cl = noise(H * 3, W, 110, 5, 17)[::3]; img = over(img, np.broadcast_to(C('ffd8c0'), img.shape), clamp((cl - .55) * 5) * np.interp(YY, [10, 60, 150, 185], [.1, .5, .5, 0]))
    if others:
        for kind, x, y, k in (('brown', 128, 150, 3), ('white', 590, 128, 4)): im, ox, oy = small(kind, k); sit(img, (im.astype(float) / 255, ox, oy), x, y, 1., 'f4c8b0', .42)
    for y, h, col, seed in ((186, 30, 'ecc8c4', 14), (204, 24, 'c0a4bc', 15), (220, 20, '9c90b8', 16)): n = noise(H, W, 44, 4, seed); top = y - h * (n[150:151] - .4) * 2; lit = clamp(1 - (YY - top) / 22); img = over(img, C(col) * (.8 + .34 * lit[..., None]) + .08 * (n[..., None] - .5), low.soft(YY - top, 3))
    x0 = 400                                                                                                   # the deck runs out into a point, and the rail with it
    for s in (-1, 1):
        t = clamp((s * (XX - x0)) / 420); y = 196 + 26 * t ** .8; on = s * (XX - x0) >= 0; m = on & (YY > y) & (YY < Y0 + 20); img[m] = C('b8c8d8'); m = on & (np.abs(YY - y) < 2.4); img[m] = C('ffffff'); rail = y - 22 - 34 * t; m = on & (np.abs(YY - rail) < 1.6 + 1.4 * t); img[m] = C('f0c868'); m = on & (np.abs(YY - (rail + y) / 2) < .9 + .8 * t); img[m] = C('dce4f0')
        for i in range(11): q = (i / 10.) ** 1.6; a = x0 + s * 420 * q; yy = 196 + 26 * q ** .8; box(img, a - 1 - 1.4 * q, yy - 22 - 34 * q, a + 1 + 1.4 * q, yy, 'ffffff')
    finish(img, name, .8, .20)


def corridor_door(img, x, top, col, dark, light, lit=False, name=None):
    box(img, x - 24, top - 5, x + 24, Y0, dark); box(img, x - 20, top, x + 20, Y0, col); box(img, x - 20, top, x - 18, Y0, light); [box(img, x - 13, top + a, x + 13, top + b, dark, .5) for a, b in ((34, 58), (66, 100))]; disc_(img, x, top + 18, 8, light); disc_(img, x, top + 18, 6, 'ffd890' if lit else '182440'); disc_(img, x + 14, top + 62, 2.4, 'e8c068')
    if lit: box(img, x - 19, Y0 - 4, x + 19, Y0, 'ffe0a0'); glow(img, x, Y0, 46, 'ffc880', .22)


def far_corridor(name='corridor', out=False):
    """At night. In the middle one looks down its whole length, door behind door, and at the end it is a little lighter."""
    img = np.zeros((H, W, 3)); house.panels(img, YY < 300, 60, Y0, '3c4468', '20244c', '5c6c90', 48); m = YY < 60; img[m] = C('2c3058'); box(img, 0, 56, W, 61, '5c6c90'); [box(img, x, 0, x + 5, 58, '20244c') for x in range(20, W, 92)]
    x, y = 322, 150; wd, ht = 86, 74; m = (np.abs(XX - x) < wd + 9) & (YY > y - ht - 18) & (YY < Y0); img[m] = C('6c5868'); m = (np.abs(XX - x) < wd + 9) & (YY > y - ht - 18) & (YY < y - ht - 14); img[m] = C('a08890'); dy = np.where(YY > y, (YY - y) / (Y0 - y), (y - YY) / (ht + 9.)); d = np.maximum(np.abs(XX - x) / wd, dy); on = (np.abs(XX - x) < wd) & (YY > y - ht - 9) & (YY < Y0)
    side = np.abs(XX - x) / wd >= dy; depth = 1 / np.maximum(d, .04); k = clamp((depth - 1) / 9)[..., None]; wall = C('34406c') * (1 - k) + C('a894a0') * k; floor = C('28706c') * (1 - k) + C('a8c0a8') * k; roof = C('242850') * (1 - k) + C('8c84a0') * k; img[on] = np.where(side[..., None], wall, np.where((YY > y)[..., None], floor, roof))[on]
    door = on & side & ((depth * 1.15) % 1 < .46) & ((y - YY) / (ht * np.maximum(d, .04)) < .55); img[door] = (img * .62)[door]; e = on & ((depth * 1.15) % 1 < .06) & side; img[e] = (img * .5 + C('d8b8a0') * .35)[e]; m = on & ~side & (YY > y) & (np.abs(XX - x) > .74 * wd * d); img[m] = (C('6c4c50') * (1 - k) + C('c0a498') * k)[m]
    m = np.maximum(np.abs(XX - x) / 6.5, np.abs(YY - y) / 7) < 1; img[m] = C('fff4d0'); glow(img, x, y, 44, 'ffe8b8', .5)
    for a, lit, c in ((56, False, '5c4458'), (158, not out, '3c5c78'), (498, not out, '78504c'), (606, False, '486858')): corridor_door(img, a, 104, c, '1c2044', '98a0b8', lit)
    for a, w, h, t in ((552, 17, 13, -9),): q, r = np.cos(np.radians(t)), np.sin(np.radians(t)); u, v = (XX - a) * q + (YY - 122) * r, -(XX - a) * r + (YY - 122) * q; m = (np.abs(u) < w) & (np.abs(v) < h); img[m] = C('c89c58'); m = (np.abs(u) < w - 3) & (np.abs(v) < h - 3); img[m] = C('e8c890'); m &= v > 2; img[m] = C('a87058'); [img.__setitem__((np.hypot(u - i, v) < 2.6), C(c)) for i, c in ((-9, '54345c'), (-3, 'f0c8a0'), (3, '4c7c8c'), (9, 'd8a850'))]                # the picture of the feast hangs crooked
    q = 430; lx, ly = q + 14, 92; t = clamp((YY - 0) / ly); m = (np.abs(XX - q - 14 * t) < 1.2) & (YY < ly); img[m] = C('181c40'); m = (np.abs(XX - lx) < 9 + (YY - ly) * .3) & (YY > ly) & (YY < ly + 12); img[m] = C('b88c50'); m = np.hypot((XX - lx - 3) / 7, (YY - ly - 13) / 5) < 1; img[m] = C('fff0b0'); glow(img, lx, ly + 20, 120, 'ffc878', .30)                                    # a lamp that swings
    box(img, 0, Y0 - 5, W, Y0, '20244c', .8); finish(img, name, .9, .16)


def curtain(img, x, w, y0, y1, col, lite, dark):
    u = (XX - x) / w; m = (np.abs(u) < 1) & (YY > y0) & (YY < y1); f = .5 + .5 * np.sin(u * 13 + 1.2 * np.sin(YY / 40)); img[m] = (C(dark) * (1 - f)[..., None] + C(col) * f[..., None])[m]; m &= f > .93; img[m] = C(lite)


def hanger(img, x, y, kind):
    """What makes somebody who they are, neatly on a hanger."""
    box(img, x - .9, y - 9, x + .9, y, 'f0dca0'); m = (np.abs(YY - y - np.abs(XX - x) * .5) < 1.4) & (np.abs(XX - x) < 13); img[m] = C('b88858'); y += 9
    if kind == 'yawn':                                                                                         # a mouth, wide open, and a small cloud around it
        for a, b, r in ((-9, 13, 9), (9, 13, 9), (0, 6, 9), (0, 20, 10)): disc_(img, x + a, y + b, r, 'dcd0f0')
        img[np.hypot((XX - x) / 7, (YY - y - 13) / 9) < 1] = C('5c3868'); img[np.hypot((XX - x) / 4.4, (YY - y - 18) / 4) < 1] = C('ec9cb0')
    elif kind == 'ruler': box(img, x - 5, y, x + 5, y + 50, 'f0c868'); [box(img, x - 5, y + 4 + 6 * i, x + (1 if i % 2 else -1), y + 5.6 + 6 * i, '5c4040') for i in range(8)]
    elif kind == 'price': m = (np.abs(XX - x) < 11) & (YY > y + 6 + np.abs(XX - x) * .6) & (YY < y + 36); img[m] = C('fffaf0'); disc_(img, x, y + 12, 2, '805868'); digits(img, x, y + 25, 4, 2.6, 'b87830')
    elif kind == 'crew':                                                                                       # five tiny sailors in a row on a string
        for i in range(5): a = x - 14 + 7 * i; box(img, a - 2.4, y + 12, a + 2.4, y + 21, '3c5c94'); disc_(img, a, y + 9, 2.8, 'f0c8a0'); box(img, a - 3, y + 4.4, a + 3, y + 7, 'ffffff')
        box(img, x - 17, y + 21, x + 17, y + 24, 'a87048')
    else: m = (np.abs(XX - x) < 9 + (YY - y) * .1) & (YY > y) & (YY < y + 44); img[m] = C(kind); m &= np.abs(XX - x) < 1; img[m] = C(kind) * .8


def far_concord():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 3, 4)[..., None]; img[:] = C('94808c') * (.96 + .08 * n); m = ((XX + 14 * (np.floor(YY / 22) % 2)) % 28 < 3) & (YY % 22 < 3); img[m] = C('a8949c'); house.panels(img, (YY > 172) & (YY < Y0), 172, Y0, 'c4b098', '7c686c', 'ecdcb8', 46)
    box(img, 0, 34, W, 44, 'ecdcb8'); box(img, 0, 44, W, 47, '7c686c'); m = YY < 34; img[m] = C('74667c'); [box(img, x, 30, x + 5, 34, 'ecdcb8') for x in range(4, W, 14)]
    for x in (18, 190, 530, 702): curtain(img, x, 26, 47, Y0, '6c5c94', 'a498c8', '443868'); box(img, x - 29, 140, x + 29, 145, 'e0b858')
    a, b = 214, 506; box(img, a, 62, b, Y0, 'ecdcb8'); box(img, a + 6, 68, b - 6, Y0, '4c4460'); m = (XX > a + 6) & (XX < b - 6) & (YY > 68) & (YY < 190); img[m] = (C('4c4460') * (1.2 - .5 * clamp((YY - 68) / 120))[..., None])[m]; box(img, a + 6, 82, b - 6, 85, 'e0b858')                                                                       # the cloakroom
    for i, k in enumerate(('6c7c98', 'yawn', '88708c', 'ruler', '5c7c80', 'price', '8c7c68', 'crew')): hanger(img, a + 28 + 34 * i, 94, k)
    box(img, a, 188, b, 196, 'f4e8cc'); box(img, a + 4, 196, b - 4, Y0, 'a88c78'); [box(img, x, 200, x + 30, Y0 - 5, 'bca48c') for x in range(a + 14, b - 30, 40)]; box(img, 430, 180, 442, 188, 'e0b858'); disc_(img, 436, 180, 5, 'fce08c')
    for x in (104, 616):                                                                                       # a door on each side, and both are shut
        box(img, x - 36, 84, x + 36, Y0, 'ecdcb8'); box(img, x - 31, 89, x + 31, Y0, '9c8890'); box(img, x - 1, 89, x + 1, Y0, '5c4c60'); [box(img, x + d, 98, x + d + 20, 150, 'b0a0a4') for d in (-26, 6)]; [box(img, x + d, 158, x + d + 20, 214, 'b0a0a4') for d in (-26, 6)]; [disc_(img, x + d, 156, 2.4, 'e0b858') for d in (-4, 4)]
    [glow(img, x, 96, 60, 'ffe4a8', .20) for x in (62, 148, 572, 658)]; finish(img, 'concord', .8, .36)


def guests(img, x0, x1, y, k, seed, n, alike=True):
    """People who sit very straight, all of them with a napkin in the collar."""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1); r = np.random.default_rng(seed + i); hair = ('4c3440', 'c4b8b8', '7c5438', 'd8b060', '28243c')[r.integers(5)]; skin = ('f0c8a0', 'c89068', '8c5c44', 'e4b088')[r.integers(4)]; coat = ('6c7890', '7c7498', '64807c', '8c7c80')[r.integers(4)]
        img[(np.hypot((XX - x) / (7 * k), (YY - y) / (13 * k)) < 1) & (YY < y)] = C(coat); m = (YY > y - 11 * k) & (YY < y - 3 * k) & (np.abs(XX - x) < (YY - y + 12 * k) * .42); img[m] = C('fcf8f0'); disc_(img, x, y - 17 * k, 5 * k, skin); m = (np.hypot(XX - x, YY - y + 18.4 * k) < 5.4 * k) & (YY < y - 18 * k); img[m] = C(hair); [box(img, x + d * k - .7 * k, y - 16.6 * k, x + d * k + .7 * k, y - 15.4 * k, '28203c') for d in (-1.8, 1.8)]


def candle_(img, x, y, k): box(img, x - 1.4 * k, y - 15 * k, x + 1.4 * k, y, 'fcf4e0'); img[np.hypot((XX - x) / (1.6 * k), (YY - y + 18 * k) / (3.4 * k)) < 1] = C('ffe890'); box(img, x - 3 * k, y - 1.4 * k, x + 3 * k, y, 'd8b060')


def hall_(img, sky_='4c5890'):
    """High windows with cream frames on both sides, and between them nothing but lilac."""
    n = noise(H, W, 60, 3, 4)[..., None]; img[:] = C('8c8098') * (.94 + .10 * n); box(img, 0, 16, W, 24, 'ecdcb8'); box(img, 0, 24, W, 27, '6c607c')


def far_longtable(people=True, save=True):
    img = np.zeros((H, W, 3)); hall_(img); hy = 112; vx = 360
    out = ramp(YY / 150, [(0, 'a8b8e0'), (.6, 'e4d4dc'), (1, 'f8ecd4')]); m = YY < hy; img[m] = out[m]                                                      # there is no wall at the end, only light
    m = YY > hy; t = clamp((YY - hy) / (Y0 - hy)); q = t[m][:, None]; img[m] = C('c4b8c4') * (1 - q) + C('746888') * q
    for s in (-1, 1):                                                                                          # pillars and curtains, one pair behind the other
        for i in range(9)[::-1]:
            z = 1.55 ** i * .30; k = 1 / (1 + 2.2 * z); x = vx + s * (60 + 380 * k ** 1.7); w = 46 * k ** 1.5; top = hy - 150 * k ** .9; base = hy + (Y0 - hy) * k ** 1.3; haze = clamp(1 - k * 1.25) * .7; f = lambda c: C(c) * (1 - haze) + C('ecdcd8') * haze
            m = (np.abs(XX - x) < w) & (YY > top) & (YY < base); fold = .5 + .5 * np.sin((XX - x) / w * 9); img[m] = (f('5c5088') * (1 - fold)[..., None] + f('8c80b8') * fold[..., None])[m]; m = (np.abs(XX - x + s * w * .9) < w * .24) & (YY > top) & (YY < base); img[m] = f('ecdcb8')
    end = Y0 - 34; side = lambda y: 4 + 112 * (y - hy) / (end - hy)                                                     # the table ends in front, so that one sees that it is one
    row = [1 / (1 + .24 * i) for i in range(34)][::-1]
    def sitting(k, haze):
        y = hy + (end + 14 - hy) * k; w = side(hy + (end - hy) * k); keep = img.copy()
        for j, s in enumerate((-1, 1)): a = vx + s * (w + 15 * k); box(img, a - 12 * k, y - 46 * k, a + 12 * k, y + 16 * k, 'a88c68'); box(img, a - 9.6 * k, y - 43 * k, a + 9.6 * k, y + 14 * k, '6c9ca0'); guests(img, a, a, y + 6 * k, 1.9 * k ** .95, int(997 * k) + j, 1)
        ch = np.abs(img - keep).sum(-1) > 0; img[ch] = img[ch] * (1 - haze) + C('ecdcd8') * haze
    for k in row if people else (): sitting(k, clamp(1 - k * 2.6) * .6)
    m = (YY > hy) & (YY < end) & (np.abs(XX - vx) < side(YY)); q = clamp((YY - hy) / (end - hy))[..., None]; img[m] = (C('fcf0e4') * (1 - q) + C('c8bcc4') * q)[m]; m = (YY > hy) & (YY < end) & (np.abs(np.abs(XX - vx) - side(YY)) < 1.2); img[m] = C('d8b87c')
    m = (YY >= end) & (YY < Y0 - 3 + 2 * np.sin(XX / 9)) & (np.abs(XX - vx) < side(end) + 1); f = .5 + .5 * np.sin(XX / 8 + .9 * np.sin(XX / 29)); img[m] = (C('948ca8') * (1 - f)[..., None] + C('b8acb8') * f[..., None])[m]; m = (np.abs(YY - end - 9 - 4 * np.abs(np.sin((XX - vx) / 22))) < 1.4) & (np.abs(XX - vx) < side(end)); img[m] = C('c8a868'); m = (np.abs(YY - end) < 1.6) & (np.abs(XX - vx) < side(end) + 2); img[m] = C('ece4e4')
    for i, k in enumerate(row):
        y = hy + (end - 4 - hy) * k; w = side(y)
        for a in (vx - w * .72, vx + w * .72): img[np.hypot((XX - a) / (15 * k), (YY - y) / (4.4 * k)) < 1] = C('f8f4f0'); img[np.hypot((XX - a) / (10 * k), (YY - y) / (2.6 * k)) < 1] = C('c8b070')
        i % 4 == 1 and candle_(img, vx, y, 1.7 * k)
    glow(img, vx, hy, 120, 'fff4dc', .30); return finish(img, 'longtable', .8, .38) if save else img


def far_tablehead(name='tablehead', out='night'):
    """Across the picture runs the table. Behind it stands her chair, and behind that a window as round as she is."""
    img = np.zeros((H, W, 3)); hall_(img); box(img, 0, 150, W, Y0, '6c5c78')
    for x in (30, 178, 542, 690): curtain(img, x, 22, 27, 200, '6c5c94', 'a498c8', '443868'); box(img, x - 24, 128, x + 24, 133, 'e0b858')
    r = 88; d = np.hypot(XX - 360, YY - 112); m = d < r + 10; img[m] = C('ecdcb8'); m = d < r + 3; img[m] = C('a88c68'); view = ramp(YY / 200, [(0, '1c2858'), (.5, '4c5c98'), (1, 'a08cb0')]); st = view.copy(); stars(st, 90, 190, 5); m = d < r; img[m] = st[m]; q = m & (((np.abs(XX - 360) < 1.8)) | (np.abs(YY - 112) < 1.8) | (np.abs(d - r * .5) < 1.6)); img[q] = C('dcc8a4')
    for x in (104, 616): box(img, x - 40, 46, x + 40, 144, 'ecdcb8'); m = (np.abs(XX - x) < 34) & (YY > 52) & (YY < 138); img[m] = st[m]; box(img, x - 1.4, 52, x + 1.4, 138, 'dcc8a4'); box(img, x - 34, 94, x + 34, 96.6, 'dcc8a4')
    m = (np.abs(XX - 360) < 32) & (YY > 118 + 20 * (np.abs(XX - 360) / 32) ** 2.4) & (YY < 200); img[m] = C('d8b060'); m = (np.abs(XX - 360) < 26) & (YY > 126 + 18 * (np.abs(XX - 360) / 26) ** 2.4) & (YY < 200); img[m] = C('74a8a4')                                        # her chair, padded like herself
    guests(img, 24, 262, 194, 1.25, 30, 6); guests(img, 458, 696, 194, 1.25, 50, 6)
    m = YY > 190; img[m] = C('dcd4d4'); m = (YY > 196) & (YY < Y0 + 10); f = .5 + .5 * np.sin(XX / 11 + .8 * np.sin(XX / 37)); img[m] = (C('a8a0b4') * (1 - f)[..., None] + C('ccc4cc') * f[..., None])[m]; m = np.abs(YY - 204 - 5 * np.abs(np.sin(XX / 30))) < 1.6; img[m] = C('d8b060')
    for i in range(13): x = 24 + 56 * i; img[np.hypot((XX - x) / 15, (YY - 191) / 3.6) < 1] = C('f8f4f0'); img[np.hypot((XX - x) / 9, (YY - 190) / 2) < 1] = C('c8b880')
    [candle_(img, x, 190, 1.2) for x in (80, 248, 472, 640)]; [glow(img, x, 168, 50, 'ffd890', .22) for x in (80, 248, 472, 640)]; finish(img, name, .8, .30)


# ---------------------------------------------------------------- what stands there

def lounger(seed):
    """Folded, for eleven years."""
    def paint(c):
        for x in (-12, -4, 4, 12): c.tube([(x - 3, 0, 5), (x + 2, 44, -3)], [1.6], 'maple'); c.tube([(x + 3, 0, -3), (x + 3, 40, -3)], [1.6], 'maple'); c.hull((x, 26, 1), slab(1, 12, 6, .4), ('cover', 'lacquer')[(x // 4 + seed) % 2])
    return 44, 50, 26, 9, paint, None


def chess(seed):
    """A game that nobody has finished."""
    def paint(c):
        c.tube([(0, 0, 0), (0, 22, 0)], [2.4], 'gold'); c.hull((0, 1.4, 0), drum(1.4, 9, 16), 'ink'); c.hull((0, 23.4, 0), slab(17, 1.6, 13, .5), 'maple'); [c.hull((-12 + 6 * i, 25.4, -9 + 6 * j), slab(3, .4, 3), ('lacquer', 'ink')[(i + j) % 2]) for i in range(5) for j in range(4)]
        for x, z, h, m in ((-12, -8, 7, 'lacquer'), (-10, 6, 9, 'lacquer'), (-3, 0, 6, 'lacquer'), (6, 4, 10, 'lacquer'), (12, -3, 8, 'ink')): c.tube([(x, 26, z), (x, 26 + h, z)], [2.2, 1.3], m); c.blob((x, 27 + h, z), 2., m)
        c.tube([(4, 27, 9), (10, 27.6, 9)], [1.8], 'ink')
    return 46, 42, 20, 14, paint, None


def funnel(seed):
    """It listens to the wind, and it is polished every morning."""
    def paint(c): c.hull((0, 3, 0), drum(3, 11, 20), 'gold'); c.tube([(0, 4, 0), (0, 34, 0), (2, 46, 0), (14, 50, 0)], [8, 8, 9.4, 13], 'lacquer'); c.blob((22, 51, 1), (6, 12, 11.6), 'cover'); [c.tube([(8.4 * np.cos(a), 22, 8.4 * np.sin(a)) for a in np.linspace(0, 6.3, 21)], [1.2], 'pencil')]
    return 60, 66, 24, 8, paint, None


def coil(seed):
    def paint(c): c.hull((0, 2, 0), drum(2, 8, 14), 'ink'); [c.tube([(13 * np.cos(a), 2 + 3.4 * i, 13 * np.sin(a)) for a in np.linspace(0, 6.3, 25)], [2], 'line') for i in range(3)]; c.hull((24, 8, -2), drum(8, 5, 16), 'gold'); c.hull((24, 17, -2), drum(1.6, 7.4, 16), 'gold')
    return 64, 24, 20, 14, paint, None


def lectern(seed):
    def paint(c): c.hull((0, 2, 0), slab(13, 2, 9, .6), 'maple'); c.hull((0, 20, 0), slab(6, 17, 5, 1), 'maple'); c.hull((0, 40, 0), slab(15, 2, 11, .6), 'maple', R=rot('x', 16)); c.hull((0, 43, 1), slab(11, 1.6, 8, .3), 'page', R=rot('x', 16)); c.hull((0, 20, 5.6), slab(3.6, 8, .5, .3), 'gold')
    return 36, 48, 24, 9, paint, None


def globe(seed):
    """There is a red cross on every place that has been spelled wrongly."""
    def paint(c):
        c.hull((0, 2, 0), drum(2, 11, 18), 'maple'); c.tube([(0, 3, 0), (0, 14, 0)], [2], 'gold'); c.blob((0, 31, 0), 15.4, 'water'); [c.blob((x, y, z), r, 'board', new=False) for x, y, z, r in ((-6, 36, 10, (6, 5, 4)), (5, 28, 12, (6, 6, 3)), (-8, 24, 9, (4, 3.6, 3)))]; c.tube([(17 * np.cos(a), 31 + 17 * np.sin(a), 0) for a in np.linspace(-1.9, 1.7, 21)], [1.3], 'gold')
        for x, y in ((-5, 37), (6, 27)): [c.tube([(x - 2 * s, y - 2, 15.4), (x + 2 * s, y + 2, 15.4)], [.7], 'pencil') for s in (-1, 1)]
    return 42, 52, 20, 9, paint, None


def benches(seed):
    def paint(c): [(c.hull((0, 14 + 15 * i, 7 - 11 * i), slab(26, 1.4, 5, .4), 'maple'), c.hull((0, 7 + 15 * i, 10 - 11 * i), slab(26, 7, 1, .3), 'maple'), c.hull((-10 + 14 * i, 16 + 15 * i, 7 - 11 * i), slab(5, .4, 3.4), 'page')) for i in range(2, -1, -1)]
    return 60, 54, 20, 12, paint, None


def cupboard(seed):
    """Something small is hopping in there."""
    def paint(c): c.hull((0, 32, 0), slab(17, 30, 10, 1), 'plaid'); c.hull((0, 63, 0), slab(19, 2, 12, .8), 'trunk'); [c.hull((8.4 * s, 32, 10.4), slab(7, 26, .7, .4), 'cushion') for s in (-1, 1)]; [c.blob((2.6 * s, 32, 12), 1.5, 'gold') for s in (-1, 1)]; [c.blob((14 * s, 2, 6), 3, 'trunk') for s in (-1, 1)]; c.hull((-4, 69, 0), slab(9, 4, 7, 1), 'creamp')
    return 44, 78, 24, 8, paint, None


def stool(seed):
    """A small table with a pot of tea that nobody has asked for yet."""
    def paint(c): c.hull((0, 22, 0), drum(1.4, 13, 20), 'trunk'); [c.tube([(4 * np.cos(a), 21, 4 * np.sin(a)), (10 * np.cos(a), 0, 10 * np.sin(a))], [1.5], 'trunk') for a in (0, 2.1, 4.2)]; c.blob((-3, 29, 0), (6.4, 5.6, 6.4), 'china'); c.tube([(-8, 28, 0), (-13, 31, 0), (-14, 34, 0)], [1.8, 1.2], 'china'); c.blob((-3, 34.6, 0), 1.6, 'gold'); c.hull((8, 25.6, 3), drum(2.4, 2.2, 12, 3.2), 'china')
    return 36, 40, 22, 10, paint, None


def boots(seed):
    def paint(c): [(c.tube([(x, 22, 0), (x, 4, 0)], [4.6, 4], m), c.blob((x + 3.4, 3.4, 0), (7, 3.4, 4), m), c.tube([(x + 4.6 * np.cos(a), 21, 4.6 * np.sin(a)) for a in np.linspace(0, 6.3, 13)], [1.2], 'fleece')) for x, m in ((-12, 'plaid'), (0, 'plaid'), (15, 'trunk'))]; c.tube([(26, 0, 0), (26, 34, 0), (30, 38, 0), (33, 34, 0)], [1.2], 'trunk'); c.tube([(26, 6, 0), (26, 28, 0)], [2.4, 3.6], 'grape')
    return 60, 42, 20, 9, paint, None


def velvet(seed):
    """Whoever comes in is led, and nobody notices."""
    def paint(c):
        for x in (-24, 0, 24): c.hull((x, 1.6, 0), drum(1.6, 6.4, 18), 'gold'); c.tube([(x, 2, 0), (x, 26, 0)], [1.5], 'gold'); c.blob((x, 28, 0), 3, 'gold')
        for x in (-24, 0): c.tube([(x + 24 * t, 24 - 9 * np.sin(np.pi * t), 0) for t in np.linspace(0, 1, 13)], [2.2], 'grape')
    return 66, 34, 18, 10, paint, None


def candelabra(seed):
    def paint(c):
        c.hull((0, 2, 0), drum(2, 8, 18, 5), 'gold'); c.tube([(0, 3, 0), (0, 48, 0)], [1.9], 'gold'); [c.blob((0, y, 0), 3, 'gold') for y in (14, 34)]
        for s in (-1, 1): c.tube(bezier([(0, 36, 0), (7 * s, 32, 0), (14 * s, 36, 0), (14 * s, 46, 0)], 9), [1.4], 'gold')
        for x, y in ((-14, 47), (0, 50), (14, 47)): c.hull((x, y, 0), drum(1, 4, 12), 'gold'); c.tube([(x, y, 0), (x, y + 13, 0)], [2], 'page'); c.tube([(x, y + 14, 0), (x, y + 19, 0)], [1.9, .6], 'spark')
    return 42, 76, 20, 8, paint, (110, 80, 40)


def wishes(seed):
    """The wishing book for guests. Everybody has written the same."""
    def paint(c): c.tube([(0, 0, 0), (0, 30, 0)], [2], 'gold'); c.hull((0, 1.6, 0), drum(1.6, 9, 18), 'gold'); c.hull((0, 33, 0), slab(15, 1.2, 10, .3), 'grape', R=rot('x', 24)); [c.hull((7 * s, 35.4, 0), slab(6.8, 1, 8.8, .3), 'page', R=rot('x', 24) @ rot('z', -6 * s)) for s in (-1, 1)]; c.tube([(12, 37, 4), (17, 50, -2)], [.8, 1.8], 'swan')
    return 40, 52, 20, 10, paint, None


def chair(seed):
    """All of them are turned towards the table."""
    def paint(c): c.hull((0, 18, 0), slab(10, 2, 9, 1), 'cushion'); [c.tube([(x, 0, z), (x, 17, z)], [1.5], 'gold') for x in (-8, 8) for z in (-7, 7)]; c.hull((0, 38, -8), slab(9, 17, 1.6, 3), 'cushion'); c.tube([(-10, 18, -8), (-10, 50, -8), (0, 58, -8), (10, 50, -8), (10, 18, -8)], [1.6], 'gold')
    return 32, 64, 26, 9, paint, None


def tureen(seed):
    """The same soup for everybody, and in it one bay leaf."""
    def paint(c):
        c.hull((0, 20, 0), slab(20, 1.4, 11, .5), 'silver'); c.hull((0, 7, 0), slab(18, 1, 10, .4), 'silver'); [c.tube([(17 * s, 5, z), (17 * s, 20, z)], [1.2], 'silver') for s in (-1, 1) for z in (-8, 8)]; [c.hull((17 * s, 3, z), coin(1, 3), 'ink') for s in (-1, 1) for z in (-8, 9)]
        c.blob((0, 29, 0), (14, 8, 10), 'china'); c.hull((0, 34, 0), drum(1, 13, 22), 'gold'); c.blob((0, 35, 0), (12, 5, 9), 'china'); c.blob((0, 41, 0), 2.2, 'gold'); [c.tube([(13 * s, 31, 0), (18 * s, 30, 0), (14 * s, 26, 0)], [1.4], 'gold') for s in (-1, 1)]
    return 50, 46, 18, 10, paint, None


low.PLACES |= {
    'emptydeck': ('b0c8dc', 'c0d4e0', '2c3c5c', 'bccad8', [(funnel, 40, .92, 1), (lounger, 152, .50, 1), (chess, 560, .52, 1), (coil, 236, .34, 1), (lounger, 690, .92, 2)]),
    'lecture': ('c0a084', 'b49880', '30242c', 'c4a890', [(benches, 24, .96, 1), (globe, 146, .52, 1), (lectern, 580, .54, 1), (benches, 704, .98, 2)]),
    'bow': ('c8b0c0', 'e0bcb8', '342c50', 'c8b4c0', [(coil, 50, .90, 1), (funnel, 694, .72, 1), (coil, 566, .42, 2)]),
    'corridor': ('4c5480', '5c6490', '12142c', '8088a8', [(cupboard, 28, .90, 1), (boots, 220, .40, 1), (stool, 566, .48, 1), (boots, 690, .90, 2)]),
    'concord': ('b8a4a4', 'b0a0a8', '2c2440', 'c4b4b8', [(candelabra, 44, .92, 1), (velvet, 176, .44, 1), (wishes, 566, .54, 1), (velvet, 690, .84, 2)]),
    'longtable': ('b4a4b4', 'c4b8c4', '302844', 'c4b8c4', [(chair, 30, .96, 1), (tureen, 124, .56, 1), (chair, 610, .60, 2), (candelabra, 696, .92, 2)]),
    'tablehead': ('8c80a4', '9c90ac', '241e3c', 'aca0b4', [(chair, 34, .98, 1), (candelabra, 128, .56, 1), (candelabra, 600, .56, 2), (chair, 692, .98, 2)]),
}


# ---------------------------------------------------------------- floors

def boards_(g, cols, dark, size=17, seam=150):
    pick, u, v = g['pick'], g['u'], g['v']; a = u / size; col = np.floor(a); t = np.random.default_rng(3).random(300)[col.astype(int) % 300]; img = pick(.30 + .26 * t + .20 * (g['fine'] - .5) + .24 * g['pool'], *cols); e = np.minimum(a - col, 1 - a + col) * size / g['d']; img[(e < .8)] = C(dark); img[((v + 90 * t) % seam < 1.4)] = C(dark); return img


def floor_deck(g):
    """Boards, scrubbed white, and on them the field of a game that needs two."""
    img = boards_(g, ('9c8c88', 'b8a898', 'd0c0a8', 'e4d8c0', 'f8f0dc'), '7c7078'); u, v = g['u'], g['v']; k = g['d']
    for x in (-60, 60): m = (np.abs(u - x) < 1.6) & (v > 70) & (v < 330); img[m] = C('c05868')
    for y in (70, 130, 210, 330): m = (np.abs(v - y) < 2.6) & (np.abs(u) < 61); img[m] = C('c05868')
    return img


def floor_lecture(g): return boards_(g, ('5c3c38', '785044', '946850', 'b08864', 'd0a880'), '3c2430', 22)
def floor_bow(g): return boards_(g, ('847488', 'a08c94', 'c0a8a0', 'dcc4b0', 'f4e0c8'), '685c78')


def floor_corridor(g):
    """Old boards, of which every second one creaks, and a runner in turquoise."""
    img = boards_(g, ('2c2c50', '3c3c60', '504c6c', '6c6480', '90849c'), '181c3c', 15); u, v = g['u'], g['v']; w = np.abs(v - 175); m = w < 78; img[m] = g['pick'](.34 + .3 * g['fine'] + .3 * g['pool'], '1c4454', '285c64', '3c7c7c', '60a098')[m]; q = (np.abs(w - 66) < 3); img[q] = C('b8a47c'); d = m & (w < 56) & ((np.abs(u % 44 - 22) + w * .4) % 22 < 2.4); img[d] = C('64a498'); return img


def floor_carpet(g):
    """So soft that one hears nobody, not even oneself."""
    pick, u, v = g['pick'], g['u'], g['v']; img = pick(.36 + .26 * (g['fine'] - .5) + .30 * g['pool'], '4c3c68', '64507c', '7c6894', '9884ac', 'b8a4c4'); a, b = (u / 40) % 1 - .5, (v / 40) % 1 - .5; m = np.abs(np.abs(a) + np.abs(b) - .40) < .035; img[m] = C('b8a0a4'); m = np.abs(a) + np.abs(b) < .10; img[m] = C('d8b888'); m = np.abs(v - 60) < 4; img[m] = C('d8b888'); return img


def floor_hall(g):
    """Polished stone in two pale tones, in which the candles stand once more."""
    pick, u, v = g['pick'], g['u'], g['v']; a, b = np.floor(u / 34 + v / 34), np.floor(u / 34 - v / 34); q = (a + b) % 2 == 0; img = pick(np.where(q, .62, .30) + .10 * (g['fine'] - .5) + .24 * g['pool'], '584c70', '746888', '9488a0', 'b8acb8', 'd8d0d4'); e = np.minimum(np.abs((u + v) / 34 % 1 - .5), np.abs((u - v) / 34 % 1 - .5)); img[e > .485] = C('50446c')
    for x in (-130, 0, 130): m = np.exp(-(((u - x) / 12) ** 2 + ((v - 90) / 60) ** 2)); img = img + (m * .16)[..., None] * C('ffe0a0')
    return img


low.FLOORS |= dict(emptydeck=floor_deck, lecture=floor_lecture, bow=floor_bow, corridor=floor_corridor, concord=floor_carpet, longtable=floor_hall, tablehead=floor_hall)


def front_rail(s, r, a, b):                                                                                    # the rail on this side of the deck
    for x in (-4, 74, 152, 568, 646, 724): s.post(x, 5, 104, 200, [(0, a), (.6, b), (1, 'ccd8e4')])
    for y0 in (108, 150): s.put((np.abs(s.yy - y0) < 4) & (np.abs(s.xx - 360) > 200), ramp(clamp((s.yy - y0) / 10 + .5), [(0, b), (1, a)]))


low.FRONTS |= dict(emptydeck=front_rail, bow=front_rail) | {p: house.front_room for p in ('lecture', 'corridor', 'concord', 'longtable', 'tablehead')}
low.NEAR |= dict(emptydeck=('34486c', '7c94b0'), lecture=('30202c', '6c4840'), bow=('342c50', '7c6c90'), corridor=('10122c', '2c3458'), concord=('2c2440', '64547c'), longtable=('2c2444', '645880'), tablehead=('201c38', '4c4468'))
low.RAYS |= dict(emptydeck=('f4fcff', 20, -30, 40, 9), lecture=('fff0c8', 90, 10, 60, 14), bow=('ffe8b0', 130, 60, 170, 9), corridor=('ffd898', 110, 20, 40, 12), concord=('ffe8c0', 40, -20, 60, 12), longtable=('fff4e0', 90, -20, 50, 14), tablehead=('b8c8f8', 90, -30, 40, 12))
SHADE = dict(emptydeck='a89c98', lecture='6c4c44', bow='a4909c', corridor='34345c', concord='64547c', longtable='7c7090', tablehead='645c80')
ALL = tuple(SHADE)


def ground(place): keep = low.PLACES[place]; low.PLACES[place] = (*keep[:2], SHADE[place], *keep[3:]); low.ground(place); low.PLACES[place] = keep


if __name__ == '__main__':
    a = sys.argv[1:]
    for p in [x for x in a if x in ALL] or ALL:
        for t in [x for x in a if x not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']:
            if t == 'far': globals()['far_' + p]()
            elif t == 'ground': ground(p)
            else: getattr(low, t)(p)
