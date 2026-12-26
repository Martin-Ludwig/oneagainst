"""The map of Yesterday, painted by art/map.py: four postcards on a sheet of blotting paper, each with the light of its own hour, and one
trail of silver that somebody has drawn from card to card.

paint(open_way, over=False): afterwards it has rained on the cards. The colours have run, but the places are still there, the clock says six,
and the trail ends at the table."""
import numpy as np
import map as green, map_bay as bay, map_guffaw as fair
from map import LAND, MATS, W, Map, canvas, curve, done, drum, house, rgb, tree
from raster import Canvas, hexc, rot, slab
from scene import noise

R = lambda *c: [hexc(x) for x in c]
MATS |= {'y wall': (R('7c5c5c', 'b48c74', 'e8c498', 'fce8c4', 'fffaec'), .1), 'y butter': (R('78503c', 'b88448', 'ecbc64', 'fcdc94', 'fff4d0'), .1), 'y mint': (R('2c5c64', '509088', '94c8ac', 'd0ecd0', 'f4fff4'), .1), 'y tile': (R('302850', '50447c', '7c6ca4', 'a898c8', 'd4c8e8'), .15), 'y teal': (R('143c4c', '24606c', '408c90', '7cc0b4', 'c4ecdc'), .15),
         'y wood': (R('3c2438', '70444c', 'a87058', 'd8a474', 'f8d8ac'), .1), 'y iron': (R('1c1c3c', '343c60', '586488', '8c9cb8', 'd0dcec'), .2), 'y gold': (R('6c4024', 'ac7428', 'e4ac38', 'fcdc74', 'fff8cc'), .3), 'y pearl': (R('6c5c84', 'a890ac', 'd8c0cc', 'f4e4e0', 'ffffff'), .3), 'y leaf': (R('1c4c40', '34784c', '64a854', 'a4d068', 'e4f09c'), .1), 'y sand': (R('8c6848', 'bc9058', 'e4bc7c', 'f8dca4', 'fff4d4'), .1), 'y navy': (R('142458', '204090', '3468c4', '74a4e8', 'd0e8ff'), .2)}
PLACES = dict(ship=(26, 166), stop=(86, 126), lane=(82, 76), noon=(204, 74), supper=(238, 148), closing=(150, 150))
WAY = ['ship', 'stop', 'lane', 'noon', 'supper', 'closing']
BEND = {('ship', 'stop'): [(52, 146)], ('stop', 'lane'): [(66, 104)], ('lane', 'noon'): [(142, 88)], ('noon', 'supper'): [(262, 104)], ('supper', 'closing'): [(194, 160)]}
CARDS = dict(lane=(84, 62, 58, 35, -4), noon=(222, 58, 64, 36, 3), supper=(240, 144, 56, 35, -3), closing=(152, 146, 32, 32, 3))        # middle, half of width and height, how it lies


def gate():
    """An arch of two pillars. Who goes through comes out as old as then, so behind it is only light."""
    c = canvas(40, 44, 14)
    for x in (-10, 10): c.hull((x, 1.6, 0), slab(3.8, 1.6, 3.8), 'stone'); c.hull((x, 11, 0), slab(2.8, 10, 2.8, .5), 'y pearl'); c.hull((x, 21.6, 0), slab(3.6, 1, 3.6), 'stone')
    c.tube([(10 * np.cos(a), 22 + 9 * np.sin(a), 0) for a in np.linspace(0, np.pi, 17)], [2.4], 'y pearl'); c.blob((0, 32, 0), 3, 'y gold'); c.hull((0, 24, 2.4), slab(8, 2.4, .6), 'y wood')
    for i in range(6): c.poly([(-7 + 2.4 * i, .4, 1), (-4.6 + 2.4 * i, .4, 1), (-4.6 + 2.4 * i, 21, 0), (-7 + 2.4 * i, 21, 0)], 'lamp', normal=(0, 0, 1), new=i == 0)
    return done(c)


