"""Three things that nobody would buy. One of them was kept, and later it lies on a scale."""
import numpy as np
from raster import slab
from clock import drum


def mitten(c): c.hull((0, 6, 0), slab(11, 6, 6, 3), 'toyw'); [c.tube([(x, 1, 7), (x, 11, 7)], [.7], 'flannel') for x in (-8, -4, 0, 4, 8)]; c.tube([(0, 14, 0), (1, 25, 0), (2, 35, 0)], [11, 12.4, 10], 'toyp'); c.tube([(-8, 16, 3), (-15, 22, 4), (-19, 25, 4)], [5.4, 5.4, 5], 'toyp'); [c.tube([(-7 + 5 * i, 20 + d, 12.4 - .1 * (i - 1.6) ** 2), (-4.5 + 5 * i, 23 + d, 12.6), (-2 + 5 * i, 20 + d, 12.4)], [.9], 'toyw') for i in range(3) for d in (0, 9)]


def spoon(c): c.tube([(-4, 2, 0), (-2, 14, 0), (8, 20, 0), (10, 26, 0), (3, 33, 0), (0, 38, 0)], [2.6, 2, 1.9, 1.9, 1.9, 2], 'silvern'); c.blob((-2, 48, 0), (8.4, 11, 3), 'silvern'); c.blob((-2, 48.6, 2), (6, 8, 2), 'flannell')


def bell(c): c.hull((0, 3.4, 0), drum(2.6, 17, 24), 'toyo'); c.blob((0, 9, 0), (15, 15, 15), 'goldn'); c.hull((0, 7, 0), drum(1.8, 16, 24), 'goldn'); c.hull((0, 26, 0), drum(2.6, 3, 14), 'silvern')
