"""The map of The Smooth Road, painted by art/map.py: one road for three acts. It climbs to a pass, goes through a mountain and runs down to the edge.

paint(open_way, done=0): as long as nobody has disagreed a grey veil lies over the road (map_even.veil). done says how many of the places
are through with it: 1 gives the pass its colors back, 2 the town as well, 3 all of the road. moored: the white ship lies at the edge. Later places have a shape, but no name."""
import numpy as np
import map as green, ship
from map import LAND, MATS, W, Map, canvas, curve, done as cut, drum, house, rgb, tree
from map_even import shrunk, veil
from raster import Canvas, crag, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'s rock': (R('4c4860', '787488', 'a8a0a4', 'd0c4b8', 'f0e8dc'), .1), 's snow': (R('a8b4cc', 'd8dce8', 'fcf8f4', 'ffffff'), .1), 's stone': (R('7c6c64', 'b09c84', 'dcc8a4', 'fcecc8'), .1), 's door': (R('1c4c50', '34847c', '6cbca8', 'a8e4c8'), .1), 's dark': (R('141830', '242848'), 0), 's tent': (R('8c8898', 'ccc4c4', 'f8f0e0', 'ffffff'), .1),
         's mint': (R('3c7470', '64a898', 'a0dcc4', 'd8fce8'), .1), 's lilac': (R('54407c', '8468b4', 'b498dc', 'dcccf4'), .1), 's gold': (R('6c4424', 'ac7828', 'e4b03c', 'fcdc7c', 'fff8d0'), .3), 's wood': (R('3c2838', '6c4840', 'a07458', 'd0a87c'), .1), 's pine': (R('183c40', '2c645c', '4c9478', '88c49c'), .1), 's skin': (R('b07858', 'f0c8a0'), 0)}
PLACES = dict(ship=(32, 158), queue=(124, 122), town=(224, 128), edge=(278, 72))
WAY = ['ship', 'queue', 'town', 'edge']
BEND = {('ship', 'queue'): [(72, 164), (92, 134)], ('queue', 'town'): [(141, 106), (146, 94), (176, 92), (190, 112)], ('town', 'edge'): [(248, 134), (256, 96)]}
DOOR = (140, 99)                                                               # where the road goes into the mountain
CLEAR = dict(edge=((278, 72, 60), (10, 190, 70), (10, 110, 60), (60, 190, 60), (10, 60, 50), (240, 40, 60), (200, 30, 50), (160, 160, 60), (100, 160, 60), (60, 60, 70), (280, 150, 70), (310, 100, 70), (240, 170, 60)), town=((224, 104, 52), (184, 140, 26), (210, 150, 44), (250, 140, 30)), queue=((128, 112, 54), (142, 56, 56), (84, 132, 30), (172, 122, 28)))


AXLE = (142, 24)                                                               # on the highest of the three peaks


def vane(turn):
    """An arrow on the peak. Somebody in the queue asked it to go first."""
    c = Canvas(28, 28, 14, 14, yaw=0, pitch=26); T = rot('y', turn); g = lambda *v: T @ np.array(v, float); c.tube([g(-8, 0, 0), g(8, 0, 0)], [1], 's wood')
    c.poly([g(11, 0, 0), g(6, 3, 0), g(6, -3, 0)], 's gold', normal=T @ np.array([0, .3, 1.])); c.poly([g(-10, 3, 0), g(-5, 3, 0), g(-5, -3, 0), g(-10, -3, 0)], 's lilac', normal=T @ np.array([0, .3, 1.]))
    c.blob((0, 0, 0), 2, 's gold'); return c.finish(MATS, front=1)[0]


FINDS = dict(birthrock=("......ooo.....", "....ooWWWo....", "...oWWWWWWo...", "..oWWWWYYWWo..", "..oWWWWYYWWWo.", ".oWWkWWWWWWWo.", ".oWWWkkWWWWWWo", ".oWWWWWWWWWWWo", "..ooooooooooo."))


