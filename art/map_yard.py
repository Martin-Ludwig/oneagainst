"""The map of The Casting Yard, painted by art/map.py: a round yard with a wall, and in the middle of it the furnace with seven moulds in the sand before it.

paint(open_way, done=0, home=False): done says how many places are done, and so many lamps are on along the wall. home: after the finale both
ships lie in the yard, the furnace is small, and flowers grow in the moulds that nobody needs any more."""
import numpy as np
import map as green, ship
from map import LAND, MATS, W, Map, canvas, curve, done as cut, drum, flower, house, rgb, rock, tree
from map_even import shrunk
from raster import Canvas, crag, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'y slag': (R('2c2030', '4c3848', '745864', 'a08484', 'd0b4a4'), .1), 'y dark': (R('201828', '382c3c', '584454'), .1), 'y brick': (R('54303c', '84504c', 'b47c64', 'dcac88', 'f8d4b0'), .1), 'y roof': (R('283454', '44547c', '6c80a4', '9cb0c8', 'd0dce8'), .2), 'y iron': (R('2c3048', '50566c', '808898', 'b4bcc8', 'e8ecf0'), .3), 'y pine': (R('6c4428', 'a87440', 'dca860', 'f8d898'), .1), 'y hot': (R('f07c28', 'ffb040', 'ffe08c', 'fffbd8'), 'glow'), 'y sand': (R('8c7460', 'c0a080', 'e8ccA4', 'fcecc8'), .1), 'y night': (R('2c3c6c', '4c6498', '7c98c4', 'c0d8ec'), .2), 'y lamp': (R('fcc458', 'fff0a8', 'ffffff'), 'glow'), 'y clay': (R('8c4c34', 'c47c50', 'e8ac78'), .1), 'y deep': (R('123a3a', '1c5044', '2c6c48', '509050', '98c060'), .1), 'y tree': (R('1c4a3c', '2c6c48', '4c9448', '8cbc50', 'd8e078'), .1), 'y leaf': (R('2c6044', '4c9454', '88c860'), .1), 'y rose': (R('c47cb0', 'f0b4d0', 'fff0f4'), .1), 'y gold': (R('c48424', 'f8cc50', 'fff4b0'), .1)}
PLACES = dict(ship=(30, 160), slag=(74, 88), pattern=(160, 48), cooling=(256, 92), furnace=(164, 122))
WAY = ['ship', 'slag', 'pattern', 'cooling', 'furnace']
BEND = {('ship', 'slag'): [(38, 122)], ('slag', 'pattern'): [(108, 62)], ('pattern', 'cooling'): [(218, 58)], ('cooling', 'furnace'): [(246, 132), (206, 144)]}
MOULDS = [(100, 152), (122, 163), (148, 169), (176, 169), (202, 163), (224, 152), (80, 138)]


def slagheap():
    c = canvas(76, 58, 0); r = np.random.default_rng(4)
    for x, y, z, s in ((0, 10, 0, 15), (-17, 6, 3, 11), (17, 6, 2, 12), (-6, 21, -2, 11), (7, 24, -3, 9), (2, 34, -3, 6)): c.hull((x, y, z), crag(int(x) + 40, s, s * .8, s * .8), 'y slag')
    for x, y in ((-12, 10), (4, 16), (12, 9), (-2, 27)): c.tube([(x, y, 14 - y * .2), (x + 2, y - 4, 15 - y * .2)], [.8], 'y hot')
    c.hull((27, 4, 10), drum(4, 3.4, 10, 4.2), 'y iron'); [c.tube([(27 + d, 8, 10), (27 + 2 * d, 14, 10)], [.7], 'y iron') for d in (-1.6, 0, 1.8)]; return cut(c)


def loft():
    """A tall wooden house. One sees shelves through its round window."""
    c = canvas(64, 78, 24); c.hull((0, 16, 0), slab(17, 16, 11), 'y pine'); [c.hull((x, 16, 11.4), slab(.7, 16, .4), 'bark') for x in (-16, -8, 8, 16)]; green.roof(c, 0, 32, 0, 20, 14, 17, 'y roof'); c.blob((0, 27, 12), (7, 7, 1), 'bark'); c.blob((0, 27, 12.8), (5.4, 5.4, 1), 'y lamp'); c.tube([(-5, 27, 14), (5, 27, 14)], [.6], 'bark'); c.tube([(0, 22, 14), (0, 32, 14)], [.6], 'bark')
    c.hull((0, 6, 11.6), slab(4.4, 6, .5), 'bark'); [c.tube([(12 + 3 * i, 0, 16), (9 + 3 * i, 20, 12)], [.7], 'bark') for i in (0, 1)]; [c.tube([(12 - .5 * j, 3.5 * j, 16 - .6 * j), (15 - .5 * j, 3.5 * j, 16 - .6 * j)], [.5], 'bark') for j in range(1, 6)]; return cut(c)


