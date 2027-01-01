"""The buckets that the town has put down between the two who fight, one empty and one full.
Writes assets/buckets.png. Run from anywhere: python3 art/buckets.py"""
import os
import numpy as np
from PIL import Image
from clock import drum
from raster import Canvas, fine
from tide import SEA

W, H = 20, 20


def bucket(full):
    c = Canvas(W, H, W / 2, 2, yaw=20, pitch=24); c.hull((0, 4.4, 0), drum(4.2, 4, 14, 5.6), 'red'); c.hull((0, 8.8, 0), drum(.8, 6.2, 14), 'white'); c.hull((0, 9.4, 0), drum(.4, 5, 14), 'ice' if full else 'dark'); c.tube([(-6, 9, 2), (-4, 4.6, 5.4), (4, 4.6, 5.4), (6, 9, 2)], [.6], 'white')
    if full: c.tube([(4.6, 9, 3), (5.8, 6, 4)], [.9, .5], 'ice')
    return c.finish(SEA, front=1)[0]


if __name__ == '__main__':
    with fine(2): Image.fromarray(np.concatenate([bucket(False), bucket(True)], 1)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'buckets.png'), optimize=True)
