"""The partner of the hero: a tinkerer with a machine for an arm that turns into a chain, a shield and a short red cape."""
import numpy as np
import champion, rig
from rig import INK, OX, OY, SIZE, W, H, R, V, mix, pose
from raster import hexc, ik, lerp, rot, slab

BUILD = dict(leg=9.2, thigh=4.1, shin=3.3, hip=3.3, foot=1.2, torso=14.4, waist=(4.0, 4.0), chest=(5.0, 5.6), sho=6.6, sho_y=12.0, arm=8.0, upper=2.8, fore=2.5, fist=2.8, stance=1.1, lean=2, head_x=1.4, head_y=9.2)
MATS = {
    'skin': (R('743c3c', 'b06850', 'e09c70', 'fcccA0'.lower(), 'ffecc8'), .2, .16), 'hair': (R('6c3818', 'a8642c', 'e0a040', 'fcd468', 'fff4b0'), .4, .04),
    'shirt': (R('78686c', 'b4a49c', 'e8dcc4', 'fffaec'), .1, .1), 'pants': (R('241c44', '3c3068', '5c4c94', '8474bc', 'b8acdc'), .1, .04),
    'enamel': (R('4c5c94', '8c9cc8', 'd0d8ec', 'ffffff'), .5, .1), 'soup': (R('8c4c24', 'd08838', 'f8c868'), .2, .2), 'floss': (R('a04c84', 'd878ac', 'f8a8cc', 'ffd4e4', 'fff0f4'), .1, .1), 'steam': (R('d0c8dc', 'f0ecf4', 'ffffff'), 0, .4),
    'fist': (R('56648a', '8494b4', 'b4c2d6', 'dce6f0', 'ffffff'), .3, .1), 'plate': (R('38425e', '5c6a8c', '8c9cb8', 'c0ccdc', 'f4f8ff'), .3, -.02), 'dark': (R('141424', '24283c', '3c445c', '64708c'), .4), 'teal': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .3, .04), 'lamp': (R('1c9c98', '48e0cc', 'a8fce8', 'f8fffc'), 'glow'),
    'iron': (R('2a3048', '46526e', '6c7e9a', '98acc4', 'd4e2f0'), .5, .05),
}

# For Case 400: a suit borrowed from a doorman with better shoulders. The cape stays.
COURT = MATS | {'suit': (R('10142c', '20284c', '384474', '5c6ca0', '98a8d0'), .15, .04), 'pants': (R('10142c', '1c2444', '303c68', '4c5c90', '8090bc'), .1, .02), 'tie': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .3, .1)}


# For Whitecap: a postman's vest with too many pockets, and there is something in every one of them.
VEST = MATS | {'vest': (R('143c34', '24604c', '3c9068', '74c088', 'c0ecb0'), .1, .05), 'pocket': (R('5c4438', '94705c', 'c8a47c', 'f0d8a8'), .1, .08), 'letter': (R('a89890', 'e0d0b8', 'fff4dc', 'ffffff'), 0, .2)}


def rustling(s):
    """A piece of stuff from the caves on her hip. It moves a moment after everything else: rustle says how far behind it is."""
    c = s.c; w = np.sin((s.p['wind'] - .25) * 2 * np.pi); a = np.radians(96); o = s.pel + s.T @ V(9.6 * np.cos(a) - 1, -1.4, 9.8 * np.sin(a)); q = lambda x, y: o + s.T @ V(x + 1.2 * w * (y / 8) ** 2, -y, 1.4 + .10 * y + .5 * np.sin(y * .9 + 3 * w))
    for i, (x0, x1) in enumerate(((-4.6, -1.5), (-1.7, 1.7), (1.5, 4.8))): [c.poly([q(x0, y), q(x1, y), q(x1, y + 2.3), q(x0, y + 2.3)], 'silk', normal=(.5 * (i - 1) + .5 * np.sin(y + 3 * w), .3, 1), new=y == 0) for y in (0, 2, 4, 6, 8, 10)]
    [s.line(q(x, .3) + V(0, 0, .8), q(x, 1.3) + V(0, 0, .8), hexc('90ecd4')) for x in (-4, -2, 0, 2, 4)]
    if s.p.get('rustle'): [c.tube([q(-7.2 - 2.4 * k, 2 + y) for y in np.linspace(-1.5 * k, 5 + 1.5 * k, 5)], [.3, .9, .3], 'silk') for k in range(2)]


def wallpaper(s):
    """A piece of the wallpaper with hills, sewn on the front of her vest, below the pockets. Washable."""
    a = np.radians(44); n = s.T @ V(np.cos(a), .05, np.sin(a)); u = s.T @ V(-np.sin(a), 0, np.cos(a)); o = s.pel + s.T @ V(10.4 * np.cos(a) - .4, -7.6, 10.6 * np.sin(a)); K = np.stack([u, np.cross(n, u), n], 1)
    s.c.hull(o, slab(4.4, 4.2, .9, .3), 'paper', R=K); q = lambda x, y: o + K @ V(x, y, 1.6)
    for x in np.arange(-3.6, 3.8, .45): h = -.2 + 1.4 * np.cos(x * .95); [s.line(q(x, y), q(x, y + .2), hexc('4c8070')) for y in np.arange(-3.6, h, .7)]; s.line(q(x, h + .5), q(x, h + .6), hexc('ecfcd8'))
    s.line(q(2.2, 2.9), q(2.8, 2.9), hexc('ffe890')); [s.line(q(x, y), q(x, y + .7), hexc('90ecd4')) for x, y in ((-4, 3.8), (4, 3.6), (-4, -4), (4, -4.2))]


def parcelled(s):
    """Brown paper around the upper half of her machine arm. Nobody can sew on steel, so it is tied: the string crosses as on a parcel and ends in a bow."""
    c = s.c; sh = s.sh[1] + s.Tw @ V(0, .4, 1.8); el, _ = ik(sh, s.hands[1], 8.4, 11.0, s.p['elbowR']); d = (el - sh) / np.linalg.norm(el - sh); v = c.toward(1); v = v / np.linalg.norm(v); w = v - (v @ d) * d; w /= np.linalg.norm(w) + 1e-6; u = np.cross(w, d); at = lambda t: sh + d * 8.4 * t; r = 5.4
    c.tube([at(.16), at(.5), at(.86)], [r - .5, r, r - .5], 'kraft'); c.poly([at(.2) + w * (r + .1) - u * 3, at(.2) + w * (r + .1) + u * 1, at(.5) + w * (r + .5) - u * 1], 'kraft', normal=w + d * .8)
    c.tube([at(.52) + (u * np.cos(a) + w * np.sin(a)) * (r + .3) for a in np.linspace(0, 6.3, 17)], [.55], 'string', new=False)
    k = at(.52) + w * (r + 1.2); c.tube([at(.08) + w * (r + .1), k, at(.94) + w * (r + .1)], [.55], 'string', new=False); c.blob(k, 1.5, 'string')
    for x in (-1, 1): c.tube([k, k + V(2.6 * x, 2.6, .8), k + V(4 * x, .4, .8)], [.6], 'string')


def pockets(s):
    """Three large ones on her side and one on her back, and a screw or a letter looks out of each."""
    c = s.c
    def one(o, K, w, h, what):
        c.hull(o, slab(1.2, h, w, .6), 'pocket', R=K); c.hull(o + K @ V(.8, h * .66, 0), slab(.7, h * .34, w + .5, .3), 'vest', R=K); c.blob(o + K @ V(1.8, h * .42, 0), .8, 'trim'); top = o + K @ V(-.4, h, 0)
        if what == 'letter': c.hull(top + K @ V(0, 2, .4), slab(.4, 3, w * .7, .1), 'letter', R=K @ rot('x', 10))
        else: [(c.tube([top + K @ V(0, -1, z), top + K @ V(0, 2.6 + y, z * 1.2)], [1.0], 'steel'), c.hull(top + K @ V(0, 3.4 + y, z * 1.2), slab(1.9, .9, 1.9, .4), 'steel', R=K)) for z, y in ((-1.6, 0), (1.7, 1.4))[:what]]
    w = s.b['chest'][0]
    for a, y, wd, h, t in ((150, 7.4, 3.2, 3.2, 1), (-26, 7.6, 2.8, 2.6, 'letter')): r = np.radians(a); one(s.at(((w + 1.6) * np.cos(r), y, (s.b['chest'][1] + 1.6) * np.sin(r))), s.Tw @ rot('y', -a), wd, h, t)
    for a, y, t in ((64, -5.4, 2), (8, -5.2, 'letter'), (122, -5.4, 1)): r = np.radians(a); one(s.pel + s.T @ V(9.4 * np.cos(r) - 1, y, 9.6 * np.sin(r)), s.T @ rot('y', -a) @ rot('z', 12), 3.9, 3.7, t)