def crane_():
    """The gate, and the crane with his lantern beside it."""
    c = canvas(84, 72, 0); [c.hull((x, 10, 0), slab(4, 10, 4), 'y brick') for x in (-27, -5)]; c.hull((-16, 21, 0), slab(16, 2.4, 4.4), 'y brick'); c.hull((-16, 8, -1), slab(8, 8, .8), 'bark'); [c.blob((x, 25, 0), 2.2, 'y lamp') for x in (-27, -5)]
    c.hull((16, 4, 4), slab(10, 3, 6), 'y night'); [c.blob((x, 2, 10), 2.6, 'y dark') for x in (10, 22)]; c.tube([(20, 7, 4), (20, 34, 4)], [2.2], 'y iron'); c.tube([(20, 34, 4), (24, 46, 4), (12, 51, 4), (5, 47, 5)], [2.2, 2], 'y night'); c.hull((3, 47, 5), slab(5.4, 3.8, 4), 'y night'); c.hull((2, 47, 9), slab(3.6, 2.2, .5), 'y sand'); c.tube([(-3, 45, 5), (-3, 38, 5)], [.6], 'y iron'); c.hull((-3, 33, 5), slab(2.8, 4, 2.8), 'y lamp'); c.hull((-3, 37.6, 5), slab(3.4, .8, 3.4), 'y gold'); return cut(c)


def furnace_(small=False):
    """The furnace in the middle. small: she has let the fire go down."""
    c = canvas(76, 84, 0); c.hull((0, 3, 0), drum(3, 23, 20), 'y iron'); c.hull((0, 22, 0), drum(17, 19, 20, 13), 'y brick'); [c.hull((0, y, 0), drum(1.4, r, 20), 'y iron') for y, r in ((10, 19.4), (30, 15.8), (39, 14.4))]; c.hull((0, 50, 0), drum(12, 8, 16, 6), 'y brick'); c.hull((0, 63, 0), drum(1.6, 8, 16), 'y iron')
    c.blob((0, 17, 16), (10, 10, 3), 'y dark'); c.blob((0, 17 - 2 * small, 18), (8, 8 - 3.6 * small, 3), 'y hot'); small or [c.blob((x, 66 + 3 * i, 0), 3.4 - .6 * i, 'y hot') for i, x in enumerate((0, 1.4, -.6))]; return cut(c)


def mould(empty=True, i=0):
    """A hollow in the sand with a frame of iron. Afterwards it holds flowers."""
    c = canvas(24, 18, 0); c.hull((0, 1.4, 0), slab(9, 1.4, 5.4), 'y iron'); c.hull((0, 2.8, 0), slab(7.8, .4, 4.4), 'y sand'); empty and c.hull((0, 3.2, 0), drum(.3, 5, 14), 'y dark')
    if not empty: [(c.tube([(x, 3, z), (x, 7 + (j + i) % 3, z)], [.7], 'y leaf'), c.blob((x, 8.4 + (j + i) % 3, z), 2, ('y rose', 'y gold', 'y sand')[(i + j) % 3])) for j, (x, z) in enumerate(((-5, 0), (-1, 2), (3, -1), (6, 2)))]
    return cut(c)


def pot(i=0): c = canvas(16, 20, 0); c.hull((0, 3, 0), drum(3, 2.6, 12, 3.8), 'y clay'); [(c.tube([(0, 6, 0), (x, 10 + j, z)], [.6], 'y leaf'), c.blob((x, 11 + j, z), 1.9, ('y rose', 'y gold', 'y sand')[(i + j) % 3])) for j, (x, z) in enumerate(((-2.6, 0), (2.4, 1), (0, 2)))]; return cut(c)
def lamp_(on): c = canvas(10, 26, 0); c.tube([(0, 0, 0), (0, 13, 0)], [.9], 'y iron'); c.blob((0, 15.4, 0), 2.6, 'y lamp' if on else 'y iron'); return cut(c)
def shed(yaw): return house('y brick', 'y roof', yaw, 6)


AXLE = (300, 40)                                                               # above the roof of the little shed
FINDS = {}                                                                     # bucket, form and hollows are painted on the map


