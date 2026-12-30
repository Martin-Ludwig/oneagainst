"""Paints the places of the forty-ninth act: python3 art/scene_sunrise.py [place] [layer]

ovendoor   a black wall of iron at night, ladders and small lamps lead up to the handle
flue       a black pipe that leads up, and very far away a spot of light. _day_far: daylight falls in
hob        a high plain of black iron with the old sun in it. _lights_far: hundreds of lights below, _red_far: it glows, _gold_far: it is on"""
import os, shutil, sys
import numpy as np
import scene_spoon as sp
from scene_spoon import *
from scene_crank import seg_

low.SCRIPT = 'scene_sunrise.py'
low.SEA = low.SEA | {'sirn': (R('14182e', '2c3452', '545f86', '9ca8cc'), .5, .05), 'sbra': (R('4c2c0c', '94601c', 'd8a038', 'fcd878'), 1.2, .03), 'smat': (R('8c6840', 'c89c68', 'ecc894', 'fce8c0'), .05, .05), 'shea': (R('54240c', '9c4c18', 'dc7c2c', 'f8ac58'), .3, .04), 'sglo': (R('f89830', 'ffc454', 'ffe890', 'fffbd8'), .1, .0), 'ssoo': (R('181830', '30304e', '505078', '8c90b4'), .05, .12), 'stea': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .3, .04)}


def ladder(img, x0, y0, x1, y1, w=9, c='a8845c', d='5c4430'):
    """A ladder from below (x0, y0) up to (x1, y1)."""
    n = int(np.hypot(x1 - x0, y1 - y0) / 9)
    for t in np.linspace(.04, .96, n): x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; box(img, x - w, y - 1.4, x + w, y + 1.6, '0c0e1e'); box(img, x - w, y - .8, x + w, y + .8, d)
    for s in (-1, 1): q = seg_(x0 + s * w, y0, x1 + s * w, y1)[0]; img[q < 2.4] = C('0c0e1e'); img[q < 1.3] = C(c)


def light(img, x, y, k=1.): glow(img, x, y, 34 * k, 'ffc060', .42); box(img, x - 3.4 * k, y - 5 * k, x + 3.4 * k, y + 5 * k, '0c0e1e'); box(img, x - 2.2 * k, y - 3.6 * k, x + 2.2 * k, y + 3.6 * k, 'ffe08c')


def far_ovendoor():
    img = np.zeros((H, W, 3)); iron(img, 220, '1c2240', '323a60', 11); glow(img, 380, 210, 330, '6874ac', .30); n = noise(H, W, 60, 4, 41)
    # the door: a frame, three slits, and at the top a handle as wide as a bridge
    for g, c in ((4, '0a0c1c'), (0, '2a3154')): img[quad(212 - g, 34 - g, 560 + g, 230)] = C(c)
    q = quad(212, 34, 560, 230); img[q] = ramp(clamp(.30 + .5 * n + (YY - 34) / 600), [(0, '1c2240'), (1, '444e7c')])[q]; box(img, 212, 34, 560, 36, '7c88b4'); [(box(img, 262, y, 510, y + 7, '0a0c1c'), box(img, 262, y + 7, 510, y + 8.4, '5c689a')) for y in (112, 130, 148)]
    for x in (236, 536): box(img, x - 6, 50, x + 6, 74, '0a0c1c'); box(img, x - 4.6, 51, x + 4.6, 73, '9c7434')
    for g, c in ((2, '0a0c1c'), (0, 'b0843c')): img[quad(222 - g, 54 - g, 550 + g, 64 + g)] = C(c)
    box(img, 224, 55.4, 548, 57.6, 'fce08c')
    # hinges, a guardroom with a window, ladders from ledge to ledge
    for y in (70, 160): box(img, 566, y, 590, y + 26, '0a0c1c'); box(img, 568, y + 2, 588, y + 24, '5c689a'); [img.__setitem__(el(578, y + d, 2.4, 2.4), C('a8b4d8')) for d in (8, 18)]
    home(img, 660, 196, 54, 44, 3, (0, 1), 1., (2, 1), True, .8); box(img, 594, 116, W, 121, '0a0c1c'); box(img, 594, 116, W, 118, '6874a4'); home(img, 700, 116, 40, 30, 1, (0,), .9, (2, 1), False, .8)
    box(img, 0, 128, 206, 133, '0a0c1c'); box(img, 0, 128, 206, 130, '6874a4'); ladder(img, 60, 200, 90, 128); ladder(img, 150, 128, 196, 40); ladder(img, 640, 116, 604, 30, 8); ladder(img, 622, 200, 616, 120, 8)
    for x, y in ((44, 118), (112, 118), (190, 118), (218, 26), (300, 26), (386, 26), (472, 26), (556, 26), (610, 106), (668, 104), (90, 186), (586, 186)): light(img, x, y, .9)
    box(img, 0, 196, W, 216, '1c2038'); box(img, 0, 196, W, 197.6, '5c689a'); finish(img, 'ovendoor', .45, .10)