def stop():
    """The bus stop: a post with a round sign, a bench, and somebody small on it, whose feet do not reach the ground."""
    c = canvas(36, 34, 18); c.tube([(-8, 0, 0), (-8, 22, 0)], [.8], 'y iron'); c.hull((-8, 23, 0), drum(.7, 4, 14), 'y gold', R=rot('x', 90)); c.hull((-8, 23, .9), drum(.4, 2.4, 12), 'y wall', R=rot('x', 90)); c.hull((-8, 15.6, .8), slab(2.2, 2.6, .4), 'y wall')
    [c.tube([(x, 0, 0), (x, 4.4, 0)], [.7], 'y iron') for x in (0, 10)]; c.hull((5, 5, 0), slab(7, .7, 2.4), 'y wood'); c.hull((5, 9, -2.4), slab(7, 1.2, .5), 'y wood'); return done(c)


def table(free=True):
    """The round table with its chairs. One chair stands empty and a little way off."""
    c = canvas(48, 34, 0)
    ch = lambda a, m: (c.hull((14 * np.cos(a), 3, 10.4 * np.sin(a)), slab(1.6, .5, 1.6), m), c.hull((15 * np.cos(a), 5.4, 11.6 * np.sin(a)), slab(1.6, 2.4, .5), m, R=rot('y', 90 - np.degrees(a))))
    A = np.arange(11) * 2 * np.pi / 11 + .3; [ch(a, ('y wood', 'y teal', 'y gold', 'y tile')[i % 4]) for i, a in enumerate(A) if np.sin(a) < 0]; c.tube([(0, 0, 0), (0, 5, 0)], [2], 'y wood'); c.hull((0, 5.4, 0), drum(.8, 11, 26), 'y wood'); [c.blob((7.6 * np.cos(a), 6.6, 7 * np.sin(a)), (1.4, .5, 1.4), 'y wall') for a in A]; c.hull((0, 7.4, 0), drum(1.4, 2.6, 12, 3), 'y gold')
    for i, a in enumerate(A):
        if np.sin(a) >= 0 and (free or i != 2): ch(a, ('y wood', 'y teal', 'y gold', 'y tile')[i % 4])
    return done(c)


def office(six=False):
    """The post office with its shell instead of a gable, and the clock that everybody here goes by."""
    c = canvas(66, 66, 14); c.hull((0, 7, 0), slab(19, 7, 7), 'y butter'); green.roof(c, 0, 14, 0, 20, 8, 5, 'y teal'); c.hull((0, 14, 1), slab(8, 14, 7.4), 'y wall'); c.hull((0, 28.6, 1), slab(9, .9, 8.4), 'y pearl')
    for i in range(3): r = 8.4 - 2.7 * i; c.tube([(r * np.cos(a), 29.4 + r * np.sin(a), 6 + i) for a in np.linspace(0, np.pi, 13)], [1.5], 'y pearl' if i % 2 == 0 else 'y tile')
    c.hull((0, 21, 8.8), drum(.6, 5.4, 18), 'y gold', R=rot('x', 90)); c.hull((0, 21, 9.6), drum(.5, 4.4, 18), 'y wall', R=rot('x', 90)); a = np.pi / 6 * (6 if six else 5.92); b = 0 if six else np.pi / 30 * 55; c.tube([(0, 21, 10.6), (2.4 * np.sin(a), 21 + 2.4 * np.cos(a), 10.6)], [.6], 'y iron'); c.tube([(0, 21, 10.6), (3.6 * np.sin(b), 21 + 3.6 * np.cos(b), 10.6)], [.4], 'y iron')
    c.hull((0, 5, 8.8), slab(3, 5, .5), 'y teal'); [c.hull((x, 7, 7.4), slab(1.6, 2.8, .4), 'lamp') for x in (-15, -11, 11, 15)]; c.hull((0, 11.6, 9), slab(4.6, 1.2, .5), 'y iron'); return done(c)


def lantern(): c = canvas(12, 24, 0); c.tube([(0, 0, 0), (0, 13, 0)], [.7], 'y iron'); c.hull((0, 15, 0), drum(1.8, 1.4, 8, 2), 'lamp'); c.hull((0, 17.6, 0), drum(.8, 2.4, 8, .6), 'y iron'); return done(c)


def castle(): c = canvas(26, 22, 10); [c.hull((x, h / 2, 0), drum(h / 2, 2.4, 10, 2), 'y sand') for x, h in ((-5, 7), (5, 7), (0, 10))]; c.hull((0, 2, 1), slab(5, 2, 1.4), 'y sand'); c.tube([(0, 10, 0), (0, 15, 0)], [.5], 'y wood'); c.poly([(0, 15, 0), (4, 13.6, 0), (0, 12.4, 0)], 'y mint', normal=(0, .2, 1)); return done(c)


