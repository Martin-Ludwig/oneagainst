"""What stands on the ground of Low Tide. The flowers have four states, from the whole life of a foe to nothing."""
import numpy as np
from clock import R, disc, drum
from raster import Canvas, bezier, crag, hexc, rot, slab
from tide import SEA, leaf, ring

MATS = SEA | {'petal': (R('6c2048', 'b03c6c', 'f074a0', 'ffb8d0', 'fff0f4'), .1, .1), 'pearl': (R('8c90c0', 'c8cce8', 'f4f4ff', 'ffffff'), .8, .1)}


def small(w, h, yaw=26, pitch=14):
    return Canvas(w, h, w / 2, 1.5, yaw=yaw, pitch=pitch)


def done(c): c.cut(c.h - 1); return c.finish(MATS, front=1)[0]


def anemone(n):
    """Mosswood: a flower that was an anemone while there was a sea."""
    c = small(17, 19); up = (9.5, 9, 7, 2.6)[n]; lean = (0, 1, 3, 5)[n]
    c.tube([(0, 0, 0), (lean * .3, up * .5, 0), (lean, up, 0)], [1.8, 1.2], 'fresh' if n < 3 else 'bark'); leaf(c, (0, 1, 0), (-5, 4 - n, 0), 1.6)
    if n == 3: c.blob((6, 1, 1), 1.5, 'petal'); return done(c)
    k = (8, 7, 5)[n]; r = (5.2, 4.6, 3)[n]
    for i in range(k): a = i * 6.283 / k; c.tube([(lean, up, 0), (lean + r * .6 * np.cos(a), up + 2.6, r * .6 * np.sin(a)), (lean + r * np.cos(a), up + (4.4 - n) + np.sin(a * 2), r * np.sin(a))], [1.7, 1.5, .8], 'petal', new=i % 2 == 0)
    c.blob((lean, up + 2.4, 0), 1.9, 'spark' if n < 2 else 'gold'); return done(c)


def buoy(n):
    """Broken Quarry: a small light that shows boats where the harbour will be."""
    c = small(17, 20); T = rot('z', (0, 0, -16, -84)[n]); f = lambda v: T @ np.array(v, float) + (0, 0 if n < 3 else 2.6, 0)
    c.hull(f((0, 2.4, 0)), drum(2.4, 4.8, 12, 4), 'red', R=T); c.hull(f((0, 6.2, 0)), drum(1.6, 3.6, 12, 2.6), 'white', R=T); c.hull(f((0, 8.8, 0)), drum(1.2, 2.4, 10, 1.8), 'red', R=T)
    for a in (0, 2.1, 4.2): c.tube([f((1.8 * np.cos(a), 9.6, 1.8 * np.sin(a))), f((1.8 * np.cos(a), 14, 1.8 * np.sin(a)))], [.5], 'dark')
    if n < 3: c.blob(f((0, 12, 0)), (2.4, 2, 1.4)[n], 'spark' if n < 2 else 'gold')
    c.hull(f((0, 14.8, 0)), drum(.8, 2.8, 10, 1), 'dark', R=T); return done(c)


def rime(n):
    """Silent Lake: a flower of ice."""
    c = small(17, 19); up = (9, 8.4, 6.4, 1.4)[n]; lean = (0, .6, 2.4, 4)[n]; c.tube([(0, 0, 0), (lean, up, 0)], [1.3, .9], 'deep')
    if n == 3:
        for x, z in ((-4, 1), (5, 2), (2, -2)): c.hull((x, 1, z), crag(x + 9, 1.8, 1.4, 1.8), 'ice')
        return done(c)
    k = (6, 5, 3)[n]
    for i in range(k): a = i * 6.283 / 6; r = 5.2 - n * .6; c.hull((lean + r * .55 * np.cos(a), up + 1.6 + r * .55 * np.sin(a), 0), slab(r * .55, 1.3, 1.2, .8), 'ice', R=rot('z', np.degrees(a)))
    c.blob((lean, up + 1.6, 1.2), 1.7, 'frost' if n < 2 else 'ice'); return done(c)


def lantern(n):
    """Thunder Mast: a lamp that has caught a small lightning."""
    c = small(16, 21); T = rot('z', (0, 0, -12, -80)[n]); f = lambda v: T @ np.array(v, float) + (0, 0 if n < 3 else 3, 0)
    c.hull(f((0, 1.2, 0)), drum(1.2, 4.2, 10, 3.4), 'dark', R=T)
    for a in np.arange(4) * 1.571 + .5: c.tube([f((3.2 * np.cos(a), 2, 3.2 * np.sin(a))), f((3.2 * np.cos(a), 11, 3.2 * np.sin(a)))], [.6], 'gold')
    if n < 3: c.tube([f((-.6, 3, 0)), f((1.2, 5.4, 0)), f((-1, 7, 0)), f((.6, 10, 0))], [(1.7, 1.3, .8)[n]], 'spark')
    c.hull(f((0, 12.2, 0)), drum(1.4, 4.4, 10, 1.6), 'gold', R=T); ring(c, f((0, 15.4, 0)), T @ np.array([1., 0, 0]), T @ np.array([0, 1., 0]), 1.9, .6, 'dark', 11); return done(c)


