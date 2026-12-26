"""Raincoat: a hood, two sleeves and two boots, and nobody in it. It is terribly afraid of getting wet.

town: the same coat on duty, painted in the color of the town, with a badge."""
from bay import BAY
from snow import *

COAT = R('6c4418', 'ac7820', 'e4ac30', 'fcd458', 'fff0a0')
MATS = WINTER | BAY | {'coat': (COAT, .4, .02), 'seam': (R('54300c', '8c5c18', 'c08c28'), .1), 'boot': (R('2c3428', '4c5c3c', '748858', 'a8b880'), .6, .05), 'sole': (R('201c20', '40383c', '645c5c'), .1), 'gap': (R('120c18', '1c1424', '2c2034'), 0), 'look': (R('ffe890', 'fffce0'), 'glow'), 'toggle': (R('5c3828', '94644c', 'ccA078'.lower()), .3)}
TOWN = MATS | {'coat': (R('4c3850', '765f76', '96848f', 'b4a8ac', 'd0ccc4', 'e4ecd8'), .2, .06), 'seam': BAY['deep'], 'boot': BAY['deep']}
SIZE = W, H, OX, OY = 156, 132, 82, 12
REST = BASE | dict(handN=(11, 26, 18), handF=(16, 27, -15), lean=3, town=0)


def draw(p):
    f = Figure(p, SIZE, 1.2); c, at = f.c, f.at; t = p['phase'] * 6.283; sw = p['sway'] + .3 * np.sin(t); town = p['town']
    for s in (-1, 1):
        q = f.leg(s, (0, 12, 6.4 * s), 5, 5, [1.6, 1.6], 'gap'); c.hull(q + (0, 4.6, 0), drum(6, 4.2, 12, 4.9), 'boot'); c.blob(q + (3.6, -.2, 0), (6.6, 3.4, 4.6), 'boot', new=False); c.hull(q + (2.4, -2.6, 0), slab(7, .9, 4.4, 1.2), 'sole'); c.hull(q + (0, 10, 0), drum(.8, 5.4, 12), 'sole')
    def sleeve(s):
        a = at((0, 38, 11 * s)); hand = np.array(p['handN' if s > 0 else 'handF'], float) + f.o; el, hand = ik(a, hand, 12, 12, (-.5, -.8, .5 * s)); d = (hand - el) / (np.linalg.norm(hand - el) + 1e-6); c.tube([a, el, hand], [4.4, 4.6, 5], 'coat'); c.tube([hand - d * .4, hand + d * .6], [5.4], 'seam'); c.blob(hand + d * 5, (1.6, 4.2, 4.2), 'gap', R=np.stack([d, np.cross((0, 0, 1), d), (0, 0, 1)], 1)); return hand, d
    far, _ = sleeve(-1)
    n = 14                                                                                          # the coat: it stands wide open below, and one sees that it is hollow
    c.hull(at((0, 12.4, 0)), drum(.5, 12.6, 16), 'gap', R=f.T)
    for i in range(n):
        a = i * 6.283 / n; ca, sa = np.cos(a), np.sin(a); fl = 1 + .06 * np.sin(3 * a + t); c.tube([at((8.6 * ca, 42, 9.4 * sa)), at((11 * ca, 32, 11.4 * sa)), at((13 * ca * fl - 1.6 * sw, 20, 13.4 * sa * fl)), at((14.6 * ca * fl - 3 * sw, 10.6 + .8 * np.sin(4 * a), 15 * sa * fl))], [3.4, 3.6, 3.8, 3.2], 'coat', new=i in (0, 3))
    c.tube([at((14.8 * np.cos(a) - 3 * sw, 9.2 + .8 * np.sin(4 * a), 15.2 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [1.2], 'seam')
    F0 = f.T @ rot('y', -30); g = lambda y, z, r=13.4: at((0, y, 0)) + F0 @ np.array([r, 0, z], float)
    c.tube([g(38, 0, 12.6), g(26, 0, 15.6), g(12, 0, 17.6)], [1.1], 'seam')
    for y, r in ((34, 14.2), (26, 16.2), (18, 17.4)): c.tube([g(y, -2.6, r), g(y, 2.6, r)], [1.3], 'toggle'); c.tube([g(y, 2.8, r - .4), g(y - .4, 5.4, r - 1.6)], [.6], 'rope')
    for s in (-1, 1): z = 8.4 * s; c.hull(g(21, z, 13.4), slab(.9, 1.2, 4, .4), 'seam', R=F0 @ rot('y', -28 * s))
    if town: c.hull(g(31, -6.6, 13.2), drum(.8, 3, 6), 'tin', R=F0 @ rot('z', 90) @ rot('x', 20)); c.blob(g(31, -6.6, 14.4), (.8, 1.2, 1.2), 'lit')
    hd, F, _ = f.head((0, 0, 0), -26); o = at((1, 50, 0)); h = lambda *v: o + F @ np.array(v, float)
    c.blob(h(-1.4, 1, 0), (12.6, 13.4, 13), 'coat', R=F); c.blob(h(-9, 8.4, 0), (6, 5, 5), 'coat', R=F, new=False); c.tube([h(-11, 10, 0), h(-16, 9 + 2 * sw, 0)], [3, 1], 'coat', new=False)              # the tip of the hood
    c.blob(h(6.6, -.4, 0), (6.8, 9.4, 9.6), 'gap', R=F); c.tube([h(9 - 2.2 * abs(np.sin(a)) + 1.6 * np.sin(a), -.4 + 10.6 * np.sin(a), 10.8 * np.cos(a)) for a in np.linspace(0, 6.283, 31)], [2], 'coat'); c.tube([h(5.6 + 1.2 * np.sin(a), -.4 + 12 * np.sin(a), 12 * np.cos(a)) for a in np.linspace(-.3, 3.44, 21)], [.8], 'seam')
    e = p['eyes']; H_ = dict(shut=(1, 5), wide=(6, 5), fierce=(3, 5)).get(e, (5, 4)); [c.dot(h(13.6, -.6, 4.4 * s), 4 if e != 'shut' else 5, H_[0], (255, 232, 136) if e != 'shut' else (176, 140, 84)) for s in (-1, 1)]
    if e == 'fierce': [c.tube([h(13.4, 2.4, 1.6 * s), h(12.6, 5.2, 7.4 * s)], [1.2], 'gap') for s in (-1, 1)]
    for s in (-1, 1): c.tube([h(9, -9.4, 3 * s), h(11, -15 + sw, (3.4 + .8 * s) * s)], [.6], 'rope'); c.blob(h(11, -16 + sw, (3.4 + .8 * s) * s), 1.3, 'toggle')
    r = np.random.default_rng(4)
    for i in range(9): a, y = r.uniform(-1.4, 1.6), r.uniform(16, 38); c.mark(at(((15.8 - y * .1) * np.cos(a), y, (16 - y * .1) * np.sin(a))), 2, 4)                                                          # drops that it has not noticed yet
    near, d = sleeve(1)
    if p['glow'] > 0: [c.blob(at((24 * np.cos(i * .8 + 2 * p['glow']), 14 + 5 * i, 22 * np.sin(i * .8 + 2 * p['glow']))), 1.1 + .6 * p['glow'], 'white') for i in range(8)]
    if p['sleep'] >= 0: sleepy(c, h(6, 20, 10), p['sleep'])
    return f.finish(TOWN if town else MATS, near, near + d * 5, far, ember=hexc('ffe890'))


def frames(town=0): return moves(REST | dict(town=town), reach=24, top=56, low=16, step=11, jump=16, heavy=1.1)
