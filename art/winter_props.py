"""What stands on the ground of Whitecap. The flowers have four states, from the whole life of a foe to nothing."""
import numpy as np
from clock import disc, drum
from raster import Canvas, crag, hexc, rot, slab
from snow import WINTER


def small(w, h, yaw=26, pitch=14):
    return Canvas(w, h, w / 2, 1.5, yaw=yaw, pitch=pitch)


def done(c): c.cut(c.h - 1); return c.finish(WINTER, front=1)[0]


def lolly(n):
    """An ice lolly that somebody stuck into the snow last summer. In the end only the stick is left."""
    c = small(16, 21); T = rot('z', (0, 0, -10, -22)[n]); f = lambda *v: T @ np.array(v, float)
    c.tube([f(0, 0, 0), f(0, 7 if n < 3 else 9, 0)], [1.1], 'wood')
    if n < 3:
        low, top = 6, (18.6, 14.8, 10.6)[n]; c.hull(f(0, (low + top) / 2, 0), slab(3.8, (top - low) / 2, 2.2, 1.4), 'sun', R=T)
        if n < 2: c.hull(f(0, top - 2.4, 0), slab(3.9, 2.6, 2.3, 1.5), 'aqua', R=T, new=False)
        c.tube([f(-1.5, low + 1.8, 2.3), f(-1.5, top - 1.8, 2.3)], [.5], 'cream', new=False)
        if n: c.blob(f(3, top, .6), 1.9, 'snow')                                                                          # a bite, and it has snowed on it since
    c.hull((0, .8, 0), crag(4, 5.4, 1.6, 3.6, 14, .08), 'snow'); return done(c)


def beach(kind):
    """What was forgotten on the shore: a castle with a white roof, a drift with a paper flag, a bucket, a shell."""
    c = small(*((28, 22), (20, 19), (18, 17), (18, 10))[kind], yaw=22)
    if kind == 0:
        c.hull((0, 3.4, 0), slab(8.4, 3.4, 5.4, .8), 'fur')
        for x, y in ((-7.4, 6), (7.4, 6), (0, 8.4)): c.hull((x, y, 0), drum(y, 3.2, 12, 2.7), 'fur'); c.hull((x, 2 * y + .6, 0), crag(int(x) + 9, 3.6, 1.7, 3.6, 14, .06), 'snow')
        c.hull((0, 3, 5.6), slab(1.6, 2.4, .5, 1), 'soot')
    if kind == 1: c.hull((0, 2.6, 0), crag(7, 8, 4.4, 5, 20, .1), 'snow'); c.tube([(1, 4, 0), (1.6, 16, 0)], [.6], 'wood'); c.poly([(1.6, 16, 0), (8, 13.6, .6), (1.4, 11, 0)], 'sun', normal=(0, .3, 1))
    if kind == 2: c.hull((0, 5, 0), drum(5, 4, 14, 5.4), 'aqua'); c.hull((0, 9.8, 0), drum(.8, 5.8, 14), 'aqua', new=False); c.hull((0, 11, 0), crag(5, 5.6, 2.8, 5.4, 18, .08), 'snow'); c.tube([(-5.4, 9.6, 2), (0, 5.4, 6), (5.4, 9.6, 2)], [.6], 'cream')
    if kind == 3:
        for i in range(5): a = np.radians(30 + 30 * i); c.tube([(0, 1, 2), (6 * np.cos(a), 1 + 6 * np.sin(a), 0)], [1.1, 1.9], 'candy' if i % 2 else 'cream', new=i == 0)
        c.hull((-5, .8, 2), crag(3, 4, 1.4, 3, 14, .08), 'snow')
    return done(c)


def sets():
    return {'lolly': [lolly(i) for i in range(4)], 'beach': [beach(i) for i in range(4)]}


if __name__ == '__main__':
    from PIL import Image
    S = Image.new('RGBA', (124, 60), (148, 176, 222, 255))
    for j, ims in enumerate(sets().values()):
        for i, im in enumerate(ims): S.alpha_composite(Image.fromarray(im, 'RGBA'), (2 + 30 * i, 28 + 30 * j - im.shape[0]))
    S.resize((992, 480), 0).save('/tmp/winter.png')
