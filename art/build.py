"""Renders all sprites, packs them into assets and writes atlas.go.

python3 build.py          sprites and props
python3 scene.py          layers of the diorama
"""
import os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
import hero, hopper
from raster import hexc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets'); os.makedirs(OUT, exist_ok=True)


def crop(img):
    ys, xs = np.nonzero(img[..., 3]); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def pack(items, width):
    """Shelf packing, highest first. items: list of (w, h); returns positions and height."""
    pos = [None] * len(items); x = y = shelf = 0
    for i in sorted(range(len(items)), key=lambda i: -items[i][1]):
        w, h = items[i][0] + 2, items[i][1] + 2
        if x + w > width: x, y, shelf = 0, y + shelf, 0
        pos[i] = (x + 1, y + 1); x += w; shelf = max(shelf, h)
    return pos, y + shelf


def save(img, name, colors=255):
    """Palette PNG: small on disk, the sprites have few colours anyway."""
    flat = img.reshape(-1, 4); u, inv = np.unique(flat, axis=0, return_inverse=True)
    if len(u) <= 256:
        im = Image.fromarray(inv.reshape(img.shape[:2]).astype(np.uint8), 'P')
        im.putpalette(u[:, :3].astype(np.uint8).tobytes()); im.save(f'{OUT}/{name}.png', optimize=True, transparency=u[:, 3].astype(np.uint8).tobytes())
    else:
        Image.fromarray(img, 'RGBA').save(f'{OUT}/{name}.png', optimize=True)
    print(name, img.shape[:2], len(u), 'colours', os.path.getsize(f'{OUT}/{name}.png') // 1024, 'KB')


def figure(name, frames, fn, ox, oyb, h, ex):
    jobs = [(a, p) for a, ps in frames.items() for p in ps]
    res = list(ex.map(fn, [j[1] for j in jobs]))
    boxes = [crop(r[0]) for r in res]
    W = 512
    pos, H = pack([(b[2] - b[0], b[3] - b[1]) for b in boxes], W)
    base, twin = (np.zeros((H, W, 4), np.uint8) for _ in range(2))
    anims = {}
    for (a, _), r, b, (x, y) in zip(jobs, res, boxes, pos):
        w, hh = b[2] - b[0], b[3] - b[1]
        base[y:y + hh, x:x + w] = r[0][b[1]:b[3], b[0]:b[2]]
        twin[y:y + hh, x:x + w] = r[1][b[1]:b[3], b[0]:b[2]]
        k = r[2]
        anims.setdefault(a, []).append((x, y, w, hh, b[0] - ox, b[1] - (h - oyb), *k['hilt'], *k['tip'], *k['off']))
    save(base, name); save(twin, name + '_light')
    return anims


FLOWER = [
 ["....oo.oo..", "...oPPoPPo.", "..oPPPPPPPo", "..oPpYYpPPo", "..opPYyPppo", "...oppPppo.", "....oopoo..", "......s....", "......s....", "..ll..s.ll.", "...ll.sll..", "....lss....", ".....s....."],
 ["...........", "....ooo....", "...oPPPo...", "...oPYyoo..", "...oppPpo..", "....ooooo..", "......s....", "......s....", "......s....", "..ll..s.l..", "...ll.sl...", "....lss....", ".....s....."],
 ["...........", "...........", "...........", "....sss....", "...s...s...", "..ooo..s...", ".oppo..s...", ".opdo..s...", "..oo...s...", "..kk..s....", "....k.sk...", ".....ss....", ".....s....."],
 ["..........."] * 9 + ["...k.......", "....k..k...", ".....kk....", "......k...."],
]
PETALS = {'hero': dict(P='fffbe8', p='f4c890', Y='ffc030', y='d8801c', o='5a3428', d='b88050'),
          'foe': dict(P='e8b0ff', p='a868d8', Y='fff0a0', y='e8a040', o='341a4c', d='684088')}
GREEN = dict(s='4c8838', l='86b844', k='4a4434')


def grid(rows, pal):
    img = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.': img[y, x] = (*hexc(pal[ch]), 255)
    return img


def tuft(seed, w, h, n, flowers):
    r = np.random.default_rng(seed); img = np.zeros((h, w, 4), np.uint8)
    ramp = [hexc(c) for c in ('123634', '1f5440', '3a7a42', '6ca044', 'b0c850', 'e4dc78')]
    for i in range(n):
        x0 = w / 2 + r.normal(0, w * .13); lean = (x0 - w / 2) * .9 + r.normal(0, 1.4); L = h * (.55 + .42 * r.random()) - abs(lean) * .4
        k0 = r.integers(0, 3) if i < n * .6 else r.integers(1, 4)
        for j in range(int(L)):
            t = j / L; x = int(round(x0 + lean * t * t)); y = h - 1 - j
            if 0 <= x < w and y >= 0:
                img[y, x] = (*ramp[min(int(k0 + t * 2.4), 5)], 255)
                if t < .55 and x + 1 < w: img[y, x + 1] = (*ramp[min(int(k0 + t * 2.4 + 1), 5)], 255)
    for _ in range(flowers):
        x, y = int(r.integers(3, w - 3)), int(r.integers(1, h // 2)); c = hexc(r.choice(['f8d048', 'f4f0dc', 'f08858']))
        for yy in range(y, h - 2): img[yy, x] = (*ramp[2], 255) if img[yy, x, 3] == 0 else img[yy, x]
        img[y, x - 1:x + 2] = (*c, 255); img[max(y - 1, 0), x] = (*c, 255); img[y + 1, x] = (*[int(v * .7) for v in c], 255)
    return img


def props():
    ims = [grid(g, PETALS['hero'] | GREEN) for g in FLOWER] + [grid(g, PETALS['foe'] | GREEN) for g in FLOWER]
    ims += [tuft(1, 20, 13, 14, 0), tuft(2, 24, 16, 18, 1), tuft(3, 18, 10, 11, 0), tuft(4, 26, 18, 18, 2)]
    pos, H = pack([(i.shape[1], i.shape[0]) for i in ims], 128)
    sheet = np.zeros((H, 128, 4), np.uint8)
    for i, (x, y) in zip(ims, pos): sheet[y:y + i.shape[0], x:x + i.shape[1]] = i
    save(sheet, 'props')
    return [(x, y, i.shape[1], i.shape[0]) for i, (x, y) in zip(ims, pos)]


if __name__ == '__main__':
    go = ['// Code generated by art/build.py. DO NOT EDIT.', '', 'package main', '',
          '// atlas holds every frame of every figure. Offsets count sprite pixels from',
          '// the point between the feet; hilt, tip and off are where light gathers.',
          'var atlas = map[string]map[string][]frame{']
    with ProcessPoolExecutor(2) as ex:
        figs = [('hero', hero.frames(), hero.draw, hero.OX, hero.OY, hero.H)]
        for k in ('hopper', 'blue', 'locust'):
            w, h, ox, oy = hopper.KINDS[k]['size']; figs.append((k, hopper.frames(k), hopper.draw, ox, oy, h))
        for name, fr, fn, ox, oy, h in figs:
            an = figure(name, fr, fn, ox, oy, h, ex)
            go.append(f'\t"{name}": {{')
            for a, fs in an.items():
                go.append(f'\t\t"{a}": {{')
                go += ['\t\t\t{' + ', '.join(f'{v:g}' for v in f) + '},' for f in fs]
                go.append('\t\t},')
            go.append('\t},')
    go += ['}', '', '// props: four states of the flower of the hero, four of the foe, four tufts.', 'var props = [...]frame{']
    go += ['\t{X: %d, Y: %d, W: %d, H: %d},' % p for p in props()] + ['}', '']
    open(os.path.join(HERE, '..', 'atlas.go'), 'w').write('\n'.join(go))