def far_flue(day=False):
    """From inside: ring behind ring gets smaller, up to a spot of light."""
    img = np.zeros((H, W, 3)); n = noise(H, W, 50, 4, 42); cx, cy = 380, 34; pal = [(0, '8c7058'), (.4, 'c4a47c'), (1, 'fcecc0')] if day else [(0, '16182e'), (.5, '2e3152'), (1, '5c608c')]
    img[:] = C('6c5844' if day else '12142a'); R_ = [430, 330, 248, 182, 130, 90, 60, 38, 23]
    for i, r in enumerate(R_):
        y = cy + 2 + r * .34; e = np.hypot((XX - cx) / r, (YY - y) / (r * .74)); m = e < 1; a = np.arctan2(YY - y, XX - cx); img[m] = (ramp(clamp(.22 + .05 * i + .42 * (n - .3) + .16 * np.sin(a)), pal) * (1.04 - .03 * i))[m]; img[np.abs(e - 1) < 2.2 / r] = C('5c4430' if day else '0a0b1a'); img[(np.abs(e - 1 + 4 / r) < 1.4 / r) & (YY > y)] = C('fff0c8' if day else '6c719c')
        if i < 5: [img.__setitem__(el(cx + r * .985 * np.cos(t), y + r * .72 * np.sin(t), 2.6, 2.4), C('5c4430' if day else '7c82ac')) for t in np.linspace(.25, 2.9, 11)]
    glow(img, cx, cy + 8, 260 if day else 120, 'fff4cc' if day else 'f0d070', .46 if day else .40); img[el(cx, cy + 8, 13, 9)] = C('fffbe4')
    # rungs as a way up, soot in heaps on the last ring
    [box(img, 380 - w, y, 380 + w, y + h, '5c4430' if day else '8c90b4') for y, w, h in ((184, 27, 3.4), (164, 22, 3), (146, 18, 2.6), (130, 15, 2.2), (116, 12, 2), (104, 10, 1.6), (94, 8, 1.4))]
    [img.__setitem__(el(x, 204, r * 1.5, r), C('8c7458' if day else c)) for x, r, c in ((30, 26, '262844'), (96, 20, '323556'), (190, 13, '262844'), (560, 14, '323556'), (640, 22, '262844'), (716, 28, '323556'))]
    if not day: [(img.__setitem__(el(x + d, y, 2.4, 2.8), C('e8ecfc')), img.__setitem__(el(x + d - .6, y, 1.1, 1.4), C('12142a'))) for x, y in ((92, 192), (644, 192), (716, 186)) for d in (-4, 4)]
    box(img, 0, 200, W, 216, '7c6448' if day else '1c1e36'); box(img, 0, 200, W, 201.6, 'fce8b8' if day else '5c608c'); finish(img, 'flue', .45, .10)