def bubble(n):
    """Bath Time: foam that nobody has popped yet."""
    c = small(18, 18)
    for x, y, r in (((-3, 4, 3.6), (3.4, 3.6, 3.2), (0, 9.4, 3.8), (5, 9, 1.8)), ((-3, 3.6, 3.4), (3, 3.4, 3), (0, 8.4, 2.8)), ((-2.4, 2.8, 2.6), (2.6, 2.2, 2)), ((0, 1.2, 1.2),))[n]: c.blob((x, y, 0), r, 'pearl'); c.dot((x - r * .3, y + r * .45, r), 1, 1, hexc('ffffff'))
    return done(c)


def moss(k):
    """A fern, a shell, an old anchor, a bush of coral."""
    c = small(*((24, 18), (17, 12), (24, 23), (20, 18))[k])
    if k == 0:
        for i in range(7): a = (i - 3) * 24; d = rot('z', a) @ np.array([0, 15 - abs(i - 3) * 1.6, 0]); leaf(c, (0, 0, (i % 3) - 1), d * (1, .92, 1) + (0, 0, i % 3 - 1), 2, 'leaf' if i % 2 else 'fresh', (.8, .3, .4))
    if k == 1:
        for i in range(7): a = np.radians(30 + 20 * i); c.tube([(0, 1.4, 1), (6.4 * np.cos(a), 1.4 + 7 * np.sin(a), 0)], [1, 1.6], 'petal' if i % 2 else 'cream')
    if k == 2:
        T = rot('z', 16); f = lambda v: T @ np.array(v, float) + (0, 1, 0); c.tube([f((0, 2, 0)), f((0, 17, 0))], [1.5], 'dark'); c.tube([f((-4.4, 14, 0)), f((4.4, 14, 0))], [1.2], 'dark'); ring(c, f((0, 19, 0)), T @ np.array([1., 0, 0]), T @ np.array([0, 1., 0]), 2.2, .8, 'dark', 11)
        c.tube(bezier([f((-8, 7, 0)), f((-6, -1, 0)), f((6, -1, 0)), f((8, 7, 0))], 11), [1.2, 1.9, 1.2], 'dark'); c.blob((3, 1.6, 3), (4, 2, 3), 'leaf')
    if k == 3:
        for x, h, b in ((-4, 9, -3), (0, 14, 1), (4, 10, 3)): c.tube([(x * .4, 0, 0), (x, h * .5, 0), (x + b, h, 0)], [1.7, 1.2], 'coral'); c.tube([(x, h * .5, 0), (x - b * .8 - 1, h * .8, 1)], [1.1], 'coral')
    return done(c)


