"""The tower that the prince of Yesterday builds before every wave: three storeys, and one falls with each third of what it holds."""
import numpy as np
import quarryprince
from clock import pose
from paper import BASE, Figure
from raster import rot

MATS = quarryprince.MATS
SIZE = W, H, OX, OY = 96, 96, 48, 12
REST = BASE | dict(share=1.)


def draw(p):
    f = Figure(p, SIZE, 1.); quarryprince.tower(f.c, np.zeros(3), p['share'], T=rot('y', 20)); q = np.array([0, 30., 0]); return f.finish(MATS, q, q, q)


def frames(): return {name: [pose(REST, share=v)] for name, v in (('idle', 1.), ('two', .66), ('one', .33), ('down', 0.))}