def thimbled(s):
    """Half a thimble as a vest, with all its dents, and on the side that one sees a pocket for whoever travels along (rider, see riders.py)."""
    import riders
    c = s.c; w, d = s.b['chest']; w += 2.4; d += 2.4; R = lambda y: 1.14 - .018 * y; q = lambda a, y, k=1.: s.at((w * R(y) * k * np.cos(a) - .4, y, d * R(y) * k * np.sin(a)))
    c.hull(s.at((-.4, 6.2, 0)), riders.drum(6.2, (w + d) / 2 * 1.13, 30, (w + d) / 2 * .95), 'thimble', R=s.Tw)
    c.tube([q(a, .2, 1.03) for a in np.linspace(0, 6.283, 29)], [1.7], 'thimrim'); c.tube([q(a, 12.2, 1.02) for a in np.linspace(0, 6.283, 29)], [1.2], 'thimble')
    for i, y in enumerate((3.6, 6.8, 10.)):
        for a in np.arange(-.8, 3., .40): [c.mark(q(a + .20 * (i % 2) + u, y + v, 1.2), hexc('343c58' if v > -.5 else 'f4f8ff'), 9) for u in (-.07, 0, .07) for v in (-.8, -.3, .2, .6)]
    a = .42; o = q(a, 5.6, 1.2); K = s.Tw @ rot('y', -np.degrees(a)); p = s.p.get('rider'); p and riders.head(c, o + K @ V(.6, 6, 0), riders.turned(c, 1), p)
    c.hull(o, slab(1.5, 3.3, 3.8, .8), 'pocket', R=K); c.hull(o + K @ V(.5, 3.1, 0), slab(1.5, .7, 4.2, .3), 'vest', R=K); c.blob(o + K @ V(2, .8, 0), .9, 'trim')


def aproned(s):
    """Her oldest apron over everything: stiff cloth with a bib, a string round the hips, and a pocket for each tool."""
    c, p = s.c, s.p; w, d = s.b['chest']; fl = p['flare']; q = lambda a, y, k=1.: s.at(((w + 1.9) * k * np.cos(a), y, (d + 2.3) * k * np.sin(a)))
    for i, a in enumerate(np.linspace(-.6, 1.15, 8)): c.tube([q(a, 11.4, .98), q(a, 6, 1.04), q(a, .6, 1.02)], [1.8], 'apron_', new=i == 0)
    low = lambda a, t: s.pel + V((w + 2.2 + (3.4 + 2 * fl) * t) * np.cos(a) - .8 * t, 1.4 - 10.6 * t + 1.6 * t * fl, (d + 3 + (2.6 + 1.6 * fl) * t) * np.sin(a))
    for i, a in enumerate(np.linspace(-.7, 1.75, 11)): c.tube([low(a, t) for t in (0, .5, 1)], [1.9], 'apron_', new=i == 0)
    c.tube([low(a, 1.03) for a in np.linspace(-.7, 1.75, 13)], [1.0], 'hem_'); c.tube([s.pel + V((w + 2.7) * np.cos(a), 1.6, (d + 3.6) * np.sin(a)) for a in np.linspace(0, 6.283, 25)], [1.0], 'hem_')
    for z in (0, 1): c.tube([q(-.5 + 1.5 * z, 11.4), s.at((-1, 14.4, -4.4 + 8.8 * z))], [.9], 'hem_')
    for a, t0, tool in ((1.42, .46, 'wrench'), (.62, .46, 'driver')):
        o = low(a, t0) + V(1.4 * np.cos(a), 0, 1.4 * np.sin(a)); K = rot('y', -np.degrees(a)) @ rot('z', 10); g = lambda x, y, z: o + K @ V(x, y, z)
        if tool == 'wrench': c.tube([g(0, 0, -.8), g(0, 6.6, -1.2)], [1.05], 'steel'); [c.tube([g(0, 6.4, -1.2), g(0, 9, -1.2 + 1.7 * i)], [1.1], 'steel') for i in (-1, 1)]
        else: c.tube([g(0, 0, .4), g(0, 4, .6)], [.7], 'steel'); c.tube([g(0, 4.4, .6), g(0, 8.4, .8)], [1.7], 'teal')
        c.hull(o, slab(1.1, 3.6, 3.1, .5), 'pocket', R=K); c.hull(g(.5, 3.2, 0), slab(1.0, .7, 3.5, .3), 'hem_', R=K)


