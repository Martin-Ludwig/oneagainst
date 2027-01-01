"""Models of the large signs on the buttons of the menus, for art/signs.py. They are lit like the equipment (art/gear.py) and as fine as the signs of the maps."""
import numpy as np
import champion
from clock import drum
from raster import Canvas, hexc, rot, slab

R = lambda *c: [hexc(x) for x in c]
MATS = champion.MATS | {
    'plate': (R('3c4468', '7480a8', 'b0bcd8', 'e4ecf8', 'ffffff'), .5), 'trim': (R('7c4416', 'c47c20', 'f4b83c', 'ffe07c', 'fffbd8'), .6), 'gold': (R('7c4412', 'c87c1c', 'fcbc38', 'ffe884', 'fffce4'), .8),
    'cloth': (R('1c2c64', '2c50a0', '4c84d8', '8cc0f8'), .1), 'leather': (R('3c1c20', '6c3828', 'a86038', 'd89858'), .2), 'wood': (R('3c2020', '70402c', 'b07040', 'e0a868', 'f8d898'), .1),
    'paper': (R('a89070', 'dcc8a0', 'fbefd5', 'ffffff'), .05), 'cover': (R('14484c', '1c7c78', '34b4a4', '88ecd0'), .2), 'wall': (R('a08468', 'd8c09c', 'fbefd5', 'ffffff'), .05), 'roof': (R('6c2028', 'a83c34', 'e06848', 'ffa47c'), .1),
    'glass': (R('1c6c8c', '38b0cc', '84e4f0', 'f0ffff'), .8), 'glow': (R('e89830', 'ffcc58', 'fff0a8', 'ffffff'), 'glow'), 'iron': (R('343850', '646c90', '9ca4c4', 'd8e0f0', 'ffffff'), .5), 'dark': (R('181428', '2c2440', '443858'), .1)}
W, H = 60, 52


def stage(k, yaw=0, pitch=0): c = Canvas(W, H, W / 2, H / 2, yaw=yaw, pitch=pitch); c.world = np.eye(3) * k; c.stretched = True; return c
def done(c): return c.finish(MATS, front=1, crisp=True)[0]


def armor():
    c = stage(.6); c.hull((0, 6, 0), slab(20, 20, 11, 9), 'plate'); c.tube([(-9, 26, -5), (0, 24, -7), (9, 26, -5)], [2.6] * 3, 'cloth'); c.tube([(0, -6, 0), (0, -18, 0)], [17, 16], 'plate')
    for s in (-1, 1):
        c.poly([(s * .5, 20, 13), (s * 15, 19, 11), (s * 17, 4, 11), (s * .5, -3, 15)], 'plate', normal=(s * .45 + .1, .45, .7))
        for i, y in enumerate((20, 12)): c.blob((s * (23 + i * 2), y, 3 - i * 2), (10.5 - i, 8, 9), 'plate')
        c.tube([(s * 16, 26, 6), (s * 27, 24, 10), (s * 34, 15, 6)], [2] * 3, 'trim'); c.poly([(s, -24, 9), (s * 18, -24, 8), (s * 20, -38, 8), (s * 3, -40, 9)], 'cloth', normal=(s * .3 + .2, .3, .7))
    c.tube([(0, 20, 14), (0, 4, 17), (0, -18, 17)], [1.8] * 3, 'trim'); c.tube([(-18, -21, 5), (0, -23, 17), (18, -21, 5)], [3.4] * 3, 'leather'); c.blob((0, -23, 20), (5, 4.6, 2), 'trim')
    c.tube([(-13, 27, 6), (-6, 21, 14), (0, 19, 15), (6, 21, 14), (13, 27, 6)], [2.2] * 5, 'trim'); return done(c)


def trophy():
    c = stage(1.06, 0, 8); c.hull((0, -19, 0), slab(10, 2.6, 8, 1), 'leather'); c.hull((0, -15, 0), slab(7, 2, 6, 1), 'gold'); c.tube([(0, -14, 0), (0, -8, 0), (0, -3, 0)], [4, 2.2, 3.4], 'gold'); c.blob((0, -8, 0), (3.4, 1.6, 3.4), 'gold')
    for s in (-1, 1): c.tube([(s * 9, 14, 0), (s * 17, 14, 0), (s * 17.5, 7, 0), (s * 13, 1, 0), (s * 6, -1, 0)], [1.7] * 5, 'gold')
    c.tube([(0, 0, 0), (0, 5, 0), (0, 11, 0), (0, 17, 0)], [6, 9.4, 11, 11.4], 'gold'); c.hull((0, 18.6, 0), drum(1.4, 12.4, 20), 'gold')
    a = np.arange(11) * np.pi / 5; c.poly([(np.sin(t) * r, 8 + np.cos(t) * r, 13) for t, r in zip(a[:10], (5.6, 2.5) * 5)], 'glow', normal=(.2, .3, .9)); return done(c)


