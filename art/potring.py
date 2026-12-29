"""The casseroles that land in the ring when somebody is already full. Three of them, and the two sit down.

frames: one, two, three, and fall, in which the next one comes from above."""
from whiteside import *
from raster import Canvas
import goose

W, H, OX, OY = SIZE = (120, 80, 60, 10)
MATS = goose.MATS
AT = ((-25, 0, 0), (25, 0, -2), (0, 0, 16))


def draw(p):
    c = Canvas(W, H, OX, OY, yaw=-12, pitch=16); I = np.eye(3)
    for i in range(int(p['n'])): goose.pot_(c, np.array(AT[i], float) + (0, 26 * p['drop'] if i == p['n'] - 1 else 0, 0), I, 1.16)
    return c.finish(MATS, front=1)


def frames(): q = lambda n, d=0.: dict(n=n, drop=d); return dict(one=[q(1)], two=[q(2)], three=[q(3)], fall=[q(1, 1.), q(2, 1.), q(3, 1.)])
