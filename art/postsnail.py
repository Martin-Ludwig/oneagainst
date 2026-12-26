"""Postmaster Snail: a house with a postman's cap on. One hardly sees who carries it. lick wets a stamp, 0 to 1.

For his own act he fights with what his house can do. trail: wet or dry, boom: the arm below the roof and what hangs from it, box: a delivery that he fetches,
hide: he goes into his house, door: how far it is open, cap: on, off or none, warm: without snow."""
from snow import *

MATS = WINTER | {'slime': (R('4c4468', '74688c', 'a094b4', 'd0c4d8', 'fcf4ff'), .7, .02), 'tile': (R('2c3464', '445490', '6c80b8', 'a0b4dc', 'dce8f8'), .3, .05), 'plaster': (R('7c6064', 'b89c8c', 'e8d4b0', 'fff4d4'), .1, .08),
    'wettrail': (R('5c78b0', '8cb4dc', 'c4e4f8', 'f4feff', 'ffffff'), .9, .1), 'drytrail': (R('2c2438', '443850', '5c4c60', '786878'), 0, 0), 'gleam': (R('a4dcf8', 'dcf6ff', 'ffffff'), 'glow'), 'spark': (R('ffffff', 'ffffff'), 'glow'), 'crack': (R('100c18', '181020'), 0, 0), 'dullslime': (R('3c3650', '5c5470', '7c7490', '9c94ac', 'bcb4c8'), .1, .0), 'beam': (R('3c2430', '744440', 'b07c58', 'dcb484'), .15, .05), 'sack': (R('4c3c2c', '846848', 'b89868', 'e0c890', 'fff0c8'), .05, .06), 'kraft': (R('54341c', '80502c', 'ac7840', 'd09c5c', 'f0cc90'), .05, .08), 'string': (R('d8c8a8', 'f4e8c8', 'ffffff'), 0, .1)}
SIGNS = dict(august=['  o  ', 'o   o', ' ooo ', 'ooooo', ' ooo ', 'o   o', '  o  '], laugh=['o     o', 'ooooooo', 'o ooo o', ' ooooo ', '  ooo  '], blue=['       ', ' oo   o', 'o  o o ', '    o  ', ' oo   o', 'o  o o ', '    o  '])
SIZE = W, H, OX, OY = 216, 176, 124, 14


def entrance(c, q, T, p):
    """His own door from outside, with the bell that nobody has ever rung. ring: how far the bell swings."""
    a = p['door']; D = T @ rot('y', 84 * a); hinge = q(24.6, 11, -6.4); v = lambda x, y, z: hinge + D @ np.array([x, y, z], float); c.hull(q(24.2, 11), slab(.8, 11.4, 8, .6), 'edge', R=T); c.hull(q(24.8, 11), slab(.6, 10, 6.4, .4), 'void', R=T)
    if a > .05:                                                    # two eyes in the dark, one above the other, because the crack is that narrow
        for i, (y, z) in enumerate(((15, 2.2), (9.6, 3.6))): e = q(26.4, y, z); c.blob(e, (1.4, 2.8, 2.6), 'white', R=T); eye(c, e + T @ np.array([1.6, 0, 0]), 'tired', 2, 3)
    c.hull(v(1, 0, 6.4), slab(.8, 10, 6.2, .8), 'post', R=D); [c.hull(v(1.9, y, 6.4), slab(.3, 3.4, 4.2, .2), 'edge', R=D) for y in (5, -5)]; c.hull(v(2.2, 0, 6.4), slab(.4, 1, 3, .2), 'brass', R=D); c.blob(v(2.6, 0, 11), 1.2, 'brass')
    b = q(27, 22, 12.6); u = p.get('ring', 0); S = T @ rot('x', 34 * u); g = lambda x, y, z=0: b + S @ np.array([x, y, z], float); c.tube([q(24, 26, 12.6), q(28, 26.4, 12.6), b + (0, 3, 0)], [1.1], 'soot'); c.hull(g(0, -1.4), drum(2.8, 4, 16, 1.8), 'brass', R=S); c.hull(g(0, -4.6), drum(.7, 4.8, 16), 'brass', R=S); c.blob(g(0, -7), 1.6, 'soot'); c.tube([g(0, -7), g(0, -15)], [.7], 'string'); c.blob(g(0, -16), 1.6, 'aqua')
    if u: [c.tube([b + T @ np.array([2, -2 + 9 * np.sin(w), 9 * np.cos(w)]), b + T @ np.array([2, -2 + 13 * np.sin(w), 13 * np.cos(w)])], [.8], 'air') for w in (-.6, 0, .6, 2.5, 3.1, 3.7)]