def links(c, pts, gap=4.6):
    """Large steel links along a line: one shows its hole, the next one its edge."""
    L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])])
    at = lambda x: V(*[np.interp(x, L, [q[k] for q in pts]) for k in range(3)])
    n = max(1, int(L[-1] // gap)); gap = L[-1] / n
    for i in range(n):
        x = gap * (i + .5); d = at(x + 1) - at(x - 1); d /= np.linalg.norm(d); up = np.cross(V(0, 0, 1), d)
        if i % 2: c.tube([at(x - gap * .62), at(x + gap * .62)], [1.5], 'iron')
        else: c.tube([at(x) + d * 3.9 * np.cos(a) + up * 3.0 * np.sin(a) for a in np.linspace(0, 2 * np.pi, 17)], [1.25], 'fist')


def drum(r, half, n=8):
    """Planes of a drum lying along x."""
    return [((1, 0, 0), half), ((-1, 0, 0), half)] + [((0, np.cos(a), np.sin(a)), r) for a in (np.arange(n) + .5) * 2 * np.pi / n]


def lid(s, at, turn=0, back=False):
    """The shield of a child: the lid of the large soup pot, with a string to hold it by."""
    c = s.c; B = s.T @ rot('y', turn); f = B @ V(-1.0 if back else 1.0, 0, 0)
    c.blob(at, (1.8, 9.6, 9.6), 'rim', R=B); c.blob(at + f * .9, (2.6, 8.2, 8.2), 'lid', R=B); c.blob(at + f * 2.4, (2.2, 4.8, 4.8), 'lid', R=B, new=False); c.blob(at + f * 5.6, (1.6, 2.8, 2.8), 'knob', R=B); c.tube([at + f * 3, at + f * 5], [1.3], 'knob')
    for a in np.arange(12) * np.pi / 6: q = at + f * 2.9 + B @ V(0, 6.6 * np.cos(a), 6.6 * np.sin(a)); s.line(q, q, hexc('e8f0fc'))
    q = at + f * 1.6 + B @ V(0, -7.6, 3.2); c.blob(q, (1.4, 1.5, 1.9), 'rim', R=B)                                                                                            # here it once fell down


def cardboard(s, h):
    """The mask of a child, out of the lid of a box: two holes, one line in crayon, and string around the head. mask: on, up or off."""
    c, up = s.c, s.p.get('mask', 'on') == 'up'; Hd = s.Hd @ rot('y', -30); K = Hd @ rot('z', 62) if up else Hd; o = h((3.2, 12.4, 1.6)) if up else h((11.8, -1.6, 1.8)); q = lambda x, y, z: o + K @ V(x, y, z)
    line = lambda a, b, col: s.line(q(*a), q(*b), hexc(col)); P = [(-6.6, 6.6), (6.6, 7.2), (8.4, 1.5), (6.0, -6.6), (0, -8.8), (-5.8, -6.2), (-7.8, 1.2)]
    c.new(); bow = lambda z: -.075 * z * z
    for x, m in ((0, 'rind'), (.9, 'card')):
        for (z0, y0), (z1, y1) in zip(P, P[1:] + P[:1]): c.poly([q(x, 0, 0), q(x + bow(z0), y0, z0), q(x + bow(z1), y1, z1)], m, normal=(1, .15, .25 + .05 * (z0 + z1)), new=False)
    for y in np.arange(-7, 6.6, 1.2): line((1.5, y, .2), (1.5, y + .5, .2), '3c5cb0')                                                                                       # she has drawn one line, like on the large one
    for z, w in ((3.7, 4), (-3.5, 3)): e = q(1.4 + bow(z), 1.1, z); c.dot(e, w + 1, 5, hexc('4c2c1c')); c.dot(e, w, 4, rig.WHITE) if s.p['eyes'] != 'shut' else None; c.dot(e, 2, 4 if s.p['eyes'] != 'fierce' else 3, hexc('184850'), dx=1 if w == 4 else 0) if s.p['eyes'] != 'shut' else c.dot(e, w, 1, hexc('fcccA0'.lower()), dy=1)
    for z in (-7.0, 7.2): c.blob(q(bow(z) + .6, 1.4, z), 1.0, 'string')
    if not up: c.tube([q(bow(7.2), 1.4, 7.2), h((1.5, 1.8, 9.2)), h((-5, 3.4, 8.4)), h((-9.6, 4.4, 2))], [.75], 'string')


def legs_of(s):
    """Knee and ankle of both legs, as the rig bends them."""
    p, b = s.p, s.b
    for foot, side, toe in ((p['footL'], -1, p['toeL']), (p['footR'], 1, p['toeR'])): f = V(*foot) * (b['stance'], b['leg'] / 9, 1); F = rot('z', toe); yield (*ik(s.pel + V(0, -.5, b['hip'] * side), f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, .12 * side)), f, F, side)


def slippers(s):
    """She has gone out in them. One pompom each, and they were yellow once."""
    for knee, ankle, f, F, side in legs_of(s): c = s.c; c.tube([f + F @ V(-2.4, 2.2, 0), f + F @ V(4.4, 2.1, 0)], [3.0, 3.1], 'felt'); c.tube([f + F @ V(-3, .8, 0), f + F @ V(5.4, .8, 0)], [1.8], 'sole', new=False); c.tube([ankle + V(-1.6, .2, 0), ankle + V(1.4, .2, 0)], [2.9], 'cream', new=False); c.blob(f + F @ V(4.4, 5.2, 0), 1.9, 'cream')


def molted(s):
    """Molted Plate: the shell that Old Cobalt has walked out of, cut to size. It lies over the vest, and every plate slides under the next one."""
    c, p, b = s.c, s.p, s.b; ch, cz = b['chest']
    for i, (y, w, up) in enumerate(((3.9, 1.5, .4), (6.5, 2.1, .5), (9.1, 2.6, .7), (11.6, 2.7, .9))):                        # four rings around the chest, open at the back like a crab
        A = np.linspace(-1.75, 1.75, 17); P = [s.at(((ch + w) * np.cos(a), y + 1.1 * np.cos(a) * (1 if i < 3 else -.6), (cz + w) * np.sin(a))) for a in A]; c.tube(P, [1.2] + [2.05] * 15 + [1.2], 'molt', new=True); c.tube([q + s.Tw @ V(.5, -1.5, 0) for q in P[1:-1]], [.55], 'rimlit', new=False)
        [c.tube([P[j] + s.Tw @ V(np.cos(A[j]) * 1.4, -.8, np.sin(A[j]) * 1.4), P[j] + s.Tw @ V(np.cos(A[j]) * 1.7, 1., np.sin(A[j]) * 1.7)], [.5], 'glint', new=False) for j in (8, 11)]
    for side in (-1, 1):                                            # one over each shoulder, in four rows: her steel one gets its own roof
        o0 = s.sh[side] + s.Tw @ V(-.3, 4.6, (1. if side > 0 else -.8)); k = 1.18 if side > 0 else 1.
        for i in range(4): o = o0 + s.Tw @ V(-.1 * i, -2.1 * i * k, (.5 + 1.25 * i) * side * k); B = s.Tw @ rot('x', (18 + 13 * i) * side); c.blob(o, ((5.8 - .25 * i) * k, 2.3, (4.4 - .2 * i) * k), 'molt', R=B, new=True); c.tube([o + B @ V((5.7 - .25 * i) * k * np.cos(q), -.9, (4.3 - .2 * i) * k * np.sin(q)) for q in np.linspace(0, 6.283, 21)], [.6], 'rimlit', new=False)
        for x in (-3.2, 0, 3.2): q = o0 + s.Tw @ V(x * k, 1.6 - abs(x) * .2, 1. * side); c.tube([q, q + s.Tw @ V(x * .3 - .6, 3., 1.2 * side)], [1.3, .3], 'molt', new=False)                                            # the teeth of its rim
    for i, a in enumerate((-64, -34, -6, 22, 92, 120, 146)): r = np.radians(a); T = s.T @ rot('y', -a) @ rot('z', 14); o = s.pel + s.T @ V(7.4 * np.cos(r) - .6, .6, 7.8 * np.sin(r)); c.tube([o, o + T @ V(1.4, -3.8, 0), o + T @ V(1.8, -7.6, 0)], [2.7, 2.7, .5], 'molt'); c.tube([o + T @ V(2.8, -.6, 0), o + T @ V(3.9, -5, 0)], [.5], 'rimlit', new=False)             # small ones like spines on her hips, the pockets stay free
    for knee, ankle, f, F, side in legs_of(s):
        d = (knee - ankle) / np.linalg.norm(knee - ankle); n = np.cross(V(0, 0, 1), d); n = -n / np.linalg.norm(n); n = n if n[0] > 0 else -n; K = np.stack([n, d, np.cross(n, d)], 1)
        c.blob(knee + n * 1.4, (3, 3.3, 3.4), 'molt', R=K); c.tube([knee + n * 3.9 + d * 1.8, knee + n * 3.9 - d * 1.6], [.55], 'rimlit', new=False)
        for i in range(2): o = lerp(knee, ankle, .46 + .3 * i) + n * 1.6; c.blob(o, (2.3, 2.1, 3.1), 'molt', R=K); c.tube([o + n * .9 - d * 1.7 + K @ V(0, 0, z) for z in (-2.2, 0, 2.2)], [.5], 'rimlit', new=False)
    o = s.neck + s.T @ V(5.6, -1.8, 2.2); c.blob(o, (1.6, 1.9, 2.3), 'button'); c.tube([o + V(0, -1.4, .3), o + V(.4, -3.6, .3)], [.7, .3], 'button')                          # the smallest one of all closes her cape


def robe(s):
    """Guest Robe: a bathrobe of the white ship, thick as a towel and one size too large for everybody. She has turned up the sleeve twice."""
    c, p, b = s.c, s.p, s.b; ch, cz = b['chest']; w, wz = b['waist']
    c.blob(s.at((-2, 9, 0)), (ch + 1.5, 6, cz + 2.2), 'terry', R=s.Tw); fl = p['flare']; [c.blob(s.pel + V(-.4 - 1.4 * t - 3 * t * fl, 1.6 - 12 * t + 1.6 * t * fl, 0), (7.4 + 3.4 * t + 1.6 * t * fl, 2, 7.6 + 3 * t), 'terry', new=t == 0) for t in np.linspace(0, 1, 8)]
    for side in (-1, 1): c.blob(s.sh[side] + s.Tw @ V(0, .8, .4 * side), (4.6, 3.6, 4), 'terry', R=s.Tw, new=side > 0)
    c.tube([s.at((w + 1.4, 1.8, -.6)), s.at((ch + 2.2, 7.4, -3)), s.at((ch - .4, 13.2, -5)), s.at((-4.6, 15, -3.4)), s.at((-5, 15, 3.4)), s.at((ch - .4, 13.2, 5)), s.at((ch + 2.4, 7.2, 3.4)), s.at((w + 1.8, 1.8, .4))], [1.7, 2.3, 2.3, 2.5, 2.5, 2.3, 2.5, 1.8], 'collar')          # a shawl collar that never lies flat
    c.tube([s.pel + s.T @ V((w + 2.6) * np.cos(a), 2.4, (wz + 2.4) * np.sin(a)) for a in np.linspace(0, 6.283, 21)], [1.5], 'cord'); k = s.pel + s.T @ V(w + 3.4, 2.2, 1.6); c.blob(k, 1.9, 'cord')
    for z, l in ((2.6, 10), (-1.4, 7)): c.tube([k, k + V(1.4, -l * .5, z), k + V(.4 - 3 * p['flare'], -l, z * 1.4)], [1.2, 1.1, 1.4], 'cord')
    a = [s.pel + V(-2.6 * p['flare'] - 1 + (11.4 + 1.6 * p['flare']) * np.cos(q), -10.4 + 1.2 * p['flare'], 11.2 * np.sin(q)) for q in np.linspace(-.3, 1.9, 9)]; [s.line(u, v, hexc('8cc8b8')) for u, v in zip(a, a[1:])]          # piping along the hem
    o = s.at((ch + 1., 9.4, 5.6)); [c.mark(o + s.Tw @ V(0, 1.7 * np.sin(q), 1.7 * np.cos(q)), hexc('7c9cc8'), 3) for q in np.linspace(0, 5.6, 9)]; s.line(o + V(.4, 1.8, 0), o + V(.4, -1.8, 0), hexc('7c9cc8'))                                  # stitched on: a ball with a line exactly in the middle


def cape(s):
    """It falls from the shoulders and swings."""
    c, p = s.c, s.p; w = p['wind'] * 2 * np.pi; fl = p['flare']
    if p.get('child'):                                              # it was cut for somebody else, and reaches the ground
        top = s.at((-2.4, s.b['torso'] - 1.6, 0)); s.train([(10 + 1.2 * abs(z), z * .9, z * .3, [2.4, 2.9, 3.0, 2.8, 2.4]) for z in (-6, -4, -2, 0, 2, 4, 6)], top); return
    if p.get('thimble'):                                            # behind the stove it hangs wide open again, as red as his hood, with a hem of her thread
        top = s.at((-3.4, 13.2, 0)); c.new(); at = lambda z, t: top + V(-(23 + 6 * fl) * t ** .8 - 1.6 * np.sin(w - 4 * t + z * .2) * t, -(20 - 7 * fl) * t ** 1.5 + 1.8 * np.sin(w - 5 * t) * t + 1.2, z * (.7 + .6 * t))
        for z in np.linspace(-8, 9, 11): c.tube([at(z, t) for t in np.linspace(0, 1, 10)], [2.6, 2.8, 2.6], 'scarf', new=False)
        for z in np.linspace(-7, 11, 8): s.line(at(z, .90) + V(-.6, 1, 2.4), at(z + 1.3, .90) + V(-.6, 1, 2.4), hexc('90ecd4'))
        return
    top = s.at((-2.6, 12.8, 0)); c.new()
    for z in np.linspace(-8, 0 if p.get('vest') else 7, 9):
        c.tube([top + V(-(17 + 6 * fl) * t - 1.4 * np.sin(w - 4 * t + z * .2) * t, -(19 - 7 * fl) * t ** 1.3 + 1.6 * np.sin(w - 5 * t) * t, z * (.6 + .6 * t)) for t in np.linspace(0, 1, 9)], [2.4, 2.6, 2.4], 'scarf', new=False)
        if p.get('vest'): q = [top + V(-(17 + 6 * fl) * t - 1.4 * np.sin(w - 4 * t + z * .2) * t - 1, -(19 - 7 * fl) * t ** 1.3 + 1.6 * np.sin(w - 5 * t) * t, z * (.6 + .6 * t) + 2) for t in (.86, .97)]; s.line(q[0], q[1], hexc('90ecd4'))


def sashed(s):
    """The cape, folded lengthwise and wound twice round her hips. It is tied behind on the side that one sees, held by its own button, and both ends swing."""
    c, w, fl = s.c, s.p['wind'] * 2 * np.pi, s.p['flare']; b = s.b['waist'][0]; q = lambda a, y, k=1.: s.pel + V(-.6 + (b + 3.9 + .35 * (2 - y)) * k * np.cos(a), y - .9 * np.cos(a), (b + 3.7 + .35 * (2 - y)) * k * np.sin(a))
    for y in (3.4, 1.2, -1.0): c.tube([q(a, y) for a in np.linspace(0, 6.283, 29)], [1.75], 'scarf', new=y > 3)
    for y in (2.3, .1): [s.line(q(a, y, 1.12), q(a + .16, y, 1.12), hexc('8c1a34')) for a in np.arange(.1, 2.5, .16)]
    k = q(2.2, 1.0, 1.14)
    for ln, dr, z, ph, r in ((21, -11, 2, 0, [2.2, 3.4, 4.2, 4.4, 3.8]), (13, -16, 5, 1.7, [2.0, 3.0, 3.8, 3.8, 3.2])):
        P = [k + V(-(ln + 5 * fl) * t - np.sin(w - 4 * t) * t, (dr + 5 * fl) * t ** 1.2 + 1.8 * np.sin(ph + w - 4.6 * t) * t, z * t) for t in np.linspace(0, 1, 10)]; [v.__setitem__(1, max(v[1], -5.5)) for v in P]; c.tube(P, r, 'scarf'); d = P[-1] - P[-3]; d = d / np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u = u / np.linalg.norm(u); [s.line(P[-2] + u * v + V(0, 0, 4), P[-2] + u * (v + .8) + V(0, 0, 4), hexc('90ecd4')) for v in np.arange(-3.4, 3.2, 1.6)]
    for y in (3.8, -1.6): c.blob(k + V(-2.4, y, 1), (2.9, 2.2, 1.9), 'scarf')
    c.blob(k + V(0, .6, 1.6), 2.3, 'scarf'); c.blob(k + V(.4, .8, 3.4), 1.5, 'trim')


def slated(s):
    """A strip of the cloth that wiped the blackboard, tied round her front boot. There is still half a word on it, and it is spelled right."""
    c, p, b = s.c, s.p, s.b; f, F = V(*p['footR']) * (b['stance'], b['leg'] / 9, 1), rot('z', p['toeR']); hip = s.pel + V(0, -.5, b['hip']); knee, ankle = ik(hip, f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, .12))
    d = (knee - ankle) / np.linalg.norm(knee - ankle); u = V(d[1], -d[0], 0); u /= np.linalg.norm(u); z = np.cross(d, u); o = ankle + d * 3.4; r = b['shin'] + .7; q = lambda a, y=0., k=1.: o + (u * np.cos(a) + z * np.sin(a)) * r * k + d * y
    for y in (-.9, .9): c.tube([q(a, y) for a in np.linspace(0, 6.283, 21)], [1.25], 'slate_', new=y < 0)
    [c.mark(q(a, .5 + .7 * np.sin(a * 7), 1.3), hexc('e4f4e8'), 3) for a in np.arange(-2.4, 2.4, .12)]; k = q(np.pi * .92, .4, 1.2)
    for l, e in ((4.6, 1.6), (3.4, -2)): c.tube([k, k + V(-l * .6, e * .4, 1), k + V(-l, e - 1.4, 1.4)], [1.1, 1.3, .9], 'slate_', new=False)
    c.blob(k, 1.2, 'teal')


