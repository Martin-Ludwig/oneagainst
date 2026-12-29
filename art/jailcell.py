"""One of the two cells above the ring. The game puts the sign of the stolen move into it: back, the sign, then bars."""
from nest import *

W, H, OX, OY = SIZE = (48, 48, 24, 5)
MATS = NEST | {'cellw': (R('1c2038', '343c58', '586480', '98a8c0'), .1, .04), 'cellk': (R('10122c', '1c2040', '2c3458'), .05, .02)}
REST = BASE | dict(back=True, bars=False)


def draw(p):
    f, c, T, g = stand(p, SIZE, 1., tip=0); T = facing(c); k = lambda x, y, z=0.: g(0, 19) + T @ np.array([x, y, z], float)
    if p['back']: c.hull(k(0, 0, -5), slab(17.4, 17.4, 2, 3), 'cellw', R=T); c.hull(k(0, 0, -3), slab(14, 14, .8, 1.6), 'cellk', R=T)
    if p['bars']:
        for x in (-9, -3, 3, 9): c.tube([k(x, -14.4, 6), k(x, 14.4, 6)], [1.3], 'silvern')
        for y in (-14.4, 14.4): c.hull(k(0, y, 6), slab(16.6, 1.8, 1.6, .6), 'goldn', R=T)
        c.hull(k(0, -8.4, 8.4), slab(4, 3.6, 1.4, .8), 'goldn', R=T); c.tube([k(-2.4, -5, 8.4), k(-2.4, -2, 8.4), k(2.4, -2, 8.4), k(2.4, -5, 8.4)], [1.], 'silvern')
    return f.finish(MATS, k(0, 0), k(0, 0), k(0, 0))


def frames(): return dict(idle=[REST], full=[REST | dict(bars=True)], bars=[REST | dict(back=False, bars=True)])