def works(k):
    """Sorted pebbles, a bucket, a lifebuoy, a block that is left over."""
    c = small(*((24, 11), (16, 16), (20, 18), (22, 17))[k])
    if k == 0:
        for i, x in enumerate((-7, -1.6, 3.4, 7.4)): r = 3.8 - i * .8; c.hull((x, r * .7, 0), crag(i + 3, r, r * .75, r, 16, .08), ('stone', 'sand', 'dark', 'coral')[i])
    if k == 1: c.hull((0, 4.6, 0), drum(4.4, 4, 12, 5.4), 'steel'); c.hull((0, 9, 0), drum(.5, 4.6, 12), 'sand'); c.tube([(-5, 9, 0), (-3, 13, 0), (3, 13, 0), (5, 9, 0)], [.6], 'dark')
    if k == 2:
        for i in range(24): t = i * .2618; c.blob((6 * np.cos(t), 7.6 + 6 * np.sin(t), 0), 2.2, 'red' if (i // 3) % 2 else 'white', new=i % 3 == 0)
    if k == 3: c.hull((-2, 5, 0), slab(6, 5, 5, 1), 'stone', R=rot('y', 12)); c.hull((6, 2.6, 2), slab(3, 2.6, 3, .8), 'sand', R=rot('y', -20))
    return done(c)


def shards(k):
    """Splinters of ice, a drift, a small snowman, a boot in the ice."""
    c = small(*((22, 20), (26, 10), (15, 20), (20, 15))[k])
    if k == 0:
        for x, h, a in ((-5, 10, 16), (0, 16, 2), (5, 8, -20)): T = rot('z', a); c.hull(T @ np.array([0, h * .5, 0]) + (x, 0, 0), [((np.cos(q), .28, np.sin(q)), h * .26) for q in np.arange(5) * 1.257] + [((np.cos(q), -.05, np.sin(q)), 2.4) for q in np.arange(5) * 1.257] + [((0, -1, 0), h * .5)], 'ice', R=T)
    if k == 1: c.blob((-4, 0, 0), (7, 5, 5), 'snow'); c.blob((5, 0, 1), (6, 3.6, 4), 'snow', new=False)
    if k == 2: c.blob((0, 4, 0), 4.6, 'snow'); c.blob((0, 10, 0), 3.4, 'snow'); c.blob((0, 14.6, 0), 2.6, 'snow'); c.tube([(2.4, 14.6, 0), (5, 14.2, 0)], [.8, .4], 'coral'); c.dot((1.6, 15.6, 2.4), 1, 1, hexc('1c1230'))
    if k == 3: c.hull((0, 4.4, 0), slab(7, 4.4, 5, 1.6), 'ice'); c.tube([(-1, 12, 0), (-1, 8, 0), (3, 7.6, 0)], [2.4, 2.4, 2], 'wood')
    return done(c)


def deck(k):
    """A coil of rope, a barrel, a gull that waits, a bucket under a leak."""
    c = small(*((21, 11), (17, 20), (19, 17), (16, 15))[k])
    if k == 0:
        for i in range(3): ring(c, np.array([0, 1.6 + 2.2 * i, 0]), (1, 0, 0), (0, 0, 1), 7 - .8 * i, 1.4, 'cream', 21)
    if k == 1:
        c.hull((0, 4.4, 0), drum(4.4, 5, 12, 6), 'wood'); c.hull((0, 13, 0), drum(4.2, 6, 12, 5), 'wood', new=False)
        for y in (4, 13.4): c.hull((0, y, 0), drum(.8, 6.2, 12), 'steel')
    if k == 2: c.blob((-1, 6, 0), (6, 4, 3.6), 'white'); c.blob((4, 11, 0), 3, 'white', new=False); c.tube([(6.4, 11, 0), (9, 10.2, 0)], [1.2, .6], 'gold'); c.tube([(-3, 7, 3), (-8, 7, 1)], [2, .8], 'stone'); c.tube([(0, 2, 0), (0, 0, 0)], [.7], 'gold'); c.dot((5.4, 11.8, 2.6), 1, 1, hexc('1c1230'))
    if k == 3: c.hull((0, 4.6, 0), drum(4.4, 4, 12, 5.4), 'wood'); c.hull((0, 9, 0), drum(.5, 4.8, 12), 'ice'); c.hull((0, 6, 0), drum(.6, 5.2, 12), 'steel')
    return done(c)


def wash(k):
    """A bucket, a starfish, a rubber duck, a scrubbing brush."""
    c = small(*((16, 15), (17, 15), (18, 14), (20, 10))[k])
    if k == 0: c.hull((0, 4.6, 0), drum(4.4, 4, 12, 5.6), 'red'); c.hull((0, 9, 0), drum(.5, 4.8, 12), 'ice'); c.tube([(-5, 9, 2), (-4, 5, 5), (4, 5, 5), (5, 9, 2)], [.6], 'white')
    if k == 1:
        for i in range(5): a = i * 1.257 + 1.57; c.tube([(0, 6, 0), (6.4 * np.cos(a), 6 + 6.2 * np.sin(a), 0)], [2.8, 1], 'coral', new=False)
    if k == 2: c.blob((-1, 3.4, 0), (5.6, 3.6, 4), 'gold'); c.blob((4, 8.4, 0), 3.1, 'gold', new=False); c.tube([(6.6, 8, 0), (8.6, 7.6, 0)], [1.2, .8], 'coral'); c.dot((5.4, 9.2, 2.6), 1, 1, hexc('1c1230'))
    if k == 3:
        for i in range(6): c.tube([(-6 + 2.4 * i, 3, 0), (-6 + 2.4 * i, 0, 0)], [1.2], 'cream')
        c.hull((0, 4.6, 0), slab(8, 1.8, 3, 1), 'wood')
    return done(c)


def sets():
    four = lambda f: [f(i) for i in range(4)]
    return {'anemone': four(anemone), 'moss': four(moss), 'buoy': four(buoy), 'works': four(works), 'rime': four(rime), 'shards': four(shards), 'lantern': four(lantern), 'deck': four(deck), 'bubble': four(bubble), 'wash': four(wash)}


if __name__ == '__main__':
    from PIL import Image
    S = Image.new('RGBA', (480, 280), (92, 112, 128, 255))
    for j, (k, ims) in enumerate(sets().items()):
        for i, im in enumerate(ims): a = Image.fromarray(im); S.alpha_composite(a, (10 + (j % 2) * 120 + i * 28, 10 + (j // 2) * 26 + 24 - a.height))
    S.crop((0, 0, 240, 150)).resize((1200, 750), 0).save('/tmp/l.png')