def hut(m): c = canvas(18, 24, 18); [c.hull((-3 + 1.5 * i, 5, 0), slab(.75, 5, 3.4), m if i % 2 else 'y pearl') for i in range(5)]; green.roof(c, 0, 10, 0, 4.4, 4.4, 4, m); c.hull((0, 3.6, 3.6), slab(1.3, 3.4, .4), m); return done(c)


def pillar(): c = canvas(14, 20, 14); c.hull((0, 5, 0), drum(5, 2.2, 12), 'y gold'); c.hull((0, 10.6, 0), drum(.8, 2.8, 12, 1.6), 'y gold'); c.hull((0, 7.6, 2.2), slab(1.4, .4, .4), 'y iron'); return done(c)


AXLE = (276, 40)                                                                     # the big wheel turns here as well, in those days it still did


def wheel(turn): return fair.wheel(turn + 20)


FINDS = dict(timetable=("..oooooooooo..", "..oBBBBBBBBo..", "..oWWWWWWWWo..", "..oWkkWWkkWo..", "..oWWWWWWWWo..", "..oWkkWWkkWo..", "..oWWWWWWWWo..", "..oooooooooo..", "......oo......", "......oo......", ".....oooo....."),
             flag=("......oo......", "......oYYo....", "......oYYYYo..", "......oYYo....", "......oo......", "....oooooo....", "...oGGGGGGo...", "...oGGooGGo...", "..oGGGooGGGo..", ".oGGGGGGGGGGo.", ".oooooooooooo."),
             freshpaint=("..oooooooooo..", "..oWWWWWWWWo..", "..oWkkkkkkWo..", "..oWWWWWWWWo..", "..oWkkkkWWWo..", "..oWWWWWWWWo..", "..oooooooooo..", "...oo....oo...", "...oo....oo...", "...oo....oo...", ".............."))


def way(): p = [PLACES['ship']]; [p.extend(BEND.get(k, []) + [PLACES[k[1]]]) for k in zip(WAY, WAY[1:])]; return curve(p)


def local(name, yy, xx):
    """Where a point lies on a card: -1 to 1 from edge to edge, and the same in pixels."""
    cx, cy, w, h, t = CARDS[name]; t = np.radians(t); u, v = (xx - cx) * np.cos(t) + (yy - cy) * np.sin(t), -(xx - cx) * np.sin(t) + (yy - cy) * np.cos(t); return u, v, w, h


