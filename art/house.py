"""What the fights at Number 44 need besides figures and places: what hangs on its
walls, straight and out of line, and the cup at the HP of the house, in all fillings.
house.go knows where each of them lies. Usage: python3 art/house.py"""
import os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build, raster, scene_house as sh

SWING = 15.  # degrees that they hang out of line with the wall
GLASS = ['kkkkkkkkkkkkkk    ', 'kwwwwwwwwwwwwk    ', 'kg..........gkkkk ', 'kg..........gk  kk', 'kg..........gk   k', 'kg..........gk   k', ' kg........gk   kk', ' kg........gkkkkk ', '  kg......gk      ', '   kggggggk       ', ' kkkkkkkkkkkkkk   ', ' kmmmmmmmmmmmmk   ', '  kkkkkkkkkkkk    ']


def cup(n):
    """A cup of glass, 24 by 22 pixels, so that one sees from the side how high the tea stands. n: 0 empty, 3 above the rim."""
    col = dict(k='241c38', w='ffffff', g='b8e4dc', m='58a8a0', t='a0602c', T='d8944c', s='f4f0f8')
    a = np.zeros((22, 24, 4), np.uint8); level = (99, 7, 4, 1)[n]
    put = lambda y, x, k: a.__setitem__((y, x), (*(int(col[k][i:i + 2], 16) for i in (0, 2, 4)), 255))
    for y, row in enumerate(GLASS):
        for x, k in enumerate(row):
            if k == ' ': continue
            if k in '.wg' and y >= level and 0 < x < 13 and y < 9: k = 'T' if y == level or x == 3 else 't'
            elif k == '.': k = 'g' if x != 3 else 'w'
            put(y + 8, x + 2, k)
    if n == 3: [put(7, x, 'T') for x in range(5, 14)]; [put(y, 1, 't') for y in (10, 11, 14)]  # the first drop is out
    if n: [put(y, x, 's') for y, x in ((1, 7), (2, 8), (3, 8), (4, 7), (2, 12), (3, 11), (4, 11), (5, 12))[:8 if n > 1 else 4]]
    return a


@raster.fine(2)
def main():
    sheet = np.zeros((480, 1008, 4), np.uint8)
    def lay(im, x, y): im = build.sharp(im); sheet[2 * y:2 * y + im.shape[0], 2 * x:2 * x + im.shape[1]] = im
    for i, swing in enumerate((-SWING, 0, SWING)):  # to the right, straight, to the left
        lay(as_bytes(sh.lamp(swing)[0]), 150 * i, 0); lay(as_bytes(sh.lamp(swing, bare=True)[0]), 150 * i, 74)
        lay(as_bytes(sh.frame('hills', swing, 12., 8.)[0]), 84 * i, 148); lay(as_bytes(sh.frame('tea', swing)[0]), 252 + 84 * i, 148)
    for n in range(4): lay(cup(n), 24 * n, 218)
    Image.fromarray(sheet).save(os.path.join(HERE, '..', 'assets', 'house.png'), optimize=True)


def as_bytes(im): return im if im.dtype == np.uint8 else (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)


if __name__ == '__main__': main()