def far_hob(kind=''):
    img = np.zeros((H, W, 3)); n = noise(H, W, 60, 4, 43); gold, red = kind == 'gold', kind == 'red'
    img[:] = ramp(clamp(YY / 190 + .16 * (n - .5)), [(0, '7c6078'), (.5, 'e09c70'), (1, 'fce0a0')] if gold else [(0, '1c1a34'), (.6, '3c2c48'), (1, '7c4048')] if red else [(0, '10122a'), (.6, '22264a'), (1, '3c4268')])
    # the kitchen behind: a window with the last of the night, shelves, a kettle like a mountain
    d = 1. if gold else .62 if red else .5; w = quad(96, 18, 236, 116); box(img, 90, 12, 242, 122, '14101e'); img[w] = ramp(clamp((YY - 18) / 98), [(0, '6c8cc8'), (1, 'fce4b0')] if gold else [(0, '1c2450'), (1, '5c5c90')])[w]; [box(img, *q, '3c2c38') for q in ((164, 18, 168, 116), (96, 62, 236, 66))]
    if not gold: [img.__setitem__(el(x, y, 1, 1), C('e8ecfc')) for x, y in ((112, 32), (140, 50), (188, 28), (216, 44), (124, 80), (204, 84))]
    for x, r, c in ((556, 62, '4c5880'),): m = el(x, 184, r, 88) & (YY < 190); img[el(x, 184, r + 2, 90)] = C('14101e'); img[m] = ramp(clamp(.9 - (XX - x + r) / (2 * r) * .9), [(0, '242a4c'), (1, '7c88b0')])[m] * (d + .3); img[np.abs(np.hypot((XX - x) / 44, (YY - 96) / 52) - 1) < .07] = C('14101e'); img[seg_(x - 50, 150, x - 92, 112)[0] < 8] = C('14101e'); img[seg_(x - 50, 150, x - 92, 112)[0] < 6] = C('5c6890') * (d + .3); img[el(x, 94, 8, 7)] = C('9c7434') * (d + .3)
    # far below behind the edge lies the town
    q = quad(0, 160, W, 190); img[q] = ramp(clamp((YY - 160) / 30), [(0, 'fce4a8'), (1, 'c88c5c')] if gold else [(0, '4c2c3c'), (1, '241828')] if red else [(0, '1a1c38'), (1, '0e1022')])[q]
    r = np.random.default_rng(5)
    for x, h, w_ in zip(np.arange(8, W, 24), r.uniform(8, 20, 40), r.uniform(8, 11, 40)): box(img, x - w_, 188 - h, x + w_, 190, 'a86c50' if gold else '1c1428' if red else '181a34'); img[(np.abs(XX - x) < (YY - 188 + h + 8) * 1.3) & (YY < 188 - h) & (YY > 180 - h)] = C('7c4c48' if gold else '140e1c' if red else '10122a')
    many = 130 if kind == 'lights' else 60 if red else 0 if gold else 9
    for x, y, s in zip(r.uniform(4, W - 4, many), r.uniform(164, 187, many), r.uniform(1.2, 2.2, many)): img[el(x, y, s, s * 1.2)] = C('ffd878')
    if kind == 'lights': glow(img, 380, 178, 420, 'ffb850', .34); [glow(img, x, 176, 70, 'ffc860', .26) for x in range(40, 760, 90)]
    # the plate of the old sun
    box(img, 0, 188, W, 216, '3c2c34' if gold else '1e2038'); box(img, 0, 188, W, 189.8, 'fce8b0' if gold else 'c4684c' if red else '6c78a8')
    if gold or red: glow(img, 380, 190, 420 if gold else 260, 'ffd060' if gold else 'e85c24', .42 if gold else .42); box(img, 0, 199, W, 216, '4c3438' if gold else '24182c'); box(img, 0, 199, W, 200.6, 'fcd890' if gold else 'e86c3c')
    for a, b, c in ((186, 24, '0a0b1a'), (182, 22, 'ffd04c' if gold else 'b8401c' if red else '2c3254'), (134, 16, '0a0b1a' if not gold else 'fff0a0'), (130, 15, 'ffe478' if gold else 'e86428' if red else '3a4168'), (74, 9, '0a0b1a' if not gold else 'fffce0'), (70, 8, 'fff4b4' if gold else 'fc9038' if red else '2c3254')): img[el(380, 194, a, b) & (YY < 199)] = C(c)
    if gold:
        for i in range(17): t = np.pi * (i + .5) / 17; u = np.array([np.cos(t), -np.sin(t) * .8]); m = seg_(380 + u[0] * 196, 188 + u[1] * 60, 380 + u[0] * (246 + 20 * (i % 2)), 188 + u[1] * (100 + 16 * (i % 2)))[0] < 3; img[m] = img[m] * .45 + C('fff4b8') * .55
    finish(img, 'hob', .45, .10)


# ---------------------------------------------------------------- what stands there

def lampstand(seed=1):
    """A match in the ground with a lamp on it."""
    def paint(c): c.hull((0, 18, 0), slab(2.4, 18, 2.4, .6), 'smat'); c.tube([(0, 35, 0), (9, 38, 0), (12, 34, 0)], [1.4], 'sbra'); c.hull((12, 26, 0), drum(6, 5, 18, 4), 'sglo'); [c.hull((12, y, 0), drum(1.2, 5.8, 18), 'sbra') for y in (20, 32.6)]; c.blob((0, 1, 0), (7, 3, 6), 'ssoo')
    return 46, 60, 18, 10, paint, None


def rungs(seed=1):
    """A ladder that leans on a rivet."""
    def paint(c): c.blob((8, 14, -8), (17, 15, 9), 'sirn'); [c.tube([(x - 6, 0, 8), (x + 5, 50, -4)], [2], 'smat') for x in (-8, 8)]; [c.tube([(-14 + 1.1 * i * 1.02 + 1, 6 + 8.6 * i, 6.6 - 2 * i), (2 + 1.1 * i * 1.02 + 1, 6 + 8.6 * i, 6.6 - 2 * i)], [1.5], 'smat') for i in range(5)]
    return 60, 72, 26, 12, paint, None


def sootheap(seed=1):
    def paint(c): [c.blob(q, r, 'ssoo') for q, r in (((-11, 8, 0), 12), ((10, 8, 3), 12), ((0, 17, -2), 12), ((19, 3, 6), 6))]; [c.blob((x, 17, 9), (2.8, 3.4, 1.6), 'smat') for x in (-5, 3)] if seed % 2 else None
    return 72, 46, 34, 12, paint, None