def summit():
    """The mountain with the tunnel in it, and the door that stands open."""
    c = canvas(112, 92, 0)
    for px, py, l, r, f, z in ((-25, 38, -50, 4, -20, -6), (27, 43, -4, 52, 33, -5), (0, 64, -40, 42, 9, 0)):                                       # three peaks, each with a side in the sun and one in the shade
        top, L_, F_, R_ = (np.array(q, float) for q in ((px, py, z), (l, 0, z + 1), (f, 0, z + 5), (r, 0, z + 1))); c.poly([top, L_, F_], 's rock', normal=(-.6, .1, .5)); c.poly([top, F_, R_], 's rock', normal=(.7, .5, .6)); q = lambda e, t: top + (e - top) * t + (0, 0, .5)
        c.poly([top + (0, .6, .5), q(L_, .30), q((L_ + F_) / 2, .22), q(F_, .36)], 's snow', normal=(-.5, .2, .6)); c.poly([top + (0, .6, .5), q(F_, .36), q((R_ + F_) / 2, .22), q(R_, .30)], 's snow', normal=(.7, .6, .6))
    a = np.linspace(0, np.pi, 13); c.poly([(9 * np.cos(t), 9 + 8 * np.sin(t), 11) for t in a] + [(-9, 0, 11), (9, 0, 11)], 's dark', normal=(0, 0, 1)); c.tube([(10, 0, 11.6)] + [(10 * np.cos(t), 9 + 9 * np.sin(t), 11.6) for t in a] + [(-10, 0, 11.6)], [1.8], 's stone'); c.blob((0, 18.6, 12.4), 2.2, 's gold')
    [c.hull((14.6 * s, 7, 13), slab(3.4, 7, .6), 's door', R=rot('y', 24 * s)) for s in (-1, 1)]; return cut(c)


def tent(m, yaw=30): c = canvas(26, 20, yaw); [c.poly([(0, 9, 5), (0, 9, -6), (6.6 * s, 0, -6), (6.6 * s, 0, 5)], m, normal=(.7 * s, .7, .1)) for s in (-1, 1)]; c.poly([(0, 9, 5), (-6.6, 0, 5), (6.6, 0, 5)], m, normal=(0, .2, 1)); c.poly([(0, 6.5, 5.3), (-2.4, 0, 5.3), (2.4, 0, 5.3)], 's dark', normal=(0, 0, 1)); return cut(c)
def linen(): c = canvas(34, 18, 0); [c.tube([(x, 0, 0), (x, 10, 0)], [.7], 's wood') for x in (-12, 12)]; c.tube([(-12, 9.6, 0), (0, 8.4, 0), (12, 9.6, 0)], [.4], 's tent'); [c.hull((x, 5.6, 0), slab(2.2, 2.8, .4), m) for x, m in ((-7.5, 's tent'), (-1.6, 's lilac'), (4, 's mint'), (9, 's tent'))]; return cut(c)
def fir(seed, s=.8): c = canvas(20, 30); c.tube([(0, 0, 0), (0, 4, 0)], [1.1], 's wood'); [c.hull((0, y * s, 0), drum(2.8 * s, r * s, 9, .4), 's pine') for y, r in ((6, 5), (10, 4), (14, 2.8))]; return cut(c)
def someone(m, hat=None): c = canvas(12, 16, 20); c.hull((0, 2.8, 0), drum(2.8, 2.2, 10, 1.5), m); c.blob((0, 7, 0), 2, 's skin'); hat and c.hull((0, 9, 0), drum(.9, 2.2, 10), hat); return cut(c)


def lovely():
    """The second place: five houses, every one like the next, below a hill like a loaf of sugar, and a cake in the middle that is higher than the doors."""
    c = canvas(96, 78, 0); c.hull((0, 27, -16), drum(27, 23, 16, 7), 's snow'); c.blob((0, 53, -16), (7.4, 6, 6), 's snow', new=False)
    for x in (-34, -17, 17, 34): c.hull((x, 6, -2), slab(6, 6, 5), 's tent'); green.roof(c, x, 12, -2, 7.4, 6.6, 6.4, 's lilac'); c.hull((x, 3.4, 3.4), slab(1.7, 3.4, .4), 's mint'); [c.dot((x + d, 8.4, 3.6), 2, 2, hexc('5c84b0')) for d in (-3, 3)]
    for a, b in ((-34, -17), (-17, 0), (0, 17), (17, 34)): p = [(a + (b - a) * t, 20 - 4 * np.sin(np.pi * t), 5) for t in np.linspace(0, 1, 7)]; c.tube(p, [.4], 's tent'); [c.blob(q, 1.3, ('s gold', 's mint', 's lilac')[i % 3]) for i, q in enumerate(p[1:-1])]
    for i in range(4): c.hull((.5 * (-1) ** i, 2.4 + 4.2 * i, 6), drum(2.1, 7.4 - 1.4 * i, 14), ('s gold', 's tent', 's mint', 's tent')[i])
    c.blob((0, 19, 6), 1.8, 's wood'); return cut(c)


