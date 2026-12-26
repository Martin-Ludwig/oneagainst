"""What stands on the ground of the fourth act. The flowers have four states, from the whole life of a foe to nothing."""
import numpy as np
from clock import drum
from paper import DESK, feather
from raster import Canvas, rot, slab
from tide import leaf



def small(w, h, yaw=26, pitch=14): return Canvas(w, h, w / 2, 1.5, yaw=yaw, pitch=pitch)


def done(c): c.cut(c.h - 1); return c.finish(DESK, front=1)[0]


def dandelion(n):
    """Clean Square: it has found a gap between two squares of the graph paper and loses its seeds one after the other."""
    c = small(18, 21); up = (12.5, 12, 10, 3)[n]; lean = (0, .6, 2, 6)[n]; c.tube([(0, 0, 0), (lean * .3, up * .5, 0), (lean, up, 0)], [1.1, .9], 'fresh' if n < 3 else 'bark')
    for s in (-1, 1): leaf(c, (0, .6, 0), (6 * s, 3.4 - n, 1), 1.5, 'leaf')
    if n == 3: c.blob((lean, up, 0), 1.3, 'gold'); return done(c)
    r = (4.6, 4.4, 3.6)[n]; c.blob((lean, up + 2, 0), r - 1, 'white')
    for i in range((22, 14, 6)[n]): a = i * 2.4; y = 1 - 2 * (i + .5) / (22, 14, 6)[n]; q = np.sqrt(1 - y * y); c.blob((lean + r * q * np.cos(a), up + 2 + r * y, r * q * np.sin(a)), 1.1, 'white', new=False)
    return done(c)


def signal(n):
    """Grey Alley: a light with two lamps, both of them grey, and it keeps losing its glow."""
    c = small(14, 24, 30); T = rot('z', (0, 0, -10, -80)[n]); f = lambda *v: T @ np.array(v, float) + (0, 0 if n < 3 else 2.6, 0)
    c.hull(f(0, 1, 0), drum(1, 3.4, 10), 'black', R=T); c.tube([f(0, 1, 0), f(0, 10, 0)], [1.1], 'gray'); c.hull(f(0, 15, 0), slab(4, 6, 2.4, .9), 'gray', R=T)
    for i, y in enumerate((17.6, 12.6)): c.blob(f(.4, y, 2.4), (2.5, 2.4, 1.2), 'white' if n < 2 - i else 'black', R=T)
    return done(c)


def potplant(n):
    """Room 101: the potted plant that stands on every corner."""
    c = small(20, 22); T = rot('z', (0, 0, 0, -82)[n]); f = lambda *v: T @ np.array(v, float) + (0, 0 if n < 3 else 4, 0)
    c.hull(f(0, 3, 0), drum(3, 3, 12, 4.2), 'wood', R=T); c.hull(f(0, 6.4, 0), drum(.9, 4.8, 12), 'wood', R=T)
    for i in range((9, 8, 5, 3)[n]): a = i * 2.4; up = (12, 10, 5, 6)[n] - (i % 3) * 2.4; r = (5.4, 6, 6.4, 3)[n]; leaf(c, f(0, 7, 0), f(r * np.cos(a), 7 + up, r * .7 * np.sin(a)), 1.8, ('leaf', 'fresh')[i % 2] if n < 3 else 'bark', (.7, .5, .5))
    return done(c)


def packed(k):
    """A rolled up piece of meadow, a peg with a flag, a small suitcase, a number that lies about."""
    c = small(*((24, 15), (15, 21), (22, 17), (20, 11))[k])
    if k == 0:
        for z in (-3, 0, 3): c.blob((0, 5, z), (6.4, 5, 2.6), 'leaf', new=False)
        c.hull((0, 5, 5.2), drum(.5, 4.6, 12), 'bark', R=rot('y', 90)); c.tube([(0, 0, 3.6), (9.4, .8, 3.6)], [1.1], 'fresh'); c.tube([(0, 0, -3), (9.4, .8, -3)], [1.1], 'fresh'); c.tube([(-6.2, 5, .4), (0, 10.2, .4), (6.2, 5, .4)], [.7], 'red')
    if k == 1: c.tube([(0, 0, 0), (0, 17, 0)], [.9], 'wood'); [c.tube([(0, 16.6 - i * 1.2, 0), (7 - i * 1.8, 15.6 - i * .6, 0)], [.8], 'yellow', new=i == 0) for i in range(4)]
    if k == 2:
        c.hull((0, 5.4, 0), slab(7.4, 5, 2.8, 1), 'wood'); c.tube([(-2.4, 10.4, 0), (-2, 12.6, 0), (2, 12.6, 0), (2.4, 10.4, 0)], [.8], 'brass')
        for x in (-4, 4): c.hull((x, 5.4, 2.8), slab(.8, 5.2, .5, .1), 'brass')
        feather(c, (7, 7, 3.1), (10.6, 2, 3.4), 1.6, 'paper')
    if k == 3: c.hull((0, 2.6, 0), slab(7, 1, 4.4, .4), 'paper', R=rot('z', 10)); c.tube([(-3.4, 3.4, 2), (3.4, 4.6, 2)], [.7], 'ink')
    return done(c)