def brush(seed=1):
    """A chimney brush that somebody left here."""
    def paint(c): c.tube([(0, 0, 0), (3, 30, 0)], [1.8], 'smat'); [c.tube([(3, 40, 0), (3 + 16 * np.cos(a), 40 + 16 * np.sin(a), 5 * np.sin(3 * a))], [1.4, .8], 'ssoo') for a in np.linspace(0, 6.283, 25)[:-1]]; c.blob((3, 40, 2), 5, 'sbra'); c.blob((0, 2, 0), (9, 4, 7), 'ssoo')
    return 50, 72, 24, 12, paint, None


def rivets(seed=1):
    def paint(c): c.hull((0, 3, 0), drum(3, 21, 32), 'sirn'); c.blob((0, 6, 0), (15, 8, 15), 'sirn'); c.tube([(-6, 11, 9), (0, 13, 9), (6, 11, 9)], [.8], 'sirn')
    return 60, 36, 28, 12, paint, None


low.PLACES |= {'ovendoor': ('444e78', '7c749c', '0c0e20', '2c3254', [(lampstand, 10, 1.4, 1), (rungs, 178, .74, 1), (lampstand, 606, .80, 2), (rungs, 716, 1.25, 2)]), 'flue': ('3c4064', '6c6888', '0c0e20', '24284a', [(sootheap, 8, 1.35, 1), (brush, 178, .72, 1), (sootheap, 606, .80, 2), (brush, 716, 1.3, 2)]), 'hob': ('4c5480', '8c7c94', '0c0e20', '2c3254', [(rivets, 10, 1.3, 1), (lampstand, 176, .70, 1), (lampstand, 612, .74, 2), (rivets, 716, 1.3, 2)])}


def plates(dark, a, b, c, d, sun=False, soot=0.):
    """Iron: plates with seams that run away from one. sun: the rings of the hob lie in it."""
    def paint(g):
        xx, yy, line = g['xx'], g['yy'], g['line']; z = np.maximum(yy - line + 14, 1); u = (xx - g['w'] / 2) / (40 + z * 1.5); img = g['pick'](.40 + .22 * (g['fine'] - .5) + (.22 + soot) * (g['mid_'] - .5) + .28 * g['pool'], dark, a, b, c, d)
        if sun: [img.__setitem__(np.abs(np.hypot((xx - g['w'] / 2) / (300 * k), (yy - line + 6) / (92 * k)) - 1) < .022 / k, C(dark) * .8) for k in (1., .72, .44)]; return img
        j = np.abs((u + .5) % 1. - .5); img[j < .02] = C(dark) * .7; img[(j > .02) & (j < .03)] = C(d) * .9; [img.__setitem__(np.abs(z - q) < 1 + q / 60, C(dark) * .7) for q in (24, 70)]; return img
    return paint


low.FLOORS |= dict(ovendoor=plates('10122a', '222848', '323a60', '48527e', '7480ac'), flue=plates('0e1024', '1e2140', '2c3054', '404670', '686e9c', soot=.4), hob=plates('10122a', '242a4a', '343c62', '4a5480', '7884b0', True)); q0 = {'ovendoor': ('0c0e20', '222848', '4c5680'), 'flue': ('0a0c1c', '1e2140', '444a74'), 'hob': ('0c0e20', '242a4a', '505a88')}
low.FRONTS |= {p: (lambda s, r, a, b, q=q: [s.heap(x, 212, 104, 38, [(0, q[0]), (.55, q[1]), (1, q[2])], int(x)) for x in (0, 720)]) for p, q in q0.items()}; low.NEAR |= {p: q[:2] for p, q in q0.items()}; low.RAYS |= dict(ovendoor=('ffc878', 218, 4, 60, 5), flue=('f4e0a0', 380, 4, 90, 5), hob=('fce0a8', 160, 4, 80, 5))
sp.ALL = ALL = ('ovendoor', 'flue', 'hob'); sp.SHADE = {p: q[0] for p, q in q0.items()}; sp.MORE = dict(ovendoor={}, flue={'day': True}, hob={k: k for k in ('lights', 'red', 'gold')}); sp.far_ovendoor, sp.far_flue, sp.far_hob = far_ovendoor, far_flue, far_hob


if __name__ == '__main__':
    what = sys.argv[1:]; places = [q for q in what if q in ALL] or ALL; layers = [q for q in what if q not in ALL] or ['far', 'mid', 'ground', 'near', 'rays']
    for q in places:
        for t in layers: far(q) if t == 'far' else ground(q) if t == 'ground' else getattr(low, t)(q)
