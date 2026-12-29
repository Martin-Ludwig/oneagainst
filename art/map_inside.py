"""The map of The Inside, painted by art/map.py: the ground plan of a house, seen from above without its roof. Outside it snows.

paint(open_way, over=False). over: after the finale the front door has a gap, and snow blows onto the carpet."""
import numpy as np
import map as green, ship
from clock import disc, drum
from map import LAND, MATS, W, Map, canvas, curve, done as cut, rgb
from map_even import shrunk
from map_peak import fir
from minihopper import sits
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'i wood': (R('3c2430', '6c4440', 'a06c4c', 'd09c68', 'f0cc94'), .1), 'i gold': (R('8c5820', 'd09c38', 'f8d868', 'fff4b0'), .3), 'i teal': (R('143c44', '20686c', '409890', '88ccb8'), .1), 'i plum': (R('3c2858', '684c88', '9878b4', 'ccb0dc'), .1), 'i cream': (R('9c8480', 'd0bcac', 'f4e8d0', 'ffffff'), .05), 'i terra': (R('6c3c28', 'a86844', 'd8a070', 'f8d4a8'), .1), 'i iron': (R('24283c', '484c64', '7c8498', 'b8c0cc'), .3), 'i lamp': (R('f8a838', 'ffd468', 'fff0b0', 'ffffff'), 'glow'),
         'i dog': (R('6c3c24', 'a87048', 'd8a874', 'f8dcb0'), .05), 'i blue': (R('283c64', '4c6c9c', '80a4c8', 'c4dcec'), .2), 'i leaf': (R('2c6440', '4c9450', '88c464'), .1), 'i dark': (R('1c1428', '30243c', '483850'), .1), 'i pink': (R('6c4468', 'a07498', 'd0a8c4', 'f0dce8'), .1)}
PLACES = dict(ship=(32, 168), kitchen=(76, 170), door=(118, 156), carpet=(162, 160), umbrellas=(206, 144), costumes=(248, 120), mat=(218, 82), porch=(172, 84), keys=(132, 58), halfopen=(86, 64))
WAY = [*PLACES]
BEND = {('ship', 'kitchen'): [(54, 172)], ('kitchen', 'door'): [(98, 166)], ('costumes', 'mat'): [(250, 98), (240, 86)], ('porch', 'keys'): [(150, 78)], ('keys', 'halfopen'): [(110, 64)]}
# left, top, right, bottom and the floor of every room
ROOMS = ((8, 140, 58, 186, 'guest'), (66, 140, 104, 186, 'tiles'), (112, 128, 232, 176, 'carpet'), (224, 90, 312, 170, 'dress'), (142, 58, 240, 104, 'porch'), (42, 32, 150, 88, 'hall'))
FLOOR = dict(guest=('5c6c94', '7488ac', '90a4c0', 'b0c0d0'), tiles=('b0a090', 'c8b8a0', 'dcd0b8', 'ece4d0'), carpet=('8c5c50', 'a4705c', 'bc8868', 'd4a47c'), dress=('4c3c64', '60507c', '786890', '9484a4'), porch=('4c6890', '6480a4', '7c98b8', 'a0b8cc'), hall=('74506c', '8c6480', 'a47c90', 'bc98a4'))