def house():
    c = stage(1.35, 30, 14); c.hull((0, -13, 0), slab(10.6, 1.4, 9), 'iron'); c.hull((0, -5, 0), slab(9.6, 8, 8), 'wall'); k = np.array([0., 9, 10]); n = np.hypot(9, 10)
    c.hull((0, 2, 0), [((0, k[1] / n, 10 / n), 90 / n), ((0, k[1] / n, -10 / n), 90 / n), ((1, 0, 0), 11.4), ((-1, 0, 0), 11.4), ((0, -1, 0), .2)], 'roof'); c.hull((-5, 10, -4), slab(1.9, 5, 1.9), 'iron')
    c.hull((-3.4, -7.4, 8), slab(2.5, 5, .5), 'leather'); c.hull((4.4, -4.6, 8), slab(2.5, 2.5, .5), 'wood'); c.hull((4.4, -4.6, 8.3), slab(1.7, 1.7, .5), 'glow'); c.hull((9.6, -4.6, 0), slab(.5, 2.5, 2.5), 'wood'); c.hull((9.8, -4.6, 0), slab(.5, 1.7, 1.7), 'glow'); return done(c)


def ship():
    c = stage(1.05, 14, 8); c.hull((-15, 11, 0), [((-1, .25, 0), 6), ((.8, .6, 0), 5), ((0, -1, 0), 9), ((0, 0, 1), 1.4), ((0, 0, -1), 1.4)], 'roof'); c.blob((0, -1, 0), (21, 10.5, 10), 'plate'); c.blob((15, -1, 0), (9.4, 7.8, 7.8), 'glass'); c.blob((-3, 8, 0), (7.6, 6.4, 7), 'plate'); c.tube([(-10, 7.2, 5), (-3, 7.6, 7.6), (4, 7.2, 5)], [1.1] * 3, 'trim')
    for x in (-9, -2): c.blob((x, .4, 9.6), (2.9, 2.9, 1.2), 'trim'); c.blob((x, .4, 10.6), (1.9, 1.9, 1), 'glow')
    c.hull((5, -2, 9.4), slab(2.2, 4.4, .6), 'leather'); c.tube([(-17, -5.4, 6), (-2, -9, 8), (12, -6, 7)], [1.2] * 3, 'trim'); c.hull((-21, -1, 0), [(rot('z', 90) @ np.array(n), d) for n, d in drum(2, 7, 14)], 'iron'); return done(c)


def book():
    c = stage(1.1, 0, 0)
    for s in (-1, 1):
        q = lambda x, y: (s * x, y + 3.4 * np.sin(x / 21 * np.pi) - 1.5, 2); n = (s * .25 + .15, .45, .8)
        c.poly([(s * .2, 14.5, 0), (s * 22.5, 15.5, 0), (s * 22.5, -15.5, 0), (s * .2, -16.5, 0)], 'cover', normal=n); xs = np.linspace(.8, 20, 7); c.poly([q(x, 13.5) for x in xs] + [q(x, -12.5) for x in xs[::-1]], 'paper', normal=n)
        for y in ((6, 1, -4) if s < 0 else (-1, -6)): c.tube([(s * 5, y, 5), (s * 16, y, 5)], [.8] * 2, 'leather')
    a = np.arange(10) * np.pi / 5; c.poly([(10.5 + np.sin(t) * r, 8.4 + np.cos(t) * r, 5) for t, r in zip(a, (4, 1.8) * 5)], 'trim', normal=(.2, .4, .9)); return done(c)


def gear():
    c = stage(1.1, 0, 0); T = rot('x', 90); a = np.arange(8) * np.pi / 4
    for t in a: c.hull((np.sin(t) * 15, np.cos(t) * 15, 0), slab(3.7, 4.6, 3.4, 1), 'iron', R=rot('z', -np.degrees(t)))
    c.hull((0, 0, 0), [(T @ np.array(n), d) for n, d in drum(4, 14.6, 24)], 'iron'); c.hull((0, 0, 2), [(T @ np.array(n), d) for n, d in drum(3, 9, 20)], 'trim'); c.hull((0, 0, 5), [(T @ np.array(n), d) for n, d in drum(1, 4.6, 16)], 'dark'); return done(c)


def post():
    c = Canvas(76, 78, 38, 39, yaw=0, pitch=0); c.world = np.eye(3) * 1.5; c.stretched = True; c.tube([(0, -22, 0), (0, 22, 0)], [2.6, 2.2], 'wood'); c.blob((0, 22.6, 0), (3, 1.8, 3), 'leather')
    for s, y, long in ((1, 13, 21), (-1, 1, 20)):
        c.hull((s * 3, y, 3), [((0, 1, 0), 5), ((0, -1, 0), 5), ((0, 0, 1), 1.4), ((0, 0, -1), 1.4), ((-s, 0, 0), 13), ((s * .7071, .7071, 0), long * .7071), ((s * .7071, -.7071, 0), long * .7071)], 'wood')
        c.tube([(s * -6, y + 1, 5), (s * 12, y + 1, 5)], [1, 1], 'leather')
    for x, h in ((-7, 5), (-4, 7), (4, 6), (7, 4)): c.tube([(x * .6, -23, 2), (x, -23 + h, 3)], [1.3, .4], 'cover')
    return done(c)


MODELS = dict(tunic=armor, trophy=trophy, house=house, ship=ship, book=book, gear=gear, path=post)