def cans(k):
    """A bucket of grey, cans on top of each other, a brush that is stuck, a sign without a word."""
    c = small(*((18, 17), (18, 20), (20, 14), (18, 22))[k])
    if k == 0: c.hull((0, 4.6, 0), drum(4.4, 4.6, 12, 5.6), 'gray'); c.hull((0, 9, 0), drum(.5, 4.8, 12), 'white'); c.tube([(4.8, 8.6, 1), (5.4, 5, 1)], [1.1, .7], 'white'); c.tube([(-5, 9, 2), (-4, 14, 0), (4, 14, 0), (5, 9, 2)], [.5], 'black')
    if k == 1:
        for x, y in ((-3.6, 0), (3.8, 0), (.2, 7)): c.hull((x, y + 3.2, 0), drum(3, 3.3, 10), 'gray'); c.hull((x, y + 3.4, 0), drum(1.3, 3.5, 10), 'paper'); c.hull((x, y + 6.4, 0), drum(.4, 3.6, 10), 'white')
    if k == 2: c.blob((-1, .6, 0), (7, 1.2, 5), 'white'); c.hull((-2, 3.4, 0), slab(3.4, 2.2, 1.6, .6), 'gray', R=rot('z', -30)); c.tube([(-.4, 5, 0), (7, 9.6, 0)], [1.2, .9], 'wood')
    if k == 3: c.tube([(0, 0, 0), (0, 12, 0)], [1.1], 'black'); c.hull((.4, 14.6, 0), slab(6, 4.4, 1, .8), 'gray', R=rot('z', -7)); c.hull((.6, 14.7, 1), slab(4.8, 3.2, .4, .4), 'white', R=rot('z', -7))
    return done(c)


def files(k):
    """A pile of files, a basket for paper, a stamp on its cushion, a cup that has been cold for years."""
    c = small(*((22, 17), (17, 18), (18, 17), (17, 13))[k])
    if k == 0:
        for i in range(5): c.hull(((-.6, .8, -.2, 1, 0)[i], 1.4 + 2.6 * i, 0), slab(6.6, 1.1, 5, .3), ('paper', 'green', 'old', 'paper', 'stamp')[i], R=rot('y', (6, -8, 3, -4, 10)[i]))
    if k == 1:
        c.hull((0, 4.8, 0), drum(4.6, 3.8, 12, 5), 'black')
        for i, (x, y) in enumerate(((-2, 10.6), (2.4, 11), (.2, 13))): c.blob((x, y, i % 2), 2.6, 'paper')
    if k == 2: c.hull((0, 1.6, 0), slab(6.4, 1.4, 5, .6), 'black'); c.hull((0, 3.2, 0), slab(5.4, .4, 4, .2), 'stamp'); c.hull((0, 5.4, 0), slab(3.6, 1.8, 3, .5), 'wood'); c.tube([(0, 7, 0), (0, 10.4, 0)], [1.6, 1.2], 'wood'); c.blob((0, 12, 0), 2.4, 'wood')
    if k == 3: c.hull((0, 3.6, 0), drum(3.4, 3, 12, 3.6), 'white'); c.hull((0, 7, 0), drum(.3, 3, 12), 'bark'); c.tube([(-3.4, 5.6, 0), (-6, 4.6, 0), (-3.2, 2, 0)], [.9], 'white'); c.hull((0, .5, 0), drum(.5, 5.6, 14), 'gray')
    return done(c)


def sets():
    four = lambda f: [f(i) for i in range(4)]
    return {'dandelion': four(dandelion), 'signal': four(signal), 'potplant': four(potplant), 'packed': four(packed), 'cans': four(cans), 'files': four(files)}


if __name__ == '__main__':
    from PIL import Image
    S = Image.new('RGBA', (240, 90), (92, 112, 100, 255))
    for j, ims in enumerate(sets().values()):
        for i, im in enumerate(ims): a = Image.fromarray(im); S.alpha_composite(a, (6 + (j // 3) * 120 + i * 28, 4 + (j % 3) * 28 + 24 - a.height))
    S.resize((1200, 450), 0).save('/tmp/w/desk.png')