def feathered(s, h):
    """A scrap of the pillowcase, knotted into the hatband, and in the knot is one of the feathers."""
    c = s.c; w = .5 * np.sin(s.p['wind'] * 2 * np.pi); k = h((-10.4, 12.6, 4.6)); c.tube([k, h((-12.4, 15.6 + w, 5)), h((-17.4 - w, 18.6, 5)), h((-23 - w, 18.4 + w, 4.6))], [.9, 2.6, 2.8, .4], 'case_'); s.line(h((-11, 14, 8)), h((-20 - w, 18.6, 8)), hexc('8c9cc8'))
    for x, y in ((-6.4, -4.4), (-1.6, -6.4)): c.tube([k, k + s.Hd @ V(x * .5, y * .4, 1), k + s.Hd @ V(x, y + w, 1)], [1.1, 1.8, 1.4], 'case_', new=False)
    c.blob(k, 1.9, 'case_'); c.mark(k + V(0, 0, 2.4), hexc('34b0a8'), 3)


def shield(s, at, turn=0, back=False):
    """A hatch of the ship: a rim with bolts, a clean plate and one window."""
    c = s.c; B = s.T @ rot('y', turn); f = B @ V(-1.0 if back else 1.0, 0, 0)
    c.blob(at, (2.4, 12, 12), 'trim', R=B); c.blob(at + f * .8, (2.6, 9.2, 9.2), 'iron', R=B); c.blob(at + f * 2.5, (1.7, 4.8, 4.8), 'trim', R=B); c.blob(at + f * 3.1, (1.7, 3.5, 3.5), 'lamp', R=B)
    for a in np.arange(8) * np.pi / 4: p = at + f * 2.0 + B @ V(0, 10.4 * np.cos(a), 10.4 * np.sin(a)); s.line(p, p, hexc('6c3c1c'))
    for a in np.arange(4) * np.pi / 2 + np.pi / 4: s.line(at + f * 3.2 + B @ V(0, 5.8 * np.cos(a), 5.8 * np.sin(a)), at + f * 2.6 + B @ V(0, 8.2 * np.cos(a), 8.2 * np.sin(a)), hexc('4c5878'))


