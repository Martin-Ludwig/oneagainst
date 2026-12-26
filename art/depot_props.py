"""What stands on the ground of the Depot. The flowers have four states, from the whole life of a foe to nothing."""
import numpy as np
from clock import drum
from depot import STORE
from raster import Canvas, rot, slab


def small(w, h, yaw=26, pitch=14): return Canvas(w, h, w / 2, 1.5, yaw=yaw, pitch=pitch)


def done(c): c.cut(c.h - 1); return c.finish(STORE, front=1)[0]


def ticket(n):
    """A label that grows on a wire where nothing else does. It bends, tears and lies there in the end."""
    c = small(18, 23, 18); lean = (0, -8, -26, -84)[n]; T = rot('z', lean); f = lambda *v: T @ np.array(v, float) + (0, 0 if n < 3 else 2.4, 0)
    c.hull((0, .8, 0), drum(.8, 3, 10), 'soot'); c.tube([f(0, .6, 0), f(.4, 5, 0), f(0, 8.6, 0)], [.9], 'hoop'); c.blob(f(0, 9, .2), 1.3, 'brass')
    tall = (9, 8.4, 5, 7)[n]; c.poly([f(-1.8, 9, .8), f(1.8, 9, .8), f(4, 11.4, .8), f(4, 9.6 + tall, .8), f(-4, 10.2 + tall * (1 if n != 2 else .6), .8), f(-4, 11.4, .8)], 'tape', normal=(.3, .4, .8))
    for y in (13, 15.4)[:(2, 2, 1, 2)[n]]: c.tube([f(-2.2, y, 1.4), f(2.2, y, 1.4)], [.6], 'plum')
    return done(c)


def stock(k):
    """A parcel, a roll of tape, a jar, a few corks: what falls off a shelf."""
    c = small(*((22, 16), (19, 17), (15, 19), (20, 11))[k])
    if k == 0:
        c.hull((0, 4.6, 0), slab(6.8, 4.4, 5, .5), 'brown')
        c.hull((0, 4.7, 0), slab(7, 4.6, .8, .1), 'teal'); c.hull((0, 4.7, 0), slab(.8, 4.6, 5.2, .1), 'teal'); c.blob((0, 9.8, 0), (2, 1.2, 1.4), 'teal')
    if k == 1: c.tube([(5 * np.cos(a), 6.4 + 5 * np.sin(a), 0) for a in np.linspace(0, 6.283, 17)], [2], 'tape'); c.tube([(2.9 * np.cos(a), 6.4 + 2.9 * np.sin(a), 1) for a in np.linspace(0, 6.283, 13)], [.8], 'core'); c.poly([(4, 2, -1.6), (4, 2, 1.6), (9, .6, 1.6), (9, .6, -1.6)], 'tape')
    if k == 2: c.hull((0, 6, 0), drum(5.6, 4, 12), 'octo'); c.hull((0, 12.4, 0), drum(1, 4.2, 12), 'stave'); c.hull((.6, 6, 3.6), slab(2.4, 2, .6, .2), 'paper')
    if k == 3: [c.hull((x, 2.4, z), drum(2.6, 2, 10, 2.5), 'bung', R=rot('z', a)) for x, z, a in ((-5, 0, 0), (1, 1, 84), (6, -1, 10))]
    return done(c)


def sets():
    four = lambda f: [f(i) for i in range(4)]
    return {'ticket': four(ticket), 'stock': four(stock)}


if __name__ == '__main__':
    from PIL import Image
    S = Image.new('RGBA', (124, 60), (112, 124, 144, 255))
    for j, ims in enumerate(sets().values()):
        for i, im in enumerate(ims): a = Image.fromarray(im); S.alpha_composite(a, (6 + i * 28, 4 + j * 28 + 24 - a.height))
    S.resize((992, 480), 0).save('/tmp/w/depot_props.png')