def crane(c, q, T, p):
    """A beam below the roof, as on old store houses. boom: its angle, tool: stamp or sack, low: how far the rope runs out."""
    a = np.radians(p['boom']); o = q(20, 33, 0); e = o + T @ np.array([50 * np.cos(a), 50 * np.sin(a), 0]); c.hull(q(15, 32), slab(8, 5, 6, 1), 'plaster', R=T); c.hull(q(23.4, 32), slab(.6, 3.6, 4, .3), 'void', R=T); c.tube([q(12, 33), o, e], [2.4, 2.2], 'beam'); c.blob(e, (3, 3, 2.4), 'brass'); c.tube([q(20, 42), e], [.7], 'string')
    S = T @ rot('z', p.get('swing', 0)); g = lambda x, y, z=0: e + S @ np.array([x, y, z], float); l = p.get('low', 8); c.tube([e, g(0, -l)], [.8], 'string')
    if p.get('tool', 'stamp') == 'stamp':
        c.blob(g(0, -l - 2), 3.8, 'wood'); c.tube([g(0, -l - 4), g(0, -l - 10)], [2.2, 3], 'wood'); c.hull(g(0, -l - 12), drum(2, 9.6, 18), 'wood', R=S); c.hull(g(0, -l - 14.6), drum(1, 9, 18), 'aqua', R=S)
    else:
        c.blob(g(0, -l - 12), (11, 11.6, 10.4), 'sack', R=S); c.blob(g(1, -l - 17), (12, 7.6, 11), 'sack', R=S, new=False); c.tube([g(0, -l - 1), g(0, -l - 4)], [4.6, 3], 'sack'); c.tube([g(4 * np.cos(w), -l - 3.6, 4 * np.sin(w)) for w in np.linspace(0, 6.283, 11)], [.9], 'string')
        [c.hull(g(x, -l + y, z), slab(3.4, 2.6, .4, .1), m, R=S @ rot('z', r)) for x, y, z, r, m in ((-2, 1.6, 1, 24, 'white'), (2.4, 2.4, -1, -18, 'aqua'), (.4, 3, 2, 4, 'white'))]; k = c.toward(11); [c.mark(g(x, -l - 13 + y) + k, hexc('5c4428'), 3) for x, y in ((-3, 2), (-2, 2), (-1, 2), (0, 2), (1, 2), (2, 2), (-3, -2), (-3, -1), (-3, 0), (-3, 1), (2, -2), (2, -1), (2, 0), (2, 1), (-2, -2), (-1, -2), (0, -2), (1, -2), (-2, 1), (-1, 0), (0, 0), (1, 1))]


def parcel(c, o, T, kind):
    """One delivery out of his house. A sign says which: august, laugh or blue."""
    K = np.linalg.inv(c.V @ c.world); c.hull(o, slab(9, 7.6, 8, .8), 'kraft', R=T); c.tube([o + T @ np.array(v, float) for v in ((9.3, 0, 8.3), (-9.3, 0, 8.3))], [.7], 'string'); [c.tube([o + T @ np.array(v, float) for v in ((x, 7.9, 8.2), (x, 7.9, -8.2))], [.7], 'string') for x in (0,)]
    for s in (-1, 1): c.tube([o + (0, 8, 0), o + (4 * s, 11.6, 1), o + (5.6 * s, 8.6, 1)], [.8], 'string')
    p = o + T @ np.array([0, 0, 8.6]); c.hull(p, slab(6, 5.8, .4, .4), 'white', R=T)
    rows, ink = SIGNS[kind], dict(august='c87808', laugh='742c70', blue='1c5cc0')[kind]
    for j, row in enumerate(rows):
        for i, x in enumerate(row): x == 'o' and c.mark(p + K @ np.array([i - len(row) / 2 + .5, len(rows) / 2 - j - .5, 3.]), hexc(ink), 6)


