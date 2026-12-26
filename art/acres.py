"""Unsold Acres, the map of the free roam prototype: shapes that have grown, cut into tiles.

python3 acres.py     assets/acres.png (16 pixels for a tile) and core/acres.txt

The text has a row for each row of tiles, first what is there and then whose area it is:
'#' shut, '.' open, '1' to '9' one of the fields of tall grass; g graveyard, n neon, c cinder, m meadow.
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from raster import hexc

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, S = 60, 45, 16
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
        m = kind == k; e = m & near(~m & ~np.isin(kind, (CLEAR, GRASS, FORT)), 2); img[e] *= .8
    deep = ndimage.distance_transform_edt(np.isin(kind, (WATER, SLAG)))
    m = kind == WATER; img[m] = ramp('24507c', '2c6090', '3874a4')[np.clip((deep[m] / 5).astype(int), 0, 2) * -1 + 2]; img[m & (deep <= 2)] = hexc('8cc4dc')
    img[m & (noise(.5, 21) > .6) & (yy % 5 == 0)] = hexc('78b4d8')
    m = kind == SLAG; img[m] = ramp('a02c1c', 'e45c20', 'ff8c30')[np.clip((deep[m] / 4).astype(int), 0, 2)]; img[m & (noise(.8, 31) > .3) & (deep > 5)] = hexc('ffd060'); img[m & (deep <= 3)] = hexc('4c1c1c')
    m = kind == FORT; img[m] = ramp('8c8478', '9a9284', 'a8a090')[lv[m]]; img[m & (((yy + (xx // 20 % 2) * 8) % 16 == 0) | (xx % 20 == 0))] = hexc('7a7268')
    return img


def rise(img, m, tall, top, face, joint):
    """Something m stands up: its lower edge is a face, so high in pixels."""
    front = m & ~np.roll(m, -tall, 0); img[m] = hexc(top); img[front] = hexc(face)
    img[front & (((yy % 6) == 0) | ((xx + yy // 6 % 2 * 5) % 10 == 0))] = hexc(joint); img[m & ~np.roll(m, 2, 0)] = np.minimum(np.array(hexc(top)) * 1.28, 255); img[m & ~np.roll(m, -1, 0)] = hexc('1c1624')
    shade = np.roll(m, 5, 0) & ~m; img[shade] *= .7


def build(img):
    c = kind == CLIFF; rise(img, c, 14, '8c8298', '5c5068', '443a50'); rise(img, kind == WALL, 13, 'a49ab0', '6e6480', '544a66')
    over = (kind == ROAD) & (water | slag); edge = over & near(~(kind == ROAD), 2)
    img[over] = hexc('a4744a'); img[over & ((xx + yy) % 8 < 2)] = hexc('704a34'); img[edge] = hexc('54342c')
    up = (kind == ROAD) & cliff; img[up] = hexc('c4b8b4'); img[up & (yy % 6 >= 4)] = hexc('7c6e78')


def crown(rng, colors, size, tall=1.0, spots=None):
    """A tree with a crown of a few balls, the light from the upper right."""
    w = int(size * 2.6); h = int(size * 2.4 * tall) + 6; img = Image.new('RGBA', (w, h)); a = np.zeros((h, w, 4), np.uint8); z = np.full((h, w), -9.); lit = np.zeros((h, w))
    j, i = np.mgrid[0:h, 0:w]
    for n in range(9):
        t = rng.random() * 6.28; d = 0 if n == 0 else size * .55; q = size * (.62 if n == 0 else rng.uniform(.38, .5)); x, y = w / 2 + math.cos(t) * d, size * 1.1 * tall + math.sin(t) * d * .85 * tall
        u, v = (i - x) / q, (j - y) / q; s = 1 - u * u - v * v; up = np.sqrt(np.maximum(s, 0)) * q; m = (s > 0) & (up > z); z[m] = up[m]; lit[m] = (u * .45 - v * .75 + np.sqrt(np.maximum(s, 0)) * .45)[m]
    lit += np.random.RandomState(rng.randrange(9999)).rand(h, w) * .3 - .15; m = z > -9; a[m, :3] = np.array([hexc(c) for c in colors], np.uint8)[np.clip(((lit[m] + .5) * 2.7).astype(int), 0, 3)]; a[m, 3] = 255
    rim = m & ~ndimage.binary_erosion(m); a[rim, :3] = np.array(hexc(colors[0])) * .6
    trunk = (np.abs(i - w / 2) < 2) & (j > size * 1.6 * tall) & (j < h - 1) & ~m; a[trunk] = (*hexc('3c2830'), 255)
    if spots:
        for _ in range(4):
            x, y = rng.randrange(w), rng.randrange(h - 6)
            if m[y, x]: a[y:y + 2, x:x + 2][m[y:y + 2, x:x + 2]] = (*hexc(rng.choice(spots)), 255)
    img = Image.fromarray(a); return img


def house(rng):
    w, t = rng.randrange(20, 34), rng.randrange(26, 52); top = rng.randrange(7, 12); img = Image.new('RGBA', (w, t + top)); d = ImageDraw.Draw(img); base = rng.choice((('2c2850', '3e3868'), ('342a5a', '483a74'), ('282c54', '38406c')))
    d.rectangle((0, 0, w - 1, top), fill='#' + base[1], outline='#14102a'); d.rectangle((0, top, w - 1, t + top - 1), fill='#' + base[0], outline='#14102a'); d.line((1, top + 1, w - 2, top + 1), fill='#6a5c9c')
    for y in range(top + 5, t + top - 7, 7):
        for x in range(4, w - 6, 6):
            on = rng.random(); d.rectangle((x, y, x + 2, y + 3), fill='#ffe08c' if on < .3 else '#6ce4f4' if on < .42 else '#f07cd0' if on < .5 else '#1c183a')
    if rng.random() < .4:
        c = rng.choice(('#ff5cc8', '#5ce6fa', '#ffd860')); x = rng.randrange(3, w - 12); y = rng.randrange(top + 3, t); d.rectangle((x - 1, y - 1, x + 10, y + 6), fill='#14102a'); d.rectangle((x, y, x + 9, y + 5), outline=c); d.line((x + 2, y + 3, x + 7, y + 3), fill=c)
    return img


def chimney(rng):
    img = Image.new('RGBA', (34, 62)); d = ImageDraw.Draw(img)
    for e in (3, 2, 1, 0): d.ellipse((7 + e * 4, 18 - e * 6, 21 + e * 5, 30 - e * 6), fill='#' + ('9a8c90', '82767e', '6a6068', '564e58')[e])
    d.rectangle((6, 28, 18, 60), fill='#8a4838', outline='#341c20'); d.rectangle((14, 29, 17, 59), fill='#b0644c'); d.rectangle((5, 26, 19, 31), fill='#ffb050', outline='#341c20')
    for y in range(35, 60, 5): d.line((7, y, 17, y), fill='#6a3430')
    return img


def grave(rng):
    img = Image.new('RGBA', (13, 17)); d = ImageDraw.Draw(img)
    if rng.random() < .3: d.rectangle((5, 0, 7, 15), fill='#a4a4ba', outline='#3a3850'); d.rectangle((1, 4, 11, 6), fill='#a4a4ba', outline='#3a3850')
    else: d.rounded_rectangle((1, 1, 11, 20), 5, fill='#9696ae', outline='#3a3850'); d.line((9, 5, 9, 15), fill='#c0c0d4'); d.line((4, 6, 7, 6), fill='#5c5c78'); d.line((4, 9, 6, 9), fill='#5c5c78')
    return img


def bare(rng):
    img = Image.new('RGBA', (30, 36)); d = ImageDraw.Draw(img)
    def limb(x, y, a, n, w):
        if n < 4: return
        u, v = x + math.cos(a) * n, y - math.sin(a) * n; d.line((x, y, u, v), fill='#4c4662', width=w); limb(u, v, a + rng.uniform(.3, .7), n * .68, max(w - 1, 1)); limb(u, v, a - rng.uniform(.3, .7), n * .68, max(w - 1, 1))
    limb(15, 35, 1.57, 12, 3); return img


def things(im):
    rng = random.Random(4); d = ImageDraw.Draw(im); free = np.isin(kind, OPEN); solid = kind == T
    for y in range(2, H * S, 4):                                       # tall grass
        for x in range(rng.randint(0, 3), W * S, 4):
            if kind[y, x] == GRASS: h = rng.randint(4, 7); d.line((x, y, x + rng.choice((-1, 0, 1)), y - h), fill='#' + rng.choice(BLADES[zone[y, x]]))
    for _ in range(900):                                               # small things on the ground
        x, y = rng.randrange(W * S), rng.randrange(H * S); z = zone[y, x]
        if kind[y, x] == CLEAR and z == M: d.rectangle((x, y, x + 1, y + 1), fill=rng.choice(('#fff4b0', '#ffb8cc', '#ffffff', '#f8d060')))
        elif kind[y, x] in (ROAD, CLEAR): d.line((x, y, x + 1, y), fill=tuple(int(v * .84) for v in im.getpixel((x, y))[:3]))
    kinds = {
        M: [crown(rng, ('1c4a30', '2c6c3a', '4a9446', '78bc54'), rng.uniform(10, 14), spots=('fff4b0', 'ffb8cc', 'ffffff')) for _ in range(8)],
        C: [crown(rng, ('321e22', '4c2a28', '70402e', '9c5c38'), rng.uniform(9, 13)) for _ in range(8)],
        G: [crown(rng, ('1c1c30', '2a2c44', '3e425c', '5a607c'), rng.uniform(9, 13), 1.25) for _ in range(8)]}
    bush = {z: [crown(rng, c, rng.uniform(5, 7), .8) for _ in range(5)] for z, c in ((M, ('1c4a30', '2c6c3a', '4a9446', '78bc54')), (C, ('321e22', '4c2a28', '70402e', '9c5c38')), (G, ('1c1c30', '2a2c44', '3e425c', '5a607c')), (N, ('201a40', '342c5c', '4c4480', '6a60a4')))}
    spots = []
    for j in range(0, H * S + 20, 11):
        for i in range(-4, W * S + 8, 13): spots.append((j + rng.randint(-4, 4), i + rng.randint(-5, 5)))
    for y, x in sorted(spots):
        q, p = min(max(y, 0), H * S - 1), min(max(x, 0), W * S - 1)
        if not solid[q, p] or not solid[max(q - 3, 0):q + 3, max(p - 4, 0):p + 5].all(): continue
        z = zone[q, p]; room = 0                                       # pixels up to the next open ground, which must stay visible
        while room < 60 and q - room > 0 and not free[q - room, max(p - 8, 0):p + 9].any(): room += 1
        if q - room <= 0: room = 60
        h = rng.random()
        if z == N: o = house(rng) if room > 34 and rng.random() < .5 else rng.choice(bush[N]) if rng.random() < .3 else None
        elif z == G and h < .22: o = grave(rng)
        elif z == G and h < .34 and room > 26: o = bare(rng)
        elif z == C and h < .045 and room > 40: o = chimney(rng)
        else: o = rng.choice(kinds[z]) if room > 22 else rng.choice(bush[z])
        if o is None: continue
        if z == M and h < .25: o = rng.choice(bush[z])
        if o.height > room + 8: o = rng.choice(bush[z])
        d.ellipse((x - o.width * .4, y - 4, x + o.width * .32, y + 3), fill=tuple(int(v * .6) for v in SOIL[z][0])); im.paste(o, (x - o.width // 2, y - o.height + 2), o)


if __name__ == '__main__':
    rows, areas = tiles()
    with open(f'{HERE}/../core/acres.txt', 'w') as f: f.write('\n'.join(rows + areas) + '\n')
    img = ground(); build(img); im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); things(im)
    im = im.quantize(200, method=Image.MEDIANCUT, dither=Image.NONE); im.save(f'{HERE}/../assets/acres.png', optimize=True)
    print('acres', im.size, os.path.getsize(f'{HERE}/../assets/acres.png') // 1024, 'KB')