def wheel(turn):
    """A fan on the roof of the shed, for whoever works next to a furnace."""
    c = Canvas(28, 28, 14, 14, yaw=12, pitch=6)
    for i in range(4):
        q = np.radians(turn) + i * np.pi / 2; d, k = np.array([np.cos(q), np.sin(q), 0]), np.array([-np.sin(q), np.cos(q), 0])
        c.poly([d * 1.2 - k * .8, d * 7.6 - k * .6, d * 7.6 + k * 2.6, d * 1.6 + k * 1.2], ('y iron', 'y roof')[i % 2], normal=(.2, .5 - .2 * (i % 2), .8), new=True)
    c.blob((0, 0, 1), 1.6, 'y gold'); return c.finish(MATS, front=1)[0]


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def paint(open_way=True, done=0, home=False):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = (noise(LAND, W, *q) for q in ((60, 4, 71), (6, 2, 9), (90, 3, 23))); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('8c7c74', 'a49484', 'bcac94', 'd0c4a8') if not home else ('7c9470', '98b07c', 'b4c890', 'd0dca8'), 1.4 + 2.6 * (broad - .5) + 1.4 * (fine - .5))
    top = yy < 24 + 9 * np.sin(xx / 37 + 1) + 5 * np.sin(xx / 15); s.a[top] = pick(('6c6478', '847c8c', 'a49ca4'), 1 + 1.8 * (broad - .5) + (fine - .5) + .05 * (24 - yy))[top]
    d = np.hypot((xx - 164) / 1.42, (yy - 112) / .80); yard = d < 98; s.a[yard] = pick(('b49c80', 'ccb494', 'e0ccac', 'f0e0c4'), 1.5 + 1.8 * (n - .5) + 1.2 * (fine - .5) + .4 * np.sin(d / 2.2))[yard]
    for q, c in ((101, '54343c'), (99.4, 'b47c64'), (97, '8c5850')): m = (np.abs(d - q) < 1.5) & ((yy < 150) | (np.abs(xx - 164) > 90)); s.a[m] = rgb(c) / 255                               # the wall round it, open towards the ship
    path = way(); D = np.hypot(xx - path[:, 0][:, None, None], (yy - path[:, 1][:, None, None]) * 1.25).min(0)
    for q, c in ((5.8, '7c6458'), (4.4, 'f8ecd0' if open_way else 'b8acA4')): s.a[D < q] = rgb(c) / 255
    for x, y in path[3::5]: s.a[int(y), int(x):int(x) + 2] = rgb('c8a888') / 255
    if not home:                                                              # the channels run from the furnace into the moulds
        for x, y in MOULDS[:6]:
            for t in np.linspace(.12, .92, 70): X, Y = 164 + (x - 164) * t, 126 + (y - 126) * t; s.a[int(Y):int(Y) + 1, int(X):int(X) + 2] = rgb('ffb850' if done >= 3 else '8c6c60') / 255
    T = [(74, 92, slagheap(), .35), (160, 58, loft(), .35), (258, 98, crane_(), .35), (164, 126, furnace_(home), .35)] + [(x, y, mould(not home, i), .3) for i, (x, y) in enumerate(MOULDS)]
    our = shrunk(ship.finish(ship.ship(ship.ALL, turn=0, words=False)), 150, 162, 5); T += [(30, 168, our, .3)] if not home else [(108, 184, our, .3)]
    if home: import agreeable; T += [(222, 184, shrunk(agreeable.finish(agreeable.agreeable(mirror=True, legs=False, open_=False))[:, ::-1], 224, 216, 5), .3)] + [(x, y, pot(i), .3) for i, (x, y) in enumerate(((132, 132), (196, 132), (184, 64), (136, 64), (98, 96), (236, 104), (60, 150), (270, 146), (46, 104)))]
    T += [(x, y, shed(a), .35) for x, y, a in ((22, 62, 26), (298, 150, -26), (300, 52, -24), (206, 40, 24))] + [(x, y, lamp_(done > i or home), .2) for i, (x, y) in enumerate(((104, 74), (208, 72), (228, 128)))]
    T += [(x, y, rock(i, 'y slag', .8), .3) for i, (x, y) in enumerate(((44, 78), (112, 104), (100, 112), (12, 96), (306, 112), (290, 182), (60, 62)))] + [(x, y, tree(i, 'y tree' if home else 'y deep', .7), .3) for i, (x, y) in enumerate(((10, 126), (312, 84), (262, 180), (20, 34), (246, 32), (118, 26), (308, 178), (60, 186)))]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    s.glow(164, 118, 20 if home else 34, 'ff9c40', .26 if home else .5); [s.glow(x, y - 14, 13, 'ffd880', .4) for i, (x, y) in enumerate(((104, 74), (208, 72), (228, 128))) if done > i or home]; return s.a


if __name__ == '__main__':
    from PIL import Image; a = np.concatenate([paint(True, 1), paint(True, 3, True)], 1); Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255)).resize((1280, 392), 0).save('/tmp/v.png')