def draw(p):
    f = Figure(BASE | dict(lean=0) | p, SIZE, 1., yaw=30, pitch=9); c, T = f.c, f.T; t = f.p['phase'] * 6.283; at = lambda *v: T @ np.array(v, float); creep = .8 * np.sin(t)
    P = f.p; hide, trail, warm = P.get('hide', 0), P.get('trail'), P.get('warm'); skin = 'dullslime' if trail == 'dry' else 'slime'; house = lambda x, y, z=0: at(-10 + x, 14 - 11 * hide + y, z)
    c.hull(at(-6, .6, 0), slab(66, .5, 21 if trail else 13, 4), dict(wet='wettrail', dry='drytrail').get(trail, 'ice'), R=T)                                                                # the silver trail
    if trail == 'wet':                                              # a broad pale rim, and large points of light that wander along it
        for z in (-1, 1): c.tube([at(x, 1.6, 21 * z) for x in (-66, -20, 20, 54)], [1.7], 'gleam', new=False)
        for i in range(7): x = -60 + (i * 37 + 34 * P['phase']) % 112; z = 16 + 2.6 * np.sin(i * 2.1); c.tube([at(x - 5, 1.8, z), at(x + 5, 1.8, z)], [1.], 'spark', new=False); c.tube([at(x, 1.8, z - 4), at(x, 1.8, z + 4)], [1.], 'spark', new=False)
    if trail == 'dry':                                              # dark, dull and broken into plates
        for i in range(12): x = -66 + 11 * i; c.tube([at(x, 1.4, 21), at(x + 3, 1.4, 17), at(x - 1, 1.4, 13), at(x + 3, 1.4, 8)], [.7], 'crack', new=False); c.tube([at(x + 3, 1.4, 17), at(x + 9, 1.4, 15.6)], [.6], 'crack', new=False); i % 3 == 0 and c.hull(at(x + 5, 1.6, 20), slab(3.4, .9, 2, .3), 'drytrail', R=T @ rot('z', 12))
    if hide < 1: c.tube([at(-50, 3, 0), at(-28, 5, 0), at(4, 6, 0), at(34 + creep, 6, 0)], [3, 9, 11, 9], skin); c.tube([at(28, 6, 0), at(41 + creep, 13, 0), at(43 + creep, 24, 0)], [9, 8, 7.4], skin, new=False); [line(c, at(x, 1.4, 11), at(x + 3, 6, 11.4), -1) for x in range(-36, 34, 9)]
    hd = at(44 + creep, 28, 0)
    if hide < 1: c.blob(hd, (9.4, 8.6, 9), skin)
    for s in (-1, 1) if hide < 1 else (): e = hd + at(5, 8.4, 6 * s); c.tube([hd + at(2, 5, 4 * s), e], [2, 1.6], skin); c.blob(e, (2.6, 3.4, 3), 'white', R=T); eye(c, e + at(2.8, 0, 0), P.get('look', 'tired'), 3, 4)
    for s in (-1, 1) if hide < 1 else (): c.tube([hd + at(8, -3, 1.4 * s), hd + at(11, -4.6, 5 * s)], [1.8, .8], 'snow')                                    # a moustache, combed
    # the house: a shell that somebody has lived in for a very long time
    q = house; c.hull(q(0, 14), slab(24, 14, 17, 2), 'plaster', R=T); c.hull(q(0, 1.6), slab(26, 2, 19, .8), 'edge', R=T)
    for k in range(9):
        a = k / 8; c.hull(q(-2 - 2 * a, 29 + 25 * a), slab(27 * (1 - a) ** .8 + 3, 2.4, 20 * (1 - a) ** .8 + 3, .9), 'tile', R=T @ rot('z', 5 * np.sin(k)))         # the roof winds up like a shell
    for x, y in ((-12, 15), (9, 15)): c.hull(q(x, y, 17.4), slab(5.4, 6, .8, .4), 'edge', R=T); c.hull(q(x, y, 18.2), slab(4.2, 4.8, .6, .2), 'air', R=T); c.tube([q(x, y - 5, 19), q(x, y + 5, 19)], [.5], 'edge'); c.tube([q(x - 4, y, 19), q(x + 4, y, 19)], [.5], 'edge'); c.hull(q(x, y - 7.4, 19.4), slab(6, 1.2, 1.6, .3), 'cream', R=T)
    if P.get('door') is None: c.hull(q(24.6, 11), slab(.8, 10, 6, .8), 'post', R=T); c.hull(q(25.4, 13), slab(.5, 1, 3.4, .2), 'brass', R=T); c.blob(q(25.6, 8, 4), 1, 'brass')
    else: entrance(c, q, T, P)
    c.hull(q(26, 24), slab(2, 4, 5, .6), 'post', R=T); c.hull(q(28, 25), slab(.4, .8, 3.4, .1), 'void', R=T)
    c.tube([q(-18, 38), q(-19, 56)], [3.4, 3], 'plaster'); c.hull(q(-19, 57), slab(4.4, 1.2, 4.4, .4), 'edge', R=T); [c.blob(q(-21 - 4 * i, 62 + 6 * i, 2 * i), 2.4 + i, 'snow') for i in range(3)]
    k = q(-4, 57) if P.get('cap', 'on') == 'on' else at(74, 3.4, 6); K = T @ rot('z', -7) if P.get('cap', 'on') == 'on' else T @ rot('y', 30); g = lambda *v: k + K @ np.array(v, float); c.hull(g(0, 2, 0), drum(3, 13, 20, 14), 'navy', R=K); c.hull(g(0, 8, 0), drum(3.4, 14, 20, 18), 'navy', R=K); c.hull(g(0, 11.6, 0), drum(.8, 17.6, 20), 'post', R=K); c.hull(g(13, .4, 0), slab(7, 1, 10, .8), 'soot', R=K); c.blob(g(13.8, 6, 0), (1.4, 3.6, 3.6), 'brass', R=K); c.hull(g(15.2, 6, 0), slab(.4, 1.6, 2.4, .1), 'white', R=K)      # the cap sits on the ridge
    if warm: c.hull(g(0, 12.8, 0), drum(.9, 16.4, 20, 15), 'navy', R=K)
    else: c.hull(g(-1, 13.6, 0), crag(4, 12, 3, 12, 20, .08), 'snow', R=K)
    if hide < 1: c.tube([hd + at(-4, -8, 7), hd + at(-2, -12, 9)], [.8], 'aqua'); c.blob(hd + at(-2, -15, 9), (3, 3.4, 3), 'brass'); c.blob(hd + at(-2, -18, 9), 1.1, 'soot')     # a bell, for he is always announced
    if P.get('boom') is not None: crane(c, q, T, P)
    if P.get('box'): parcel(c, hd + at(6, 18 - 3 * P['phase'], 2), T, P['box'])
    if f.p.get('lick', 0): c.hull(hd + at(17, 0, 3), slab(1, 6, 5, .1), 'red', R=T @ rot('y', 40)); c.tube([hd + at(8, -5, 1), hd + at(15, -3, 2)], [1.8, 1.4], 'candy')
    return f.finish(MATS, hd, hd, hd, ember=GLOW)