def bed_(m, yaw=0, who=False): c = canvas(30, 26, yaw); c.hull((0, 2, 0), slab(8, 2, 4.6), 'i wood'); c.hull((-8.4, 4.4, 0), slab(.8, 4, 4.8), 'i wood'); c.hull((2, 4.4, 0), slab(6, 1.6, 4.6, 1), m); c.hull((-5.4, 4.6, 0), slab(2.2, 1.4, 3.8, 1), 'i cream'); who and c.blob((-5, 6.6, .4), (2, 1.8, 1.9), 'i terra'); return cut(c)
def stove(): c = canvas(26, 34, 14); c.hull((0, 5, 0), slab(6, 5, 4), 'i iron'); c.hull((0, 4.4, 4.2), slab(3, 2.2, .4), 'i lamp'); c.tube([(3.6, 10, -2), (3.6, 24, -2)], [1.4], 'i iron'); c.hull((-1.6, 11.6, .6), drum(1.8, 3, 12), 'i teal'); c.blob((-1.6, 13.4, .6), (2.4, .8, 2.4), 'i gold'); return cut(c)
def table(): c = canvas(28, 20, 16); c.hull((0, 6, 0), slab(8, .9, 4.6), 'i wood'); [c.tube([(x, 0, z), (x, 6, z)], [.8], 'i wood') for x in (-6.4, 6.4) for z in (-3, 3)]; [c.hull((x, 7.4, 0), drum(.8, 1.8, 10, 2.2), 'i cream') for x in (-3.4, 3)]; return cut(c)
def lampost(): c = canvas(16, 28); c.tube([(0, 0, 0), (0, 13, 0)], [.8], 'i gold'); c.hull((0, .6, 0), drum(.6, 2.6, 12), 'i gold'); c.hull((0, 15.6, 0), drum(2.8, 4.4, 14, 2.4), 'i lamp'); return cut(c)
def chair(): c = canvas(28, 34, 24); c.hull((0, 3.6, 0), slab(5.4, 2.6, 5, .8), 'i teal'); c.hull((0, 10, -4), slab(5.4, 9, 1.6, 1.4), 'i teal'); [c.hull((x, 5.4, 0), slab(1.3, 4, 5, .8), 'i teal') for x in (-6, 6)]; c.hull((0, 17.8, -3.6), slab(3.8, 1.6, 2), 'i cream'); [c.dot((x, 12.4, -2), 1, 2, hexc('141828')) for x in (-2, 2)]; return cut(c)
def rack(seed=0, yaw=14):
    c = canvas(44, 34, yaw); [c.tube([(x, 0, 0), (x, 17, 0)], [.8], 'i gold') for x in (-14, 14)]; c.tube([(-14.6, 17, 0), (14.6, 17, 0)], [.8], 'i gold')
    for i, x in enumerate(np.arange(-11, 12, 4.4)): c.hull((x, 10.4, 0), drum(5.6, 2.6, 10, 1.6), ('i plum', 'i gold', 'i blue', 'i pink', 'i teal', 'i terra')[(i + seed) % 6])
    return cut(c)
def bust(): c = canvas(20, 32, 10); c.tube([(0, 0, 0), (0, 8, 0)], [1], 'i wood'); c.hull((0, .8, 0), drum(.6, 3.4, 10), 'i wood'); c.hull((0, 10.6, 0), drum(3, 3.8, 12, 2.8), 'i cream'); c.hull((0, 16, 0), drum(2.6, 3, 12, 3.6), 'i cream'); c.blob((0, 22, 0), (3.6, 2.8, 3.2), 'i plum'); [c.dot((x, 22.4, 4), 1, 1, hexc('f8d868')) for x in (-1.4, 1.4)]; return cut(c)
def pot(): c = canvas(18, 28); c.hull((0, 4.4, 0), drum(4.4, 2.8, 12, 3.4), 'i blue'); [(c.tube([(x, 8, 0), (x * 2, 14, 0)], [1.5, .8], m), c.tube([(x * 2, 14, 0), (x * 2 + 1, 16.6, 0), (x * 2 + 2.6, 15.4, 0)], [.6], 'i wood')) for x, m in ((-1.4, 'i teal'), (.6, 'i gold'), (1.8, 'i pink'))]; return cut(c)
def matt(): c = canvas(28, 14, 0); c.hull((0, .5, 0), slab(8, .5, 4.4), 'i terra'); [c.tube([(s * 8, .6, z), (s * 9.4, .5, z)], [.5], 'i terra') for s in (-1, 1) for z in (-3, -1, 1, 3)]; return cut(c)
def keyboard(): c = canvas(30, 30, 0); c.hull((0, 14, 0), slab(8, 3.8, .7), 'i wood'); [(c.tube([(x + 1.4 * np.cos(a), 13.4 + 1.4 * np.sin(a), 1.2) for a in np.linspace(0, 6.283, 9)], [.6], 'i gold'), c.tube([(x, 12, 1.2), (x, 8.6, 1.2)], [.6], 'i gold'), c.tube([(x, 8.8, 1.2), (x + 1.3, 8.8, 1.2)], [.5], 'i gold')) for x in (-5, 0)]; c.blob((5, 13.6, 1.2), .8, 'i iron'); return cut(c)


AXLE = (206, 122)                                                              # an umbrella turns above those that drip
FINDS = {}                                                                     # everything by the road is painted on the map