def machine_arm(s):
    """Four parts with a clear edge each: shoulder plate, dark joint, forearm, and a hand of steel. For a whip the forearm comes apart into links."""
    c, p = s.c, s.p; sh = s.sh[1] + s.Tw @ V(0, .4, 1.8); el, hand = ik(sh, s.hands[1], *((7.0, 8.4) if p.get('child') else (8.4, 11.0)), p['elbowR'])
    d = (hand - el) / np.linalg.norm(hand - el); side = np.cross(V(0, 0, 1), d); side /= np.linalg.norm(side) + 1e-6; B = np.stack([d, side, np.cross(d, side)], 1)
    at = [el]; q = lambda x, y=0, z=0: at[0] + B @ V(x, y, z); dark = hexc('242c44')
    c.tube([sh, el], [2.2], 'dark'); c.tube([lerp(sh, el, .5) + V(0, 0, 1), lerp(sh, el, .9) + V(0, 0, 1)], [1.5], 'iron')          # a piston on the joint
    if p.get('child'):                                              # a small box, tied on
        c.hull(sh + s.Tw @ V(-.2, .8, .8), slab(4.8, 3.9, 4.0, .5), 'plate', R=s.Tw); [s.line(sh + s.Tw @ V(x, 4.6, 5.2), sh + s.Tw @ V(x, -2.6, 5.2), hexc('fff0c4')) for x in (-1.2,)]; s.line(sh + s.Tw @ V(-4.6, 1, 5.2), sh + s.Tw @ V(4.4, 1, 5.2), hexc('fff0c4'))
    else: c.blob(sh + s.Tw @ V(-.2, 1.4, .8), (5.4, 4.8, 4.6), 'plate', R=s.Tw); c.blob(sh + s.Tw @ V(.2, .6, 5.2), (1.5, 1.5, .8), 'trim', R=s.Tw)
    c.blob(el, 3.5, 'iron')
    if p.get('whip') is None:
        c.tube([q(1), q(10)], [3.2], 'dark')
        for x, r in ((2.4, 4.4), (6.9, 4.9)): c.hull(q(x), drum(r, 1.6), 'plate', R=B)       # between the plates it can come apart
    else:
        k = p['whip']; c.hull(q(3.6), drum(4.5, 2.4), 'plate', R=B); c.hull(q(6.4), drum(4.9, .7), 'lamp', R=B)
        pts = [q(7 + (3 + 44 * k) * t, 7 * np.sin(t * 6.6) * (1 - t) * k) for t in np.linspace(0, 1, 30)]; links(c, pts)
        at[0] = pts[-1] - B @ V(10.6, 0, 0)                                                        # the hand flies ahead
    c.hull(q(11.2), drum(5.7, 1.5), 'teal', R=B)
    s.hands[1] = hand; s.fist = q(18)
    if p.get('open'):                                               # her fingers are stretched and their tips glow
        c.hull(q(15.0), slab(3.2, 4.4, 4.2, 1.6), 'iron', R=B)
        for y, deg, long in ((4.0, 8, 12.8), (1.4, 1, 14.0), (-1.3, -7, 13.0), (-3.9, -16, 10.4)):
            a = np.radians(deg); u = V(np.cos(a), np.sin(a), 0); m = V(17.4, y, 1.6) + u * long * .5; t = m + (rot('z', -deg * .55) @ u) * long * .62
            c.tube([q(16.6, y, 1.6), q(*m), q(*t)], [1.7, 1.45, 1.1], 'fist'); c.blob(q(*m), 1.6, 'dark'); c.blob(q(*t), 1.7, 'lamp')
        c.tube([q(13.0, 3.8, 4), q(15.6, 8.0, 5.0), q(19.4, 10.4, 5.0)], [1.9, 1.7, 1.3], 'fist'); s.fist = q(28)
    else:
        c.hull(q(15.4), slab(3.0, 4.8, 4.6, 1.6), 'iron', R=B); c.hull(q(19.6), slab(2.4, 5.2, 4.6, 1.4), 'fist', R=B)          # back of the hand, then the fingers bent over
        if p.get('thumb'): c.tube([q(14.6, 4.6, 3.6), q(15.6, 9.6, 3.8), q(14.8, 14.6, 3.8)], [2.3, 2.1, 1.8], 'fist')                 # up it goes
        else: c.tube([q(14.0, 4.6, 3.6), q(17.8, 5.4, 5.0)], [1.9, 1.6], 'plate')                                                       # thumb
        look = c.toward(1); look = look / np.linalg.norm(look)
        for y in (2.4, -.2, -2.8): s.line(q(18.0, y) + look * 5.4, q(22.4, y) + look * 5.4, dark)
    return q, d


def furred(s, left):
    """What one wears on a mountain: fleece round the collar, the hem and the boots, a mitten for her hand and a huge one over the fist of the machine. That one has room for tea."""
    c, p, b = s.c, s.p, s.b; c.tube([s.at((7.4 * np.cos(a) - .6, 12.6, 8 * np.sin(a))) for a in np.linspace(0, 6.283, 25)], [2.3], 'fleece'); c.blob(left, (b['fist'] * 1.24,) * 3, 'mitt')
    d = s.fist - s.at((0, 8, 6)); d = d / np.linalg.norm(d); c.blob(s.fist + d * 1.2, (6.6, 6.2, 6), 'mitt'); c.blob(s.fist + V(1, 5, 1.6), (2.6, 3, 2.6), 'mitt', new=False); c.tube([s.fist - d * 5, s.fist - d * 3.4], [5.6], 'fleece')
    for i in (-1, 1): f, F = V(*p['footL' if i < 0 else 'footR']) * (b['stance'], b['leg'] / 9, 1), rot('z', p['toeL' if i < 0 else 'toeR']); hip = s.pel + V(0, -.5, b['hip'] * i); knee, ankle = rig.ik(hip, f + F @ V(-.8, 3.6, 0), b['leg'], b['leg'], (1, .15, .12 * i)); o = lerp(ankle, knee, .6); u = (knee - ankle) / np.linalg.norm(knee - ankle); c.tube([o - u * .7, o + u * .7], [b['shin'] * 1.4], 'fleece')


