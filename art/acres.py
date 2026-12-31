"""Unsold Acres, the map of the free roam prototype: shapes that have grown, cut into tiles.

python3 acres.py     assets/acres.png (32 pixels for a tile, only the ground), acres_things.png and acresart.go (what stands on it, see acres_things.py),
                     acres_map.png (everything, small), acres_clouds.png and core/acres.txt

The text has a row for each row of tiles, first what is there and then whose area it is:
'#' shut, '.' open, '1' to '9' one of the fields of tall grass; g graveyard, n neon, c cinder, m meadow.
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from raster import hexc

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, S = 60, 45, int(os.environ.get('ACRES', 32))     # the text is cut at 16 pixels for a tile, as it always was
Q = S // 16
yy, xx = np.mgrid[0:H * S, 0:W * S]; X, Y = ((xx + .5) / S).astype(np.float32), ((yy + .5) / S).astype(np.float32)


def noise(size, seed):
    r = np.random.RandomState(seed); n = r.rand(int(H / size) + 3, int(W / size) + 3).astype(np.float32)
    u, v = X / size, Y / size; i, j = v.astype(int), u.astype(int); a, b = v - i, u - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    return (n[i, j] * (1 - a) * (1 - b) + n[i + 1, j] * a * (1 - b) + n[i, j + 1] * (1 - a) * b + n[i + 1, j + 1] * a * b) * 2 - 1


rough = noise(3, 1) * .7 + noise(1, 2) * .3; wob = noise(5, 3)


def blob(x, y, rx, ry, turn=0, k=.45):
    c, s = math.cos(turn), math.sin(turn); dx, dy = X - x, Y - y
    return np.hypot((dx * c + dy * s) / rx, (dy * c - dx * s) / ry) < 1 + k * rough


def curve(pts):
    p = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, 14, endpoint=False):
            out.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    return out + [pts[-1]]


def line(pts, w):
    d = np.full(X.shape, 99, np.float32); c = curve(pts)
    for (ax, ay), (bx, by) in zip(c, c[1:]):
        vx, vy = bx - ax, by - ay; t = np.clip(((X - ax) * vx + (Y - ay) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(X - ax - t * vx, Y - ay - t * vy))
    return d < w * (1 + .22 * wob + .12 * rough)


def union(masks): return np.any(list(masks), axis=0)


def near(m, n): return ndimage.binary_dilation(m, iterations=n)


# --- the shapes, in tiles ---
ROADS = [[(27, 41), (24, 37), (28, 34), (29, 31), (29, 27)], [(29, 31), (22, 32), (19, 26), (20, 18), (27, 13), (35, 13)], [(35, 13), (40, 14), (43, 18), (42, 23), (45, 25), (50, 25), (54, 27)], [(35, 13), (33, 16), (33, 19)],
         [(27, 41), (20, 42), (16, 38), (11, 36)], [(11, 36), (5, 32), (3, 24), (6, 17), (9, 9)], [(27, 41), (33, 42), (37, 35), (42, 34), (47, 34.6), (52, 32.6), (54, 27)], [(54, 27), (57, 21), (53, 17), (54, 10), (50, 6), (45, 5)],
         [(9, 9), (14, 5), (18, 7), (24, 4), (31, 3), (38, 5), (45, 5)], [(20, 18), (18, 16), (15, 14)], [(19, 24), (16, 22), (13, 21)]]
PATHS = [[(36.5, 36), (34, 37)], [(54, 11), (57, 11)], [(34, 41.5), (39, 42.5), (43, 41), (46, 42.8), (50, 42)]]
road = union([line(r, 1.0) for r in ROADS] + [line(r, .85) for r in PATHS])
water = line([(22, -2), (21, 5), (22, 9), (18, 15), (17, 23), (13, 27), (6, 26), (-2, 29)], .95) | line([(21.5, 3), (16, 1.6), (9, 2.4), (4, 5.6), (2.6, 11.5), (4.5, 16.8), (9, 17.6), (13, 17), (17.6, 19)], .75) \
    | blob(26, 9.5, 1.8, 1.2) | blob(54, 41.8, 2.4, 1.3, .2)
slag = line([(39.5, 17), (39.8, 21), (38.8, 25), (41, 29), (39.6, 33), (42.5, 37), (48, 38.4), (54, 36.4), (62, 37)], .8) | blob(48.5, 38.6, 3.4, 1.5, .1)
cliff = line([(18, 13), (23, 12.6), (27, 15.2), (32, 14.6), (36.5, 15.4), (39.5, 18), (43.5, 20), (47.5, 18), (52, 18.6), (56, 16.4), (62, 17.5)], .62)
clear = union([blob(9, 9, 4.6, 3.4, .4), blob(45, 5, 4.4, 2.8, -.3), blob(54, 27, 3.6, 4.2), blob(11, 36, 4.4, 3.2, .3), blob(27, 41, 4.6, 2.6), blob(33.8, 37, 1.6, 1), blob(57, 11, 1.8, 1.5), blob(50, 42, 2.2, 1.3)])
FIELDS = [(14, 13.5, 4.2, 3.6, .5), (9.5, 21.6, 4.8, 2.9, -.1), (15, 31, 4.6, 3.6, -.5), (31, 8, 4.4, 4, .2), (44.5, 11.5, 4.2, 4.6, .4), (49.3, 21.9, 4.6, 2.3, .15), (47.5, 30, 4.6, 3.6, -.4), (21.5, 37, 3.6, 2.6, .4), (35.5, 29.5, 4.2, 3, .5)]
# where a field has grown over a road, so that it cannot be walked past
OVER = [(6.4, 15, 2.4, 2.2), (4.2, 22.6, 2.8, 2.4), (20.4, 31.6, 2.6, 2.4), (31, 3.4, 3.2, 2.6), (41.6, 15.6, 2.8, 2.6), (48.6, 25, 2.8, 2.2), (49, 34, 3, 2.4), (24.4, 36.6, 2.4, 2.4), (37.4, 34.8, 2.8, 2.6)]
over = [blob(*o, k=.3) for o in OVER]; fields = [blob(*f) | o for f, o in zip(FIELDS, over)]
r = np.hypot((X - 31) / 1.12, Y - 22) + .55 * wob; ang = np.arctan2(Y - 22, X - 31); r += .8 * np.sin(3 * ang + 2.2) + .5 * np.sin(2 * ang - .6)
fort = r < 6.6; wall = (r > 5.7) & (r < 6.9) & ~((np.abs(X - 29.2) < 1.3) & (Y > 22)) & ~((np.abs(X - 33.2) < 1.3) & (Y < 22))

# the areas are whatever river, cliff and slag stream leave between them
G, N, C, M = range(4)
parts, _ = ndimage.label(~(water | slag | cliff)); zone = np.full(X.shape, -1)
for i, (a, b) in ((G, (9, 9)), (N, (47, 5)), (C, (54, 27)), (M, (11, 36)), (M, (9, 22)), (M, (0, 1)), (M, (50, 43))): zone[parts == parts[b * S, a * S]] = i
zone = zone[tuple(ndimage.distance_transform_edt(zone < 0, return_distances=False, return_indices=True))]
zone[blob(33.6, 37.4, 3.4, 2, .2)] = N; zone[blob(57.4, 11, 2.6, 2.7)] = M     # pieces that grew where nobody expects them

T, ROAD, GRASS, CLEAR, WATER, WALL, FORT, SLAG, CLIFF = range(9); kind = np.zeros(X.shape, int)
kind[clear] = CLEAR; kind[union(fields) & ~clear] = GRASS; kind[water] = WATER; kind[slag] = SLAG; kind[cliff] = CLIFF; kind[road] = ROAD; kind[fort] = FORT; kind[wall] = WALL; kind[union(over) & (road | clear)] = GRASS
OPEN = (ROAD, GRASS, CLEAR, FORT)


def tiles():
    rows, areas = [], []
    for y in range(H):
        row = ''; area = ''
        for x in range(W):
            j, i = y * S + S // 2, x * S + S // 2; k = kind[j, i]
            c = '#' if k not in OPEN or x in (0, W - 1) or y in (0, H - 1) else str(next(n for n, f in enumerate(fields) if f[j, i]) + 1) if k == GRASS else '.'
            row += c; area += 'gncm'[zone[j, i]]
        rows.append(row); areas.append(area)
    return rows, areas


# --- the picture ---
ramp = lambda *c: np.array([hexc(x) for x in c], np.float32)
SOIL = [ramp('201e34', '28263e', '302e48'), ramp('141028', '1a1634', '221c40'), ramp('241820', '2e1e24', '38262a'), ramp('1e4a34', '265a3a', '306a40')]
PATH = [ramp('6e6a80', '8a869a', '9e9aac'), ramp('3e3860', '4e4874', '5c5686'), ramp('5c4846', '705852', '826860'), ramp('b8925c', 'd2ae74', 'e2c48c')]
LAWN = [ramp('4c5064', '5a5e72', '686c80'), ramp('2c2650', '363060', '423a70'), ramp('4a3636', '584240', '664e4a'), ramp('62a04c', '74b458', '88c468')]
DEEP = [ramp('3a5258', '446066', '506e72'), ramp('54206a', '682a7e', '7c3692'), ramp('8a3c26', 'a24c2c', 'b85e34'), ramp('3e8a40', '4a9a46', '58aa4e')]
BLADES = [('9cb8b0', '7a9896', 'c0d4c8'), ('f060d0', '60d8f0', 'b850c8'), ('ffa844', 'e87830', 'ffd070'), ('b0e468', '88cc58', 'f4ec88')]


def level(n=3, seed=5):
    v = noise(1.6, seed) * .7 + noise(.4, seed + 1) * .45; return np.clip(((v + .75) / 1.5 * n).astype(int), 0, n - 1)


def ground():
    lv = level(); img = np.zeros(X.shape + (3,), np.float32)
    for z in range(4):
        for k, colors in ((T, SOIL), (ROAD, PATH), (CLEAR, LAWN), (GRASS, DEEP)): m = (zone == z) & (kind == k); img[m] = colors[z][lv[m]]
    for k in (ROAD, CLEAR):                                             # an edge of trodden earth
        m = kind == k; e = m & near(~m & ~np.isin(kind, (CLEAR, GRASS, FORT)), 2 * Q); img[e] *= .8
    deep = ndimage.distance_transform_edt(np.isin(kind, (WATER, SLAG)))
    m = kind == WATER; img[m] = ramp('24507c', '2c6090', '3874a4')[np.clip((deep[m] / 5 / Q).astype(int), 0, 2) * -1 + 2]; img[m & (deep <= 2 * Q)] = hexc('8cc4dc')
    img[m & (noise(.5, 21) > .6) & (yy % (5 * Q) < Q)] = hexc('78b4d8')
    m = kind == SLAG; img[m] = ramp('a02c1c', 'e45c20', 'ff8c30')[np.clip((deep[m] / 4 / Q).astype(int), 0, 2)]; img[m & (noise(.8, 31) > .3) & (deep > 5 * Q)] = hexc('ffd060'); img[m & (deep <= 3 * Q)] = hexc('4c1c1c')
    m = kind == FORT; img[m] = ramp('8c8478', '9a9284', 'a8a090')[lv[m]]; img[m & (((yy // Q + (xx // Q // 20 % 2) * 8) % 16 == 0) | (xx // Q % 20 == 0))] = hexc('7a7268')
    return img


def rise(img, m, tall, top, face, joint):
    """Something m stands up: its lower edge is a face, so high in pixels."""
    v, u = yy // Q, xx // Q; front = m & ~np.roll(m, -tall * Q, 0); img[m] = hexc(top); img[front] = hexc(face)
    img[front & (((v % 6) == 0) | ((u + v // 6 % 2 * 5) % 10 == 0))] = hexc(joint); img[m & ~np.roll(m, 2 * Q, 0)] = np.minimum(np.array(hexc(top)) * 1.28, 255); img[m & ~np.roll(m, -1, 0)] = hexc('1c1624')
    shade = np.roll(m, 5 * Q, 0) & ~m; img[shade] *= .7


def build(img):
    c = kind == CLIFF; rise(img, c, 14, '8c8298', '5c5068', '443a50'); rise(img, kind == WALL, 13, 'a49ab0', '6e6480', '544a66')
    over = (kind == ROAD) & (water | slag); edge = over & near(~(kind == ROAD), 2 * Q)
    img[over] = hexc('a4744a'); img[over & ((xx + yy) // Q % 8 < 2)] = hexc('704a34'); img[edge] = hexc('54342c')
    up = (kind == ROAD) & cliff; img[up] = hexc('c4b8b4'); img[up & (yy // Q % 6 >= 4)] = hexc('7c6e78')


def small(img):
    """Blades, flowers, stones and tracks on the bare ground."""
    H_, W_ = kind.shape; r = np.random.default_rng(5); fine = noise(.16, 7); img *= (1 + .06 * fine)[..., None]
    for _ in range(26000):
        x, y = int(r.integers(3, W_ - 4)), int(r.integers(7, H_ - 3)); k, z = kind[y, x], zone[y, x]
        if k in (CLEAR, T):
            h = int(r.integers(3, 6)); c = (LAWN if k == CLEAR else DEEP)[z][2] * (1.12 if k == CLEAR else .72); img[y - h:y, x] = c; img[y - h + 1:y, x + 1] = c * .74
            if k == CLEAR and z == M and r.random() < .06: img[y - h - 1:y - h + 1, x:x + 2] = hexc(('fff4b0', 'ffb8cc', 'ffffff', 'f8d060')[int(r.integers(4))])
        elif k == ROAD and r.random() < .3: img[y:y + 2, x:x + 3] *= .82; img[y - 1, x:x + 2] = np.minimum(img[y - 1, x:x + 2] * 1.1, 255)


def tall(img, dark):
    """The high grass stands up, each blade darker in a shadow and at its foot."""
    r = np.random.default_rng(6); at = np.argwhere(kind == GRASS); at = at[np.sort(r.permutation(len(at))[:len(at) // 17])]; at = at[at[:, 0] > 18]
    colors = [np.stack([DEEP[z][0] * .8, DEEP[z][2], (DEEP[z][2] + hexc(BLADES[z][0])) / 2, hexc(BLADES[z][0]), hexc(BLADES[z][2])]) for z in range(4)]
    for y, x in at:
        h, t, lean = int(r.integers(9, 17)), int(r.integers(0, 3)), int(r.integers(-2, 3)); c = colors[zone[y, x]]; lit = 1 - .4 * dark[y, x]
        for s in range(h): img[y - s, min(max(x + round(lean * (s / h) ** 2), 0), img.shape[1] - 1)] = c[min(int(s / h * 3) + t, 4) if s > 2 else 0] * lit


def save(im, name, colors=0):
    path = f'{HERE}/../assets/{name}.png'; im = im.quantize(colors, method=Image.MEDIANCUT if im.mode == 'RGB' else Image.FASTOCTREE, dither=Image.NONE) if colors else im; im.save(path, optimize=True); print(name, im.size, os.path.getsize(path) // 1024, 'KB')


def art(lies, spots):
    names = list(lies); row = lambda v: '\t{' + ', '.join(map(str, v)) + '},'
    go = ['// Code generated by art/acres.py. DO NOT EDIT.', '', 'package main', '', '// acresKinds are the pictures of what stands on the free map: X, Y, Width and Height in the sheet and the foot in it.', 'var acresKinds = [...][6]int16{'] + [row(lies[n]) for n in names]
    return go + ['}', '', '// acresThings are where they stand: which one, and where its foot is on the map. From back to front.', 'var acresThings = [...][3]int16{'] + [row((names.index(n), x, y)) for n, x, y in spots] + ['}', '']


if __name__ == '__main__':
    if S == 16:                                                          # only the text
        rows, areas = tiles()
        with open(f'{HERE}/../core/acres.txt', 'w') as f: f.write('\n'.join(rows + areas) + '\n')
        sys.exit()
    subprocess.run([sys.executable, __file__], env=os.environ | {'ACRES': '16'}, check=True)
    import acres_things
    img = ground(); build(img); small(img); spots = acres_things.planted(kind, zone, kind == T, np.isin(kind, OPEN)); img, dark = acres_things.shaded(img, spots); tall(img, dark)
    sheet, lies = acres_things.sheet(); save(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)), 'acres', 160); save(Image.fromarray(sheet), 'acres_things', 200); save(Image.fromarray(acres_things.clouds()), 'acres_clouds')
    save(acres_things.whole(img, spots).resize((640, 480), Image.BOX), 'acres_map', 200); open(f'{HERE}/../acresart.go', 'w').write('\n'.join(art(lies, spots))); print(len(spots), 'things')
