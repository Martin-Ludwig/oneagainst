"""Paints the places of the fiftieth act: python3 art/scene_minute.py [place] [layer]

millworks     the inside of a mill at night: cogs as large as doors, a moon in the window, flour in the air
backmeadow    a green meadow from behind: hills of boards, a sun on a rope, and in the gap the bright front
goodevening   the same boards in the evening, stars on threads, and a narrow door that stands open towards the mill"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *
from scene_crank import seg_

low.SCRIPT = 'scene_minute.py'
low.SEA = low.SEA | {'mwoo': (R('3c2420', '6c4834', 'a0744c', 'd4a870'), .05, .08), 'msac': (R('8c7458', 'c8b088', 'ecdcb4', 'fff8e0'), .0, .08), 'mflo': (R('a89ca8', 'dcd4d4', 'f8f4ec', 'ffffff'), .0, .04), 'miro': (R('282838', '484c64', '7c84a0', 'b8c0d8'), .5, .05), 'mbra': (R('4c2c0c', '94601c', 'd8a038', 'fcd878'), 1.2, .03), 'mlat': (R('5c3c28', '946840', 'c89858', 'f0cc8c'), .05, .07), 'mgre': (R('2c5838', '4c8c48', '80b868', 'c0e090'), .05, .05), 'mrop': (R('6c5030', 'a07c48', 'd4b074', 'f4dca4'), .05, .06), 'mwat': (R('2c64a0', '4494c8', '78c8e4', 'd4f8fc'), .5, .0), 'msun': (R('c07820', 'f0b040', 'f8dc70', 'fff4b8'), .2, .03)}
INK = '1c1420'


def wheel(img, x, y, r, n, c='6c4a34', lit='9c7048', a=0., spokes=6, k=1.):
    """A cog made of wood."""
    d = np.hypot(XX - x, YY - y); t = np.arctan2(YY - y, XX - x) + a; te = r + r * .13 * clamp(2.4 * np.cos(n * t) + .5); body = (d < te) & (d > r * .74) | (d < r * .24)
    arms = np.zeros_like(body)
    for i in range(spokes // 2): b = np.pi * i / (spokes // 2) + a; arms |= (np.abs((XX - x) * np.sin(b) - (YY - y) * np.cos(b)) < r * .085) & (d < r * .8)
    m = body | arms; edge = np.zeros_like(m)
    for u, v in ((2, 0), (-2, 0), (0, 2), (0, -2)): edge |= np.roll(m, (v, u), (0, 1))
    img[edge & ~m] = C(INK) * .8; sh = clamp(.5 - ((XX - x) * .5 + (YY - y) * .8) / (1.9 * r)); img[m] = (ramp(sh, [(0, c), (1, lit)]) * k)[m]; img[(np.abs(d - r * .87) < 1.) & m] = C(INK); img[(d < r * .1)] = C(INK)
    for i in range(spokes): b = np.pi * 2 * i / spokes + a; img[el(x + r * .87 * np.cos(b), y + r * .87 * np.sin(b), 1.8, 1.8)] = C('e0b060') * k


def beam(img, x0, y0, x1, y1, w=8, c='5c3c2c', d='8c6040'):
    q, *_ = seg_(x0, y0, x1, y1); img[q < w + 1.6] = C(INK); img[q < w] = C(c); img[seg_(x0 - w * .4, y0 - w * .5, x1 - w * .4, y1 - w * .5)[0] < w * .22] = C(d)


def far_millworks():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 50); img[:] = ramp(clamp(YY / 230 + .3 * (n - .5)), [(0, '241a2c'), (.6, '3a2a34'), (1, '54403c')])
    for y in range(8, 210, 22): img[(np.abs(YY - y) < .8)] *= .72
    for i, x in enumerate(range(0, W, 46)): img[(np.abs(XX - x - 20 * ((YY // 22) % 2)) < .8)] *= .8
    # window with the moon, and its light through the flour
    m = el(196, 62, 34, 40); img[el(196, 62, 39, 45)] = C(INK); img[el(196, 62, 37, 43)] = C('8c6040'); img[m] = ramp(clamp((YY - 22) / 80), [(0, '243058'), (1, '5c6c9c')])[m]; img[el(206, 50, 12, 12) & m] = C('fcf4d0'); [img.__setitem__(el(x, y, 1, 1), C('e8ecfc')) for x, y in ((176, 46), (186, 78), (220, 84), (172, 66))]; box(img, 194, 20, 198, 104, '5c3c2c'); box(img, 160, 60, 232, 63.6, '5c3c2c')
    q = (XX > 170 + (YY - 100) * .5) & (XX < 226 + (YY - 100) * 1.3) & (YY > 100) & (YY < 200); img[q] = img[q] * .86 + C('c8c4d8') * .14
    beam(img, 0, 12, W, 12, 7); beam(img, 296, 12, 296, 200, 6); beam(img, 640, 12, 640, 200, 7)
    wheel(img, 420, 96, 78, 18, '6c4a34', 'b08050', .1, 8); wheel(img, 546, 56, 42, 11, '74543c', 'bc8c58', .3); wheel(img, 566, 146, 34, 9, '5c4030', 'a07448', .1); wheel(img, 84, 66, 50, 12, '584034', '90684c', .2, 6, .9); beam(img, 420, 100, 420, 200, 7, '6c4a34', 'a87c50')
    # the shaft, a chute, shelves with loaves and sacks
    beam(img, 640, 60, W, 60, 8, '6c4a34', 'a87c50'); wheel(img, 714, 104, 50, 12, '6c4a34', 'a87850', .2)
    box(img, 226, 152, 290, 156, INK); box(img, 226, 152, 290, 154.6, '9c7048'); [(img.__setitem__(el(x, 146, 10, 7.4), C(INK)), img.__setitem__(el(x, 146, 8.6, 6.2) , C('d09850')), img.__setitem__(el(x - 1, 144, 5.6, 2.6), C('f0c888'))) for x in (240, 259, 277)]
    for x, y, r in ((22, 186, 20), (58, 190, 17), (140, 190, 18), (324, 188, 17), (612, 190, 17), (748, 186, 20)): img[el(x, y, r + 1.6, r * 1.2 + 1.6)] = C(INK); m = el(x, y, r, r * 1.2); img[m] = ramp(clamp((XX - x + r) / (2 * r)), [(0, 'e8d8b0'), (1, 'a08864')])[m]; box(img, x - 5, y - r * 1.2 - 5, x + 5, y - r * 1.2 + 1, INK); box(img, x - 3.6, y - r * 1.2 - 4, x + 3.6, y - r * 1.2, 'dccca4')
    # flour lies on everything
    for x, w in ((270, 22), (120, 40), (470, 60), (660, 30)): img[el(x, 202, w, 6)] = C('f0e8dc')
    glow(img, 400, 170, 230, 'e8c890', .15); r = np.random.default_rng(7); [img.__setitem__(el(x, y, s, s), img[el(x, y, s, s)] * .5 + C('f0e8d8') * .5) for x, y, s in zip(r.uniform(0, W, 90), r.uniform(20, 190, 90), r.uniform(.8, 1.7, 90))]
    box(img, 0, 200, W, 216, '5c4438'); box(img, 0, 200, W, 201.4, 'c8a078'); finish(img, 'millworks', .45, .10)


def flat(img, shape, base, back, lat, seed=1):
    """A piece of scenery from behind: canvas on a frame. shape: mask of the board."""
    e = np.zeros_like(shape)
    for u, v in ((2, 0), (-2, 0), (0, 2), (0, -2)): e |= np.roll(shape, (v, u), (0, 1))
    n = noise(H, W, 40, 3, seed); img[e & ~shape] = C(INK); img[shape] = ramp(clamp(.35 + .5 * n), [(0, back[0]), (1, back[1])])[shape]
    inner = shape.copy()
    for u, v in ((5, 0), (-5, 0), (0, 5), (0, -5)): inner &= np.roll(shape, (v, u), (0, 1))
    img[shape & ~inner] = C(lat)
    return inner


def boards(img, evening=False):
    """The hills of a meadow as somebody builds them. In the gap between them lies the front."""
    dim = .78 if evening else 1.
    back, lat = ('a8804c', 'cca064') if not evening else ('6c5464', '94747c'), 'e0b878' if not evening else 'b8948c'
    for cx, r, h, s, edge in ((40, 210, 124, 1, 1), (690, 190, 138, 2, 1), (236, 96, 74, 3, 1), (520, 90, 66, 4, 1)):
        m = ((XX - cx) / r) ** 2 + ((YY - 200) / h) ** 2 < 1; m &= YY < 200; g = (((XX - cx) / (r + 5)) ** 2 + ((YY - 200) / (h + 5)) ** 2 < 1) & (YY < 200); img[(((XX - cx) / (r + 7)) ** 2 + ((YY - 200) / (h + 7)) ** 2 < 1) & (YY < 200)] = C(INK); img[g] = C('80b868') * dim            # paint has run over the edge from the front
        inner = flat(img, m, 0, back, lat, s)
        for x in np.arange(cx - r + 30, cx + r - 10, 62): q = (np.abs(XX - x) < 4) & inner; img[(np.abs(XX - x) < 5.2) & inner] = C(INK); img[q] = C(lat)
        for t in (.36, .72): q = np.abs(YY - (200 - h * t)) ; img[(q < 5) & inner] = C(INK); img[(q < 3.8) & inner] = C(lat); [img.__setitem__(el(x, 200 - h * t, 1.3, 1.3), C(INK)) for x in np.arange(cx - r + 30, cx + r - 10, 62) if inner[int((200 - h * t) * H / 216) if H != 216 else int(200 - h * t), int(np.clip(x * img.shape[1] / W, 0, img.shape[1] - 1))]]
        beam(img, cx - 30, 200 - h * .7, cx + 24, 200, 3.4, 'a87c4c' if not evening else '80606c', lat)


def far_backmeadow():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 51); img[:] = ramp(clamp(YY / 200 + .1 * (n - .5)), [(0, '3c3444'), (1, '6c5c5c')])
    for y in (10, 30): beam(img, 0, y, W, y, 3.4, '6c5040', 'a88058')
    # the front, small and bright: sky, a hill, a path and an audience of flowers
    m = quad(282, 44, 478, 200); box(img, 276, 38, 484, 202, INK); img[m] = ramp(clamp((YY - 44) / 110), [(0, '6cb8ec'), (1, 'd8f4fc')])[m]
    for x, y, r in ((330, 74, 14), (346, 70, 17), (364, 76, 12), (430, 92, 10), (442, 89, 12)): img[el(x, y, r, r * .7) & m] = C('ffffff')
    for cx, r, h, c in ((320, 120, 56, 'a0d878'), (440, 110, 46, '88c860')): img[(((XX - cx) / r) ** 2 + ((YY - 200) / h) ** 2 < 1) & m] = C(c)
    img[(np.abs(XX - 380 + 20 * np.sin(YY / 14)) < (YY - 150) * .34) & (YY > 156) & m] = C('f4dca0'); r = np.random.default_rng(3); [img.__setitem__(el(x, y, 2, 2) & m, C(c)) for x, y, c in zip(r.uniform(286, 474, 26), r.uniform(166, 196, 26), ['ffffff', 'fce070', 'f4a8d0'] * 9)]; glow(img, 380, 130, 130, 'fff0c0', .22)
    boards(img)
    # the sun from behind: a disc with a cross of slats, on a rope over a pulley
    beam(img, 566, 30, 566, 44, 1.2, 'd4b074', 'f4dca4'); img[el(566, 74, 31, 31)] = C(INK); img[el(566, 74, 29, 29)] = C('f0d070'); img[el(566, 74, 24, 24)] = C('b08850')
    for a in np.linspace(0, 6.283, 13)[:-1]: q = seg_(566 + 31 * np.cos(a), 74 + 31 * np.sin(a), 566 + 41 * np.cos(a), 74 + 41 * np.sin(a))[0]; img[q < 3.4] = C(INK); img[q < 2.2] = C('f0d070')
    [(img.__setitem__(seg_(*s)[0] < 3.6, C(INK)), img.__setitem__(seg_(*s)[0] < 2.6, C('dcb478'))) for s in ((546, 54, 586, 94), (586, 54, 546, 94))]; img[el(566, 30, 7, 7)] = C(INK); img[el(566, 30, 5, 5)] = C('a8b0c8'); q = seg_(571, 30, 650, 190)[0]; img[q < 2] = C(INK); img[q < 1.1] = C('f4dca4')
    # clouds that hang there as boards, ropes with sandbags
    for x, y in ((130, 40), (690, 34)): beam(img, x - 20, 10, x - 20, y - 6, .7, 'd4b074', 'f4dca4'); beam(img, x + 20, 10, x + 20, y - 6, .7, 'd4b074', 'f4dca4'); [img.__setitem__(el(x + d, y + e, r + 2, r * .8 + 2), C(INK)) for d, e, r in ((-22, 4, 13), (0, 0, 18), (22, 4, 14))]; [img.__setitem__(el(x + d, y + e, r, r * .8), C('c8a878')) for d, e, r in ((-22, 4, 13), (0, 0, 18), (22, 4, 14))]; box(img, x - 32, y + 3, x + 32, y + 6, 'f0d0a0')
    for x, y in ((250, 78), (500, 96)): beam(img, x, 10, x, y, .7, 'd4b074', 'f4dca4'); img[el(x, y + 11, 9.4, 13)] = C(INK); img[el(x, y + 11, 8, 11.4)] = C('b89468')
    box(img, 0, 199, W, 216, '7c5c40'); box(img, 0, 199, W, 200.6, 'e8c088'); finish(img, 'backmeadow', .45, .10)


def far_goodevening():
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 52); img[:] = ramp(clamp(YY / 200 + .1 * (n - .5)), [(0, '20204c'), (.55, '54407c'), (1, 'b06c84')]); beam(img, 0, 8, W, 8, 3.4, '4c3850', '7c6078')
    # stars on threads, and a moon with a slat behind it
    r = np.random.default_rng(12)
    for i, x in enumerate(np.linspace(24, 744, 19)): y = r.uniform(26, 88); box(img, x - .5, 8, x + .5, y, 'a890a8'); s = 5.4 + 2 * (i % 2); q = np.abs(XX - x) ** .6 + np.abs(YY - y) ** .6; img[q < (s + 1.6) ** .6 * 1.06] = C(INK); img[q < s ** .6] = C('fce89c')
    boards(img, True)
    # the door: it stands alone, and behind it is the mill with its lamp
    glow(img, 380, 130, 120, 'ffc060', .40); box(img, 336, 42, 424, 202, INK); box(img, 338, 44, 422, 202, '94644c'); box(img, 346, 52, 414, 200, INK); m = quad(347, 53, 413, 200); img[m] = ramp(clamp((YY - 53) / 140), [(0, 'b0743c'), (1, 'f8d088')])[m]; wheel(img, 398, 92, 26, 10, '8c5830', 'c88848', .1); img[~m & quad(414, 40, 430, 202) & (XX < 422)] = C('94644c'); box(img, 414, 52, 416, 200, INK); box(img, 422, 42, 424, 202, INK)
    img[~quad(336, 42, 424, 202) & quad(424, 60, 440, 130)] = img[~quad(336, 42, 424, 202) & quad(424, 60, 440, 130)]; img[el(366, 188, 13, 14) & m] = C('f0dcb0'); [box(img, 347, y, 413, y + 1.4, '7c4c30') for y in (166,)]
    q = (XX > 298) & (XX < 338) & (YY > 40 + (338 - XX) * .22) & (YY < 200 + (338 - XX) * .10); e = (XX > 296) & (XX < 338) & (YY > 37 + (338 - XX) * .22) & (YY < 202); img[e] = C(INK); img[q & (YY < 200)] = C('3c7464'); [box(img, x, 60, x + 1.2, 196, '285048') for x in (311, 324)]; img[el(304, 128, 3, 3)] = C('e8b848')
    q = (YY > 200 - 4) & (np.abs(XX - 380) < 40 + (YY - 196) * 4); img[q] = C('f8d088')
    box(img, 0, 199, W, 216, '54405c'); box(img, 0, 199, W, 200.6, 'c08ca0'); q = (YY > 199) & (np.abs(XX - 380) < 34 + (YY - 199) * 2.4); img[q] = C('f0c080'); finish(img, 'goodevening', .45, .10)


# ---------------------------------------------------------------- what stands there

def cogprop(seed=1):
    """A spare cog that leans on a sack."""
    def paint(c): c.blob((12, 14, -8), (15, 17, 12), 'msac'); F = rot('z', 8) @ rot('x', 82); c.hull((-6, 19, 4), drum(3, 16, 24), 'mwoo', R=F); [c.hull((-6 + 17.4 * np.cos(a), 19 + 17.4 * np.sin(a), 4), slab(2.4, 2.4, 2.6, .4), 'mwoo') for a in np.linspace(0, 6.283, 11)[:-1]]; c.hull((-6, 19, 7.4), drum(1, 4.4, 18), 'mbra', R=F)
    return 76, 50, 36, 10, paint, None


def sacks(seed=1):
    def paint(c): [(c.blob((x, y + 13, z), (13, 14, 11), 'msac'), c.tube([(x, y + 26, z), (x, y + 32, z)], [4, 5.4], 'msac')) for x, y, z in ((-13, 0, 0), (13, 0, 2), (0, 20, -4))][:3]; c.blob((2, 1, 13), (16, 3, 8), 'mflo')
    return 66, 66, 32, 10, paint, None


def lantern(seed=1):
    def paint(c): c.hull((0, 16, 0), slab(2, 16, 2, .5), 'mwoo'); c.tube([(0, 32, 0), (9, 36, 0), (12, 32, 0)], [1.3], 'miro'); c.hull((12, 24, 0), drum(6, 5, 18, 4), 'msun'); [c.hull((12, y, 0), drum(1.2, 5.8, 18), 'miro') for y in (18, 30.6)]; c.hull((0, 1.6, 0), slab(8, 1.6, 6, .6), 'mwoo')
    return 46, 56, 18, 10, paint, None


def treeback(seed=1):
    """A tree of boards from behind, with its strut."""
    def paint(c):
        for x, y, r in ((0, 52, 15), (-11, 42, 13), (12, 41, 14)): c.hull((x, y, 0), drum(1.6, r, 24), 'mgre', R=rot('x', 90)); c.hull((x, y, 1), drum(1.4, r - 2.4, 24), 'mlat', R=rot('x', 90))
        c.hull((0, 24, 1), slab(3.4, 24, 1.6, .4), 'mlat'); c.tube([(1, 34, 3), (13, 1, 16)], [1.8], 'mlat'); c.tube([(-14, 45, 4), (15, 45, 4)], [1.8], 'mlat'); c.hull((13, 2.6, 15), slab(6, 2.6, 5, 1.4), 'msac')
    return 68, 80, 32, 12, paint, None


def flowers(seed=1):
    """A bush of boards from behind, and a pot of green paint with its brush."""
    def paint(c): [(c.hull((x, y, 0), drum(1.5, r, 20), 'mgre', R=rot('x', 90)), c.hull((x, y, 1), drum(1.3, r - 2, 20), 'mlat', R=rot('x', 90))) for x, y, r in ((-14, 8, 12), (2, 12, 14))]; c.hull((-6, 6, 4), slab(19, 1.8, 1.4, .3), 'mlat'); c.hull((21, 7, 8), drum(7, 7, 20, 7.6), 'miro'); c.hull((21, 14.4, 8), drum(.8, 6.6, 20), 'mgre'); c.tube([(20, 14, 10), (28, 26, 8)], [1.4], 'mwoo')
    return 74, 48, 34, 12, paint, None


def ropes(seed=1):
    """A frame with cleats, ropes and one sandbag."""
    def paint(c): [c.hull((x, 24, 0), slab(2, 24, 2, .4), 'mlat') for x in (-14, 14)]; [c.hull((0, y, 0), slab(18, 2, 2, .4), 'mlat') for y in (30, 46)]; [(c.tube([(x, 46, 3), (x, 31, 4)], [1.1], 'mrop'), c.tube([(x + 3.4 * np.cos(a), 24 + 6.4 * np.sin(a), 4 + .1 * a) for a in np.linspace(0, 12, 30)], [1.1], 'mrop')) for x in (-8, 1)]; c.tube([(9, 46, 3), (9, 20, 5)], [1.1], 'mrop'); c.blob((9, 11, 6), (7, 10, 6), 'msac')
    return 60, 66, 30, 12, paint, None


def barrel(seed=1):
    """A rain barrel, full to the brim."""
    def paint(c): c.hull((0, 9, 0), drum(9, 14, 26, 17), 'mwoo'); c.hull((0, 26, 0), drum(9, 17, 26, 14), 'mwoo', new=False); [c.hull((0, y, 0), drum(1.4, r, 26), 'miro') for y, r in ((5, 15.4), (18, 17.6), (31, 15.6))]; c.hull((0, 35.4, 0), drum(.8, 13, 26), 'mwat')
    return 56, 56, 28, 12, paint, None


low.PLACES |= {'millworks': ('8c7060', 'c8b088', '1c1420', '4c3830', [(sacks, 8, 1.35, 1), (cogprop, 178, .74, 1), (lantern, 606, .80, 2), (cogprop, 716, 1.3, 2)]), 'backmeadow': ('b09068', 'f0d8a8', '241c28', '6c5444', [(treeback, 8, 1.35, 1), (flowers, 178, .72, 1), (ropes, 606, .76, 2), (treeback, 720, 1.2, 2)]), 'goodevening': ('8c6c88', 'f0c8a0', '181430', '4c3858', [(ropes, 8, 1.35, 1), (barrel, 178, .76, 1), (flowers, 606, .74, 2), (treeback, 720, 1.25, 2)])}


def wide(dark, a, b, c, d, dust=None, seam=66):
    """Floor boards that run away from one. dust: what lies on them."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; z = np.maximum(yy - line + 16, 1); u = (xx - g['w'] / 2) / (30 + z * .9); j = np.abs((u * 60 / seam + .5) % 1. - .5); i = np.floor(u * 60 / seam + .5); img = g['pick'](.42 + .10 * np.sin(i * 2.4) + .16 * (g['fine'] - .5) + .16 * (g['mid_'] - .5) + .26 * g['pool'], dark, a, b, c, d); img[j < .018] = C(dark); img[(j > .018) & (j < .03)] = C(d) * .92
        if dust: m = clamp((g['mid_'] - .52) * 5)[..., None] * .55; img[:] = img * (1 - m) + C(dust) * m
        return img
    return paint


low.FLOORS |= dict(millworks=wide('2c1c20', '5c4034', '7c5a44', 'a07858', 'c8a47c', 'e8dcc8'), backmeadow=wide('3c2820', '84603c', 'ac8250', 'd0a468', 'f0cc90'), goodevening=wide('281c38', '543c54', '745470', '98708c', 'd09c9c')); q0 = {'millworks': ('181018', '3c2a28', '84644c'), 'backmeadow': ('241c28', '644c38', 'b08c58'), 'goodevening': ('140f28', '3c2c48', '7c5c78')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(millworks=('d8d8f0', 196, 4, 70, 5), backmeadow=('fff0b8', 380, 4, 80, 5), goodevening=('ffd890', 380, 4, 70, 5))
sp.ALL = ALL = ('millworks', 'backmeadow', 'goodevening'); sp.SHADE = {p: q[0] for p, q in q0.items()}; sp.MORE = {p: {} for p in ALL}; sp.far_millworks, sp.far_backmeadow, sp.far_goodevening = far_millworks, far_backmeadow, far_goodevening


if __name__ == '__main__':
    what = sys.argv[1:]; places = [q for q in what if q in ALL] or ALL; layers = [q for q in what if q not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in places:
        for t in layers: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