def frames(): return dict(idle=[BASE | dict(phase=i / 6) for i in range(6)], lick=[BASE | dict(lick=1., phase=.2)])


def fight():
    """His own act. He never falls: in the end he closes the door behind himself."""
    P = BASE | dict(warm=1, trail='wet', boom=20., tool='stamp', low=6., swing=0.); s = lambda t: float(np.sin(6.283 * t)); F = dict(idle=[P | dict(phase=i / 6, swing=5 * s(i / 6)) for i in range(6)], dry=[P | dict(phase=i / 6, swing=5 * s(i / 6), trail='dry', look='open') for i in range(6)])
    F['wind'] = [P | dict(boom=b, swing=w, look='fierce') for b, w in ((46, -8), (60, -14), (72, -8))]; F['slash'] = [P | dict(boom=-6, low=24., look='fierce'), P | dict(boom=-7, low=24., look='fierce'), P | dict(boom=8, low=14.), P | dict(boom=24, low=8.)]
    S = P | dict(tool='sack'); F['raise'] = [S | dict(boom=b, low=4., swing=w, look='fierce') for b, w in ((20, 10), (44, -20), (58, -46), (62, -60))]; F['final'] = [S | dict(boom=20, low=12., swing=30, look='fierce'), S | dict(boom=2, low=17., swing=12, look='fierce'), S | dict(boom=2, low=17., swing=4), P | dict(boom=20)]
    for k in SIGNS: F['fetch_' + k] = [P | dict(boom=66, low=3., box=k, phase=i / 4, look='shut' if i == 0 else 'tired') for i in range(4)]
    F['hurt'] = [P | dict(look='shut', swing=26, boom=40), P | dict(look='shut', swing=12)]
    Q = BASE | dict(warm=1, hide=1., door=0., twist=-34); F['hide'] = [Q | dict(hide=.99, look='shut'), Q]; F['shut'] = [Q]; F['ring'] = [Q | dict(ring=r) for r in (1., -1., .7, -.5)]; F['crack'] = [Q | dict(door=d) for d in (.12, .24, .34)]; F['bare'] = [BASE | dict(warm=1, cap='off', look=l, phase=i / 4) for i, l in enumerate(('tired', 'open', 'open', 'shut'))]; return F