def dress(s):
    c, p = s.c, s.p; worn = p.get('worn')
    if not p.get('plain') and not p.get('napkin') and not p.get('sash') and not p.get('neck') and not p.get('cook'): cape(s)
    if p.get('cook'): import tablewear; tablewear.upcape(s)
    child = p.get('child'); hold = lid if child else shield
    if worn: hold(s, s.at((-6.8, 5.4 if child else 7.4, .5)), 8, back=True)
    if child: s.shorts('pants', 'skin', 'sock', 'boot')
    elif p.get('slippers'): s.legs('pants', 'pants', None, high=.9); slippers(s)
    else: s.legs('pants', 'boot', 'dark', high=.42)
    if p.get('slated'): slated(s)
    court = p.get('court')
    if court: s.skirt('suit', 'suit', length=5, wide=6.4, tail=1)
    if p.get('robe'): s.skirt('terry', 'collar', length=14, wide=9.8, tail=2)
    elif p.get('vest'): s.skirt('vest', 'vest', length=11, wide=8.8, tail=2)
    s.trunk('terry' if p.get('robe') else 'suit' if court else 'vest' if p.get('vest') else 'shirt', belt='grip', buckle='trim')
    c.new(); w = s.b['chest'][0]                                                               # the bib of her overalls
    if court:                                                       # the shirt between the lapels, a tie, two rows of buttons
        for y0, y1, n in ((3.2, 8, 1.6), (8, 12.8, 3.4)): c.poly([s.at(v) for v in ((w + .2, y0, n - 1), (w + 1.2, y1, n), (w + 1.2, y1, -n), (w + .2, y0, 1 - n))], 'shirt', normal=(.5, .4, .6), new=False)
        c.tube([s.at((w + 1.8, 12, 0)), s.at((w + 1.6, 7, .2)), s.at((w + .8, 3.6, .3))], [.9, 1.5, .6], 'tie')
        for y in (3, 6.4, 9.8): s.line(s.at((w + .9, y, 4.6)), s.at((w + .9, y, 5.2)), hexc('ffd878'))
        c.new()
    for y in () if court or p.get('vest') else np.linspace(2.6, 5.4, 4) if child else np.linspace(3.6, 8.6, 5): c.blob(s.at((.5, y, 0)), (w + .1, 1.6, 4.4), 'pants', R=s.Tw, new=False)
    for z in () if court or p.get('vest') else (3.2, -3.2): c.tube([s.at((w, 6 if child else 9, z)), s.at((w - .6, 8.6 if child else 12.4, z * 1.1)), s.at((-1, 9.4 if child else 13.6, z * 1.2))], [1.1], 'pants', new=False)
    if p.get('napkin'): near, far, tip, mid = s.at((w - 4.6, 13.4, 6.4)), s.at((w + 2, 12.8, -4)), s.at((w + 1, .8, 6)), s.at((w + 3, 8, 4)); c.poly([near, far, mid], 'scarf', normal=(.4, .6, .6)); c.poly([near, mid, tip], 'scarf', normal=(.1, .2, 1), new=False); c.poly([far, mid, tip], 'scarf', normal=(.9, .1, .3), new=False); c.tube([near, tip, far], [.9], 'scarf', new=False)
    if p.get('robe'): robe(s)
    elif p.get('vest'): c.poly([s.at(v) for v in ((w + .4, 7, .8), (w + 1.1, 12.8, 3), (w + 1.1, 12.8, -3), (w + .4, 7, -.8))], 'shirt', normal=(.5, .4, .6)); c.tube([s.at((-3.6, 13.4, 5)), s.at((-6.6, 12, 0)), s.at((-3.6, 13.4, -5))], [2.2], 'vest'); c.blob(s.at((-3.4, 8, 1.4)), (4.6, 6.6, 6.4), 'vest', R=s.Tw); pockets(s); p.get('cave') and rustling(s); p.get('hills') and wallpaper(s)
    if p.get('thimble'): thimbled(s)
    if p.get('molted'): molted(s)
    if p.get('sash'): sashed(s)
    if p.get('neck'): aproned(s)
    if p.get('cook'): tablewear.teatowel(s)
    left = s.arm(-1, 'terry', 'skin', 'skin', 'collar', roll=.44, wrap=.5) if p.get('robe') else s.arm(-1, 'suit' if court else 'shirt', 'skin', 'skin', 'shirt' if court else None, roll=.86 if court else .62 if p.get('cook') else .2, wrap=.3)
    if court:                                                       # shoulders of somebody else
        for i in (-1, 1): c.hull(s.sh[i] + s.Tw @ V(0, 1.6, 1.2 * i), slab(4.6, 2.6, 5.4, 1.6), 'suit', R=s.Tw)
    if not worn: hold(s, left + s.T @ V(*((3.4, -7.6, 1.0) if child else (2.0, 0, 1.0))), -12)
    if p.get('bowl'):                                              # soup for two, and it is still hot
        g = V(*p['handR']) * (1, 1, 0) + V(3.5, 8.4, 2.0); c.blob(g, (6.6, 4.6, 7.0), 'enamel'); c.blob(g + V(0, 2.6, 0), (6.0, 1.7, 6.4), 'plate' if p['bowl'] == 'empty' else 'soup')
        for z, k in () if p['bowl'] == 'empty' else ((-4, 7), (3.4, 10)): c.tube([g + V(np.sin(j * 1.1 + z) * 1.3 + z * .4, 4.8 + j * k / 5, z) for j in range(6)], [1.3, 1.1, .6], 'steam')
    if p.get('floss'):                                             # sugar as large as her head
        g = left + V(1.5, 2, 1); c.tube([g + V(-1, -5, 0), g + V(2, 10, 0)], [1.1], 'trim'); c.new()
        for x, y, z, r in ((2, 13, 0, 5.4), (-2.4, 17, 1, 5.6), (6, 17.4, 0, 5.4), (1.8, 19, 2, 6.4), (2.4, 24, 0, 5), (-.6, 22.4, 1, 4.4)): c.blob(g + V(x, y, z), r, 'floss', new=False)
    if p.get('tool'):
        g = left + V(1, 1, 1); c.tube([g + V(-1.4, -3, 0), g + V(3.4, 7, 0)], [1.3], 'steel')
        for z in (-1, 1): c.tube([g + V(3.4, 7, 0), g + V(4 + 2.2 * z, 10.4 - 1.0 * z, 0)], [1.6], 'steel')
    q, d = machine_arm(s); p.get('parcelled') and parcelled(s); s.off = s.tip = s.fist; s.hilt = q(4)
    if p.get('snow'): furred(s, left)
    if p.get('napkin'): c.tube([s.neck + s.T @ V(-.2 + 5.8 * np.cos(a), -1.2, 6.2 * np.sin(a)) for a in np.linspace(0, 6.283, 17)], [1.5], 'shirt')
    elif p.get('neck'): import hero; c.blob(s.neck + s.T @ V(-.4, -1.0, 0), (6.4, 2.4, 6.8), 'scarf', R=s.T); hero.kerchiefed(s, 5.0, 1)
    elif not p.get('plain') and not p.get('sash'): c.blob(s.neck + s.T @ V(-.4, -1.0, 0), (6.6, 2.8, 7.2), 'scarf', R=s.T); p.get('molted') or c.blob(s.neck + s.T @ V(5.4, -1.6, 2.2), 1.9, 'trim')
    h = s.skull(); Hd = s.Hd; w = np.sin(p['wind'] * 2 * np.pi)
    if p.get('wet'):                                                # it has been to the sea: everything hangs, and it drips
        for z in (-1.6, 1.4): c.tube([h((-7, 6, z)), h((-11.4, 6.4, z)), h((-13.6, -1, z)), h((-13, -9 - w * .4, z * .6)), h((-14, -15 + z, z * .4))], [3, 3.4, 3, 2.2, .5], 'hair', new=z < 0)
        c.tube([h((3, 7, 6.6)), h((5.6, 0, 7.8)), h((5, -8.4, 7))], [1.8, 1.5, .4], 'hair'); [c.tube([h((x, y, z)), h((x, y - 1.6, z))], [.9, .6], 'wetdrop') for x, y, z in ((-14, -17 - 2 * w, .4), (5, -10.6, 7))]
    else: c.tube([h((-7, 6, 0)), h((-13, 9.6 + w * .4, 0)), h((-19, 5 + w, 0)), h((-22, -3 + w * 1.8, 0))], [3.6, 5.2, 4.4, .8], 'hair')       # ponytail
    if p.get('band'): c.tube([h((-9.6 + 1.2 * np.cos(a), 8 + 6 * np.sin(a), 5.8 * np.cos(a))) for a in np.linspace(0, 6.283, 17)], [1.7], 'band')                   # the band of a hat that has been lifted very often
    if p.get('feathered'): feathered(s, h)
    c.blob(h((-8.6, 7.2, 0)), 3.0, 'teal')
    c.blob(h((1.2, 0, 0)), (8.0, 7.8, 7.8), 'skin', R=Hd); c.blob(h((3.0, -3.6, 0)), (5.4, 4.0, 5.4), 'skin', R=Hd, new=False); c.blob(h((9.0, -1.8, .4)), (1.2, 1.2, 1.3), 'skin', R=Hd, new=False)
    c.blob(h((-1.8, 3.6, 0)), (8.8, 7.6, 8.8), 'hair', R=Hd); c.blob(h((-4.6, -.6, 0)), (4.8, 6.0, 7.6), 'hair', R=Hd, new=False)
    c.tube([h((2.4, 8.4, 5.4)), h((5.0, 3.4, 7.4)), h((3.4, -3.8, 7.6))], [2.4, 2.4, .6], 'hair', new=False)                # a strand in front of the ear
    c.tube([h((-3.0, 10.6, 2.0)), h((4.4, 10.2, 3.4)), h((9.4, 5.6, 4.4)), h((9.2, 2.4, 5.4))], [2.0, 3.0, 2.6, .5], 'hair', new=False)      # her fringe falls to one side
    c.tube([h((-2.0, 10.6, -2.0)), h((5.4, 9.8, -2.0)), h((10.6, 5.0, -1.6)), h((11.4, 2.6, -.6))], [2.0, 2.8, 2.2, .4], 'hair', new=False)
    if child and p.get('mask', 'on') != 'off': cardboard(s, h)
    if not child or p.get('mask', 'on') != 'on': s.face(h((6.6, -.2, 4.8)), h((8.8, -.2, -2.8)), hexc('184850'), hexc('8c5020'), lash=True)