def wheel(turn):
    """An open umbrella that is turned round to get the snow off."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(8):
        q = np.radians(turn) + i * np.pi / 4; a, b = np.array([np.cos(q), np.sin(q), 0]), np.array([np.cos(q + np.pi / 4), np.sin(q + np.pi / 4), 0])
        c.poly([a * 0, a * 7.6, (a + b) * 3.4, b * 7.6], ('i teal', 'i gold')[i // 2 % 2], normal=(.2, .5, .8), new=True)
    c.blob((0, 0, 1), 1.4, 'i cream'); return c.finish(MATS, front=1)[0]


def dog():
    """He lies in front of the door, once from wall to wall."""
    c = canvas(56, 22, 0); [c.tube([(x, 2.8, 0), (x + 4.4, 2.8, 0)], [2.7], m) for x, m in zip(range(-15, 16, 4), ('i dog', 'i dog', 'i gold', 'i dog', 'i dog', 'i teal', 'i dog', 'i dog'))]; c.blob((-17, 4.6, 1), (3.4, 3.2, 3), 'i dog'); c.tube([(-18, 4, 1.6), (-22.4, 3, 2.4)], [2.2, 1.7], 'i dog'); c.blob((-23.6, 3.6, 2.6), 1.1, 'i dark'); c.tube([(-15.4, 6.4, 2.6), (-14.6, 2.4, 3)], [1.4, 1.7], 'i wood'); c.tube([(18, 3.4, 0), (20.4, 8.6, 0)], [1.1, .7], 'i dog'); c.dot((-18.4, 5.4, 4.4), 1, 1, hexc('141828')); return cut(c)


def front(gap=0):
    """The house door in its frame, with a wreath."""
    c = canvas(36, 48, 0); c.hull((0, 14, 0), slab(10, 14, 1.4), 'i wood'); c.hull((0, 27, 0), disc(1.4, 9.6, 22), 'i wood', R=rot('y', 90)); c.hull((0, 12.6, 1), slab(7.6, 12.6, 1), 'i lamp' if gap else 'i teal'); c.hull((0, 25, 1), disc(1, 7.6, 22), 'i lamp' if gap else 'i teal', R=rot('y', 90))
    if gap: c.hull((-4.4, 14, 4), slab(3.4, 14, .8), 'i teal', R=rot('y', 40))
    else: c.tube([(2.6 * np.cos(a), 22 + 2.6 * np.sin(a), 2.4) for a in np.linspace(0, 6.283, 13)], [1.1], 'i leaf'); c.blob((5.4, 12, 2.4), .9, 'i gold'); c.tube([(0, 2, 2.2), (0, 16, 2.2)], [.3], 'i dark')
    return cut(c)


def paint(open_way=True, over=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((40, 4, 71), (6, 2, 9), (90, 3, 47))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    # snow all round, and it is night
    s.a[:] = pick(('5468a8', '6c80bc', '8c9ccc', 'a8b4dc', 'c4d0ec'), 1.7 + 2.4 * (broad - .5) + 1.6 * (n - .5) + .7 * (fine - .5) + .6 * np.sin((yy + 6 * np.sin(xx / 24)) / 5)); r = np.random.default_rng(5); [s.a.__setitem__((int(r.uniform(0, LAND)), int(r.uniform(0, W))), 1.) for _ in range(170)]
    room = np.zeros((LAND, W), int); [room.__setitem__((yy >= y0) & (yy < y1) & (xx >= x0) & (xx < x1) & (room == 0), i + 1) for i, (x0, y0, x1, y1, _) in enumerate(ROOMS)]; p = [PLACES['ship']]; [p.extend(BEND.get(q, []) + [PLACES[q[1]]]) for q in zip(WAY, WAY[1:])]; path = np.array(curve(p)); D = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0); inside = room > 0
    grow = lambda m, a, b: np.any([np.roll(m, (j, i), (0, 1)) for i in range(-a, a + 1) for j in range(-b, b + 1)], 0); wall = grow(inside, 5, 4); outer = grow(wall, 3, 2) & ~wall; s.a[outer] *= .72; same = np.ones_like(inside)
    for q in (1, 2): same &= (np.roll(room, q, 1) == room) & (np.roll(room, -q, 1) == room) & (np.roll(room, q, 0) == room) & (np.roll(room, -q, 0) == room)
    gap = D < 7.4; body = (wall & ~inside) | (inside & ~same); body &= ~(gap & grow(inside, 3, 3)); fl = wall & ~body
    for i, (x0, y0, x1, y1, k) in enumerate(ROOMS):
        m = fl & ((room == i + 1) | ((room == 0) & (xx >= x0 - 6) & (xx < x1 + 6) & (yy >= y0 - 5) & (yy < y1 + 5))); t = np.random.default_rng(i).random((60, 80)); tile = (np.floor(xx / 6) + np.floor(yy / 5)) % 2; plank = t[(yy // 5).astype(int) % 60, ((xx + 13 * (yy // 5 % 3)) // 26).astype(int) % 80]; v = 1.5 + (.9 * tile if k in ('tiles', 'porch') else .9 * plank) + .7 * (fine - .5) + .7 * (broad - .5); s.a[m] = pick(FLOOR[k], v)[m]
        if k not in ('tiles', 'porch'): e = m & (yy.astype(int) % 5 == 0); s.a[e] *= .90
    # the carpet: one long strip from the first room to the last, and nobody has ever found out who laid it
    q = fl & (D < 6.6); s.a[q] = pick(('5c4884', '7058a0', '886cb8'), 1 + .8 * (fine - .5) + .5 * (n - .5))[q]; q = fl & (D >= 5) & (D < 6.6); s.a[q] = rgb('e8c878') / 255; L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
    if open_way:
        for t in np.arange(5, L[-1], 7): k = int(np.searchsorted(L, t)); x, y = path[min(k, len(path) - 1)]; s.a[(np.abs(xx - x) + np.abs(yy - y) * 1.3 < 2)] = rgb('f8ecc8') / 255
    # walls: light on top, and the side that looks at us is dark
    s.a[body] = pick(('d4b490', 'e4c8a4', 'f4dcb8'), 1.2 + 1.2 * (fine - .5))[body]; face = np.zeros_like(body)
    for j in range(1, 8): f = np.roll(body, j, 0) & ~body & ~face & (yy >= j); s.a[f] = rgb('8c5c5c' if j < 7 else '5c3c48') / 255 * (1 - .05 * j); face |= f
    e = body & ~np.roll(body, 1, 0); s.a[e] = rgb('fff4d8') / 255; e = body & ~np.roll(body, 1, 1); s.a[e] = rgb('fcecc8') / 255; m = fl & ~face & np.roll(face, 2, 0); s.a[m] *= .84
    T = [(32, 178, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 6), .3), (92, 158, stove(), .25), (84, 183, table(), .25), (124, 146, bed_('i plum', 0, True), .25), (184, 146, bed_('i teal', 0, True), .25), (216, 173, bed_('i gold', 0, True), .25), (136, 175, lampost(), .2), (174, 175, lampost(), .2), (150, 148, chair(), .3), (212, 136, pot(), .3), (262, 106, rack(0), .25), (298, 112, rack(3), .25), (294, 138, rack(1), .25), (268, 154, rack(4), .25), (242, 158, bust(), .3), (298, 164, lampost(), .2),
         (224, 78, matt(), 0), (176, 74, pot(), .3), (158, 74, pot(), .3), (190, 101, dog(), .3), (132, 48, keyboard(), 0), (82, 53, front(over), .2), (54, 56, bed_('i pink', 0, True), .25), (56, 84, lampost(), .2), (118, 86, pot(), .3)]
    T += [(x, y, fir(i, k), .3) for i, (x, y, k) in enumerate(((14, 60, 1.), (22, 88, .9), (10, 112, 1.), (30, 122, .8), (60, 118, .9), (88, 114, .8), (20, 26, .8), (176, 38, .9), (204, 28, 1.), (236, 40, .9), (264, 32, 1.), (296, 44, 1.), (282, 66, .8), (308, 78, .9), (252, 60, .7), (262, 192, .8), (300, 194, 1.), (240, 196, .7)))]
    if over:
        d = np.hypot(xx - 86, (yy - 60) * 1.5); q = fl & (d < 17 + 34 * (n - .5)); s.a[q] = s.a[q] * .25 + .75
        T += [(92, 62, (lambda c: (sits(c, lambda x, y, z: np.array([x, y, z], float), .62, 'i leaf', 'i wood', 'i terra', slab), cut(c))[1])(canvas(24, 26, 10)), .2)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    for x, y, r_, k in ((136, 159, 24, .30), (174, 159, 24, .30), (298, 149, 22, .30), (56, 69, 20, .3), (92, 154, 14, .4), (32, 164, 20, .2)): s.glow(x, y, r_, 'ffc060', k)
    if over: s.glow(84, 42, 24, 'e8f4ff', .7)
    return s.a


def cottage(over=False):
    """The house as one sees it from far away, for the star chart: a roof with snow, warm windows, a door."""
    c = canvas(60, 64, 24); c.hull((0, 9, 0), slab(15, 9, 11), 'i terra'); green.roof(c, 0, 18, 0, 18, 14, 13, 'i plum'); green.roof(c, 0, 20.6, 0, 17, 13, 12.4, 'i cream'); c.tube([(9, 24, 0), (9, 36, 0)], [2.4], 'i iron'); c.blob((9, 36.6, 0), (3.4, 1.4, 3.4), 'i cream'); [c.hull((x, 10, 11.2), slab(2.6, 3, .4), 'i lamp') for x in (-9.4, 9.4)]; c.hull((0, 7, 11.4), slab(3.4, 7, .5), 'i lamp' if over else 'i teal'); over and c.hull((-1.6, 7, 12), slab(1.9, 7, .4), 'i teal'); return cut(c)


if __name__ == '__main__':
    from PIL import Image; a = np.concatenate([paint(), paint(True, True)]); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((960, a.shape[0] * 3), 0).save('/tmp/v.png')
