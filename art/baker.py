"""The baker of Sugarloaf: tall, tired, and with a hat that has given up. In the size of the stills, at a table or without one."""
import numpy as np
import townsfolk
from clock import R, drum
from evenfield import EVEN
from queuefolk import MATS as QUEUE, head
from raster import Canvas, bezier, hexc, rot, slab
from sugarloaf import SUGAR

MATS = QUEUE | SUGAR | {'apron': (R('8c6c54', 'd0b080', 'f4dcac', 'fff4d4'), .1), 'shirtb': (R('34506c', '5480a0', '88b4cc', 'c0dcec'), .1), 'dough': (R('a07848', 'dcb888', 'f8e4bc', 'fffcec'), .2), 'bowl': (R('2c4c68', '4c84a8', '8cc4dc', 'e0f8fc'), .8), 'inner': (R('3c1430', '5c2440'), 0.), 'bench': (R('4c3024', '84583c', 'b88858', 'dcb888'), .15), 'bags': (R('6c4c78', '8c6890', 'a884a4'), 0.)}
townsfolk.HANDS |= dict(knead=((8, 17, 21), (-8, 17, 21)), knead2=((9, 13, 22), (-7, 20, 20)), pour=((18, 39, 17), (-9, 19, 20)), taste=((6, 38, 19), (-13, 17, 18)), peek=((9, 16, 20), (-14, 18, 18)), hug=((25, 35, 21), (-25, 35, 21)), wring=((4, 22, 17), (-4, 22, 17)), after=((-27, 33, 10), (-13, 15, 9)), show=((27, 40, 10), (-10, 18, 14)))
#             what the hands do, how he looks, how far he turns
POSES = dict(rest=(None, 'tired', 30), wring=('wring', 'tired', 30), knead=('knead', 'tired', 24), knead2=('knead2', 'tired', 24), pour=('pour', 'tired', 24), taste=('taste', 'shut', 24), sour=('taste', 'sour', 18), peek=('peek', 'side', 40), hug=('hug', 'glad', 34), happy=('show', 'glad', 26))


def baker(pose='rest', table=None, S=1.06, flip=False, room=40, twin=False):
    """Returns the picture and where his feet are. table: whether he stands behind his work. twin: its light twin as the picture."""
    prop, look, yaw = POSES[pose]; table = pose in ('knead', 'knead2', 'pour', 'taste', 'sour', 'peek') if table is None else table
    c = townsfolk.folk('shirtb', 'milk', prop, S=S, hair='fox', build='tall', look='shut', hatless=True, trousers='case', yaw=yaw, room=room); h, k = head('tall', S); f = lambda *v: np.array(v, float) * S
    c.dots = []                                                               # his face is painted here
    c.hull(f(0, 31, 11.4), slab(9 * S, 10 * S, 1.4 * S, 1), 'apron'); c.hull(f(0, 16, 12), slab(11.4 * S, 9.6 * S, 1.4 * S, 1), 'apron'); [c.tube([f(7 * s, 41, 11), f(8.4 * s, 46, 4)], [1.3 * S], 'apron') for s in (-1, 1)]; c.tube([f(-11.6, 24, 9), f(0, 24, 13), f(11.6, 24, 9)], [1.3 * S], 'lilac'); [c.blob(f(x, y, 13.2), (2.2, 1.6, .7), 'icing') for x, y in ((-4, 17), (3, 13), (5, 33))]
    c.hull(h(0, 57, 0), drum(4.2 * k, 11.4 * k, 18, 11.8 * k), 'milk')                                             # the hat hangs over to one side
    for i, (x, y, z, r) in enumerate(((-6, 65, 2, 8.4), (5, 66, 2, 9), (0, 67, -6, 8.4), (10, 63, 5, 7.4), (15, 57, 5, 6.2))): c.blob(h(x, y, z), r * k, 'milk', new=i == 0)
    ink = hexc('241c2c'); d = lambda x, y, w, hh, col, z=11.: c.dot(h(x, y, z), w, hh, hexc(col) if isinstance(col, str) else col)
    for s in (-1, 1):
        x = 4.6 * s
        c.tube([h(x - 2.4, 44.6, 11.2), h(x, 43.4, 11.9), h(x + 2.4, 44.6, 11.2)], [1.25 * k], 'bags')                 # two years without sleep
        if look == 'tired': d(x, 47.6, 2, 3, ink); d(x, 49.4, 4, 1, ink)
        elif look == 'side': d(x - 1.6, 48, 5, 4, 'fffcf4'); d(x - 2.8, 47.8, 2, 3, ink)
        elif look == 'glad': [d(x + q, 48.4 - abs(q) * .8, 1, 1, ink) for q in (-2, -1, 0, 1, 2)]
        elif look == 'sour': [d(x + q * -s, 47.4 + q * .7, 1, 2, ink) for q in (-2, -1, 0, 1, 2)]
        else: d(x, 47.6, 4, 1, ink)
        lift = dict(glad=2.4, sour=-1.2, side=1.6).get(look, 0); c.tube([h(x - 2.6 * s, 53.4 + lift + (look in ('tired', 'glad')) * 1.6, 11.4), h(x + 2.8 * s, 52.6 + lift + (look == 'sour') * 2.6, 9.8)], [1.2 * k], 'fox')
    if look == 'glad': c.blob(h(0, 40, 11.4), (3.8 * k, 2.8 * k, 1.8 * k), 'inner')
    elif look == 'sour': [d(q, 39.6 + (1 if q % 2 else -.4), 1, 1, '8c3444', 11.6) for q in range(-4, 5)]
    else: d(0, 39.8, 4, 1, '8c3444')
    if table:                                                                 # the bowl keeps its place, whatever he does
        c.hull(f(0, 6.5, 26), slab(27 * S, 1.8 * S, 11 * S, .6), 'bench'); [c.tube([f(23 * s, 5, 32), f(24 * s, -12, 33)], [2.2 * S], 'bench') for s in (-1, 1)]
        c.hull(f(-13, 12.4, 25), drum(4.4 * S, 5.4 * S, 18, 9 * S), 'bowl'); c.hull(f(-13, 16.8, 25), drum(.9 * S, 9.8 * S, 20), 'icing')
        if pose in ('knead', 'knead2'): c.blob(f(4, 11.4, 25), f(10.4, 4.4 if pose == 'knead' else 3.4, 6.4), 'dough')
        else: c.blob(f(9, 10.6, 26), f(6, 3.4, 5), 'dough')
        if pose == 'pour': a = f(18, 45, 20); c.hull(a, drum(5.4 * S, 4.4 * S, 14, 4 * S), 'mintp', R=rot('z', 74)); c.tube([a + f(-6, 1, 0), f(-1, 38, 25), f(-10, 28, 26), f(-12, 18, 26)], [1.6 * S, 1.2 * S], 'milk')
    if prop == 'taste': a = f(6, 49, 21); c.tube([a + f(5, -5, 1), a + f(-3, 1.4, 0)], [1 * S], 'bench'); c.blob(a + f(-4.4, 2, 0), f(2.8, 2, 2.2), 'dough')
    im = c.finish(MATS, front=1)[int(twin)]; c.oy -= 10 * table; return (im[:, ::-1], im.shape[1] - c.ox, c.h - c.oy) if flip else (im, c.ox, c.h - c.oy)