def draw(p): return rig.render(p, BUILD, MATS, dress)
def draw_vest(p): return rig.render(p | dict(vest=True), BUILD, VEST, dress)
def draw_cave(p): return rig.render(p | dict(vest=True, cave=True), BUILD, VEST | {'silk': (R('44388c', '6c68c0', '94a8e0', 'b8e8ec', 'f4ffff'), .6, .1)}, dress)
def draw_hills(p): return rig.render(p | dict(vest=True, cave=True, hills=True), BUILD, VEST | {'silk': (R('44388c', '6c68c0', '94a8e0', 'b8e8ec', 'f4ffff'), .6, .1), 'paper': (R('7cac9c', '9cccb0', 'c8e8c8', 'e8fce0'), 0, .1)}, dress)
PARCEL = VEST | {'kraft': (R('54341c', '80502c', 'ac7840', 'd09c5c'), 0, .1), 'string': (R('d8c8a8', 'f4e8c8', 'fff8e4', 'ffffff'), 0, .1), 'silk': (R('44388c', '6c68c0', '94a8e0', 'b8e8ec', 'f4ffff'), .6, .1), 'paper': (R('7cac9c', '9cccb0', 'c8e8c8', 'e8fce0'), 0, .1)}
def draw_parcel(p): return rig.render(p | dict(vest=True, cave=True, hills=True, parcelled=True), BUILD, PARCEL, dress)
# Out at sea: over the vest she wears what Old Cobalt has walked out of. The salt has taken a little color out of the cape.
MOLT = PARCEL | {'molt': (R('080c20', '101a38', '1c2c54', '2c4678', '5c8cc4'), .5, 0), 'rimlit': (R('28487c', '4c7cb0', '88bce0'), .3, .02), 'glint': (R('7ca8d0', 'c4e4f4', 'ffffff'), .8, .1), 'button': (R('54444c', 'a4886c', 'e4d0a4', 'fff8e0'), .5, .1), 'scarf': (R('702c44', 'a83c4c', 'd8564c', 'ee7c64', 'ffb090'), .2), 'wetdrop': (R('58b0e0', 'b0e4fc', 'ffffff'), .9, .1)}
HOUSE = PARCEL | {'felt': (R('8c6424', 'c89838', 'f0c864', 'fff0a8'), .02, .08), 'sole': (R('4c3440', '7c5c5c', 'a88878'), .1, .05), 'cream': (R('b49c8c', 'e4d4bc', 'fcf4e0', 'ffffff'), .05, .1), 'wetdrop': (R('58b0e0', 'b0e4fc', 'ffffff'), .9, .1)}
ROBE = HOUSE | {'terry': (R('9c98b4', 'ccc8d4', 'f0ece4', 'fffcf4', 'ffffff'), 0, .12), 'collar': (R('b4a8b8', 'e4dcd8', 'fffaf0', 'ffffff'), 0, .2), 'cord': (R('5c5490', '8c80bc', 'c0b4e0', 'ece4fc'), .1, .1)}
DAMP = {'hair': (R('4c2414', '7c4c1c', 'b07c30', 'dcac50', 'f8e0a0'), .8, .02)}
def draw_molted(p): return rig.render(p | dict(vest=True, cave=True, hills=True, parcelled=True, molted=True), BUILD, MOLT | (DAMP if p.get('wet') else {}), dress)
def draw_robe(p): return rig.render(p | dict(vest=True, parcelled=True, robe=True), BUILD, ROBE, dress)      # a guest of the white ship, and her own patches are safe below
def draw_band(p): return rig.render(p | dict(vest=True, parcelled=True, robe=True, band=True), BUILD, ROBE | {'band': (R('44307c', '7454b8', 'a484e0', 'dcc8fc'), .2, .1)}, dress)      # after the queue: her ponytail wears the hatband
BAND = {'band': (R('44307c', '7454b8', 'a484e0', 'dcc8fc'), .2, .1)}
# Between two doors, at night: a nightgown with a collar and a cord in the color of her thread, and the red cape round her shoulders like a shawl.
NIGHT = ROBE | BAND | {'terry': (R('8c84b4', 'bcb4d8', 'e4dcf4', 'fcf8ff', 'ffffff'), 0, .1), 'collar': (R('18747c', '34b0a8', '90ecd4', 'dcfcf0'), .1, .1), 'cord': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .1, .1)}
def draw_night(p): return rig.render(p | dict(vest=True, parcelled=True, robe=True, band=True, slippers=True), BUILD, NIGHT, dress)
# At the table of everybody: the same jacket that he has, out of the same coat check, and her cape is a napkin until she takes it back.
TABLE = PARCEL | BAND | {'slate_': (R('143028', '24483c', '346450', '5c8c70'), 0, .06), 'case_': (R('a4acd0', 'd4dcf0', 'f8fcff', 'ffffff'), 0, .1), 'suit': (R('241438', '3c2458', '5c3c80', '8460a8', 'b494d0'), .25, .05), 'pants': (R('1c1434', '302450', '4c3c74', '745c9c', 'a48cc4'), .1, .02), 'tie': (R('0c4450', '18747c', '34b0a8', '90ecd4'), .3, .1)}
def draw_napkin(p, **kw): return rig.render(p | dict(court=True, napkin=True, parcelled=True, band=True, slated=True, feathered=True) | kw, BUILD, TABLE, dress)
def draw_dinner(p, **kw): return rig.render(p | dict(court=True, parcelled=True, band=True, slated=True, feathered=True) | kw, BUILD, TABLE, dress)
# From the three ships: first the cloth of the blackboard on her knee, then a corner of the pillow in her cape.
SEWN = ROBE | BAND | {'slate_': (R('143028', '24483c', '346450', '5c8c70'), 0, .06), 'case_': (R('a4acd0', 'd4dcf0', 'f8fcff', 'ffffff'), 0, .1)}
def draw_slate(p, **kw): return rig.render(p | dict(vest=True, parcelled=True, robe=True, band=True, slated=True) | kw, BUILD, SEWN, dress)
def draw_feather(p, **kw): return draw_slate(p, feathered=True, **kw)
# On the mountain. With the knot her cape is drawn together to one side, where his cloth begins.
PEAK = SEWN | {'fleece': (R('8c7480', 'bca49c', 'e4d4bc', 'fcf4dc', 'ffffff'), 0, .12), 'mitt': (R('5c380c', '98641c', 'd09830', 'f0c860', 'fff0b0'), .1, .08)}
def draw_snow(p, **kw): return rig.render(p | dict(vest=True, parcelled=True, band=True, slated=True, feathered=True, snow=True) | kw, BUILD, PEAK, dress)
def draw_nest(p, **kw): return rig.render(p | dict(vest=True, parcelled=True, band=True, slated=True, feathered=True) | kw, BUILD, SEWN, dress)
def draw_sash(p, **kw): return draw_nest(p, sash=True, **kw)      # for a town that looks at one's clothes
# While it stays Thursday she wears her oldest apron with a pocket for every tool, and the cape is folded into a short neckerchief.
THURSDAY = SEWN | {'apron_': (R('4c3418', '84602c', 'bc9048', 'e4c078', 'fce8b4'), .05, .10), 'hem_': (R('4c1c30', '7c3450', 'ac5c70', 'd89c9c'), .1, .05), 'pocket': (R('5c4438', '94705c', 'c8a47c', 'f0d8a8'), .1, .08)}
def draw_thursday(p, **kw): return rig.render(p | dict(vest=True, parcelled=True, band=True, slated=True, feathered=True, neck=True) | kw, BUILD, THURSDAY, dress)
# At other people's tables: sleeves up, a checked tea towel over the shoulder, and the red cape tied up so that it does not hang in the pot.
def draw_course(p, **kw): import tablewear; return rig.render(p | dict(vest=True, parcelled=True, band=True, slated=True, feathered=True, cook=True) | kw, BUILD, SEWN | tablewear.TOWEL, dress)
# Behind the stove: a vest made of a thimble, with room for one Small.
THIMBLE = SEWN | {'thimble': (R('343c58', '5c6884', '8c98b4', 'bcc8dc', 'f4f8ff'), .9, .02), 'thimrim': (R('5c3414', '9c6420', 'dca038', 'fcd870', 'fffad0'), 1.1, .03)}
def draw_thimble(p, rider=None, **kw): import riders; return rig.render(p | dict(vest=True, parcelled=True, band=True, slated=True, feathered=True, thimble=True, rider=rider or p.get('rider')) | kw, BUILD, THIMBLE | riders.MATS, dress)
CLOAK = SEWN | {'vest': (R('0c0e20', '181c38', '2a3054', '444c78', '747ca4'), .12, .05), 'terry': (R('0c0e20', '181c38', '2a3054', '444c78', '747ca4'), .12, .05), 'collar': (R('241438', '3c2458', '5c3c80', '8460a8'), .1, .05)}
def draw_cloak(p, **kw): return rig.render(p | dict(vest=True, band=True, feathered=True, sash=True, dark=True) | kw, BUILD, CLOAK, dress)      # for one night in the Cabinet
def draw_house(p): return rig.render(p | dict(vest=True, cave=True, hills=True, parcelled=True, slippers=True), BUILD, HOUSE | (DAMP if p.get('wet') else {}), dress)      # she only wanted to see the sea
# For Yesterday: the arm and the mask are cardboard and string, and the chain is made of paper.
CHILD = BUILD | dict(leg=6.6, thigh=3.5, shin=3.0, hip=2.8, foot=1.05, torso=10.4, waist=(4.1, 4.1), chest=(4.6, 4.8), sho=5.4, sho_y=8.6, arm=6.4, upper=2.7, fore=2.4, fist=2.6, stance=.84, lean=1, head_x=1.0, head_y=8.2, size=.84)
CARD = R('4c2c24', '744634', '98664a', 'bc8c68', 'dcb890')
SMALL = MATS | {'plate': (CARD, .05, .08), 'iron': (CARD[:4], 0, .0), 'fist': (CARD[1:], .05, .1), 'dark': (R('8c7454', 'c4ac80', 'f0dcb0'), 0, .1), 'lamp': (R('b08018', 'f0c040', 'fff0a0'), .3, .2), 'teal': (R('14505c', '1c8084', '40b4a8', '98e4cc'), .1, .1), 'card': (R('a898a0', 'e0d2c8', 'fbf4e4', 'ffffff'), 0, .2), 'rind': (CARD[1:], 0, .1), 'string': (R('b49c78', 'f0e0b8', 'fff8e0'), 0, .2),
    'lid': (R('0c1434', '18285c', '284488', '4870b4', '88acdc'), .3, -.02), 'rim': (R('5c2c18', '98502c', 'd08448', 'f4bc7c'), .4, .05), 'knob': (R('241c2c', '443c50', '746c84', 'b4acc0'), .5, .05), 'sock': (R('3c7c74', '64b49c', 'a4e0bc', 'dcfce4'), .1, .1), 'boot': (R('4c3418', '8c6424', 'd0a03c', 'f4d47c'), .4, .05)}


def draw_child(p): return rig.render(p | dict(child=True), CHILD, SMALL, dress)
def draw_court(p): return rig.render(p | dict(court=True), BUILD, COURT, dress)
def draw_plain(p): return rig.render(p | dict(court=True, plain=True), BUILD, COURT, dress)      # her red cloth is on his scarf now


IDLE = pose(handR=(9.5, 22.5, 13), handL=(22, 30, -6), footR=(-7.5, 0, 4.5), footL=(7, 0, -4), elbowR=(-1, -.2, .6))