def landing(moored=False):
    """The third place, at the very edge: two posts and nobody between them. moored: both ships lie there, and the line runs over to the white one."""
    c = canvas(58, 34, 0); moored and c.tube([(13, 11, 5), (20, 8, 6), (28, 12, 6)], [.7], 's wood'); c.hull((0, 1, 0), slab(20, 1, 8), 's wood'); [c.hull((x, 6, 5), drum(6, 2, 10, 1.7), 's wood') for x in (-13, 13)]; [c.hull((x, 12.4, 5), drum(.8, 2.8, 10), 's gold') for x in (-13, 13)]; return cut(c)


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, done=0, moored=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((60, 4, 71), (6, 2, 9), (90, 3, 23))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('6ca070', '88b87c', 'a8d08c', 'c8e4a4'), 1.5 + 2.8 * (broad - .5) + 1.5 * (fine - .5))
    top = yy < 34 + 9 * np.sin(xx / 41 + 1) + 6 * np.sin(xx / 17); s.a[top] = pick(('8c94a8', 'a8b0bc', 'c8ccd0'), 1 + 1.8 * (broad - .5) + (fine - .5) + .05 * (34 - yy))[top]
    sea = xx > 296 + 9 * np.sin(yy / 23) + 4 * np.sin(yy / 9); s.a[sea] = pick(('7cb0d0', '9cc8dc', 'c0e0ec', 'e4f4f8'), 1.4 + 2 * (n - .5) + .8 * np.sin(yy / 7 + 3 * n))[sea]; e = sea & ~np.roll(sea, 3, 1); s.a[e] = rgb('7c7060') / 255                         # behind the edge there is only sky
    path = way(); D = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0)
    for q, c in ((6.4, '6c6458'), (5, 'f4e4bc' if open_way else 'b8b0b0')): s.a[D < q] = rgb(c) / 255
    for x, y in path[3::5]: s.a[int(y), int(x):int(x) + 2] = rgb('ccb088') / 255
    T = [(142, 101, summit(), .35), (224, 122, lovely(), .35), (278, 74, landing(moored), .3), (31, 168, shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5), .3)]
    if moored: import agreeable; T += [(301, 70, shrunk(agreeable.finish(agreeable.agreeable(mirror=True, legs=False, open_=False))[:, ::-1], 224, 216, 7), .2)]
    T += [(x, y, tent(m, a), .35) for x, y, m, a in ((96, 118, 's mint', 30), (78, 142, 's tent', 34), (112, 146, 's lilac', -28), (54, 150, 's mint', 26))] + [(104, 132, linen(), .3)]
    line = path[(path[:, 0] < 134) & (path[:, 0] > 66)][::4] if not done else [(x, y) for q in ((184, 106), (188, 114), (176, 112), (170, 126), (160, 134), (178, 132), (152, 122)) for x, y in (q, q)]                 # afterwards they are all on the other side
    T += [(x + 1, y + 1, someone(('s lilac', 's gold', 's mint', 's tent')[i % 4], (None, 's wood', 's gold')[i % 3]), .3) for i, (x, y) in enumerate(line[::2])]
    T += [(x, y, fir(i), .3) for i, (x, y) in enumerate(((22, 60), (40, 52), (58, 66), (74, 54), (18, 92), (40, 98), (190, 52), (206, 62), (228, 50), (250, 58), (62, 92), (188, 74)))] + [(x, y, tree(i, 'leaf', .8), .3) for i, (x, y) in enumerate(((14, 120), (30, 126), (150, 160), (170, 172), (192, 164), (236, 170), (262, 158), (280, 172), (132, 176), (270, 122), (176, 142), (246, 160)))]
    T += [(x, y, house('s tent', 's lilac', a, 4.6), .35) for x, y, a in ((184, 152, 30), (238, 152, -28), (208, 158, 26))]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    clear = np.clip((8 - D) / 2, 0, 1) * (xx < 60)
    for x, y, q in ((32, 154, 32),) + tuple(p for k in ('queue', 'town', 'edge')[:done] for p in CLEAR[k]): clear = np.maximum(clear, np.clip(3.4 - 2.8 * np.hypot(xx - x, (yy - y) * 1.1) / q, 0, 1))
    return veil(s.a, clear)
