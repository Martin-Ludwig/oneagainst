"""The stamp that comes down from above in the last fight of the fourth world.
Writes assets/bigstamp.png. Run from anywhere: python3 art/bigstamp.py"""
import os
import numpy as np
from PIL import Image
from clock import drum
from paper import DESK
from raster import Canvas, fine, slab


def stamp():
    c = Canvas(76, 74, 38, 9, yaw=24, pitch=14)
    c.hull((0, 2, 0), slab(26, 2.4, 14, .6), 'red'); c.hull((0, 9, 0), slab(29, 5.4, 16, 2), 'wood'); c.hull((0, 16, 0), slab(27, 1.4, 14.6, .6), 'brass')
    c.hull((0, 28, 0), drum(12, 8, 16, 5.4), 'wood'); c.hull((0, 41, 0), drum(1.6, 7.4, 16), 'brass'); c.blob((0, 51, 0), (11, 10, 11), 'wood')
    c.hull((0, 9, 16.4), slab(12, 3.4, .5, .2), 'paper')
    return c.finish(DESK, front=1)[0]


if __name__ == '__main__':
    with fine(2): Image.fromarray(np.asarray(stamp())).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'bigstamp.png'), optimize=True)