def poses():
    """One picture of everything she can do, to look at."""
    return dict(
        idle=IDLE,
        shoot=pose(pelvis=(-1, 18, 0), lean=0, twist=24, handR=(27, 31, 8), handL=(-6, 22, -10), open=True, footR=(-10, 0, 4.5), footL=(9, 0, -4), eyes='fierce', wind=.4, elbowR=(0, -1, .3)),
        block=pose(pelvis=(-1, 15.5, 0), lean=12, twist=-20, handL=(18, 30, 0), handR=(0, 19, 13), footR=(-11, 0, 4.5), footL=(9, 0, -4), eyes='fierce', wind=.5),
        whip=pose(pelvis=(4, 17, 0), lean=14, twist=30, handR=(26, 27, 8), handL=(-4, 26, -8), whip=1, footR=(-12, 0, 4.5), footL=(12, 0, -4), eyes='fierce', wind=.3, elbowR=(0, -1, .4)),
        rest=pose(lean=0, pelvis=(0, 19.6, 0), handR=(5, 18, 12), elbowR=(-1, -.2, .6), handL=(13, 28, -4), worn=True, tool=True, nod=8, footR=(-4.5, 0, 4.5), footL=(4.5, 0, -4), wind=.15))


def stills():
    """Poses only the pictures of the story need."""
    seat = dict(pelvis=(-3, 13.5, 0), footR=(8, 0, 4.5), footL=(9, 0, -4), lean=-2, worn=True)
    return dict(sit=pose(wind=.3, nod=2) | seat | dict(handR=(10, 20, 11), handL=(9, 19, -8), elbowR=(-1, -.2, .6)),
                bowl=pose(wind=.6, nod=6) | seat | dict(bowl=True, handR=(13, 22, 9), handL=(13, 22, -6), elbowR=(-.6, -1, .6)),
                floss=pose(wind=.4, nod=-2) | seat | dict(floss=True, handR=(9, 19, 11), handL=(15, 26, -3), elbowR=(-1, -.2, .6)),
                away=pose(lean=0, pelvis=(0, 19.6, 0), nod=-6, handR=(3, 18, 12), handL=(-1, 19, -8), elbowR=(-1, -.2, .6), footR=(-3.5, 0, 4.5), footL=(4, 0, -4), wind=.5, worn=True))


def greeting(out):
    """What she does for him, see hero.py: the cloth is at her neck, for some time in her arm, and a thumb goes up."""
    calm = dict(worn=True, handL=(6, 19, -8), footR=(-4.5, 0, 4.5), footL=(5, 0, -4), lean=0, pelvis=(0, 19.6, 0))
    stand = pose(handR=(4, 18, 12), wind=.2, elbowR=(-1, -.2, .6)) | calm
    fist = pose(handR=(24, 28, 9), twist=22, wind=.4, elbowR=(0, -1, .3)) | calm | dict(lean=3)
    past = pose(handR=(-25, 25, 12), twist=-20, wind=.4, nod=4, elbowR=(0, -1, .4)) | calm
    cloth = pose(handR=(4, 18, 12), wind=.6, nod=8, elbowR=(-1, -.2, .6), eyes='shut') | calm | dict(handL=(7, 32, 3), elbowL=(.4, -1, -.6))
    arm = cloth | dict(handR=(14, 24, 8), handL=(8, 30, 15), elbowL=(1, -.6, .4), twist=14, nod=12)
    out['fist'] = [mix(stand, fist, .5) | dict(worn=True), fist]; out['past'] = [mix(stand, past, .5) | dict(worn=True), past]
    out['cloth'] = [mix(stand, cloth, .6) | dict(worn=True), cloth]; out['arm'] = [mix(stand, arm, .6) | dict(worn=True), arm]
    up = IDLE | dict(handR=(22, 35, 10), handL=(9, 22, -9), elbowR=(0, -1, .3), thumb=True, nod=-4)
    out['thumb'] = [mix(IDLE, up, .5), up, up | dict(bob=.6, wind=.3)]
    seat = dict(worn=True, pelvis=(-3, 5.2, 0), lean=-10, footR=(13, 0, 5), footL=(11, 0, -5), handR=(10, 13, 12), handL=(9, 14, -8), elbowR=(-.6, -.6, .8), elbowL=(-.6, -.6, -.8))
    out['sit'] = [pose(wind=i / 4, nod=-8, bob=.5 * np.sin(i / 2 * np.pi)) | seat for i in range(4)]


def frames():
    """The names are those of the hero: a blow with the fist, the arm as a chain, the open hand, and the shield for what she does for both."""
    P = poses(); F = champion.frames(); fierce = dict(eyes='fierce'); steps = (.35, .65, .85, 1)
    out = {'idle': [IDLE | dict(wind=i / 6, bob=.6 * np.sin(i / 3 * np.pi)) for i in range(6)]}
    to = lambda goal, ts=steps: [mix(IDLE, goal, t) | dict(wind=.1 + t * .8) for t in ts]
    back = pose(pelvis=(-3, 17, 0), lean=-4, twist=-34, handR=(-12, 25, 13), handL=(13, 29, -6), footR=(-11, 0, 5), footL=(8, 0, -4), elbowR=(-1, .2, .8), **fierce)
    hit = pose(pelvis=(7, 15.5, 0), lean=26, twist=36, handR=(28, 25, 6), handL=(-6, 25, -9), footR=(-15, 0, 4), footL=(15, 0, -4), toeR=-32, flare=1, wind=.5, elbowR=(-.2, -.6, 1), **fierce)
    out['wind'] = to(back); out['slash'] = [mix(back, hit, .6) | fierce, hit, mix(hit, IDLE, .35) | fierce, mix(hit, IDLE, .7)]
    pull = back | dict(handR=(-10, 31, 13)); lash = P['whip']
    out['draw'] = to(pull); out['stab'] = [lash | dict(whip=.55), lash | dict(wind=.5), lash | dict(whip=.6, wind=.7), mix(lash, IDLE, .7)]
    high = pose(pelvis=(-2, 20.5, 0), lean=-10, twist=-14, handR=(3, 50, 9), handL=(10, 27, -7), footR=(-9, 0, 5), footL=(8, 0, -4), toeR=-15, elbowR=(-.6, .3, 1), **fierce)
    air = pose(pelvis=(7, 24, 0), lean=20, twist=10, handR=(18, 44, 8), handL=(-4, 32, -8), footR=(-9, 6, 4), footL=(12, 9, -4), toeR=-40, toeL=-10, flare=1.3, wind=.2, elbowR=(-.4, .4, 1), **fierce)
    down = pose(pelvis=(8, 13, 0), lean=36, twist=24, handR=(25, 11, 7), handL=(-4, 22, -9), footR=(-16, 0, 5), footL=(15, 0, -4), toeR=-35, flare=1.6, wind=.45, nod=-8, elbowR=(-.2, .6, 1), **fierce)
    out['raise'] = to(high); out['final'] = [air, down, down | dict(wind=.7, flare=1), mix(down, IDLE, .4) | fierce, mix(down, IDLE, .75)]
    fire = P['shoot']; load = fire | dict(handR=(17, 27, 10), handL=(-3, 24, -10), lean=4, wind=.8)
    out['gather'] = [mix(IDLE, load, .5), *(mix(load, load | dict(handR=(21, 29, 9)), t) | dict(wind=.3 + .5 * t) for t in (0, .5, 1))]
    out['cast'] = [fire, fire | dict(handR=(22, 34, 9), lean=-5, wind=.6), mix(fire, IDLE, .7) | dict(wind=.8)]
    guard = P['block']; out['guard'] = [guard, guard | dict(handL=(21, 32, 0), wind=.65), mix(guard, IDLE, .5)]
    out['shield'] = to(guard | dict(handL=(13, 29, -2)))
    k = F['kick'][0]; kick = pose(**{n: k[n] for n in ('pelvis', 'lean', 'twist', 'footL', 'footR', 'toeR', 'eyes', 'flare', 'wind', 'nod')}, handR=(-2, 27, 12), handL=(6, 33, -9))
    out['kick'] = [kick, kick | dict(wind=.5), mix(kick, IDLE, .6)]
    for name in ('hurt', 'down'): out[name] = [f | dict(handR=(4, 20, 12) if name == 'hurt' else (15, 16, 8), handL=tuple(np.array(f['handL']) + (3, -2, 0))) for f in F[name]]
    out['rest'] = [P['rest'] | dict(wind=i / 6, bob=.5 * np.sin(i / 3 * np.pi)) for i in range(6)]
    greeting(out); out['back'] = rig.behind(out['idle'])
    return out


def draw_told(p):
    """As the Baron draws her while he tells his plan."""
    import pencil; return pencil.drawn(draw_sash, 2)(p)