def paint(open_way=True, over=False, trail=True):
    yy, xx = np.mgrid[0:LAND, 0:W].astype(float); s = Map(); n, fine, broad = noise(LAND, W, 60, 4, 81), noise(LAND, W, 6, 2, 9), noise(LAND, W, 100, 3, 33); pick = lambda pal, v: np.array([rgb(c) for c in pal], float)[np.clip(np.asarray(v).astype(int), 0, len(pal) - 1)] / 255
    s.a[:] = pick(('d0b8b0', 'dcc8bc', 'e8d8c8', 'f0e4d4'), 1.6 + 1.6 * (broad - .5) + 1.6 * (fine - .5)); r = np.random.default_rng(5)
    for i in range(26):                                                                                                             # blotting paper: old ink that has soaked in, most of it as lines that nobody can read any more
        x, y, l = r.uniform(4, 316), r.uniform(28, 190), r.uniform(10, 34)
        for k in range(3): m = (np.abs(yy - y - 5 * k - 1.3 * np.sin(xx * 1.1 + 7 * i + k)) < .8) & (xx > x) & (xx < x + l * (1 - .22 * k)) & (np.sin(xx * .7 + i + 3 * k) > -.7); s.a[m] = s.a[m] * .84 + rgb('8c88b4') / 255 * .14
    for x, y, q in ((20, 108, 13), (300, 108, 9), (106, 186, 8), (300, 186, 12)): d = np.hypot(xx - x, yy - y) / q + .5 * (n - .5); m = d < 1; s.a[m] = s.a[m] * .72 + rgb('7c84bc') / 255 * .24; m = (d > .86) & (d < 1); s.a[m] *= .86

    for name in CARDS:
        u, v, w, h = local(name, yy, xx); q = np.maximum(np.abs(u) - w, np.abs(v) - h); u2, v2, *_ = local(name, yy - 3, xx + 2); m = np.maximum(np.abs(u2) - w, np.abs(v2) - h) < 0; s.a[m] *= .66
        edge = 1.1 * np.abs(np.sin(np.where(np.abs(u) - w > np.abs(v) - h, v, u) * .62)); on = q < -edge; s.a[on] = rgb('fffaec') / 255; m = on & (q > -edge - 1); s.a[m] = rgb('d8c4b8') / 255; pic = q < -4.4; T = 1.4 + 2 * (fine - .5) + 1.4 * (broad - .5)
        if name == 'lane':
            s.a[pic] = pick(('6ca458', '8cc064', 'b4d878', 'd8ec94'), T + .3)[pic]; sea = pic & (v < -20 + 2 * np.sin(u / 9)); s.a[sea] = pick(('3c94c8', '64b8dc', 'a4dcec'), T - .1)[sea]; m = pic & (np.abs(v + 20 - 2 * np.sin(u / 9)) < 1); s.a[m] = rgb('fff8dc') / 255
            road = pic & (np.abs(u + 2) < 9 + .30 * (v + 20)) & (v > -19); s.a[road] = pick(('d0a884', 'e8c898', 'f8e0b4'), 1.2 + np.sin(np.floor(u / 4) * 5 + np.floor(v / 3) * 9) * .8 + fine - .5)[road]; m = pic & (np.abs(np.abs(u + 2) - 9 - .30 * (v + 20)) < .9) & (v > -19); s.a[m] = rgb('fff4d0') / 255
        elif name == 'noon':
            s.a[pic] = pick(('e0b070', 'f0c888', 'fce0a8', 'fff0c8'), T + .2)[pic]; e = v + 2 - 5 * np.sin(u / 21) ; sea = pic & (e < 0); s.a[sea] = pick(('74dcec', '34b0e8', '1c80dc', '1458b8'), np.clip(-e / 8 + (fine - .5), 0, 3.9))[sea]
            for i in range(5): m = pic & (np.abs(e + 1 + 6 * i - 1.4 * np.sin(u / 3.2) ** 2) < .7) & (np.sin(u / 3.2) > -.2 if i else True); s.a[m] = rgb('ffffff') / 255
            head = pic & (u < -30 + 5 * np.sin(v / 5)) & (v < 0 - .3 * (u + 60)) & (v < 4); s.a[head] = pick(('5ca060', '80c06c', 'acd880'), T)[head]
        elif name == 'supper':
            s.a[pic] = pick(('544478', '6c5488', '886c94', 'a4849c'), T + .3)[pic]; d = np.hypot(u + 2, (v - 4) * 1.5); yard = pic & (d < 36); s.a[yard] = pick(('8c6480', 'b0808c', 'd4a490', 'f0c898'), 3.4 - d / 11 + .9 * np.sin(np.floor(d / 4) * 11 + np.floor(np.arctan2(v - 4, u + 2) * np.maximum(np.floor(d / 4), 1) * 1.1) * 7))[yard]
        else:
            s.a[pic] = pick(('b87c84', 'd89c88', 'f0bc90', 'fcd8a4'), T + .4 + .8 * np.sin(np.floor(u / 4 + .5 * (np.floor(v / 3) % 2)) * 5 + np.floor(v / 3) * 9))[pic]
    for x, y, t in ((139, 36, 40), (288, 96, -38), (30, 96, -40), (120, 182, 38)):                                                    # strips of tape hold the cards
        a = np.radians(t); u, v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a), -(xx - x) * np.sin(a) + (yy - y) * np.cos(a); m = (np.abs(u) < 11 + (np.floor(v) % 2)) & (np.abs(v) < 4); s.a[m] = s.a[m] * .45 + rgb('f8e8a0') / 255 * .5; m &= np.abs(v) > 3; s.a[m] *= .92

    way_ = way(); D = np.hypot(xx - way_[:, 0][:, None, None], (yy - way_[:, 1][:, None, None]) * 1.25).min(0)
    for q, c in ((5.4, '6c5c84'), (4., 'f0f4ff' if open_way else 'b8b0c0')) if trail else (): s.a[D < q] = rgb(c) / 255
    for i, (x, y) in enumerate(way_[4::7] if trail else ()): s.a[int(y), int(x):int(x) + 2] = rgb(('a8b4dc', 'ffffff', 'c8c0e8')[i % 3]) / 255
    import ship
    img = ship.finish(ship.ship(ship.ORDER, turn=0, words=False)); im = green.Image.fromarray(img).resize((img.shape[1] // 5, img.shape[0] // 5), green.Image.BOX); a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); m = a[..., 3] > 0; rim = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[rim, :3] = hexc('2c2440')
    T = [(26, 170, (a, 30, (176 - 14) // 5), .3), (52, 148, gate(), .3), (92, 124, stop(), .3)]; H = lambda w, t, y=28, l='lamp': house(w, t, y, 5, l)
    T += [(x, y, H(w, t, q), .35) for x, y, w, t, q in ((60, 58, 'y butter', 'y tile', 40), (52, 72, 'y mint', 'y teal', 40), (44, 88, 'y wall', 'y tile', 40), (102, 54, 'y wall', 'y teal', -40), (110, 68, 'y butter', 'y tile', -40), (120, 82, 'y mint', 'y tile', -40))] + [(x, y, tree(i, 'y leaf', .8), .3) for i, (x, y) in enumerate(((40, 62), (34, 78), (126, 56), (134, 70), (74, 90), (98, 90)))]
    T += [(176, 50, bay.lighthouse(-.9, None), .3), (188, 46, H('y wall', 'y navy'), .2), (168, 64, H('y pearl', 'y navy'), .2), (186, 60, H('y wall', 'y navy'), .2), (226, 52, bay.boat(), 0), (262, 54, fair.tent(.42), .1), (250, 82, hut('y navy'), .3), (262, 84, hut('y teal'), .3), (274, 86, hut('y gold'), .3), (224, 84, castle(), .3), (238, 76, castle(), .3), (276, 60, fair.legs(), .1)]
    T += [(x, y, H(w, t, q), .4) for x, y, w, t, q in ((206, 134, 'y butter', 'y tile', 30), (222, 128, 'y wall', 'y teal', 20), (258, 126, 'y wall', 'y tile', -20), (274, 132, 'y butter', 'y teal', -30), (284, 148, 'y mint', 'y tile', -40), (196, 150, 'y mint', 'y tile', 40))] + [(214, 164, lantern(), .2), (268, 164, lantern(), .2), (240, 130, lantern(), .2), (240, 152, table(not over), .4)]
    T += [(152, 144, office(over), .4), (132, 162, pillar(), .3), (174, 162, lantern(), .2), (130, 134, tree(4, 'y leaf', .7), .3), (176, 136, tree(5, 'y leaf', .7), .3)]
    for x, y, t, k in sorted(T, key=lambda t: t[1]): s.put(t, x, y, k)
    w = fair.wheel(20); x, y = AXLE[0] - 14, AXLE[1] - 14; k = w[..., 3] > 0; s.a[y:y + 28, x:x + 28][k] = w[..., :3][k] / 255
    for x, y in ((214, 150), (268, 150), (240, 116), (206, 130), (274, 128)): s.glow(x, y, 15, 'ffc864', .34)
    s.glow(240, 146, 30, 'ffd888', .22); s.glow(150, 134, 26, 'ffd888', .14); s.glow(52, 134, 16, 'fff4d0', .30)
    if over and trail:                                                                                                               # rain: the colours run a few pixels and here and there the paper comes through
        run = np.clip((noise(3, W, 14, 2, 5)[1] - .42) * 34, 0, 9).astype(int); keep = s.a.copy(); inside = np.zeros((LAND, W), bool)
        for name in CARDS: u, v, w, h = local(name, yy, xx); inside |= np.maximum(np.abs(u) - w, np.abs(v) - h) < -4
        wet = paint(open_way, False, False); a = wet.copy()
        for x in range(W): a[run[x]:, x] = wet[:LAND - run[x], x]
        t = np.clip((noise(LAND, W, 34, 4, 21) - .50) * 9, 0, .80); a = a * (1 - t[..., None]) + rgb('f8f4e8') / 255 * t[..., None]; stay = np.zeros((LAND, W))
        for x, y, q in ((240, 142, 26), (152, 128, 26)): stay = np.maximum(stay, np.clip(1.6 - np.hypot(xx - x, (yy - y) * 1.1) / q, 0, 1))                                      # the table and the clock stay as they are
        stay = np.maximum(stay, D < 5.4)[..., None]; s.a = np.where(inside[..., None], a * (1 - stay) + keep * stay, s.a)
    return s.a
